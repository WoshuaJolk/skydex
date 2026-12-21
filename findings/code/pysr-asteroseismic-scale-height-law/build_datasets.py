#!/usr/bin/env python3
"""
Fetch and construct all real public observational asteroseismology datasets
strictly according to preregistration.md:
  1. Kepler APOKASC-3 (Pinsonneault+25, J/ApJS/276/69) + Gaia DR3 + Berger+20 Av
  2. Kepler Dwarfs & Subgiants (Serenelli+17 J/ApJS/233/23 + LEGACY J/ApJ/835/173) + Gaia DR3 + 2MASS
  3. K2 GAP DR3 + GALAH (Zinn+22 J/ApJ/926/191) + Gaia DR3 + 2MASS (Zero-shot Spacecraft #1)
  4. TESS SCVZ (Mackereth+21 J/MNRAS/502/1947) + Gaia DR3 (Zero-shot Spacecraft #2)
  5. Dynamical Double-Lined Eclipsing Binaries (Gaulme+16 J/ApJ/832/121 + Hedlund+26 compilation)
  6. Globular Cluster M4 (Howell+22 J/MNRAS/515/3184, [Fe/H] = -1.16)
"""
import os
import io
import time
import warnings
import requests
import numpy as np
import pandas as pd
from astropy.table import Table
from astropy.coordinates import SkyCoord
import astropy.units as u
from astroquery.vizier import Vizier

warnings.filterwarnings("ignore")

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Canonical solar reference values (preregistration.md)
NUMAX_SUN = 3090.0   # uHz
DNU_SUN = 135.1      # uHz
TEFF_SUN = 5772.0    # K
NMAX_SUN = NUMAX_SUN / DNU_SUN  # 22.8719467...

# ---------------------------------------------------------------------------
# Exact Lindegren et al. (2021, A&A 649, A4) Gaia EDR3/DR3 parallax zero-point
# Tables 9 (5-parameter) & 10 (6-parameter) from arXiv:2012.01742
# ---------------------------------------------------------------------------
_L21_G = np.array([6.0, 10.8, 11.2, 11.8, 12.2, 12.9, 13.1, 15.9, 16.1, 17.5, 19.0, 20.0, 21.0])
_L21_Z5 = np.array([
    # q00,    q01,    q02,    q10,    q11,     q20,   q30,   q40
    [-26.98,  -9.62,  27.40,  -25.1,   0.0, -1257.0,   0.0,   0.0],
    [-27.23,  -3.07,  23.04,   35.3,  15.7, -1257.0,   0.0,   0.0],
    [-30.33,  -9.23,   9.08,  -88.4, -11.8, -1257.0,   0.0,   0.0],
    [-33.54, -10.08,  13.28, -126.7,  11.6, -1257.0,   0.0,   0.0],
    [-13.65,  -0.07,   9.35, -111.4,  40.6, -1257.0,   0.0,   0.0],
    [-19.53,  -1.64,  15.86,  -66.8,  20.6, -1257.0,   0.0,   0.0],
    [-37.99,   2.63,  16.14,   -5.7,  14.0, -1257.0, 107.9, 104.3],
    [-38.33,   5.61,  15.42,    0.0,  18.7, -1189.0, 243.8, 155.2],
    [-31.05,   2.83,   8.59,    0.0,  15.5, -1404.0, 105.5, 170.7],
    [-29.18,  -0.09,   2.41,    0.0,  24.5, -1165.0, 189.7, 325.0],
    [-18.40,   5.98,  -6.46,    0.0,   5.5,     0.0,   0.0, 276.6],
    [-12.65,  -4.57,  -7.46,    0.0,  97.9,     0.0,   0.0,   0.0],
    [-18.22, -15.24, -18.54,    0.0, 128.2,     0.0,   0.0,   0.0],
])
_L21_Z6 = np.array([
    # q00,    q01,    q02,    q10,    q11,    q12,     q20
    [-27.85,  -7.78,  27.47,  -32.1,  14.4,   9.5,   -67.0],
    [-28.91,  -3.57,  22.92,    7.7,  12.6,   1.6,  -572.0],
    [-26.72,  -8.74,   9.36,  -30.3,   5.6,  17.2, -1104.0],
    [-29.04,  -9.69,  13.63,  -49.4,  36.3,  17.7, -1129.0],
    [-12.39,  -2.16,  10.23,  -92.6,  19.8,  27.6,  -365.0],
    [-18.99,  -1.93,  15.90,  -57.2,  -8.0,  19.9,  -554.0],
    [-38.29,   2.59,  16.20,  -10.5,   1.4,   0.4,  -960.0],
    [-36.83,   4.20,  15.76,   22.3,  11.1,  10.0, -1367.0],
    [-28.37,   1.99,   9.28,   50.4,  17.2,  13.7, -1351.0],
    [-24.68,  -1.37,   3.52,   86.8,  19.8,  21.3, -1380.0],
    [-15.32,   4.01,  -6.03,   29.2,  14.1,   0.4,  -563.0],
    [-13.73, -10.92,  -8.30,  -74.4, 196.4, -42.0,   536.0],
    [-29.53, -20.34, -18.74,  -39.5, 326.8,-262.3,  1598.0],
])


def lindegren21_zp_mas(gmag, nu_eff, pseudocolour, ecl_lat_deg, astrom_solved):
    """Return Lindegren+21 parallax zero-point bias Z in mas (subtract from raw parallax)."""
    g = np.clip(np.asarray(gmag, dtype=float), 6.0, 21.0)
    beta = np.deg2rad(np.asarray(ecl_lat_deg, dtype=float))
    s = np.sin(beta)
    b0 = np.ones_like(s)
    b1 = s
    b2 = s**2 - 1.0 / 3.0

    solved = np.asarray(astrom_solved, dtype=float)
    nu5 = np.asarray(nu_eff, dtype=float)
    nu6 = np.asarray(pseudocolour, dtype=float)
    x = np.where(solved == 95, nu6, nu5)
    # Fallback for any missing nu_eff
    x = np.where(np.isfinite(x), x, 1.48)

    c0 = np.ones_like(x)
    c1 = np.clip(x - 1.48, -0.24, 0.24)
    c2 = np.clip(1.48 - x, 0.0, 0.24) ** 3
    c3 = np.minimum(x - 1.24, 0.0)
    c4 = np.maximum(x - 1.72, 0.0)

    # Interpolate q_jk(G)
    q5 = np.column_stack([np.interp(g, _L21_G, _L21_Z5[:, i]) for i in range(8)])
    z5 = (
        (q5[:, 0] * b0 + q5[:, 1] * b1 + q5[:, 2] * b2) * c0
        + (q5[:, 3] * b0 + q5[:, 4] * b1) * c1
        + q5[:, 5] * b0 * c2
        + q5[:, 6] * b0 * c3
        + q5[:, 7] * b0 * c4
    )

    q6 = np.column_stack([np.interp(g, _L21_G, _L21_Z6[:, i]) for i in range(7)])
    z6 = (
        (q6[:, 0] * b0 + q6[:, 1] * b1 + q6[:, 2] * b2) * c0
        + (q6[:, 3] * b0 + q6[:, 4] * b1 + q6[:, 5] * b2) * c1
        + q6[:, 6] * b0 * c2
    )

    z_uas = np.where(solved == 95, z6, z5)
    # Default -17 uas where G or ecl_lat missing
    z_uas = np.where(np.isfinite(z_uas), z_uas, -17.0)
    return z_uas * 1e-3  # mas


def compute_r_sbcr(gmag, ksmag, plx_corr_mas, av, numax):
    """
    100% spectroscopic-Teff-free geometric radius via Salsi et al. (2021, A&A 652, A26)
    interferometrically calibrated Gaia-2MASS Surface-Brightness-Color Relation.
    """
    g = np.asarray(gmag, dtype=float)
    ks = np.asarray(ksmag, dtype=float)
    plx = np.asarray(plx_corr_mas, dtype=float)
    av_arr = np.clip(np.asarray(av, dtype=float), 0.0, 10.0)
    numax_arr = np.asarray(numax, dtype=float)

    # Iterative extinction in G using Salsi+21 Eq. (11) (corrected Paper II coefficients)
    ak = 0.089 * av_arr
    ks0 = ks - ak
    # First-pass (G-Ks)0
    gk0 = (g - 0.85 * av_arr) - ks0
    for _ in range(3):
        c = np.clip(gk0, -0.2, 5.0)
        # Salsi+21 Eq. (11): A_G = A_V * (a1 + a2 c + a3 c^2 + a4 c^3 + a5 A_V + a6 A_V^2 + a7 c A_V)
        # Note a5 = -0.030029634, a6 = 0.000607315, a7 = 0.002... (Danielski+18)
        ag_ratio = (
            0.935556283
            - 0.090722012 * c
            + 0.014422056 * c**2
            - 0.002659072 * c**3
            - 0.030029634 * av_arr
            + 0.000607315 * av_arr**2
            + 0.002704 * c * av_arr
        )
        ag = av_arr * np.clip(ag_ratio, 0.4, 1.1)
        g0 = g - ag
        gk0 = g0 - ks0

    # Salsi+21 Table 4 (2MASS Ks relations):
    # F5/K7-II/III giants (1.12% RMS): F_G0 = -0.1289 (G-Ks)0 + 3.9398
    # F5/K7-IV/V dwarfs/subgiants (2.27% RMS): F_G0 = -0.1472 (G-Ks)0 + 3.9669
    is_dwarf = numax_arr >= 350.0
    fg0 = np.where(is_dwarf, -0.1472 * gk0 + 3.9669, -0.1289 * gk0 + 3.9398)
    log10_theta_mas = 2.0 * (4.2196 - 0.1 * g0 - fg0)
    theta_mas = 10.0 ** log10_theta_mas
    r_sbcr = 107.516078 * theta_mas / plx
    return r_sbcr, gk0, g0, ks0


def compute_r_kb95(numax, dnu, teff):
    return (numax / NUMAX_SUN) * (dnu / DNU_SUN) ** (-2.0) * (teff / TEFF_SUN) ** 0.5


def gaia_tap_by_source_id(source_ids, chunk_size=5000):
    """Join a list of Gaia DR3 source_ids against gaiadr3.gaia_source via ESA TAP."""
    sids = np.unique(np.asarray(source_ids, dtype=np.int64))
    sids = sids[sids > 0]
    dfs = []
    for i in range(0, len(sids), chunk_size):
        chunk = sids[i : i + chunk_size]
        t = Table({"source_id": chunk})
        buf = io.BytesIO()
        t.write(buf, format="votable")
        adql = """
        SELECT g.source_id, g.ra AS gaia_ra, g.dec AS gaia_dec,
               g.parallax, g.parallax_error,
               g.phot_g_mean_mag, g.phot_bp_mean_mag, g.phot_rp_mean_mag,
               g.ruwe, g.nu_eff_used_in_astrometry, g.pseudocolour,
               g.ecl_lat, g.astrometric_params_solved,
               g.ag_gspphot, g.ebpminrp_gspphot
        FROM tap_upload.u AS u
        JOIN gaiadr3.gaia_source AS g ON u.source_id = g.source_id
        """
        for attempt in range(3):
            try:
                r = requests.post(
                    "https://gea.esac.esa.int/tap-server/tap/sync",
                    data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                          "UPLOAD": "u,param:u_vot", "QUERY": adql},
                    files={"u_vot": ("u.xml", buf.getvalue(), "application/x-votable+xml")},
                    timeout=90,
                )
                if r.status_code == 200 and len(r.text) > 50:
                    dfs.append(pd.read_csv(io.StringIO(r.text)))
                    print(f"    Gaia source_id chunk {i}-{i+len(chunk)}: {len(dfs[-1])} matched")
                    break
                else:
                    print(f"    Retry {attempt+1} status={r.status_code}")
            except Exception as e:
                print(f"    Retry {attempt+1} err={e}")
                time.sleep(3)
    return pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()


def gaia_tap_cone(df_in, id_col, ra_col, dec_col, radius_arcsec=2.0, chunk_size=1500):
    """Cone-search cross-match against gaiadr3.gaia_source via ESA TAP, keeping nearest match."""
    rad_deg = radius_arcsec / 3600.0
    sub = df_in[[id_col, ra_col, dec_col]].dropna().drop_duplicates(subset=[id_col]).reset_index(drop=True)
    dfs = []
    for i in range(0, len(sub), chunk_size):
        chunk = sub.iloc[i : i + chunk_size]
        t = Table({
            "uid": chunk[id_col].values,
            "ura": chunk[ra_col].values.astype(float),
            "udec": chunk[dec_col].values.astype(float),
        })
        buf = io.BytesIO()
        t.write(buf, format="votable")
        adql = f"""
        SELECT u.uid,
               DISTANCE(POINT('ICRS', u.ura, u.udec), POINT('ICRS', g.ra, g.dec))*3600.0 AS sep_arcsec,
               g.source_id, g.ra AS gaia_ra, g.dec AS gaia_dec,
               g.parallax, g.parallax_error,
               g.phot_g_mean_mag, g.phot_bp_mean_mag, g.phot_rp_mean_mag,
               g.ruwe, g.nu_eff_used_in_astrometry, g.pseudocolour,
               g.ecl_lat, g.astrometric_params_solved,
               g.ag_gspphot, g.ebpminrp_gspphot
        FROM tap_upload.u AS u
        JOIN gaiadr3.gaia_source AS g
          ON 1 = CONTAINS(POINT('ICRS', u.ura, u.udec), CIRCLE('ICRS', g.ra, g.dec, {rad_deg:.7f}))
        """
        for attempt in range(3):
            try:
                r = requests.post(
                    "https://gea.esac.esa.int/tap-server/tap/sync",
                    data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                          "UPLOAD": "u,param:u_vot", "QUERY": adql},
                    files={"u_vot": ("u.xml", buf.getvalue(), "application/x-votable+xml")},
                    timeout=90,
                )
                if r.status_code == 200 and len(r.text) > 50:
                    cdf = pd.read_csv(io.StringIO(r.text))
                    dfs.append(cdf)
                    print(f"    Gaia cone chunk {i}-{i+len(chunk)}: {len(cdf)} rows")
                    break
                else:
                    print(f"    Retry {attempt+1} status={r.status_code}")
            except Exception as e:
                print(f"    Retry {attempt+1} err={e}")
                time.sleep(3)
    if not dfs:
        return pd.DataFrame()
    out = pd.concat(dfs, ignore_index=True)
    out = out.sort_values("sep_arcsec").drop_duplicates(subset=["uid"], keep="first")
    out = out.rename(columns={"uid": id_col})
    return out


def gaia_tap_2mass_by_source_id(source_ids, chunk_size=2000):
    """Fast indexed join from Gaia DR3 source_id to 2MASS J, H, Ks on ESA Gaia TAP."""
    sids = np.unique(np.asarray(source_ids, dtype=np.int64))
    sids = sids[sids > 0]
    dfs = []
    for i in range(0, len(sids), chunk_size):
        chunk = sids[i : i + chunk_size]
        t = Table({"source_id": chunk})
        buf = io.BytesIO()
        t.write(buf, format="votable")
        adql = """
        SELECT u.source_id, tm.j_m AS Jmag, tm.h_m AS Hmag,
               tm.ks_m AS Ksmag_2mass, tm.ks_msigcom AS e_Ksmag_2mass, tm.ph_qual AS Qflg
        FROM tap_upload.u AS u
        JOIN gaiadr3.tmass_psc_xsc_best_neighbour AS x ON u.source_id = x.source_id
        JOIN gaiadr3.tmass_psc_xsc_join AS j ON x.clean_tmass_psc_xsc_oid = j.clean_tmass_psc_xsc_oid
        JOIN gaiadr1.tmass_original_valid AS tm ON j.original_psc_source_id = tm.designation
        """
        for attempt in range(3):
            try:
                r = requests.post(
                    "https://gea.esac.esa.int/tap-server/tap/sync",
                    data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                          "UPLOAD": "u,param:u_vot", "QUERY": adql},
                    files={"u_vot": ("u.xml", buf.getvalue(), "application/x-votable+xml")},
                    timeout=60,
                )
                if r.status_code == 200 and len(r.text) > 30:
                    cdf = pd.read_csv(io.StringIO(r.text))
                    cdf = cdf.rename(columns={
                        "jmag": "Jmag", "hmag": "Hmag",
                        "ksmag_2mass": "Ksmag_2mass", "e_ksmag_2mass": "e_Ksmag_2mass", "qflg": "Qflg"
                    })
                    dfs.append(cdf)
                    print(f"    Gaia->2MASS chunk {i}-{i+len(chunk)}: {len(dfs[-1])} matched", flush=True)
                    break
            except Exception as e:
                print(f"    Gaia->2MASS retry {attempt+1}: {e}", flush=True)
                time.sleep(2)
    if not dfs:
        return pd.DataFrame(columns=["source_id", "Jmag", "Hmag", "Ksmag_2mass", "e_Ksmag_2mass", "Qflg"])
    return pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["source_id"], keep="first")


def vizier_2mass_cone(df_in, id_col, ra_col, dec_col, radius_arcsec=2.5, chunk_size=60):
    """Small-chunk batch 2MASS cross-match via vizier.cfa.harvard.edu (with retry)."""
    v = Vizier(columns=["RAJ2000", "DEJ2000", "Jmag", "Hmag", "Kmag", "e_Kmag", "Qflg"], row_limit=1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"
    sub = df_in[[id_col, ra_col, dec_col]].dropna().drop_duplicates(subset=[id_col]).reset_index(drop=True)
    rows = []
    for i in range(0, len(sub), chunk_size):
        chunk = sub.iloc[i : i + chunk_size].reset_index(drop=True)
        coords = SkyCoord(chunk[ra_col].values * u.deg, chunk[dec_col].values * u.deg)
        for attempt in range(3):
            try:
                res = v.query_region(coords, radius=radius_arcsec * u.arcsec, catalog="II/246/out")
                if len(res) > 0:
                    t = res[0].to_pandas()
                    t[id_col] = chunk[id_col].values[t["_q"].astype(int).values - 1]
                    rows.append(t[[id_col, "Jmag", "Hmag", "Kmag", "e_Kmag", "Qflg"]])
                break
            except Exception as e:
                print(f"    2MASS chunk {i} retry {attempt+1}: {e}", flush=True)
                time.sleep(2)
    if not rows:
        return pd.DataFrame(columns=[id_col, "Jmag", "Hmag", "Ksmag_2mass", "e_Ksmag_2mass", "Qflg"])
    out = pd.concat(rows, ignore_index=True).drop_duplicates(subset=[id_col], keep="first")
    return out.rename(columns={"Kmag": "Ksmag_2mass", "e_Kmag": "e_Ksmag_2mass"})


_BERGER20_CACHE = None


def fetch_berger20_av():
    """Fast TSV download of Berger+20 (J/AJ/159/280/table2) KIC & Avmag (~3s vs 180s XML)."""
    global _BERGER20_CACHE
    if _BERGER20_CACHE is not None:
        return _BERGER20_CACHE
    print("  Fetching Berger+20 Avmag via fast VizieR CfA TSV...", flush=True)
    url = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
    params = {
        "-source": "J/AJ/159/280/table2",
        "-out": "KIC,Avmag,Dist",
        "-out.max": "unlimited",
    }
    r = requests.get(url, params=params, timeout=60)
    r.raise_for_status()
    lines = [ln for ln in r.text.splitlines() if ln and not ln.startswith("#")]
    # Skip header (0), units (1), dashed separator (2)
    df_b = pd.read_csv(io.StringIO("\n".join([lines[0]] + lines[3:])), sep="\t")
    df_b["KIC"] = pd.to_numeric(df_b["KIC"], errors="coerce")
    df_b["Avmag"] = pd.to_numeric(df_b["Avmag"], errors="coerce")
    df_b["Dist"] = pd.to_numeric(df_b["Dist"], errors="coerce")
    df_b = df_b.dropna(subset=["KIC"]).drop_duplicates(subset=["KIC"])
    df_b["KIC"] = df_b["KIC"].astype(int)
    _BERGER20_CACHE = df_b
    print(f"    Berger+20 loaded: {len(df_b)} stars", flush=True)
    return df_b


def build_apokasc3():
    path = os.path.join(DATA_DIR, "kepler_apokasc3.csv")
    if os.path.exists(path):
        print(f"[CACHE] {path} already exists", flush=True)
        return pd.read_csv(path)

    print("[1/6] Fetching APOKASC-3 (J/ApJS/276/69) + Berger+20 Av + Gaia DR3...", flush=True)
    v = Vizier(columns=["*"], row_limit=-1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"

    t4 = v.get_catalogs("J/ApJS/276/69/table4")[0].to_pandas()
    t5 = v.get_catalogs("J/ApJS/276/69/table5")[0].to_pandas()
    t1 = v.get_catalogs("J/ApJS/276/69/table1")[0].to_pandas()
    t9 = v.get_catalogs("J/ApJS/276/69/table9")[0].to_pandas()

    # Select clean non-overlapping columns from table5 and table9
    t5_cols = [
        "KIC", "plx", "e_plx", "Ksmag", "e_Ksmag",
        "RG17", "e_RG17", "RGGH", "e_RGGH",
        "fDNuSH", "e_fDNuSH", "fNumaxSH",
        "fDNuMo", "e_fDNuMo", "fNumaxMo",
        "fDNuWh", "fNumaxWh",
        "Teff17", "e_Teff17", "[Fe/H]17", "e_[Fe/H]17", "[a/Fe]17", "e_[a/Fe]17",
    ]
    t9_cols = ["KIC", "Nmax-SYD", "DNu-SYD", "Nmax-COR", "DNu-COR", "Nmax-MED", "DNu-MED"]
    t1_cols = ["KIC", "EB", "SEISB", "BadTS", "ROT"]

    df = t4.merge(t5[t5_cols], on="KIC", how="left")
    df = df.merge(t9[t9_cols], on="KIC", how="left")
    df = df.merge(t1[t1_cols], on="KIC", how="left")

    b20 = fetch_berger20_av()
    df = df.merge(b20.rename(columns={"Avmag": "Av_B20", "Dist": "Dist_B20"}), on="KIC", how="left")

    # Join Gaia DR3 via source_id
    df["GaiaDR3_int"] = pd.to_numeric(df["GaiaDR3"], errors="coerce").fillna(-1).astype(np.int64)
    print(f"  Querying Gaia DR3 TAP for {int((df['GaiaDR3_int']>0).sum())} APOKASC-3 stars...")
    g = gaia_tap_by_source_id(df["GaiaDR3_int"].values, chunk_size=5000)
    df = df.merge(g, left_on="GaiaDR3_int", right_on="source_id", how="left")

    # Lindegren+21 parallax zero-point
    df["zp_L21"] = lindegren21_zp_mas(
        df["phot_g_mean_mag"], df["nu_eff_used_in_astrometry"],
        df["pseudocolour"], df["ecl_lat"], df["astrometric_params_solved"]
    )
    df["plx_corr"] = df["parallax"] - df["zp_L21"]
    df["plx_snr"] = df["plx_corr"] / df["parallax_error"]

    # Extinction: prefer Berger+20 Av, fallback to Gaia ag_gspphot / 0.80
    df["Av"] = df["Av_B20"].fillna(df["ag_gspphot"] / 0.80)

    # Geometric radii
    r_sbcr, gk0, g0, ks0 = compute_r_sbcr(
        df["phot_g_mean_mag"], df["Ksmag"], df["plx_corr"], df["Av"], df["Numax"]
    )
    df["R_SBCR"] = r_sbcr
    df["GK0"] = gk0
    df["R_IRFM"] = np.where(df["RGGH"] > 0, 1.0 / df["RGGH"], np.nan)
    df["R_MIST"] = np.where(df["RG17"] > 0, 1.0 / df["RG17"], np.nan)
    df["R_KB95"] = compute_r_kb95(df["Numax"], df["DNu"], df["Teff"])

    # Clean standardized column aliases
    df["survey"] = "Kepler_APOKASC3"
    df["ra"] = df["_RA"]
    df["dec"] = df["_DE"]
    df["numax"] = df["Numax"]
    df["e_numax"] = df["e_Numax"]
    df["dnu"] = df["DNu"]
    df["e_dnu"] = df["e_DNu"]
    df["teff"] = df["Teff"]
    df["e_teff"] = df["e_Teff"]
    df["feh"] = df["[Fe/H]"]
    df["e_feh"] = df["e_[Fe/H]"]
    df["afe"] = df["[a/Fe]"]
    df["e_afe"] = df["e_[a/Fe]"]

    df.to_csv(path, index=False)
    print(f"  Saved {path}: {len(df)} rows (valid R_SBCR & R_KB95: {int((df['R_SBCR'].notna() & df['R_KB95'].notna()).sum())})")
    return df


def build_kepler_dwarfs():
    path = os.path.join(DATA_DIR, "kepler_dwarfs.csv")
    if os.path.exists(path):
        print(f"[CACHE] {path} already exists")
        return pd.read_csv(path)

    print("[2/6] Fetching Kepler Dwarfs & Subgiants (Serenelli+17 + LEGACY) + Gaia DR3 + 2MASS...")
    v = Vizier(columns=["*"], row_limit=-1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"

    # Serenelli+17 APOKASC dwarfs/subgiants (table3 seismic + table5 APOGEE scale)
    s3 = v.get_catalogs("J/ApJS/233/23/table3")[0].to_pandas()
    s5 = v.get_catalogs("J/ApJS/233/23/table5")[0].to_pandas()
    s_df = s3[["KIC", "numax", "e_numax", "Dnu", "e_Dnu", "_RA", "_DE"]].merge(
        s5[["KIC", "Teff", "[M/H]"]], on="KIC", how="inner"
    )
    s_df = s_df.rename(columns={"Dnu": "dnu", "e_Dnu": "e_dnu", "Teff": "teff", "[M/H]": "feh", "_RA": "ra", "_DE": "dec"})
    s_df["e_teff"] = 80.0
    s_df["e_feh"] = 0.08
    s_df["source_cat"] = "Serenelli17"

    # LEGACY dwarfs (Silva Aguirre+17 J/ApJ/835/173/table3 + Lund+17 coordinates)
    leg = v.get_catalogs("J/ApJ/835/173/table3")[0].to_pandas()
    l1 = v.get_catalogs("J/ApJ/835/172/table1")[0].to_pandas()[["KIC", "_RA", "_DE"]].drop_duplicates("KIC")
    leg["KIC"] = pd.to_numeric(leg["KIC"], errors="coerce")
    l1["KIC"] = pd.to_numeric(l1["KIC"], errors="coerce")
    leg = leg.dropna(subset=["KIC"]).drop(columns=[c for c in ["_RA", "_DE"] if c in leg.columns]).copy()
    leg["KIC"] = leg["KIC"].astype(int)
    l1 = l1.dropna(subset=["KIC"]).copy()
    l1["KIC"] = l1["KIC"].astype(int)
    leg = leg.merge(l1, on="KIC", how="left")
    leg_df = pd.DataFrame({
        "KIC": leg["KIC"],
        "numax": leg["numax"],
        "e_numax": 0.5 * (leg["E_numax"].abs() + leg["e_numax"].abs()),
        "dnu": leg["<dnu>"],
        "e_dnu": 0.5 * (leg["E_<dnu>"].abs() + leg["e_<dnu>"].abs()),
        "teff": leg["Teff"],
        "e_teff": leg["e_Teff"],
        "feh": leg["[Fe/H]"],
        "e_feh": leg["e_[Fe/H]"],
        "ra": leg["_RA"],
        "dec": leg["_DE"],
        "source_cat": "LEGACY17",
    })

    # Combine, preferring LEGACY (higher precision) when overlapping
    s_df["KIC"] = pd.to_numeric(s_df["KIC"], errors="coerce").astype(int)
    df = pd.concat([leg_df, s_df], ignore_index=True).drop_duplicates(subset=["KIC"], keep="first").reset_index(drop=True)

    # Fast Berger+20 Avmag + Ksmag via TSV (covers ~100% of Kepler stars in 3s)
    b20 = fetch_berger20_av()
    df = df.merge(b20[["KIC", "Avmag"]], on="KIC", how="left")
    print("  Fetching Berger+20 table1 Ksmag via fast VizieR CfA TSV...", flush=True)
    r_b1 = requests.get(
        "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv",
        params={"-source": "J/AJ/159/280/table1", "-out": "KIC,Ksmag,e_Ksmag", "-out.max": "unlimited"},
        timeout=60,
    )
    r_b1.raise_for_status()
    b1_lines = [ln for ln in r_b1.text.splitlines() if ln and not ln.startswith("#")]
    b1 = pd.read_csv(io.StringIO("\n".join([b1_lines[0]] + b1_lines[3:])), sep="\t")
    b1["KIC"] = pd.to_numeric(b1["KIC"], errors="coerce")
    b1["Ksmag"] = pd.to_numeric(b1["Ksmag"], errors="coerce")
    b1["e_Ksmag"] = pd.to_numeric(b1["e_Ksmag"], errors="coerce")
    b1 = b1.dropna(subset=["KIC"]).drop_duplicates("KIC")
    b1["KIC"] = b1["KIC"].astype(int)
    df = df.merge(b1[["KIC", "Ksmag", "e_Ksmag"]], on="KIC", how="left")

    # Gaia DR3 cone search
    print(f"  Querying Gaia DR3 TAP for {len(df)} Kepler dwarfs/subgiants...", flush=True)
    g = gaia_tap_cone(df, "KIC", "ra", "dec", radius_arcsec=2.5, chunk_size=600)
    df = df.merge(g, on="KIC", how="left")

    # Fallback 2MASS Ks for any still-missing Kepler dwarfs
    miss = df["Ksmag"].isna() & df["source_id"].notna()
    if miss.sum() > 0:
        tm = gaia_tap_2mass_by_source_id(df.loc[miss, "source_id"].values)
        df = df.merge(tm[["source_id", "Ksmag_2mass", "e_Ksmag_2mass"]], on="source_id", how="left")
        df["Ksmag"] = df["Ksmag"].fillna(df["Ksmag_2mass"])
        df["e_Ksmag"] = df["e_Ksmag"].fillna(df["e_Ksmag_2mass"])

    df["zp_L21"] = lindegren21_zp_mas(
        df["phot_g_mean_mag"], df["nu_eff_used_in_astrometry"],
        df["pseudocolour"], df["ecl_lat"], df["astrometric_params_solved"]
    )
    df["plx_corr"] = df["parallax"] - df["zp_L21"]
    df["plx_snr"] = df["plx_corr"] / df["parallax_error"]
    df["Av"] = df["Avmag"].fillna(df["ag_gspphot"] / 0.80).fillna(0.0)

    r_sbcr, gk0, g0, ks0 = compute_r_sbcr(
        df["phot_g_mean_mag"], df["Ksmag"], df["plx_corr"], df["Av"], df["numax"]
    )
    df["R_SBCR"] = r_sbcr
    df["GK0"] = gk0
    df["R_KB95"] = compute_r_kb95(df["numax"], df["dnu"], df["teff"])
    df["EvolSt"] = np.where(df["numax"] >= 1000.0, "Dwarf", "Subgiant")
    df["survey"] = "Kepler_DwarfSubgiant"
    df["afe"] = np.nan

    df.to_csv(path, index=False)
    print(f"  Saved {path}: {len(df)} rows (valid R_SBCR & R_KB95: {int((df['R_SBCR'].notna() & df['R_KB95'].notna()).sum())})")
    return df


def build_k2_galah():
    path = os.path.join(DATA_DIR, "k2_galah.csv")
    if os.path.exists(path):
        print(f"[CACHE] {path} already exists")
        return pd.read_csv(path)

    print("[3/6] Fetching K2 GAP DR3 + GALAH (J/ApJ/926/191) + Gaia DR3 + 2MASS...")
    v = Vizier(columns=["*"], row_limit=-1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"

    t2 = v.get_catalogs("J/ApJ/926/191/table2")[0].to_pandas()
    t8 = v.get_catalogs("J/ApJ/926/191/table8")[0].to_pandas()
    t6 = v.get_catalogs("J/ApJ/926/191/table6")[0].to_pandas()[["EPIC", "EV"]].drop_duplicates("EPIC")

    # Join GALAH spectroscopy (table8) with K2 asteroseismology (table2, UNCORRECTED dnu-u!)
    df = t8.merge(
        t2[["EPIC", "numax-c", "e_numax-c", "Nnumax", "dnu-u", "e_dnu-c", "Ndnu", "XSharma"]],
        on="EPIC", how="inner"
    ).merge(t6, on="EPIC", how="left")

    df = df.rename(columns={
        "_RA": "ra", "_DE": "dec",
        "numax-c": "numax", "e_numax-c": "e_numax",
        "dnu-u": "dnu", "e_dnu-c": "e_dnu",
        "Teff": "teff", "e_Teff": "e_teff",
        "FeH": "feh", "e_FeH": "e_feh",
        "MgFe": "afe", "e_MgFe": "e_afe",
    })
    df = df.drop_duplicates(subset=["EPIC"]).reset_index(drop=True)

    print(f"  Querying Gaia DR3 TAP for {len(df)} K2+GALAH stars...")
    g = gaia_tap_cone(df, "EPIC", "ra", "dec", radius_arcsec=2.5, chunk_size=1500)
    df = df.merge(g, on="EPIC", how="left")

    print(f"  Querying Gaia->2MASS for {int(df['source_id'].notna().sum())} K2+GALAH stars...", flush=True)
    tm = gaia_tap_2mass_by_source_id(df["source_id"].dropna().values)
    df = df.merge(tm, on="source_id", how="left")
    miss_k2 = df["Ksmag_2mass"].isna() & df["ra"].notna()
    if miss_k2.sum() > 0:
        print(f"  Fallback VizieR 2MASS for {int(miss_k2.sum())} remaining K2+GALAH stars...", flush=True)
        tm2 = vizier_2mass_cone(df.loc[miss_k2], "EPIC", "ra", "dec", radius_arcsec=2.5, chunk_size=40)
        df = df.merge(tm2[["EPIC", "Ksmag_2mass", "e_Ksmag_2mass"]].rename(columns={"Ksmag_2mass": "Ks_fb", "e_Ksmag_2mass": "eKs_fb"}), on="EPIC", how="left")
        df["Ksmag_2mass"] = df["Ksmag_2mass"].fillna(df["Ks_fb"])
        df["e_Ksmag_2mass"] = df["e_Ksmag_2mass"].fillna(df["eKs_fb"])

    df["zp_L21"] = lindegren21_zp_mas(
        df["phot_g_mean_mag"], df["nu_eff_used_in_astrometry"],
        df["pseudocolour"], df["ecl_lat"], df["astrometric_params_solved"]
    )
    df["plx_corr"] = df["parallax"] - df["zp_L21"]
    df["plx_snr"] = df["plx_corr"] / df["parallax_error"]
    # Gaia GSP-Phot A_G -> A_V (approx A_V = A_G / 0.80; if missing, leave NaN or compute from high-|b|)
    df["Av"] = df["ag_gspphot"] / 0.80

    r_sbcr, gk0, g0, ks0 = compute_r_sbcr(
        df["phot_g_mean_mag"], df["Ksmag_2mass"], df["plx_corr"], df["Av"].fillna(0.05), df["numax"]
    )
    df["R_SBCR"] = r_sbcr
    df["GK0"] = gk0
    df["R_KB95"] = compute_r_kb95(df["numax"], df["dnu"], df["teff"])
    df["survey"] = "K2_GALAH"

    df.to_csv(path, index=False)
    print(f"  Saved {path}: {len(df)} rows (valid R_SBCR & R_KB95: {int((df['R_SBCR'].notna() & df['R_KB95'].notna()).sum())})")
    return df


def build_tess_scvz():
    path = os.path.join(DATA_DIR, "tess_scvz.csv")
    if os.path.exists(path):
        print(f"[CACHE] {path} already exists")
        return pd.read_csv(path)

    print("[4/6] Fetching TESS SCVZ (Mackereth+21 J/MNRAS/502/1947) + Gaia DR3...")
    v = Vizier(columns=["*"], row_limit=-1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"
    m21 = v.get_catalogs("J/MNRAS/502/1947/tabled1")[0].to_pandas()

    # Keep stars with valid numaxmean, dnumean, TeffSM, [Fe/H]SM, Ksmag
    mask = (
        m21["numaxmean"].notna() & (m21["numaxmean"] > 0)
        & m21["dnumean"].notna() & (m21["dnumean"] > 0)
        & m21["TeffSM"].notna() & (m21["TeffSM"] > 3000)
        & m21["[Fe/H]SM"].notna()
        & m21["Ksmag"].notna()
    )
    df = m21.loc[mask].drop_duplicates(subset=["TIC"]).reset_index(drop=True)
    df = df.rename(columns={
        "RA_ICRS": "ra", "DE_ICRS": "dec",
        "numaxmean": "numax", "dnumean": "dnu",
        "TeffSM": "teff", "[Fe/H]SM": "feh",
    })
    print(f"  Filtered TESS SCVZ with SkyMapper spectroscopy: {len(df)} stars; querying Gaia DR3 TAP...")
    g = gaia_tap_cone(df, "TIC", "ra", "dec", radius_arcsec=2.5, chunk_size=1500)
    df = df.merge(g, on="TIC", how="left")

    df["zp_L21"] = lindegren21_zp_mas(
        df["phot_g_mean_mag"], df["nu_eff_used_in_astrometry"],
        df["pseudocolour"], df["ecl_lat"], df["astrometric_params_solved"]
    )
    df["plx_corr"] = df["parallax"] - df["zp_L21"]
    df["plx_snr"] = df["plx_corr"] / df["parallax_error"]
    df["Av"] = df["ag_gspphot"] / 0.80

    r_sbcr, gk0, g0, ks0 = compute_r_sbcr(
        df["phot_g_mean_mag"], df["Ksmag"], df["plx_corr"], df["Av"].fillna(0.10), df["numax"]
    )
    df["R_SBCR"] = r_sbcr
    df["GK0"] = gk0
    df["R_KB95"] = compute_r_kb95(df["numax"], df["dnu"], df["teff"])
    df["survey"] = "TESS_SCVZ"

    df.to_csv(path, index=False)
    print(f"  Saved {path}: {len(df)} rows (valid R_SBCR & R_KB95: {int((df['R_SBCR'].notna() & df['R_KB95'].notna()).sum())})")
    return df


def build_eb_dynamical():
    """
    Gold-standard 100% distance-independent & Teff-independent dynamical double-lined
    eclipsing binaries with asteroseismology:
      - Compiled from Hedlund+26 (arXiv:2609.17737, Table 6) synthesizing:
        Gaulme+16 (J/ApJ/832/121), Themessl+18, Brogaard+18, Benbakoura+21,
        Brogaard+22, Thomsen+22, Thomsen+25, Hedlund+26.
      - Cross-checked directly against VizieR Gaulme+16 Keplerian orbital elements!
    """
    path = os.path.join(DATA_DIR, "eb_dynamical.csv")
    print("[5/6] Building Dynamical Eclipsing Binary benchmark sample (with Gaulme+16 VizieR Keplerian verification)...")

    # Direct published benchmark values (Hedlund+26 compilation Table 6, 15 stars with full M, R, numax, Dnu, Teff, [Fe/H])
    # Note: KIC 7955301 is a hierarchical triple non-eclipsing system (flagged outlier in literature); we include flag `clean_eb`
    rows = [
        # KIC, M_eb, e_M, R_eb, e_R, numax, e_numax, dnu, e_dnu, teff, e_teff, feh, e_feh, evol, ref, clean_eb
        (4054905, 0.954, 0.009,  8.36, 0.03,  48.40, 0.60,  5.370, 0.030, 4850,  70, -0.35, 0.08, "RGB",    "Brogaard+22",   1),
        (4663623, 1.410, 0.080,  9.80, 0.20,  54.09, 0.24,  5.210, 0.020, 4812,  92,  0.16, 0.04, "RC",     "Gaulme+16/B21", 1),
        (5640750, 1.160, 0.010, 13.12, 0.09,  24.10, 0.20,  2.969, 0.006, 4525,  75, -0.29, 0.09, "RGB",    "Themessl+18",   1),
        (5786154, 1.060, 0.060, 11.40, 0.20,  29.75, 0.16,  3.523, 0.014, 4747, 100, -0.06, 0.06, "RGB/RC", "Gaulme+16",     1),
        (7037405, 1.250, 0.040, 14.10, 0.20,  21.75, 0.14,  2.792, 0.012, 4516,  36, -0.13, 0.06, "RGB",    "Gaulme+16/B18", 1),
        (7377422, 1.050, 0.080,  9.50, 0.20,  40.10, 2.10,  4.643, 0.052, 4938, 110, -0.33, 0.06, "RGB/RC", "Gaulme+16",     1),
        (7955301, 1.300, 0.030,  5.22, 0.22, 124.90, 0.40, 10.490, 0.020, 4720, 105, -0.01, 0.12, "RGB",    "Gaulme+22_trip",0),
        (8129189, 1.413, 0.037,  4.296,0.061,256.00, 3.70, 17.900, 0.050, 5168, 120, -0.24, 0.12, "RGB",    "Hedlund+26",    1),
        (8410637, 1.560, 0.030, 10.74, 0.11,  46.00, 0.19,  4.641, 0.017, 4699,  91,  0.02, 0.08, "RGB",    "Frandsen+13/T18",1),
        (8430105, 1.254, 0.014,  7.475,0.031, 76.78, 0.81,  7.123, 0.035, 4990,  80, -0.41, 0.10, "RGB",    "Thomsen+22",    1),
        (9153621, 1.100, 0.200, 10.40, 0.60,  38.20, 0.30,  4.280, 0.010, 4760, 190, -0.35, 0.21, "RGB/RC", "Benbakoura+21", 1),
        (9246715, 2.149, 0.007,  8.30, 0.04, 106.40, 0.80,  8.310, 0.020, 5030,  45,  0.03, 0.02, "RC2",    "Rawls+16/G16",  1),
        (9540226, 1.330, 0.050, 12.80, 0.10,  27.07, 0.15,  3.216, 0.013, 4692,  65, -0.31, 0.09, "RGB",    "Gaulme+16/T18", 1),
        (9970396, 1.140, 0.030,  8.00, 0.20,  63.70, 0.16,  6.320, 0.010, 4916,  68, -0.18, 0.07, "RGB",    "Gaulme+16",     1),
        (10001167,0.9337,0.0077,13.03, 0.15,  19.78, 0.16,  2.714, 0.017, 4625,  60, -0.46, 0.13, "RGB",    "Thomsen+25",    1),
        (10920813,1.383, 0.022,  5.914,0.043,130.00, 2.30, 10.790, 0.060, 4864,  60, -0.23, 0.15, "RGB/RC", "Hedlund+26",    1),
    ]
    cols = ["KIC", "M_EB", "e_M_EB", "R_EB", "e_R_EB", "numax", "e_numax", "dnu", "e_dnu",
            "teff", "e_teff", "feh", "e_feh", "EvolSt", "ref", "clean_eb"]
    df = pd.DataFrame(rows, columns=cols)

    # Independent Keplerian orbital verification from VizieR Gaulme+16 J/ApJ/832/121/table2
    v = Vizier(columns=["*"], row_limit=-1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"
    t2 = v.get_catalogs("J/ApJ/832/121/table2")[0].to_pandas()
    # Exact Keplerian SB2 dynamical mass & radius:
    # a [R_sun] = ((K1 + K2) [km/s] * P [s] * sqrt(1 - e^2)) / (2 * pi * sin(i) * R_sun_km)
    # R1 = a * ((R1+R2)/a) / (1 + R2/R1)
    R_SUN_KM = 695700.0
    t2_valid = t2[t2["K1"].notna() & t2["K2"].notna()].copy()
    p_sec = t2_valid["Per"] * 86400.0
    sin_i = np.sin(np.deg2rad(t2_valid["i"]))
    sq_e = np.sqrt(1.0 - t2_valid["e"] ** 2)
    a_rsun = ((t2_valid["K1"] + t2_valid["K2"]) * p_sec * sq_e) / (2.0 * np.pi * sin_i * R_SUN_KM)
    r1_kep = a_rsun * (t2_valid["Ratio"] / 100.0) / (1.0 + t2_valid["R2/R1"] / 100.0)
    t2_valid["R_EB_keplerian_G16"] = r1_kep
    df = df.merge(t2_valid[["KIC", "R_EB_keplerian_G16"]], on="KIC", how="left")

    df["R_KB95"] = compute_r_kb95(df["numax"], df["dnu"], df["teff"])
    df["M_KB95"] = (df["numax"] / NUMAX_SUN) ** 3 * (df["dnu"] / DNU_SUN) ** (-4) * (df["teff"] / TEFF_SUN) ** 1.5
    df["f_dnu_dyn"] = (df["dnu"] / DNU_SUN) / np.sqrt(df["M_EB"] / df["R_EB"] ** 3)
    df["f_numax_dyn"] = (df["numax"] / NUMAX_SUN) / ((df["M_EB"] / df["R_EB"] ** 2) * (df["teff"] / TEFF_SUN) ** (-0.5))
    df["survey"] = "Dynamical_EB"

    df.to_csv(path, index=False)
    # Verify Keplerian match
    chk = df.dropna(subset=["R_EB_keplerian_G16"])
    max_diff = np.max(np.abs(chk["R_EB"] - chk["R_EB_keplerian_G16"]) / chk["R_EB"])
    print(f"  Saved {path}: {len(df)} EBs ({int(df['clean_eb'].sum())} clean); Gaulme+16 Keplerian check max rel diff = {100*max_diff:.2f}%")
    return df


def build_m4_cluster():
    path = os.path.join(DATA_DIR, "m4_cluster.csv")
    if os.path.exists(path):
        print(f"[CACHE] {path} already exists")
        return pd.read_csv(path)

    print("[6/6] Fetching Globular Cluster M4 (Howell+22 J/MNRAS/515/3184, [Fe/H]=-1.16)...")
    v = Vizier(columns=["*"], row_limit=-1)
    v.VIZIER_SERVER = "vizier.cfa.harvard.edu"
    m4 = v.get_catalogs("J/MNRAS/515/3184/table2")[0].to_pandas()
    df = pd.DataFrame({
        "ID": m4["ID"],
        "numax": m4["Numax"],
        "e_numax": m4["e_Numax"],
        "dnu": m4["DNu"],
        "e_dnu": m4["e_DNu"],
        "teff": m4["Teff"],
        "e_teff": m4["e_Teff"],
        "feh": -1.16,  # Homogeneous cluster metallicity (Howell+22 / Marino+08)
        "R_cluster": m4["R*"],
        "e_R_cluster": m4["e_R*"],
        "L_cluster": m4["L*"],
        "ra": m4["_RA"],
        "dec": m4["_DE"],
    })
    df["R_KB95"] = compute_r_kb95(df["numax"], df["dnu"], df["teff"])
    df["survey"] = "M4_Cluster"
    df.to_csv(path, index=False)
    print(f"  Saved {path}: {len(df)} rows (valid R_cluster & R_KB95: {int((df['R_cluster'].notna() & df['R_KB95'].notna()).sum())})")
    return df


if __name__ == "__main__":
    build_apokasc3()
    build_kepler_dwarfs()
    build_k2_galah()
    build_tess_scvz()
    build_eb_dynamical()
    build_m4_cluster()
    print("\nALL 6 REAL PUBLIC DATASETS BUILT SUCCESSFULLY!")
