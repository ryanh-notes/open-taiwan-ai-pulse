# Open Taiwan AI Supply-Chain Pulse (2018–2026)

> **Taiwan Statutory Monthly Revenue Companion to [`open-memory-panel`](https://github.com/ryanh-notes/open-memory-panel) (`v2.0.0`, audited through `2026-11`)** — An automated, zero-API-key, bitemporal empirical data pipeline tracking **29 pure-play Taiwan AI hardware leaders** across **5 physical stack layers** (`3,099` statutory monthly rows + `107` IFRS 10 de-consolidated rows), USD-normalized via official BIS exchange rates and benchmarked against **7 U.S. SEC EDGAR XBRL** filers and Naive Random Walk nulls.

- **Live Interactive Dashboard (EN / 中文):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/
- **4-Page Research Note (EN PDF):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/Taiwan_AI_Supply_Chain_Pulse_EN.pdf
- **4-Page Research Note (中文 PDF):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/Taiwan_AI_Supply_Chain_Pulse_ZH.pdf
- **Audited Taiwan Monthly CSV (`3,206` rows incl. IFRS dedup):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/taiwan_monthly_panel.csv
- **Audited U.S. SEC XBRL Quarterly CSV (`245` quarters):** https://ryanh-notes.github.io/open-taiwan-ai-pulse/us_sec_quarterly_panel.csv
- **Frictionless Schema Contract:** [`datapackage.json`](./datapackage.json)
- **Series Companion (Price Side):** [Open Memory Price Panel (1957–2026)](https://ryanh-notes.github.io/open-memory-panel/)
- **Follow Updates on X:** [@ryanh_notes](https://x.com/ryanh_notes)

---

## Scope Discipline (What This Panel Measures — and What It Excludes)

- **Geography:** **100% Taiwan statutory filings (`TWSE` domestic + foreign `KY` + `TPEx OTC`)**. Explicitly excludes Korea HBM (`SK hynix`, `Samsung`), Japan substrates/SPE (`Ibiden`, `Advantest`, `Resonac`), and Mainland 800G optical transceivers (`Innolight`, `Eoptolink`).
- **Revenue = `Price × Volume`:** Monthly MOPS disclosures blend unit volume and ASP shifts; this is a corporate revenue & cash-flow companion rather than a pure unit-volume series.
- **Discretionary Monitoring Universe:** The 29 tickers were curated as leading AI hardware bellwethers—ideal for institutional supply-chain monitoring and turning-point analysis, **not** a survivorship-free systematic equity backtesting universe.

---

## Key Empirical Findings (`v2.0.0`, Audited Through `2026-11`)

1. **Five-Layer Equal-Weighted Median Pulse (`2026-11`, Zero Mega-Cap Dilution):**
   - After replacing smartphone-heavy MediaTek with TSMC-backed AI ASIC leader **GUC (`3443`)** and adding 5 pure-play bottlenecks (**Scientech `3131`**, **AllRing `6187`**, **King Slide `2059`**, **Lotes `3533`**, **BizLink-KY `3665`**), the All-29 equal-weighted median grew **`+70.0%` USD YoY** (`+1.8%` USD MoM; `100.0%` positive breadth; IFRS de-consolidated monthly total **`$100.87B`** after stripping `$5.22B/mo` of Wistron/Wiwynn consolidation overlap).
   - Pure-play **Layer 2 (BMC & AI ASIC: ASPEED, Alchip-KY, GUC)** led on USD-weighted growth at **`+210.7%`** (`+137.3%` EW median).
2. **Sequential Turning Point (`2026-11` USD MoM vs. 5-Year Seasonal Norm):**
   - Looking past lagging YoY base effects reveals that **NAND/module channels already cracked sequentially in November 2026**—*one week before* TrendForce's Dec 7 `-20.5% WoW` `512Gb TLC NAND` wafer spot drop (`open-memory-panel` v1.2.0): **ADATA (`3260`) `-9.8%` MoM** (`-17.9 pp` vs 5Y seasonal norm) and **Phison (`8299`) `-6.0%` MoM** (`-4.7 pp` vs 5Y norm; sub-stack **`-7.9%` MoM / `-11.3 pp` vs 5Y norm**).
   - Over the same month, **Ex-HBM DRAM fabs held firm**: **Nanya Tech (`2408`) `-0.1%` MoM** and **Winbond (`2344`) `+2.0%` MoM** (sub-stack **`+0.9%` MoM**).
3. **Honest Bitemporal PIT Evaluation vs. Zero-Data Random Walk (`ŷ_t = y_{t-1}` / `0`):**
   - Using strictly **as-first-filed** SEC values (`first_filed`, isolating `21` historical restatements), **91-day normalization** on `4` 14-week quarters (`MU 2026Q3` 98d, etc.), and training-set causality (`max(train.us_filed_at) < test.tw_published_at`):
     - **Micron (`MU`) Stationary Inflection (`ΔYoY`) via Taiwan Ex-HBM Memory (`ΔYoY`):** **`R² vs RW = +0.565`** (`MAE 25.3` vs RW `31.0 pp`, `r = 0.790`, `DM t = +1.22`, `16d` median lead to 10-Q/K). Dynamic rolling window (`2026-09+10+11`) implies `-24.4 pp` QoQ YoY cooling (`+320.6%`).
     - **Big-4 Hyperscaler Cash CapEx (`MSFT+GOOGL+AMZN+META`):** `2026Q3` reached **`$201.9B`** cash CapEx (`+107.6%` YoY) + **`$8.8B`** Finance Lease ROU = **`$210.7B/qtr`** (TTM **`$644.1B`**). Levels OLS slightly edges Naive RW (`CT OOS R² = 0.886` vs RW `0.876`, `R² vs RW = +0.079`, `DM t = +0.29`, `21d` lead to 10-Q/K), while quarterly `ΔYoY` acceleration does not linearly beat RW (`-0.062`)—presented strictly as an indicative monitor.
     - **NVIDIA (`NVDA`) Negative Control:** Fails null benchmark (`R² vs RW = -2.377`) due to 2023 Hopper share-capture discontinuity; live NVDA forecast is **suppressed fail-closed**.
   - *Note:* Lead days are measured to SEC 10-Q/10-K filing dates; 8-K earnings releases typically arrive 1–14 days earlier.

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
