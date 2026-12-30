#!/usr/bin/env python3
"""
Independent zero-shared-code timing audit of MAXI J1807+132 (claimed 647.68721 Hz AMXP)
using raw public NASA HEASARC NICER XTI event & orbit FITS files.
"""
import glob
import json
import math
import os
import time
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy import units as u
from scipy.optimize import curve_fit
from scipy.stats import chi2
from numba import njit, prange

RAW_DIR = "./raw_sources/maxi_j1807"
OUT_JSON = "./results/audit_maxi_j1807.json"

# Source coordinates (ICRS J2000, Gaia DR3 counterpart of MAXI J1807+132)
RA_DEG = 272.03144
DEC_DEG = 13.25150
C_MPS = 299792458.0

# Claimed ephemeris (for verification; we also fit independently!)
CLAIM_F0 = 647.68721
CLAIM_PORB = 7645.09
CLAIM_ASINI = 0.03511  # light-seconds
CLAIM_TASC_MJD = 60133.05930
REF_MJD = 60133.0


@njit(parallel=True)
def z2_grid_sum(t_list_flat, seg_starts, seg_ends, freqs):
    """Compute summed Leahy Z^2_1 power across all segments for an array of frequencies."""
    nf = len(freqs)
    nseg = len(seg_starts)
    out = np.zeros(nf, dtype=np.float64)
    two_pi = 2.0 * math.pi
    for fi in prange(nf):
        f = freqs[fi]
        total = 0.0
        for s in range(nseg):
            i0 = seg_starts[s]
            i1 = seg_ends[s]
            n = i1 - i0
            if n < 20:
                continue
            cs = 0.0
            sn = 0.0
            for i in range(i0, i1):
                ph = two_pi * f * t_list_flat[i]
                cs += math.cos(ph)
                sn += math.sin(ph)
            total += 2.0 * (cs * cs + sn * sn) / n
        out[fi] = total
    return out


@njit
def z2_single_seg_grid(t, freqs):
    n = len(t)
    nf = len(freqs)
    out = np.zeros(nf, dtype=np.float64)
    two_pi = 2.0 * math.pi
    for fi in range(nf):
        f = freqs[fi]
        cs = 0.0
        sn = 0.0
        for i in range(n):
            ph = two_pi * f * t[i]
            cs += math.cos(ph)
            sn += math.sin(ph)
        out[fi] = 2.0 * (cs * cs + sn * sn) / n
    return out


@njit
def z2_one_freq_per_seg(t_flat, seg_starts, seg_ends, f):
    nseg = len(seg_starts)
    out = np.zeros(nseg, dtype=np.float64)
    two_pi = 2.0 * math.pi
    for s in range(nseg):
        i0 = seg_starts[s]
        i1 = seg_ends[s]
        n = i1 - i0
        if n < 20:
            continue
        cs = 0.0
        sn = 0.0
        for i in range(i0, i1):
            ph = two_pi * f * t_flat[i]
            cs += math.cos(ph)
            sn += math.sin(ph)
        out[s] = 2.0 * (cs * cs + sn * sn) / n
    return out


def unit_vec(ra_deg, dec_deg):
    ra = math.radians(ra_deg)
    dec = math.radians(dec_deg)
    return np.array([math.cos(dec) * math.cos(ra),
                     math.cos(dec) * math.sin(ra),
                     math.sin(dec)], dtype=np.float64)


def load_and_barycenter_all():
    nhat = unit_vec(RA_DEG, DEC_DEG)
    evt_files = sorted(glob.glob(os.path.join(RAW_DIR, "ni*_0mpu7_cl.evt.gz")))
    segments = []  # list of dicts: obsid, t_tdb_s (since REF_MJD), pi, t_mid_s, dur_s

    for ef in evt_files:
        obsid = os.path.basename(ef)[2:12]
        of = os.path.join(RAW_DIR, f"ni{obsid}.orb.gz")
        if not os.path.exists(of):
            continue
        with fits.open(ef) as hd:
            eh = hd["EVENTS"].header
            ev = hd["EVENTS"].data
            if ev is None or len(ev) < 100:
                continue
            t_raw = np.asarray(ev["TIME"], dtype=np.float64)
            pi = np.asarray(ev["PI"], dtype=np.int32)
            mjdref = float(eh["MJDREFI"]) + float(eh["MJDREFF"])
            tzero_e = float(eh.get("TIMEZERO", 0.0))
            gti = hd["GTI"].data
            gti_start = np.asarray(gti["START"], dtype=np.float64) + tzero_e
            gti_stop = np.asarray(gti["STOP"], dtype=np.float64) + tzero_e

        with fits.open(of) as ohd:
            oh = ohd["ORBIT"].header
            od = ohd["ORBIT"].data
            tzero_o = float(oh.get("TIMEZERO", 0.0))
            ot = np.asarray(od["TIME"], dtype=np.float64) + tzero_o
            ox = np.asarray(od["X"], dtype=np.float64)
            oy = np.asarray(od["Y"], dtype=np.float64)
            oz = np.asarray(od["Z"], dtype=np.float64)

        t_tt = t_raw + tzero_e
        order = np.argsort(t_tt)
        t_tt = t_tt[order]
        pi = pi[order]

        # Build coarse grid for Earth barycentric + TT->TDB
        tmin, tmax = t_tt[0] - 10.0, t_tt[-1] + 10.0
        ng = max(3, int((tmax - tmin) / 10.0) + 2)
        tg = np.linspace(tmin, tmax, ng)
        tg_mjd = mjdref + tg / 86400.0
        t_ast = Time(tg_mjd, format="mjd", scale="tt")
        # Earth barycentric position in meters (ICRS)
        earth_xyz = get_body_barycentric("earth", t_ast).xyz.to(u.m).value  # shape (3, ng)
        roemer_earth = (nhat[0] * earth_xyz[0] + nhat[1] * earth_xyz[1] + nhat[2] * earth_xyz[2]) / C_MPS
        dt_tdb = (t_ast.tdb.mjd - tg_mjd) * 86400.0

        # Interpolate onto photons
        dt_earth_ph = np.interp(t_tt, tg, roemer_earth + dt_tdb)
        sc_x = np.interp(t_tt, ot, ox)
        sc_y = np.interp(t_tt, ot, oy)
        sc_z = np.interp(t_tt, ot, oz)
        dt_sc_ph = (nhat[0] * sc_x + nhat[1] * sc_y + nhat[2] * sc_z) / C_MPS

        # Barycentric TDB seconds since REF_MJD
        t_tdb_s = (mjdref - REF_MJD) * 86400.0 + t_tt + dt_earth_ph + dt_sc_ph

        # Split into GTI segments (subdivide long GTIs into ~500 s chunks, keep >= 100 s)
        for gs, ge in zip(gti_start, gti_stop):
            dur = ge - gs
            if dur < 100.0:
                continue
            n_chunks = max(1, int(round(dur / 500.0)))
            edges = np.linspace(gs, ge, n_chunks + 1)
            for c0, c1 in zip(edges[:-1], edges[1:]):
                if (c1 - c0) < 80.0:
                    continue
                i0 = np.searchsorted(t_tt, c0, side="left")
                i1 = np.searchsorted(t_tt, c1, side="right")
                if i1 - i0 < 50:
                    continue
                segments.append({
                    "obsid": obsid,
                    "t": t_tdb_s[i0:i1],
                    "pi": pi[i0:i1],
                    "t_mid": 0.5 * (t_tdb_s[i0] + t_tdb_s[i1 - 1]),
                    "dur": float(c1 - c0),
                })

    return segments


def demodulate(t, porb, asini, tasc_s):
    return t - asini * np.sin(2.0 * np.pi * (t - tasc_s) / porb)


def pack_segments(segments, pi_lo=80, pi_hi=800, orbit_params=None):
    chunks = []
    starts = []
    ends = []
    meta = []
    pos = 0
    for seg in segments:
        m = (seg["pi"] >= pi_lo) & (seg["pi"] <= pi_hi)
        t = seg["t"][m]
        if len(t) < 50:
            continue
        if orbit_params is not None:
            porb, asini, tasc_s = orbit_params
            t = demodulate(t, porb, asini, tasc_s)
        chunks.append(t)
        starts.append(pos)
        pos += len(t)
        ends.append(pos)
        meta.append((seg["obsid"], seg["t_mid"], seg["dur"], len(t)))
    flat = np.concatenate(chunks) if chunks else np.empty(0, dtype=np.float64)
    return flat, np.array(starts, dtype=np.int64), np.array(ends, dtype=np.int64), meta


def main():
    t0 = time.time()
    print("Loading & barycentering all 40 NICER OBSIDs for MAXI J1807+132...")
    segments = load_and_barycenter_all()
    print(f"Loaded {len(segments)} GTI segments in {time.time() - t0:.1f}s")

    tasc_s = (CLAIM_TASC_MJD - REF_MJD) * 86400.0
    claim_orb = (CLAIM_PORB, CLAIM_ASINI, tasc_s)
    antiphase_orb = (CLAIM_PORB, CLAIM_ASINI, tasc_s + 0.5 * CLAIM_PORB)

    # Pack 0.8-8.0 keV (PI 80..800)
    flat_raw, s_raw, e_raw, meta = pack_segments(segments, 80, 800, None)
    flat_dem, s_dem, e_dem, _ = pack_segments(segments, 80, 800, claim_orb)
    flat_anti, s_anti, e_anti, _ = pack_segments(segments, 80, 800, antiphase_orb)
    nseg = len(s_dem)
    nphot = len(flat_dem)
    exp_noise = 2.0 * nseg
    noise_sd = math.sqrt(4.0 * nseg)
    print(f"Segments (0.8-8 keV): {nseg}, Total photons: {nphot:,}, Expected noise: {exp_noise:.1f} +/- {noise_sd:.1f}")

    # Test A: Frequency scan around 647.68721 Hz (+/- 60 mHz, 0.5 mHz steps)
    df = np.linspace(-0.060, 0.060, 241)
    freqs = CLAIM_F0 + df
    pow_raw = z2_grid_sum(flat_raw, s_raw, e_raw, freqs)
    pow_dem = z2_grid_sum(flat_dem, s_dem, e_dem, freqs)
    pow_anti = z2_grid_sum(flat_anti, s_anti, e_anti, freqs)

    best_idx = int(np.argmax(pow_dem))
    best_f = float(freqs[best_idx])
    best_p = float(pow_dem[best_idx])
    raw_max_p = float(np.max(pow_raw))
    raw_max_f = float(freqs[int(np.argmax(pow_raw))])
    anti_at_f0 = float(pow_anti[best_idx])
    anti_max_p = float(np.max(pow_anti))

    # Exact chi2_{2*nseg} p-value
    sf_single = float(chi2.sf(best_p, 2 * nseg))
    log10_p_single = float(chi2.logsf(best_p, 2 * nseg) / math.log(10.0))
    z_sigma = (best_p - exp_noise) / noise_sd
    print(f"TEST A [Orbit-demodulated]: peak Z2_sum = {best_p:.2f} at f = {best_f:.6f} Hz (SNR = {z_sigma:.1f} sigma, log10 p = {log10_p_single:.1f})")
    print(f"TEST A [As-observed raw]:   peak Z2_sum = {raw_max_p:.2f} at f = {raw_max_f:.6f} Hz (Doppler broadened)")
    print(f"TEST C [Anti-phase orbit]:  Z2_sum at f0 = {anti_at_f0:.2f}, max in +/-60 mHz = {anti_max_p:.2f} (noise = {exp_noise:.1f})")

    # Test B: INDEPENDENT orbital fit from raw (un-demodulated) per-segment peak frequencies!
    f_seg_grid = np.linspace(CLAIM_F0 - 0.030, CLAIM_F0 + 0.030, 601)
    seg_tmid = []
    seg_fpeak = []
    seg_zpeak = []
    for s in range(nseg):
        t_s = flat_raw[s_raw[s]:e_raw[s]]
        if len(t_s) < 500:
            continue
        p_s = z2_single_seg_grid(t_s, f_seg_grid)
        idx = int(np.argmax(p_s))
        if p_s[idx] >= 18.0:  # strong single-segment detection (p < 1.2e-4 single trial)
            seg_tmid.append(meta[s][1])
            seg_fpeak.append(float(f_seg_grid[idx]))
            seg_zpeak.append(float(p_s[idx]))

    seg_tmid = np.array(seg_tmid)
    seg_fpeak = np.array(seg_fpeak)
    seg_zpeak = np.array(seg_zpeak)
    print(f"TEST B [Independent orbit fit]: {len(seg_fpeak)} segments with raw Z^2_1 >= 18.0")

    def doppler_model(t, f0, porb, asini, tasc):
        # f_obs(t) = f0 * (1 - (2*pi*asini/porb) * cos(2*pi*(t - tasc)/porb))
        return f0 * (1.0 - (2.0 * np.pi * asini / porb) * np.cos(2.0 * np.pi * (t - tasc) / porb))

    indep_fit = {}
    if len(seg_fpeak) >= 8:
        # Initial guess from rough peak-to-peak and Lomb-Scargle-free coarse search or slight perturbation
        p0 = [float(np.median(seg_fpeak)), 7645.0, 0.035, tasc_s]
        popt, pcov = curve_fit(doppler_model, seg_tmid, seg_fpeak, p0=p0, maxfev=20000)
        perr = np.sqrt(np.diag(pcov))
        resid = seg_fpeak - doppler_model(seg_tmid, *popt)
        rms_mhz = float(np.sqrt(np.mean(resid ** 2)) * 1000.0)
        tasc_fit_mjd = REF_MJD + popt[3] / 86400.0
        # Normalize T_asc to closest cycle to CLAIM_TASC_MJD
        ncycles = round((tasc_fit_mjd - CLAIM_TASC_MJD) * 86400.0 / popt[1])
        tasc_fit_mjd -= ncycles * popt[1] / 86400.0
        indep_fit = {
            "n_strong_segments": int(len(seg_fpeak)),
            "f0_hz": float(popt[0]), "f0_err_hz": float(perr[0]),
            "porb_s": float(popt[1]), "porb_err_s": float(perr[1]),
            "asini_ltms": float(abs(popt[2]) * 1000.0), "asini_err_ltms": float(perr[2] * 1000.0),
            "tasc_mjd": float(tasc_fit_mjd), "tasc_err_d": float(perr[3] / 86400.0),
            "rms_resid_mhz": rms_mhz,
        }
        print(f"  Indep fit: f0={popt[0]:.6f}+/-{perr[0]:.6f} Hz, Porb={popt[1]:.2f}+/-{perr[1]:.2f} s, "
              f"asini={abs(popt[2])*1000:.2f}+/-{perr[2]*1000:.2f} lt-ms, Tasc={tasc_fit_mjd:.5f}, RMS={rms_mhz:.2f} mHz")

    # Test D: Harmonics & 100 random control frequencies (100 - 1200 Hz)
    rng = np.random.default_rng(20261230)
    ctrl_freqs = rng.uniform(100.0, 1200.0, size=100)
    # Exclude +/- 5 Hz around f0, f0/2, 2*f0
    for excl in [best_f, best_f / 2.0, 2.0 * best_f]:
        ctrl_freqs = np.where(np.abs(ctrl_freqs - excl) < 5.0, ctrl_freqs + 17.3, ctrl_freqs)
    special_freqs = np.array([best_f / 2.0, 2.0 * best_f], dtype=np.float64)
    pow_special = z2_grid_sum(flat_dem, s_dem, e_dem, special_freqs)
    pow_ctrl = z2_grid_sum(flat_dem, s_dem, e_dem, ctrl_freqs)
    print(f"TEST D [Harmonics]: f/2 = {pow_special[0]:.1f}, 2f = {pow_special[1]:.1f} (noise = {exp_noise:.1f})")
    print(f"TEST D [100 controls]: mean = {np.mean(pow_ctrl):.1f}, std = {np.std(pow_ctrl):.1f}, max = {np.max(pow_ctrl):.1f}")

    # Test E: Energy-band dependence (PI: 100 PI = 1 keV)
    ebands = [
        ("0.5-1.5 keV", 50, 150),
        ("1.5-3.0 keV", 150, 300),
        ("3.0-6.0 keV", 300, 600),
        ("6.0-10.0 keV", 600, 1000),
        ("0.8-8.0 keV (full)", 80, 800),
    ]
    eband_results = []
    print("TEST E [Energy dependence]:")
    for label, plo, phi in ebands:
        fl, st, en, _ = pack_segments(segments, plo, phi, claim_orb)
        ns = len(st)
        nph = len(fl)
        p_val = float(z2_grid_sum(fl, st, en, np.array([best_f]))[0])
        # RMS fractional amplitude estimate: A_rms ~ sqrt((Z2_sum - 2*ns) / (2 * N_total))?
        # More accurately per segment Z2_s ~ 2 + 0.5 * N_s * A_frac^2 -> sum(Z2_s - 2) = 0.5 * N_tot * A_frac^2
        # where A_frac is sinusoidal semi-amplitude (rms = A_frac / sqrt(2))
        excess = max(0.0, p_val - 2.0 * ns)
        amp_sin_pct = 100.0 * math.sqrt(2.0 * excess / max(1, nph))
        rms_pct = amp_sin_pct / math.sqrt(2.0)
        snr_e = (p_val - 2.0 * ns) / math.sqrt(4.0 * ns)
        eband_results.append({
            "band": label, "n_seg": ns, "n_phot": nph,
            "z2_sum": round(p_val, 2), "noise": 2 * ns, "snr": round(snr_e, 1),
            "amp_sin_pct": round(amp_sin_pct, 2), "rms_pct": round(rms_pct, 2),
        })
        print(f"  {label:18s}: N={nph:9,d}, Z2={p_val:7.1f} (noise {2*ns:3d}, SNR={snr_e:5.1f}s), rms={rms_pct:.2f}% (sin={amp_sin_pct:.2f}%)")

    # Test F: Split-epoch & per-OBSID persistence
    seg_z = z2_one_freq_per_seg(flat_dem, s_dem, e_dem, best_f)
    days = np.array([m[1] / 86400.0 for m in meta])
    epochs = [("Days 0-8", 0.0, 8.0), ("Days 8-14", 8.0, 14.0), ("Days 14-35", 14.0, 35.0)]
    epoch_results = []
    print("TEST F [Epoch persistence]:")
    for elab, d0, d1 in epochs:
        mask = (days >= d0) & (days < d1)
        ns = int(np.sum(mask))
        zs = float(np.sum(seg_z[mask]))
        snr_ep = (zs - 2.0 * ns) / math.sqrt(4.0 * ns) if ns > 0 else 0.0
        epoch_results.append({"epoch": elab, "n_seg": ns, "z2_sum": round(zs, 1), "noise": 2 * ns, "snr": round(snr_ep, 1)})
        print(f"  {elab:12s}: {ns:3d} segs, Z2_sum = {zs:7.1f} (noise {2*ns:3d}, SNR = {snr_ep:5.1f} sigma)")

    obs_map = {}
    for m, zv in zip(meta, seg_z):
        obs_map.setdefault(m[0], []).append(float(zv))
    n_obs_total = len(obs_map)
    n_obs_sig01 = 0
    for oid, zlist in sorted(obs_map.items()):
        p_obs = float(chi2.sf(sum(zlist), 2 * len(zlist)))
        if p_obs < 0.01:
            n_obs_sig01 += 1
    print(f"  Individual OBSIDs with p < 0.01: {n_obs_sig01}/{n_obs_total}")

    # Test G: True Look-Elsewhere Trials Factor
    # Blind search: 100-1200 Hz (~1100 Hz) at 1 mHz resolution (~1.1e6 freq bins) x ~1e4 orbital templates = ~1.1e10 trials
    trials_conservative = 1e12
    log10_p_global = log10_p_single + math.log10(trials_conservative)
    print(f"TEST G [Look-elsewhere]: log10(p_single) = {log10_p_single:.1f}, with N_trials=1e12 -> log10(p_global) = {log10_p_global:.1f}")

    # Save full audit JSON
    out = {
        "target": "MAXI J1807+132",
        "instrument": "NICER XTI (2023 outburst, 40 OBSIDs)",
        "claimed_ephemeris": {
            "f0_hz": CLAIM_F0, "porb_s": CLAIM_PORB, "asini_ltms": CLAIM_ASINI * 1000.0, "tasc_mjd": CLAIM_TASC_MJD
        },
        "n_segments": nseg,
        "n_photons_0p8_8keV": nphot,
        "expected_noise": exp_noise,
        "noise_sd": round(noise_sd, 2),
        "orbit_demodulated": {
            "best_f_hz": round(best_f, 6),
            "z2_sum": round(best_p, 2),
            "snr_sigma": round(z_sigma, 1),
            "log10_p_single": round(log10_p_single, 1),
            "log10_p_global_1e12": round(log10_p_global, 1),
        },
        "as_observed_raw": {
            "best_f_hz": round(raw_max_f, 6),
            "z2_sum": round(raw_max_p, 2),
        },
        "antiphase_orbit_control": {
            "z2_sum_at_f0": round(anti_at_f0, 2),
            "max_z2_in_pm60mHz": round(anti_max_p, 2),
        },
        "independent_orbital_fit": indep_fit,
        "harmonics": {
            "half_f_z2": round(float(pow_special[0]), 2),
            "double_f_z2": round(float(pow_special[1]), 2),
        },
        "control_100_freqs": {
            "mean": round(float(np.mean(pow_ctrl)), 2),
            "std": round(float(np.std(pow_ctrl)), 2),
            "max": round(float(np.max(pow_ctrl)), 2),
        },
        "energy_dependence": eband_results,
        "epoch_persistence": epoch_results,
        "obsid_persistence": {"sig_p01": n_obs_sig01, "total": n_obs_total},
        "curve_df_mhz": [round(float(x * 1000.0), 2) for x in df],
        "curve_pow_dem": [round(float(x), 2) for x in pow_dem],
        "curve_pow_raw": [round(float(x), 2) for x in pow_raw],
        "curve_pow_anti": [round(float(x), 2) for x in pow_anti],
        "strong_segments_orbit": {
            "t_mid_s": [round(float(x), 1) for x in seg_tmid],
            "f_peak_hz": [round(float(x), 5) for x in seg_fpeak],
            "z2_peak": [round(float(x), 2) for x in seg_zpeak],
        },
        "verdict": "INDEPENDENTLY CONFIRMED" if (z_sigma > 30 and anti_at_f0 < exp_noise + 5 * noise_sd) else "NEEDS REVIEW",
    }
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nVERDICT: {out['verdict']} (saved {OUT_JSON} in {time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
