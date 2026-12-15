#!/usr/bin/env python3
"""
Bronze Fetcher 2: Official Monthly Average TWD/USD Exchange Rate (BIS SDMX, v2.0).

Zero external dependencies (Python 3 stdlib only, zero API key).
Deterministic idempotency: only writes/updates `manifest.json` when content SHA-256 changes.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
BRONZE_DIR = ROOT / "data" / "bronze"
FX_OUT = BRONZE_DIR / "bis_fx_twd_usd.csv"
MANIFEST_PATH = BRONZE_DIR / "manifest.json"

BIS_FX_URL = (
    "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_XRU/1.0/"
    "M.TW.TWD.A?startPeriod=2018-01&format=csv"
)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; OpenTaiwanAIPulse/2.0; +https://github.com/ryanh-notes/open-taiwan-ai-pulse)"
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_manifest() -> dict[str, Any]:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {"schema_version": "2.0", "files": {}}


def fetch_bis_csv(retries: int = 4, timeout: int = 25) -> str:
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(BIS_FX_URL, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(2.0 * attempt)
    raise RuntimeError(f"Failed fetching BIS SDMX FX after {retries} attempts: {last_err}")


def parse_and_validate_bis(raw_csv: str) -> list[dict[str, str]]:
    reader = csv.DictReader(io.StringIO(raw_csv))
    rows: list[dict[str, str]] = []
    seen: set[str] = set()
    for r in reader:
        ym = r.get("TIME_PERIOD", "").strip()
        obs = r.get("OBS_VALUE", "").strip()
        if not ym or not obs:
            continue
        val = float(obs)
        assert 25.0 <= val <= 40.0, f"TWD/USD FX out of sanity bounds at {ym}: {val}"
        assert ym not in seen, f"Duplicate FX month: {ym}"
        seen.add(ym)
        rows.append(
            {
                "fiscal_ym": ym,
                "fx_twd_per_usd": f"{val:.6f}",
                "source": "BIS_WS_XRU_M_TW_TWD_A",
            }
        )
    rows.sort(key=lambda x: x["fiscal_ym"])
    assert len(rows) >= 60, f"Too few FX rows from BIS: {len(rows)}"
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch BIS official monthly TWD/USD exchange rates.")
    ap.add_argument("--allow-cached", action="store_true", help="Fall back to cached FX CSV on transient error")
    args = ap.parse_args()

    BRONZE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        raw_csv = fetch_bis_csv()
        rows = parse_and_validate_bis(raw_csv)
    except Exception as exc:
        if args.allow_cached and FX_OUT.exists():
            print(f"[WARN] BIS FX fetch failed ({exc}); keeping cached {FX_OUT.name}", file=sys.stderr)
            return 0
        raise

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=["fiscal_ym", "fx_twd_per_usd", "source"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    encoded = buf.getvalue().encode("utf-8")

    if not FX_OUT.exists() or FX_OUT.read_bytes() != encoded:
        tmp = FX_OUT.with_suffix(".csv.tmp")
        tmp.write_bytes(encoded)
        tmp.replace(FX_OUT)

    digest = sha256_bytes(encoded)
    manifest = load_manifest()
    rel = FX_OUT.relative_to(ROOT).as_posix()
    prev = manifest["files"].get(rel)
    changed = not (prev and prev.get("sha256") == digest and prev.get("rows") == len(rows))
    if changed:
        manifest["files"][rel] = {
            "sha256": digest,
            "bytes": len(encoded),
            "rows": len(rows),
            "source_url": BIS_FX_URL,
        }
        MANIFEST_PATH.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    print(
        f"[BIS FX] {FX_OUT.name}: {len(rows)} months ({rows[0]['fiscal_ym']}..{rows[-1]['fiscal_ym']}, "
        f"latest={rows[-1]['fx_twd_per_usd']}, changed={changed})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
