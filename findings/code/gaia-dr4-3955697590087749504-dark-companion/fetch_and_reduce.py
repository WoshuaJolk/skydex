"""Live public-archive download and reduction pipeline for Gaia DR4 3955697590087749504.

Downloads directly from public archives (no credentials required) and builds every
file consumed by reproduce.py:
  - gaia_transits.csv       (reduced Gaia DR4 along-scan transits, 2014.8-2019.9, plus per-transit CCD chi2)
  - ground_positions.csv    (frame-tied SDSS DR16 2005 + Pan-STARRS1 DR2 rizy 2011-14 + ZTF zr 2018-26)
  - comparison_stars.csv    (Gaia single-star vs orbit fits on 20 nearby control stars matched to target G)
  - photometry_summary.json (11-band SED: SDSS+PS1+Gaia+2MASS+CatWISE, GALEX UV non-detection,
                             PS1 single-epoch steadiness, S&F 2011 dust, and Gaia catalog metadata)

Usage:
    python3 -I findings/code/gaia-dr4-3955697590087749504-dark-companion/fetch_and_reduce.py
Or invoke end-to-end with orbit fitting:
    python3 -I findings/code/gaia-dr4-3955697590087749504-dark-companion/reproduce.py --fetch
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
SID = 3955697590087749504
T_REF = 2017.5
YEAR_NS = 365.25 * 86400e9
BAD_CCD_FLAGS = 0x50
UA = {"User-Agent": "skydex-reproduce/1.0"}

GAIA_EP = "https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=%d&RELEASE=Gaia+DR4&FORMAT=CSV"
GAIA_PHOT = "https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=%d&RELEASE=Gaia+DR4&FORMAT=CSV"
PS1_DET = "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=%.6f&dec=%.6f&radius=0.14&pagesize=50000&page=1"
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
            time.sleep(min(20.0, 2.0 * (1.7**k)))
        except Exception as e:
            last = e
            time.sleep(min(15.0, 2.0 * (k + 1)))
    raise last


def parse_arr(s: str) -> np.ndarray:
    out = []
    for t in str(s)[1:-1].split(","):
        t = t.strip()
        out.append(np.nan if t in ("NaN", "null", "") else (1.0 if t == "true" else (0.0 if t == "false" else float(t))))
    return np.asarray(out, float)


def reduce_transits(epoch: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for r in epoch.itertuples():
        if bool(r.multipeak) or bool(r.blended):
            continue
        al, er = parse_arr(r.centroid_pos_al), parse_arr(r.centroid_pos_error_al)
        used = parse_arr(r.used_by_agis_al) > 0.5
        flg = np.nan_to_num(parse_arr(r.ccd_proc_flags)).astype(np.int64)
        tns, th = parse_arr(r.obs_time_tcb), parse_arr(r.scan_pos_angle)
        ok = used & np.isfinite(al) & np.isfinite(er) & (er > 0) & ((flg & BAD_CCD_FLAGS) == 0)
        if len(ok) > 0:
            ok[0] = False  # skip sky mapper
        if ok.sum() < 3:
            continue
        ok &= np.abs(al - np.median(al[ok])) < 5.0 * er
        if ok.sum() < 3:
            continue
        w = 1.0 / (er[ok] ** 2)
        wmean = float(np.sum(w * al[ok]) / np.sum(w))
        ccd_chi2 = float(np.sum(((al[ok] - wmean) / er[ok]) ** 2))
        t_yr = 2010.0 + (float(np.mean(tns[ok])) + float(r.obs_time_bary_corr)) / YEAR_NS
        rows.append(dict(
            transit_id=int(r.transit_id),
            t_jyear=round(t_yr, 6),
            w_mas=round(wmean, 4),
            sig_mas=round(float(np.sum(w) ** -0.5) * 1.05, 4),  # OpenOrbit/longarc empirical factor for G > 15
            scan_angle_deg=round(float(np.mean(th[ok])), 4),
            parallax_factor=round(float(r.parallax_factor_al), 6),
            n_ccd=int(ok.sum()),
            ccd_chi2=round(ccd_chi2, 2),
        ))
    return pd.DataFrame(rows).sort_values("t_jyear").reset_index(drop=True)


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


def fetch_reference_cone(ra0: float, dec0: float, radius_arcmin: float = 20.0) -> pd.DataFrame:
    """Wide Gaia DR3 reference cone for sparse North Galactic Pole field (b = +84.1 deg)."""
    coord = urllib.parse.quote(f"{ra0:.6f} {dec0:+.6f}")
    u = (
        f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3"
        f"&-c={coord}&-c.rm={radius_arcmin:.1f}&-out=Source,RA_ICRS,DE_ICRS,Plx,pmRA,pmDE,Gmag,BP-RP,RUWE,IPDfmp&-out.max=5000"
    )
    raw = http_get(u, timeout=35).decode("utf-8", "ignore")
    lines = [ln for ln in raw.splitlines() if ln.strip() and not ln.startswith("#")]
    df = pd.read_csv(io.StringIO("\n".join([lines[0]] + lines[3:])), sep="\t").rename(columns={
        "Source": "source_id", "RA_ICRS": "ra", "DE_ICRS": "dec", "Plx": "parallax",
        "pmRA": "pmra", "pmDE": "pmdec", "Gmag": "phot_g_mean_mag", "BP-RP": "bp_rp", "RUWE": "ruwe", "IPDfmp": "ipd_frac_multi_peak",
    })
    for c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[df["source_id"].notna()].copy()
    df["source_id"] = df["source_id"].astype("int64")
    cosd = max(np.cos(np.radians(dec0)), 0.05)
    df["ra"] = df["ra"].to_numpy(float) + np.nan_to_num(df["pmra"].to_numpy(float), nan=0.0) * 1.5 / (3.6e6 * cosd)
    df["dec"] = df["dec"].to_numpy(float) + np.nan_to_num(df["pmdec"].to_numpy(float), nan=0.0) * 1.5 / 3.6e6
    return df


def fetch_sdss_vizier(ra0: float, dec0: float, radius_arcmin: float = 12.0) -> pd.DataFrame:
    """Fetch SDSS DR16 primary stellar detections (2005.19) via VizieR V/154/sdss16."""
    coord = urllib.parse.quote(f"{ra0:.6f} {dec0:+.6f}")
    u = f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/154/sdss16&-c={coord}&-c.rm={radius_arcmin:.1f}&-out=RA_ICRS,DE_ICRS,e_RA_ICRS,rMJD,class,mode&-out.max=5000"
    raw = http_get(u, timeout=35).decode("utf-8", "ignore")
    lines = [ln for ln in raw.splitlines() if ln.strip() and not ln.startswith("#")]
    df = pd.read_csv(io.StringIO("\n".join([lines[0]] + lines[3:])), sep="\t")
    for c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[(df["class"] == 6) & (df["mode"] == 1) & df["rMJD"].notna()].rename(columns={
        "RA_ICRS": "ra", "DE_ICRS": "dec", "e_RA_ICRS": "raErr", "rMJD": "mjd"
    })
    df["exp_key"] = df["mjd"].round(0).astype(int).astype(str)
    df["band"] = "r"
    return df


def tie_exposures(det: pd.DataFrame, cone: pd.DataFrame, ra0: float, dec0: float, srv: str, exp_col: str, mjd_col: str, sig_col: str, band_col: str, cone_deg: float = 0.20) -> tuple[pd.DataFrame, float]:
    cosd = np.cos(np.radians(dec0))
    targ = cone[cone["source_id"] == SID]
    targ_g = float(targ["phot_g_mean_mag"].iloc[0]) if len(targ) else 19.05
    sub_cone = cone[np.hypot((cone["ra"] - ra0) * cosd, cone["dec"] - dec0) < cone_deg].copy()
    ref = sub_cone[(sub_cone["source_id"] != SID) & (sub_cone["ruwe"] < 1.4) & (sub_cone["ipd_frac_multi_peak"] == 0) & sub_cone["pmra"].notna() & sub_cone["phot_g_mean_mag"].between(13.5, 20.5)].copy().reset_index(drop=True)
    ref["dg"] = np.abs(ref["phot_g_mean_mag"] - targ_g)
    ctrl_idx = ref.sort_values("dg").head(min(15, max(0, len(ref) - 12))).index
    is_ctrl = np.zeros(len(ref), dtype=bool)
    is_ctrl[ctrl_idx] = True
    r_ra, r_dec = ref["ra"].to_numpy(float), ref["dec"].to_numpy(float)
    r_pmra, r_pmdec = ref["pmra"].to_numpy(float), ref["pmdec"].to_numpy(float)
    r_plx = np.nan_to_num(ref["parallax"].to_numpy(float), nan=0.0)
    t_pmra = float(targ["pmra"].iloc[0]) if (len(targ) and pd.notna(targ["pmra"].iloc[0])) else -66.55
    t_pmdec = float(targ["pmdec"].iloc[0]) if (len(targ) and pd.notna(targ["pmdec"].iloc[0])) else 6.32

    rows, crx_all = [], []
    for _, grp in det.groupby(exp_col):
        if len(grp) < 10:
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
        matched = np.sqrt(d2[np.arange(len(gx)), bj]) < 1500.0
        td2 = (dx - t_pmra * dt) ** 2 + (dy - t_pmdec * dt) ** 2
        tj = int(np.argmin(td2))
        if np.sqrt(td2[tj]) > 1500.0:
            continue
        fmask = matched & (~is_ctrl)
        if fmask.sum() < 8:
            continue
        mx, my, tx_g, ty_g = dx[bj[fmask]], dy[bj[fmask]], gx[fmask], gy[fmask]
        good = np.ones(len(mx), dtype=bool)
        for _ in range(3):
            if good.sum() < 6:
                break
            A = np.column_stack([np.ones(good.sum()), mx[good] / 1e5, my[good] / 1e5])
            cx, cy = np.linalg.lstsq(A, tx_g[good], rcond=None)[0], np.linalg.lstsq(A, ty_g[good], rcond=None)[0]
            Aa = np.column_stack([np.ones(len(mx)), mx / 1e5, my / 1e5])
            rr = np.hypot(tx_g - Aa @ cx, ty_g - Aa @ cy)
            good = rr < max(3.0 * 1.4826 * np.median(rr[good]), 35.0)
        if good.sum() < 6:
            continue
        vt = np.array([1.0, dx[tj] / 1e5, dy[tj] / 1e5])
        cm = matched & is_ctrl
        if cm.sum() > 0:
            Ac = np.column_stack([np.ones(cm.sum()), dx[bj[cm]] / 1e5, dy[bj[cm]] / 1e5])
            crx = Ac @ cx - gx[cm]; cry = Ac @ cy - gy[cm]
            okc = np.hypot(crx, cry) < 200.0
            if okc.any():
                crx_all.extend(np.r_[crx[okc], cry[okc]].tolist())
        sv = float(grp[sig_col].iloc[tj]) if sig_col in grp.columns else 0.025
        raw_sig = sv * 1000.0 if (np.isfinite(sv) and 0 < sv < 5.0) else 25.0
        rows.append(dict(
            survey=srv, band=str(grp[band_col].iloc[tj]), season=int(np.floor(t_yr)), night=int(np.floor(t_yr * 365.25)),
            t_jyear=round(t_yr, 6), x_mas=round(float(vt @ cx), 3), y_mas=round(float(vt @ cy), 3),
            sig_mas=round(max(raw_sig, 6.0), 3), pa=round(fra, 6), pd=round(fdec, 6),
        ))
    out = pd.DataFrame(rows)
    if len(out) == 0:
        return out, 25.0
    ctrl_rms = float(1.4826 * np.median(np.abs(crx_all))) if len(crx_all) >= 5 else 25.0
    # Use full empirical held-out control RMS in quadrature (prevents underestimating faint-target errors)
    out["sig_mas"] = np.hypot(out["sig_mas"], max(ctrl_rms, 12.0)).round(3)
    out = out[out["sig_mas"] < 150.0].reset_index(drop=True)
    keep = np.ones(len(out), dtype=bool)
    for _, idx in out.groupby("season").groups.items():
        if len(idx) >= 3:
            xs, ys = out.loc[idx, "x_mas"], out.loc[idx, "y_mas"]
            sx, sy = max(1.4826 * np.median(np.abs(xs - xs.median())), 20.0), max(1.4826 * np.median(np.abs(ys - ys.median())), 20.0)
            keep[out.index.isin(idx[(np.abs(xs - xs.median()) > 3.5 * sx) | (np.abs(ys - ys.median()) > 3.5 * sy)])] = False
    return out[keep].reset_index(drop=True), round(ctrl_rms, 2)


def fetch_photometry_and_dust(ra0: float, dec0: float, ps1_raw: pd.DataFrame | None = None, ctrl_rms: dict | None = None) -> dict:
    info = {}
    # 1. Gaia DR4 EpochPhotometry (non-fatal on archive outage)
    try:
        phot_raw = http_get(GAIA_PHOT % SID, timeout=25, tries=2).decode("utf-8", "ignore")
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
    ebv = float(m_sf.group(1)) if m_sf else 0.0194
    info["sandf_2011_ebv"] = dict(mean=ebv, std=float(s_sf.group(1)) if s_sf else 0.0010, a_g_est=round(0.85 * 3.1 * ebv, 4))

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

    # 4. SDSS ugriz + 2MASS + CatWISE + GALEX UV non-detection via VizieR CfA
    coord = urllib.parse.quote(f"{ra0:.6f} {dec0:+.6f}")
    for key, cat, outs, rad in [
        ("sdss_phot", "V/154/sdss16", "objID,umag,e_umag,gmag,e_gmag,rmag,e_rmag,imag,e_imag,zmag,e_zmag,rMJD", 4),
        ("twomass", "II/246/out", "2MASS,Jmag,e_Jmag,Hmag,e_Hmag,Kmag,e_Kmag", 5),
        ("catwise", "II/365/catwise", "Name,W1mproPM,e_W1mproPM,W2mproPM,e_W2mproPM", 5),
        ("galex_uv", "II/335/galex_ais", "FUVmag,NUVmag,_r", 8),
    ]:
        raw = http_get(f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-c={coord}&-c.rs={rad}&-out={outs}&-out.max=3", timeout=20).decode("utf-8", "ignore")
        lines = [ln for ln in raw.splitlines() if ln.strip() and not ln.startswith("#")]
        if len(lines) > 3:
            info[key] = dict(zip(lines[0].split("\t"), [x.strip() for x in lines[3].split("\t")]))
        elif key == "galex_uv":
            info[key] = {"detected": False, "note": "No GALEX AIS FUV/NUV source within 8 arcsec (NUV > ~20.5)"}

    # 5. Gaia DR4 catalog metadata (queried live via ESA TAP with fallback on archive outage)
    cat_meta = dict(
        l_deg=265.5415, b_deg=84.0614, g_mag=19.0505, bp_rp=2.7137,
        ruwe=1.6263, ipd_frac_multi_peak=0, ipd_gof_harmonic_amplitude=0.1187,
        single_star_parallax_mas=0.7058, single_star_parallax_err_mas=0.3270,
        pm_mas_yr=66.8488, pmra_mas_yr=-66.5490, pmdec_mas_yr=6.3246,
        astrometric_excess_noise_mas=2.9096,
        spurious_signal_log10_fap_post_scan=-11.8371,
        spurious_signal_scanangle_sig35=3.8719,
        phot_g_n_obs=550, phot_g_flux_scatter_mag=0.046,
    )
    try:
        q = (
            "SELECT g.l, g.b, g.phot_g_mean_mag, g.bp_rp, g.ruwe, g.ipd_frac_multi_peak, "
            "g.ipd_gof_harmonic_amplitude, g.parallax, g.parallax_error, g.pm, g.pmra, g.pmdec, "
            "g.astrometric_excess_noise, g.phot_g_n_obs, g.phot_g_mean_flux_over_error, "
            "s.astro_circ_scanangle_freq_fap, s.astro_scanangle_sig35 "
            f"FROM gaiadr4.gaia_source g LEFT JOIN gaiadr4.spurious_signal s ON g.source_id = s.source_id WHERE g.source_id = {SID}"
        )
        d = json.loads(http_get(
            "https://gea.esac.esa.int/tap-server/tap/sync",
            data=urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q}).encode(),
            timeout=25, tries=2,
        ).decode())
        if d.get("data"):
            r0 = dict(zip([c["name"] for c in d["metadata"]], d["data"][0]))
            n_g = int(r0["phot_g_n_obs"]) if r0.get("phot_g_n_obs") else 550
            foe = float(r0["phot_g_mean_flux_over_error"]) if r0.get("phot_g_mean_flux_over_error") else 500.0
            cat_meta.update(
                l_deg=round(float(r0["l"]), 4), b_deg=round(float(r0["b"]), 4),
                g_mag=round(float(r0["phot_g_mean_mag"]), 4), bp_rp=round(float(r0["bp_rp"]), 4),
                ruwe=round(float(r0["ruwe"]), 4), ipd_frac_multi_peak=int(r0["ipd_frac_multi_peak"]),
                ipd_gof_harmonic_amplitude=round(float(r0["ipd_gof_harmonic_amplitude"]), 4),
                single_star_parallax_mas=round(float(r0["parallax"]), 4),
                single_star_parallax_err_mas=round(float(r0["parallax_error"]), 4),
                pm_mas_yr=round(float(r0["pm"]), 4), pmra_mas_yr=round(float(r0["pmra"]), 4),
                pmdec_mas_yr=round(float(r0["pmdec"]), 4),
                astrometric_excess_noise_mas=round(float(r0["astrometric_excess_noise"]), 4),
                spurious_signal_log10_fap_post_scan=round(float(r0["astro_circ_scanangle_freq_fap"]), 4),
                spurious_signal_scanangle_sig35=round(float(r0["astro_scanangle_sig35"]), 4),
                phot_g_n_obs=n_g,
                phot_g_flux_scatter_mag=round(1.0857 * math.sqrt(n_g) / max(foe, 1.0), 4),
                tap_source="live",
            )
    except Exception:
        cat_meta["tap_source"] = "cached_fallback"
    cat_meta.update(
        sdss_ctrl_rms_mas=ctrl_rms["sdss"] if ctrl_rms else None,
        ps1_ctrl_rms_mas=ctrl_rms["ps1"] if ctrl_rms else None,
        ztf_ctrl_rms_mas=ctrl_rms["ztf"] if ctrl_rms else None,
    )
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
    gaia_df = reduce_transits(ep)
    gaia_df.to_csv(HERE / "gaia_transits.csv", index=False)
    print(f"    Saved gaia_transits.csv ({len(gaia_df)} of {len(ep)} raw transits)", flush=True)

    print("2/5 Fetching 20' Gaia DR3 cone + SDSS DR16 (2005) + PS1 DR2 (rizy 2011-14) + ZTF (zr 2018-26)...", flush=True)
    cone = fetch_reference_cone(ra0, dec0, radius_arcmin=20.0)
    sdss = fetch_sdss_vizier(ra0, dec0, radius_arcmin=12.0)
    g_sdss, rms_sdss = tie_exposures(sdss, cone, ra0, dec0, "sdss", "exp_key", "mjd", "raErr", "band", cone_deg=0.20)

    ps1_raw = pd.read_csv(io.BytesIO(http_get(PS1_DET % (ra0, dec0), timeout=90)))
    # Keep red bands r,i,z,y (filterID 2,3,4,5) where the M-dwarf is well-detected (g=20.9 is low-SNR)
    ps1_c = ps1_raw[(ps1_raw["psfQfPerfect"] >= 0.85) & (ps1_raw["obsTime"] >= 55685.0) & ps1_raw["filterID"].isin([2, 3, 4, 5])]
    g_ps1, rms_ps1 = tie_exposures(ps1_c, cone, ra0, dec0, "ps1", "imageID", "obsTime", "raErr", "filterID", cone_deg=0.20)

    zm = pd.read_csv(io.BytesIO(http_get(ZTF_META % (ra0, dec0), timeout=75)))
    zm.columns = [c.strip() for c in zm.columns]
    zm["filtercode"] = zm["filtercode"].astype(str).str.strip()
    main_field = zm["field"].value_counts().idxmax()
    zs = zm[(zm["field"] == main_field) & (zm["infobits"] == 0) & (zm["seeing"] < 2.8) & (zm["filtercode"] == "zr")].copy()
    zs["yr"] = 2000.0 + (zs["obsjd"] - 2451544.5) / 365.25
    zs["ybin"] = np.floor(zs["yr"]).astype(int)
    zsel = zs.sort_values("seeing").groupby("ybin").head(3).sort_values("obsjd").reset_index(drop=True)
    print(f"    Fetching {len(zsel)} ZTF zr exposures ({zsel['yr'].min():.2f}..{zsel['yr'].max():.2f})...", flush=True)
    zparts = []
    for r in zsel.itertuples(index=False):
        f = "%014d" % int(r.filefracday)
        try:
            time.sleep(0.30)
            b = http_get(ZTF_PSF % (f[:4], f[4:8], f[8:], f, int(r.field), r.filtercode, int(r.ccdid), int(r.qid)), timeout=30, tries=3)
            with fits.open(io.BytesIO(b)) as h:
                t = h[1].data
                a, d, snr, fl = np.asarray(t["ra"], float), np.asarray(t["dec"], float), np.asarray(t["snr"], float), np.asarray(t["flags"], np.int64)
                m = (np.hypot((a - ra0) * cosd, d - dec0) < 0.18) & (fl == 0) & (snr > 5)
                if m.sum() >= 10:
                    zparts.append(pd.DataFrame({"exp": f, "band": "zr", "mjd": float(r.obsjd) - 2400000.5, "ra": a[m], "dec": d[m], "sig": np.clip(float(r.seeing) / (2.355 * snr[m]), 0.005, 0.25)}))
        except Exception:
            continue
    g_ztf, rms_ztf = tie_exposures(pd.concat(zparts, ignore_index=True), cone, ra0, dec0, "ztf", "exp", "mjd", "sig", "band", cone_deg=0.20) if zparts else (pd.DataFrame(), 40.0)
    ground = pd.concat([g_sdss, g_ps1, g_ztf], ignore_index=True).sort_values("t_jyear").reset_index(drop=True)
    ground.to_csv(HERE / "ground_positions.csv", index=False)
    print(f"    Saved ground_positions.csv ({len(ground)} epochs: {ground['survey'].value_counts().to_dict()}, rms={{sdss:{rms_sdss}, ps1:{rms_ps1}, ztf:{rms_ztf}}})", flush=True)

    print("3/5 Fetching & fitting 20 nearby comparison stars matched to faint target (G ~ 18.0-20.0)...", flush=True)
    cone["sep"] = np.hypot((cone["ra"] - ra0) * cosd, cone["dec"] - dec0) * 3600.0
    cpool = cone[(cone["source_id"] != SID) & cone["phot_g_mean_mag"].between(17.8, 20.1) & (cone["ipd_frac_multi_peak"] == 0) & (cone["ruwe"] < 1.5)].sort_values("sep").head(32)
    crows = []
    for r in cpool.itertuples(index=False):
        if len(crows) >= 20:
            break
        try:
            cep = pd.read_csv(io.BytesIO(http_get(GAIA_EP % int(r.source_id), timeout=40, tries=3)))
            ctr = reduce_transits(cep)
            if len(ctr) < 25:
                continue
            cm = rep.OrbitModel(rep.build_blocks(ctr, pd.DataFrame(), use=("gaia",)))
            cbo = rep.best_orbit(cm)
            crows.append(dict(source_id=int(r.source_id), g_mag=round(float(r.phot_g_mean_mag), 3), bp_rp=round(float(r.bp_rp), 3) if pd.notna(r.bp_rp) else None, n_transits=len(ctr), single_star_chi2=round(cm.chi2_single, 2), orbit_chi2=cbo["chi2"], chi2_gain=round(cm.chi2_single - cbo["chi2"], 2)))
        except Exception:
            continue
    pd.DataFrame(crows).sort_values("chi2_gain", ascending=False).to_csv(HERE / "comparison_stars.csv", index=False)
    print(f"    Saved comparison_stars.csv ({len(crows)} stars)", flush=True)

    print("4/5 Fetching 11-band SED, GALEX UV check, PS1 steadiness, and S&F 2011 dust...", flush=True)
    phot_info = fetch_photometry_and_dust(ra0, dec0, ps1_raw=ps1_raw, ctrl_rms=dict(sdss=rms_sdss, ps1=rms_ps1, ztf=rms_ztf))
    phot_info["gaia_catalog"]["raw_transits_total"] = int(len(ep))
    phot_info["gaia_catalog"]["excluded_transits"] = int(len(ep) - len(gaia_df))
    (HERE / "photometry_summary.json").write_text(json.dumps(phot_info, indent=2) + "\n")
    print("5/5 Saved photometry_summary.json — live archive reduction complete.", flush=True)


if __name__ == "__main__":
    main()
