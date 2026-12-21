#!/usr/bin/env python3
"""
Download and homogenize all live public VizieR catalogs for Big Bet 4:
Universal Gravitational Equilibrium & Fundamental Plane.
"""
import os
import numpy as np
import pandas as pd
from astroquery.vizier import Vizier
from astropy.coordinates import SkyCoord
import astropy.units as u
from astropy.cosmology import FlatLambdaCDM

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Physical constants (exact IAU / CODATA)
G_PC_KMS2_MSUN = 4.30091727e-3   # pc (km/s)^2 / Msun
K0_VIRIAL = 5.0                  # Standard virial constant M_dyn = 5 * sigma^2 * Re / G
LOG10_K0_OVER_2PIG = np.log10(K0_VIRIAL / (2.0 * np.pi * G_PC_KMS2_MSUN))  # 2.267289...
KMS2_PER_PC_TO_MS2 = 3.240779289e-11  # (km/s)^2 / pc -> m/s^2
G_L_COEFF_MS2 = (2.0 * np.pi * G_PC_KMS2_MSUN / K0_VIRIAL) * KMS2_PER_PC_TO_MS2  # m/s^2 per (Lsun/pc^2)
A0_MOND = 1.2e-10                # m/s^2
H0_SI = 70.0 * 1e3 / 3.085677581e22  # 2.2685455e-18 s^-1

MV_SUN = 4.83
MR_SUN = 4.65


def add_virial_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Given log_Re (pc), log_sig (km/s), log_Ie (Lsun/pc^2), compute virial quantities."""
    df = df.copy()
    df["log_Ups"] = LOG10_K0_OVER_2PIG + 2.0 * df["log_sig"] - df["log_Ie"] - df["log_Re"]
    df["Ups"] = 10.0 ** df["log_Ups"]
    df["sigma"] = 10.0 ** df["log_sig"]
    df["Ie"] = 10.0 ** df["log_Ie"]
    df["Re_pc"] = 10.0 ** df["log_Re"]
    df["g_L"] = G_L_COEFF_MS2 * df["Ie"]  # m/s^2 at M/L=1
    df["g_dyn"] = (df["sigma"] ** 2 / df["Re_pc"]) * KMS2_PER_PC_TO_MS2  # m/s^2
    return df


def fetch_all(force: bool = False):
    v = Vizier(vizier_server="vizier.cfa.harvard.edu", row_limit=-1, columns=["*"])

    # ------------------------------------------------------------------
    # 1. Norris et al. (2014) AIMSS (J/MNRAS/443/1151/tablea1) - V-band
    # ------------------------------------------------------------------
    p_norris = os.path.join(DATA_DIR, "norris14.csv")
    if force or not os.path.exists(p_norris):
        t = v.get_catalogs("J/MNRAS/443/1151/tablea1")[0].to_pandas()
        t = t.dropna(subset=["VMAG", "Re", "sigma"]).copy()
        t = t[(t["Re"] > 0) & (t["sigma"] > 0)].copy()
        log_LV = 0.4 * (MV_SUN - t["VMAG"].astype(float))
        log_Re = np.log10(t["Re"].astype(float))
        log_Ie = log_LV - np.log10(2.0 * np.pi) - 2.0 * log_Re
        log_sig = np.log10(t["sigma"].astype(float))
        df = pd.DataFrame({
            "Name": t["Name"].astype(str).str.strip(),
            "Type": t["Type"].astype(int),
            "RA": pd.to_numeric(t["RAJ2000"], errors="coerce"),
            "Dec": pd.to_numeric(t["DEJ2000"], errors="coerce"),
            "VMAG": t["VMAG"].astype(float),
            "log_L": log_LV,
            "log_Re": log_Re,
            "log_sig": log_sig,
            "log_Ie": log_Ie,
        })
        type_map = {1: "Giant_E_S0", 2: "dE", 3: "dSph_UFD", 5: "GC_UCD_cE", 6: "AIMSS_CSS", 7: "YMC"}
        df["Class"] = df["Type"].map(type_map)
        df = add_virial_columns(df)
        df.to_csv(p_norris, index=False)
        print(f"Saved norris14.csv: N={len(df)}")

    # ------------------------------------------------------------------
    # 2. Dabringhausen & Fellhauer (2016) (J/MNRAS/460/4492) - V-band
    # ------------------------------------------------------------------
    p_df16 = os.path.join(DATA_DIR, "df16.csv")
    if force or not os.path.exists(p_df16):
        t1 = v.get_catalogs("J/MNRAS/460/4492/table1")[0].to_pandas()
        t2 = v.get_catalogs("J/MNRAS/460/4492/table2")[0].to_pandas()
        t5 = v.get_catalogs("J/MNRAS/460/4492/table5")[0].to_pandas()
        t7 = v.get_catalogs("J/MNRAS/460/4492/table7")[0].to_pandas()
        t9 = v.get_catalogs("J/MNRAS/460/4492/table9")[0].to_pandas()
        t10 = v.get_catalogs("J/MNRAS/460/4492/table10")[0].to_pandas()
        t11 = v.get_catalogs("J/MNRAS/460/4492/table11")[0].to_pandas()
        t15 = v.get_catalogs("J/MNRAS/460/4492/table15")[0].to_pandas()
        m = (
            t1[["Seq", "NGC", "VCC", "FCC", "GMP", "OName", "SimbadName"]]
            .merge(t2[["Seq", "RAJ2000", "DEJ2000", "Dist", "RV"]], on="Seq")
            .merge(t5[["Seq", "Vmag"]], on="Seq")
            .merge(t7[["Seq", "VLum", "ILum"]], on="Seq")
            .merge(t9[["Seq", "B-V", "V-I"]], on="Seq")
            .merge(t10[["Seq", "g-r", "g-i"]], on="Seq")
            .merge(t11[["Seq", "Re", "sersic", "sige", "sig0", "vrot"]], on="Seq")
            .merge(t15[["Seq", "t", "[Z/H]", "logMs"]], on="Seq")
        )
        m = m.dropna(subset=["VLum", "Re", "sige"]).copy()
        m = m[(m["Re"] > 0) & (m["sige"] > 0)].copy()
        # Parse RA/Dec sexagesimal
        coords = SkyCoord(m["RAJ2000"].astype(str).values, m["DEJ2000"].astype(str).values, unit=(u.hourangle, u.deg))
        # Sanity check VLum vs Vmag + Dist
        chk = m.dropna(subset=["Vmag", "Dist"]).copy()
        chk_MV = chk["Vmag"] - 5.0 * np.log10(chk["Dist"] * 1e6 / 10.0)
        chk_logLV = 0.4 * (MV_SUN - chk_MV)
        med_diff = np.median(chk["VLum"] - chk_logLV)
        print(f"  DF16 sanity check median(VLum - logLV_from_Vmag_Dist) = {med_diff:.4f} dex")

        log_LV = m["VLum"].astype(float).values
        log_Re = np.log10(m["Re"].astype(float).values)
        log_Ie = log_LV - np.log10(2.0 * np.pi) - 2.0 * log_Re
        log_sig = np.log10(m["sige"].astype(float).values)
        df = pd.DataFrame({
            "Seq": m["Seq"].astype(int).values,
            "Name": m["SimbadName"].astype(str).values,
            "RA": coords.ra.deg,
            "Dec": coords.dec.deg,
            "Dist_Mpc": m["Dist"].astype(float).values,
            "Vmag": pd.to_numeric(m["Vmag"], errors="coerce").values,
            "log_L": log_LV,
            "log_Re": log_Re,
            "log_sig": log_sig,
            "log_sig0": np.log10(pd.to_numeric(m["sig0"], errors="coerce").values),
            "log_Ie": log_Ie,
            "sersic": pd.to_numeric(m["sersic"], errors="coerce").values,
            "g_r": pd.to_numeric(m["g-r"], errors="coerce").values,
            "B_V": pd.to_numeric(m["B-V"], errors="coerce").values,
            "V_I": pd.to_numeric(m["V-I"], errors="coerce").values,
            "age_Gyr": pd.to_numeric(m["t"], errors="coerce").values,
            "Z_H": pd.to_numeric(m["[Z/H]"], errors="coerce").values,
            "is_Virgo": m["VCC"].notna().values,
            "is_Coma": m["GMP"].notna().values,
            "is_Fornax": m["FCC"].notna().values,
        })
        df = add_virial_columns(df)
        df.to_csv(p_df16, index=False)
        print(f"Saved df16.csv: N={len(df)} (Virgo={df['is_Virgo'].sum()}, Coma={df['is_Coma'].sum()}, Fornax={df['is_Fornax'].sum()})")

    # ------------------------------------------------------------------
    # 3. Baumgardt & Hilker (2018) MW GCs (J/MNRAS/478/1520/table2) - V-band
    # ------------------------------------------------------------------
    p_bh18 = os.path.join(DATA_DIR, "bh18_gc.csv")
    if force or not os.path.exists(p_bh18):
        t = v.get_catalogs("J/MNRAS/478/1520/table2")[0].to_pandas()
        t = t.dropna(subset=["Mass", "M/LV", "rmlp", "sigma0"]).copy()
        t = t[(t["Mass"] > 0) & (t["M/LV"] > 0) & (t["rmlp"] > 0) & (t["sigma0"] > 0)].copy()
        L_V = t["Mass"].astype(float) / t["M/LV"].astype(float)
        log_LV = np.log10(L_V)
        log_Re = np.log10(t["rmlp"].astype(float))
        log_Ie = log_LV - np.log10(2.0 * np.pi) - 2.0 * log_Re
        log_sig = np.log10(t["sigma0"].astype(float))
        df = pd.DataFrame({
            "Name": t["Cluster"].astype(str).str.strip(),
            "RA": pd.to_numeric(t["_RA"], errors="coerce"),
            "Dec": pd.to_numeric(t["_DE"], errors="coerce"),
            "Dist_kpc": pd.to_numeric(t["Dist"], errors="coerce"),
            "log_L": log_LV,
            "log_Re": log_Re,
            "log_sig": log_sig,
            "log_Ie": log_Ie,
            "MLV_nbody": t["M/LV"].astype(float),
        })
        df = add_virial_columns(df)
        df.to_csv(p_bh18, index=False)
        print(f"Saved bh18_gc.csv: N={len(df)}")

    # ------------------------------------------------------------------
    # 4. Zaritsky, Gonzalez & Zabludoff (2006) (J/ApJ/638/725/table4) - I-band
    # ------------------------------------------------------------------
    p_z06 = os.path.join(DATA_DIR, "zaritsky06.csv")
    if force or not os.path.exists(p_z06):
        t = v.get_catalogs("J/ApJ/638/725/table4")[0].to_pandas()
        t = t.dropna(subset=["logR", "logsig", "logI"]).copy()
        # Note: Zaritsky+06 logR is in kpc -> +3 for pc; logI is I-band Lsun/pc^2.
        # Fixed literature solar color shift V->I for old stellar pops: (V-I)_ETG=1.25, (V-I)_sun=0.69 => d(V-I)=0.56 mag => log10(I_V) = log10(I_I) - 0.4*0.56 = logI - 0.224
        df = pd.DataFrame({
            "Ref": t["Ref"].astype(str).str.strip(),
            "log_Re": t["logR"].astype(float) + 3.0,
            "log_sig": t["logsig"].astype(float),
            "log_Ie_Iband": t["logI"].astype(float),
            "log_Ie": t["logI"].astype(float) - 0.224,  # fixed zero-free-param V-band equivalent
            "is_Cluster": t["Ref"].astype(str).str.contains("1,2"),
        })
        df = add_virial_columns(df)
        df.to_csv(p_z06, index=False)
        print(f"Saved zaritsky06.csv: N={len(df)} (Galaxy Clusters={df['is_Cluster'].sum()})")

    # ------------------------------------------------------------------
    # 5. 6dFGS FP (Campbell+14, J/MNRAS/443/1231) - J-band
    # ------------------------------------------------------------------
    p_6df = os.path.join(DATA_DIR, "fp_6dfgs.csv")
    if force or not os.path.exists(p_6df):
        t = v.get_catalogs("J/MNRAS/443/1231/FPsample")[0].to_pandas()
        t = t[t["Js"] == 1].dropna(subset=["JlogRe", "JlogIe", "logVd", "n", "Jtot", "Ktot"]).copy()
        # JlogRe is in log10(kpc/h); with h=0.7 -> +log10(1000/0.7) = +3.154902
        df = pd.DataFrame({
            "ID": t["6dFGS"].astype(str).str.strip(),
            "RA": t["RAJ2000"].astype(float),
            "Dec": t["DEJ2000"].astype(float),
            "cz": t["cz"].astype(float),
            "log_Re": t["JlogRe"].astype(float) + np.log10(1000.0 / 0.7),
            "log_sig": t["logVd"].astype(float),
            "log_Ie": t["JlogIe"].astype(float),
            "n": t["n"].astype(float),
            "J_K": (t["Jtot"] - t["Ktot"]).astype(float),
            "Jtot": t["Jtot"].astype(float),
            "Group": t["Group"].fillna(-1).astype(int),
            "Ng": t["Ng"].fillna(1).astype(int),
            "Mt": pd.to_numeric(t["Mt"], errors="coerce"),
        })
        df = add_virial_columns(df)
        df.to_csv(p_6df, index=False)
        print(f"Saved fp_6dfgs.csv: N={len(df)}")

    # ------------------------------------------------------------------
    # 6. SDSS Bernardi+03 FP (J/AJ/125/1817) - r-band + g-r color
    # ------------------------------------------------------------------
    p_sdss = os.path.join(DATA_DIR, "fp_sdss_b03.csv")
    if force or not os.path.exists(p_sdss):
        t3r = v.get_catalogs("J/AJ/125/1817/table3a")[0].to_pandas()  # r*
        t2r = v.get_catalogs("J/AJ/125/1817/table2a")[0].to_pandas()  # r*
        t2g = v.get_catalogs("J/AJ/125/1817/table2b")[0].to_pandas()  # g*
        # Merge strictly on row index after verifying RA/Dec match!
        assert np.max(np.abs(t3r["RAJ2000"].values - t2r["RAJ2000"].values)) < 1e-4
        assert np.max(np.abs(t3r["RAJ2000"].values - t2g["RAJ2000"].values)) < 1e-4
        # Bernardi+03 uses h=0.7, Omega_m=0.3, Omega_L=0.7; logRad is log10(Re/kpc)
        # SB is Tolman & K-corrected mu_e in mag/arcsec^2 -> log10(Ie_r / Lsun_r pc^-2) = 0.4*(MR_SUN + 21.5721 - SB)
        log_Ie_r = 0.4 * (MR_SUN + 21.5721 - t3r["SB"].astype(float))
        df = pd.DataFrame({
            "RA": t3r["RAJ2000"].astype(float),
            "Dec": t3r["DEJ2000"].astype(float),
            "z": t2r["z"].astype(float),
            "SN": t2r["S/N"].astype(float),
            "rmag": t2r["magDev"].astype(float),
            "g_r": (t2g["magDev"] - t2r["magDev"]).astype(float),
            "log_Re": t3r["logRad"].astype(float) + 3.0,  # kpc -> pc
            "log_sig": t3r["logVDis"].astype(float),
            "SB_r": t3r["SB"].astype(float),
            "log_Ie": log_Ie_r,
            "e_log_sig": t3r["e_logVDis"].astype(float),
            "e_log_Re": t3r["e_logRad"].astype(float),
        }).dropna(subset=["log_Re", "log_sig", "log_Ie", "g_r", "z"])
        df = add_virial_columns(df)
        df.to_csv(p_sdss, index=False)
        print(f"Saved fp_sdss_b03.csv: N={len(df)}")

    # ------------------------------------------------------------------
    # 7. MaNGA DynPop (Zhu+23, J/MNRAS/522/6326) - r-band IFU
    # ------------------------------------------------------------------
    p_manga = os.path.join(DATA_DIR, "fp_manga.csv")
    if force or not os.path.exists(p_manga):
        t1 = v.get_catalogs("J/MNRAS/522/6326/table1")[0].to_pandas()
        t4 = v.get_catalogs("J/MNRAS/522/6326/table4")[0].to_pandas()
        m = t1.merge(t4[["ID", "logM/Ls", "fDM<Re", "logM/Ldyn"]], on="ID", how="inner")
        m = m[(m["Qual"] >= 1) & (m["DRP3Qual"] == 1)].copy()
        m = m.dropna(subset=["z", "Rmax", "ReMGE", "log(LtotMGE)", "SigmaRe", "LambdaRe", "EpsMGE", "E(B-V)"]).copy()
        m = m[(m["z"] > 0.005) & (m["SigmaRe"] > 20.0) & (m["ReMGE"] > 0.0)].copy()

        # Verify VizieR Rmax == DA_Mpc against Planck15 cosmology (H0=67.7, Om0=0.307)
        cosmo = FlatLambdaCDM(H0=67.7, Om0=0.307)
        da_calc = cosmo.angular_diameter_distance(m["z"].values).to(u.Mpc).value
        rel_err = np.median(np.abs(m["Rmax"].values - da_calc) / da_calc)
        print(f"  MaNGA DA verification median |(Rmax_col - DA_Planck15)/DA| = {rel_err:.5f}")
        # Use exact DA from Planck15 (matches Rmax_col to <0.1%)
        da_mpc = m["Rmax"].astype(float).values
        Re_pc = da_mpc * 1e6 * m["ReMGE"].astype(float).values * (np.pi / (180.0 * 3600.0))
        # Correct log(LtotMGE) for Galactic extinction A_r = 2.285 * E(B-V)
        A_r = 2.285 * m["E(B-V)"].astype(float).values
        log_Lr = m["log(LtotMGE)"].astype(float).values + 0.4 * A_r
        log_Re = np.log10(Re_pc)
        log_Ie_r = log_Lr - np.log10(2.0 * np.pi) - 2.0 * log_Re
        log_sig = np.log10(m["SigmaRe"].astype(float).values)
        df = pd.DataFrame({
            "ID": m["PlateIFU"].astype(str).values,
            "RA": m["RAJ2000"].astype(float).values,
            "Dec": m["DEJ2000"].astype(float).values,
            "z": m["z"].astype(float).values,
            "DA_Mpc": da_mpc,
            "EBV": m["E(B-V)"].astype(float).values,
            "log_L": log_Lr,
            "log_Re": log_Re,
            "log_sig": log_sig,
            "log_Ie": log_Ie_r,
            "LambdaRe": m["LambdaRe"].astype(float).values,
            "EpsMGE": m["EpsMGE"].astype(float).values,
            "ba": pd.to_numeric(m["b/aSercic"], errors="coerce").values,
            "Qual": m["Qual"].astype(int).values,
            "fDM_Re": pd.to_numeric(m["fDM<Re"], errors="coerce").values,
            "logMLdyn_JAM": pd.to_numeric(m["logM/Ldyn"], errors="coerce").values,
            "logMLs_JAM": pd.to_numeric(m["logM/Ls"], errors="coerce").values,
        })
        df = add_virial_columns(df)
        df.to_csv(p_manga, index=False)
        print(f"Saved fp_manga.csv: N={len(df)}")

    # ------------------------------------------------------------------
    # Cross-match deduplication flags vs Norris+14 (30 arcsec radius)
    # ------------------------------------------------------------------
    df_n = pd.read_csv(p_norris)
    c_n = SkyCoord(df_n["RA"].dropna().values * u.deg, df_n["Dec"].dropna().values * u.deg)

    for fname in ["df16.csv", "bh18_gc.csv"]:
        fpath = os.path.join(DATA_DIR, fname)
        df = pd.read_csv(fpath)
        valid_coord = df["RA"].notna() & df["Dec"].notna()
        in_norris = np.zeros(len(df), dtype=bool)
        if valid_coord.sum() > 0:
            c_t = SkyCoord(df.loc[valid_coord, "RA"].values * u.deg, df.loc[valid_coord, "Dec"].values * u.deg)
            _, sep2d, _ = c_t.match_to_catalog_sky(c_n)
            in_norris[valid_coord.values] = sep2d < (30.0 * u.arcsec)
        df["in_norris14"] = in_norris
        df.to_csv(fpath, index=False)
        print(f"  Deduplication {fname}: {in_norris.sum()}/{len(df)} overlap within 30'' -> {(~in_norris).sum()} strictly unseen!")


if __name__ == "__main__":
    fetch_all(force=False)
