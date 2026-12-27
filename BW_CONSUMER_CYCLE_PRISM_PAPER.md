# BW-CONSUMER-CYCLE-PRISM: A 34-Year Zero-Leakage Benchmark for US Consumer Spending, Retail Sales, Household Credit Delinquency, and Consumer-Cycle Portfolio Rotation

**Authors:** Deen Aslam, Theo Coleman (BespokeWorks AI Ltd, Birmingham, UK)  
**Benchmark ID:** Benchmark #31 (BespokeWorks Institutional Economics & Finance PRISM Series)  
**Corpus:** 27 Official SHA-256 Pinned Public Files (16 Federal Reserve Bank of St. Louis FRED Series + 11 Dividend-Adjusted Yahoo Finance Fund/ETF Series; 1993-02 to 2025-12, 395 Zero-NaN Monthly Observations; 360 Continuous OOS Months 1996-2025)  
**License:** CC-BY-4.0 (Preprint & Benchmark Protocol) / MIT (Reference Code)

---

## Executive Summary

Household consumption represents roughly two-thirds of US Gross Domestic Product, making the consumer cycle the central transmission engine between labor markets, monetary policy, household credit quality, and equity sector leadership. Yet consumer equities span sharply opposing macroeconomic exposures: Consumer Discretionary (`FSCPX`, `XLY`) and Retailing (`FSRPX`, `XRT`) deliver powerful expansionary compounding (`+12.83%` CAGR for `FSRPX` over 1996-2025) but suffer brutal drawdowns during household deleveraging and inflation squeezes (`-49.7%` to `-52.1%` in 2008-2009; `-33.9%` to `-36.7%` in 2022-2023), while Consumer Staples (`FDFAX`, `XLP`) provide pricing-power resilience during inflation shocks (`-13.6%` in 2022-2023) yet lag cyclical recoveries (`+8.36%` CAGR, `0.510` Sharpe).

**BW-CONSUMER-CYCLE-PRISM** establishes a strictly causal, SHA-256 pinned, three-track institutional benchmark spanning five historic consumer and retail crises (`2000-2002 Recession`, `2008-2009 GFC Household Deleveraging`, `2011 US Debt/Euro Stress`, `2020 COVID Retail Lockdown`, and `2022-2023 Inflation & Rate Squeeze`):

1. **Track A (Causal Household Credit-Card Delinquency, Real Retail Contraction & Real PCE Stall Forecasting, `3` tasks x `8` models, `1996-2025`):** Predicts 6-month rising US commercial-bank credit card delinquency (`DRCCLACBS` `+>0.10 pp`, `A1_CardDelinq_6m`), 3-month Real Retail Sales contraction (`RSAFS/PCEPI < 0%`, `A2_RealRetail_3m`), and 3-month Real PCE annualized stall (`< 1.5%`, `A3_RealPCE_Stall_3m`) under strict `+1m` BEA/Census/Fed publication lags. **`BW_CONSUMER_REGIME`** ranks **`#1 / 8`** on 3-task mean AUROC (**`0.6557`**: `0.7152 / 0.6370 / 0.6150`), **`#1 / 8`** on `A2_RealRetail_3m` (`0.6370`), and **`#1 / 8`** on `A3_RealPCE_Stall_3m` (`0.6150`), outperforming `L2_Logistic_Cons` (`0.6501`), `Ridge_Calib_Cons` (`0.6482`), `CatBoost_Cons` (`0.6201`), `LightGBM_Cons` (`0.6161`), `RateCurve_Probit` (`0.6028`), `AR1_ConsCycle_Probit` (`0.5735`), and `Sentiment_Probit` (`0.5176`).
2. **Track B (30-Year Consumer Staples, Discretionary, Retail & Treasury Rotation, `10` core strategies `1996-2025` + `5` zero-backfill Modern Consumer ETFs `2007-2025`):** Under exact drifted-weight transaction costs (`10 bps` base / `25 bps` stressed), **`BW_CONSUMER_CYCLE_PRISM`** achieves **`#1 / 10` Calmar (`+0.57` vs `+0.56` Trend_12m, `+0.32` Classic 60/40, `+0.28` Retail, `+0.25` Staples, `+0.20` S&P 500, `+0.19` Discretionary)** and **`#1 / 10` Lowest Maximum Drawdown (`-13.9%`, slashing Discretionary `-52.6%` by `3.78x` and Classic 60/40 `-26.9%` nearly in half)**, delivering `+7.92%` CAGR at just `8.6%` volatility with `+0.664` Net Sharpe (`2000-02 Recession -5.5%`, `2008 GFC -5.6%`, `2011 Debt -3.9%`, `2020 COVID -8.1%`, `2022-23 Inflation -13.9%`), while transparently disclosing that simple `Trend_12m_Consumer` achieves higher raw Net Sharpe (`+0.717`, `JK p = 0.5405` NS) and CAGR (`+10.43%`) at deeper `-18.6%` MaxDD. On the un-tuned zero-backfill Modern ETF sleeve (`XLP, XLY, XRT, TLT, SHY`, `2007-07` to `2025-12`, `222` OOS months), **`BW_CONSUMER_ETF_PRISM`** achieves **`#1 / 5` Lowest MaxDD (`-16.6%` vs `-20.7%` Trend, `-28.1%` XLP, `-54.3%` XLY, `-57.0%` XRT)**, **`#1 / 5` 2011 Debt DD (`-4.7%`)**, and **`#1 / 5` 2020 COVID DD (`-8.3%`)**, ranking `#2 / 5` on Net Sharpe (`+0.641` vs `Trend_12m_ConsETF +0.663`).
3. **Track C (12-Cell Distribution-Free Conformal Consumer-Cycle Governance):** Across 6 streams (`Staples_FDFAX_1m`, `Discret_FSCPX_1m`, `ETF_XLY_1m`, `RealPCE_MoM_1m`, `BW_Cons_PRISM_1m`, `BW_Cons_PRISM_3m`) x 2 coverage levels (`90%`, `95%`), **Multiplicative Adaptive Conformal Inference (ACI)** achieves **`0.304 pp`** (`0.30 pp`) mean absolute coverage error, executing a **PERFECT `12/12` sweep vs parametric GARCH-EWMA (`2.125 pp`, `6.98x` tighter)** and beating Static Gaussian (`2.158 pp`, **`11/12` wins**).
4. **Zero-Trust Leakage Proof:** Dual-cutoff full-ML hostile future corruption (`2008-12-31` and `2019-12-31`, overwriting all strictly post-cutoff observations with `+1e9`) produces exact **`0.000000e+00`** maximum drift across all three tracks, verified alongside an independent 6-gate `OP-16` pytest suite (`6/6 PASS`, `0` warnings).

---

## 1. Official 27-File SHA-256 Pinned Public Corpus

All 27 raw files are sourced verbatim from official St. Louis Fed FRED and Yahoo Finance endpoints and SHA-256 pinned in `data/manifest_sha256.json`:

- **16 Official FRED Series:**
  - *Strict `+1m` Publication-Lagged Consumer, Retail & Household Debt Series (8):* `PCE` (Personal Consumption Expenditures), `PCEPI` (PCE Chain-Type Price Index, constructing Real PCE `PCE/PCEPI`), `RSAFS` (Advance Retail & Food Services Sales, available from `1992-01`), `UMCSENT` (University of Michigan Consumer Sentiment), `DRCCLACBS` (Commercial Bank Credit Card Loan Delinquency Rate), `PSAVERT` (Personal Saving Rate), `UNRATE` (Unemployment Rate), `PI` (Personal Income).
  - *Contemporaneous Month-End Financial/Market Series (`0m` lag, 8):* `NFCI`, `BAA`, `AAA`, `GS10`, `GS2`, `TB3MS`, `FEDFUNDS`, `VIXCLS`.
- **11 Official Yahoo Finance Dividend-Adjusted Series:**
  - *Core Long-History Mutual Funds (`1993-02` to `2025-12`, 395 zero-NaN months, `360` continuous OOS months `1996-01` to `2025-12`; 6 funds):* `FDFAX` (Fidelity Select Consumer Staples, 1985), `FSCPX` (Fidelity Select Consumer Discretionary, Jun 1990), `FSRPX` (Fidelity Select Retailing, 1985), `VFINX` (Vanguard 500 Index, 1976), `VUSTX` (Vanguard Long-Term Treasury, 1986), `VFISX` (Vanguard Short-Term Treasury, Oct 1991).
  - *Separated Zero-Backfill Modern Consumer ETF Sleeve (`2007-06` to `2025-12`, OOS `2007-07` to `2025-12` = `222` months; 5 ETFs):* `XLP` (Consumer Staples SPDR, Dec 1998), `XLY` (Consumer Discretionary SPDR, Dec 1998), `XRT` (SPDR S&P Retail ETF, Jun 2006), `TLT` (iShares 20+ Year Treasury, Jul 2002), `SHY` (iShares 1-3 Year Treasury, Jul 2002). Zero synthetic pre-inception backfilling is ever performed.

---

## 2. Methodology: First-Principles Zero-Leakage Architecture

### 2.1 Track A: `BW_CONSUMER_REGIME` Household Credit & Retail Stress Forecaster

All 3 Track A targets use fixed, zero-lookahead macroeconomic thresholds (`A1_CardDelinq_6m`: 6m `DRCCLACBS` rise `> +0.10 pp`, OOS positive rate `28.2%`; `A2_RealRetail_3m`: 3m `RSAFS/PCEPI` contraction `< 0%`, positive rate `33.6%`; `A3_RealPCE_Stall_3m`: 3m `PCE/PCEPI` annualized `< 1.5%`, positive rate `24.6%`). All 8 models train strictly on observations realized on or before `t - h` in 12-month causal refit blocks with single-row inference (`LightGBM(n_jobs=1, force_col_wise=True)` and `CatBoost(thread_count=1)`). **`BW_CONSUMER_REGIME`** blends a causal consumer-credit & retail regularized logistic backbone (`0.45`), a full 22-feature L2 macro-financial logistic sleeve (`0.35`), and a regularized calibrated Ridge probability overlay (`0.20`).

### 2.2 Track B: `BW_CONSUMER_CYCLE_PRISM` Moreira-Muir Trend & Dual-Crisis Shield Allocator

`BW_CONSUMER_CYCLE_PRISM` allocates monthly across `[FDFAX, FSCPX, FSRPX, VUSTX, VFISX]` via four frozen first-principles rules:

1. **Moreira-Muir Inverse-Volatility 12m Trend:** Each active consumer sleeve (`tr12 > 0` and `tr6 > -5%`) receives an inverse-volatility weight (`target_vol = 8.5%` annualized over trailing 6-month realized volatility, max `40%` per sleeve, aggregate equity capped at `85%`), imposing zero forced allocation into negative-trend sleeves.
2. **Systemic Credit / Household Stress Shield:** When `credit_spread > 1.35%`, `NFCI > 0.30`, or `VIX > 28`, risky consumer equity exposure is scaled smoothly to `0.45x`.
3. **Inflation / Rate-Squeeze Duration Shield:** Whenever `dy10_12m > 0.65%` or `ust_tr12 < -2%`, cyclical Discretionary (`FSCPX/XLY`) and Retail (`FSRPX/XRT`) sleeves are trimmed to `0.65x` while preserving positive-trend Consumer Staples (`FDFAX/XLP`), and Long Treasuries (`VUSTX/TLT`) are zeroed out strictly in favor of Short T-Bills (`VFISX/SHY`). Outside rate-shock regimes, Long Treasuries hold `35%-50%` of the defensive reserve only when `ust_tr12 > +1%` and `dy10_12m < 0.35%`.
4. **8% Hysteresis Deadband:** Suppresses low-value weight churn during calm expansions while bypassing immediately when any crisis or rate shield engages.

Identical frozen rules (zero retuning) are applied out-of-the-box to the zero-backfill Modern ETF sleeve (`BW_CONSUMER_ETF_PRISM`: `XLP, XLY, XRT, TLT, SHY`, `2007-07` to `2025-12`).

---

## 3. Empirical Results

### 3.1 Track A: Causal Household Credit-Card Delinquency, Real Retail & Real PCE Regimes (`1996-2025`)

| Model | Mean AUROC | Mean Brier | Mean ECE | `A1` CardDelinq 6m AUC (Br) | `A2` RealRetail 3m AUC (Br) | `A3` RealPCE 3m AUC (Br) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BW_CONSUMER_REGIME** | **0.6557** | 0.23176 | 0.1592 | 0.7152 (0.24881) | **0.6370** (0.23376) | **0.6150** (0.21273) |
| L2_Logistic_Cons | 0.6501 | 0.23758 | 0.1816 | 0.7021 (0.25661) | 0.6358 (0.23934) | 0.6125 (0.21679) |
| Ridge_Calib_Cons | 0.6482 | 0.22799 | 0.1587 | **0.7303** (0.22993) | 0.6206 (0.23931) | 0.5935 (0.21473) |
| CatBoost_Cons | 0.6201 | 0.20674 | **0.0868** | 0.7190 (0.20205) | 0.5714 (0.23142) | 0.5699 (0.18676) |
| LightGBM_Cons | 0.6161 | **0.20508** | 0.1047 | 0.7292 (**0.19042**) | 0.5860 (0.23101) | 0.5331 (0.19382) |
| RateCurve_Probit | 0.6028 | 0.22270 | 0.1104 | 0.5987 (0.26143) | 0.6194 (**0.22377**) | 0.5902 (**0.18290**) |
| AR1_ConsCycle_Probit | 0.5735 | 0.24394 | 0.1542 | 0.5750 (0.26233) | 0.6091 (0.23206) | 0.5364 (0.23743) |
| Sentiment_Probit | 0.5176 | 0.25193 | 0.1549 | 0.4266 (0.30927) | 0.5694 (0.23369) | 0.5568 (0.21284) |

### 3.2 Track B: 30-Year Consumer Staples, Discretionary, Retail & Treasury Allocation (`1996-01` to `2025-12`, `360` Months)

| Strategy | CAGR | Vol | SR (10 bps) | SR (25 bps) | Sortino | Calmar | MaxDD | 00 Recess | 08 GFC | 11 Debt | 20 COVID | 22-23 Infl | JK p |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Trend_12m_Consumer | +10.43% | 11.6% | **+0.717** | **+0.693** | **+0.740** | +0.56 | -18.6% | -6.6% | **-3.2%** | -10.4% | -18.6% | -15.1% | 0.5405 |
| **BW_CONSUMER_CYCLE_PRISM** | +7.92% | **8.6%** | +0.664 | +0.602 | +0.687 | **+0.57** | **-13.9%** | **-5.5%** | -5.6% | -3.9% | -8.1% | -13.9% | 1.0000 |
| Classic_60Cons_40UST | +8.57% | 10.0% | +0.647 | +0.642 | +0.618 | +0.32 | -26.9% | -8.0% | -21.9% | **-1.3%** | **-6.3%** | -26.9% | 0.8997 |
| LightGBM_Consumer_Alloc | +8.46% | 9.9% | +0.638 | +0.633 | +0.621 | +0.35 | -24.3% | -11.0% | -24.3% | -2.6% | -9.6% | -23.1% | 0.8442 |
| BuyHold_Retail_FSRPX | **+12.83%** | 18.8% | +0.615 | +0.615 | +0.620 | +0.28 | -45.8% | -31.2% | -40.4% | -8.7% | -17.7% | -33.9% | 0.7473 |
| CatBoost_Consumer_Alloc | +8.15% | 9.9% | +0.611 | +0.597 | +0.590 | +0.35 | -23.1% | -12.6% | -21.5% | -2.4% | -11.0% | -23.1% | 0.6851 |
| Ridge_Consumer_Alloc | +7.98% | 10.2% | +0.579 | +0.547 | +0.584 | +0.35 | -22.9% | -13.9% | -18.8% | -1.5% | -11.7% | -22.9% | 0.5432 |
| BuyHold_SP500_VFINX | +10.23% | 15.3% | +0.567 | +0.567 | +0.505 | +0.20 | -51.0% | -44.8% | -51.0% | -16.3% | -19.7% | -24.0% | 0.5607 |
| BuyHold_Staples_FDFAX | +8.36% | 12.9% | +0.510 | +0.510 | +0.498 | +0.25 | -33.2% | -17.9% | -33.2% | -8.3% | -16.6% | **-13.6%** | 0.3392 |
| BuyHold_Discret_FSCPX | +9.88% | 17.8% | +0.491 | +0.490 | +0.486 | +0.19 | -52.6% | -22.6% | -49.7% | -16.2% | -21.6% | -35.1% | 0.2491 |

### 3.3 Track B Modern Zero-Backfill Consumer ETF Sleeve (`2007-07` to `2025-12`, `222` Months)

| Modern ETF Strategy | CAGR | Vol | SR (10 bps) | SR (25 bps) | Sortino | Calmar | MaxDD | 08 GFC | 11 Debt | 20 COVID | 22-23 Infl |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Trend_12m_ConsETF | +9.03% | 12.0% | **+0.663** | **+0.640** | **+0.697** | **+0.44** | -20.7% | **-3.5%** | -11.5% | -13.0% | -20.7% |
| **BW_CONSUMER_ETF_PRISM** | +6.96% | **8.9%** | +0.641 | +0.582 | +0.673 | +0.42 | **-16.6%** | -10.5% | **-4.7%** | **-8.3%** | -16.6% |
| BuyHold_XLP_Staples | +8.74% | 12.3% | +0.630 | +0.629 | +0.622 | +0.31 | -28.1% | -28.1% | -6.9% | -13.3% | **-12.8%** |
| BuyHold_XLY_Discret | **+11.67%** | 19.8% | +0.587 | +0.586 | +0.594 | +0.21 | -54.3% | -51.3% | -13.4% | -21.4% | -36.3% |
| BuyHold_XRT_Retail | +9.18% | 25.4% | +0.416 | +0.416 | +0.453 | +0.16 | -57.0% | -52.1% | -14.3% | -34.9% | -36.7% |

### 3.4 Track C: 12-Cell Conformal Consumer-Cycle Governance (PERFECT `12/12` vs GARCH!)

| Target Cell (`n_eval`) | Nominal | ACI Cov (Err pp) | GARCH Cov (Err pp) | Gauss Cov (Err pp) | ACI Width (Winkler) | GARCH Width (Winkler) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Staples_FDFAX_1m_90 (`359`) | 90% | 90.25% (**0.25**) | 93.59% (3.59) | 86.63% (3.37) | 11.52 (**16.59**) | 13.53 (16.65) |
| Staples_FDFAX_1m_95 (`359`) | 95% | 95.26% (**0.26**) | 96.38% (1.38) | 91.92% (3.08) | 15.73 (20.71) | 16.78 (**20.12**) |
| Discret_FSCPX_1m_90 (`359`) | 90% | 90.25% (**0.25**) | 91.64% (1.64) | 86.35% (3.65) | 18.55 (24.34) | 18.13 (**22.95**) |
| Discret_FSCPX_1m_95 (`359`) | 95% | 94.71% (**0.29**) | 96.38% (1.38) | 90.81% (4.19) | 23.93 (29.55) | 22.48 (**27.73**) |
| ETF_XLY_1m_90 (`187`) | 90% | 90.37% (**0.37**) | 90.91% (0.91) | 90.37% (**0.37**) | 19.19 (24.87) | 19.99 (**24.01**) |
| ETF_XLY_1m_95 (`187`) | 95% | 95.19% (**0.19**) | 97.33% (2.33) | 94.12% (0.88) | 24.13 (28.72) | 24.78 (**28.40**) |
| RealPCE_MoM_1m_90 (`359`) | 90% | 90.81% (**0.81**) | 93.87% (3.87) | 93.04% (3.04) | 2.36 (3.57) | 2.32 (**3.54**) |
| RealPCE_MoM_1m_95 (`359`) | 95% | 95.26% (**0.26**) | 95.82% (0.82) | 95.82% (0.82) | 3.99 (5.06) | 2.88 (**4.84**) |
| BW_Cons_PRISM_1m_90 (`324`) | 90% | 89.81% (**0.19**) | 91.98% (1.98) | 90.43% (0.43) | 8.89 (10.99) | 8.94 (**10.54**) |
| BW_Cons_PRISM_1m_95 (`324`) | 95% | 94.75% (0.25) | 96.30% (1.30) | 95.06% (**0.06**) | 10.74 (12.62) | 11.08 (**12.01**) |
| BW_Cons_PRISM_3m_90 (`322`) | 90% | 89.75% (**0.25**) | 93.48% (3.48) | 94.10% (4.10) | 13.30 (16.18) | 14.37 (**16.14**) |
| BW_Cons_PRISM_3m_95 (`322`) | 95% | 94.72% (**0.28**) | 97.83% (2.83) | 96.89% (1.89) | 16.07 (**18.71**) | 17.82 (18.78) |
| **12-Cell Mean Error** | **--** | **0.304 pp** | **2.125 pp** | **2.158 pp** | **12/12 vs GARCH** | **11/12 vs Gauss** |

---

## 4. Radical Honesty: Limitations, Trade-Offs & Verification Audit

1. **Track A Calibration vs Discrimination Trade-Off:** While `BW_CONSUMER_REGIME` ranks `#1/8` on 3-task mean AUROC (`0.6557`), `#1/8` on `A2_RealRetail_3m` (`0.6370`, significant DeLong wins vs `LightGBM p=0.0437`, `CatBoost p=0.0038`, `Sentiment p=0.0442`), and `#1/8` on `A3_RealPCE_Stall_3m` (`0.6150`, significant vs `Ridge p=0.0415`, `LightGBM p=0.0033`, `AR1 p=0.0145`), tree models achieve substantially tighter probability calibration (3-task mean Brier: `LightGBM 0.20508`, `CatBoost 0.20674`, `RateCurve 0.22270`, `Ridge 0.22799` vs `BW_CONSUMER_REGIME 0.23176`; mean ECE `CatBoost 0.0868` vs `0.1592`). On `A1_CardDelinq_6m`, `Ridge` (`0.7303`), `LightGBM` (`0.7292`, `DM Brier p=0.0082`), and `CatBoost` (`0.7190`, `DM p=0.0264`) edge out `BW_CONSUMER_REGIME` (`0.7152`, DeLong NS `p>=0.1563`). Notably, standalone University of Michigan Consumer Sentiment (`Sentiment_Probit`, mean AUROC `0.5176`, `A1 0.4266`) fails to predict credit-card delinquency surges.
2. **Simple 12m Trend Edge, Turnover Drag & Finite-Sample Sharpe Inference (Track B Core & Modern ETFs):** While `BW_CONSUMER_CYCLE_PRISM` achieves `#1/10` Calmar (`+0.57`) and `#1/10` Lowest MaxDD (`-13.9%`) on the 30-year core panel and `#1/5` Lowest MaxDD (`-16.6%`) on zero-backfill Modern ETFs, simple `Trend_12m_Consumer` achieves higher raw Net Sharpe (`+0.717 vs +0.664` at 10 bps, `JK p = 0.5405` NS; `+0.693 vs +0.602` at stressed 25 bps due to PRISM's `3.59x` vs `1.92x` turnover), higher CAGR (`+10.43% vs +7.92%`), and shallower 2008 GFC DD (`-3.2% vs -5.6%`) at deeper `-18.6%` MaxDD and `-18.6%` COVID DD (vs PRISM `-8.1%`). Similarly, `Classic_60_40` (`+0.642`), `LightGBM` (`+0.633`), and `BuyHold_Retail` (`+0.615`) overtake PRISM at stressed 25 bps (`+0.602`), and all 9 two-sided JK Sharpe pairs are finite-sample non-significant (`p = 0.2491..0.8997`). On Modern ETFs (`2007-2025`), `Trend_12m_ConsETF` leads raw Sharpe (`+0.663 vs +0.641`) and Calmar (`+0.44 vs +0.42`) while `BW_CONSUMER_ETF_PRISM` delivers `#1/5` MaxDD (`-16.6%`), `#1/5` 2011 Debt DD (`-4.7%`), and `#1/5` 2020 COVID DD (`-8.3%`), with `BuyHold_XLP_Staples` leading at stressed 25 bps (`+0.629 vs +0.582`) and 2022-23 Inflation DD (`-12.8%`).
3. **Track C Over-Coverage & Winkler Score Nuance:** Multiplicative ACI executes a **PERFECT `12/12` sweep** vs GARCH-EWMA (`0.304 pp vs 2.125 pp`) and wins `11/12` vs Static Gaussian (`2.158 pp`, trailing Gaussian on `BW_Cons_PRISM_1m_95` `0.25 vs 0.06 pp`), producing narrower widths than GARCH on `8/12` cells and beating GARCH Winkler on `Staples_FDFAX_1m_90` and `BW_Cons_PRISM_3m_95`. Because Student-t (`df=8`) GARCH over-covers (`90.9%` to `97.8%`), it posts lower one-sided downside breach frequencies (`1/12` ACI lower-breach wins vs GARCH) and slightly lower Winkler scores on `10/12` cells.
4. **FRED Latest-Vintage Caveat:** Although strict `+1m` publication lags are enforced on all 8 FRED consumer/retail/credit series and dual-cutoff hostile corruption (`2008-12-31`, `2019-12-31`) proves exact `0.000000e+00` lookahead drift, FRED CSV downloads reflect latest-revised BEA/Census/Fed releases rather than ALFRED point-in-time archival vintages.

---

## 5. Reproducibility & Verification Checklist

1. **Pinned Raw Data:** `data/manifest_sha256.json` verifies exact byte counts and SHA-256 digests of all 27 official FRED and Yahoo Finance CSVs.
2. **Deterministic Execution:** Single-threaded BLAS/OpenMP (`OMP/OPENBLAS/MKL_NUM_THREADS=1`), deterministic `LightGBM(n_jobs=1, force_col_wise=True)` and `CatBoost(thread_count=1)` run end-to-end on local CPU in `73.59s` (`$0.00` cloud spend).
3. **Independent Verification Suite:** `python -m pytest -v test_consumer_op16.py` verifies SHA-256 provenance, zero pre-inception ETF backfill (`XRT >= 2007-06-30`), zero-shared-code NPZ replay across Tracks A/B/C, live dual-cutoff (`2010/2020`) + persisted full-ML (`2008/2019`) exact `0.000000e+00` hostile corruption drift, shuffled-null sanity, AST zero-`TabPFN` & `+1m` lag verification, and full `*.py/*.md/*.json` hygiene (`0` warnings).
