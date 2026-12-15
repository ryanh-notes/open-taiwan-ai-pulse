#!/usr/bin/env python3
"""
Bronze Fetcher 3: U.S. SEC EDGAR XBRL CompanyFacts (v2.0 — Deterministic & Resilient).

Zero external dependencies (Python 3 stdlib only, zero API key).
- Deterministic snapshots: omits volatile `fetched_utc` inside `*_facts.json`
  so unchanged SEC filings produce byte-identical JSON (zero git churn!).
- Supports `--allow-cached` for resilient scheduled CI runs.
- Preserves full filing provenance (`accn`, `filed`, `form`, `start`, `end`,
  `fy`, `fp`, `frame`, `val`) to enable strict bitemporal PIT (`first_filed_val`
  vs. `latest_val`) auditing downstream.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
UNIVERSE_JSON = ROOT / "config" / "universe.json"
BRONZE_DIR = ROOT / "data" / "bronze"
SEC_RAW_DIR = BRONZE_DIR / "sec_xbrl"
MANIFEST_PATH = BRONZE_DIR / "manifest.json"

DEFAULT_SEC_UA = "OpenTaiwanAIPulse research@ryanh-notes.dev"
SEC_FACTS_TMPL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_manifest() -> dict[str, Any]:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {"schema_version": "2.0", "files": {}}


def fetch_json(url: str, user_agent: str, retries: int = 4, timeout: int = 25) -> dict[str, Any]:
    last_err: Exception | None = None
    headers = {"User-Agent": user_agent, "Accept-Encoding": "identity"}
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(2.0 * attempt)
    raise RuntimeError(f"Failed fetching {url}: {last_err}")


def trim_company_facts(
    raw_facts: dict[str, Any],
    anchor: dict[str, Any],
    min_end_date: str = "2017-01-01",
) -> dict[str, Any]:
    gaap = raw_facts.get("facts", {}).get("us-gaap", {})
    wanted_tags = sorted(
        set(
            anchor["rev_tags"]
            + anchor["capex_tags"]
            + anchor["lease_tags"]
            + anchor["unpaid_capex_tags"]
        )
    )
    trimmed_concepts: dict[str, list[dict[str, Any]]] = {}
    total_facts = 0
    for tag in wanted_tags:
        unit_rows = gaap.get(tag, {}).get("units", {}).get("USD", [])
        keep: list[dict[str, Any]] = []
        for item in unit_rows:
            if item.get("form") not in ("10-Q", "10-K", "10-Q/A", "10-K/A"):
                continue
            end_d = item.get("end", "")
            start_d = item.get("start", "")
            if not start_d or end_d < min_end_date:
                continue
            keep.append(
                {
                    "start": start_d,
                    "end": end_d,
                    "val": item.get("val"),
                    "accn": item.get("accn"),
                    "fy": item.get("fy"),
                    "fp": item.get("fp"),
                    "form": item.get("form"),
                    "filed": item.get("filed"),
                    "frame": item.get("frame"),
                }
            )
        keep.sort(key=lambda x: (x["end"], x["start"], x["filed"] or "", x["accn"] or ""))
        if keep:
            trimmed_concepts[tag] = keep
            total_facts += len(keep)

    return {
        "ticker": anchor["ticker"],
        "cik": anchor["cik"],
        "entity_name": raw_facts.get("entityName", anchor["name_en"]),
        "role": anchor["role"],
        "fye_month": anchor["fye_month"],
        "fact_count": total_facts,
        "concepts": trimmed_concepts,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch SEC EDGAR XBRL CompanyFacts for US anchors.")
    ap.add_argument("--delay", type=float, default=0.25, help="Throttle seconds between SEC requests")
    ap.add_argument("--allow-cached", action="store_true", help="Retain cached SEC facts on transient network failure")
    args = ap.parse_args()

    user_agent = os.environ.get("SEC_USER_AGENT", DEFAULT_SEC_UA).strip() or DEFAULT_SEC_UA
    universe = json.loads(UNIVERSE_JSON.read_text(encoding="utf-8"))
    manifest = load_manifest()
    manifest_changed = False
    SEC_RAW_DIR.mkdir(parents=True, exist_ok=True)

    for anchor in universe["us_anchors"]:
        url = SEC_FACTS_TMPL.format(cik=anchor["cik"])
        out_path = SEC_RAW_DIR / f"{anchor['ticker']}_facts.json"
        try:
            raw = fetch_json(url, user_agent=user_agent)
            trimmed = trim_company_facts(raw, anchor)
        except Exception as exc:
            if args.allow_cached and out_path.exists():
                print(f"[WARN] SEC fetch failed for {anchor['ticker']} ({exc}); keeping cached file", file=sys.stderr)
                continue
            raise

        encoded = (json.dumps(trimmed, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        if not out_path.exists() or out_path.read_bytes() != encoded:
            tmp = out_path.with_suffix(".json.tmp")
            tmp.write_bytes(encoded)
            tmp.replace(out_path)

        digest = sha256_bytes(encoded)
        rel = out_path.relative_to(ROOT).as_posix()
        prev = manifest["files"].get(rel)
        changed = not (prev and prev.get("sha256") == digest and prev.get("rows") == trimmed["fact_count"])
        if changed:
            manifest["files"][rel] = {
                "sha256": digest,
                "bytes": len(encoded),
                "rows": trimmed["fact_count"],
                "source_url": url,
            }
            manifest_changed = True
        print(
            f"[SEC XBRL] {out_path.name}: {trimmed['fact_count']} facts across {len(trimmed['concepts'])} concepts (changed={changed})"
        )
        time.sleep(args.delay)

    if manifest_changed or not MANIFEST_PATH.exists():
        MANIFEST_PATH.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
