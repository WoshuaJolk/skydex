"""Generate all 4 publication-quality WebP assets for Gaia DR4 2191868389796910336:
  - ps1-cutout.webp (live PS1 gri 36"x36" cutout with compass & 10" scale bar; skipped if offline & already present)
  - sky-orbit.webp
  - gaia-checks.webp
  - companion-mass.webp
"""
from __future__ import annotations

import io
import json
import math
import ssl
import sys
import urllib.request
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


def make_ps1_cutout() -> None:
    out = ASSETS / "ps1-cutout.webp"
    try:
        try:
            import certifi
            ctx = ssl.create_default_context(cafile=certifi.where())
        except ImportError:
            ctx = ssl.create_default_context()
        ua = {"User-Agent": "skydex-reproduce/1.0"}
        fn_u = f"https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra={rep.RA_DEG:.6f}&dec={rep.DEC_DEG:.6f}&filters=gri"
        tab = pd.read_csv(io.StringIO(urllib.request.urlopen(urllib.request.Request(fn_u, headers=ua), timeout=20, context=ctx).read().decode()), sep=r"\s+")
        fmap = dict(zip(tab["filter"], tab["filename"]))
        cu = f"https://ps1images.stsci.edu/cgi-bin/fitscut.cgi?ra={rep.RA_DEG:.6f}&dec={rep.DEC_DEG:.6f}&size=144&format=jpg&red={fmap['i']}&green={fmap['r']}&blue={fmap['g']}"
        img = np.asarray(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(cu, headers=ua), timeout=25, context=ctx).read())).convert("RGB"))
        h, w = img.shape[:2]
        fig, ax = plt.subplots(figsize=(3.6, 3.6), dpi=160)
        ax.imshow(img, origin="upper")
        cx, cy = w / 2.0, h / 2.0
        for dx0, dx1, dy0, dy1 in [(11, 21, 0, 0), (-11, -21, 0, 0), (0, 0, 11, 21), (0, 0, -11, -21)]:
            ax.plot([cx + dx0, cx + dx1], [cy + dy0, cy + dy1], color="#38bdf8", lw=1.4)
        ax.plot([12, 52], [h - 14, h - 14], color="white", lw=2.2)
        ax.text(32, h - 19, '10"', color="white", fontsize=8.5, fontweight="bold", ha="center", va="bottom",
                bbox=dict(boxstyle="round,pad=0.12", fc="black", alpha=0.55, ec="none"))
        ax.annotate("", xy=(w - 16, h - 38), xytext=(w - 16, h - 14), arrowprops=dict(arrowstyle="->", color="white", lw=1.4))
        ax.annotate("", xy=(w - 40, h - 14), xytext=(w - 16, h - 14), arrowprops=dict(arrowstyle="->", color="white", lw=1.4))
        ax.text(w - 16, h - 41, "N", color="white", fontsize=8, fontweight="bold", ha="center", va="bottom")
        ax.text(w - 43, h - 14, "E", color="white", fontsize=8, fontweight="bold", ha="right", va="center")
        ax.text(6, 10, "Pan-STARRS1 gri (36″×36″)", color="white", fontsize=8, fontweight="bold", va="top",
                bbox=dict(boxstyle="round,pad=0.18", fc="black", alpha=0.55, ec="none"))
        ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        tmp = out.with_suffix(".tmp.png")
        fig.savefig(tmp, dpi=160, bbox_inches="tight", pad_inches=0, facecolor="black")
        plt.close(fig)
        Image.open(tmp).convert("RGB").save(out, "WEBP", quality=88, method=6)
        tmp.unlink()
        print(f"Saved {out.name} ({out.stat().st_size / 1024:.1f} KB)")
    except Exception as e:
        if not out.exists():
            print(f"PS1 cutout fetch failed: {e}")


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
    return pd.DataFrame(rows).sort_values("t") if rows else pd.DataFrame(columns=["season","t","x","y","sig","pa","pd","n"])


def make_sky_orbit(res: dict, gaia: pd.DataFrame, ground: pd.DataFrame) -> None:
    use_all = tuple(res["surveys_used"])
    m_all = rep.OrbitModel(rep.build_blocks(gaia, ground, use=use_all))
    # Fit a representative posterior-median-period orbit (P = P_50) so the plot shows a clean bound ellipse
    P_rep = res["all_posterior"]["period_yr"][2]
    u = np.linspace(0.05, 0.94, 40)
    tps = np.linspace(-0.5 * P_rep, 0.5 * P_rep, 60)
    ee, tt = np.meshgrid(u, tps)
    cs = m_all.solve(np.full(ee.size, P_rep), ee.ravel(), tt.ravel())[0]
    ib = int(np.argmin(cs))
    e_rep, tp_rep = float(ee.ravel()[ib]), float(tt.ravel()[ib])
    coef, _ = m_all.full_fit(P_rep, e_rep, tp_rep)
    x0, y0, pmx, pmy, plx_raw, A, B, F, G = coef
    a0_r = float(rep.elements(np.array([coef[4:9]]))[0][0])
    m2_r = float(rep.dark_mass(np.array([(a0_r / max(plx_raw - rep.PLX_BIAS, 0.05)) ** 3 / (P_rep**2)]), rep.M1_DEFAULT)[0])

    t_max = max(2020.5, float(ground["t_jyear"].max()) + 0.5) if len(ground) else 2020.5
    t_grid = np.linspace(2000.0, t_max, 1200)
    dt = t_grid - rep.T0
    EE = rep.kepler_E(2.0 * np.pi * (dt - tp_rep) / P_rep, np.full_like(dt, e_rep))
    X, Y = np.cos(EE) - e_rep, math.sqrt(1.0 - e_rep * e_rep) * np.sin(EE)
    orb_e, orb_n = B * X + G * Y, A * X + F * Y
    pa_g, pd_g = parallax_factors(rep.RA_DEG, rep.DEC_DEG, t_grid)
    sky_e = x0 + pmx * dt + plx_raw * pa_g + orb_e
    sky_n = y0 + pmy * dt + plx_raw * pd_g + orb_n

    tm_m = seasonal_means(ground, "twomass")
    ps1_m = seasonal_means(ground, "ps1")
    ztf_m = seasonal_means(ground, "ztf")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.6), gridspec_kw={"width_ratios": [1.15, 1.0]})
    span_str = f"2000–{int(t_max)}"
    ax1.plot(sky_e, sky_n, color="#1d4ed8", lw=1.6, label=f"Representative orbit (P={P_rep:.1f} yr, e={e_rep:.2f}, M₂={m2_r:.1f} M☉)")
    in_g = (t_grid >= gaia["t_jyear"].min()) & (t_grid <= gaia["t_jyear"].max())
    ax1.plot(sky_e[in_g], sky_n[in_g], color="#0f172a", lw=3.0, label="Gaia DR4 span (2014.8–2020.0)")
    for dfm, col, mk, lbl in [
        (tm_m, "#7c3aed", "D", "2MASS (2000)"),
        (ps1_m, "#d97706", "s", "Pan-STARRS1 seasonal (2011–14)"),
        (ztf_m, "#059669", "o", "ZTF seasonal (2018–26)"),
    ]:
        if len(dfm):
            ax1.errorbar(dfm["x"], dfm["y"], xerr=dfm["sig"], yerr=dfm["sig"], fmt=mk, color=col, ms=5.2, elinewidth=1.1, capsize=2.5, label=lbl, zorder=5)
    if len(tm_m):
        ax1.annotate("2000", (tm_m["x"].iloc[0], tm_m["y"].iloc[0]), xytext=(6, -14), textcoords="offset points", fontsize=8, color="#7c3aed", fontweight="bold")
    if len(ps1_m):
        ax1.annotate("2011", (ps1_m["x"].iloc[0], ps1_m["y"].iloc[0]), xytext=(-28, 12), textcoords="offset points", fontsize=8, color="#b45309")
    if len(ztf_m):
        ax1.annotate(str(ztf_m["season"].iloc[-1]), (ztf_m["x"].iloc[-1], ztf_m["y"].iloc[-1]), xytext=(-12, 12), textcoords="offset points", fontsize=8, color="#047857", fontweight="bold")
    ax1.invert_xaxis()
    ax1.set_xlabel("East offset from J2017.5 reference (mas)")
    ax1.set_ylabel("North offset (mas)")
    ax1.set_title(f"{int(t_max)-2000}-year sky path ({span_str}) — N up, E left", fontsize=10, fontweight="bold")
    ax1.grid(True)
    ax1.legend(loc="lower right", fontsize=7.4, framealpha=0.94)

    ph = np.linspace(0, 2 * np.pi, 500)
    EEc = rep.kepler_E(ph, np.full_like(ph, e_rep))
    Xc, Yc = np.cos(EEc) - e_rep, math.sqrt(1.0 - e_rep * e_rep) * np.sin(EEc)
    oe_c, on_c = B * Xc + G * Yc, A * Xc + F * Yc
    ax2.plot(oe_c, on_c, color="#1d4ed8", lw=1.6, label=f"Reflex orbit (P={P_rep:.1f} yr)")
    ax2.plot(orb_e[in_g], orb_n[in_g], color="#0f172a", lw=3.0, label="Gaia DR4 arc (81 transits)")
    ax2.scatter([0], [0], marker="+", s=80, color="#64748b", lw=1.5, label="System barycenter")
    for dfm, col, mk, lbl in [(ps1_m, "#d97706", "s", "PS1 seasonal (2011–14)")]:
        if len(dfm):
            dt_s = dfm["t"].to_numpy() - rep.T0
            rx = dfm["x"].to_numpy() - (x0 + pmx * dt_s + plx_raw * dfm["pa"].to_numpy())
            ry = dfm["y"].to_numpy() - (y0 + pmy * dt_s + plx_raw * dfm["pd"].to_numpy())
            ax2.errorbar(rx, ry, xerr=dfm["sig"], yerr=dfm["sig"], fmt=mk, color=col, ms=5.2, elinewidth=1.0, capsize=2.5, label=lbl, zorder=5)
    pe_e, pe_n = B * (1.0 - e_rep), A * (1.0 - e_rep)
    ax2.scatter([pe_e], [pe_n], color="#dc2626", s=45, zorder=6, label=f"Periastron ({rep.T0 + tp_rep:.2f})")
    ax2.invert_xaxis()
    ax2.set_aspect("equal", adjustable="datalim")
    pad = max(np.ptp(oe_c), np.ptp(on_c), 12.0) * 1.15
    cx, cy = 0.5 * (oe_c.min() + oe_c.max()), 0.5 * (on_c.min() + on_c.max())
    ax2.set_xlim(cx + pad * 1.4, cx - pad * 1.4)
    ax2.set_ylim(cy - pad * 1.3, cy + pad * 1.85)
    ax2.set_xlabel("Orbital East offset (mas)")
    ax2.set_ylabel("Orbital North offset (mas)")
    ax2.set_title("Representative reflex orbit (PM & plx removed)", fontsize=10, fontweight="bold")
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
    axes[0].axhline(0, color="#94a3b8", lw=0.9, ls="--")
    axes[0].errorbar(t, res5, yerr=sig, fmt="o", ms=3.8, color="#dc2626", ecolor="#fca5a5", elinewidth=0.9)
    axes[0].set_title(f"(a) Gaia single-star residuals\n" + r"$\chi^2$" + f" = {go['single_star_chi2']:.1f} ({len(gaia)} transits)", fontsize=9.5, fontweight="bold")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Along-scan residual (mas)")
    axes[0].grid(True)

    axes[1].axhline(0, color="#94a3b8", lw=0.9, ls="--")
    axes[1].errorbar(t, res_orb, yerr=sig, fmt="o", ms=3.8, color="#1d4ed8", ecolor="#93c5fd", elinewidth=0.9)
    axes[1].set_title(f"(b) Gaia Keplerian orbit residuals\n" + r"$\chi^2$" + f" = {go['chi2']:.1f} (" + r"$\chi^2_\nu$" + f" = {go['chi2_red']:.2f})", fontsize=9.5, fontweight="bold")
    axes[1].set_xlabel("Year")
    axes[1].set_ylim(axes[0].get_ylim())
    axes[1].grid(True)

    gains = comp["chi2_gain"].to_numpy(float)
    target_gain = go["single_star_chi2"] - go["chi2"]
    counts, _, _ = axes[2].hist(gains, bins=10, color="#94a3b8", edgecolor="white", label=f"{len(comp)} nearby stars\n(med {np.median(gains):.1f}, max {np.max(gains):.1f})")
    axes[2].axvline(target_gain, color="#dc2626", lw=2.2, ls="--", label=f"Target: Δχ² = {target_gain:.0f}")
    axes[2].set_xscale("log")
    axes[2].set_ylim(0, max(counts) * 1.40)
    axes[2].set_title("(c) Target vs nearby control stars", fontsize=9.5, fontweight="bold")
    axes[2].set_xlabel("Gaia orbit χ² gain (log scale)")
    axes[2].set_ylabel("Number of stars")
    axes[2].grid(True, which="both", alpha=0.5)
    axes[2].legend(loc="upper center", fontsize=7.6, framealpha=0.94)

    fig.tight_layout()
    save_webp(fig, "gaia-checks")


def make_companion_mass(res: dict) -> None:
    la = res["all_mass_ladder_positions"]
    lsg = res["all_mass_ladder_subgiant"]
    lms = res["all_mass_ladder_ms_k0v"]
    lg = res["gaia_only_mass_ladder_positions"]
    ms = sorted(float(k) for k in la if float(k) <= 15.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw={"width_ratios": [1.0, 1.18]})

    ax1.plot(ms, [la[str(m)] for m in ms], "o-", color="#1d4ed8", lw=2.0, ms=5.0, label="All positions (no CMD prior)")
    ax1.plot(ms, [lsg[str(m)] for m in ms], "^:", color="#059669", lw=1.5, ms=4.5, label="Evolved subgiant (M_G=4.05, M₁=1.15)")
    ax1.plot(ms, [lms[str(m)] for m in ms], "v:", color="#d97706", lw=1.5, ms=4.5, label="K0V MS prior (M_G=5.5, M₁=0.88)")
    ax1.plot(ms, [lg[str(m)] for m in ms], "s--", color="#64748b", lw=1.2, ms=4.0, label="Gaia DR4 only")
    ax1.axvline(3.0, color="#dc2626", lw=1.2, ls=":", label="3.0 M☉ BH threshold")
    ax1.axhline(4.0, color="#94a3b8", lw=0.8, ls="--")
    ax1.axhline(9.0, color="#94a3b8", lw=0.8, ls="--")
    ax1.text(14.7, 4.4, "2σ", fontsize=7.8, color="#64748b", ha="right")
    ax1.text(14.7, 9.4, "3σ", fontsize=7.8, color="#64748b", ha="right")
    ax1.set_xlim(1.0, 15.2)
    ax1.set_ylim(-0.5, max(la["1.4"], lsg["1.4"]) * 1.10)
    ax1.set_xlabel("Fixed companion mass M₂ (M☉)")
    ax1.set_ylabel("Profile-likelihood penalty Δχ²")
    ax1.set_title("(a) True fixed-M₂ profile likelihood", fontsize=9.8, fontweight="bold")
    ax1.grid(True)
    ax1.legend(loc="upper right", fontsize=7.1, framealpha=0.94)

    v = res["variants"]
    rows = [
        ("All data (log-M, M₁=1.00)", v["all_data_default"]),
        ("Gaia DR4 only", v["gaia_only"]),
        ("Joint orbit + 3ψ/5ψ scan-angle", v["joint_orbit_plus_scan_angle"]),
        ("Gaia errors rescaled (×√χ²ᵥ)", v["gaia_errors_rescaled_by_redchi2"]),
        ("Drop CCD χ² > 14 (8 transits)", v["drop_ccd_chi2_gt14"]),
        ("Worst single-visit drop (all 51)", v["drop_worst_1_visit"]),
        ("Drop worst 2 Gaia visits", v["drop_worst_2_visits"]),
        ("Odd / Even Gaia (odd shown)", v["odd_gaia_transits"]),
        ("Gaia after 2016.2 only", v["gaia_after_2016p2"]),
        ("Steep prior (M⁻²·³)", v["prior_salpeter_M_m2p3"]),
        ("Subgiant (M_G=4.05, 1.15 M☉)", v["evolved_subgiant_1p15_MG4p05"]),
        ("K0V MS (M_G=5.5, 0.88 M☉)", v["main_sequence_k0v_0p88_MG5p5"]),
    ]
    y_pos = np.arange(len(rows))[::-1]
    ax2.axvline(3.0, color="#dc2626", lw=1.2, ls=":", label="3.0 M☉ BH threshold")
    lum_pair = res["luminous_companion"]["evolved_subgiant_1p15_4p5L"]["pair_ms_max_m2_app"]
    ax2.axvspan(0.3, lum_pair, color="#fee2e2", alpha=0.6, label=f"Max MS pair, 4.5L (≤{lum_pair:.2f} M☉)")
    for yi, (lbl, d) in zip(y_pos, rows):
        is_main = lbl.startswith("All data")
        col = "#1d4ed8" if is_main else "#334155"
        ax2.plot([d["m2_16"], d["m2_84"]], [yi, yi], color=col, lw=3.2 if is_main else 2.2)
        ax2.scatter([d["m2_50"]], [yi], color=col, s=42 if is_main else 28, zorder=5)
        ax2.scatter([d["m2_025"]], [yi], color="#059669" if is_main else "#64748b", marker="|", s=90, lw=2.0, zorder=5)
    ax2.set_xscale("log")
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([r[0] for r in rows], fontsize=7.9)
    ax2.set_xlim(0.5, 55.0)
    ax2.set_xticks([1, 2, 3, 5, 10, 20, 40])
    ax2.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
    ax2.set_xlabel("Companion mass M₂ (M☉, log scale): dot = med, bar = 68%, tick = 2.5%")
    ax2.set_title("(b) Robustness across subsets, scan-angle, CMD & priors", fontsize=9.6, fontweight="bold")
    ax2.grid(True, axis="x", which="both", alpha=0.5)
    ax2.legend(loc="lower right", fontsize=7.2, framealpha=0.94)

    fig.tight_layout()
    save_webp(fig, "companion-mass")


def main():
    res = json.loads((HERE / "results.json").read_text())
    gaia = pd.read_csv(HERE / "gaia_transits.csv")
    ground = pd.read_csv(HERE / "ground_positions.csv")
    comp = pd.read_csv(HERE / "comparison_stars.csv")
    make_ps1_cutout()
    make_sky_orbit(res, gaia, ground)
    make_gaia_checks(res, gaia, comp)
    make_companion_mass(res)


if __name__ == "__main__":
    main()
