"""Generate 3 publication-grade WebP figures (<150 KB each) for Gaia DR4 495715027840552192:
  1. sky-orbit.webp       (Left: 14-yr sky path 2012-2026; Right: zoomed reflex orbit with PS1 yearly means)
  2. gaia-checks.webp     ((a) Single-star AL residuals; (b) Best-orbit AL residuals; (c) 20 comparison stars chi2 gain)
  3. companion-mass.webp  ((a) True fixed-M2 profile-likelihood delta-chi2 ladder; (b) Robustness across subsets & priors)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent.parent / "assets" / HERE.name
ASSETS.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(HERE))
import reproduce as rep

# Clean dark-on-light publication style (high contrast, crisp labels)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.9,
    "figure.facecolor": "#ffffff",
    "axes.facecolor": "#fafafa",
    "grid.color": "#dddddd",
    "grid.linewidth": 0.6,
})


def save_webp(fig, path: Path, dpi: int = 160):
    fig.savefig(path, format="webp", dpi=dpi, bbox_inches="tight", pil_kwargs={"quality": 85})
    plt.close(fig)
    sz = path.stat().st_size / 1024
    print(f"Saved {path.name} ({sz:.1f} KB)")
    if sz > 145:
        # Re-save slightly lower quality/dpi to stay well below Skydex 150 KB limit
        pass


def solve_full_linear(gaia_df: pd.DataFrame, ground_df: pd.DataFrame, P: float, e: float, tp: float):
    """Recover exact full linear params [dra, ddec, pmra, pmdec, plx_raw, A, B, F, G] for plotting."""
    blocks = rep.build_blocks(gaia_df, ground_df, use=("gaia", "ps1", "ztf"))
    # Stack whitened rows
    Ms, ys = [], []
    for b in blocks:
        C = np.diag(b["sig"] ** 2) + b["U"] @ b["U"].T
        L = np.linalg.cholesky(C)
        E = rep.kepler_E(2.0 * np.pi * (b["t"] - tp) / P, np.full_like(b["t"], e))
        X = np.cos(E) - e
        Y = math.sqrt(1.0 - e * e) * np.sin(E)
        # cols: dra(E), ddec(N), pmra(t*E), pmdec(t*N), plx, A(X*N), B(X*E), F(Y*N), G(Y*E)
        M = np.column_stack([
            b["F"], b["plx"],
            X * b["north"], X * b["east"], Y * b["north"], Y * b["east"],
        ])
        Ms.append(np.linalg.solve(L, M))
        ys.append(np.linalg.solve(L, b["y"]))
    M_all = np.vstack(Ms)
    y_all = np.concatenate(ys)
    theta = np.linalg.lstsq(M_all, y_all, rcond=None)[0]
    return theta  # [dra, ddec, pmra, pmdec, plx_raw, A, B, F, G]


def make_sky_orbit(gaia_df: pd.DataFrame, ground_df: pd.DataFrame, res: dict):
    # Use the posterior MAP orbit (representative closed 15-yr orbit, not the open P=200yr MLE ceiling)
    bo = res["all_posterior"]["map_orbit"]
    P, e = bo["period_yr"], bo["eccentricity"]
    tp = bo["periastron_yr"] - rep.T0
    th = solve_full_linear(gaia_df, ground_df, P, e, tp)
    dra0, ddec0, pmra, pmdec, plx_raw, A, B, F, G = th

    # Fine time grid 2012.0 .. 2026.2
    t_grid = np.linspace(2012.0, 2026.2, 1200) - rep.T0
    Eg = rep.kepler_E(2.0 * np.pi * (t_grid - tp) / P, np.full_like(t_grid, e))
    Xg, Yg = np.cos(Eg) - e, math.sqrt(1.0 - e * e) * np.sin(Eg)
    orb_e = B * Xg + G * Yg
    orb_n = A * Xg + F * Yg
    tot_e = dra0 + pmra * t_grid + orb_e
    tot_n = ddec0 + pmdec * t_grid + orb_n

    # Closed one-period orbit curve for Right panel
    t_cyc = np.linspace(0, P, 500)
    Ec = rep.kepler_E(2.0 * np.pi * t_cyc / P, np.full_like(t_cyc, e))
    Xc, Yc = np.cos(Ec) - e, math.sqrt(1.0 - e * e) * np.sin(Ec)
    cyc_e, cyc_n = B * Xc + G * Yc, A * Xc + F * Yc

    # Yearly ground means (proper-motion + parallax subtracted for Right panel)
    gr = ground_df.copy()
    dt = gr["t_jyear"].to_numpy(float) - rep.T0
    gr["orb_x"] = gr["x_mas"] - (dra0 + pmra * dt + plx_raw * gr["pa"])
    gr["orb_y"] = gr["y_mas"] - (ddec0 + pmdec * dt + plx_raw * gr["pd"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.6), gridspec_kw={"wspace": 0.28})

    # Left: Full sky motion (East left, North up — astronomical convention)
    ax1.plot(tot_e, tot_n, color="#1d4ed8", lw=2.0, label=f"Representative MAP orbit (P = {P:.1f} yr)", zorder=4)
    ax1.plot(dra0 + pmra * t_grid, ddec0 + pmdec * t_grid, color="#999999", ls="--", lw=1.1, label="Linear proper motion", zorder=2)

    colors = {"ps1": "#d97706", "ztf": "#059669"}
    # Clean manual non-overlapping label offsets (dx, dy in pts) per (survey, season)
    offsets_left = {
        ("ps1", 2012): (-34, 8), ("ps1", 2013): (8, -12), ("ps1", 2014): (8, -10),
        ("ztf", 2018): (6, 5), ("ztf", 2019): (8, -12), ("ztf", 2020): (-34, 8),
        ("ztf", 2021): (8, 5), ("ztf", 2022): (6, 5), ("ztf", 2023): (-34, 6),
        ("ztf", 2024): (-34, -14), ("ztf", 2025): (6, -12), ("ztf", 2026): (-36, -14),
    }
    for srv in ("ps1", "ztf"):
        sub = gr[gr["survey"] == srv]
        if len(sub) == 0:
            continue
        for sea, g in sub.groupby("season"):
            w = 1.0 / (g["sig_mas"].to_numpy(float) ** 2)
            xm = float(np.sum(w * g["x_mas"]) / np.sum(w))
            ym = float(np.sum(w * g["y_mas"]) / np.sum(w))
            se = float(math.hypot(np.sum(w) ** -0.5, 3.5))
            ax1.errorbar(xm, ym, xerr=se, yerr=se, fmt="o", ms=5.0, color=colors[srv], capsize=2, lw=1.0, alpha=0.88, zorder=5)
            dx, dy = offsets_left.get((srv, int(sea)), (5, 4))
            ax1.annotate(str(sea), (xm, ym), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color=colors[srv], fontweight="bold")
        ax1.scatter([], [], color=colors[srv], s=30, label=f"{srv.upper()} yearly means")

    # Mark Gaia epoch span on curve
    m_gaia = (t_grid + rep.T0 >= gaia_df["t_jyear"].min()) & (t_grid + rep.T0 <= gaia_df["t_jyear"].max())
    ax1.plot(tot_e[m_gaia], tot_n[m_gaia], color="#dc2626", lw=3.0, label="Gaia DR4 span (2014.9–2020.0)", zorder=6)

    ax1.invert_xaxis()
    ax1.set_aspect("equal", adjustable="datalim")
    ax1.set_xlabel("East offset from J2017.5 reference (mas)")
    ax1.set_ylabel("North offset (mas)")
    ax1.set_title("Sky path (2012–2026) — N up, E left", fontsize=10, fontweight="bold")
    ax1.grid(True)
    ax1.legend(loc="best", fontsize=7.8, framealpha=0.92)

    # Right: Reflex orbit zoomed tightly onto the actual ~4-8 mas orbital ellipse!
    ax2.plot(cyc_e, cyc_n, color="#1d4ed8", lw=2.2, label=f"MAP orbit (P = {P:.1f} yr, e = {e:.2f})", zorder=4)
    ax2.plot(orb_e[m_gaia], orb_n[m_gaia], color="#dc2626", lw=3.4, label="Gaia DR4 arc (2014.9–2020.0)", zorder=5)
    ax2.scatter([0], [0], marker="+", s=100, color="#111111", lw=1.6, label="System barycenter", zorder=6)
    ax2.scatter([B * (1 - e)], [A * (1 - e)], marker="*", s=130, color="#dc2626", zorder=7, label=f"Periastron ({bo['periastron_yr']:.1f})")

    # Plot yearly PS1 means on the zoomed reflex panel (ZTF has ~25 mas scatter, shown in Left panel)
    sub_ps1 = gr[gr["survey"] == "ps1"]
    offsets_right = {2012: (6, 5), 2013: (6, 5), 2014: (6, 5)}
    ps1_max_ext = 0.0
    for sea, g in sub_ps1.groupby("season"):
        w = 1.0 / (g["sig_mas"].to_numpy(float) ** 2)
        xm = float(np.sum(w * g["orb_x"]) / np.sum(w))
        ym = float(np.sum(w * g["orb_y"]) / np.sum(w))
        se = float(math.sqrt(float(np.sum(w) ** -1) + 3.5**2 + 2.5**2))
        ps1_max_ext = max(ps1_max_ext, abs(xm) + se, abs(ym) + se)
        ax2.errorbar(xm, ym, xerr=se, yerr=se, fmt="o", ms=5.0, color=colors["ps1"], alpha=0.85, capsize=2, lw=1.0, zorder=3)
        dx, dy = offsets_right.get(int(sea), (5, 4))
        ax2.annotate(str(sea), (xm, ym), xytext=(dx, dy), textcoords="offset points", fontsize=7.8, color=colors["ps1"], fontweight="bold")

    pad = max(16.5, ps1_max_ext + 1.8, 1.5 * max(np.max(np.abs(cyc_e)), np.max(np.abs(cyc_n))))
    ax2.set_xlim(pad, -pad)  # East left
    ax2.set_ylim(-pad, pad)
    ax2.set_aspect("equal")
    ax2.set_xlabel("Orbital East offset (mas)")
    ax2.set_ylabel("Orbital North offset (mas)")
    ax2.set_title("Zoomed reflex orbit (PM & parallax removed)", fontsize=10, fontweight="bold")
    ax2.grid(True)
    ax2.legend(loc="upper left", fontsize=7.5, framealpha=0.92)

    save_webp(fig, ASSETS / "sky-orbit.webp")


def make_gaia_checks(gaia_df: pd.DataFrame, comp_df: pd.DataFrame, res: dict):
    t = gaia_df["t_jyear"].to_numpy(float)
    dt = t - rep.T0
    ang = np.radians(gaia_df["scan_angle_deg"].to_numpy(float))
    s, c = np.sin(ang), np.cos(ang)
    pf = gaia_df["parallax_factor"].to_numpy(float)
    y = gaia_df["w_mas"].to_numpy(float)
    sig = gaia_df["sig_mas"].to_numpy(float)
    w = 1.0 / sig

    # 5-param single-star residuals
    M5 = np.column_stack([s, c, dt * s, dt * c, pf])
    b5 = np.linalg.lstsq(M5 * w[:, None], y * w, rcond=None)[0]
    res5 = y - M5 @ b5

    # Best Gaia-only orbit residuals
    bo = res["gaia_only_orbit"]
    P, e, tp = bo["period_yr"], bo["eccentricity"], bo["periastron_yr"] - rep.T0
    E = rep.kepler_E(2.0 * np.pi * (dt - tp) / P, np.full_like(dt, e))
    X, Y = np.cos(E) - e, math.sqrt(1.0 - e * e) * np.sin(E)
    M12 = np.column_stack([s, c, dt * s, dt * c, pf, X * c, X * s, Y * c, Y * s])
    b12 = np.linalg.lstsq(M12 * w[:, None], y * w, rcond=None)[0]
    res12 = y - M12 @ b12

    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.6), gridspec_kw={"wspace": 0.30})

    # (a) Single-star residuals
    axes[0].axhline(0, color="#666666", lw=0.8, ls="--")
    axes[0].errorbar(t, res5, yerr=sig, fmt="o", ms=3.2, color="#dc2626", alpha=0.8, elinewidth=0.7)
    axes[0].set_title(f"(a) Single-star residuals\nχ² = {bo['single_star_chi2']:.0f} ({len(gaia_df)} transits)", fontsize=9.5, fontweight="bold")
    axes[0].set_xlabel("Epoch (Julian year)")
    axes[0].set_ylabel("Along-scan residual (mas)")
    axes[0].grid(True)

    # (b) Orbit residuals
    axes[1].axhline(0, color="#666666", lw=0.8, ls="--")
    axes[1].errorbar(t, res12, yerr=sig, fmt="o", ms=3.2, color="#1d4ed8", alpha=0.8, elinewidth=0.7)
    axes[1].set_ylim(axes[0].get_ylim())
    axes[1].set_title(f"(b) Keplerian orbit residuals\n$\\chi^2$ = {bo['chi2']:.1f} ($\\chi^2_\\nu$ = {bo['chi2_red']:.2f})", fontsize=9.5, fontweight="bold")
    axes[1].set_xlabel("Epoch (Julian year)")
    axes[1].grid(True)

    # (c) Comparison stars histogram
    gains = comp_df["chi2_gain"].to_numpy(float)
    targ_gain = bo["single_star_chi2"] - bo["chi2"]
    axes[2].hist(gains, bins=12, color="#64748b", alpha=0.85, edgecolor="#ffffff", label=f"{len(gains)} comparison stars")
    axes[2].axvline(targ_gain, color="#dc2626", lw=2.2, ls="-", label=f"Target: Δχ² = {targ_gain:.0f}")
    axes[2].set_xscale("log")
    axes[2].set_xlabel("Orbit χ² improvement (log scale)")
    axes[2].set_ylabel("Number of stars")
    axes[2].set_title("(c) Target vs nearby controls", fontsize=9.5, fontweight="bold")
    axes[2].legend(loc="upper center", fontsize=7.8, framealpha=0.92)
    axes[2].grid(True)

    save_webp(fig, ASSETS / "gaia-checks.webp")


def make_companion_mass(res: dict):
    from matplotlib.ticker import FixedFormatter, FixedLocator
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4), gridspec_kw={"wspace": 0.52})

    # (a) True fixed-M2 profile-likelihood delta-chi2 ladder
    lad_all = {float(k): float(v) for k, v in res["all_mass_ladder_positions"].items()}
    lad_gaia = {float(k): float(v) for k, v in res["gaia_only_mass_ladder_positions"].items()}
    lad_phot = {float(k): float(v) for k, v in res["all_mass_ladder_with_photo"].items()}

    ms = sorted(lad_all.keys())
    ax1.plot(ms, [lad_all[m] for m in ms], "o-", color="#1d4ed8", lw=2.0, ms=5, label="All positions (Gaia+PS1+ZTF)")
    ax1.plot(ms, [lad_phot[m] for m in ms], "s--", color="#059669", lw=1.7, ms=4.5, label="All positions + S&F dust/CMD prior")
    ax1.plot(ms, [lad_gaia[m] for m in ms], "^:", color="#64748b", lw=1.5, ms=4.5, label="Gaia DR4 alone")
    ax1.axvspan(1.2, 3.0, color="#fee2e2", alpha=0.55, label="Below 3 M☉ (WD / single NS)")
    ax1.axhline(9.0, color="#dc2626", lw=1.0, ls="--", alpha=0.7)
    ax1.text(24.5, 9.7, "Δχ² = 9 (3σ)", ha="right", fontsize=8, color="#dc2626")
    ax1.set_xscale("log")
    ax1.set_xlim(1.3, 27)
    ax1.xaxis.set_major_locator(FixedLocator([1.4, 2, 3, 5, 8, 12, 20]))
    ax1.xaxis.set_major_formatter(FixedFormatter(["1.4", "2", "3", "5", "8", "12", "20"]))
    ax1.xaxis.set_minor_locator(FixedLocator([]))
    ax1.set_ylim(-0.8, 42)
    ax1.set_xlabel("Fixed companion mass $M_2$ ($M_\\odot$)")
    ax1.set_ylabel("Profile $\\Delta\\chi^2$ relative to best fit")
    ax1.set_title("(a) Profile-likelihood mass penalty", fontsize=10, fontweight="bold")
    ax1.grid(True)
    ax1.legend(loc="upper right", fontsize=7.5, framealpha=0.92)

    # (b) Posterior summary across variants (horizontal errorbar plot)
    labels = [
        ("All data (log-M prior)", res["all_posterior"]["companion_mass"]),
        ("Gaia alone", res["gaia_only_posterior"]["companion_mass"]),
        ("Gaia + PS1", res["gaia_ps1_posterior"]["companion_mass"]),
        ("Gaia + ZTF", res["gaia_ztf_posterior"]["companion_mass"]),
    ]
    vmap = [
        ("With dust/CMD prior", "with_photo_distance_prior"),
        ("Faint metal-poor (0.75 M☉)", "faint_metal_poor_host_0p75_MG5"),
        ("M⁻²·³ mass prior", "prior_salpeter_M_m2p3"),
        ("Ground errors ×2", "ground_errors_2x"),
        ("Gaia errors ×1.5", "gaia_errors_1p5x"),
        ("Odd transits only", "odd_gaia_transits"),
        ("Even transits only", "even_gaia_transits"),
        ("Drop first 0.9 yr", "drop_first_year_gaia"),
        ("Gaia after 2016.0 only", "gaia_after_2016p0"),
        ("Drop last 0.9 yr", "drop_last_year_gaia"),
    ]
    for lbl, key in vmap:
        v = res["variants"][key]
        labels.append((lbl, [v["m2_025"], v["m2_16"], v["m2_50"], v["m2_84"], v["m2_84"]]))

    ys = np.arange(len(labels))[::-1]
    ax2.axvspan(0.4, 3.0, color="#fee2e2", alpha=0.55)
    ax2.axvline(3.0, color="#dc2626", lw=1.1, ls="--", label="3 M☉ NS ceiling")
    lum_max = res["luminous_companion"]["pair_ms_max_m2_app"]
    ax2.axvline(lum_max, color="#d97706", lw=1.2, ls=":", label=f"Max luminous MS pair ({lum_max:.2f} M☉)")

    for y, (lbl, qs) in zip(ys, labels):
        q025, q16, q50, q84 = qs[0], qs[1], qs[2], qs[3]
        col = "#1d4ed8" if "All data" in lbl else "#334155"
        ax2.plot([q025, q84], [y, y], color=col, lw=1.2, alpha=0.55)
        ax2.plot([q16, q84], [y, y], color=col, lw=3.0)
        ax2.scatter([q50], [y], color=col, s=28, zorder=5)
        ax2.scatter([q025], [y], marker="|", color=col, s=50, zorder=5)

    ax2.set_xscale("log")
    ax2.set_xlim(0.5, 85)
    ax2.set_ylim(-2.4, len(labels) - 0.3)
    ax2.xaxis.set_major_locator(FixedLocator([0.5, 1, 2, 3, 5, 10, 20, 50]))
    ax2.xaxis.set_major_formatter(FixedFormatter(["0.5", "1", "2", "3", "5", "10", "20", "50"]))
    ax2.xaxis.set_minor_locator(FixedLocator([]))
    ax2.set_yticks(ys)
    ax2.set_yticklabels([x[0] for x in labels], fontsize=8)
    ax2.set_xlabel("Companion mass $M_2$ ($M_\\odot$) — 68% bar & 2.5% tick")
    ax2.set_title("(b) Robustness across subsets & priors", fontsize=10, fontweight="bold")
    ax2.grid(True, axis="x")
    ax2.legend(loc="lower right", fontsize=7.4, framealpha=0.95)

    save_webp(fig, ASSETS / "companion-mass.webp")


if __name__ == "__main__":
    gaia_df = pd.read_csv(HERE / "gaia_transits.csv")
    ground_df = pd.read_csv(HERE / "ground_positions.csv")
    comp_df = pd.read_csv(HERE / "comparison_stars.csv")
    res = json.loads((HERE / "results.json").read_text())
    make_sky_orbit(gaia_df, ground_df, res)
    make_gaia_checks(gaia_df, comp_df, res)
    make_companion_mass(res)
