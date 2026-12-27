"""Strictly causal data loader for BW-CONSUMER-CYCLE-PRISM (27 official files, 1993-2025)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import pathlib
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"

# Strict +1m publication-lagged Consumer, Retail & Household Debt FRED series (8)
LAGGED_1M_FRED = [
    "PCE",          # Personal Consumption Expenditures
    "PCEPI",        # PCE Price Index
    "RSAFS",        # Advance Retail & Food Services Sales
    "UMCSENT",      # U. Michigan Consumer Sentiment
    "DRCCLACBS",    # Credit Card Loan Delinquency Rate (All Commercial Banks)
    "PSAVERT",      # Personal Saving Rate
    "UNRATE",       # Unemployment Rate
    "PI",           # Personal Income
]

CONTEMP_0M_FRED = [
    "NFCI", "BAA", "AAA", "GS10", "GS2", "TB3MS", "FEDFUNDS", "VIXCLS",
]

CORE_YAHOO = ["FDFAX", "FSCPX", "FSRPX", "VFINX", "VUSTX", "VFISX"]
ETF_YAHOO = ["XLP", "XLY", "XRT", "TLT", "SHY"]

PANEL_START = "1993-02-28"
PANEL_END = "2025-12-31"


def _load_fred_monthly(series: str, lag_months: int = 0) -> pd.Series:
    p = DATA_DIR / f"FRED_{series}.csv"
    df = pd.read_csv(p)
    dcol, vcol = df.columns[0], df.columns[1]
    df[dcol] = pd.to_datetime(df[dcol], errors="coerce")
    df[vcol] = pd.to_numeric(df[vcol], errors="coerce")
    df = df.dropna(subset=[dcol, vcol]).set_index(dcol).sort_index()
    s = df[vcol].resample("ME").last().ffill()
    if lag_months > 0:
        s = s.shift(lag_months)
    s.name = series
    return s


def _load_yahoo_monthly_adj(ticker: str) -> pd.Series:
    p = DATA_DIR / f"YAHOO_{ticker}.csv"
    df = pd.read_csv(p)
    dcol = "Date" if "Date" in df.columns else df.columns[0]
    vcol = "Adj Close" if "Adj Close" in df.columns else ("Close" if "Close" in df.columns else df.columns[-1])
    df[dcol] = pd.to_datetime(df[dcol], errors="coerce")
    df[vcol] = pd.to_numeric(df[vcol], errors="coerce")
    df = df.dropna(subset=[dcol, vcol]).set_index(dcol).sort_index()
    s = df[vcol].resample("ME").last()
    s.name = ticker
    return s


def load_core_panel(corrupt_after: str | None = None) -> pd.DataFrame:
    """Build strictly causal 395-month core panel (1993-02-28..2025-12-31), 0 NaNs."""
    cols = {}
    for s in LAGGED_1M_FRED:
        cols[s] = _load_fred_monthly(s, lag_months=1)
    for s in CONTEMP_0M_FRED:
        cols[s] = _load_fred_monthly(s, lag_months=0)
    for tk in CORE_YAHOO:
        cols[tk] = _load_yahoo_monthly_adj(tk)

    raw = pd.DataFrame(cols).sort_index()
    if corrupt_after is not None:
        cut = pd.Timestamp(corrupt_after)
        raw.loc[raw.index > cut, :] = 1.0e9

    panel = pd.DataFrame(index=raw.index)
    for tk in CORE_YAHOO:
        p = raw[tk]
        panel[f"px_{tk}"] = p
        panel[f"ret_{tk}"] = p.pct_change(1, fill_method=None)
        panel[f"tr3_{tk}"] = p.pct_change(3, fill_method=None)
        panel[f"tr6_{tk}"] = p.pct_change(6, fill_method=None)
        panel[f"tr12_{tk}"] = p.pct_change(12, fill_method=None)
        panel[f"vol6_{tk}"] = panel[f"ret_{tk}"].rolling(6, min_periods=6).std() * np.sqrt(12.0)

    panel["rf_m"] = (raw["TB3MS"].shift(1) / 100.0) / 12.0
    panel["rf_ann"] = raw["TB3MS"]

    # Real PCE, Real Retail Sales & Household Credit Features (strictly +1m lagged)
    real_pce = raw["PCE"] / raw["PCEPI"].replace(0.0, np.nan)
    real_ret = raw["RSAFS"] / raw["PCEPI"].replace(0.0, np.nan)
    panel["real_pce_mom"] = real_pce.pct_change(1, fill_method=None)
    panel["real_pce_3m"] = real_pce.pct_change(3, fill_method=None)
    panel["real_pce_yoy"] = real_pce.pct_change(12, fill_method=None)
    panel["real_ret_mom"] = real_ret.pct_change(1, fill_method=None)
    panel["real_ret_3m"] = real_ret.pct_change(3, fill_method=None)
    panel["real_ret_yoy"] = real_ret.pct_change(12, fill_method=None)
    panel["pce_infl_yoy"] = raw["PCEPI"].pct_change(12, fill_method=None)

    panel["umcsent"] = raw["UMCSENT"]
    panel["umcsent_chg6"] = raw["UMCSENT"].diff(6)
    panel["card_delinq"] = raw["DRCCLACBS"]
    panel["card_delinq_chg3"] = raw["DRCCLACBS"].diff(3)
    panel["card_delinq_chg6"] = raw["DRCCLACBS"].diff(6)
    panel["saving_rate"] = raw["PSAVERT"]
    panel["saving_chg6"] = raw["PSAVERT"].diff(6)
    panel["unrate_chg6"] = raw["UNRATE"].diff(6)
    panel["real_pi_yoy"] = (raw["PI"] / raw["PCEPI"].replace(0.0, np.nan)).pct_change(12, fill_method=None)

    panel["nfci"] = raw["NFCI"]
    panel["credit_spread"] = raw["BAA"] - raw["AAA"]
    panel["term_10_2"] = raw["GS10"] - raw["GS2"]
    panel["dy10_12m"] = raw["GS10"].diff(12)
    panel["fedfunds"] = raw["FEDFUNDS"]
    panel["vix"] = raw["VIXCLS"]

    # Discretionary-to-Staples cyclical ratio momentum
    disc_rel = raw["FSCPX"] / raw["FDFAX"].replace(0.0, np.nan)
    panel["disc_rel_6m"] = disc_rel.pct_change(6, fill_method=None)

    panel = panel.loc[PANEL_START:PANEL_END].copy()
    if corrupt_after is None:
        assert int(panel.isna().sum().sum()) == 0, f"NaNs in core panel: {panel.isna().sum()[panel.isna().sum()>0]}"
    else:
        panel = panel.replace([np.inf, -np.inf], np.nan).fillna(0.0)
    return panel


def load_modern_etf_panel(corrupt_after: str | None = None) -> pd.DataFrame:
    """Separated zero-backfill Modern Consumer ETF panel (2007-06-30..2025-12-31, 223 mos)."""
    cols = {}
    for tk in ETF_YAHOO:
        cols[tk] = _load_yahoo_monthly_adj(tk)
    for s in CONTEMP_0M_FRED:
        cols[s] = _load_fred_monthly(s, lag_months=0)
    raw = pd.DataFrame(cols).sort_index()
    if corrupt_after is not None:
        cut = pd.Timestamp(corrupt_after)
        raw.loc[raw.index > cut, :] = 1.0e9

    df = pd.DataFrame(index=raw.index)
    for tk in ETF_YAHOO:
        p = raw[tk]
        df[f"px_{tk}"] = p
        df[f"ret_{tk}"] = p.pct_change(1, fill_method=None)
        df[f"tr3_{tk}"] = p.pct_change(3, fill_method=None)
        df[f"tr6_{tk}"] = p.pct_change(6, fill_method=None)
        df[f"tr12_{tk}"] = p.pct_change(12, fill_method=None)
        df[f"vol6_{tk}"] = df[f"ret_{tk}"].rolling(6, min_periods=6).std() * np.sqrt(12.0)

    df["rf_m"] = (raw["TB3MS"].shift(1) / 100.0) / 12.0
    df["nfci"] = raw["NFCI"]
    df["credit_spread"] = raw["BAA"] - raw["AAA"]
    df["dy10_12m"] = raw["GS10"].diff(12)
    df["vix"] = raw["VIXCLS"]
    df["term_10_2"] = raw["GS10"] - raw["GS2"]

    # Zero-backfill start: XRT incepted Jun 2006 -> 12m features valid 2007-06-30
    df = df.loc["2007-06-30":PANEL_END].copy()
    if corrupt_after is None:
        assert int(df.isna().sum().sum()) == 0, f"NaNs in ETF panel: {df.isna().sum()[df.isna().sum()>0]}"
    else:
        df = df.replace([np.inf, -np.inf], np.nan).fillna(0.0)
    return df


def build_track_a_targets(panel: pd.DataFrame) -> dict[str, pd.Series]:
    """Fixed zero-lookahead consumer-macro & credit-stress targets for Track A (3 tasks).

    A1_CardDelinq_6m: Forward 6m Credit Card Delinquency Rate (DRCCLACBS) rises by > +0.10 pp.
    A2_RealRetail_3m: Forward 3m Real Retail Sales (RSAFS/PCEPI) contracts (< 0.0% cumulative).
    A3_RealPCE_Stall_3m: Forward 3m Real PCE (PCE/PCEPI) annualized growth falls below 1.5%.
    """
    n = len(panel)
    idx = panel.index

    cc = panel["card_delinq"].values.astype(float)
    rr_step = (1.0 + panel["real_ret_mom"].values).astype(float)
    rp_step = (1.0 + panel["real_pce_mom"].values).astype(float)

    y_a1 = np.full(n, np.nan)
    for t in range(n - 6):
        y_a1[t] = 1.0 if (cc[t + 6] - cc[t]) > 0.10 else 0.0

    y_a2 = np.full(n, np.nan)
    y_a3 = np.full(n, np.nan)
    for t in range(n - 3):
        rr3 = rr_step[t + 1] * rr_step[t + 2] * rr_step[t + 3] - 1.0
        rp3 = rp_step[t + 1] * rp_step[t + 2] * rp_step[t + 3] - 1.0
        rp3_ann = (1.0 + rp3) ** 4 - 1.0
        y_a2[t] = 1.0 if rr3 < 0.0 else 0.0
        y_a3[t] = 1.0 if rp3_ann < 0.015 else 0.0

    return {
        "A1_CardDelinq_6m": pd.Series(y_a1, index=idx, name="A1_CardDelinq_6m"),
        "A2_RealRetail_3m": pd.Series(y_a2, index=idx, name="A2_RealRetail_3m"),
        "A3_RealPCE_Stall_3m": pd.Series(y_a3, index=idx, name="A3_RealPCE_Stall_3m"),
    }


TRACK_A_FEATURES = [
    "real_pce_mom", "real_pce_3m", "real_pce_yoy",
    "real_ret_mom", "real_ret_3m", "real_ret_yoy",
    "pce_infl_yoy", "umcsent", "umcsent_chg6",
    "card_delinq", "card_delinq_chg3", "card_delinq_chg6",
    "saving_rate", "saving_chg6", "unrate_chg6", "real_pi_yoy",
    "nfci", "credit_spread", "term_10_2", "dy10_12m", "vix", "disc_rel_6m",
]


if __name__ == "__main__":
    p = load_core_panel()
    e = load_modern_etf_panel()
    tgs = build_track_a_targets(p)
    print(f"Core panel: [{p.index[0].strftime('%Y-%m-%d')}, {p.index[-1].strftime('%Y-%m-%d')}] ({len(p)} mos), {int(p.isna().sum().sum())} NaNs")
    for k, s in tgs.items():
        v = s.dropna()
        print(f"  {k}: n={len(v)}, pos_rate={v.mean():.3f}")
    print(f"Modern Consumer ETF panel: {e.index[0].strftime('%Y-%m-%d')}..{e.index[-1].strftime('%Y-%m-%d')} ({len(e)} mos), {int(e.isna().sum().sum())} NaNs")
