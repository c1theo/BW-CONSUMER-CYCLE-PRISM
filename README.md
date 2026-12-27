# BW-CONSUMER-CYCLE-PRISM

**34-Year Zero-Leakage US Consumer Spending, Retail Sales, Household Credit Delinquency, and Consumer-Cycle Rotation Benchmark (1993-2025)**

**Authors:** Deen Aslam, Theo Coleman (BespokeWorks AI Ltd, Birmingham, UK)  
**Preprint:** BespokeWorks AI Preprint #240 (Benchmark #31) | `BW_CONSUMER_CYCLE_PRISM_PREPRINT.pdf` (CC-BY-4.0)  
**Code License:** MIT

## Headline Verified Results (`360` OOS Months, `1996-2025`, `27` Official FRED/Yahoo Files)

- **Zero-Leakage Audit:** Dual-cutoff full-ML hostile future corruption (`2008-12-31`, `2019-12-31`, `+1e9`) = **`0.000000e+00`** max drift across Tracks A, B, and C; independent zero-shared-code NPZ replay = **`0.000e+00`** drift; `pytest -v test_consumer_op16.py` = **`6/6 PASS` (`0` warnings)**.
- **Track A (Causal Credit-Card Delinquency, Real Retail & Real PCE Regimes, `3` tasks x `8` models):** `BW_CONSUMER_REGIME` ranks **`#1/8`** overall 3-task mean AUROC (**`0.6557`**: `0.7152 / 0.6370 / 0.6150`), **`#1/8`** on Real Retail (`0.6370`), and **`#1/8`** on Real PCE (`0.6150`), while disclosing tighter tree Brier/ECE calibration (`LightGBM 0.20508`, `CatBoost 0.20674`) and `A1` AUROC edges for `Ridge/LightGBM/CatBoost`.
- **Track B Core (`10` Allocators, `10/25 bps` TC):** `BW_CONSUMER_CYCLE_PRISM` achieves **`#1/10` Calmar (`+0.57`)** and **`#1/10` Lowest MaxDD (`-13.9%` vs `-52.6%` FSCPX & `-26.9%` Classic 60/40)** with `+7.92%` CAGR at `8.6%` vol and `+0.664` Net Sharpe (disclosing simple `Trend_12m_Consumer` `+0.717` Sharpe, `JK p=0.5405` NS, and `+10.43%` CAGR at deeper `-18.6%` MaxDD). On un-tuned zero-backfill Modern ETFs (`XLP/XLY/XRT/TLT/SHY`, `2007-2025`, `222` mos), `BW_CONSUMER_ETF_PRISM` ranks **`#1/5` Lowest MaxDD (`-16.6%`)**, **`#1/5` 2011 Debt (`-4.7%`)**, and **`#1/5` 2020 COVID (`-8.3%`)** (`#2/5` SR10 `+0.641` vs Trend `+0.663`).
- **Track C (`12`-Cell Conformal Governance):** Multiplicative ACI achieves **`0.304 pp`** mean error, executing a **PERFECT `12/12` sweep vs `GARCH-EWMA` (`2.125 pp`)** and **`11/12` wins vs `Static Gaussian` (`2.158 pp`)** (disclosing `GARCH` systematic over-coverage `90.9% to 97.8%`).

## Reproduce End-to-End

```bash
python consumer_data.py
python run_consumer_prism.py
python generate_consumer_plots.py
python -m pytest -v test_consumer_op16.py
```
