#!/usr/bin/env python3
"""Generate publication-grade figures for ARR-2026-1P88SB34HC8V492J v2."""

from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "paper" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.grid": True,
    "grid.alpha": 0.28,
})


def make_fig1() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Unified Diagonal Window Corridor (log2(N_lat / N_0) vs scale k)
    ks = list(range(0, 21))
    cw = 32.3
    for nc, col, ls in [(2, "#1f77b4", "--"), (3, "#2ca02c", "-"), (4, "#9467bd", "-.")]:
        b0 = 11.0 * nc / (48.0 * math.pi * math.pi)
        slope = 2.0 * b0 * cw
        ax1.plot(ks, [slope * k for k in ks], color=col, linestyle=ls, linewidth=1.8,
                 label=rf"Audited window $SU({nc})$: $2 b_0 c_w \approx {slope:.2f}\,k$")
    ax1.plot(ks, [2.0 * k for k in ks], color="#d62728", linewidth=2.1,
             label=r"Unified diagonal ($\alpha=1$): $L_k/a_k \propto 2^{2k}$")
    ax1.plot(ks, [1.0 * k for k in ks], color="#555555", linestyle=":", linewidth=1.6,
             label=r"Fixed-$L$ v1 trajectory ($\alpha=0$): $L/a_k \propto 2^{k}$")
    ax1.fill_between(ks, [1.0 * k for k in ks], [4.4999 * k for k in ks],
                     color="#2ca02c", alpha=0.08, label=r"$SU(3)$ diagonal corridor $\alpha \in (0, 3.4999)$")
    ax1.set_xlabel(r"Dyadic scale index $k$ ($a_k = a_0 2^{-k}$)")
    ax1.set_ylabel(r"$\log_2(N_{\mathrm{lat}}(k) / N_0)$")
    ax1.set_title(r"(a) Unified Diagonal Window Compatibility ($c_w = 32.3$)")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): d=2 Geometric 4^{-k} Summability vs d=4 Harmonic Divergence
    ms = list(range(0, 11))
    ns = [2 ** m for m in ms]
    h_exact = [sum(1.0 / j for j in range(1, n + 1)) for n in ns]
    h_lb = [1.0 + 0.5 * m for m in ms]
    g_sum = [4.0 / 3.0 * (1.0 - 4.0 ** (-n)) for n in ns]
    ax2.plot(ms, h_exact, "o-", color="#d62728", linewidth=1.8, markersize=4.5,
             label=r"$d=4$ harmonic partial sum $H(2^m) = \sum_{k=1}^{2^m} 1/k$")
    ax2.plot(ms, h_lb, "--", color="#ff7f0e", linewidth=1.6,
             label=r"Lean 4 Cauchy lower bound $1 + m/2 \to \infty$")
    ax2.plot(ms, g_sum, "s-", color="#1f77b4", linewidth=1.8, markersize=4.5,
             label=r"$d=2$ Wilson RG-Cauchy sum $\sum_{k=0}^{2^m-1} 4^{-k} < 4/3$")
    ax2.axhline(4.0 / 3.0, color="#1f77b4", linestyle=":", linewidth=1.2)
    ax2.set_xlabel(r"Dyadic block index $m$ (partial sum length $N = 2^m$)")
    ax2.set_ylabel(r"Cumulative RG increment majorant")
    ax2.set_title(r"(b) $d=2$ Geometric Convergence vs. $d=4$ Harmonic Divergence")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(OUT / "fig1_diagonal_window_and_summability.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Exact Finite-Temperature cosh-Effective Mass on S^1_beta x T_L^3
    weights = [5/7, 3/11, 2/5, 1/9, 7/13]
    d_vals = [1.5, 2.0, 2.5, 3.0, 4.0]
    energies = [math.log(d) for d in d_vals]
    gap = energies[0]
    for beta, col, marker in [(10, "#9467bd", "^"), (14, "#1f77b4", "o"), (24, "#2ca02c", "s")]:
        half = beta // 2
        ts = list(range(1, half))
        meffs = []
        for t in ts:
            def f_at(step: int) -> float:
                u = abs(half - step)
                return sum(w * math.cosh(e * u) / math.cosh(e * half) for w, e in zip(weights, energies))
            ratio = (f_at(t - 1) + f_at(t + 1)) / (2.0 * f_at(t))
            meffs.append(math.acosh(ratio))
        ax1.plot(ts, meffs, marker=marker, color=col, linewidth=1.7, markersize=4.5,
                 label=rf"$\beta/a = {beta}$ ($\cosh$-effective mass)")
    ax1.axhline(gap, color="#d62728", linestyle="--", linewidth=1.6,
                label=rf"Exact spectral gap $\Delta = \ln(3/2) \approx {gap:.4f}$")
    ax1.set_xlabel(r"Euclidean time separation $t / a$ ($1 \leq t < \beta/(2a)$)")
    ax1.set_ylabel(r"$m_{\mathrm{eff}}(\beta, t) = \mathrm{arccosh}\!\left(\frac{f_\beta(t-1)+f_\beta(t+1)}{2 f_\beta(t)}\right)$")
    ax1.set_title(r"(a) Exact Finite-$\beta$ $\cosh$-Effective Mass Monotonicity")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Panel (b): Sharp d=2 vs d=4 Gaussian Flux Dichotomy (Effective String Tension vs R)
    rs = [4, 6, 8, 12, 16, 24, 32]
    d2_sigma = [0.5 for _ in rs]
    d4_eff = []
    for R in rs:
        ic_r = sum(1.0 / ((s - t) ** 2 + R ** 2) for s in range(R) for t in range(R))
        d4_eff.append(ic_r / (R * R))
    d4_fit = [0.88 / (R * R) for R in rs]
    ax2.loglog(rs, d2_sigma, "s-", color="#d62728", linewidth=1.8, markersize=5,
               label=r"$d=2$ Gaussian flux ($g^2=1$): $\chi_{\mathrm{GFF}}^{(2\mathrm{D})}(R,R) = g^2/2 = 0.5$")
    ax2.loglog(rs, d4_eff, "o-", color="#1f77b4", linewidth=1.8, markersize=5,
               label=r"$d=4$ lattice dipole cross-term $I_{\mathrm{cross}}(R)/R^2$")
    ax2.loglog(rs, d4_fit, "--", color="#2ca02c", linewidth=1.4,
               label=r"Exact $O(1/R^2)$ scaling envelope ($0.88 / R^2$)")
    ax2.set_xlabel(r"Square loop side $R$ (lattice units)")
    ax2.set_ylabel(r"Normalized area-law density (log scale)")
    ax2.set_title(r"(b) Sharp $d=2$ Area Law vs. $d=4$ Perimeter Obstruction")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(OUT / "fig2_thermal_cosh_and_gaussian_dichotomy.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("Generated fig1 and fig2 in", OUT)
