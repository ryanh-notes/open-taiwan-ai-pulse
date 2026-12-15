#!/usr/bin/env python3
"""
Bronze Fetcher 1: Taiwan MOPS & TWSE OpenAPI Statutory Monthly Revenues (v2.0).

Zero external dependencies (Python 3 stdlib only).
Hardened guarantees:
- Parses all three MOPS statutory tables: listed domestic (`sii/_0`), listed
  foreign KY (`sii/_1` — capturing Alchip 3661 & BizLink 3665), and TPEx OTC
  (`otc/_0` — capturing ASPEED 5274, Phison 8299, ADATA 3260, Auras 3324,
  MPI 6223, Scientech 3131, AllRing 6187).
- Completeness & Anti-Corruption Gate: validates that every MOPS bucket
  returns a real revenue table (catching HTTP 200 error pages), asserts expected
  active ticker coverage, and NEVER overwrites a complete cached monthly CSV
  with fewer rows.
- Deterministic Idempotency: updates `manifest.json` ONLY when a file's SHA-256
  content actually changes (zero wall-clock churn on no-op CI runs).
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
UNIVERSE_JSON = ROOT / "config" / "universe.json"
BRONZE_DIR = ROOT / "data" / "bronze"
MOPS_RAW_DIR = BRONZE_DIR / "mops_raw"
TWSE_LIVE_DIR = BRONZE_DIR / "twse_openapi"
MANIFEST_PATH = BRONZE_DIR / "manifest.json"

TWSE_OPENAPI_URL = "https://openapi.twse.com.tw/v1/opendata/t187ap05_L"
MOPS_URL_TMPL = "https://mopsov.twse.com.tw/nas/t21/{market}/t21sc03_{roc_y}_{month}_{suffix}.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; OpenTaiwanAIPulse/2.0; +https://github.com/ryanh-notes/open-taiwan-ai-pulse)"
}

BRONZE_COLUMNS = [
    "fiscal_ym",
    "roc_ym",
    "market",
    "issuer_type",
    "ticker",
    "company_name_mops",
    "rev_twd_k",
    "rev_prev_m_twd_k",
    "rev_yoy_base_twd_k",
    "reported_mom_pct",
    "reported_yoy_pct",
    "ytd_twd_k",
    "ytd_prev_y_twd_k",
    "reported_ytd_yoy_pct",
    "notes_zh",
    "source_url",
]


class MopsTableParser(HTMLParser):
    """Minimal stdlib HTML table parser for MOPS t21sc03 revenue pages."""

    def __init__(self) -> None:
        super().__init__()
        self._in_tr = False
        self._in_cell = False
        self._cur_row: list[str] = []
        self._cur_cell: list[str] = []
        self.rows: list[list[str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "tr":
            self._in_tr = True
            self._cur_row = []
        elif tag in ("td", "th") and self._in_tr:
            self._in_cell = True
            self._cur_cell = []

    def handle_endtag(self, tag: str) -> None:
        if tag in ("td", "th") and self._in_cell:
            cell = "".join(self._cur_cell).replace("\xa0", " ").strip()
            self._cur_row.append(cell)
            self._in_cell = False
        elif tag == "tr" and self._in_tr:
            if self._cur_row:
                self.rows.append(self._cur_row)
            self._in_tr = False

    def handle_data(self, data: str) -> None:
        if self._in_cell:
            self._cur_cell.append(data)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_manifest() -> dict[str, Any]:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {"schema_version": "2.0", "files": {}}


def save_manifest_if_changed(manifest: dict[str, Any], changed: bool) -> None:
    if not changed and MANIFEST_PATH.exists():
        return
    BRONZE_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def register_file_if_changed(
    manifest: dict[str, Any], path: Path, source_url: str, row_count: int
) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    digest = sha256_bytes(path.read_bytes())
    prev = manifest["files"].get(rel)
    if prev and prev.get("sha256") == digest and prev.get("rows") == row_count:
        return False
    manifest["files"][rel] = {
        "sha256": digest,
        "bytes": path.stat().st_size,
        "rows": row_count,
        "source_url": source_url,
    }
    return True


def roc_ym_to_iso(roc_ym: str) -> str:
    s = roc_ym.strip()
    if len(s) not in (5, 6) or not s.isdigit():
        raise ValueError(f"Invalid ROC year-month: {roc_ym!r}")
    roc_y = int(s[:-2])
    m = int(s[-2:])
    if not (1 <= m <= 12):
        raise ValueError(f"Invalid month in ROC year-month: {roc_ym!r}")
    return f"{roc_y + 1911:04d}-{m:02d}"


def roc_date_to_iso(roc_ymd: str) -> str | None:
    s = roc_ymd.strip()
    if len(s) not in (7, 8) or not s.isdigit():
        return None
    roc_y = int(s[:-4])
    m = int(s[-4:-2])
    d = int(s[-2:])
    return dt.date(roc_y + 1911, m, d).isoformat()


def clean_num(val: str) -> str:
    s = val.replace(",", "").strip()
    if s in ("", "-", "不適用", "N/A", "NA"):
        return ""
    return s


def parse_mops_html(
    html_text: str,
    target_tickers: set[str],
    fiscal_ym: str,
    roc_ym: str,
    market: str,
    issuer_type: str,
    source_url: str,
) -> tuple[list[dict[str, str]], bool]:
    """
    Extract target ticker revenue rows from a decoded MOPS HTML page.
    Returns `(rows, valid_table_found)` so HTTP-200 error pages are caught loudly.
    """
    parser = MopsTableParser()
    parser.feed(html_text)
    has_header = any(any("公司代號" in c for c in row) for row in parser.rows)
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for row in parser.rows:
        if len(row) < 10:
            continue
        code = row[0].strip()
        if code not in target_tickers or code in seen:
            continue
        seen.add(code)
        notes = row[10].strip() if len(row) >= 11 else ""
        if notes == "-":
            notes = ""
        out.append(
            {
                "fiscal_ym": fiscal_ym,
                "roc_ym": roc_ym,
                "market": market,
                "issuer_type": issuer_type,
                "ticker": code,
                "company_name_mops": row[1].strip(),
                "rev_twd_k": clean_num(row[2]),
                "rev_prev_m_twd_k": clean_num(row[3]),
                "rev_yoy_base_twd_k": clean_num(row[4]),
                "reported_mom_pct": clean_num(row[5]),
                "reported_yoy_pct": clean_num(row[6]),
                "ytd_twd_k": clean_num(row[7]),
                "ytd_prev_y_twd_k": clean_num(row[8]),
                "reported_ytd_yoy_pct": clean_num(row[9]),
                "notes_zh": notes,
                "source_url": source_url,
            }
        )
    out.sort(key=lambda x: x["ticker"])
    return out, has_header


def expected_active_count(universe: dict[str, Any], fiscal_ym: str) -> int:
    """Count universe tickers expected to report in `fiscal_ym` (accounts for 3711 Apr 2018 start)."""
    cnt = 0
    for item in universe["taiwan_tickers"]:
        # 3711 ASE Holdings formed Apr 30, 2018 (first MOPS row in 2018-04, rev=0)
        if item["ticker"] == "3711" and fiscal_ym < "2018-04":
            continue
        cnt += 1
    return cnt


def http_get_bytes(url: str, retries: int = 4, timeout: int = 25) -> bytes:
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(2.0 * attempt)
    raise RuntimeError(f"Failed fetching {url} after {retries} attempts: {last_err}")


def iter_months(start_ym: str, end_ym: str) -> list[tuple[int, int]]:
    sy, sm = map(int, start_ym.split("-"))
    ey, em = map(int, end_ym.split("-"))
    months: list[tuple[int, int]] = []
    y, m = sy, sm
    while (y, m) <= (ey, em):
        months.append((y, m))
        m += 1
        if m > 12:
            m = 1
            y += 1
    return months


def latest_completed_month(today: dt.date | None = None) -> str:
    d = today or dt.date.today()
    if d.day >= 11:
        y, m = (d.year - 1, 12) if d.month == 1 else (d.year, d.month - 1)
    else:
        m = d.month - 2
        y = d.year
        if m <= 0:
            m += 12
            y -= 1
    return f"{y:04d}-{m:02d}"


def write_if_changed(path: Path, content: bytes) -> bool:
    if path.exists() and path.read_bytes() == content:
        return False
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(content)
    tmp.replace(path)
    return True


def fetch_twse_openapi_pit(universe: dict[str, Any], manifest: dict[str, Any]) -> tuple[str | None, bool]:
    """Fetch TWSE OpenAPI latest monthly snapshot (deterministic, zero volatile timestamps)."""
    TWSE_LIVE_DIR.mkdir(parents=True, exist_ok=True)
    target_sii = {t["ticker"] for t in universe["taiwan_tickers"] if t["market"] == "sii"}
    raw_bytes = http_get_bytes(TWSE_OPENAPI_URL)
    rows = json.loads(raw_bytes.decode("utf-8"))
    filtered = [r for r in rows if r.get("公司代號", "").strip() in target_sii]
    if len(filtered) < len(target_sii):
        print(
            f"[WARN] TWSE OpenAPI partial match ({len(filtered)}/{len(target_sii)}); skipping snapshot write",
            file=sys.stderr,
        )
        return None, False
    roc_ym = filtered[0]["資料年月"].strip()
    fiscal_ym = roc_ym_to_iso(roc_ym)
    out_path = TWSE_LIVE_DIR / f"twse_openapi_{fiscal_ym}.json"
    # Deterministic payload (no wall-clock fetched_utc to keep git diff clean!)
    payload = {
        "fiscal_ym": fiscal_ym,
        "roc_ym": roc_ym,
        "table_date_roc": filtered[0].get("出表日期", "").strip(),
        "table_date_iso": roc_date_to_iso(filtered[0].get("出表日期", "").strip()),
        "records": sorted(filtered, key=lambda r: r.get("公司代號", "")),
    }
    encoded = (json.dumps(payload, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    write_if_changed(out_path, encoded)
    changed = register_file_if_changed(manifest, out_path, TWSE_OPENAPI_URL, len(filtered))
    print(
        f"[TWSE OpenAPI] {out_path.name}: {len(filtered)}/{len(target_sii)} tickers "
        f"(fiscal_ym={fiscal_ym}, table_date={payload['table_date_iso']}, changed={changed})"
    )
    return fiscal_ym, changed


def fetch_mops_month(
    year: int,
    month: int,
    universe: dict[str, Any],
    buckets: dict[tuple[str, str], set[str]],
    manifest: dict[str, Any],
    force: bool = False,
    delay: float = 0.25,
) -> tuple[int, bool]:
    """Fetch sii/0, sii/1 (KY), and otc/0 for one month with strict completeness protection."""
    MOPS_RAW_DIR.mkdir(parents=True, exist_ok=True)
    fiscal_ym = f"{year:04d}-{month:02d}"
    roc_y = year - 1911
    roc_ym = f"{roc_y}{month:02d}"
    out_path = MOPS_RAW_DIR / f"mops_{year:04d}_{month:02d}.csv"

    expected_n = expected_active_count(universe, fiscal_ym)
    existing_n = 0
    if out_path.exists():
        with out_path.open("r", encoding="utf-8", newline="") as f:
            existing_n = sum(1 for _ in csv.DictReader(f))
        if not force and existing_n >= expected_n:
            return 0, False

    all_rows: list[dict[str, str]] = []
    urls_used: list[str] = []
    for (market, issuer_type), tickers in sorted(buckets.items()):
        suffix = "1" if issuer_type == "ky" else "0"
        url = MOPS_URL_TMPL.format(market=market, roc_y=roc_y, month=month, suffix=suffix)
        raw = http_get_bytes(url)
        html_text = raw.decode("cp950", errors="replace")
        parsed, valid_tbl = parse_mops_html(
            html_text=html_text,
            target_tickers=tickers,
            fiscal_ym=fiscal_ym,
            roc_ym=roc_ym,
            market=market,
            issuer_type=issuer_type,
            source_url=url,
        )
        if not valid_tbl:
            print(
                f"[MOPS] {fiscal_ym} ({market}/{issuer_type}): no valid table header yet (not published or error page) — aborting month write",
                file=sys.stderr,
            )
            return 0, False
        all_rows.extend(parsed)
        urls_used.append(url)
        time.sleep(delay)

    # Hard Completeness Gate: NEVER write partial month OR regress an existing complete file!
    if len(all_rows) < expected_n:
        print(
            f"[MOPS] {fiscal_ym}: partial coverage ({len(all_rows)}/{expected_n} expected) — refusing to publish partial month",
            file=sys.stderr,
        )
        return 0, False
    if existing_n > 0 and len(all_rows) < existing_n:
        print(
            f"[MOPS] {fiscal_ym}: refusing destructive overwrite ({len(all_rows)} < cached {existing_n})",
            file=sys.stderr,
        )
        return 0, False

    all_rows.sort(key=lambda r: r["ticker"])
    import io

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=BRONZE_COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(all_rows)
    write_if_changed(out_path, buf.getvalue().encode("utf-8"))
    changed = register_file_if_changed(manifest, out_path, ";".join(urls_used), len(all_rows))
    print(f"[MOPS] {out_path.name}: {len(all_rows)}/{expected_n} tickers (changed={changed})")
    return len(all_rows), changed


def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch Taiwan MOPS & TWSE OpenAPI monthly revenues.")
    ap.add_argument("--backfill", metavar="YYYY-MM", help="Backfill from start month (e.g. 2018-01)")
    ap.add_argument("--end-ym", metavar="YYYY-MM", help="Optional end month (defaults to latest available)")
    ap.add_argument("--incremental", action="store_true", help="Refresh latest 2 completed months + OpenAPI")
    ap.add_argument("--force", action="store_true", help="Re-fetch cached months (still guarded against partial overwrites)")
    ap.add_argument("--allow-cached", action="store_true", help="Gracefully keep cached bronze files if upstream times out")
    ap.add_argument("--delay", type=float, default=0.25, help="Seconds between HTTP requests")
    args = ap.parse_args()

    universe = json.loads(UNIVERSE_JSON.read_text(encoding="utf-8"))
    manifest = load_manifest()
    manifest_changed = False

    buckets: dict[tuple[str, str], set[str]] = {}
    for item in universe["taiwan_tickers"]:
        key = (item["market"], item["issuer_type"])
        buckets.setdefault(key, set()).add(item["ticker"])

    openapi_ym = None
    try:
        openapi_ym, ch = fetch_twse_openapi_pit(universe, manifest)
        manifest_changed = manifest_changed or ch
    except Exception as exc:
        print(f"[WARN] TWSE OpenAPI fetch failed (continuing with MOPS): {exc}", file=sys.stderr)

    default_end = openapi_ym or latest_completed_month()
    end_ym = args.end_ym or default_end

    try:
        if args.backfill:
            months = iter_months(args.backfill, end_ym)
            fetched = 0
            for y, m in months:
                n, ch = fetch_mops_month(y, m, universe, buckets, manifest, force=args.force, delay=args.delay)
                fetched += n
                manifest_changed = manifest_changed or ch
            print(f"[MOPS] Backfill complete ({args.backfill}..{end_ym}); rows_processed={fetched}")
        elif args.incremental:
            ey, em = map(int, end_ym.split("-"))
            prev_y, prev_m = (ey - 1, 12) if em == 1 else (ey, em - 1)
            for y, m in [(prev_y, prev_m), (ey, em)]:
                _, ch = fetch_mops_month(y, m, universe, buckets, manifest, force=True, delay=args.delay)
                manifest_changed = manifest_changed or ch
        else:
            ey, em = map(int, end_ym.split("-"))
            _, ch = fetch_mops_month(ey, em, universe, buckets, manifest, force=args.force, delay=args.delay)
            manifest_changed = manifest_changed or ch
    except Exception as exc:
        if args.allow_cached and any(MOPS_RAW_DIR.glob("mops_*.csv")):
            print(f"[WARN] MOPS fetch failed ({exc}); retaining cached Bronze files", file=sys.stderr)
        else:
            raise

    save_manifest_if_changed(manifest, manifest_changed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
