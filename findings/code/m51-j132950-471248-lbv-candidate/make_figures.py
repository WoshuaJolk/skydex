"""Generate publication-grade WebP figures for M51 J132950.27+471248.2."""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from PIL import Image

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[1] / "assets" / "m51-j132950-471248-lbv-candidate"
ASSETS.mkdir(parents=True, exist_ok=True)


def ccm89_al_av(lam_um: float, rv: float = 3.1) -> float:
    x = 1.0 / lam_um
    if x < 1.1:
        a = 0.574 * (x ** 1.61)
        b = -0.527 * (x ** 1.61)
    elif x < 3.3:
        y = x - 1.82
        a = 1.0 + 0.17699 * y - 0.50447 * y**2 - 0.02427 * y**3 + 0.72085 * y**4 + 0.01979 * y**5 - 0.77530 * y**6 + 0.32999 * y**7
        b = 1.41338 * y + 2.28305 * y**2 + 1.07233 * y**3 - 5.38434 * y**4 - 0.62251 * y**5 + 5.30260 * y**6 - 2.09002 * y**7
    else:
        fa = -0.04473 * (x - 5.9)**2 - 0.009779 * (x - 5.9)**3 if x >= 5.9 else 0.0
        fb = 0.2130 * (x - 5.9)**2 + 0.1207 * (x - 5.9)**3 if x >= 5.9 else 0.0
        a = 1.752 - 0.316 * x - 0.104 / ((x - 4.67)**2 + 0.341) + fa
        b = -3.090 + 1.825 * x + 1.206 / ((x - 4.62)**2 + 0.263) + fb
    return a + b / rv


def bb_curve(lams_um: np.ndarray, T: float, R_rsun: float, Av: float) -> np.ndarray:
    h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
    d_m = 8.58e6 * 3.08567758e16
    R_m = R_rsun * 6.957e8
    out = []
    for l in lams_um:
        nu = c / (l * 1e-6)
        B_nu = (2.0 * h * nu**3 / c**2) / math.expm1(h * nu / (k * T))
        f_nu_jy = math.pi * B_nu * (R_m / d_m)**2 * 1e26
        out.append(-2.5 * math.log10(f_nu_jy / 3631.0) + ccm89_al_av(float(l)) * Av)
    return np.array(out)


def save_webp(fig, out_path: Path, dpi: int = 160):
    tmp = out_path.with_suffix(".png")
    fig.savefig(tmp, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    with Image.open(tmp) as im:
        im.save(out_path, format="WEBP", quality=88, method=6)
    tmp.unlink()
    print(f"  Wrote {out_path.name} ({out_path.stat().st_size / 1e3:.1f} KB)")


def main():
    res = json.loads((HERE / "results.json").read_text())
    phot = pd.read_csv(HERE / "v1_photometry.csv")
    ctrls = pd.read_csv(HERE / "comparison_stars.csv")
    ast = pd.read_csv(HERE / "astrometry_controls.csv")
    raw_cuts = json.loads((HERE / "cutouts_4arcsec.json").read_text())
    cuts = {k: np.array([[np.nan if v is None else v for v in row] for row in arr], dtype=np.float32) for k, arr in raw_cuts.items()}

    obj = res["object"]
    km = res["key_magnitudes"]
    dt = res["differential_tests"]
    ast19 = res["astrometry"]["hst_2005_to_2019"]

    # --- Figure 1: 5-panel 4"x4" North-up East-left cutout strip (including BOTH Dec 16 Roman F062 & F158!) ---
    panels = [
        ("2005_F814W", f"2005 Jan · HST F814W\nQuiet: {km['2005_F814W']:.2f} AB"),
        ("2021_F814W", f"2021 Apr · HST F814W\nPeak: {km['2021_F814W']:.2f} AB ({dt['opt_rise_2005_2021']['v1_cal_dmag']:+.2f})"),
        ("2023_F150W", f"2023 Jun · JWST F150W\nPeak NIR: {km['2023_F150W']:.2f} AB"),
        ("2026_F062",  f"2026 Dec 16 · Roman F062\nOpt. return: {km['2026_F062_cal_to_F606W']:.2f} cal"),
        ("2026_F158",  f"2026 Dec 16 · Roman F158\nNIR faded: {km['2026_F158_cal_to_F150W']:.2f} cal"),
    ]
    fig, axes = plt.subplots(1, 5, figsize=(13.2, 2.95))
    rad = 36
    bar_px = 1.0 / 0.055
    for i, (key, ttl) in enumerate(panels):
        ax = axes[i]
        img = cuts[key]
        v = img[np.isfinite(img)]
        lo, hi = np.percentile(v, [12, 99.4])
        ax.imshow(np.arcsinh((img - lo) / max(hi - lo, 1e-6) * 8.0), origin="lower", cmap="inferno")
        ax.plot(rad, rad, "o", ms=11, mfc="none", mec="#38bdf8", lw=1.4)
        ax.set_title(ttl, fontsize=8.0, weight="bold", pad=5)
        ax.set_xticks([]); ax.set_yticks([])
        if i == 0:
            ax.plot([6, 6 + bar_px], [7, 7], color="white", lw=2.2)
            ax.text(6 + bar_px / 2, 10.8, '1" (42 pc)', color="white", fontsize=7.2, ha="center", weight="bold")
            cx_c, cy_c = 64, 54
            ax.annotate("", xy=(cx_c, cy_c + 12), xytext=(cx_c, cy_c), arrowprops=dict(arrowstyle="->", color="white", lw=1.4))
            ax.text(cx_c, cy_c + 14.5, "N", color="white", fontsize=7.2, ha="center", weight="bold")
            ax.annotate("", xy=(cx_c - 12, cy_c), xytext=(cx_c, cy_c), arrowprops=dict(arrowstyle="->", color="white", lw=1.4))
            ax.text(cx_c - 15.2, cy_c, "E", color="white", fontsize=7.2, va="center", ha="center", weight="bold")
    fig.suptitle(f"{obj['name']} — 4\" × 4\" North-up, East-left Cutouts (per-panel arcsinh stretch)", fontsize=10.0, weight="bold", y=1.02)
    plt.tight_layout()
    save_webp(fig, ASSETS / "cutout.webp")

    # --- Figure 2: Main 2-panel figure (lightcurve.webp) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.7), gridspec_kw={"width_ratios": [1.55, 1.0]})

    def pts(keys):
        sub = phot[phot["key"].isin(keys)].sort_values("year")
        return sub["year"].to_numpy(), sub["v1_mag"].to_numpy(), sub["v1_emag"].to_numpy()

    # Optical F814W clean points (1999, 2005, 2016, 2019, 2021) + open circle for 2017 edge-approx
    y_i, m_i, e_i = pts(["1999_F814W", "2005_F814W", "2016_F814W", "2019_F814W", "2021_F814W"])
    ax1.errorbar(y_i, m_i, yerr=e_i, fmt="o-", color="#dc2626", ms=6.2, lw=2.0, label="HST F814W (0.81 µm)")
    y_17, m_17, e_17 = pts(["2017_F814W"])
    ax1.errorbar(y_17, m_17, yerr=e_17, fmt="o", mfc="white", mec="#dc2626", mew=1.5, color="#dc2626", ms=6.0, label="2017 HST F814W (edge approx.)")

    # Optical V / F606W / Roman F062 (shows the full rise AND return!)
    y_v, m_v, e_v = pts(["1999_F555W", "2005_F555W"])
    ax1.errorbar(y_v, m_v, yerr=e_v, fmt="^-", color="#2563eb", ms=6.2, lw=1.4, label="HST F555W (0.54 µm)")
    y_r, m_r, e_r = pts(["2016_F606W", "2021_F606W", "2026_F062"])
    m_r_cal = np.array([m_r[0], m_r[1], km["2026_F062_cal_to_F606W"]])
    ax1.errorbar(y_r, m_r_cal, yerr=e_r, fmt="s-", color="#f97316", ms=6.3, lw=1.8, label="Optical red: HST F606W → Roman F062 (cal.)")
    y_uv, m_uv, e_uv = pts(["2013_F336W", "2013_F275W"])
    ax1.errorbar(y_uv, m_uv, yerr=e_uv, fmt="D", color="#6366f1", ms=5.2, label="HST UV (0.27, 0.34 µm)")

    # Matched H, K, and mid-IR lines
    y_h, m_h, e_h = pts(["2023_F150W", "2026_F158"])
    m_h_cal = np.array([m_h[0], km["2026_F158_cal_to_F150W"]])
    ax1.errorbar(y_h, m_h_cal, yerr=e_h, fmt="P-", color="#059669", ms=7.6, lw=2.0, label="H-band: JWST F150W → Roman F158 (cal.)")
    y_k, m_k, e_k = pts(["2023_F200W", "2025_F210M"])
    ax1.errorbar(y_k, m_k, yerr=e_k, fmt="v-", color="#0d9488", ms=6.2, lw=1.5, label="K-band: JWST F200W → F210M")
    y_o, m_o, e_o = pts(["2012_F110W", "2024_F140M", "2025_F182M"])
    ax1.errorbar(y_o, m_o, yerr=e_o, fmt="p", color="#10b981", ms=5.8, alpha=0.85, label="Other NIR (F110W, F140M, F182M)")
    y_m, m_m, e_m = pts(["2023_F444W", "2025_F430M"])
    ax1.errorbar(y_m, m_m, yerr=e_m, fmt="X--", color="#7c3aed", ms=7.2, lw=1.8, label="Mid-IR: JWST F444W → F430M")

    ax1.axvspan(2018.8, 2023.8, color="#fef3c7", alpha=0.45, zorder=0)
    ax1.text(2021.3, 20.42, f"Peak plateau\n(M_I = {km['M_I_peak_2021']:.2f})", ha="center", fontsize=8, color="#92400e", weight="bold")
    ax1.invert_yaxis()
    ax1.set_ylim(23.95, 20.05)
    ax1.set_xlim(1998.3, 2028.1)
    ax1.set_xlabel("Observation Year", fontsize=9.5)
    ax1.set_ylabel("Total AB Magnitude (EE-corrected; μ = 29.67)", fontsize=9.2)
    ax1.set_title(f"(a) {obj['baseline_yr']:.1f}-Year Multi-Telescope Light Curve", fontsize=10, weight="bold")
    ax1.grid(alpha=0.25)
    ax1.legend(fontsize=6.5, loc="lower left", framealpha=0.93, ncol=1)

    # Panel B: 4 decisive transitions vs nearby M51 control stars
    specs = [
        ("2005→2021\nF814W rise",   "2005_F814W", "2021_F814W", dt["opt_rise_2005_2021"], "#dc2626", 3),
        ("2021→2026\nOptical fade", "2021_F606W", "2026_F062",  dt["opt_fade_2021_2026"], "#f97316", 2),
        ("2023→2026\nH-band fade",  "2023_F150W", "2026_F158",  dt["nir_fade_2023_2026"], "#059669", 1),
        ("2023→2025\n4.3 µm fade",  "2023_F444W", "2025_F430M", dt["mir_dust_test_2023_2025"], "#7c3aed", 0),
    ]
    rng = np.random.default_rng(42)
    for lbl, kA, kB, dinfo, col, ypos in specs:
        sub = ctrls[[kA, kB]].dropna()
        dv = (sub[kB] - sub[kA]).to_numpy(float) - dinfo["ctrl_med_dmag"]
        jit = rng.uniform(-0.17, 0.17, size=len(dv))
        ax2.scatter(dv, np.full_like(dv, ypos) + jit, s=13, color="#64748b", alpha=0.45, edgecolors="none")
        ax2.axvline(0.0, color="#94a3b8", ls=":", lw=1.0)
        ax2.plot(dinfo["v1_cal_dmag"], ypos, "*", color=col, ms=13, mec="black", mew=0.8, zorder=5)
        ax2.text(dinfo["v1_cal_dmag"], ypos + 0.28, f"{dinfo['v1_cal_dmag']:+.2f}m ({dinfo['z_tot']:+.1f}σ)",
                 color=col, fontsize=7.6, ha="center", weight="bold")
    ax2.set_yticks([0, 1, 2, 3])
    ax2.set_yticklabels([s[0] for s in reversed(specs)], fontsize=8.2)
    ax2.set_xlim(-2.35, 2.35)
    ax2.set_ylim(-0.55, 3.65)
    ax2.set_xlabel("Calibrated Δmag vs. Controls within 30\" (− = brighter)", fontsize=8.8)
    ax2.set_title("(b) Target vs. Nearby M51 Control Stars", fontsize=10, weight="bold")
    ax2.grid(axis="x", alpha=0.25)

    plt.tight_layout()
    save_webp(fig, ASSETS / "lightcurve.webp")

    # --- Figure 3: Simultaneous-epoch SEDs (now with BOTH 2026 Dec 16 Roman F062 & F158!) + Astrometry ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), gridspec_kw={"width_ratios": [1.38, 1.0]})

    p05 = phot[phot["key"].isin(["2005_F435W", "2005_F555W", "2005_F814W"])].sort_values("lambda_um")
    p13 = phot[phot["key"].isin(["2013_F275W", "2013_F336W"])].sort_values("lambda_um")
    p16 = phot[phot["key"].isin(["2016_F606W", "2016_F814W"])].sort_values("lambda_um")
    p21 = phot[phot["key"].isin(["2021_F606W", "2021_F814W"])].sort_values("lambda_um")
    p23 = phot[phot["key"].isin(["2023_F150W", "2023_F200W", "2023_F444W"])].sort_values("lambda_um")
    p25 = phot[phot["key"].isin(["2025_F182M", "2025_F210M", "2025_F430M"])].sort_values("lambda_um")

    ax1.errorbar(p05["lambda_um"], p05["v1_mag"], yerr=p05["v1_emag"], fmt="o", color="#2563eb", ms=6.2, label="2005 HST optical (quiet)")
    ax1.errorbar(p13["lambda_um"], p13["v1_mag"], yerr=p13["v1_emag"], fmt="o", mfc="white", mec="#2563eb", mew=1.4, color="#2563eb", ms=6.0, label="2013 HST UV (LEGUS)")
    ax1.errorbar(p16["lambda_um"], p16["v1_mag"], yerr=p16["v1_emag"], fmt="^", color="#d97706", ms=6.2, label="2016 HST optical (rising)")
    ax1.errorbar(p21["lambda_um"], p21["v1_mag"], yerr=p21["v1_emag"], fmt="s", color="#ea580c", ms=6.3, label="2021 HST optical (peak)")
    ax1.errorbar(p23["lambda_um"], p23["v1_mag"], yerr=p23["v1_emag"], fmt="s", color="#dc2626", ms=6.3, label="2023 JWST NIR/MIR (peak)")
    ax1.errorbar(p25["lambda_um"], p25["v1_mag"], yerr=p25["v1_emag"], fmt="D", color="#7c3aed", ms=6.0, label="2025 JWST declining")
    ax1.plot([0.620, 1.577], [km["2026_F062_cal_to_F606W"], km["2026_F158_cal_to_F150W"]], "P-", color="#059669", ms=8.5, lw=1.6, mec="black", mew=0.6, label="2026 Dec 16 Roman F062+F158 (cal.)")

    lgrid = np.geomspace(0.24, 5.2, 200)
    s05 = [s for s in res["sed_simultaneous_grid"] if abs(s["Av"] - 0.50) < 0.01][0]
    ax1.plot(lgrid, bb_curve(lgrid, s05["sim_2005_BVI"]["T_eff_K"], s05["sim_2005_BVI"]["R_phot_Rsun"], 0.50),
             "--", color="#2563eb", alpha=0.75, lw=1.4,
             label=f"2005 BB ($A_V=0.5$): {s05['sim_2005_BVI']['T_eff_K']:,} K, {s05['sim_2005_BVI']['R_phot_Rsun']:.0f} $R_\\odot$")
    ax1.plot(lgrid, bb_curve(lgrid, s05["sim_2021_VI_0dof"]["T_eff_K"], s05["sim_2021_VI_0dof"]["R_phot_Rsun"], 0.50),
             "-", color="#dc2626", alpha=0.75, lw=1.4,
             label=f"2021 BB (0 dof, $A_V=0.5$): {s05['sim_2021_VI_0dof']['T_eff_K']:,} K")

    ax1.set_xscale("log")
    ax1.set_xticks([0.3, 0.5, 1.0, 2.0, 4.0])
    ax1.set_xticklabels(["0.3", "0.5", "1", "2", "4"])
    ax1.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax1.invert_yaxis()
    ax1.set_xlim(0.22, 6.2)
    ax1.set_ylim(24.2, 18.65)
    ax1.set_xlabel("Observed Wavelength (µm)", fontsize=9.5)
    ax1.set_ylabel("Total AB Magnitude (EE-corrected)", fontsize=9.5)
    ax1.set_title("(a) Simultaneous-Epoch SEDs (0.27–4.4 µm)", fontsize=10, weight="bold")
    ax1.grid(alpha=0.25, which="major")
    ax1.legend(fontsize=6.3, loc="upper right", framealpha=0.94, ncol=1)

    # Panel B: Astrometry
    t_row = ast[ast["role"] == "target"].iloc[0]
    c_ast = ast[ast["role"] != "target"]
    med_a = float(np.median(c_ast["dra_05_19_mas"]))
    med_d = float(np.median(c_ast["ddec_05_19_mas"]))
    ax2.scatter(c_ast["dra_05_19_mas"] - med_a, c_ast["ddec_05_19_mas"] - med_d, s=22, color="#64748b", alpha=0.6, label=f"{len(c_ast)} nearby M51 stars")
    ax2.plot(float(t_row["dra_05_19_mas"]) - med_a, float(t_row["ddec_05_19_mas"]) - med_d, "*", color="#dc2626", ms=14, mec="black", mew=0.8, zorder=5,
             label=f"Target: {ast19['net_shift_mas']:.1f} mas ({ast19['pm_mas_yr']:.2f} mas/yr)")
    th = np.linspace(0, 2 * np.pi, 100)
    r3 = 3.0 * math.hypot(ast19["ref_sigma_ra_mas"], ast19["ref_sigma_dec_mas"])
    ax2.plot(r3 * np.cos(th), r3 * np.sin(th), "--", color="#94a3b8", lw=1.2, label=f"3σ bound ({r3:.0f} mas)")
    ax2.axhline(0, color="#cbd5e1", lw=0.8); ax2.axvline(0, color="#cbd5e1", lw=0.8)
    ax2.set_xlim(-45, 45); ax2.set_ylim(-45, 45)
    ax2.set_aspect("equal")
    ax2.set_xlabel("ΔRA (2005 → 2019, mas)", fontsize=9.5)
    ax2.set_ylabel("ΔDec (2005 → 2019, mas)", fontsize=9.5)
    ax2.set_title(f"(b) {ast19['dt_yr']:.2f}-Yr Proper-Motion Check", fontsize=10, weight="bold")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=7.4, loc="upper right", framealpha=0.92)

    plt.tight_layout()
    save_webp(fig, ASSETS / "sed_and_dust.webp")


if __name__ == "__main__":
    main()
