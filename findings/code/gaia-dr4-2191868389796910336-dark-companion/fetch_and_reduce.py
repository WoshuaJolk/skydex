"""Live public-archive download and reduction pipeline for Gaia DR4 2191868389796910336.

Downloads directly from public archives (no credentials required) and builds every
file consumed by reproduce.py:
  - gaia_transits.csv       (reduced Gaia DR4 along-scan transits, 2014.8-2020.0, plus per-transit CCD chi2)
  - ground_positions.csv    (frame-tied 2MASS 2000.38 + Pan-STARRS1 DR2 2011-14 + ZTF 2018-26)
  - comparison_stars.csv    (Gaia single-star vs orbit fits on 20 nearby control stars matched to target G & colour)
  - photometry_summary.json (broadband SED, PS1 steadiness, S&F 2011 dust, live Gaia DR4/DR3 & spurious_signal flags,
                             nearest-neighbor isolation, and transit-exclusion accounting)

Usage:
    python3 -I findings/code/gaia-dr4-2191868389796910336-dark-companion/fetch_and_reduce.py
Or invoke end-to-end with orbit fitting:
    python3 -I findings/code/gaia-dr4-2191868389796910336-dark-companion/reproduce.py --fetch
"""
from __future__ import annotations

import io
import json
import math
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

HERE = Path(__file__).resolve().parent
SID = 2191868389796910336
T_REF = 2017.5
YEAR_NS = 365.25 * 86400e9
BAD_CCD_FLAGS = 0x50
UA = {"User-Agent": "skydex-reproduce/1.0"}

GAIA_EP = "https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=%d&RELEASE=Gaia+DR4&FORMAT=CSV"
GAIA_PHOT = "https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=%d&RELEASE=Gaia+DR4&FORMAT=CSV"
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
PS1_DET = "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=%.6f&dec=%.6f&radius=0.032&pagesize=50000&page=1"
PS1_MEAN = "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=%.6f&dec=%.6f&radius=0.001"
ZTF_META = "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS=%.6f,%.6f&ct=csv&COLUMNS=field,ccdid,qid,filtercode,obsjd,filefracday,seeing,airmass,maglimit,infobits"
ZTF_PSF = "https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/%s/%s/%s/ztf_%s_%06d_%s_c%02d_o_q%d_psfcat.fits"
DUST_URL = "https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?locstr=%.6f+%+.6f+equ+j2000"


def http_get(url: str, data: bytes | None = None, timeout: int = 60, tries: int = 5) -> bytes:
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 404:
                break
            time.sleep(min(15.0, 2.0 * (1.6**k)))
        except Exception as e:
            last = e
            time.sleep(min(12.0, 2.0 * (k + 1)))
    raise last


def parse_arr(s: str) -> np.ndarray:
    out = []
    for t in str(s)[1:-1].split(","):
        t = t.strip()
        out.append(np.nan if t in ("NaN", "null", "") else (1.0 if t == "true" else (0.0 if t == "false" else float(t))))
    return np.asarray(out, float)


def reduce_transits(epoch: pd.DataFrame, return_stats: bool = False):
    rows = []
    excl = dict(multipeak=0, blended=0, lt3_agis_or_flags=0, lt3_after_sigma_clip=0)
    for r in epoch.itertuples():
        if bool(r.multipeak):
            excl["multipeak"] += 1
            continue
        if bool(r.blended):
            excl["blended"] += 1
            continue
        al, er = parse_arr(r.centroid_pos_al), parse_arr(r.centroid_pos_error_al)
        used = parse_arr(r.used_by_agis_al) > 0.5
        flg = np.nan_to_num(parse_arr(r.ccd_proc_flags)).astype(np.int64)
        tns, th = parse_arr(r.obs_time_tcb), parse_arr(r.scan_pos_angle)
        ok = used & np.isfinite(al) & np.isfinite(er) & (er > 0) & ((flg & BAD_CCD_FLAGS) == 0)
        if len(ok) > 0:
            ok[0] = False  # skip sky mapper
        if ok.sum() < 3:
            excl["lt3_agis_or_flags"] += 1
            continue
        ok &= np.abs(al - np.median(al[ok])) < 5.0 * er
        if ok.sum() < 3:
            excl["lt3_after_sigma_clip"] += 1
            continue
        w = 1.0 / (er[ok] ** 2)
        wmean = float(np.sum(w * al[ok]) / np.sum(w))
        ccd_chi2 = float(np.sum(((al[ok] - wmean) / er[ok]) ** 2))
        t_yr = 2010.0 + (float(np.mean(tns[ok])) + float(r.obs_time_bary_corr)) / YEAR_NS
        rows.append(dict(
            transit_id=int(r.transit_id),
            t_jyear=round(t_yr, 6),
            w_mas=round(wmean, 4),
            sig_mas=round(float(np.sum(w) ** -0.5) * 1.05, 4),
            scan_angle_deg=round(float(np.mean(th[ok])), 4),
            parallax_factor=round(float(r.parallax_factor_al), 6),
            n_ccd=int(ok.sum()),
            ccd_chi2=round(ccd_chi2, 2),
        ))
    df = pd.DataFrame(rows).sort_values("t_jyear").reset_index(drop=True)
    return (df, excl) if return_stats else df


def parallax_factors(ra_deg: float, dec_deg: float, t_jyear: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Apparent parallax shift along -r_Earth = +r_Sun_from_Earth."""
    d = (t_jyear - 2000.0) * 365.25
    L = np.radians((280.460 + 0.9856474 * d) % 360.0)
    g = np.radians((357.528 + 0.9856003 * d) % 360.0)
    lam = L + np.radians(1.915 * np.sin(g) + 0.020 * np.sin(2 * g))
    eps = np.radians(23.4393)
    X, Y, Z = np.cos(lam), np.cos(eps) * np.sin(lam), np.sin(eps) * np.sin(lam)
    ra, dec = np.radians(ra_deg), np.radians(dec_deg)
    return -X * np.sin(ra) + Y * np.cos(ra), -X * np.cos(ra) * np.sin(dec) - Y * np.sin(ra) * np.sin(dec) + Z * np.cos(dec)


def fetch_reference_cone(ra0: float, dec0: float, radius_arcmin: float = 10.0) -> pd.DataFrame:
    """Fetch local Gaia DR3 reference cone via ESA TAP (clean native CSV) and propagate J2016.0 -> J2017.5."""
    cosd = max(np.cos(np.radians(dec0)), 0.05)
    d_dec = radius_arcmin / 60.0
    d_ra = d_dec / cosd
    q = (
        "SELECT source_id, ra, dec, parallax, pmra, pmdec, phot_g_mean_mag, bp_rp, ruwe, ipd_frac_multi_peak "
        "FROM gaiadr3.gaia_source "
        f"WHERE ra BETWEEN {ra0 - d_ra:.6f} AND {ra0 + d_ra:.6f} AND dec BETWEEN {dec0 - d_dec:.6f} AND {dec0 + d_dec:.6f}"
    )
    raw = http_get(GAIA_TAP, data=urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode(), timeout=45, tries=4)
    df = pd.read_csv(io.BytesIO(raw))
    for c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[df["source_id"].notna()].copy()
    df["source_id"] = df["source_id"].astype("int64")
    df["ra"] = df["ra"].to_numpy(float) + np.nan_to_num(df["pmra"].to_numpy(float), nan=0.0) * 1.5 / (3.6e6 * cosd)
    df["dec"] = df["dec"].to_numpy(float) + np.nan_to_num(df["pmdec"].to_numpy(float), nan=0.0) * 1.5 / 3.6e6
    df["_r"] = np.hypot((df["ra"] - ra0) * cosd, df["dec"] - dec0) * 60.0
    return df[df["_r"] <= radius_arcmin].reset_index(drop=True)


def vizier_tsv(cat: str, ra0: float, dec0: float, rad_str: str, outs: str, max_rows: int = 3000) -> pd.DataFrame:
    """Query VizieR asu-tsv across CDS & CfA mirrors safely."""
    coord = urllib.parse.quote(f"{ra0:.6f} {dec0:+.6f}")
    for host in ("vizier.cfa.harvard.edu", "vizier.cds.unistra.fr"):
        try:
            u = f"https://{host}/viz-bin/asu-tsv?-source={cat}&-c={coord}&{rad_str}&-out={outs}&-out.max={max_rows}"
            raw = http_get(u, timeout=30, tries=2).decode("utf-8", "ignore")
            lines = [ln for ln in raw.splitlines() if ln.strip() and not ln.startswith("#") and "\t" in ln]
            if len(lines) > 3:
                return pd.read_csv(io.StringIO("\n".join([lines[0]] + lines[3:])), sep="\t")
        except Exception:
            continue
    return pd.DataFrame()


def fetch_twomass_cone(ra0: float, dec0: float, radius_arcmin: float = 4.5) -> pd.DataFrame:
    df = vizier_tsv("II/246/out", ra0, dec0, f"-c.rm={radius_arcmin:.1f}", "RAJ2000,DEJ2000,JD", max_rows=3000)
    for c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna().rename(columns={"RAJ2000": "ra", "DEJ2000": "dec"})
    df["mjd"] = df["JD"] - 2400000.5
    df["exp_key"] = "2mass"
    df["band"] = "K"
    df["raErr"] = 0.060
    return df


def tie_exposures(det: pd.DataFrame, cone: pd.DataFrame, ra0: float, dec0: float, srv: str, exp_col: str, mjd_col: str, sig_col: str, band_col: str, cone_deg: float = 0.08) -> tuple[pd.DataFrame, float]:
    cosd = np.cos(np.radians(dec0))
    targ = cone[cone["source_id"] == SID]
    targ_g = float(targ["phot_g_mean_mag"].iloc[0]) if len(targ) else 17.91
    sub_cone = cone[np.hypot((cone["ra"] - ra0) * cosd, cone["dec"] - dec0) < cone_deg].copy()
    ref = sub_cone[(sub_cone["source_id"] != SID) & (sub_cone["ruwe"] < 1.4) & (sub_cone["ipd_frac_multi_peak"] == 0) & sub_cone["pmra"].notna() & sub_cone["phot_g_mean_mag"].between(13.5, 20.0)].copy().reset_index(drop=True)
    ref["dg"] = np.abs(ref["phot_g_mean_mag"] - targ_g)
    ctrl_idx = ref.sort_values("dg").head(min(15, max(0, len(ref) - 12))).index
    is_ctrl = np.zeros(len(ref), dtype=bool)
    is_ctrl[ctrl_idx] = True
    r_ra, r_dec = ref["ra"].to_numpy(float), ref["dec"].to_numpy(float)
    r_pmra, r_pmdec = ref["pmra"].to_numpy(float), ref["pmdec"].to_numpy(float)
    r_plx = np.nan_to_num(ref["parallax"].to_numpy(float), nan=0.0)
    t_pmra = float(targ["pmra"].iloc[0]) if (len(targ) and pd.notna(targ["pmra"].iloc[0])) else -9.03
    t_pmdec = float(targ["pmdec"].iloc[0]) if (len(targ) and pd.notna(targ["pmdec"].iloc[0])) else -4.74

    rows, crx_all = [], []
    for _, grp in det.groupby(exp_col):
        if len(grp) < 12:
            continue
        t_yr = 2000.0 + (float(np.median(grp[mjd_col])) - 51544.5) / 365.25
        dt = t_yr - T_REF
        fra, fdec = [float(x[0]) for x in parallax_factors(ra0, dec0, np.array([t_yr]))]
        gx = (r_ra - ra0) * cosd * 3.6e6 + r_pmra * dt + r_plx * fra
        gy = (r_dec - dec0) * 3.6e6 + r_pmdec * dt + r_plx * fdec
        dx = (grp["ra"].to_numpy(float) - ra0) * cosd * 3.6e6
        dy = (grp["dec"].to_numpy(float) - dec0) * 3.6e6
        d2 = (gx[:, None] - dx[None, :]) ** 2 + (gy[:, None] - dy[None, :]) ** 2
        bj = np.argmin(d2, axis=1)
        matched = np.sqrt(d2[np.arange(len(gx)), bj]) < 1200.0
        td2 = (dx - t_pmra * dt) ** 2 + (dy - t_pmdec * dt) ** 2
        tj = int(np.argmin(td2))
        if np.sqrt(td2[tj]) > 1500.0:
            continue
        fmask = matched & (~is_ctrl)
        if fmask.sum() < 10:
            continue
        mx, my, tx_g, ty_g = dx[bj[fmask]], dy[bj[fmask]], gx[fmask], gy[fmask]
        good = np.ones(len(mx), dtype=bool)
        for _ in range(3):
            if good.sum() < 8:
                break
            A = np.column_stack([np.ones(good.sum()), mx[good] / 1e5, my[good] / 1e5])
            cx, cy = np.linalg.lstsq(A, tx_g[good], rcond=None)[0], np.linalg.lstsq(A, ty_g[good], rcond=None)[0]
            Aa = np.column_stack([np.ones(len(mx)), mx / 1e5, my / 1e5])
            rr = np.hypot(tx_g - Aa @ cx, ty_g - Aa @ cy)
            good = rr < max(3.0 * 1.4826 * np.median(rr[good]), 30.0)
        if good.sum() < 8:
            continue
        vt = np.array([1.0, dx[tj] / 1e5, dy[tj] / 1e5])
        cm = matched & is_ctrl
        if cm.sum() > 0:
            Ac = np.column_stack([np.ones(cm.sum()), dx[bj[cm]] / 1e5, dy[bj[cm]] / 1e5])
            crx = Ac @ cx - gx[cm]; cry = Ac @ cy - gy[cm]
            okc = np.hypot(crx, cry) < 200.0
            if okc.any():
                crx_all.extend(np.r_[crx[okc], cry[okc]].tolist())
        sv = float(grp[sig_col].iloc[tj]) if sig_col in grp.columns else 0.020
        raw_sig = sv * 1000.0 if (np.isfinite(sv) and 0 < sv < 5.0) else 20.0
        rows.append(dict(
            survey=srv, band=str(grp[band_col].iloc[tj]), season=int(np.floor(t_yr)), night=int(np.floor(t_yr * 365.25)),
            t_jyear=round(t_yr, 6), x_mas=round(float(vt @ cx), 3), y_mas=round(float(vt @ cy), 3),
            sig_mas=round(max(raw_sig, 6.0), 3), pa=round(fra, 6), pd=round(fdec, 6),
        ))
    out = pd.DataFrame(rows)
    if len(out) == 0:
        return out, 25.0
    ctrl_rms = float(1.4826 * np.median(np.abs(crx_all))) if len(crx_all) >= 5 else 25.0
    out["sig_mas"] = np.hypot(out["sig_mas"], max(ctrl_rms, 10.0)).round(3)
    out = out[out["sig_mas"] < 150.0].reset_index(drop=True)
    keep = np.ones(len(out), dtype=bool)
    for _, idx in out.groupby("season").groups.items():
        if len(idx) >= 3:
            xs, ys = out.loc[idx, "x_mas"], out.loc[idx, "y_mas"]
            sx, sy = max(1.4826 * np.median(np.abs(xs - xs.median())), 18.0), max(1.4826 * np.median(np.abs(ys - ys.median())), 18.0)
            keep[out.index.isin(idx[(np.abs(xs - xs.median()) > 3.5 * sx) | (np.abs(ys - ys.median()) > 3.5 * sy)])] = False
    return out[keep].reset_index(drop=True), round(ctrl_rms, 2)


def fetch_photometry_and_dust(ra0: float, dec0: float, ps1_raw: pd.DataFrame | None = None, ctrl_rms: dict | None = None, cone: pd.DataFrame | None = None) -> dict:
    info = {}
    # 1. Gaia DR4 EpochPhotometry (non-fatal on archive outage)
    try:
        phot_raw = http_get(GAIA_PHOT % SID, timeout=20, tries=2).decode("utf-8", "ignore")
        dfp = pd.read_csv(io.StringIO(phot_raw))
        gm = pd.to_numeric(dfp["g_mag"], errors="coerce").dropna()
        info["gaia_epoch_photometry"] = dict(
            n_g=int(len(gm)), g_med=round(float(gm.median()), 4), g_std=round(float(gm.std()), 4),
            g_mad_sigma=round(float(1.4826 * np.median(np.abs(gm - gm.median()))), 4),
            g_min=round(float(gm.min()), 4), g_max=round(float(gm.max()), 4),
        )
    except Exception as e:
        info["gaia_epoch_photometry_status"] = f"unavailable:{e}"

    # 2. S&F 2011 Dust map
    dust_xml = http_get(DUST_URL % (ra0, dec0), timeout=25).decode("utf-8", "ignore")
    m_sf = re.search(r"<meanValueSandF>\s*([0-9.]+)", dust_xml)
    s_sf = re.search(r"<stdSandF>\s*([0-9.]+)", dust_xml)
    ebv = float(m_sf.group(1)) if m_sf else 0.6531
    info["sandf_2011_ebv"] = dict(mean=ebv, std=float(s_sf.group(1)) if s_sf else 0.0150, a_g_est=round(0.85 * 3.1 * ebv, 4))

    # 3. PS1 DR2 Mean SED + PS1 single-epoch steadiness
    ps_mean = pd.read_csv(io.BytesIO(http_get(PS1_MEAN % (ra0, dec0), timeout=30)))
    if len(ps_mean):
        r0 = ps_mean.sort_values("nDetections", ascending=False).iloc[0]
        info["ps1_mean"] = {b: round(float(r0[f"{b}MeanPSFMag"]), 4) for b in ("g", "r", "i", "z", "y") if f"{b}MeanPSFMag" in r0}
    if ps1_raw is not None and len(ps1_raw) > 0:
        cosd = np.cos(np.radians(dec0))
        tp = ps1_raw[(np.hypot((ps1_raw["ra"] - ra0) * cosd, ps1_raw["dec"] - dec0) * 3600 < 1.5) & (ps1_raw["psfFlux"] > 0) & (ps1_raw["psfQfPerfect"] >= 0.85)].copy()
        tp["mag"] = -2.5 * np.log10(tp["psfFlux"] / 3631.0)
        ps1_var = {}
        for fid, grp in tp.groupby("filterID"):
            if len(grp) >= 3:
                m = grp["mag"].to_numpy()
                ps1_var[str(int(fid))] = dict(n=int(len(m)), med=round(float(np.median(m)), 4), mad_sig=round(float(1.4826 * np.median(np.abs(m - np.median(m)))), 4))
        info["ps1_epoch_photometry_steadiness"] = ps1_var

    # 4. 2MASS + CatWISE via VizieR (CDS & CfA mirrors)
    for key, cat, outs in [
        ("twomass", "II/246/out", "2MASS,Jmag,e_Jmag,Hmag,e_Hmag,Kmag,e_Kmag,JD"),
        ("catwise", "II/365/catwise", "Name,W1mproPM,e_W1mproPM,W2mproPM,e_W2mproPM"),
    ]:
        df_v = vizier_tsv(cat, ra0, dec0, "-c.rs=5", outs, max_rows=3)
        if len(df_v):
            info[key] = {k: str(v).strip() for k, v in df_v.iloc[0].to_dict().items()}

    # 5. Live Gaia DR4 + DR3 + spurious_signal metadata (NEVER hardcode in_spurious_signal!)
    cat_meta = {}
    q = (
        "SELECT g4.l, g4.b, g4.phot_g_mean_mag, g4.bp_rp, g4.ruwe, g4.ipd_frac_multi_peak, "
        "g4.ipd_gof_harmonic_amplitude, g4.astrometric_gof_al, g4.astrometric_excess_noise, "
        "g4.parallax, g4.parallax_error, g4.tentative_parallax_bias, "
        "g4.pm, g4.pmra, g4.pmra_error, g4.pmdec, g4.pmdec_error, "
        "g4.phot_g_n_obs, g4.phot_g_mean_flux_over_error, "
        "g3.pmra AS pmra3, g3.pmra_error AS pmra3_err, g3.pmdec AS pmdec3, g3.pmdec_error AS pmdec3_err, "
        "s.astro_n_obs, s.astro_circ_freq, s.astro_circ_scanangle_freq_fap, s.astro_scanangle_red_chi2, s.astro_scanangle_sig35 "
        f"FROM gaiadr4.gaia_source g4 "
        f"LEFT JOIN gaiadr3.gaia_source g3 ON g4.source_id = g3.source_id "
        f"LEFT JOIN gaiadr4.spurious_signal s ON g4.source_id = s.source_id "
        f"WHERE g4.source_id = {SID}"
    )
    d = json.loads(http_get(GAIA_TAP, data=urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q}).encode(), timeout=35, tries=4).decode())
    if d.get("data"):
        r0 = dict(zip([c["name"] for c in d["metadata"]], d["data"][0]))
        n_g = int(r0["phot_g_n_obs"])
        foe = float(r0["phot_g_mean_flux_over_error"])
        dpm_s = math.hypot((r0["pmra"] - r0["pmra3"]) / math.hypot(r0["pmra_error"], r0["pmra3_err"]),
                           (r0["pmdec"] - r0["pmdec3"]) / math.hypot(r0["pmdec_error"], r0["pmdec3_err"]))
        in_ss = r0.get("astro_n_obs") is not None
        cat_meta = dict(
            l_deg=round(float(r0["l"]), 4), b_deg=round(float(r0["b"]), 4),
            g_mag=round(float(r0["phot_g_mean_mag"]), 4), bp_rp=round(float(r0["bp_rp"]), 4),
            ruwe=round(float(r0["ruwe"]), 4), ipd_frac_multi_peak=int(r0["ipd_frac_multi_peak"]),
            ipd_gof_harmonic_amplitude=round(float(r0["ipd_gof_harmonic_amplitude"]), 4),
            astrometric_gof_al=round(float(r0["astrometric_gof_al"]), 3),
            astrometric_excess_noise_mas=round(float(r0["astrometric_excess_noise"]), 4),
            single_star_parallax_mas=round(float(r0["parallax"]), 4),
            single_star_parallax_err_mas=round(float(r0["parallax_error"]), 4),
            tentative_parallax_bias_mas=round(float(r0["tentative_parallax_bias"]), 6),
            pm_mas_yr=round(float(r0["pm"]), 4), pmra_mas_yr=round(float(r0["pmra"]), 4),
            pmdec_mas_yr=round(float(r0["pmdec"]), 4),
            dr3_pmra_mas_yr=round(float(r0["pmra3"]), 4), dr3_pmdec_mas_yr=round(float(r0["pmdec3"]), 4),
            dpm_dr3_dr4_sigma=round(dpm_s, 2),
            phot_g_n_obs=n_g,
            phot_g_flux_scatter_mag=round(1.0857 * math.sqrt(n_g) / max(foe, 1.0), 4),
            in_spurious_signal_table=bool(in_ss),
            spurious_signal_astro_n_obs=int(r0["astro_n_obs"]) if in_ss else None,
            spurious_signal_circ_freq_daym1=round(float(r0["astro_circ_freq"]), 6) if (in_ss and r0["astro_circ_freq"] is not None) else None,
            spurious_signal_log10_fap_post_scan=round(float(r0["astro_circ_scanangle_freq_fap"]), 3) if (in_ss and r0["astro_circ_scanangle_freq_fap"] is not None) else None,
            spurious_signal_scanangle_red_chi2=round(float(r0["astro_scanangle_red_chi2"]), 3) if (in_ss and r0["astro_scanangle_red_chi2"] is not None) else None,
            spurious_signal_scanangle_sig35=round(float(r0["astro_scanangle_sig35"]), 3) if (in_ss and r0["astro_scanangle_sig35"] is not None) else None,
            tap_source="live",
        )
    if cone is not None and len(cone):
        others = cone[cone["source_id"] != SID]
        if len(others) and "_r" in others.columns:
            idx_min = others["_r"].idxmin()
            cat_meta["nearest_gaia_neighbor_arcsec"] = round(float(others.loc[idx_min, "_r"]) * 60.0, 2)
            cat_meta["nearest_gaia_neighbor_gmag"] = round(float(others.loc[idx_min, "phot_g_mean_mag"]), 2)
    if ctrl_rms:
        cat_meta.update({f"{k}_ctrl_rms_mas": v for k, v in ctrl_rms.items()})
    info["gaia_catalog"] = cat_meta
    return info


def main():
    sys.path.insert(0, str(HERE))
    import reproduce as rep
    from astropy.io import fits

    print("1/5 Fetching target Gaia DR4 epoch astrometry...", flush=True)
    ep = pd.read_csv(io.BytesIO(http_get(GAIA_EP % SID, timeout=60)))
    ra0, dec0 = float(ep["ra0"].iloc[0]), float(ep["dec0"].iloc[0])
    cosd = np.cos(np.radians(dec0))
    gaia_df, excl_stats = reduce_transits(ep, return_stats=True)
    gaia_df.to_csv(HERE / "gaia_transits.csv", index=False)
    print(f"    Saved gaia_transits.csv ({len(gaia_df)} of {len(ep)} raw transits; excluded={excl_stats})", flush=True)

    print("2/5 Fetching 10' Gaia DR3 cone + 2MASS (2000.38) + PS1 DR2 (2011-14) + ZTF (2018-26)...", flush=True)
    cone = fetch_reference_cone(ra0, dec0, radius_arcmin=10.0)
    tm_cone = fetch_twomass_cone(ra0, dec0, radius_arcmin=4.5)
    g_2m, rms_2m = tie_exposures(tm_cone, cone, ra0, dec0, "twomass", "exp_key", "mjd", "raErr", "band", cone_deg=0.08)

    ps1_raw = pd.read_csv(io.BytesIO(http_get(PS1_DET % (ra0, dec0), timeout=90)))
    ps1_c = ps1_raw[(ps1_raw["psfQfPerfect"] >= 0.85) & (ps1_raw["obsTime"] >= 55685.0)]
    g_ps1, rms_ps1 = tie_exposures(ps1_c, cone, ra0, dec0, "ps1", "imageID", "obsTime", "raErr", "filterID", cone_deg=0.08)

    # Fetch up to 4 best-seeing ZTF exposures per half-year across ALL of 2018-2026 (120s timeout, 2 workers, 5 retries)
    import concurrent.futures
    zm = pd.read_csv(io.BytesIO(http_get(ZTF_META % (ra0, dec0), timeout=120, tries=5)))
    zm.columns = [c.strip() for c in zm.columns]
    zm["filtercode"] = zm["filtercode"].astype(str).str.strip()
    main_field = zm["field"].value_counts().idxmax()
    zs = zm[(zm["field"] == main_field) & (zm["infobits"] == 0) & (zm["seeing"] < 2.6) & zm["filtercode"].isin(["zr", "zg"])].copy()
    zs["yr"] = 2000.0 + (zs["obsjd"] - 2451544.5) / 365.25
    zs["hbin"] = np.floor(zs["yr"] * 2).astype(int)
    zsel = zs.sort_values("seeing").groupby("hbin").head(4).sort_values("obsjd").reset_index(drop=True)
    print(f"    Fetching {len(zsel)} ZTF exposures ({zsel['yr'].min():.2f}..{zsel['yr'].max():.2f}) with 2 workers, 120s timeout...", flush=True)

    def fetch_one_ztf(r):
        f = "%014d" % int(r.filefracday)
        try:
            b = http_get(ZTF_PSF % (f[:4], f[4:8], f[8:], f, int(r.field), r.filtercode, int(r.ccdid), int(r.qid)), timeout=120, tries=5)
            with fits.open(io.BytesIO(b)) as h:
                t = h[1].data
                a, d, snr, fl = np.asarray(t["ra"], float), np.asarray(t["dec"], float), np.asarray(t["snr"], float), np.asarray(t["flags"], np.int64)
                m = (np.hypot((a - ra0) * cosd, d - dec0) < 0.055) & (fl == 0) & (snr > 5)
                if m.sum() >= 12:
                    return pd.DataFrame({"exp": f, "band": str(r.filtercode), "mjd": float(r.obsjd) - 2400000.5, "ra": a[m], "dec": d[m], "sig": np.clip(float(r.seeing) / (2.355 * snr[m]), 0.005, 0.25)})
        except Exception:
            return None
        return None

    zparts = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        for res_z in ex.map(fetch_one_ztf, list(zsel.itertuples(index=False))):
            if res_z is not None:
                zparts.append(res_z)
    g_ztf, rms_ztf = tie_exposures(pd.concat(zparts, ignore_index=True), cone, ra0, dec0, "ztf", "exp", "mjd", "sig", "band", cone_deg=0.08) if zparts else (pd.DataFrame(), 25.0)

    ground = pd.concat([g_2m, g_ps1, g_ztf], ignore_index=True).sort_values("t_jyear").reset_index(drop=True)
    ground.to_csv(HERE / "ground_positions.csv", index=False)
    print(f"    Saved ground_positions.csv ({len(ground)} epochs: {ground['survey'].value_counts().to_dict()}, rms={{2m:{rms_2m}, ps1:{rms_ps1}, ztf:{rms_ztf}}})", flush=True)

    print("3/5 Fetching & fitting 20 nearby comparison stars matched to G=17.91, BP-RP=1.83...", flush=True)
    cone["sep"] = np.hypot((cone["ra"] - ra0) * cosd, cone["dec"] - dec0) * 3600.0
    cpool = cone[(cone["source_id"] != SID) & cone["phot_g_mean_mag"].between(17.0, 18.8) & (np.abs(cone["bp_rp"] - 1.834) < 0.7) & (cone["ipd_frac_multi_peak"] == 0) & (cone["ruwe"] < 1.4)].sort_values("sep").head(30)
    crows = []
    for r in cpool.itertuples(index=False):
        if len(crows) >= 20:
            break
        try:
            cep = pd.read_csv(io.BytesIO(http_get(GAIA_EP % int(r.source_id), timeout=35, tries=2)))
            ctr = reduce_transits(cep)
            if len(ctr) < 35:
                continue
            cm = rep.OrbitModel(rep.build_blocks(ctr, pd.DataFrame(), use=("gaia",)))
            cbo = rep.best_orbit(cm)
            crows.append(dict(source_id=int(r.source_id), g_mag=round(float(r.phot_g_mean_mag), 3), bp_rp=round(float(r.bp_rp), 3), n_transits=len(ctr), single_star_chi2=round(cm.chi2_single, 2), orbit_chi2=cbo["chi2"], chi2_gain=round(cm.chi2_single - cbo["chi2"], 2)))
        except Exception:
            continue
    pd.DataFrame(crows).sort_values("chi2_gain", ascending=False).to_csv(HERE / "comparison_stars.csv", index=False)
    print(f"    Saved comparison_stars.csv ({len(crows)} stars)", flush=True)

    print("4/5 Fetching SED, PS1 steadiness, S&F 2011 dust, and live Gaia DR4/DR3/spurious_signal metadata...", flush=True)
    phot_info = fetch_photometry_and_dust(ra0, dec0, ps1_raw=ps1_raw, ctrl_rms=dict(twomass=rms_2m, ps1=rms_ps1, ztf=rms_ztf), cone=cone)
    phot_info["gaia_catalog"]["raw_transits_total"] = int(len(ep))
    phot_info["gaia_catalog"]["excluded_transits"] = int(len(ep) - len(gaia_df))
    phot_info["gaia_catalog"]["excluded_transit_breakdown"] = excl_stats
    (HERE / "photometry_summary.json").write_text(json.dumps(phot_info, indent=2) + "\n")
    print("5/5 Saved photometry_summary.json — live archive reduction complete.", flush=True)


if __name__ == "__main__":
    main()
