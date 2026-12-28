"""Generate publication-quality WebP figures for Gaia DR4 3955697590087749504.

Produces:
  - findings/assets/gaia-dr4-3955697590087749504-dark-companion/sky-orbit.webp
  - findings/assets/gaia-dr4-3955697590087749504-dark-companion/gaia-checks.webp
  - findings/assets/gaia-dr4-3955697590087749504-dark-companion/companion-mass.webp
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
from PIL import Image

HERE = Path(__file__).resolve().parent
SLUG = HERE.name
ASSETS = HERE.parents[1] / "assets" / SLUG
ASSETS.mkdir(parents=True, exist_ok=True)

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import reproduce as rep

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.9,
    "grid.color": "#e2e8f0",
    "grid.linewidth": 0.65,
})


def save_webp(fig: plt.Figure, name: str, dpi: int = 160) -> None:
    tmp = ASSETS / f".tmp_{name}.png"
    out = ASSETS / f"{name}.webp"
    fig.savefig(tmp, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(tmp).convert("RGB").save(out, "WEBP", quality=88, method=6)
    tmp.unlink()
    print(f"Saved {out.name} ({out.stat().st_size / 1024:.1f} KB)")


def parallax_factors(ra_deg: float, dec_deg: float, t_yr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    d = (t_yr - 2000.0) * 365.25
    L = np.radians((280.460 + 0.9856474 * d) % 360.0)
    g = np.radians((357.528 + 0.9856003 * d) % 360.0)
    lam = L + np.radians(1.915 * np.sin(g) + 0.020 * np.sin(2 * g))
    eps = np.radians(23.4393)
    X, Y, Z = np.cos(lam), np.cos(eps) * np.sin(lam), np.sin(eps) * np.sin(lam)
    ra, dec = np.radians(ra_deg), np.radians(dec_deg)
    return -X * np.sin(ra) + Y * np.cos(ra), -X * np.cos(ra) * np.sin(dec) - Y * np.sin(ra) * np.sin(dec) + Z * np.cos(dec)


def seasonal_means(df: pd.DataFrame, srv: str) -> pd.DataFrame:
    sub = df[df["survey"] == srv]
    rows = []
    for yr, grp in sub.groupby("season"):
        w = 1.0 / (grp["sig_mas"].to_numpy(float) ** 2)
        rows.append(dict(
            season=int(yr), t=float(np.average(grp["t_jyear"], weights=w)),
            x=float(np.average(grp["x_mas"], weights=w)),
            y=float(np.average(grp["y_mas"], weights=w)),
            sig=float(np.hypot(np.sum(w) ** -0.5, 4.0)),
            pa=float(np.average(grp["pa"], weights=w)),
            pd=float(np.average(grp["pd"], weights=w)),
            n=len(grp),
        ))
    return pd.DataFrame(rows).sort_values("t")


def make_sky_orbit(res: dict, gaia: pd.DataFrame, ground: pd.DataFrame) -> None:
    ao = res["all_orbit"]
    m_all = rep.OrbitModel(rep.build_blocks(gaia, ground, use=("gaia", "sdss", "ps1", "ztf")))
    P, e, tp = ao["period_yr"], ao["eccentricity"], ao["periastron_yr"] - rep.T0
    coef, _ = m_all.full_fit(P, e, tp)
    x0, y0, pmx, pmy, plx_raw, A, B, F, G = coef

    t_grid = np.linspace(2004.8, 2026.5, 1000)
    dt = t_grid - rep.T0
    EE = rep.kepler_E(2.0 * np.pi * (dt - tp) / P, np.full_like(dt, e))
    X, Y = np.cos(EE) - e, math.sqrt(1.0 - e * e) * np.sin(EE)
    orb_e = B * X + G * Y
    orb_n = A * X + F * Y
    pa_g, pd_g = parallax_factors(rep.RA_DEG, rep.DEC_DEG, t_grid)
    sky_e = x0 + pmx * dt + plx_raw * pa_g + orb_e
    sky_n = y0 + pmy * dt + plx_raw * pd_g + orb_n

    sdss_m = seasonal_means(ground, "sdss")
    ps1_m = seasonal_means(ground, "ps1")
    ztf_m = seasonal_means(ground, "ztf")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.6), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Left: Full 21-year sky path (N up, E left!)
    ax1.plot(sky_e, sky_n, color="#1d4ed8", lw=1.6, label=f"Best orbit (P={P:.1f} yr, e={e:.2f}, M₂={ao['companion_mass_at_mle']:.2f} M☉)")
    in_g = (t_grid >= gaia["t_jyear"].min()) & (t_grid <= gaia["t_jyear"].max())
    ax1.plot(sky_e[in_g], sky_n[in_g], color="#0f172a", lw=3.0, label="Gaia DR4 span (2014.8–2019.9)")
    for dfm, col, mk, lbl in [
        (sdss_m, "#7c3aed", "D", "SDSS (2005)"),
        (ps1_m, "#d97706", "s", "Pan-STARRS1 (2011–14)"),
        (ztf_m, "#059669", "o", "ZTF yearly means (2018–26)"),
    ]:
        if len(dfm):
            ax1.errorbar(dfm["x"], dfm["y"], xerr=dfm["sig"], yerr=dfm["sig"], fmt=mk, color=col, ms=5.5, elinewidth=1.1, capsize=2.5, label=lbl, zorder=5)
    # Year labels positioned cleanly away from legend
    if len(sdss_m):
        ax1.annotate("2005", (sdss_m["x"].iloc[0], sdss_m["y"].iloc[0]), xytext=(-8, -15), textcoords="offset points", fontsize=8, color="#7c3aed", fontweight="bold")
    if len(ps1_m):
        ax1.annotate("2011", (ps1_m["x"].iloc[0], ps1_m["y"].iloc[0]), xytext=(-12, 10), textcoords="offset points", fontsize=8, color="#b45309")
    if len(ztf_m):
        ax1.annotate(str(ztf_m["season"].iloc[-1]), (ztf_m["x"].iloc[-1], ztf_m["y"].iloc[-1]), xytext=(6, 10), textcoords="offset points", fontsize=8, color="#047857", fontweight="bold")
    ax1.invert_xaxis()
    ax1.set_xlabel("East offset from J2017.5 reference (mas)")
    ax1.set_ylabel("North offset (mas)")
    ax1.set_title("21-year sky path (2005–2026) — N up, E left", fontsize=10, fontweight="bold")
    ax1.grid(True)
    ax1.legend(loc="upper left", fontsize=7.6, framealpha=0.94)

    # Right: Closed reflex orbit (PM + parallax removed)
    ph = np.linspace(0, 2 * np.pi, 500)
    EEc = rep.kepler_E(ph, np.full_like(ph, e))
    Xc, Yc = np.cos(EEc) - e, math.sqrt(1.0 - e * e) * np.sin(EEc)
    oe_c, on_c = B * Xc + G * Yc, A * Xc + F * Yc
    ax2.plot(oe_c, on_c, color="#1d4ed8", lw=1.7, label="Reflex orbit (PM & parallax removed)")
    ax2.plot(orb_e[in_g], orb_n[in_g], color="#0f172a", lw=3.0, label="Gaia DR4 arc (62 transits)")
    ax2.scatter([0], [0], marker="+", s=80, color="#64748b", lw=1.5, label="System barycenter")
    # Plot SDSS and PS1 seasonal reflex positions
    for dfm, col, mk, lbl in [(sdss_m, "#7c3aed", "D", "SDSS (2005)"), (ps1_m, "#d97706", "s", "PS1 seasonal (2011–14)")]:
        if len(dfm):
            dt_s = dfm["t"].to_numpy() - rep.T0
            rx = dfm["x"].to_numpy() - (x0 + pmx * dt_s + plx_raw * dfm["pa"].to_numpy())
            ry = dfm["y"].to_numpy() - (y0 + pmy * dt_s + plx_raw * dfm["pd"].to_numpy())
            ax2.errorbar(rx, ry, xerr=dfm["sig"], yerr=dfm["sig"], fmt=mk, color=col, ms=5.5, elinewidth=1.0, capsize=2.5, label=lbl, zorder=5)
    # Mark periastron
    pe_e, pe_n = B * (1.0 - e), A * (1.0 - e)
    ax2.scatter([pe_e], [pe_n], color="#dc2626", s=45, zorder=6, label=f"Periastron ({ao['periastron_yr']:.2f})")
    ax2.invert_xaxis()
    ax2.set_aspect("equal", adjustable="datalim")
    pad = max(np.ptp(oe_c), np.ptp(on_c)) * 0.65
    cx, cy = 0.5 * (oe_c.min() + oe_c.max()), 0.5 * (on_c.min() + on_c.max())
    ax2.set_xlim(cx + pad * 1.55, cx - pad * 1.55)
    ax2.set_ylim(cy - pad * 1.75, cy + pad * 2.45)
    ax2.set_xlabel("Orbital East offset (mas)")
    ax2.set_ylabel("Orbital North offset (mas)")
    ax2.set_title("Reflex orbit (Gaia + SDSS + PS1)", fontsize=10, fontweight="bold")
    ax2.grid(True)
    ax2.legend(loc="upper right", fontsize=7.3, framealpha=0.94)

    fig.tight_layout()
    save_webp(fig, "sky-orbit")


def make_gaia_checks(res: dict, gaia: pd.DataFrame, comp: pd.DataFrame) -> None:
    go = res["gaia_only_orbit"]
    m_g = rep.OrbitModel(rep.build_blocks(gaia, pd.DataFrame(), use=("gaia",)))
    F, plx, _, _, y = m_g.raw
    M5 = np.hstack([F, plx[:, None]])
    w = 1.0 / gaia["sig_mas"].to_numpy(float)
    res5 = (y - M5 @ np.linalg.lstsq(M5, y, rcond=None)[0]) / w
    _, res_orb_w = m_g.full_fit(go["period_yr"], go["eccentricity"], go["periastron_yr"] - rep.T0)
    res_orb = res_orb_w / w
    t = gaia["t_jyear"].to_numpy(float)
    sig = gaia["sig_mas"].to_numpy(float)

    fig, axes = plt.subplots(1, 3, figsize=(12.2, 3.8))
    # (a) Single-star residuals
    axes[0].axhline(0, color="#94a3b8", lw=0.9, ls="--")
    axes[0].errorbar(t, res5, yerr=sig, fmt="o", ms=3.8, color="#dc2626", ecolor="#fca5a5", elinewidth=0.9)
    axes[0].set_title(f"(a) Gaia single-star residuals\nχ² = {go['single_star_chi2']:.1f} ({len(gaia)} transits)", fontsize=9.5, fontweight="bold")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Along-scan residual (mas)")
    axes[0].grid(True)

    # (b) Orbit residuals
    axes[1].axhline(0, color="#94a3b8", lw=0.9, ls="--")
    axes[1].errorbar(t, res_orb, yerr=sig, fmt="o", ms=3.8, color="#1d4ed8", ecolor="#93c5fd", elinewidth=0.9)
    axes[1].set_title(f"(b) Gaia Keplerian orbit residuals\n" + r"$\chi^2$" + f" = {go['chi2']:.1f} (" + r"$\chi^2_\nu$" + f" = {go['chi2_red']:.2f})", fontsize=9.5, fontweight="bold")
    axes[1].set_xlabel("Year")
    axes[1].set_ylim(axes[0].get_ylim())
    axes[1].grid(True)

    # (c) Comparison stars histogram
    gains = comp["chi2_gain"].to_numpy(float)
    target_gain = go["single_star_chi2"] - go["chi2"]
    counts, _, _ = axes[2].hist(gains, bins=10, color="#94a3b8", edgecolor="white", label=f"{len(comp)} nearby stars\n(med {np.median(gains):.1f}, max {np.max(gains):.1f})")
    axes[2].axvline(target_gain, color="#dc2626", lw=2.2, ls="--", label=f"Target: Δχ² = {target_gain:.0f}")
    axes[2].set_xscale("log")
    axes[2].set_ylim(0, max(counts) * 1.38)
    axes[2].set_title("(c) Target vs nearby control stars", fontsize=9.5, fontweight="bold")
    axes[2].set_xlabel("Gaia orbit χ² gain (log scale)")
    axes[2].set_ylabel("Number of stars")
    axes[2].grid(True, which="both", alpha=0.5)
    axes[2].legend(loc="upper center", fontsize=7.6, framealpha=0.94)

    fig.tight_layout()
    save_webp(fig, "gaia-checks")


def make_companion_mass(res: dict) -> None:
    la = res["all_mass_ladder_positions"]
    lg = res["gaia_only_mass_ladder_positions"]
    ms = sorted(float(k) for k in la)
    da = [la[str(m)] for m in ms]
    dg = [lg[str(m)] for m in ms]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), gridspec_kw={"width_ratios": [1.0, 1.15]})

    # (a) True global box-bounded profile-likelihood ladder
    ax1.plot(ms, da, "o-", color="#1d4ed8", lw=2.0, ms=5.5, label="All 21-yr data (SDSS+PS1+Gaia+ZTF)")
    ax1.plot(ms, dg, "s--", color="#64748b", lw=1.4, ms=4.5, label="Gaia DR4 only")
    ax1.axvline(1.40, color="#dc2626", lw=1.2, ls=":", label="Chandrasekhar WD limit (1.40 M☉)")
    ax1.axvspan(1.35, 2.2, color="#dbeafe", alpha=0.35, label="Neutron-star mass band")
    ax1.axhline(4.0, color="#94a3b8", lw=0.8, ls="--")
    ax1.axhline(9.0, color="#94a3b8", lw=0.8, ls="--")
    ax1.text(2.95, 4.5, "2σ", fontsize=7.8, color="#64748b", ha="right")
    ax1.text(2.95, 9.5, "3σ", fontsize=7.8, color="#64748b", ha="right")
    ax1.set_xlim(0.55, 3.1)
    ax1.set_ylim(-0.5, min(max(da) * 1.08, 45.0))
    ax1.set_xlabel("Fixed companion mass M₂ (M☉)")
    ax1.set_ylabel("Profile-likelihood penalty Δχ²")
    ax1.set_title("(a) True fixed-M₂ profile likelihood", fontsize=9.8, fontweight="bold")
    ax1.grid(True)
    ax1.legend(loc="upper right", fontsize=7.5, framealpha=0.94)

    # (b) Posterior stress-test variants (median, 68% interval, 2.5% floor)
    v = res["variants"]
    rows = [
        ("All 21-yr data (Mann+19 M₁)", v["all_data_mann19"]),
        ("Gaia DR4 only", v["gaia_only"]),
        ("Drop 2005 SDSS", v["gaia_ps1_ztf_no_sdss"]),
        ("Drop 2018–26 ZTF", v["gaia_sdss_ps1_no_ztf"]),
        ("Wide survey offsets (15 mas)", v["wide_survey_offset_15mas"]),
        ("Worst single-visit drop (all 33)", v["drop_worst_1_visit"]),
        ("Drop worst 2 Gaia visits", v["drop_worst_2_visits"]),
        ("Odd Gaia transits", v["odd_gaia_transits"]),
        ("Even Gaia transits", v["even_gaia_transits"]),
        ("Steep prior (M⁻²·³)", v["prior_salpeter_M_m2p3"]),
        ("Subdwarf M₁ = 0.20 M☉", v["host_subdwarf_0p20_msun"]),
        ("Solar M3V M₁ = 0.30 M☉", v["host_solar_m3v_0p30_msun"]),
    ]
    y_pos = np.arange(len(rows))[::-1]
    ax2.axvline(1.40, color="#dc2626", lw=1.2, ls=":", label="1.40 M☉ WD limit")
    lum_pair = res["luminous_companion"]["mdwarf_alpha_2p3"]["pair_ms_max_m2_app"]
    ax2.axvspan(0.0, lum_pair, color="#fee2e2", alpha=0.6, label=f"Max MS pair (≤{lum_pair:.2f} M☉)")
    for yi, (lbl, d) in zip(y_pos, rows):
        is_main = lbl.startswith("All 21-yr")
        col = "#1d4ed8" if is_main else "#334155"
        med = d["m2_50"]
        lo = d["m2_025"]
        if "m2_16" in d and "m2_84" in d:
            ax2.plot([d["m2_16"], d["m2_84"]], [yi, yi], color=col, lw=3.2 if is_main else 2.2)
        ax2.scatter([med], [yi], color=col, s=42 if is_main else 28, zorder=5)
        ax2.scatter([lo], [yi], color="#059669" if is_main else "#64748b", marker="|", s=90, lw=2.0, zorder=5)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([r[0] for r in rows], fontsize=8.2)
    ax2.set_xlim(0.0, 3.2)
    ax2.set_xlabel("Companion mass M₂ (M☉): dot = median, bar = 68%, tick = 2.5% floor")
    ax2.set_title("(b) Robustness across subsets, jackknife & priors", fontsize=9.8, fontweight="bold")
    ax2.grid(True, axis="x")
    ax2.legend(loc="lower right", fontsize=7.5, framealpha=0.94)

    fig.tight_layout()
    save_webp(fig, "companion-mass")


def main():
    res = json.loads((HERE / "results.json").read_text())
    gaia = pd.read_csv(HERE / "gaia_transits.csv")
    ground = pd.read_csv(HERE / "ground_positions.csv")
    comp = pd.read_csv(HERE / "comparison_stars.csv")
    make_sky_orbit(res, gaia, ground)
    make_gaia_checks(res, gaia, comp)
    make_companion_mass(res)


if __name__ == "__main__":
    main()
