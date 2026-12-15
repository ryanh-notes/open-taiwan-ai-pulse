// Open Taiwan AI Supply-Chain Pulse — Institutional Research Note (EN, v2.0.0)
#import "verified_vars.typ": *

#let sans_font = ("PingFang SC", "Noto Sans CJK SC", "Liberation Sans")
#let serif_font = ("Georgia", "Liberation Serif", "Songti SC", "Noto Serif CJK SC")

#set document(
  title: "Open Taiwan AI Supply-Chain Pulse (2018–2026)",
  author: "Ryan H. (@ryanh_notes)",
)
#set page(
  paper: "a4",
  margin: (top: 1.4cm, bottom: 1.4cm, left: 1.55cm, right: 1.55cm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(font: sans_font, size: 7.3pt, fill: rgb("#64748b"))
      Open Taiwan AI Supply-Chain Pulse (#v_ym_min–#v_ym_max) #h(1fr) Audited PIT Empirical Note · #v_version
      #v(-4pt)
      #line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    ]
  },
  footer: context {
    set text(font: sans_font, size: 7.3pt, fill: rgb("#64748b"))
    line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    v(-3pt)
    [Ryan H. (\@ryanh_notes) · Open AI Economy Data Series · Not Investment Advice #h(1fr) Page #counter(page).display("1 / 1", both: true)]
  },
)
#set text(font: serif_font, size: 8.55pt, fill: rgb("#18181b"), lang: "en")
#set par(justify: true, leading: 0.54em, spacing: 0.66em)

#show heading: set text(font: sans_font, weight: "bold")
#show heading.where(level: 1): it => block(above: 9.5pt, below: 4.5pt, sticky: true)[
  #set text(size: 11.2pt, fill: rgb("#3b3b8f"))
  #it
  #v(-5pt)
  #line(length: 100%, stroke: 0.6pt + rgb("#e2e8f0"))
]

#let keybox(title: "Key Empirical Finding", body) = block(
  breakable: false,
  fill: rgb("#f3f8f4"),
  stroke: (left: 3.5pt + rgb("#2f6b3a")),
  inset: (x: 9pt, y: 5.5pt),
  radius: 3pt,
  width: 100%,
)[
  #text(font: sans_font, size: 8.0pt, weight: "bold", fill: rgb("#2f6b3a"))[#title]
  #v(2pt)
  #set text(size: 8.25pt)
  #body
]

#let warnbox(title: "Scope & Audit Discipline", body) = block(
  breakable: false,
  fill: rgb("#fbf5ee"),
  stroke: (left: 3.5pt + rgb("#b5651d")),
  inset: (x: 9pt, y: 5.5pt),
  radius: 3pt,
  width: 100%,
)[
  #text(font: sans_font, size: 8.0pt, weight: "bold", fill: rgb("#b5651d"))[#title]
  #v(2pt)
  #set text(size: 8.25pt)
  #body
]

#let kpicard(accent, label, val, sub) = block(
  fill: rgb("#fafaf9"),
  stroke: (top: 2.5pt + accent, rest: 0.5pt + rgb("#e2e8f0")),
  inset: (x: 6.5pt, y: 5pt),
  radius: 3pt,
  width: 100%,
  height: 62pt,
)[
  #text(font: sans_font, size: 6.4pt, weight: "bold", fill: rgb("#64748b"))[#upper(label)]
  #v(1.5pt)
  #text(font: serif_font, size: 10.8pt, weight: "bold", fill: rgb("#18181b"))[#val]
  #v(1.5pt)
  #text(font: sans_font, size: 6.6pt, fill: rgb("#475569"))[#sub]
]

// ==================== PAGE 1 ====================
#block(width: 100%, below: 6pt)[
  #text(font: sans_font, size: 7.5pt, weight: "bold", fill: rgb("#3b3b8f"), tracking: 0.08em)[
    OPEN AI ECONOMY DATA SERIES · TAIWAN STATUTORY REVENUE COMPANION · #v_version
  ]
  #v(2pt)
  #text(font: serif_font, size: 17.6pt, weight: "bold", fill: rgb("#18181b"))[
    The Taiwan AI Supply-Chain Pulse: Auditing #v_tw_tickers Pure-Play Hardware Leaders
  ]
  #v(2pt)
  #text(font: sans_font, size: 8.2pt, fill: rgb("#475569"))[
    An automated, zero-API-key bitemporal panel (#v_tw_rows statutory monthly rows + #v_us_rows U.S. SEC XBRL quarters, #v_ym_min–#v_ym_max) with IFRS 10 de-consolidation, sequential MoM inflection tracking, and Random Walk benchmarks.
  ]
]

#grid(
  columns: (1fr, 1fr, 1fr, 1fr),
  gutter: 7pt,
  kpicard(rgb("#3b3b8f"), "All-29 EW Median (" + v_ym_max + ")", v_all_med_yoy, "MoM " + v_all_med_mom + " · Dedup " + v_all_usd_b + " (" + v_all_breadth + " >0)"),
  kpicard(rgb("#0f766e"), "Pure BMC & AI ASIC", v_l2_med_yoy, "USD-wt " + v_l2_usd_yoy + " · ASPEED/Alchip/GUC"),
  kpicard(rgb("#b91c1c"), "MU ΔYoY R² vs RW", v_mu_acc_r2_rw, "MAE " + v_mu_acc_mae + " vs RW " + v_mu_acc_rw_mae + " · DM t=" + v_mu_acc_dm),
  kpicard(rgb("#b5651d"), "Big-4 Spend (" + v_b4_latest_cq + ")", v_b4_tot_q, v_b4_cash_q + " cash + " + v_b4_lease_q + " leases (TTM " + v_b4_ttm_tot + ")"),
)

#v(5pt)
#keybox(title: "Executive Summary — Pure-Play Stratification, IFRS Hygiene & Honest Benchmarks")[
  Complementing `open-memory-panel` (pricing), this pipeline tracks statutory monthly revenues (`Price × Volume`) across #v_tw_tickers Taiwan AI hardware leaders normalized to USD via BIS `WS_XRU` FX and anchored to #v_us_entities U.S. SEC EDGAR XBRL filers. Three v2.0 hardening steps eliminate the traps common in scraped supply-chain trackers: *(1) IFRS 10 De-Consolidation* derives `Wistron ex-Wiwynn (3231 − 6669)` to strip #v_ifrs_avoided/mo of consolidation double-counting; *(2) Equal-Weighted Median Primary Signals* prevent mega-caps (TSMC, Hon Hai, Delta) from drowning specialist bottlenecks after replacing smartphone-heavy MediaTek with TSMC-backed ASIC leader GUC (`3443`); and *(3) Sequential MoM & Random Walk Benchmarks* show NAND/module channels already cracked sequentially in #v_ym_max while stationary first-difference models (`ΔYoY`) beat Naive Random Walk by *#v_mu_acc_r2_rw* on Micron turning points.
]

= 1. Five-Layer Physical Stack Pulse (#v_ym_min–#v_ym_max, Equal-Weighted Median)
- *Layer 1 — Foundry, CoWoS Packaging, Equipment & Substrates (EW Median #v_l1_med_yoy YoY, #v_l1_mom MoM):* Anchored by TSMC (#v_tsmc_usd_b/mo, #v_tsmc_usd_yoy) plus CoWoS equipment specialists AllRing (`6187`, #v_allring_usd_yoy) and Scientech (`3131`), ABF substrates, and MPI probe cards.
- *Layer 2 — Pure-Play Server Silicon & Custom AI ASIC (#v_l2_med_yoy EW Median; #v_l2_usd_yoy USD-wt):* Zero smartphone dilution—combining ASPEED (`5274` BMC, #v_aspeed_usd_yoy), Alchip-KY (`3661`, #v_alchip_usd_yoy), and GUC (`3443`, #v_guc_usd_yoy).
- *Layer 3 — Ex-HBM Memory & Flash Channel Proxy (#v_l3_med_yoy YoY, #v_l3_mom MoM):* Explicitly excludes HBM (Korea/US). While YoY remains extreme, *sequential USD MoM already turned negative* in flash controllers and modules.
- *Layer 4 — AI Server & Rack ODMs (#v_l4_med_yoy EW Median, #v_l4_mom MoM, IFRS De-Consolidated):* Uses `Wistron_ex_Wiwynn + Wiwynn` alongside Quanta, Inventec, and Hon Hai—eliminating #v_ifrs_avoided/mo of parent-subsidiary double-counting.
- *Layer 5 — Switching, CCL/PCB, Power, Rails & Cooling (#v_l5_med_yoy EW Median, #v_l5_mom MoM):* Captures pure AI rack bottlenecks including King Slide rails (`2059`, #v_kingslide_usd_yoy), Lotes sockets (`3533`), BizLink-KY AEC cables (`3665`), EMC CCL, Accton 800G switches, Delta power, and AVC/Auras liquid cooling.

#figure(
  image("figures/fig1_five_layer_pulse.svg", width: 100%),
  caption: [Equal-weighted median 3-month trailing USD YoY across 5 pure-play Taiwan AI stack layers (#v_ym_min–#v_ym_max, BIS `WS_XRU` FX-normalized).],
)

// ==================== PAGE 2 ====================
#pagebreak()
= 2. Sequential Turning Points: Flash Channels Cracked in #v_ym_max Before Dec 7 Spot
Relying solely on lagging YoY growth hides inflections behind low prior-year bases. Adding causal *USD MoM %* and *MoM vs. trailing 5-year seasonal norm* immediately sharpens the bridge to `open-memory-panel` (`v1.2.0`), which flagged a `-20.5% WoW` crash in TrendForce `512Gb TLC NAND` wafer spot on Dec 7, 2026:

- *Sequential Flash/Module Deceleration Already Appeared in #v_ym_max:* On a sequential USD basis, retail/module distributor ADATA (`3260`) fell *#v_adata_mom* (`-17.9 pp` vs. 5-year November seasonal median) and fabless SSD controller leader Phison (`8299`) fell *#v_phison_mom* (`-4.7 pp` vs. 5-year norm), pulling the NAND controller/module sub-stack to *#v_nand_ctrl_mom* MoM (`-11.3 pp` vs. seasonal norm). NOR/ROM supplier Macronix (`2337`, excluded from 3D TLC tests) also fell #v_macronix_mom.
- *Ex-HBM DRAM Fabs Held Firm:* Over the exact same month, commodity DRAM fabs Nanya Tech (`2408`, *#v_nanya_mom*) and Winbond (`2344`, *#v_winbond_mom*) held sequential revenue flat-to-up (*#v_dram_fab_mom* sub-stack MoM)—corroborating the DRAM-vs-NAND split *before* December spot headlines hit.

#figure(
  image("figures/fig2_sequential_memory_movers.svg", width: 100%),
  caption: [Left: #v_ym_max sequential USD MoM % vs. 5-year seasonal norm across Taiwan's Ex-HBM memory chain. Right: Top 12 pure-play movers across all 29 suppliers (USD YoY).],
)

#v(3pt)
#table(
  columns: (2.2fr, 0.55fr, 0.9fr, 0.85fr, 0.85fr, 1.0fr),
  stroke: 0.45pt + rgb("#cbd5e1"),
  fill: (x, y) => if y == 0 { rgb("#f1f5f9") } else if calc.odd(y) { rgb("#ffffff") } else { rgb("#fafaf9") },
  inset: 4.8pt,
  align: (left, center, right, right, right, right),
  [*Stack Layer / Sub-Stack (#v_ym_max)*], [*N*], [*EW Med YoY*], [*EW Med MoM*], [*Dedup USD YoY*], [*Key Bottleneck Anchor*],
  [Layer 1 · Foundry, CoWoS Equip & Substrates], [7], [*#v_l1_med_yoy*], [#v_l1_mom], [#v_l1_usd_yoy], [TSMC / AllRing / Scientech],
  [Layer 2 · Pure Server Silicon & AI ASIC], [3], [*#v_l2_med_yoy*], [#v_l2_mom], [#v_l2_usd_yoy], [ASPEED / Alchip / GUC],
  [Layer 3 · Ex-HBM Memory & Flash Proxy], [5], [*#v_l3_med_yoy*], [#v_l3_mom], [#v_l3_usd_yoy], [DRAM #v_dram_fab_mom vs NAND #v_nand_ctrl_mom],
  [Layer 4 · AI Rack ODMs *(IFRS Dedup)*], [5], [*#v_l4_med_yoy*], [#v_l4_mom], [#v_l4_usd_yoy], [Wiwynn + Wistron ex-Wiwynn],
  [Layer 5 · Switching, PCB, Power, Rails & Cool], [9], [*#v_l5_med_yoy*], [#v_l5_mom], [#v_l5_usd_yoy], [King Slide / EMC / Accton / BizLink],
  [*All-29 Composite (IFRS De-Consolidated)*], [*29*], [*#v_all_med_yoy*], [*#v_all_med_mom*], [*#v_all_usd_yoy*], [*Dedup #v_all_usd_b/mo*],
)

#v(4pt)
#warnbox(title: "Honest Scope Boundaries (What This Panel Does and Does Not Measure)")[
  *(1) Geographic Scope:* 100% Taiwan TWSE/TPEx filings—excludes Korea HBM (SK hynix/Samsung, `~80%` of HBM), Japan SPE/substrates (Ibiden/Advantest), and Mainland 800G opticals (Innolight/Eoptolink). *(2) Revenue = Price × Volume:* Monthly MOPS prints blend ASP shifts with unit shipments rather than isolating physical units. *(3) Discretionary Monitor:* The 29 names were selected ex-post as leading AI hardware bellwethers—valid for institutional monitoring and inflection analysis, *not* a survivorship-free systematic equity backtest universe.
]

// ==================== PAGE 3 ====================
#pagebreak()
= 3. Bitemporal SEC EDGAR XBRL & Honest Random Walk Benchmarks
Every U.S. anchor (`MSFT`, `GOOGL`, `AMZN`, `META`, `NVDA`, `MU`, `AMD`) is ingested directly from SEC EDGAR `companyfacts` using a *bitemporal de-cumulator*: PIT models consume strictly *as-first-filed* values (`first_filed`, isolating #v_sec_restatements historical restatements so 2-year-later revisions never leak backward) and normalize #v_sec_14w_cnt 14-week (98-day) fiscal quarters (`× 91 / period_days`, removing `+7.7%` calendar distortion in `MU 2026Q3`).

In #v_b4_latest_cq, Big-4 Cash CapEx reached *#v_b4_cash_q* (#v_b4_cash_yoy YoY) plus *#v_b4_lease_q* in finance-lease ROU additions (*#v_b4_tot_q* total; TTM *#v_b4_ttm_tot* = #v_b4_ttm_cash cash + #v_b4_ttm_leases leases).

#figure(
  image("figures/fig3_pit_nowcast_capex.svg", width: 100%),
  caption: [Left: Audited Big-4 quarterly Cash CapEx + Finance Lease ROU additions via SEC EDGAR XBRL. Right: Bitemporal PIT stationary first-difference model (`MU ΔYoY` vs. Naive Random Walk `ΔYoY = 0`), beating RW by #v_mu_acc_r2_rw.],
)

#v(3pt)
#table(
  columns: (2.2fr, 0.72fr, 0.72fr, 0.78fr, 0.95fr, 0.65fr, 0.68fr),
  stroke: 0.45pt + rgb("#cbd5e1"),
  fill: (x, y) => if y == 0 { rgb("#f1f5f9") } else if calc.odd(y) { rgb("#ffffff") } else { rgb("#fafaf9") },
  inset: 4.5pt,
  align: (left, right, right, right, right, right, right),
  [*Strict Bitemporal PIT Model (Zero Leakage)*], [*CT $R^2$*], [*RW $R^2$*], [*$R^2$ vs RW*], [*MAE / RW*], [*DM $t$*], [*Lead\* *],
  [*MU 91d Rev Inflection (`ΔYoY`)*], [0.546], [-0.043], [*#v_mu_acc_r2_rw*], [#v_mu_acc_mae / #v_mu_acc_rw_mae], [*#v_mu_acc_dm*], [#v_mu_acc_lead],
  [Big-4 Cash CapEx Levels (`YoY`)], [#v_cap_lvl_r2], [#v_cap_lvl_rw_r2], [#v_cap_lvl_vs_rw], [#v_cap_lvl_mae / #v_cap_lvl_rw_mae], [#v_cap_lvl_dm], [#v_cap_lvl_lead],
  [Big-4 Cash CapEx Inflection (`ΔYoY`)], [-0.025], [0.035], [#v_cap_acc_r2_rw], [10.2 / 9.6 pp], [-0.27], [#v_cap_lvl_lead],
  [NVDA 91d Rev Levels *(neg. control)*], [-0.181], [0.650], [#v_nvda_r2_rw], [62.5 / 31.7 pp], [-1.81], [46d],
)
#text(font: sans_font, size: 7.0pt, fill: rgb("#64748b"))[\*Lead days are measured to SEC 10-Q/10-K filings; 8-K earnings releases typically arrive 1–14 days earlier, narrowing tradable lead.]

#v(4pt)
#keybox(title: "Why Benchmarking Against Naive Random Walk Matters (and What Actually Works)")[
  Because YoY growth rates are strongly autocorrelated, reporting raw levels $R^2$ alone can mask a persistence mirage. Benchmarking strictly against Naive Random Walk (`ŷ_t = y_{t-1}` for levels; `0` for `ΔYoY`) with Campbell-Thompson expanding means and training-set causality (`max(train.us_filed_at) < test.tw_published_at`) yields three clear institutional conclusions:
  - *Genuine Turning-Point Signal (`MU ΔYoY`):* Stationary first-differences beat Naive RW cleanly (*$R^2$ vs RW = #v_mu_acc_r2_rw*, MAE #v_mu_acc_mae vs. #v_mu_acc_rw_mae, $r$ = #v_mu_acc_corr), capturing cycle inflections even though Taiwan lacks HBM.
  - *Big-4 CapEx Levels Roughly Tie Persistence:* Removing MediaTek and IFRS double-counting lifted Big-4 levels from losing to RW to slightly ahead (*#v_cap_lvl_vs_rw*, DM $t$ = #v_cap_lvl_dm), while quarterly CapEx acceleration (`ΔYoY`) does not linearly beat RW due to cash-timing lags—so Big-4 read-throughs are framed strictly as *indicative monitors*, not trading signals.
  - *Fail-Closed Suppression on NVDA:* Because single-name 2023 Hopper share capture breaks linear aggregation (*$R^2$ vs RW = #v_nvda_r2_rw*), *any live NVDA forecast is automatically suppressed*.
]

#warnbox(title: "Dynamic Rolling Read-Throughs (Zero Hardcoded Dates)")[
  Using Micron's dynamically derived 3M fiscal window (#raw(v_live_mu_win)), the stationary acceleration model implies a *#v_live_mu_delta* QoQ YoY deceleration (implied MU YoY *#v_live_mu_yoy*). On #v_live_cq (#raw(v_live_months), dedicated 2M QTD OLS), Taiwan AI Core QTD (#v_live_x_yoy) maps to *#v_live_b4_ols* indicative Big-4 Cash CapEx vs. Naive RW *#v_live_b4_rw* (monitor against hyperscaler management guidance).
]

// ==================== PAGE 4 ====================
#pagebreak()
= 4. Hardened Data-Engineering & Accounting Safeguards
Our zero-dependency audit compiler (`scripts/audit_and_build.py`) enforces fail-closed gates on every CI run and surfaces four non-obvious data traps automatically:

1. *IFRS 10 De-Consolidation & Pre-IPO Hygiene:* Explicitly derives `3231_EX_6669 = Wistron − Wiwynn` (strictly positive every month, removing #v_ifrs_avoided/mo of consolidation overlap in #v_ym_max) and excludes Wiwynn's 14 pre-IPO rows (`<2019-03`) from historical composites. Note that summing *vertical* supply-chain layers (foundry → substrate → ODM) still reflects gross billings across stages rather than value-added GDP, which is why *equal-weighted median* is the primary layer metric.
2. *Holiday-Adjusted Filing Calendar & CNY Pooling:* Embeds Taiwan FSC statutory filing extensions for National Day (`Oct 10`), Lunar New Year (`Feb 15–17`), and Dragon Boat/Mid-Autumn collisions (2018–2027), never mistaking TWSE OpenAPI pull dates for filing dates. Automated Jan+Feb CNY pooling catches single-month swings up to *#v_cny_worst_dist* (#v_cny_worst_yr: Jan #v_cny_worst_jan vs. Feb #v_cny_worst_feb vs. pooled *#v_cny_worst_pool*).
3. *BIS `WS_XRU` FX Translation Wedge:* Separates currency translation from USD demand. Peak TWD depreciation tailwind inflated TWD YoY by *#v_fx_max_pos_pp* (#v_fx_max_pos_ym), peak appreciation shaved *#v_fx_max_neg_pp* (#v_fx_max_neg_ym), and latest #v_ym_max wedge is *#v_fx_latest_pp*.
4. *Bitemporal SEC XBRL Integrity & MOPS Revisions:* Isolated #v_sec_restatements historical SEC restatements, normalized #v_sec_14w_cnt 14-week quarters, stitched #v_sec_tag_switches XBRL tag switches (max FY 4-quarter recon error *#v_sec_max_err*), quarantined ASE (`3711`)'s pre-operating incorporation month (`2018-04`, rev=0), flagged #v_yoy_rev_flags MOPS base-year revisions and #v_ytd_flags YTD adjustments, and surfaced incomplete SEC CapEx disclosures explicitly (`NVDA FY23`).

#figure(
  image("figures/fig4_audit_catches.svg", width: 100%),
  caption: [Left: Single-month Jan/Feb CNY distortion vs. audited Jan+Feb pooled USD YoY (2019–2026). Right: Monthly TWD vs. USD FX translation wedge via BIS `WS_XRU`.],
)

= 5. Deterministic Zero-Diff CI/CD, Data Contracts & Licensing
- *Completeness & Anti-Corruption Gates:* `fetch_mops.py` validates HTML table headers on all three buckets (`sii/_0`, `sii/_1` KY, `otc/_0`) and refuses to write or overwrite any monthly CSV unless full expected ticker coverage (`29/29`) is present.
- *Decoupled Two-Job GitHub Actions (`.github/workflows/monthly_pulse.yml`):* Job 1 (`etl-audit`) strips wall-clock timestamps from data files and commits to `main` *only* when semantic `data/` or `datapackage.json` SHA-256 hashes change—eliminating empty binary repo churn. Job 2 (`render-and-deploy-pages`) independently compiles charts and EN/ZH Typst PDFs with pinned `requirements.txt` and deploys `./site` to GitHub Pages.
- *Schema Contracts & Dual Licensing:* Publishes a Frictionless `datapackage.json` schema contract + optional typed Parquet exports under *MIT (code)* + *CC BY 4.0 (curated datasets)* with BIS non-endorsement and TWSE/SEC statutory attributions.

#v(3pt)
#block(
  fill: rgb("#f8fafc"),
  stroke: 0.5pt + rgb("#cbd5e1"),
  inset: 7.5pt,
  radius: 3pt,
  width: 100%,
)[
  #set text(font: sans_font, size: 7.6pt, fill: rgb("#334155"))
  *Open Resources:* Dashboard & CSVs: `https://ryanh-notes.github.io/open-taiwan-ai-pulse/` · Code & Schema: `https://github.com/ryanh-notes/open-taiwan-ai-pulse` · Companion Price Panel: `https://ryanh-notes.github.io/open-memory-panel/` · Updates: `https://x.com/ryanh_notes`. *100% public statutory data (TWSE/MOPS, BIS, SEC EDGAR). BIS does not endorse this work. Informational research only—not investment advice.*
]
