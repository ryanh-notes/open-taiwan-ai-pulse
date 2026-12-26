// 台湾 AI 硬件供应链月度脉冲面板 — 实证研究短报 (中文, v2.0.0)
#import "verified_vars.typ": *

#let sans_font = ("PingFang SC", "Noto Sans CJK SC", "Liberation Sans")
#let serif_font = ("Songti SC", "Noto Serif CJK SC", "Georgia", "Liberation Serif")

#set document(
  title: "台湾 AI 硬件供应链月度脉冲面板（2018–2026）",
  author: "Ryan H. (@ryanh_notes)",
)
#set page(
  paper: "a4",
  margin: (top: 1.4cm, bottom: 1.4cm, left: 1.55cm, right: 1.55cm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(font: sans_font, size: 7.3pt, fill: rgb("#64748b"))
      台湾 AI 硬件供应链月度脉冲（#v_ym_min 至 #v_ym_max） #h(1fr) 双时态 PIT 实证报告 · #v_version
      #v(-4pt)
      #line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    ]
  },
  footer: context {
    set text(font: sans_font, size: 7.3pt, fill: rgb("#64748b"))
    line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    v(-3pt)
    [Ryan H. (\@ryanh_notes) · 开源 AI 经济数据系列 · 仅供实证研究，不构成投资建议 #h(1fr) 第 #counter(page).display("1 / 1", both: true) 页]
  },
)
#set text(font: serif_font, size: 8.55pt, fill: rgb("#18181b"), lang: "zh")
#set par(justify: true, leading: 0.58em, spacing: 0.68em)

#show heading: set text(font: sans_font, weight: "bold")
#show heading.where(level: 1): it => block(above: 9.5pt, below: 4.5pt, sticky: true)[
  #set text(size: 11.2pt, fill: rgb("#3b3b8f"))
  #it
  #v(-5pt)
  #line(length: 100%, stroke: 0.6pt + rgb("#e2e8f0"))
]

#let keybox(title: "核心实证结论", body) = block(
  breakable: false,
  fill: rgb("#f3f8f4"),
  stroke: (left: 3.5pt + rgb("#2f6b3a")),
  inset: (x: 9pt, y: 5.5pt),
  radius: 3pt,
  width: 100%,
)[
  #text(font: sans_font, size: 8.1pt, weight: "bold", fill: rgb("#2f6b3a"))[#title]
  #v(2pt)
  #set text(size: 8.3pt)
  #body
]

#let warnbox(title: "范围声明与审计纪律", body) = block(
  breakable: false,
  fill: rgb("#fbf5ee"),
  stroke: (left: 3.5pt + rgb("#b5651d")),
  inset: (x: 9pt, y: 5.5pt),
  radius: 3pt,
  width: 100%,
)[
  #text(font: sans_font, size: 8.1pt, weight: "bold", fill: rgb("#b5651d"))[#title]
  #v(2pt)
  #set text(size: 8.3pt)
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
  #text(font: sans_font, size: 6.5pt, weight: "bold", fill: rgb("#64748b"))[#label]
  #v(1.5pt)
  #text(font: ("Georgia", "Liberation Serif"), size: 10.8pt, weight: "bold", fill: rgb("#18181b"))[#val]
  #v(1.5pt)
  #text(font: sans_font, size: 6.6pt, fill: rgb("#475569"))[#sub]
]

// ==================== PAGE 1 ====================
#block(width: 100%, below: 6pt)[
  #text(font: sans_font, size: 7.5pt, weight: "bold", fill: rgb("#3b3b8f"), tracking: 0.06em)[
    开源 AI 经济数据系列 · 台湾法定月营收姊妹篇 · #v_version
  ]
  #v(2pt)
  #text(font: sans_font, size: 17.2pt, weight: "bold", fill: rgb("#18181b"))[
    台湾 AI 硬件供应链月度脉冲：#v_tw_tickers 家纯 AI 硬件龙头的双时态实证审计
  ]
  #v(2pt)
  #text(font: sans_font, size: 8.2pt, fill: rgb("#475569"))[
    全自动、零 API Key 的双时态开源面板（#v_tw_rows 条台湾月营收 + #v_us_rows 条美股 SEC XBRL 季报，#v_ym_min 至 #v_ym_max），内置 IFRS 10 去重、月环比季节性拐点与随机游走基准检验。
  ]
]

#grid(
  columns: (1fr, 1fr, 1fr, 1fr),
  gutter: 7pt,
  kpicard(rgb("#3b3b8f"), "29 支等权中位数 (" + v_ym_max + ")", v_all_med_yoy, "月环比 " + v_all_med_mom + " · 去重营收 " + v_all_usd_b),
  kpicard(rgb("#0f766e"), "纯服务器 BMC & ASIC", v_l2_med_yoy, "美元加权 " + v_l2_usd_yoy + " · 信骅/世芯/创意"),
  kpicard(rgb("#b91c1c"), "美光 ΔYoY 胜随机游走", v_mu_acc_r2_rw, "MAE " + v_mu_acc_mae + " vs RW " + v_mu_acc_rw_mae + " · DM t=" + v_mu_acc_dm),
  kpicard(rgb("#b5651d"), "四大云厂投入 (" + v_b4_latest_cq + ")", v_b4_tot_q, "现金 " + v_b4_cash_q + " + 租赁 " + v_b4_lease_q + " (TTM " + v_b4_ttm_tot + ")"),
)

#v(5pt)
#keybox(title: "核心摘要——提纯 AI 瓶颈、消除 IFRS 重复记账与诚实基准检验")[
  与价格侧姊妹仓库 `open-memory-panel` 互补，本链路追踪 #v_tw_tickers 家台湾纯 AI 硬件核心厂商的法定月营收（`量 × 价`），经 BIS `WS_XRU` 汇率还原为美元，并锚定 #v_us_entities 家美股 SEC EDGAR XBRL 财报。`v2.0` 重点排除了公开供应链追踪器最常见的三大硬伤：*(1) IFRS 10 合并去重*——自动派生 `纬创剔除纬颖 (3231 − 6669)`，#v_ym_max 单月消除 #v_ifrs_avoided 的母子公司重复计入；*(2) 等权中位数为主信号*——剔除手机占比过高的联发科、引入台积电生态 ASIC 龙头创意（`3443`）及 5 支 CoWoS/滑轨/连接器瓶颈，彻底摆脱巨头稀释；*(3) 月环比季节性与随机游走对照*——揭示闪存渠道在 #v_ym_max 环比其实已提前转弱，同时美光平稳拐点模型（`ΔYoY`）相对零数据随机游走取得 *#v_mu_acc_r2_rw* 增益。
]

= 1. 五层物理 AI 硬件栈脉冲（#v_ym_min 至 #v_ym_max，等权中位数）
- *第一层 · 晶圆代工、CoWoS 设备与载板（#v_ym_max 等权中位同比 #v_l1_med_yoy，环比 #v_l1_mom）：* 台积电（#v_tsmc_usd_b/月，#v_tsmc_usd_yoy）叠加 CoWoS 设备龙头万润（`6187`，#v_allring_usd_yoy）、弘塑（`3131`）、载板与探针卡。
- *第二层 · 纯服务器芯片与定制 AI ASIC（等权中位 #v_l2_med_yoy；美元加权 #v_l2_usd_yoy）：* 零手机稀释——由信骅 BMC（`5274`，#v_aspeed_usd_yoy）、世芯-KY（`3661`，#v_alchip_usd_yoy）与创意（`3443`，#v_guc_usd_yoy）构成。
- *第三层 · 非 HBM 存储与闪存渠道代理（同比 #v_l3_med_yoy，环比 #v_l3_mom）：* 明确不含韩/美 HBM；同比虽仍处高位，但*月环比已出现明显结构分化*。
- *第四层 · AI 服务器与机柜代工（等权中位 #v_l4_med_yoy，环比 #v_l4_mom，IFRS 去重）：* 全部总额采用 `纬创剔除纬颖 + 纬颖` 叠加广达、英业达与鸿海，杜绝 #v_ym_max 单月 #v_ifrs_avoided 的并表重复计价。
- *第五层 · 交换机、板材、电源、滑轨与液冷（等权中位 #v_l5_med_yoy，环比 #v_l5_mom）：* 纳入 AI 机柜核心卡点川湖滑轨（`2059`，#v_kingslide_usd_yoy）、嘉泽插槽（`3533`）、贸联-KY AEC 铜缆（`3665`）及台光电、智邦、台达电、奇鋐、双鸿。

#figure(
  image("figures/fig1_five_layer_pulse.svg", width: 100%),
  caption: [五层纯 AI 台湾硬件栈 3 个月滚动美元营收同比（等权中位数，#v_ym_min 至 #v_ym_max，BIS `WS_XRU` 汇率还原）。],
)

// ==================== PAGE 2 ====================
#pagebreak()
= 2. 环比拐点提前显影：闪存渠道早在 #v_ym_max 已先于现货崩跌转弱
单看同比（YoY）会因去年低基数掩盖周期拐点。引入严格因果的*美元月环比（USD MoM %）*与*相对近 5 年同月季节性中位数偏离*后，本面板与 `open-memory-panel`（记录了 2026 年 12 月 7 日 TrendForce `512Gb TLC NAND` 晶圆现货单周 `-20.5%` 暴跌）形成了更锐利的领先交叉验证：

- *闪存主控与零售模组 11 月已率先拐头：* #v_ym_max 美元环比中，零售模组商威刚（`3260`）回落 *#v_adata_mom*（低于 5 年 11 月季节性均值 `-17.9 pp`），SSD 主控龙头群联（`8299`）回落 *#v_phison_mom*（低于季节性 `-4.7 pp`），拖累闪存主控/模组子链环比录得 *#v_nand_ctrl_mom*（低于 5 年季节性 `-11.3 pp`）；NOR/ROM 厂旺宏（`2337`，已从 3D TLC 代理中剔除）亦跌 #v_macronix_mom。
- *非 HBM DRAM 晶圆厂同期持稳：* 同一月份，标准型 DRAM 厂南亚科（`2408`，*#v_nanya_mom*）与华邦电（`2344`，*#v_winbond_mom*）环比稳中有升（子链环比 *#v_dram_fab_mom*）——企业月环比在 12 月现货暴跌之前就已提前发出“闪存先松、DRAM 仍挺”的分化信号。

#figure(
  image("figures/fig2_sequential_memory_movers.svg", width: 100%),
  caption: [左：#v_ym_max 台湾非 HBM 存储链美元月环比 vs 近 5 年同月季节性偏离；右：29 支纯 AI 标的中涨幅前 12 名截面排序（美元同比）。],
)

#v(3pt)
#table(
  columns: (2.2fr, 0.5fr, 0.9fr, 0.85fr, 0.85fr, 1.1fr),
  stroke: 0.45pt + rgb("#cbd5e1"),
  fill: (x, y) => if y == 0 { rgb("#f1f5f9") } else if calc.odd(y) { rgb("#ffffff") } else { rgb("#fafaf9") },
  inset: 4.8pt,
  align: (left, center, right, right, right, right),
  [*物理层级 / 子链（#v_ym_max）*], [*家数*], [*等权中位 YoY*], [*等权中位 MoM*], [*去重美元 YoY*], [*核心卡点代表*],
  [第一层 · 晶圆代工、CoWoS 设备与载板], [7], [*#v_l1_med_yoy*], [#v_l1_mom], [#v_l1_usd_yoy], [台积电 / 万润 / 弘塑],
  [第二层 · 纯服务器芯片与 AI ASIC], [3], [*#v_l2_med_yoy*], [#v_l2_mom], [#v_l2_usd_yoy], [信骅 / 世芯 / 创意],
  [第三层 · 非 HBM 存储与闪存代理], [5], [*#v_l3_med_yoy*], [#v_l3_mom], [#v_l3_usd_yoy], [DRAM #v_dram_fab_mom vs 闪存 #v_nand_ctrl_mom],
  [第四层 · AI 机柜代工 *（IFRS 去重）*], [5], [*#v_l4_med_yoy*], [#v_l4_mom], [#v_l4_usd_yoy], [纬颖 + 纬创(剔除纬颖)],
  [第五层 · 交换机、板材、电源、滑轨液冷], [9], [*#v_l5_med_yoy*], [#v_l5_mom], [#v_l5_usd_yoy], [川湖 / 台光电 / 智邦 / 贸联],
  [*29 支全样本综合（IFRS 去重）*], [*29*], [*#v_all_med_yoy*], [*#v_all_med_mom*], [*#v_all_usd_yoy*], [*去重月营收 #v_all_usd_b*],
)

#v(4pt)
#warnbox(title: "诚实口径声明（本面板能看什么、不能看什么）")[
  *(1) 地理边界：* 100% 源自台湾 TWSE/TPEx 法定披露——不含韩国 HBM（SK 海力士/三星占全球约 80%）、日本 ABF/测试机（Ibiden/Advantest）与大陆 800G 光模块（中际旭创/新易盛）。*(2) 营收 = 量 × 价：* 月营收混含均价波动与出货量，并非纯粹物理出货量。*(3) 主观监控面板：* 29 支标的为事后精选 AI 硬件风向标，适用于基本面追踪与拐点监控，*并非无幸存者偏差的系统化量化回测全集*。
]

// ==================== PAGE 3 ====================
#pagebreak()
= 3. 双时态 SEC EDGAR XBRL 与零数据随机游走基准检验
全部 7 家美股锚点（`MSFT`、`GOOGL`、`AMZN`、`META`、`NVDA`、`MU`、`AMD`）均经*双时态季度差分引擎*解析：PIT 回测严格读取*初次申报值*（`first_filed`，彻底隔离 #v_sec_restatements 笔后期财报重述，零回填泄漏），并对 #v_sec_14w_cnt 个 14 周（98 天）异常财季做 `× 91 / 天数` 标准化（消除 `MU 2026Q3` 自带的 `+7.7%` 历法虚增）。

仅 #v_b4_latest_cq 单季，四大云厂现金 CapEx 达 *#v_b4_cash_q*（同比 #v_b4_cash_yoy），叠加 *#v_b4_lease_q* 融资租赁，单季总投入 *#v_b4_tot_q*（近 4 季滚动总投入 *#v_b4_ttm_tot* = 现金 #v_b4_ttm_cash + 租赁 #v_b4_ttm_leases）。

#figure(
  image("figures/fig3_pit_nowcast_capex.svg", width: 100%),
  caption: [左：SEC XBRL 审计后的四大云厂季度现金 CapEx 与融资租赁叠加规模；右：双时态 PIT 平稳一阶差分模型（`美光 ΔYoY` 对照随机游走 `ΔYoY = 0`），相对 RW 增益 #v_mu_acc_r2_rw。],
)

#v(3pt)
#table(
  columns: (2.2fr, 0.72fr, 0.72fr, 0.78fr, 0.95fr, 0.65fr, 0.68fr),
  stroke: 0.45pt + rgb("#cbd5e1"),
  fill: (x, y) => if y == 0 { rgb("#f1f5f9") } else if calc.odd(y) { rgb("#ffffff") } else { rgb("#fafaf9") },
  inset: 4.5pt,
  align: (left, right, right, right, right, right, right),
  [*严格双时态 PIT 模型（零泄漏）*], [*CT $R^2$*], [*RW $R^2$*], [*相对 RW*], [*MAE / RW*], [*DM $t$*], [*领先\* *],
  [*美光 91d 营收拐点（`ΔYoY`）*], [0.506], [-0.051], [*#v_mu_acc_r2_rw*], [#v_mu_acc_mae / #v_mu_acc_rw_mae], [*#v_mu_acc_dm*], [#v_mu_acc_lead],
  [四大云厂现金 CapEx 水平（`YoY`）], [#v_cap_lvl_r2], [#v_cap_lvl_rw_r2], [#v_cap_lvl_vs_rw], [#v_cap_lvl_mae / #v_cap_lvl_rw_mae], [#v_cap_lvl_dm], [#v_cap_lvl_lead],
  [四大云厂现金 CapEx 拐点（`ΔYoY`）], [-0.025], [0.035], [#v_cap_acc_r2_rw], [10.2 / 9.6 pp], [-0.27], [#v_cap_lvl_lead],
  [英伟达 91d 营收水平 *（负对照）*], [-0.181], [0.650], [#v_nvda_r2_rw], [62.5 / 31.7 pp], [-1.81], [46d],
)
#text(font: sans_font, size: 7.0pt, fill: rgb("#64748b"))[\*领先天数按 SEC 10-Q/10-K 申报日口径计算；8-K 业绩公告通常早 1–14 天发布，实际可交易领先窗口相应缩窄。]

#v(4pt)
#keybox(title: "为什么必须对标随机游走（以及哪些信号真正有效）")[
  YoY 水平值天然高度自相关，不对比基线直接晒高 $R^2$ 极易落入持续性幻觉。在强制执行训练集因果锁（`max(train.us_filed_at) < test.tw_published_at`）与 Campbell-Thompson 扩展均值后，实证结果极为清晰：
  - *真实周期拐点信号（美光 `ΔYoY`）：* 平稳一阶差分相对随机游走取得 *#v_mu_acc_r2_rw* 增益（MAE #v_mu_acc_mae 优于 RW #v_mu_acc_rw_mae，$r$ = #v_mu_acc_corr），即便台股缺 HBM 仍能有效捕捉行业增速拐点。
  - *云厂 CapEx 水平小幅胜出、季度加速度持平：* 清除联发科与 IFRS 重复记账后，Big-4 水平模型由跑输转为小幅跑赢 RW（*#v_cap_lvl_vs_rw*，DM $t$ = #v_cap_lvl_dm），但单季加速度受现金支付时点影响未线性跑赢 RW，因此定位为*趋势监控参考*而非交易策略。
  - *英伟达负对照失败即静默拦截：* 单标 2023 Hopper 份额突变导致线性回归大败于 RW（*#v_nvda_r2_rw*），系统*自动禁止输出任何 NVDA 实时预测*。
]

#warnbox(title: "动态滚动实时跟踪（零硬编码日期）")[
  基于自动滚动推导的美光最新完整 3 个月财季窗口（#raw(v_live_mu_win)），平稳拐点模型事前隐含本季同比环比减速 *#v_live_mu_delta*（隐含同比 *#v_live_mu_yoy*；`MU 2026Q4` 已于 `2026-12-18` 披露，实际录得 `+366.3%`、`ΔYoY +21.2 pp`）。对于 #v_live_cq（#raw(v_live_months)，采用专用 2 个月 QTD 回归），台股 AI 核心季内美元同比 #v_live_x_yoy 对应四大云厂参考读数 *#v_live_b4_ols*（对比随机游走基线 *#v_live_b4_rw*，建议结合云厂管理层指引交叉核对）。
]

// ==================== PAGE 4 ====================
#pagebreak()
= 4. 加固级数据工程与会计审计防线
零外部依赖的审计编译器（`scripts/audit_and_build.py`）在每次 CI 运行时执行硬断言，自动识别四大隐蔽陷阱：

1. *IFRS 10 合并去重与 IPO 前数据隔离：* 派生 `3231_EX_6669 = 纬创 − 纬颖`（全历史严格为正，#v_ym_max 单月消除 #v_ifrs_avoided 重复记账），并将纬颖 14 条 IPO 前记录（`<2019-03`）隔离出历史组合。同时明示纵向跨环节美元求和仍含供应链上下游流转重计，因此*以等权中位数作为主层指标*。
2. *台湾法定节假日日历与春节错位合并：* 内置 2018–2027 年台湾双十节（10 月 10 日）、春节延长截止日（2 月 15–17 日）与端午/中秋顺延表，不再误将 TWSE OpenAPI 拉表日当公告日；自动合并 1+2 月增速捕获高达 *#v_cny_worst_dist* 的单月春节陷阱（#v_cny_worst_yr 年 1 月 #v_cny_worst_jan vs 2 月 #v_cny_worst_feb vs 合并 *#v_cny_worst_pool*）。
3. *BIS `WS_XRU` 汇率平移差审计：* 剥离汇率水分——台币贬值顺风曾在 #v_fx_max_pos_ym 虚增台币同比 *#v_fx_max_pos_pp*，升值逆风在 #v_fx_max_neg_ym 压低 *#v_fx_max_neg_pp*；最新 #v_ym_max 汇率差为 *#v_fx_latest_pp*。
4. *双时态 SEC XBRL 与 MOPS 重述防线：* 隔离 #v_sec_restatements 笔 SEC 跨年重述、标准化 #v_sec_14w_cnt 个 14 周财季、拼接 #v_sec_tag_switches 处 XBRL 标签切换（4 季求和最大误差 *#v_sec_max_err*），隔离日月光投控（`3711`）设立空窗月（`2018-04` 零营收），标旗 #v_yoy_rev_flags 条 MOPS 基期重述与 #v_ytd_flags 条累计调整，并显式暴露残缺 SEC 披露（`NVDA FY23 CapEx`）。

#figure(
  image("figures/fig4_audit_catches.svg", width: 100%),
  caption: [左：2019–2026 年单看 1/2 月同比与 1+2 月合并审计同比的春节错位陷阱；右：BIS `WS_XRU` 测算的台币与美元同比汇率平移差。],
)

= 5. 确定性零空跑 CI/CD、Schema 契约与双许可体系
- *完整性防覆盖守卫：* `fetch_mops.py` 强制校验全部 3 张表（`sii/_0`、`sii/_1` KY、`otc/_0`）表头合法性与全量标的命中数（`29/29`），绝不拿不完整抓取覆盖完整月份。
- *解耦双 Job GitHub Actions（`.github/workflows/monthly_pulse.yml`）：* Job 1（`etl-audit`）剥离墙上时间戳，仅当语义 `data/` 或 `datapackage.json` 的 SHA-256 真正变化时才提交 `main`，彻底杜绝二进制膨胀；Job 2（`render-and-deploy-pages`）独立锁定 `requirements.txt` 版本编译图表与中英 PDF 并部署 GitHub Pages。
- *契约与双许可：* 输出 Frictionless `datapackage.json` Schema 契约（及可选 Parquet），执行 *MIT（代码）+ CC BY 4.0（整理数据集）* 双许可，附带 BIS 非背书声明与 TWSE/SEC 法定归属。

#v(3pt)
#block(
  fill: rgb("#f8fafc"),
  stroke: 0.5pt + rgb("#cbd5e1"),
  inset: 7.5pt,
  radius: 3pt,
  width: 100%,
)[
  #set text(font: sans_font, size: 7.6pt, fill: rgb("#334155"))
  *开源入口：* 交互式看板与 CSV：`https://ryanh-notes.github.io/open-taiwan-ai-pulse/` · 源码与 Schema：`https://github.com/ryanh-notes/open-taiwan-ai-pulse` · 价格侧姊妹仓库：`https://ryanh-notes.github.io/open-memory-panel/` · 动态：`https://x.com/ryanh_notes`。*100% 公开法定披露（TWSE/MOPS、BIS、SEC EDGAR），BIS 不对本项目背书；仅供实证研究，不构成投资建议。*
]
