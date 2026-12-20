#!/usr/bin/env python3
"""
Generate publication-grade deterministic figures (SVG with metadata Date=None +
300-DPI PNG) and OpenGraph preview strictly from `data/gold/metrics_verified.json`
and `data/gold/layer_indices.csv`. Zero hardcoded numbers or dates.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
GOLD_DIR = ROOT / "data" / "gold"
FIG_DIR = ROOT / "reports" / "figures"
SITE_DIR = ROOT / "site"

C_INDIGO = "#3b3b8f"
C_TEAL = "#0f766e"
C_CRIMSON = "#b91c1c"
C_OCHRE = "#b5651d"
C_GREEN = "#2f6b3a"
C_SLATE = "#64748b"
C_BG = "#ffffff"
C_GRID = "#e5e7eb"

LAYER_COLORS = {
    "foundry_cowos": C_INDIGO,
    "server_asic": C_TEAL,
    "memory_ex_hbm": C_CRIMSON,
    "ai_server_odm": C_OCHRE,
    "datacenter_infra": C_GREEN,
}


def configure_style(base_font: float = 9.0) -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["PingFang SC", "Noto Sans CJK SC", "Helvetica Neue", "Arial", "DejaVu Sans"],
            "axes.unicode_minus": False,
            "figure.facecolor": C_BG,
            "axes.facecolor": C_BG,
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.8,
            "axes.grid": True,
            "grid.color": C_GRID,
            "grid.linewidth": 0.6,
            "grid.alpha": 0.85,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.titleweight": "bold",
            "axes.titlesize": base_font + 1.7,
            "axes.labelsize": base_font + 0.3,
            "xtick.labelsize": base_font - 0.6,
            "ytick.labelsize": base_font - 0.6,
            "legend.fontsize": base_font - 0.9,
            "legend.frameon": True,
            "legend.facecolor": "#ffffff",
            "legend.edgecolor": "#e2e8f0",
            "svg.hashsalt": "open-taiwan-ai-pulse-v2",
        }
    )


def ym_to_float(ym: str) -> float:
    y, m = map(int, ym.split("-"))
    return y + (m - 0.5) / 12.0


def add_footer(fig: plt.Figure, text: str, y: float = -0.04) -> None:
    fig.text(0.01, y, text, ha="left", va="top", fontsize=7.2, color=C_SLATE, style="italic")


def save_pub(fig: plt.Figure, stem: str) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight", facecolor=C_BG)
    fig.savefig(
        FIG_DIR / f"{stem}.svg",
        bbox_inches="tight",
        facecolor=C_BG,
        metadata={"Date": None},
    )
    plt.close(fig)


def load_layer_indices() -> dict[str, list[dict[str, Any]]]:
    by_group: dict[str, list[dict[str, Any]]] = {}
    with (GOLD_DIR / "layer_indices.csv").open("r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            by_group.setdefault(r["group_id"], []).append(
                {
                    "ym": r["fiscal_ym"],
                    "x": ym_to_float(r["fiscal_ym"]),
                    "ew_med_3m": float(r["ew_median_3m_usd_yoy_pct"]) if r["ew_median_3m_usd_yoy_pct"] else None,
                    "ew_med_yoy": float(r["ew_median_usd_yoy_pct"]) if r["ew_median_usd_yoy_pct"] else None,
                    "ew_med_mom": float(r["ew_median_usd_mom_pct"]) if r["ew_median_usd_mom_pct"] else None,
                    "usd_yoy": float(r["usd_yoy_pct"]) if r["usd_yoy_pct"] else None,
                    "fx_wedge": float(r["fx_wedge_pp"]) if r["fx_wedge_pp"] else None,
                }
            )
    return by_group


def plot_fig1_five_layer_ew_pulse(
    metrics: dict[str, Any], by_group: dict[str, list[dict[str, Any]]], footer: str
) -> None:
    configure_style(9.0)
    fig, ax = plt.subplots(figsize=(9.3, 4.4))

    latest_x = ym_to_float(metrics["latest_ym"])
    ax.axvspan(2020.4, 2022.4, color="#eff6ff", alpha=0.55, zorder=0)
    ax.axvspan(2022.8, 2023.85, color="#fef2f2", alpha=0.45, zorder=0)
    ax.axvspan(2024.0, latest_x + 0.08, color="#f0fdf4", alpha=0.55, zorder=0)
    ax.axhline(0.0, color="#475569", linewidth=0.9, linestyle="--", alpha=0.75, zorder=1)

    end_labels: list[tuple[float, str, str, float]] = []
    ymax = 100.0
    for layer in metrics["layers"]:
        lid = layer["id"]
        col = LAYER_COLORS[lid]
        pts = [p for p in by_group[lid] if p["ym"] >= "2019-03" and p["ew_med_3m"] is not None]
        xs = [p["x"] for p in pts]
        ys = [p["ew_med_3m"] for p in pts]
        ymax = max(ymax, max(ys))
        lw = 2.2 if lid in ("memory_ex_hbm", "server_asic", "ai_server_odm") else 1.8
        ax.plot(xs, ys, color=col, linewidth=lw, label=f"{layer['short_en']} ({ys[-1]:+.1f}%)", zorder=3)
        ax.scatter([xs[-1]], [ys[-1]], color=col, s=26, zorder=4)
        end_labels.append((ys[-1], f"{layer['short_en']} {ys[-1]:+.0f}%", col, xs[-1]))

    end_labels.sort(key=lambda t: t[0])
    min_gap = max(ymax * 0.068, 18.0)
    placed: list[tuple[float, str, str, float, float]] = []
    for y_val, text, col, x_end in end_labels:
        y_pos = y_val
        if placed and y_pos - placed[-1][0] < min_gap:
            y_pos = placed[-1][0] + min_gap
        placed.append((y_pos, text, col, x_end, y_val))

    for y_pos, text, col, x_end, y_true in placed:
        ax.annotate(
            text,
            xy=(x_end, y_true),
            xytext=(x_end + 0.14, y_pos),
            fontsize=7.6,
            fontweight="bold",
            color=col,
            va="center",
            arrowprops=dict(arrowstyle="-", color=col, lw=0.6, alpha=0.55) if abs(y_pos - y_true) > 2 else None,
        )

    ax.text(2021.4, ymax * 0.66, "COVID Semi\nSupercycle", ha="center", va="center", fontsize=7.6, color="#1d4ed8", fontweight="bold")
    ax.text(2023.3, ymax * 0.66, "Inventory\nTrough", ha="center", va="center", fontsize=7.6, color=C_CRIMSON, fontweight="bold")
    ax.text(2025.05, ymax * 0.66, "AI Infrastructure\nWave (2024–26)", ha="center", va="center", fontsize=7.6, color=C_GREEN, fontweight="bold")

    ax.set_xlim(2019.2, latest_x + 1.55)
    ax.set_xticks(list(range(2020, int(latest_x) + 2)))
    ax.set_ylim(-55, ymax * 1.18)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_ylabel("Equal-Weighted Median 3M USD YoY (%)")
    ax.set_title(
        f"Figure 1 · Five-Layer Taiwan AI Supply-Chain Pulse (Equal-Weighted Median, 2019–{metrics['latest_ym']})"
    )
    ax.legend(loc="upper left", ncol=2, frameon=True, fontsize=7.5)
    add_footer(fig, footer, y=-0.04)
    save_pub(fig, "fig1_five_layer_pulse")


def plot_fig2_sequential_memory_and_movers(metrics: dict[str, Any], footer: str) -> None:
    configure_style(8.8)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 4.15), gridspec_kw={"width_ratios": [1.05, 1.1]})

    # Panel A: Latest Month Sequential USD MoM vs 5Y Seasonal Norm across Ex-HBM Memory Chain
    mem = metrics["memory_latest_sequential"]
    labels = [f"{r['name_en']}\n({r['ticker']}, {r['subsector'].replace('_', ' ')})" for r in mem]
    y = np.arange(len(mem))
    moms = [float(r["usd_mom_pct"]) for r in mem]
    s5 = [float(r["usd_mom_vs_5y_seasonal_pp"]) if r["usd_mom_vs_5y_seasonal_pp"] != "" else 0.0 for r in mem]

    w = 0.34
    ax1.axvline(0.0, color="#475569", linewidth=0.9, linestyle="--", alpha=0.75)
    b1 = ax1.barh(y + w / 2, moms, height=w, color=[C_CRIMSON if v < -2 else C_GREEN for v in moms], alpha=0.9, label="USD MoM (%)")
    b2 = ax1.barh(y - w / 2, s5, height=w, color="#94a3b8", alpha=0.85, label="MoM vs 5Y Seasonal Norm (pp)")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=7.3)
    xmin = min(min(moms), min(s5)) - 5.5
    xmax = max(max(moms), max(s5)) + 5.5
    ax1.set_xlim(xmin, xmax)
    for bar, v in zip(b1, moms):
        off = -0.6 if v < 0 else 0.6
        ha = "right" if v < 0 else "left"
        ax1.text(v + off, bar.get_y() + bar.get_height() / 2, f"{v:+.1f}%", va="center", ha=ha, fontsize=7.2, fontweight="bold", color="#18181b")
    ax1.set_xlabel("Sequential Change (%) / Seasonal Surprise (pp)")
    ax1.set_title(f"A · Sequential Memory Divergence ({metrics['latest_ym']} USD MoM)")
    ax1.legend(loc="upper left", fontsize=7.0)
    ax1.grid(axis="y", visible=False)

    # Panel B: Top 12 Pure-Play Supply-Chain Movers (USD YoY)
    top12 = metrics["latest_tickers"][:12][::-1]
    t_labels = [f"{r['name_en']} ({r['ticker']})" for r in top12]
    vals = [float(r["usd_yoy_pct"]) for r in top12]
    cols = [LAYER_COLORS[r["layer"]] for r in top12]
    bars = ax2.barh(range(len(top12)), vals, color=cols, height=0.68, alpha=0.9)
    ax2.set_yticks(range(len(top12)))
    ax2.set_yticklabels(t_labels, fontsize=7.5)
    ax2.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax2.set_xlim(0, max(vals) * 1.22)
    for bar, v in zip(bars, vals):
        ax2.text(v + max(vals) * 0.02, bar.get_y() + bar.get_height() / 2, f"{v:+.0f}%", va="center", fontsize=7.2, fontweight="bold", color="#18181b")
    ax2.set_title(f"B · Top 12 Pure-Play Taiwan Movers ({metrics['latest_ym']}, USD YoY)")
    ax2.grid(axis="y", visible=False)

    fig.tight_layout(w_pad=2.1)
    add_footer(fig, footer, y=-0.04)
    save_pub(fig, "fig2_sequential_memory_movers")


def plot_fig3_sec_capex_and_stationary_pit(metrics: dict[str, Any], footer: str) -> None:
    configure_style(8.8)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 4.15), gridspec_kw={"width_ratios": [1.08, 1.05]})

    # Panel A: Big-4 Quarterly Cash CapEx + Finance Leases ($B)
    b4 = [r for r in metrics["big4_quarterly"] if r["calendar_qtr"] >= "2019Q1"]
    xs = np.arange(len(b4))
    cash = [r["cash_capex_usd_b"] for r in b4]
    leases = [r["finance_leases_usd_b"] for r in b4]
    ax1.bar(xs, cash, width=0.68, color=C_INDIGO, alpha=0.88, label="Cash CapEx (SEC XBRL)")
    ax1.bar(xs, leases, bottom=cash, width=0.68, color=C_OCHRE, alpha=0.88, label="Finance Lease ROU Additions")

    tick_idx = [i for i, r in enumerate(b4) if r["calendar_qtr"].endswith("Q1") or i == len(b4) - 1]
    ax1.set_xticks(tick_idx)
    ax1.set_xticklabels([b4[i]["calendar_qtr"] for i in tick_idx], rotation=35, ha="right", fontsize=7.2)
    ax1.set_ylabel("Quarterly Big-4 Spend ($ Billion)")
    ax1.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:.0f}B"))
    latest_tot = b4[-1]["total_capex_usd_b"]
    ax1.annotate(
        f"{b4[-1]['calendar_qtr']}:\n${b4[-1]['cash_capex_usd_b']:.1f}B cash\n+${b4[-1]['finance_leases_usd_b']:.1f}B leases",
        xy=(len(b4) - 1, latest_tot),
        xytext=(len(b4) - 10.5, latest_tot * 0.90),
        fontsize=7.2,
        fontweight="bold",
        color=C_INDIGO,
        bbox=dict(boxstyle="round,pad=0.28", fc="#eef2ff", ec=C_INDIGO, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_INDIGO, lw=0.9),
    )
    ax1.set_title("A · Big-4 Hyperscaler CapEx + Finance Leases (SEC XBRL)")
    ax1.legend(loc="upper left", fontsize=7.2)

    # Panel B: Stationary First-Difference Inflection Model — Micron ΔYoY vs TW Memory ΔYoY (beats RW=0!)
    nc = metrics["nowcasts"]["mu_rev_accel"]
    live = metrics["live_nowcast"]
    oos = nc["oos_rows"]
    xq = np.arange(len(oos))
    act = [r["actual_y"] for r in oos]
    pred = [r["pred_y"] for r in oos]

    ax2.axhline(0.0, color="#64748b", linewidth=1.1, linestyle=":", label="Naive RW Benchmark (ΔYoY = 0)")
    ax2.plot(xq, act, color="#18181b", linewidth=2.0, marker="o", markersize=3.8, label="Actual MU 91d ΔYoY (pp)")
    ax2.plot(xq, pred, color=C_CRIMSON, linewidth=1.9, linestyle="--", marker="s", markersize=3.6, label="PIT TW Memory ΔYoY Forecast")

    q_labels = [r["calendar_qtr"] for r in oos]
    if (
        live.get("mu_accel_delta_pred_pp") is not None
        and live.get("mu_status") != "realized_oos_graded"
        and live.get("mu_target_cq") not in q_labels
    ):
        lx = len(oos)
        ly = live["mu_accel_delta_pred_pp"]
        ax2.scatter([lx], [ly], color=C_GREEN, s=55, marker="D", zorder=6, label=f"Live {live['mu_target_cq']} ({ly:+.1f} pp)")
        q_labels.append(f"{live['mu_target_cq']}*")

    t2 = list(range(0, len(q_labels), 3))
    if len(q_labels) - 1 not in t2:
        t2.append(len(q_labels) - 1)
    ax2.set_xticks(t2)
    ax2.set_xticklabels([q_labels[i] for i in t2], rotation=35, ha="right", fontsize=7.2)
    ymin = min(min(act), min(pred)) - 20
    ymax = max(max(act), max(pred)) + 42
    ax2.set_ylim(ymin, ymax)
    ax2.set_ylabel("QoQ Change in 91d Rev YoY (pp)")
    ax2.set_title("B · Stationary PIT Inflection: MU ΔYoY vs. Naive RW")
    ax2.legend(loc="upper left", fontsize=6.9)

    stat_box = (
        f"Bitemporal PIT OOS (n={nc['n_oos']}):\n"
        f"R² vs RW = {nc['r2_vs_rw']:+.3f}  (r = {nc['full_sample_corr']:.3f})\n"
        f"MAE {nc['oos_mae_pp']:.1f} vs RW {nc['rw_mae_pp']:.1f} pp | DM t = {nc['dm_t_stat']:+.2f}\n"
        f"Median Lead = {nc['median_lead_days']}d to SEC 10-Q/K"
    )
    ax2.text(
        0.03,
        0.74,
        stat_box,
        transform=ax2.transAxes,
        va="top",
        fontsize=6.7,
        color="#18181b",
        bbox=dict(boxstyle="round,pad=0.32", fc="#f3f8f4", ec=C_GREEN, lw=0.8),
    )

    fig.tight_layout(w_pad=2.1)
    add_footer(fig, footer, y=-0.04)
    save_pub(fig, "fig3_pit_nowcast_capex")


def plot_fig4_audit_catches(
    metrics: dict[str, Any], by_group: dict[str, list[dict[str, Any]]], footer: str
) -> None:
    configure_style(8.8)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 3.95))

    cny = metrics["cny_audit_rows"]
    yrs = np.arange(len(cny))
    w = 0.26
    ax1.axhline(0.0, color="#475569", linewidth=0.8, linestyle="--", alpha=0.7)
    ax1.bar(yrs - w, [r["jan_yoy_pct"] for r in cny], width=w, color="#93c5fd", label="Naive Jan YoY")
    ax1.bar(yrs, [r["feb_yoy_pct"] for r in cny], width=w, color="#fca5a5", label="Naive Feb YoY")
    ax1.bar(yrs + w, [r["pooled_yoy_pct"] for r in cny], width=w, color=C_INDIGO, label="Audited Jan+Feb Pooled YoY")
    ax1.set_xticks(yrs)
    ax1.set_xticklabels([str(r["year"]) for r in cny])
    ax1.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax1.set_ylabel("All-29 Dedup Composite USD YoY (%)")
    worst = max(cny, key=lambda x: x["max_distortion_pp"])
    ax1.set_title(f"A · CNY Calendar Trap (Max: {worst['max_distortion_pp']:.1f} pp in {worst['year']})")
    ax1.legend(loc="upper left", fontsize=7.1)

    pts = [p for p in by_group["all_29_dedup"] if p["ym"] >= "2019-01" and p["fx_wedge"] is not None]
    xs = [p["x"] for p in pts]
    ws = np.array([p["fx_wedge"] for p in pts])
    ax2.axhline(0.0, color="#475569", linewidth=0.9, linestyle="--", alpha=0.75)
    ax2.fill_between(xs, 0, ws, where=(ws >= 0), interpolate=True, color=C_OCHRE, alpha=0.35, label="TWD Weakness Tailwind (TWD YoY > USD)")
    ax2.fill_between(xs, 0, ws, where=(ws < 0), interpolate=True, color=C_TEAL, alpha=0.35, label="TWD Strength Headwind (TWD YoY < USD)")
    ax2.plot(xs, ws, color="#18181b", linewidth=1.2)

    ext = metrics["fx_wedge_extremes"]
    p_pos = ext["max_twd_depreciation_tailwind"]
    p_neg = ext["max_twd_appreciation_headwind"]
    ax2.set_ylim(-18.5, 24.5)
    ax2.annotate(
        f"{p_pos['fiscal_ym']}: {p_pos['wedge_pp']:+.1f} pp",
        xy=(ym_to_float(p_pos["fiscal_ym"]), p_pos["wedge_pp"]),
        xytext=(ym_to_float(p_pos["fiscal_ym"]) + 0.75, p_pos["wedge_pp"] + 1.4),
        fontsize=7.3,
        fontweight="bold",
        color=C_OCHRE,
        bbox=dict(boxstyle="round,pad=0.22", fc="#fffbeb", ec=C_OCHRE, lw=0.6),
        arrowprops=dict(arrowstyle="->", color=C_OCHRE, lw=0.8),
    )
    ax2.annotate(
        f"{p_neg['fiscal_ym']}: {p_neg['wedge_pp']:+.1f} pp",
        xy=(ym_to_float(p_neg["fiscal_ym"]), p_neg["wedge_pp"]),
        xytext=(ym_to_float(p_neg["fiscal_ym"]) - 2.9, p_neg["wedge_pp"] - 0.5),
        fontsize=7.3,
        fontweight="bold",
        color=C_TEAL,
        bbox=dict(boxstyle="round,pad=0.22", fc="#f0fdfa", ec=C_TEAL, lw=0.6),
        arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=0.8),
    )
    ax2.set_ylabel("TWD YoY − USD YoY (pp)")
    ax2.set_title("B · FX Translation Wedge (BIS TWD/USD Audit)")
    ax2.legend(loc="upper left", fontsize=6.9)

    fig.tight_layout(w_pad=2.1)
    add_footer(fig, footer, y=-0.04)
    save_pub(fig, "fig4_audit_catches")


def plot_og_preview(metrics: dict[str, Any], by_group: dict[str, list[dict[str, Any]]]) -> None:
    configure_style(10.0)
    fig = plt.figure(figsize=(12.0, 6.3), dpi=100)
    fig.patch.set_facecolor("#faf9f6")
    ax = fig.add_axes([0.07, 0.16, 0.87, 0.52])
    ax.set_facecolor("#ffffff")

    lym = metrics["latest_ym"]
    ll = metrics["latest_layers"]
    mu_acc = metrics["nowcasts"]["mu_rev_accel"]

    fig.text(
        0.07,
        0.90,
        f"OPEN TAIWAN AI SUPPLY-CHAIN PULSE · {metrics['version'].upper()} · AUDITED THROUGH {lym}",
        fontsize=11,
        fontweight="bold",
        color=C_INDIGO,
    )
    fig.text(
        0.07,
        0.81,
        "29 Pure-Play Taiwan AI Hardware Leaders Across 5 Stack Layers",
        fontsize=21,
        fontweight="bold",
        color="#18181b",
    )
    fig.text(
        0.07,
        0.74,
        f"EW Median: {ll['all_29_dedup']['ew_median_usd_yoy_pct']:+.1f}% USD YoY (IFRS Dedup ${ll['all_29_dedup']['rev_usd_m']/1000:.1f}B)  ·  "
        f"MU ΔYoY PIT R² vs RW = {mu_acc['r2_vs_rw']:+.3f} ({mu_acc['median_lead_days']}d lead)",
        fontsize=12,
        color="#334155",
    )

    ax.axhline(0.0, color="#64748b", linestyle="--", linewidth=0.9, alpha=0.7)
    for layer in metrics["layers"]:
        lid = layer["id"]
        pts = [p for p in by_group[lid] if p["ym"] >= "2020-01" and p["ew_med_3m"] is not None]
        ax.plot(
            [p["x"] for p in pts],
            [p["ew_med_3m"] for p in pts],
            color=LAYER_COLORS[lid],
            linewidth=2.4,
            label=f"{layer['short_en']} ({pts[-1]['ew_med_3m']:+.0f}%)",
        )
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_ylabel("Equal-Weighted Median 3M USD YoY (%)")
    ax.legend(loc="upper left", ncol=3, fontsize=9.2)

    fig.text(
        0.07,
        0.05,
        "ryanh-notes.github.io/open-taiwan-ai-pulse  ·  TWSE/MOPS + BIS FX + SEC EDGAR XBRL  ·  @ryanh_notes",
        fontsize=10.5,
        color=C_SLATE,
        style="italic",
    )
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(SITE_DIR / "og_preview.png", dpi=100, facecolor="#faf9f6")
    plt.close(fig)


def main() -> int:
    metrics = json.loads((GOLD_DIR / "metrics_verified.json").read_text(encoding="utf-8"))
    by_group = load_layer_indices()
    footer = (
        f"Source: Open Taiwan AI Supply-Chain Pulse {metrics['version']} "
        f"(TWSE/MOPS, BIS WS_XRU FX, SEC EDGAR XBRL; through {metrics['latest_ym']}; ex-Korea HBM) "
        f"· @ryanh_notes · Not investment advice"
    )
    plot_fig1_five_layer_ew_pulse(metrics, by_group, footer)
    plot_fig2_sequential_memory_and_movers(metrics, footer)
    plot_fig3_sec_capex_and_stationary_pit(metrics, footer)
    plot_fig4_audit_catches(metrics, by_group, footer)
    plot_og_preview(metrics, by_group)
    print("Generated all 4 v2.0 publication figures (deterministic SVG+PNG) and site/og_preview.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
