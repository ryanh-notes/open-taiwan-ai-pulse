# Open Taiwan AI Supply-Chain Pulse (2018–2026)

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-Interactive_EN%2F%E4%B8%AD%E6%96%87-1d4ed8?style=flat-square)](https://ryanh-notes.github.io/open-taiwan-ai-pulse/)
[![Dataset](https://img.shields.io/badge/Audited_Data-v2.0.0_%C2%B7_3%2C206_Rows-0f766e?style=flat-square)](https://ryanh-notes.github.io/open-taiwan-ai-pulse/taiwan_monthly_panel.csv)
[![License](https://img.shields.io/badge/License-MIT_%2B_CC_BY_4.0-475569?style=flat-square)](./LICENSE)
[![Follow on X](https://img.shields.io/badge/X-Follow_%40ryanh__notes-111827?style=flat-square&logo=x&logoColor=white)](https://x.com/ryanh_notes)

> **Taiwan Statutory Monthly Revenue Companion in the Open AI Economy Data Series (`v2.0.0`, audited through `2026-11`)** — An automated, zero-API-key, bitemporal empirical data pipeline tracking **29 pure-play Taiwan AI hardware leaders** across **5 physical stack layers** (`3,099` statutory monthly rows + `107` IFRS 10 de-consolidated rows), USD-normalized via official BIS exchange rates and benchmarked against **7 U.S. SEC EDGAR XBRL** filers and Naive Random Walk nulls.

[![Open Taiwan AI Supply-Chain Pulse Preview](./site/og_preview.png)](https://ryanh-notes.github.io/open-taiwan-ai-pulse/)

- **Live Interactive Dashboard (EN / 中文):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/
- **4-Page Research Note (EN PDF):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/Taiwan_AI_Supply_Chain_Pulse_EN.pdf
- **4-Page Research Note (中文 PDF):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/Taiwan_AI_Supply_Chain_Pulse_ZH.pdf
- **Audited Taiwan Monthly CSV (`3,206` rows incl. IFRS dedup):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/taiwan_monthly_panel.csv
- **Audited U.S. SEC XBRL Quarterly CSV (`246` quarters):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/us_sec_quarterly_panel.csv
- **Frictionless Schema Contract:** [`datapackage.json`](./datapackage.json)
- **Monthly Audited Updates on X:** [@ryanh_notes](https://x.com/ryanh_notes)

### Open AI Economy Data Series (4 Open, Audited Dashboards)

| Pillar | Live Dashboard | GitHub Repo | Core Scope |
| :--- | :--- | :--- | :--- |
| **1/4 Price Side** | [Memory Price Panel ↗](https://ryanh-notes.github.io/open-memory-panel/) | [`open-memory-panel`](https://github.com/ryanh-notes/open-memory-panel) | 70-yr DRAM/NAND/HBM prices (`714` rows) & AI accelerator BoM |
| **2/4 Hardware Revenue (This Repo)** | [Taiwan AI Supply-Chain Pulse ↗](https://ryanh-notes.github.io/open-taiwan-ai-pulse/) | [`open-taiwan-ai-pulse`](https://github.com/ryanh-notes/open-taiwan-ai-pulse) | 29 Taiwan AI leaders (`3,206` monthly rows, IFRS dedup, PIT vs. RW) |
| **3/4 Physical Power & Grid** | [US AI Power & Grid Wall ↗](https://ryanh-notes.github.io/open-ai-power-grid-panel/) | [`open-ai-power-grid-panel`](https://github.com/ryanh-notes/open-ai-power-grid-panel) | DOE/EIA state load DiD (`10,251` rows), `288.5 GW` queue & 22 SEC filers |
| **4/4 Capital Cycle & ROI** | [AI CapEx, Leases & ROI Wall ↗](https://ryanh-notes.github.io/open-ai-capex-roi-panel/) | [`open-ai-capex-roi-panel`](https://github.com/ryanh-notes/open-ai-capex-roi-panel) | 6 Compute Buyers (`-$22.2B` All-In FCF) vs. 7 Suppliers (`+$269.9B` FCF) |

---

## Scope Discipline (What This Panel Measures — and What It Excludes)

- **Geography:** **100% Taiwan statutory filings (`TWSE` domestic + foreign `KY` + `TPEx OTC`)**. Explicitly excludes Korea HBM (`SK hynix`, `Samsung`), Japan substrates/SPE (`Ibiden`, `Advantest`, `Resonac`), and Mainland 800G optical transceivers (`Innolight`, `Eoptolink`).
- **Revenue = `Price × Volume`:** Monthly MOPS disclosures blend unit volume and ASP shifts; this is a corporate revenue & cash-flow companion rather than a pure unit-volume series.
- **Discretionary Monitoring Universe:** The 29 tickers were curated as leading AI hardware bellwethers—ideal for institutional supply-chain monitoring and turning-point analysis, **not** a survivorship-free systematic equity backtesting universe.

---

## Key Empirical Findings (`v2.0.0`, Audited Through `2026-11`)

1. **Five-Layer Equal-Weighted Median Pulse (`2026-11`, Zero Mega-Cap Dilution):**
   - After replacing smartphone-heavy MediaTek with TSMC-backed AI ASIC leader **GUC (`3443`)** and adding 5 pure-play bottlenecks (**Scientech `3131`**, **AllRing `6187`**, **King Slide `2059`**, **Lotes `3533`**, **BizLink-KY `3665`**), the All-29 equal-weighted median grew **`+70.0%` USD YoY** (`+1.8%` USD MoM; `100.0%` positive breadth; IFRS de-consolidated monthly total **`$100.87B`** after stripping `$5.22B Nov 2026` of Wistron/Wiwynn consolidation overlap).
   - Pure-play **Layer 2 (BMC & AI ASIC: ASPEED, Alchip-KY, GUC)** led on USD-weighted growth at **`+210.7%`** (`+137.3%` EW median).
2. **Sequential Turning Point (`2026-11` USD MoM vs. 5-Year Seasonal Norm):**
   - Looking past lagging YoY base effects reveals that **NAND/module channels already cracked sequentially in November 2026**—*one week before* TrendForce's Dec 7 `-20.5% WoW` (and `-25.95%` 2-week through Dec 14) `512Gb TLC NAND` wafer spot drop (`open-memory-panel` v2.0.0): **ADATA (`3260`) `-9.8%` MoM** (`-17.9 pp` vs 5Y seasonal norm) and **Phison (`8299`) `-6.0%` MoM** (`-4.7 pp` vs 5Y norm; sub-stack **`-7.9%` MoM / `-11.3 pp` vs 5Y norm**).
   - Over the same month, **Ex-HBM DRAM fabs held firm**: **Nanya Tech (`2408`) `-0.1%` MoM** and **Winbond (`2344`) `+2.0%` MoM** (sub-stack **`+0.9%` MoM**).
3. **Honest Bitemporal PIT Evaluation vs. Zero-Data Random Walk (`ŷ_t = y_{t-1}` / `0`):**
   - Using strictly **as-first-filed** SEC values (`first_filed`, isolating `21` historical restatements), **91-day normalization** on `4` 14-week quarters (`MU 2026Q3` 98d, etc.), and training-set causality (`max(train.us_filed_at) < test.tw_published_at`):
     - **Micron (`MU`) Stationary Inflection (`ΔYoY`) via Taiwan Ex-HBM Memory (`ΔYoY`):** **`R² vs RW = +0.530`** (`MAE 26.3` vs RW `30.5 pp`, `r = 0.765`, `DM t = +1.14`, `16d` median lead to 10-Q/K). Dynamic rolling window (`2026-09+10+11`) implied `-24.4 pp` QoQ YoY cooling (`+320.7%`); realized `MU 2026Q4` filed `2026-12-18` printed **`+366.3%` YoY (`ΔYoY +21.2 pp`)**.
     - **Big-4 Hyperscaler Cash CapEx (`MSFT+GOOGL+AMZN+META`):** `2026Q3` reached **`$201.9B`** cash CapEx (`+107.6%` YoY) + **`$8.8B`** Finance Lease ROU = **`$210.7B/qtr`** (TTM **`$644.1B`**). Levels OLS slightly edges Naive RW (`CT OOS R² = 0.886` vs RW `0.876`, `R² vs RW = +0.079`, `DM t = +0.29`, `21d` lead to 10-Q/K), while quarterly `ΔYoY` acceleration does not linearly beat RW (`-0.062`)—presented strictly as an indicative monitor.
     - **NVIDIA (`NVDA`) Negative Control:** Fails null benchmark (`R² vs RW = -2.377`) due to 2023 Hopper share-capture discontinuity; live NVDA forecast is **suppressed fail-closed**.
   - *Note:* Lead days are measured to SEC 10-Q/10-K filing dates; 8-K earnings releases typically arrive 1–14 days earlier.

---

## Zero-Clone Query via DuckDB / Parquet

All Silver/Gold Parquet tables and Frictionless metadata (`datapackage.json`) are published statically on GitHub Pages so DuckDB can query them over HTTP range requests without cloning:

```sql
SELECT fiscal_ym, ticker, layer, rev_usd_m, usd_yoy_pct, usd_mom_pct
FROM read_parquet('https://ryanh-notes.github.io/open-taiwan-ai-pulse/data/taiwan_monthly_panel.parquet')
ORDER BY fiscal_ym DESC, rev_usd_m DESC
LIMIT 10;
```

Or in Python (`pip install duckdb`):

```python
import duckdb
df = duckdb.sql("SELECT * FROM read_parquet('https://ryanh-notes.github.io/open-taiwan-ai-pulse/data/layer_indices.parquet') ORDER BY fiscal_ym DESC").df()
```

### Benchmark & Audit Design: Why Custom Bitemporal SEC XBRL vs. Generic Wrappers (`edgartools`)

Our SEC anchor compiler runs on Python 3 stdlib only (`scripts/fetch_sec_xbrl.py` + `scripts/audit_and_build.py`) rather than wrapping heavyweight generic parsers like `edgartools` in order to guarantee strict out-of-sample causality:
- **Zero `as_of` look-ahead leakage (`edgartools #1699`):** Every SEC quarter stores both `pit_rev_usd_m` (`first_filed`) and latest revised `rev_usd_m` (`21` restatements isolated), and expanding PIT nowcasts enforce `max(train.us_filed_at) < test.tw_published_at`.
- **Contiguous standalone quarters & anti-365d TTM guard (`edgartools #1694`):** Rejects `AMZN`-style `365d` rolling TTM rows embedded in `10-Q` filings and asserts strictly non-overlapping `90–98d` standalone periods per filer.
- **52/53-week & 14-week normalization (`edgartools #2166`):** Explicitly normalizes `98d` (14-week) quarters (`MU`, `NVDA`, `AMD`) to `91d` so YoY inflections are never distorted by an extra calendar week.

All Parquet schema types, non-null contracts, IFRS de-consolidation identities, and quarter-duration bounds run in CI (`pytest -v tests/test_pipeline.py`) and publish a deterministic Fidelity Scorecard in [`AUDIT_REPORT.md`](./AUDIT_REPORT.md).

---

## Reproducible Medallion Pipeline & Zero-Diff CI/CD

Core ETL (`scripts/fetch_*.py`) and audit/compile (`scripts/audit_and_build.py`) require **Python 3 standard library only (zero external dependencies, zero API keys)**.

```bash
# 1. Incremental Bronze refresh (with completeness guard & --allow-cached fallback)
python3 scripts/fetch_mops.py --incremental --allow-cached
python3 scripts/fetch_fx.py --allow-cached
python3 scripts/fetch_sec_xbrl.py --allow-cached

# 2. Deterministic Silver/Gold audit & compiler (zero wall-clock churn!)
python3 scripts/audit_and_build.py

# 3. Hardened pytest suite & pinned rendering assets
pip install -r requirements.txt
pytest -v tests/test_pipeline.py
python3 scripts/generate_report_assets.py
typst compile reports/Taiwan_AI_Supply_Chain_Pulse_EN.typ site/Taiwan_AI_Supply_Chain_Pulse_EN.pdf
typst compile reports/Taiwan_AI_Supply_Chain_Pulse_ZH.typ site/Taiwan_AI_Supply_Chain_Pulse_ZH.pdf
```

GitHub Actions (`.github/workflows/monthly_pulse.yml`) runs two decoupled jobs on the **11th & 15th of every month** and **every Monday**:
- **`etl-audit`**: Verifies byte-level idempotency and commits to `main` *only* if semantic `data/` or `datapackage.json` hashes change (zero binary PDF/PNG churn in Git history).
- **`render-and-deploy-pages`**: Independently builds deterministic figures, EN/ZH Typst PDFs, and deploys `./site` to GitHub Pages.

---

## Licensing, Attribution & Disclaimer

- **Code & Scripts:** MIT License.
- **Curated Datasets (`data/silver/`, `data/gold/`), Reports & Schema:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Upstream Public Sources:** TWSE OpenAPI (`t187ap05_L`, OGDL Taiwan v1.0) & MOPS statutory disclosures; BIS SDMX Exchange Rate Statistics (`WS_XRU`, `M.TW.TWD.A` — *BIS does not endorse this work*); U.S. SEC EDGAR XBRL CompanyFacts.
- *Curated by Ryan H. ([@ryanh_notes](https://x.com/ryanh_notes)). Informational and empirical research purposes only — **not investment advice**.*
