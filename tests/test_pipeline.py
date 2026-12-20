"""Hardened v2.0 unit & integration tests for open-taiwan-ai-pulse."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import audit_and_build as ab
import fetch_mops as fm


# ---------------------------------------------------------------------------
# Unit tests: MOPS parser, error-page guard & holiday calendar
# ---------------------------------------------------------------------------


def test_roc_ym_and_date_conversion() -> None:
    assert fm.roc_ym_to_iso("11511") == "2026-11"
    assert fm.roc_ym_to_iso("10701") == "2018-01"
    assert fm.roc_date_to_iso("1151214") == "2026-12-14"
    with pytest.raises(ValueError):
        fm.roc_ym_to_iso("11513")


def test_mops_html_parser_detects_error_pages_and_extracts_targets() -> None:
    error_html = "<html><body><p>查無資料 / 系統維護中</p></body></html>"
    rows_err, valid_err = fm.parse_mops_html(
        error_html, {"2330"}, "2026-12", "11512", "sii", "domestic", "https://example.test"
    )
    assert valid_err is False
    assert rows_err == []

    sample_html = """
    <html><body><table>
      <tr><th>公司代號</th><th>公司名稱</th><th>當月營收</th><th>上月營收</th>
          <th>去年當月營收</th><th>上月比較增減(%)</th><th>去年同月增減(%)</th>
          <th>當月累計營收</th><th>去年累計營收</th><th>前期比較增減(%)</th><th>備註</th></tr>
      <tr><td>2330</td><td>台積電</td><td>561,906,541</td><td>586,890,319</td>
          <td>343,613,802</td><td>-4.25</td><td>63.52</td>
          <td>5,047,523,834</td><td>3,474,050,704</td><td>45.29</td><td>先進製程需求強勁</td></tr>
      <tr><td>5274</td><td>信驊</td><td>2,106,515</td><td>2,029,553</td>
          <td>840,288</td><td>3.79</td><td>150.68</td>
          <td>15,940,515</td><td>8,212,661</td><td>94.09</td><td>-</td></tr>
    </table></body></html>
    """
    rows, valid = fm.parse_mops_html(
        sample_html, {"2330", "5274"}, "2026-11", "11511", "sii", "domestic", "https://example.test"
    )
    assert valid is True
    assert [r["ticker"] for r in rows] == ["2330", "5274"]
    assert rows[0]["reported_mom_pct"] == "-4.25"
    assert rows[1]["notes_zh"] == ""


def test_taiwan_holiday_adjusted_deadlines() -> None:
    # National Day (Oct 10) never stamped as publish date
    assert ab.statutory_mops_publish_date("2024-09") == "2024-10-11"
    assert ab.statutory_mops_publish_date("2025-09") == "2025-10-13"
    # CNY Feb extensions
    assert ab.statutory_mops_publish_date("2021-01") == "2021-02-17"
    assert ab.statutory_mops_publish_date("2024-01") == "2024-02-15"
    # Dragon Boat 2024-06-10 -> 2024-06-11
    assert ab.statutory_mops_publish_date("2024-05") == "2024-06-11"
    # Weekend roll (Dec 2026 -> Jan 10, 2027 Sun -> Jan 11)
    assert ab.statutory_mops_publish_date("2026-12") == "2027-01-11"


def test_dynamic_micron_3m_window_rolls_without_hardcoding() -> None:
    assert ab.latest_completed_mu_3m("2026-11") == ("2026Q4", ["2026-09", "2026-10", "2026-11"])
    assert ab.latest_completed_mu_3m("2026-12") == ("2026Q4", ["2026-09", "2026-10", "2026-11"])
    assert ab.latest_completed_mu_3m("2027-02") == ("2027Q1", ["2026-12", "2027-01", "2027-02"])
    assert ab.latest_completed_mu_3m("2027-05") == ("2027Q2", ["2027-03", "2027-04", "2027-05"])


# ---------------------------------------------------------------------------
# Unit tests: CNY, FX wedge, 14-week norm, bitemporal SEC & causal PIT
# ---------------------------------------------------------------------------


def test_cny_pooled_yoy_and_fx_wedge() -> None:
    res = ab.compute_cny_pooled_yoy(jan_cur=80.0, feb_cur=145.0, jan_prev=100.0, feb_prev=100.0)
    assert res["pooled_yoy_pct"] == 12.5
    assert res["max_distortion_pp"] == 32.5
    assert ab.compute_fx_wedge(25.0, 20.0) == 5.0
    assert ab.compute_fx_wedge(15.0, 21.0) == -6.0


def test_14_week_quarter_normalization() -> None:
    # 98-day (14-week) quarter scaled by 91/98
    val_norm, is_14w = ab.normalize_91d(9800.0, 98)
    assert is_14w is True
    assert abs(val_norm - 9100.0) < 1e-6
    val_reg, is_14w_reg = ab.normalize_91d(9100.0, 91)
    assert is_14w_reg is False
    assert val_reg == 9100.0


def test_sec_bitemporal_pit_isolates_restatements_and_ttm() -> None:
    # Initial filing in 2024-04 reports 200M; later comparative filing in 2025-04 restates to 240M.
    # PIT track MUST preserve 200M on 2024-04-25 while latest track captures 240M!
    concepts = {
        "TagB": [
            {"start": "2024-01-01", "end": "2024-12-31", "val": 1040e6, "form": "10-K", "filed": "2025-02-01"},
            # Amazon-style 10-Q 365-day TTM fact that MUST be ignored as FY
            {"start": "2023-10-01", "end": "2024-09-30", "val": 99999e6, "form": "10-Q", "filed": "2024-10-30"},
        ],
        "TagA": [
            {"start": "2024-01-01", "end": "2024-03-31", "val": 200e6, "form": "10-Q", "filed": "2024-04-25"},
            {"start": "2024-01-01", "end": "2024-03-31", "val": 240e6, "form": "10-Q", "filed": "2025-04-25"},
            {"start": "2024-01-01", "end": "2024-06-30", "val": 490e6, "form": "10-Q", "filed": "2024-07-25"},
            {"start": "2024-01-01", "end": "2024-09-30", "val": 760e6, "form": "10-Q", "filed": "2024-10-25"},
        ],
    }
    quarters, meta = ab.decumulate_sec_concept(concepts, ["TagB", "TagA"], fye_month=12, min_year=2024)
    by_cq = {q["calendar_qtr"]: q for q in quarters}
    assert meta["tag_switch_detected"] is True
    assert meta["restatement_count"] == 1
    assert by_cq["2024Q1"]["pit_val"] == 200e6  # strictly as-first-filed!
    assert by_cq["2024Q1"]["val"] == 240e6      # latest revised!
    assert by_cq["2024Q1"]["filed_at"] == "2024-04-25"
    assert by_cq["2024Q1"]["restatement_m"] == 40.0
    assert by_cq["2024Q4"]["val"] == 280e6
    assert meta["max_fy_recon_err_pct"] == 0.0


def test_pit_nowcast_enforces_test_and_training_causality_and_rw_benchmark() -> None:
    bad_obs = [
        {
            "calendar_qtr": "2024Q1",
            "x_val": 10.0,
            "y_val": 12.0,
            "tw_published_at": "2024-05-01",
            "us_filed_at": "2024-04-28",
        }
    ]
    with pytest.raises(AssertionError, match="PIT look-ahead violation"):
        ab.run_pit_expanding_nowcast(bad_obs, min_train=1)

    # Synthetic stationary inflection series where OLS beats RW=0 cleanly
    obs = []
    for i in range(16):
        yr = 2020 + i // 4
        q = (i % 4) + 1
        x = float(((-1) ** i) * (10 + i))
        y = 1.2 * x
        m_pub = q * 3 + 1
        y_pub = yr + (1 if m_pub > 12 else 0)
        m_pub = 1 if m_pub > 12 else m_pub
        obs.append(
            {
                "calendar_qtr": f"{yr}Q{q}",
                "x_val": x,
                "y_val": y,
                "tw_published_at": f"{y_pub:04d}-{m_pub:02d}-10",
                "us_filed_at": f"{y_pub:04d}-{m_pub:02d}-28",
            }
        )
    res = ab.run_pit_expanding_nowcast(obs, min_train=10, stationary_zero_bench=True)
    assert res["beats_rw"] is True
    assert res["r2_vs_rw"] == 1.0
    assert res["oos_mae_pp"] == 0.0
    assert res["rw_mae_pp"] > 10.0


# ---------------------------------------------------------------------------
# Integration tests on compiled v2.0 Silver, Gold & Datapackage artifacts
# ---------------------------------------------------------------------------


def test_compiled_v2_integrity_ifrs_dedup_and_contract() -> None:
    metrics_json = ROOT / "data" / "gold" / "metrics_verified.json"
    dp_json = ROOT / "datapackage.json"
    if not metrics_json.exists():
        pytest.skip("Silver/Gold artifacts not compiled yet")

    metrics = json.loads(metrics_json.read_text(encoding="utf-8"))
    assert metrics["version"] == "v2.0.0"
    assert metrics["taiwan_audit"]["duplicate_keys"] == 0
    assert metrics["taiwan_audit"]["non_positive_values"] == 0
    assert metrics["taiwan_audit"]["tickers"] == 29
    assert metrics["us_sec_audit"]["max_fy_recon_err_pct"] <= 0.25
    assert metrics["live_nowcast"]["nvda_live_forecast_suppressed"] is True

    # Verify Frictionless datapackage.json exists and matches 4 resources
    dp = json.loads(dp_json.read_text(encoding="utf-8"))
    assert len(dp["resources"]) == 4

    # Verify IFRS de-consolidation: 3231_EX_6669 + 6669 == 3231 every month!
    tw_rows = list(csv.DictReader((ROOT / "data" / "silver" / "taiwan_monthly_panel.csv").open(encoding="utf-8")))
    by_ym_tk = {(r["fiscal_ym"], r["ticker"]): float(r["rev_twd_k"]) for r in tw_rows}
    yms = sorted({r["fiscal_ym"] for r in tw_rows})
    for ym in yms:
        if (ym, "3231_EX_6669") in by_ym_tk:
            assert abs((by_ym_tk[(ym, "3231_EX_6669")] + by_ym_tk[(ym, "6669")]) - by_ym_tk[(ym, "3231")]) < 1.0

    # Verify latest month has USD MoM populated and zero Oct-10 National Day publish dates
    latest = metrics["latest_ym"]
    latest_rows = [r for r in tw_rows if r["fiscal_ym"] == latest and r["consolidation_role"] != "derived_deconsolidated"]
    assert len(latest_rows) == 29
    assert all(r["usd_mom_pct"] != "" for r in latest_rows)
    assert all(not r["published_at"].endswith("-10-10") for r in tw_rows)

    # Verify strict zero-look-ahead invariant on every PIT backtest row
    nc_rows = list(csv.DictReader((ROOT / "data" / "gold" / "nowcast_pit_backtest.csv").open(encoding="utf-8")))
    assert len(nc_rows) >= 60
    for r in nc_rows:
        assert r["tw_published_at"] < r["us_filed_at"], f"PIT violation in {r}"
        assert int(r["lead_days"]) > 0


def test_pages_lakehouse_artifacts() -> None:
    import importlib.util

    site_data = ROOT / "site" / "data"
    assert (site_data / "datapackage.json").exists()
    assert (site_data / "metrics_verified.json").exists()
    dp_pages = json.loads((site_data / "datapackage.json").read_text(encoding="utf-8"))
    pq_names = {r["path"] for r in dp_pages["resources"] if r.get("format") == "parquet"}
    assert pq_names == {
        "taiwan_monthly_panel.parquet",
        "us_sec_quarterly_panel.parquet",
        "layer_indices.parquet",
    }
    if importlib.util.find_spec("pyarrow") is not None:
        import pyarrow.parquet as pq  # type: ignore

        for name in pq_names:
            p = site_data / name
            assert p.exists() and p.stat().st_size > 0
            assert pq.read_table(p).num_rows > 0


def test_mu_live_nowcast_avoids_self_addition_after_filing() -> None:
    """Guard against MU 10-Q filing mid-window causing self-addition or in-sample refit."""
    mu_tw = {"usd_yoy_pct": 299.74}
    mu_prev = {"usd_yoy_pct": 322.82}
    obs_unfiled = [
        {"calendar_qtr": "2026Q2", "y_val": 345.72, "us_filed_at": "2026-06-25"},
        {"calendar_qtr": "2026Q3", "y_val": 345.03, "us_filed_at": "2026-10-09"},
    ]
    nc_unfiled = {"full_intercept": 0.0, "full_slope": 1.06, "beats_rw": True, "oos_rows": []}
    res_live = ab.compute_mu_live_nowcast(
        "2026Q4", ["2026-09", "2026-10", "2026-11"], mu_tw, mu_prev, obs_unfiled, nc_unfiled
    )
    assert res_live["mu_status"] == "live_unfiled_forecast"
    assert res_live["mu_realized_yoy_pct"] is None
    assert abs(res_live["mu_accel_implied_yoy_pct"] - (345.03 + res_live["mu_accel_delta_pred_pp"])) <= 0.1

    obs_filed = obs_unfiled + [{"calendar_qtr": "2026Q4", "y_val": 366.27, "us_filed_at": "2026-12-18"}]
    nc_filed = {
        "full_intercept": 3.0,
        "full_slope": 0.90,  # in-sample refit must NOT overwrite pre-filing OOS!
        "beats_rw": True,
        "oos_rows": [{"calendar_qtr": "2026Q4", "actual_y": 21.24, "pred_y": -24.36}],
    }
    res_graded = ab.compute_mu_live_nowcast(
        "2026Q4", ["2026-09", "2026-10", "2026-11"], mu_tw, mu_prev, obs_filed, nc_filed
    )
    assert res_graded["mu_status"] == "realized_oos_graded"
    assert res_graded["mu_accel_delta_pred_pp"] == -24.4
    assert res_graded["mu_accel_implied_yoy_pct"] == round(345.03 - 24.36, 1)  # anchored to 2026Q3, never 2026Q4!
    assert res_graded["mu_realized_yoy_pct"] == 366.3
    assert res_graded["mu_filed_at"] == "2026-12-18"


def test_p2_parquet_schema_nullability_and_sec_duration_contracts() -> None:
    """P2 Pandera-style column types, non-nulls, PKs, SEC 90-98d non-overlap & Fidelity Scorecard."""
    import importlib.util

    audit_md = (ROOT / "AUDIT_REPORT.md").read_text(encoding="utf-8")
    assert "## 5. Fidelity Scorecard" in audit_md
    assert "`PASS`" in audit_md

    sec_rows = list(csv.DictReader((ROOT / "data" / "silver" / "us_sec_quarterly_panel.csv").open(encoding="utf-8")))
    assert len(sec_rows) >= 240
    by_tk: dict[str, list[tuple[str, str, str]]] = {}
    seen_sec: set[tuple[str, str]] = set()
    for r in sec_rows:
        key = (r["ticker"], r["calendar_qtr"])
        assert key not in seen_sec
        seen_sec.add(key)
        days = int(r["period_days"])
        assert 80 <= days <= 105, f"Non-quarterly duration leak ({days}d) in {r}"
        assert r["period_start"] < r["period_end"] < r["rev_filed_at"]
        by_tk.setdefault(r["ticker"], []).append((r["period_start"], r["period_end"], r["calendar_qtr"]))
    for tk, segs in by_tk.items():
        segs.sort()
        for (s1, e1, q1), (s2, e2, q2) in zip(segs, segs[1:]):
            assert s2 > e1, f"Overlapping SEC quarters for {tk}: {q1} ({s1}..{e1}) vs {q2} ({s2}..{e2})"

    if importlib.util.find_spec("pyarrow") is None:
        return
    import pyarrow as pa  # type: ignore
    import pyarrow.parquet as pq  # type: ignore

    site_data = ROOT / "site" / "data"
    tw_tbl = pq.read_table(site_data / "taiwan_monthly_panel.parquet")
    assert pa.types.is_date(tw_tbl.schema.field("published_at").type)
    assert pa.types.is_floating(tw_tbl.schema.field("rev_usd_m").type)
    for col in ("fiscal_ym", "ticker", "layer", "rev_twd_k", "rev_usd_m", "published_at"):
        assert tw_tbl[col].null_count == 0
    tw_pks = list(zip(tw_tbl["fiscal_ym"].to_pylist(), tw_tbl["ticker"].to_pylist()))
    assert len(tw_pks) == len(set(tw_pks))

    sec_tbl = pq.read_table(site_data / "us_sec_quarterly_panel.parquet")
    assert pa.types.is_date(sec_tbl.schema.field("period_start").type)
    assert pa.types.is_date(sec_tbl.schema.field("period_end").type)
    assert pa.types.is_integer(sec_tbl.schema.field("period_days").type)
    for col in ("calendar_qtr", "ticker", "period_start", "period_end", "period_days", "rev_filed_at", "rev_usd_m"):
        assert sec_tbl[col].null_count == 0

    idx_tbl = pq.read_table(site_data / "layer_indices.parquet")
    for col in ("fiscal_ym", "group_id", "n_tickers", "rev_usd_m"):
        assert idx_tbl[col].null_count == 0
    idx_pks = list(zip(idx_tbl["fiscal_ym"].to_pylist(), idx_tbl["group_id"].to_pylist()))
    assert len(idx_pks) == len(set(idx_pks))
