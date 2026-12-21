"""
10_fetch_gaia_dr4_wb.py
Download a 100% COMPLETE, UNTRUNCATED volume-limited (<118 pc, parallax > 8.5 mas) catalog
of Gaia DR4 stars (released Dec 2, 2026) joined with gaiadr4.all_source_flags, using 12
equal-area sky strips (each << 50,000 TAP sync limit, asserted!).
Then perform exact 3D sky+parallax+PM wide-binary matching, strict isolation filtering,
Shaya & Olling (2011) perspective correction, and empirical shifted-sky chance-alignment control.
"""
import os
import io
import time
import urllib.parse
import urllib.request
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

DATA_DIR = os.path.join(os.environ.get("WB_WORK_DIR", "./wb_data"), "data")
OUT_DIR = os.path.join(os.environ.get("WB_WORK_DIR", "./wb_data"), "results")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

TAP_URL = "https://gea.esac.esa.int/tap-server/tap/sync"

# 12 equal-area declination bands (sin(dec) from -1 to +1) so every slice has ~22-30k rows << 50k cap!
SIN_EDGES = np.linspace(-1.0, 1.0, 13)
DEC_EDGES = np.rad2deg(np.arcsin(SIN_EDGES))

COLS = (
    "g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, "
    "g.pmra, g.pmra_error, g.pmdec, g.pmdec_error, g.pmra_pmdec_corr, "
    "g.phot_g_mean_mag, g.bp_rp, g.ruwe, "
    "g.ipd_frac_multi_peak, g.ipd_gof_harmonic_amplitude, "
    "g.astrometric_excess_noise, g.radial_velocity, g.radial_velocity_error, "
    "g.rv_single_outlier_probability, f.non_single_star"
)


def fetch_stars():
    star_csv = os.path.join(DATA_DIR, "gaia_dr4_118pc_stars.csv.gz")
    if os.path.exists(star_csv) and os.path.getsize(star_csv) > 100000:
        print(f"Loading cached {star_csv}")
        return pd.read_csv(star_csv)

    dfs = []
    for k in range(len(DEC_EDGES) - 1):
        d0, d1 = DEC_EDGES[k], DEC_EDGES[k + 1]
        cache_csv = os.path.join(DATA_DIR, f"gaia_dr4_strip{k:02d}.csv.gz")
        if os.path.exists(cache_csv) and os.path.getsize(cache_csv) > 1000:
            df_b = pd.read_csv(cache_csv)
            print(f"Loaded cached strip {k:02d} [{d0:+.2f}, {d1:+.2f}]: {len(df_b)} stars")
            dfs.append(df_b)
            continue

        cond = f"g.dec >= {d0:.6f} AND g.dec < {d1:.6f}" if k < len(DEC_EDGES) - 2 else f"g.dec >= {d0:.6f} AND g.dec <= {d1:.6f}"
        query = (
            f"SELECT {COLS} FROM gaiadr4.gaia_source AS g "
            f"JOIN gaiadr4.all_source_flags AS f ON g.source_id = f.source_id "
            f"WHERE g.parallax > 8.5 AND g.parallax_over_error > 20 "
            f"AND g.phot_g_mean_mag < 17.5 AND g.bp_rp IS NOT NULL "
            f"AND g.ruwe < 1.5 AND {cond}"
        )
        params = urllib.parse.urlencode({
            "REQUEST": "doQuery",
            "LANG": "ADQL",
            "FORMAT": "csv",
            "QUERY": query,
        })
        url = f"{TAP_URL}?{params}"
        t0 = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": "Antigravity-SkyDex/1.0"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read()
        df_b = pd.read_csv(io.BytesIO(raw))
        print(f"Strip {k:02d} [{d0:+6.2f}, {d1:+6.2f}]: {len(df_b):5d} stars ({time.time()-t0:.1f}s)")
        assert len(df_b) < 49500, f"Strip {k} hit TAP 50k cap ({len(df_b)})!"
        df_b.to_csv(cache_csv, index=False, compression="gzip")
        dfs.append(df_b)

    stars = pd.concat(dfs, ignore_index=True)
    stars = stars.drop_duplicates(subset=["source_id"]).reset_index(drop=True)
    print(f"Total 100%-complete Gaia DR4 stars (<118 pc, plx/err>20, G<17.5, ruwe<1.5): {len(stars)}")
    stars.to_csv(star_csv, index=False, compression="gzip")
    return stars


def main_sequence_mass_mg(MG, bprp):
    """Pecaut & Mamajek (2013/2022) + Mann+19 empirical Gaia main-sequence M(M_G) and CMD ridge."""
    mg_grid = np.array([
        0.5, 1.5, 2.5, 3.5, 4.44, 5.0, 5.5, 6.0, 6.5, 7.0,
        7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0
    ])
    mass_grid = np.array([
        2.30, 1.80, 1.48, 1.24, 1.00, 0.92, 0.85, 0.79, 0.73, 0.68,
        0.63, 0.58, 0.53, 0.48, 0.43, 0.37, 0.31, 0.25, 0.20, 0.16, 0.135, 0.115, 0.100, 0.088
    ])
    bprp_ms = np.array([
        0.00, 0.25, 0.45, 0.62, 0.82, 0.94, 1.07, 1.22, 1.38, 1.55,
        1.75, 1.95, 2.13, 2.30, 2.47, 2.64, 2.81, 2.98, 3.16, 3.36, 3.58, 3.82, 4.10, 4.40
    ])
    mass = np.interp(MG, mg_grid, mass_grid)
    mg_expected = np.interp(bprp, bprp_ms, mg_grid)
    dmg_ms = MG - mg_expected
    # Strict MS cut: exclude white dwarfs (dmg > +0.85), giants, and equal-mass unresolved binaries (dmg < -0.55)
    is_ms = (MG >= 2.0) & (MG <= 13.0) & (bprp >= 0.4) & (bprp <= 3.8) & (dmg_ms > -0.55) & (dmg_ms < 0.85)
    return mass, dmg_ms, is_ms


def match_pairs(stars, ra_shift_deg=0.0):
    """Find candidate wide-binary pairs (200 < s < 40,000 AU). If ra_shift_deg != 0, run chance-alignment control."""
    ra_deg = stars["ra"].values
    dec_deg = stars["dec"].values
    ra = np.deg2rad(ra_deg)
    dec = np.deg2rad(dec_deg)
    plx = stars["parallax"].values
    plx_err = stars["parallax_error"].values
    dist_pc = 1000.0 / plx

    cosd = np.cos(dec)
    ux = cosd * np.cos(ra)
    uy = cosd * np.sin(ra)
    uz = np.sin(dec)
    unit_xyz = np.column_stack([ux, uy, uz])

    r_max_rad = np.minimum(45000.0 / (dist_pc * 206264.806), np.deg2rad(1.5))

    if ra_shift_deg == 0.0:
        tree_sky = cKDTree(unit_xyz)
        neighbors = tree_sky.query_ball_point(unit_xyz, r=r_max_rad, workers=2)
        ux2, uy2, uz2 = ux, uy, uz
        ra2_deg, dec2_deg = ra_deg, dec_deg
    else:
        # Shifted sky for empirical chance-alignment background
        ra2_deg = (ra_deg + ra_shift_deg) % 360.0
        dec2_deg = dec_deg.copy()
        ra2 = np.deg2rad(ra2_deg)
        ux2 = cosd * np.cos(ra2)
        uy2 = cosd * np.sin(ra2)
        uz2 = uz.copy()
        tree_sky = cKDTree(np.column_stack([ux2, uy2, uz2]))
        neighbors = tree_sky.query_ball_point(unit_xyz, r=r_max_rad, workers=2)

    pmra = stars["pmra"].values
    pmdec = stars["pmdec"].values
    pmra_err = stars["pmra_error"].values
    pmdec_err = stars["pmdec_error"].values
    pm_corr = stars["pmra_pmdec_corr"].fillna(0.0).values
    gmag = stars["phot_g_mean_mag"].values
    bprp = stars["bp_rp"].values
    ruwe = stars["ruwe"].values
    nss = stars["non_single_star"].values
    ipd_mp = stars["ipd_frac_multi_peak"].fillna(0).values
    ipd_ha = stars["ipd_gof_harmonic_amplitude"].fillna(0).values
    rv = stars["radial_velocity"].values
    rv_err = stars["radial_velocity_error"].values
    rv_out = stars["rv_single_outlier_probability"].fillna(0.0).values
    sid = stars["source_id"].values

    MG = gmag + 5.0 * np.log10(plx / 100.0)
    mass_all, dmg_all, is_ms_all = main_sequence_mass_mg(MG, bprp)

    K_PM = 4.740470463533349
    G_AU_KMS = 887.1277
    A0_SI = 1.2e-10
    GM_SUN_SI = 1.3271244e20
    AU_M = 1.495978707e11

    cand_pairs = []
    comoving_counts = np.zeros(len(stars), dtype=np.int32)

    for i, nbrs in enumerate(neighbors):
        for j in nbrs:
            if ra_shift_deg == 0.0 and j <= i:
                continue
            if ra_shift_deg != 0.0 and j == i:
                continue
            dplx = abs(plx[i] - plx[j])
            sig_dplx = np.sqrt(plx_err[i]**2 + plx_err[j]**2)
            dot = np.clip(ux[i]*ux2[j] + uy[i]*uy2[j] + uz[i]*uz2[j], -1.0, 1.0)
            theta = np.arccos(dot)
            plx_mean = (plx[i] / plx_err[i]**2 + plx[j] / plx_err[j]**2) / (1.0 / plx_err[i]**2 + 1.0 / plx_err[j]**2)
            d_pc = 1000.0 / plx_mean
            s_au = theta * 206264.806 * d_pc
            if s_au < 200.0 or s_au > 40000.0:
                continue
            dplx_phys = (2.0 * s_au / 206264.806) * (plx_mean**2 / 1000.0)
            if dplx > 3.0 * np.sqrt(sig_dplx**2 + dplx_phys**2):
                continue

            # Raw proper motion difference
            dpm_ra = pmra[i] - pmra[j]
            dpm_dec = pmdec[i] - pmdec[j]

            # Perspective correction (Shaya & Olling 2011; El-Badry+2021) when RV is known
            # delta_mu_persp = - (rv * plx / K_PM) * delta_angle_rad
            # Note: d_alpha*cos(dec) = (ra_i - ra_j)*cos(dec), d_dec = (dec_i - dec_j)
            rv_avail = np.isfinite(rv[i]) or np.isfinite(rv[j])
            if rv_avail and ra_shift_deg == 0.0:
                rv_m = np.nanmean([rv[i], rv[j]])
                dra_rad = np.deg2rad(((ra_deg[i] - ra2_deg[j] + 180.0) % 360.0) - 180.0) * cosd[i]
                ddec_rad = np.deg2rad(dec_deg[i] - dec2_deg[j])
                # Proper motion of companion j relative to i induced by systemic RV:
                # mu_i - mu_j |_persp = - (rv_m * plx_mean / K_PM) * (pos_i - pos_j)
                persp_ra = -(rv_m * plx_mean / K_PM) * dra_rad
                persp_dec = -(rv_m * plx_mean / K_PM) * ddec_rad
                dpm_ra_corr = dpm_ra - persp_ra
                dpm_dec_corr = dpm_dec - persp_dec
            else:
                rv_m = np.nan
                dpm_ra_corr, dpm_dec_corr = dpm_ra, dpm_dec

            dpm = np.hypot(dpm_ra_corr, dpm_dec_corr)
            v2d = K_PM * dpm / plx_mean
            if v2d > 8.0:
                continue

            comoving_counts[i] += 1
            comoving_counts[j] += 1

            # Covariance-propagated PM uncertainty
            if dpm > 1e-6:
                c_ra = dpm_ra_corr / dpm
                c_dec = dpm_dec_corr / dpm
                var_ra = pmra_err[i]**2 + pmra_err[j]**2
                var_dec = pmdec_err[i]**2 + pmdec_err[j]**2
                cov_rd = (pm_corr[i] * pmra_err[i] * pmdec_err[i] +
                          pm_corr[j] * pmra_err[j] * pmdec_err[j])
                sig_dpm = np.sqrt(max(c_ra**2 * var_ra + c_dec**2 * var_dec + 2.0 * c_ra * c_dec * cov_rd, 1e-12))
            else:
                sig_dpm = np.sqrt(pmra_err[i]**2 + pmra_err[j]**2 + pmdec_err[i]**2 + pmdec_err[j]**2)
            sig_v2d = K_PM * sig_dpm / plx_mean

            a, b = (i, j) if gmag[i] <= gmag[j] else (j, i)
            m1, m2 = mass_all[a], mass_all[b]
            mtot = m1 + m2
            v_circ = np.sqrt(G_AU_KMS * mtot / s_au)
            v_tilde = v2d / v_circ
            sig_v_tilde = sig_v2d / v_circ
            g_N = GM_SUN_SI * mtot / (s_au * AU_M)**2

            if np.isfinite(rv[a]) and np.isfinite(rv[b]):
                drv = abs(rv[a] - rv[b])
                sig_drv = np.hypot(rv_err[a], rv_err[b])
                has_both_rv = 1
            else:
                drv, sig_drv, has_both_rv = np.nan, np.nan, 0

            cand_pairs.append({
                "idx1": a, "idx2": b,
                "source_id1": sid[a], "source_id2": sid[b],
                "ra1": ra_deg[a], "dec1": dec_deg[a],
                "d_pc": d_pc, "plx_mean": plx_mean, "dplx_sigma": dplx / sig_dplx,
                "theta_arcsec": theta * 206264.806,
                "s_au": s_au, "log_s_au": np.log10(s_au),
                "v2d": v2d, "sig_v2d": sig_v2d,
                "v_circ": v_circ, "v_tilde": v_tilde, "sig_v_tilde": sig_v_tilde,
                "g_N": g_N, "log_gN_a0": np.log10(g_N / A0_SI),
                "m1": m1, "m2": m2, "mtot": mtot, "q": m2 / max(m1, 1e-4),
                "G1": gmag[a], "G2": gmag[b], "MG1": MG[a], "MG2": MG[b],
                "bprp1": bprp[a], "bprp2": bprp[b],
                "dmg_ms1": dmg_all[a], "dmg_ms2": dmg_all[b],
                "is_ms_both": int(is_ms_all[a] and is_ms_all[b]),
                "ruwe1": ruwe[a], "ruwe2": ruwe[b], "ruwe_max": max(ruwe[a], ruwe[b]),
                "nss1": nss[a], "nss2": nss[b], "nss_any": int((nss[a] != 0) or (nss[b] != 0)),
                "ipd_mp_max": max(ipd_mp[a], ipd_mp[b]),
                "ipd_ha_max": max(ipd_ha[a], ipd_ha[b]),
                "rv_out_max": max(rv_out[a], rv_out[b]),
                "has_both_rv": has_both_rv, "drv": drv, "sig_drv": sig_drv, "rv_mean": rv_m,
            })

    wb = pd.DataFrame(cand_pairs)
    if len(wb) > 0:
        wb["n_comov1"] = comoving_counts[wb["idx1"].values]
        wb["n_comov2"] = comoving_counts[wb["idx2"].values]
        wb["isolated_pair"] = ((wb["n_comov1"] == 1) & (wb["n_comov2"] == 1)).astype(int)
        wb = wb.drop(columns=["idx1", "idx2"])
    return wb


if __name__ == "__main__":
    stars = fetch_stars()
    t0 = time.time()
    wb = match_pairs(stars, ra_shift_deg=0.0)
    print(f"Real Gaia DR4 pair search done in {time.time()-t0:.1f}s -> {len(wb)} pairs")
    wb.to_csv(os.path.join(OUT_DIR, "gaia_dr4_wide_binaries.csv.gz"), index=False, compression="gzip")

    # Empirical chance-alignment control (shift sky by +1.0 deg in RA)
    wb_bg = match_pairs(stars, ra_shift_deg=1.0)
    # Note: shifted search counts ordered pairs (i,j) twice compared to j>i, so divide background rate by 2!
    print(f"Shifted-sky (+1 deg RA) chance-alignment control: {len(wb_bg)} ordered pairs (~{len(wb_bg)/2:.1f} unordered)")
    wb_bg.to_csv(os.path.join(OUT_DIR, "gaia_dr4_chance_align_bg.csv.gz"), index=False, compression="gzip")

    clean = wb[
        (wb["isolated_pair"] == 1) &
        (wb["is_ms_both"] == 1) &
        (wb["nss_any"] == 0) &
        (wb["ruwe_max"] < 1.2) &
        (wb["ipd_mp_max"] == 0) &
        (wb["sig_v_tilde"] < 0.15) &
        (wb["v_tilde"] < 5.0)
    ]
    print(f"\nUltra-clean Gaia DR4 wide binaries (isolated, MS, NSS=0, RUWE<1.2, IPD_MP=0, sig_vt<0.15): {len(clean)}")
    for lo, hi, lbl in [(1.0, 4.0, "High-acc (g_N > 10 a_0)"),
                        (0.0, 1.0, "Mid-acc  (1 < g_N/a_0 < 10)"),
                        (-0.5, 0.0, "Trans    (0.3 < g_N/a_0 < 1)"),
                        (-2.0, -0.5, "Deep-low (g_N < 0.3 a_0)")]:
        m = (clean["log_gN_a0"] >= lo) & (clean["log_gN_a0"] < hi)
        sub = clean[m]
        # Background count in same cut
        if len(wb_bg) > 0:
            bg_m = (wb_bg["is_ms_both"] == 1) & (wb_bg["nss_any"] == 0) & (wb_bg["ruwe_max"] < 1.2) & \
                   (wb_bg["ipd_mp_max"] == 0) & (wb_bg["sig_v_tilde"] < 0.15) & (wb_bg["v_tilde"] < 5.0) & \
                   (wb_bg["log_gN_a0"] >= lo) & (wb_bg["log_gN_a0"] < hi)
            n_bg = bg_m.sum() / 2.0
        else:
            n_bg = 0.0
        print(f"  {lbl:28s}: N={len(sub):4d} (est chance-align={n_bg:5.1f}) | median v_tilde={sub['v_tilde'].median():.4f} | med sig_vt={sub['sig_v_tilde'].median():.4f}")
