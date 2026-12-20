# Automated Data Audit Report — Open Taiwan AI Supply-Chain Pulse

- **Dataset Version:** `v2.0.0` (deterministic build fingerprint `c9b5e29149d3`)
- **Scope Discipline:** **Taiwan Statutory Monthly Revenue Panel** (ex-Korea HBM, ex-Japan SPE/ABF, ex-Mainland opticals); curated discretionary monitor (not a survivorship-free quant backtest universe).
- **Taiwan Monthly Panel:** `3,099` statutory rows + `107` IFRS de-consolidated rows (`2018-01` to `2026-11`, `29` pure-play tickers)
- **U.S. SEC XBRL Panel:** `245` bitemporal standalone quarters (`2018Q1` to `2026Q3`, `7` entities)
- **All Hard Assertions Passed:** `True` (`0` duplicate keys, `0` non-positive revenues, `0` IFRS consolidation double-counts, SEC FY max recon error `0.0012%`, `0` PIT look-ahead or training-causality violations)

## 1. Latest Monthly Pulse Snapshot (`2026-11`, Equal-Weighted Median Primary + IFRS De-Consolidated USD)

| Stack Layer / Sub-Stack | Names | EW Median USD YoY | EW Median USD MoM | MoM vs 5Y Norm | Dedup USD Rev | Dedup USD YoY | Breadth |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Foundry, CoWoS Packaging, Equipment & Substrates | 7 | **`+54.8%`** | `+2.1%` | `+3.0 pp` | `$20.86B` | `+54.8%` | `100.0%` |
| Pure-Play Server Silicon & Custom AI ASIC | 3 | **`+137.3%`** | `+0.8%` | `-3.2 pp` | `$0.65B` | `+210.7%` | `100.0%` |
| Ex-HBM Memory & Flash Channel Proxy | 5 | **`+234.8%`** | `-6.0%` | `-1.4 pp` | `$4.00B` | `+268.2%` | `100.0%` |
| AI Server & Rack ODMs (IFRS De-Consolidated) | 5 | **`+67.6%`** | `+2.8%` | `+5.9 pp` | `$69.22B` | `+57.3%` | `100.0%` |
| AI Switching, CCL/PCB, Power, Rails & Cooling | 9 | **`+62.1%`** | `+2.4%` | `-2.5 pp` | `$6.13B` | `+62.3%` | `100.0%` |
| **All-29 Composite (IFRS De-Consolidated)** | 29 | **`+70.0%`** | `+1.8%` | `+1.1 pp` | `$100.87B` | `+61.2%` | `100.0%` |
| **AI Core (28 ex-Hon Hai, IFRS De-Consolidated)** | 28 | **`+75.8%`** | `+1.9%` | `+0.8 pp` | `$62.54B` | `+76.5%` | `100.0%` |
| *Sub-Stack: Ex-HBM DRAM Fabs (2408/2344)* | 2 | **`+287.6%`** | `+0.9%` | `-0.9 pp` | `$2.37B` | `+292.0%` | `100.0%` |
| *Sub-Stack: NAND Controller & Retail Module (8299/3260)* | 2 | **`+236.3%`** | `-7.9%` | `-11.3 pp` | `$1.40B` | `+244.3%` | `100.0%` |

## 2. Sequential Turning-Point Check — Ex-HBM Memory Chain (`2026-11` USD MoM)

| Ticker | Company | Subsector | Monthly USD | USD MoM | MoM vs 5Y Seasonal | USD YoY |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `3260` | ADATA | `nand_ctrl_module` | `$476.9M` | **`-9.8%`** | `-17.9 pp` | `+165.2%` |
| `2337` | Macronix | `nor_rom_slc` | `$242.6M` | **`-7.0%`** | `+8.4 pp` | `+209.0%` |
| `8299` | Phison | `nand_ctrl_module` | `$918.6M` | **`-6.0%`** | `-4.7 pp` | `+307.3%` |
| `2408` | Nanya Tech | `dram_fab` | `$1438.8M` | **`-0.1%`** | `-1.4 pp` | `+340.5%` |
| `2344` | Winbond | `dram_fab` | `$927.8M` | **`+2.0%`** | `-0.5 pp` | `+234.8%` |

## 3. Honest Bitemporal PIT Evaluation vs. Zero-Data Random Walk (`y_{t-1}` / `0`)

> **Note on Lead Times & Benchmarks:** Lead days are measured strictly to SEC **10-Q/10-K filing dates** (8-K earnings releases typically arrive 1–14 days earlier, reducing tradable lead accordingly). Models use **as-first-filed** SEC values (`first_filed`, zero restatement leakage) and 91-day normalization for 14-week quarters. Any model failing the Random Walk null has its live forecast suppressed or downgraded.

| Bitemporal PIT Model | OOS Qtrs | Full $r$ | CT OOS $R^2$ | Naive RW $R^2$ | $R^2$ vs RW | Model / RW MAE | DM $t$-stat | Med. Lead (to 10-Q/K) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MU 91d Rev Inflection (`ΔYoY`)** via TW Memory `ΔYoY` | `20` | `0.790` | `0.546` | `-0.043` | **`+0.565`** | `25.3` / `31.0 pp` | `+1.22` | `16d` |
| **Big-4 Cash CapEx Inflection (`ΔYoY`)** via TW AI Core `ΔYoY` | `21` | `0.276` | `-0.025` | `0.035` | **`-0.062`** | `10.2` / `9.6 pp` | `-0.27` | `21d` |
| Big-4 Cash CapEx Levels (`YoY`) via TW AI Core *(vs RW)* | `21` | `0.915` | `0.886` | `0.876` | **`+0.079`** | `9.7` / `9.6 pp` | `+0.29` | `21d` |
| MU 91d Rev Levels (`YoY`) via TW Memory *(ex-2026 RW fails)* | `20` | `0.940` | `0.865` | `0.812` | **`+0.283`** | `33.2` / `31.0 pp` | `+0.54` | `16d` |
| NVDA 91d Rev Levels *(negative control — live suppressed)* | `21` | `0.027` | `-0.181` | `0.650` | **`-2.377`** | `62.5` / `31.7 pp` | `-1.81` | `46d` |

- **Live Micron Turning-Point Read (`2026-09+2026-10+2026-11`, dynamic rolling 3M window):** Taiwan Ex-HBM Memory 3M YoY change `-23.1 pp` → stationary acceleration model implies **`-24.4 pp`** QoQ YoY shift (implied MU YoY **`+320.6%`**; `beats_rw=True`).
- **Live Big-4 Intra-Quarter Monitor (`2026Q4`, dedicated `2M` QTD OLS on `2026-10+2026-11`):** Taiwan AI Core QTD USD `+76.3%` → indicative OLS `+104.4%` vs. Naive RW baseline `+107.6%` (`status=indicative_only_rw_ties_levels`).
- **NVDA Live Forecast:** Explicitly **suppressed** (`Negative control failed null benchmark (OOS R^2_vs_RW <= 0); forecast suppressed fail-closed.`).
- **Latest Completed Big-4 SEC CapEx (`2026Q3`):** Cash CapEx `$201.9B` (`+107.6%` YoY) + Finance Lease ROU `$8.8B` = **`$210.7B`**.

## 4. Hardened Data-Engineering & Accounting Audits

1. **IFRS 10 Consolidation De-Duplication:** Derived `3231_EX_6669` (`Wistron − Wiwynn`, strictly positive every month), eliminating **`$5.22B/mo`** of literal consolidation double-counting in `2026-11`, and excluded `14` pre-IPO Wiwynn rows (`<2019-03`) from composites.
2. **Bitemporal SEC Restatements & 14-Week Quarters:** Isolated `21` historical SEC restatements (including META CapEx revisions) so PIT models use strictly `first_filed` values; normalized `4` 14-week (98-day) fiscal quarters (`NVDA 2020Q4 (98d), MU 2020Q3 (98d), MU 2026Q3 (98d), AMD 2022Q4 (98d)`); stitched `5` XBRL tag switches; max FY 4-quarter recon error = `0.0012%`.
3. **CNY Calendar Trap & BIS FX Wedge:** Peak single-month CNY distortion was **`16.1 pp`** in `2025` (Jan `+13.3%` vs. Feb `+42.3%` vs. pooled `+26.2%`). Peak BIS `WS_XRU` FX wedges: `+16.6 pp` (`2022-10`) and `-13.8 pp` (`2025-07`); latest `2026-11` = `+9.1 pp`.
4. **Transparent Disclosure Gaps:** MOPS YoY restatements flagged: `22`; YTD mismatches: `16`; pre-operating incorporation seam quarantined: `3711 ASE Technology (2018-04, rev=0)`. Incomplete SEC FY disclosures surfaced explicitly (never skipped silently): NVDA capex: 2023-01-29 (1/4 qtrs)

## 5. Fidelity Scorecard (Deterministic Schema & Bitemporal Contracts)

| Contract Gate | Status | Audited Value |
| :--- | :---: | :--- |
| Taiwan Panel Primary Keys & Positivity | `PASS` | `0` duplicates, `0` non-positive rows (`3,099` statutory + `107` IFRS) |
| IFRS 10 De-Consolidation Identity (`3231_EX_6669 + 6669 == 3231`) | `PASS` | `0` double-counts (`$5.22B/mo` stripped in `2026-11`) |
| SEC Bitemporal Quarter Bounds & FY Recon | `PASS` | `245` quarters (`0` 365d TTM leaks), max FY recon err `0.0012%` (`<= 0.25%` gate) |
| SEC Restatements & 14-Week Normalization | `PASS` | `21` restatements isolated, `4` 14w quarters normalized |
| PIT Causality & Fail-Closed Negative Control | `PASS` | `0` look-ahead violations (`tw_published_at < us_filed_at`), NVDA live forecast suppressed (`R² vs RW = -2.377`) |
| Deterministic Zero-Diff Fingerprint | `PASS` | `fp=c9b5e29149d3` (zero wall-clock timestamps) |
