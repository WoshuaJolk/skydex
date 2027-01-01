import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Shared epoch-colour and gate code for muse_1043colvar213 (RULES.md formulae).
Used by 02_build.py, 03_gates.py and 04_planted.py so real, control and
planted data go through the identical gate function."""
import json
import numpy as np
import pandas as pd

MAG0 = 31.4
LN10 = np.log(10.0)

def mag_of(flux):
    flux = np.asarray(flux, dtype=float)
    out = np.full(flux.shape, np.nan)
    ok = np.isfinite(flux) & (flux > 0)
    out[ok] = MAG0 - 2.5 * np.log10(flux[ok])
    return out

def robust_sigma(x):
    x = np.asarray(x, dtype=float); x = x[np.isfinite(x)]
    if len(x) == 0: return np.nan
    return float(1.4826 * np.median(np.abs(x - np.median(x))))

def compute_epochs(det):
    """det: detections with sid,date,filt,psf_flux,psf_flux_err,aper02_flux,aper02_flux_err.
    Returns one row per (sid,date,filt): n, medians of flux and of flux_err."""
    g = det.groupby(["sid", "date", "filt"], sort=True)
    ep = g.agg(n=("psf_flux", "size"),
               med_psf=("psf_flux", "median"), med_psf_err=("psf_flux_err", "median"),
               med_aper=("aper02_flux", "median"), med_aper_err=("aper02_flux_err", "median")).reset_index()
    return ep

def floor_lookup(floors, filt, kind, medmag):
    """floors: dict from floors.json. kind 'psf'|'aper'. Returns single-repeat
    population scatter (mag) for a source with median mag `medmag` in filt.
    Nearest populated bin (fallback recorded in floors.json at build time)."""
    d = floors.get(filt, {}).get(kind, {})
    bins = d.get("bins", [])  # list of [lo, hi, sigma, count]
    if not bins: return 0.05
    for lo, hi, sig, cnt in bins:
        if lo <= medmag < hi: return float(sig)
    # outside range: nearest bin centre
    centres = np.array([0.5 * (b[0] + b[1]) for b in bins]); sigs = np.array([b[2] for b in bins])
    return float(sigs[int(np.argmin(np.abs(centres - medmag)))])

def epoch_colours(ep_sid, floors, medmag):
    """ep_sid: epoch rows for ONE source (both filters). Returns DataFrame per date
    with both filters n>=2: date, C, sigma_C, Ca, sigma_Ca, n158, n213, m158, m213.
    Errors per RULES: sigma_m = max(cat, floor/sqrt(n), 0.008)."""
    rows = []
    piv = {}
    for f in ("f158", "f213"):
        sub = ep_sid[ep_sid.filt == f].set_index("date")
        piv[f] = sub
    dates = sorted(set(piv["f158"].index) & set(piv["f213"].index))
    for d in dates:
        rec = dict(date=d)
        ok = True; mags = {}; sigs = {}; magsa = {}; sigsa = {}
        for f, short in (("f158", "158"), ("f213", "213")):
            if d not in piv[f].index: ok = False; break
            r = piv[f].loc[d]
            if isinstance(r, pd.DataFrame): r = r.iloc[0]
            n = int(r.n)
            if n < 2: ok = False; break
            rec[f"n{short}"] = n
            for kind, medcol, ecol in (("psf", "med_psf", "med_psf_err"), ("aper", "med_aper", "med_aper_err")):
                F = float(r[medcol]); FE = float(r[ecol])
                if not (np.isfinite(F) and F > 0): ok = False; break
                m = MAG0 - 2.5 * np.log10(F)
                scat = (2.5 / LN10) * (FE / np.sqrt(n)) / F
                rep = floor_lookup(floors, f, kind, medmag[f]) / np.sqrt(n)
                s = max(float(scat) if np.isfinite(scat) else 0.0, float(rep), 0.008)
                if kind == "psf": mags[short] = m; sigs[short] = s
                else: magsa[short] = m; sigsa[short] = s
            if not ok: break
        if not ok: continue
        rec.update(C=mags["158"] - mags["213"], sigma_C=float(np.hypot(sigs["158"], sigs["213"])),
                   m158=mags["158"], m213=mags["213"], m158a=magsa["158"], m213a=magsa["213"],
                   Ca=magsa["158"] - magsa["213"], sigma_Ca=float(np.hypot(sigsa["158"], sigsa["213"])))
        rows.append(rec)
    return pd.DataFrame(rows)

def evaluate_gates(C, sC, Ca, sCa, dates=None, sigma_csrc=np.nan,
                   C_odd=None, C_even=None):
    """Frozen gates A1-A6 (+A7 if split colours given). Arrays equally sized,
    epochs in date order. Returns dict with statistics and boolean flags."""
    C = np.asarray(C, float); sC = np.asarray(sC, float)
    Ca = np.asarray(Ca, float); sCa = np.asarray(sCa, float)
    n = len(C)
    out = dict(n_epochs=int(n))
    if n < 5 or not np.all(np.isfinite(C)):
        out.update(D=np.nan, sigD=np.nan, chi2red=np.nan, top2bot2=np.nan,
                   A1=False, A2=False, A3=False, A4=False, A5=False, A6=False, A7=False)
        return out
    imax = int(np.argmax(C)); imin = int(np.argmin(C))
    D = float(C[imax] - C[imin])
    sigD = float(np.hypot(sC[imax], sC[imin]))
    order = np.argsort(C)
    bot2 = order[:2]; top2 = order[-2:]
    t2b2 = float(C[top2].mean() - C[bot2].mean())
    sig_t2b2 = float(np.sqrt((sC[top2] ** 2).sum() / 4 + (sC[bot2] ** 2).sum() / 4))
    w = 1.0 / np.maximum(sC, 1e-6) ** 2
    wmean = float((w * C).sum() / w.sum())
    chi2red = float((w * (C - wmean) ** 2).sum() / max(n - 1, 1))
    # aper02 at psf-selected extremes
    Da = float(Ca.max() - Ca.min()) if np.all(np.isfinite(Ca)) else np.nan
    t2b2_a = float(Ca[top2].mean() - Ca[bot2].mean()) if np.all(np.isfinite(Ca)) else np.nan
    out.update(D=D, imax=imax, imin=imin, sigD=sigD, chi2red=chi2red,
               top2bot2=t2b2, sig_top2bot2=sig_t2b2, Da=Da, t2b2_a_at_psf=t2b2_a,
               Cmin=float(C[imin]), Cmax=float(C[imax]))
    out["A1"] = bool(D >= 0.20)
    out["A2"] = bool(D >= 6 * sigD)
    out["A3"] = bool(np.isfinite(sigma_csrc) and D >= 6 * float(sigma_csrc))
    out["A4"] = bool(t2b2 >= 0.15 and t2b2 >= 5 * sig_t2b2)
    out["A5"] = bool(chi2red >= 4.0)
    out["A6"] = bool(np.isfinite(Da) and Da >= 0.15 and np.isfinite(t2b2_a)
                     and np.sign(t2b2_a) == np.sign(t2b2) and abs(t2b2_a) >= 0.12)
    if C_odd is not None and C_even is not None:
        def halfstats(Ch):
            Ch = np.asarray(Ch, float)
            if np.sum(np.isfinite(Ch)) < 5: return (np.nan, np.nan)
            r = float(np.nanmax(Ch) - np.nanmin(Ch))
            dpm = float(np.nanmean(Ch[top2]) - np.nanmean(Ch[bot2]))
            return r, dpm
        r_odd, d_odd = halfstats(C_odd); r_even, d_even = halfstats(C_even)
        out.update(split_range_odd=r_odd, split_range_even=r_even,
                   split_diff_odd=d_odd, split_diff_even=d_even)
        out["A7"] = bool(r_odd >= 0.15 and r_even >= 0.15
                         and np.isfinite(d_odd) and np.isfinite(d_even)
                         and np.sign(d_odd) == np.sign(t2b2) and np.sign(d_even) == np.sign(t2b2)
                         and abs(d_odd) >= 0.10 and abs(d_even) >= 0.10)
    else:
        out["A7"] = False
    return out

def split_half_mags(det_sid, dates):
    """Per-half (odd/even repeat positions within date+filter) median mags.
    Returns dict half -> (m158 array, m213 array) aligned to dates, NaN where
    a half has <2 repeats in that filter-date (RULES A7)."""
    M = {0: {}, 1: {}}
    for (d, f), sub in det_sid.groupby(["date", "filt"]):
        sub = sub.sort_values("mjd_mid")
        fl = sub.psf_flux.values
        for h in (0, 1):
            sel = fl[h::2]
            sel = sel[np.isfinite(sel) & (sel > 0)]
            if len(sel) >= 2:
                M[h].setdefault(d, {})[f] = MAG0 - 2.5 * np.log10(float(np.median(sel)))
    out = {}
    for h in (0, 1):
        a158 = np.array([M[h].get(d, {}).get("f158", np.nan) for d in dates])
        a213 = np.array([M[h].get(d, {}).get("f213", np.nan) for d in dates])
        out[h] = (a158, a213)
    return out

def split_half_colours(det_sid, dates, medmag158=None):
    """Odd/even repeat-split epoch colours for one source.
    det_sid: detections of the source with date,filt,mjd_mid,psf_flux.
    Within each (date,filt), repeats ordered by mjd; odd indices (0-based even
    positions = 'odd' half label in RULES prose: first,third,...) vs even positions.
    Returns (C_odd, C_even) aligned to `dates` (NaN where a half lacks data)."""
    C = {0: {}, 1: {}}
    for (d, f), sub in det_sid.groupby(["date", "filt"]):
        sub = sub.sort_values("mjd_mid")
        fl = sub.psf_flux.values
        for h in (0, 1):
            sel = fl[h::2]
            sel = sel[np.isfinite(sel) & (sel > 0)]
            if len(sel) >= 2:  # RULES A7: <2 repeats in a half -> epoch dropped in that half
                C[h].setdefault(d, {})[f] = MAG0 - 2.5 * np.log10(float(np.median(sel)))
    out = []
    for h in (0, 1):
        arr = []
        for d in dates:
            dd = C[h].get(d, {})
            arr.append(dd["f158"] - dd["f213"] if ("f158" in dd and "f213" in dd) else np.nan)
        out.append(np.array(arr, float))
    return out[0], out[1]

def source_repeat_floor(det_sid):
    """Source's own repeat floor sigma_Csrc (epoch scale), RULES formula."""
    parts = []
    for f in ("f158", "f213"):
        devs = []; ns = []
        for d, sub in det_sid[det_sid.filt == f].groupby("date"):
            fl = sub.psf_flux.values; fl = fl[np.isfinite(fl) & (fl > 0)]
            if len(fl) >= 2:
                mg = MAG0 - 2.5 * np.log10(fl)
                devs.extend((mg - np.median(mg)).tolist()); ns.append(len(fl))
        if len(devs) >= 4 and ns:
            parts.append((robust_sigma(devs) / np.sqrt(float(np.median(ns)))) ** 2)
    if len(parts) == 2:
        return float(np.sqrt(sum(parts)))
    return np.nan
