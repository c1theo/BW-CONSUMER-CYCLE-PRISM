"""Generate 300-DPI 4-panel executive dashboard for BW-CONSUMER-CYCLE-PRISM."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import json
import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent
RES_DIR = ROOT / "results"


def main() -> None:
    s = json.loads((RES_DIR / "bw_consumer_prism_summary.json").read_text(encoding="utf-8"))
    npz = np.load(RES_DIR / "consumer_oos.npz", allow_pickle=False)
    dates = pd.to_datetime(npz["oos_dates"])

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.titlesize": 10.0,
        "axes.titleweight": "bold",
        "axes.edgecolor": "#334E68",
        "axes.linewidth": 0.8,
    })

    fig, axes = plt.subplots(2, 2, figsize=(14.5, 9.2), dpi=300)
    fig.patch.set_facecolor("white")

    # Panel A: 30-Yr Log Wealth Across 5 Consumer Crises
    ax = axes[0, 0]
    tb_sum = s["track_b"]["summary"]
    curves = [
        ("BW_CONSUMER_CYCLE_PRISM", "BW-CONSUMER-PRISM", "#0B3D5C", "-", 2.3),
        ("Classic_60Cons_40UST", "Classic 60/40 Cons/UST", "#6B4C9A", "-.", 1.3),
        ("BuyHold_Staples_FDFAX", "Cons. Staples (FDFAX)", "#1F77B4", "--", 1.2),
        ("BuyHold_Discret_FSCPX", "Discretionary (FSCPX)", "#E67E22", ":", 1.3),
        ("BuyHold_SP500_VFINX", "S&P 500 (VFINX)", "#B22222", "-", 1.1),
    ]
    for key, lbl, col, ls, lw in curves:
        eq = np.cumprod(1.0 + npz[f"tb_net10_{key}"])
        d = tb_sum[key]
        ax.plot(dates, eq, label=f"{lbl} (SR {d['sharpe_10bps']:+.2f}, DD {d['max_dd']*100:.0f}%)", color=col, ls=ls, lw=lw)

    crises = [
        ("2000-03-01", "2002-12-31", "00-02\nRecess", "#F4CCCC", 1.12),
        ("2007-10-01", "2009-06-30", "08\nGFC", "#FCE5CD", 1.12),
        ("2011-04-01", "2011-12-31", "11\nDebt", "#E8DAEF", 1.80),
        ("2020-01-01", "2020-06-30", "20\nCov", "#FFF2CC", 1.80),
        ("2022-01-01", "2023-10-31", "22-23\nInfl", "#D9EAD3", 1.12),
    ]
    ax.set_yscale("log")
    ylo, yhi = ax.get_ylim()
    ax.set_ylim(max(0.45, ylo * 0.72), yhi * 1.45)
    for st, en, txt, fc, ymult in crises:
        t0, t1 = pd.Timestamp(st), pd.Timestamp(en)
        ax.axvspan(t0, t1, color=fc, alpha=0.45, zorder=0)
        mid = t0 + (t1 - t0) / 2
        ax.text(mid, ax.get_ylim()[0] * ymult, txt, ha="center", va="bottom", fontsize=6.4, fontweight="bold", color="#2C3E50")
    ax.set_title("A. Track B: 30-Yr Consumer, Staples & Retail Wealth (Log Scale)")
    ax.set_ylabel("Cumulative Growth of USD 1 (10 bps TC)")
    ax.grid(True, ls="--", alpha=0.3)
    ax.legend(loc="upper left", fontsize=7.2, framealpha=0.92)

    # Panel B: All 10 Allocators Ranked by Net Sharpe
    ax = axes[0, 1]
    ranked = sorted(tb_sum.items(), key=lambda kv: kv[1]["sharpe_10bps"])
    names_b = [k.replace("_", " ") for k, _ in ranked]
    srs = [v["sharpe_10bps"] for _, v in ranked]
    cols_b = ["#0B3D5C" if k == "BW_CONSUMER_CYCLE_PRISM" else "#5DADE2" for k, _ in ranked]
    y_pos = np.arange(len(names_b))
    ax.barh(y_pos, srs, color=cols_b, height=0.68)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names_b, fontsize=7.5)
    max_sr = max(srs)
    ax.set_xlim(0.0, max_sr + 0.72)
    for i, (k, v) in enumerate(ranked):
        wt = "bold" if k == "BW_CONSUMER_CYCLE_PRISM" else "normal"
        ax.text(
            v["sharpe_10bps"] + 0.02, i,
            f"{v['sharpe_10bps']:+.3f} (DD {v['max_dd']*100:.1f}%, 22I {v['dd_22_infl']*100:.1f}%)",
            va="center", fontsize=7.0, fontweight=wt, color="#102A43",
        )
    ax.set_title("B. Track B: All 10 Consumer-Cycle Allocators (SR & 2022 DD)")
    ax.set_xlabel("Annualized Net Sharpe Ratio (10 bps TC, 360 OOS Months)")
    ax.grid(axis="x", ls="--", alpha=0.3)

    # Panel C: Track A 3-Task AUROC
    ax = axes[1, 0]
    ta_mean = s["track_a"]["mean_3task"]
    a1 = s["track_a"]["tasks"]["A1_CardDelinq_6m"]["summary"]
    a2 = s["track_a"]["tasks"]["A2_RealRetail_3m"]["summary"]
    a3 = s["track_a"]["tasks"]["A3_RealPCE_Stall_3m"]["summary"]
    ranked_a = sorted(ta_mean.keys(), key=lambda m: ta_mean[m]["mean_auroc"])
    y_a = np.arange(len(ranked_a))
    h_bar = 0.25
    v1 = [a1[m]["auroc"] for m in ranked_a]
    v2 = [a2[m]["auroc"] for m in ranked_a]
    v3 = [a3[m]["auroc"] for m in ranked_a]
    ax.barh(y_a + h_bar, v1, height=h_bar, color="#0B3D5C", label="Card Delinq (h=6m)")
    ax.barh(y_a, v2, height=h_bar, color="#3498DB", label="Real Retail (h=3m)")
    ax.barh(y_a - h_bar, v3, height=h_bar, color="#E67E22", label="Real PCE Stall (h=3m)")
    ax.set_yticks(y_a)
    ax.set_yticklabels([m.replace("_", " ") for m in ranked_a], fontsize=7.6)
    ax.set_ylim(-0.6, len(ranked_a) + 0.45)
    mx_all = max(max(v1), max(v2), max(v3))
    ax.set_xlim(0.42, max(0.95, mx_all + 0.14))
    for i, m in enumerate(ranked_a):
        mx = max(a1[m]["auroc"], a2[m]["auroc"], a3[m]["auroc"])
        wt = "bold" if m == "BW_CONSUMER_REGIME" else "normal"
        ax.text(mx + 0.010, i, f"Mean {ta_mean[m]['mean_auroc']:.3f}", va="center", fontsize=7.3, fontweight=wt)
    ax.set_title("C. Track A: Household Credit & Retail-Consumption Stress AUROC")
    ax.set_xlabel("Out-of-Sample AUROC (Strict +1m BEA/Census/Fed Publication Lags)")
    ax.grid(axis="x", ls="--", alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.995), ncol=3, fontsize=7.0, framealpha=0.95)

    # Panel D: Track C 12-Cell Conformal Error
    ax = axes[1, 1]
    tc = s["track_c"]
    cells = list(tc["cells"].items())
    x = np.arange(len(cells))
    w = 0.26
    e_aci = [c["aci"]["err_pp"] for _, c in cells]
    e_gar = [c["garch"]["err_pp"] for _, c in cells]
    e_gau = [c["gauss"]["err_pp"] for _, c in cells]
    ax.bar(x - w, e_aci, width=w, color="#0B3D5C", label=f"Multiplicative ACI (Mean {tc['mean_aci_err_pp']:.2f} pp)")
    ax.bar(x, e_gar, width=w, color="#E67E22", label=f"GARCH-EWMA (Mean {tc['mean_garch_err_pp']:.2f} pp)")
    ax.bar(x + w, e_gau, width=w, color="#95A5A6", label=f"Static Gaussian (Mean {tc['mean_gauss_err_pp']:.2f} pp)")
    short_lbls = [
        "Stpl 90%", "Stpl 95%", "Disc 90%", "Disc 95%", "XLY 90%", "XLY 95%",
        "RPCE 90%", "RPCE 95%", "P1m 90%", "P1m 95%", "P3m 90%", "P3m 95%",
    ]
    ax.set_xticks(x)
    ax.set_xticklabels(short_lbls, rotation=32, ha="right", fontsize=7.3)
    ax.set_ylabel("|Empirical Coverage - Nominal| (pp, Lower = Better)")
    ax.set_ylim(0, max(max(e_gar), max(e_gau)) * 1.25)
    ax.set_title("D. Track C: 12-Cell Consumer-Cycle Conformal Coverage Error")
    ax.grid(axis="y", ls="--", alpha=0.3)
    ax.legend(loc="upper left", fontsize=7.3, framealpha=0.92)

    drift = max(v["overall_max_drift"] for v in s["hostile_corruption"].values())
    fig.suptitle(
        "BW-CONSUMER-CYCLE-PRISM: 34-Year Zero-Leakage Consumer Cycle, Retail Sales & Household Credit Benchmark\n"
        f"Deen Aslam, Theo Coleman (BespokeWorks AI Ltd) | Benchmark #31 | {s['official_files_count']} Official Files | "
        f"{s['track_b']['n_oos']} OOS Mos | Dual Drift = {drift:.6e}",
        fontsize=11.0,
        fontweight="bold",
        y=0.985,
    )
    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.935])
    out_png = RES_DIR / "bw_consumer_prism_dashboard.png"
    fig.savefig(out_png, dpi=300)
    plt.close(fig)
    print(f"Saved dashboard -> {out_png} ({out_png.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
