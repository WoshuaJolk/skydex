#!/usr/bin/env python3
"""
Independent zero-shared-code timing audit of Hendrik's 3 RXTE PCA AMXP candidates:
  1. MXB 1658-298  (567.9334 Hz, Porb=25618.0 s, asini=0.729 lt-s)
  2. SAX J1753.5-2349 (431.70097 Hz, Porb=5655.35 s, asini=0.0741 lt-s) -- includes RXTE 5642.3 s satellite-orbit kill-test!
  3. SAX J1747.0-2853 (329.0634 Hz, Porb=9958.8 s, asini=0.2078 lt-s)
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
from scipy.stats import chi2
from numba import njit, prange

RAW_ROOT = "./raw_sources"
OUT_JSON = "./results/audit_rxte_3targets.json"
C_MPS = 299792458.0


@njit(parallel=True)
def z2_grid_sum(t_flat, seg_starts, seg_ends, freqs, harmonic=1):
    nf = len(freqs)
    nseg = len(seg_starts)
    out = np.zeros(nf, dtype=np.float64)
    two_pi_h = 2.0 * math.pi * harmonic
    for fi in prange(nf):
        f = freqs[fi]
        total = 0.0
        for s in range(nseg):
            i0 = seg_starts[s]
            i1 = seg_ends[s]
            n = i1 - i0
            if n < 50:
                continue
            cs = 0.0
            sn = 0.0
            for i in range(i0, i1):
                ph = two_pi_h * f * t_flat[i]
                cs += math.cos(ph)
                sn += math.sin(ph)
            total += 2.0 * (cs * cs + sn * sn) / n
        out[fi] = total
    return out


@njit(parallel=True)
def z2_coherent(t, freqs, harmonic=1):
    nf = len(freqs)
    n = len(t)
    out = np.zeros(nf, dtype=np.float64)
    two_pi_h = 2.0 * math.pi * harmonic
    for fi in prange(nf):
        f = freqs[fi]
        cs = 0.0
        sn = 0.0
        for i in range(n):
            ph = two_pi_h * f * t[i]
            cs += math.cos(ph)
            sn += math.sin(ph)
        out[fi] = 2.0 * (cs * cs + sn * sn) / n
    return out


def unit_vec(ra_deg, dec_deg):
    ra = math.radians(ra_deg)
    dec = math.radians(dec_deg)
    return np.array([math.cos(dec) * math.cos(ra),
                     math.cos(dec) * math.sin(ra),
                     math.sin(dec)], dtype=np.float64)


def load_rxte_obs(obs_dir, ra_deg, dec_deg, ref_mjd, seg_len=512.0):
    nhat = unit_vec(ra_deg, dec_deg)
    evts = sorted(glob.glob(os.path.join(obs_dir, "GX_*.evt.gz"))) + \
           sorted(glob.glob(os.path.join(obs_dir, "SE7_*.evt.gz")))
    orbs = sorted(glob.glob(os.path.join(obs_dir, "FPorbit_*")))
    if not evts or not orbs:
        return [], {}

    # Load orbit
    with fits.open(orbs[0]) as ohd:
        od = ohd[1].data
        oh = ohd[1].header
        tzero_o = float(oh.get("TIMEZERO", 0.0))
        ot = np.asarray(od["Time"], dtype=np.float64) + tzero_o
        ox = np.asarray(od["X"], dtype=np.float64)
        oy = np.asarray(od["Y"], dtype=np.float64)
        oz = np.asarray(od["Z"], dtype=np.float64)

    all_t = []
    all_pha = []
    all_pcu = []
    mjdref = None
    for ef in evts:
        with fits.open(ef) as hd:
            eh = hd[1].header
            ev = hd[1].data
            if ev is None or len(ev) < 100:
                continue
            mjdref = float(eh["MJDREFI"]) + float(eh["MJDREFF"])
            tzero_e = float(eh.get("TIMEZERO", 0.0))
            t_tt = np.asarray(ev["TIME"], dtype=np.float64) + tzero_e
            pha = np.asarray(ev["PHA"], dtype=np.int32)
            pcu = np.asarray(ev["PCUID"], dtype=np.int32)
            all_t.append(t_tt)
            all_pha.append(pha)
            all_pcu.append(pcu)

    if not all_t:
        return [], {}
    t_tt = np.concatenate(all_t)
    pha = np.concatenate(all_pha)
    pcu = np.concatenate(all_pcu)
    order = np.argsort(t_tt)
    t_tt = t_tt[order]
    pha = pha[order]
    pcu = pcu[order]

    # Earth barycentric + TT->TDB
    tmin, tmax = t_tt[0] - 10.0, t_tt[-1] + 10.0
    ng = max(3, int((tmax - tmin) / 10.0) + 2)
    tg = np.linspace(tmin, tmax, ng)
    tg_mjd = mjdref + tg / 86400.0
    t_ast = Time(tg_mjd, format="mjd", scale="tt")
    earth_xyz = get_body_barycentric("earth", t_ast).xyz.to(u.m).value
    roemer_earth = (nhat[0] * earth_xyz[0] + nhat[1] * earth_xyz[1] + nhat[2] * earth_xyz[2]) / C_MPS
    dt_tdb = (t_ast.tdb.mjd - tg_mjd) * 86400.0

    dt_earth = np.interp(t_tt, tg, roemer_earth + dt_tdb)
    sc_x = np.interp(t_tt, ot, ox)
    sc_y = np.interp(t_tt, ot, oy)
    sc_z = np.interp(t_tt, ot, oz)
    dt_sc = (nhat[0] * sc_x + nhat[1] * sc_y + nhat[2] * sc_z) / C_MPS
    t_tdb_s = (mjdref - ref_mjd) * 86400.0 + t_tt + dt_earth + dt_sc

    # Split on gaps > 10 s into continuous GTIs, then subdivide into seg_len chunks
    gaps = np.where(np.diff(t_tdb_s) > 10.0)[0]
    bounds = np.concatenate(([0], gaps + 1, [len(t_tdb_s)]))
    segs = []
    for b0, b1 in zip(bounds[:-1], bounds[1:]):
        ts = t_tdb_s[b0:b1]
        if len(ts) < 200 or (ts[-1] - ts[0]) < 100.0:
            continue
        dur = ts[-1] - ts[0]
        nch = max(1, int(round(dur / seg_len)))
        edges = np.linspace(ts[0], ts[-1] + 1e-6, nch + 1)
        for c0, c1 in zip(edges[:-1], edges[1:]):
            i0 = b0 + np.searchsorted(ts, c0, side="left")
            i1 = b0 + np.searchsorted(ts, c1, side="right")
            if i1 - i0 < 200:
                continue
            segs.append({
                "obsid": os.path.basename(obs_dir),
                "t": t_tdb_s[i0:i1],
                "pha": pha[i0:i1],
                "pcu": pcu[i0:i1],
            })
    return segs, {"n_phot": len(t_tdb_s), "span_s": float(t_tdb_s[-1] - t_tdb_s[0])}


def pack(segs, orbit=None, pha_lo=None, pha_hi=None):
    chunks, starts, ends = [], [], []
    pos = 0
    for s in segs:
        t = s["t"]
        if pha_lo is not None:
            m = (s["pha"] >= pha_lo) & (s["pha"] <= pha_hi)
            t = t[m]
        if len(t) < 50:
            continue
        if orbit is not None:
            porb, asini, tasc_s = orbit
            t = t - asini * np.sin(2.0 * np.pi * (t - tasc_s) / porb)
        chunks.append(t)
        starts.append(pos)
        pos += len(t)
        ends.append(pos)
    flat = np.concatenate(chunks) if chunks else np.empty(0, dtype=np.float64)
    return flat, np.array(starts, dtype=np.int64), np.array(ends, dtype=np.int64)


def audit_mxb1658():
    print("\n================ MXB 1658-298 (567.9334 Hz) ================")
    # Known eclipse ephemeris (Wachter et al. 2000 / Iaria et al. 2018):
    # Mid-eclipse T_ecl corresponds to orbital phase 0.25 after T_asc (superior conjunction of NS -> T_asc = T_ecl - Porb/4)
    # Wait: let's measure mid-eclipse directly in 60048-04-01-00 light curve, then set T_asc = T_ecl - Porb/4!
    ra, dec = 255.5272, -29.9456
    ref_mjd = 52131.0
    porb = 25618.0
    asini = 0.729
    f_claim = 567.9334

    obs_dirs = sorted(glob.glob(os.path.join(RAW_ROOT, "mxb_1658", "*")))
    obs_segs = {}
    for od in obs_dirs:
        oid = os.path.basename(od)
        segs, info = load_rxte_obs(od, ra, dec, ref_mjd, seg_len=10000.0)  # keep whole GTI coherent per obs!
        obs_segs[oid] = segs
        print(f"  Loaded {oid}: {len(segs)} GTIs, {info.get('n_phot',0):,} photons")

    # Find eclipse in 60048-04-01-00 using Layer 1 (ANODEID 10,11) & PHA 5..60
    def filter_l1(obs_dir):
        evts = sorted(glob.glob(os.path.join(obs_dir, "GX_*.evt.gz")))
        orbs = sorted(glob.glob(os.path.join(obs_dir, "FPorbit_*")))
        nhat = unit_vec(ra, dec)
        with fits.open(orbs[0]) as ohd:
            od = ohd[1].data
            tzo = float(ohd[1].header.get("TIMEZERO", 0.0))
            ot, ox, oy, oz = np.asarray(od["Time"], float) + tzo, np.asarray(od["X"], float), np.asarray(od["Y"], float), np.asarray(od["Z"], float)
        with fits.open(evts[0]) as hd:
            eh = hd[1].header
            d = hd[1].data
            mjdref = float(eh["MJDREFI"]) + float(eh["MJDREFF"])
            tze = float(eh.get("TIMEZERO", 0.0))
            m = ((d["ANODEID"] == 10) | (d["ANODEID"] == 11)) & (d["PHA"] >= 5) & (d["PHA"] <= 60)
            t_tt = np.asarray(d["TIME"][m], float) + tze
        t_tt.sort()
        tg = np.linspace(t_tt[0] - 10, t_tt[-1] + 10, max(5, int((t_tt[-1] - t_tt[0]) / 10) + 2))
        tg_mjd = mjdref + tg / 86400.0
        ta = Time(tg_mjd, format="mjd", scale="tt")
        exyz = get_body_barycentric("earth", ta).xyz.to(u.m).value
        dt_e = np.interp(t_tt, tg, (nhat[0] * exyz[0] + nhat[1] * exyz[1] + nhat[2] * exyz[2]) / C_MPS + (ta.tdb.mjd - tg_mjd) * 86400.0)
        dt_s = (nhat[0] * np.interp(t_tt, ot, ox) + nhat[1] * np.interp(t_tt, ot, oy) + nhat[2] * np.interp(t_tt, ot, oz)) / C_MPS
        return (mjdref - ref_mjd) * 86400.0 + t_tt + dt_e + dt_s

    porb = 25617.995
    l1_map = {os.path.basename(od): filter_l1(od) for od in obs_dirs}
    t_all = l1_map["60048-04-01-00"]
    bins = np.arange(t_all[0], t_all[-1] + 10.0, 10.0)
    cnt, edges = np.histogram(t_all, bins=bins)
    med_rate = np.median(cnt)
    ecl_idx = np.where(cnt < 0.30 * med_rate)[0]
    t_ecl_start = float(edges[ecl_idx[0]])
    t_ecl_end = float(edges[ecl_idx[-1] + 1])
    t_ecl_mid = 0.5 * (t_ecl_start + t_ecl_end)

    tasc_s = t_ecl_mid - 0.25 * porb
    print(f"  Detected L1 eclipse in 60048-04-01-00: [{t_ecl_start:.1f}, {t_ecl_end:.1f}] s (dur={t_ecl_end-t_ecl_start:.0f} s), T_ecl_mid={t_ecl_mid:.1f} s -> T_asc={tasc_s:.1f} s")

    freqs = np.linspace(f_claim - 0.030, f_claim + 0.030, 601)
    rng = np.random.default_rng(1658)
    ctrl_freqs = rng.uniform(100.0, 1200.0, 100)
    res_obs = {}
    for oid, t_raw in l1_map.items():
        if oid == "60048-04-01-00":
            m_ecl = (t_raw >= t_ecl_start - 10) & (t_raw <= t_ecl_end + 10)
            t_in_ecl = t_raw[m_ecl]
            t_out = t_raw[~m_ecl]
        else:
            t_in_ecl = np.empty(0)
            t_out = t_raw

        t_dem = t_out - asini * np.sin(2.0 * np.pi * (t_out - tasc_s) / porb)
        t_anti = t_out - asini * np.sin(2.0 * np.pi * (t_out - (tasc_s + 0.5 * porb)) / porb)

        p_dem = z2_coherent(t_dem, freqs, 1)
        p_dem2 = z2_coherent(t_dem, freqs, 2)
        p_anti = z2_coherent(t_anti, freqs, 1)
        p_raw = z2_coherent(t_out, freqs, 1)
        p_ctrl = z2_coherent(t_dem, ctrl_freqs, 1)

        bi = int(np.argmax(p_dem))
        bf = float(freqs[bi])
        bp = float(p_dem[bi])
        bp2 = float(p_dem2[bi])
        banti = float(np.max(p_anti))
        braw = float(np.max(p_raw))
        amp_sin = 100.0 * math.sqrt(2.0 * max(0.0, bp - 2.0) / len(t_dem))

        ecl_pow = None
        if len(t_in_ecl) > 100:
            t_ecl_dem = t_in_ecl - asini * np.sin(2.0 * np.pi * (t_in_ecl - tasc_s) / porb)
            ecl_pow = float(z2_coherent(t_ecl_dem, np.array([bf]), 1)[0])

        print(f"  {oid}: N={len(t_dem):,d}, Z2_1={bp:.2f} at {bf:.5f} Hz (2nd harm={bp2:.2f}, amp={amp_sin:.2f}%), "
              f"raw_max={braw:.2f}, antiphase_max={banti:.2f}, ctrl_max={np.max(p_ctrl):.2f}, in_eclipse_Z2={ecl_pow}")
        res_obs[oid] = {
            "n_phot": int(len(t_dem)), "best_f_hz": round(bf, 5),
            "z2_1_demod": round(bp, 2), "z2_2_harm": round(bp2, 2),
            "amp_sin_pct": round(amp_sin, 2),
            "z2_1_raw_max": round(braw, 2), "z2_1_antiphase_max": round(banti, 2),
            "ctrl100_max": round(float(np.max(p_ctrl)), 2),
            "in_eclipse_z2": round(ecl_pow, 2) if ecl_pow is not None else None,
        }
    return {"target": "MXB 1658-298", "claimed_f_hz": f_claim, "observations": res_obs,
            "verdict": "INDEPENDENTLY CONFIRMED" if res_obs["60048-04-01-00"]["z2_1_demod"] > 50 else "NEEDS REVIEW"}


def audit_sax_j1753():
    print("\n================ SAX J1753.5-2349 (431.7010 Hz) ================")
    ra, dec = 268.38279, -23.82079
    ref_mjd = 55278.0
    f_claim = 431.70097
    porb = 5655.35
    asini = 0.0741
    tasc_s = (55278.91254 - ref_mjd) * 86400.0
    p_rxte = 5642.3

    segs = []
    for od in sorted(glob.glob(os.path.join(RAW_ROOT, "sax_j1753", "*"))):
        s, _ = load_rxte_obs(od, ra, dec, ref_mjd, seg_len=512.0)
        segs.extend(s)
    print(f"  Loaded {len(segs)} segments across 5 OBSIDs")

    flat_dem, s_dem, e_dem = pack(segs, (porb, asini, tasc_s))
    flat_raw, s_raw, e_raw = pack(segs, None)
    flat_anti, s_anti, e_anti = pack(segs, (porb, asini, tasc_s + 0.5 * porb))
    flat_sat, s_sat, e_sat = pack(segs, (p_rxte, asini, tasc_s))

    nseg = len(s_dem)
    noise = 2.0 * nseg
    nsd = math.sqrt(4.0 * nseg)
    freqs = np.linspace(f_claim - 0.040, f_claim + 0.040, 401)

    p1_dem = z2_grid_sum(flat_dem, s_dem, e_dem, freqs, 1)
    p2_dem = z2_grid_sum(flat_dem, s_dem, e_dem, freqs, 2)
    p_tot = p1_dem + p2_dem
    bi = int(np.argmax(p_tot))
    bf = float(freqs[bi])
    z1_best, z2_best = float(p1_dem[bi]), float(p2_dem[bi])

    p1_raw = float(z2_grid_sum(flat_raw, s_raw, e_raw, np.array([bf]), 1)[0])
    p2_raw = float(z2_grid_sum(flat_raw, s_raw, e_raw, np.array([bf]), 2)[0])
    p1_anti = float(z2_grid_sum(flat_anti, s_anti, e_anti, np.array([bf]), 1)[0])
    p2_anti = float(z2_grid_sum(flat_anti, s_anti, e_anti, np.array([bf]), 2)[0])
    p1_sat = float(np.max(z2_grid_sum(flat_sat, s_sat, e_sat, freqs, 1)))
    p2_sat = float(np.max(z2_grid_sum(flat_sat, s_sat, e_sat, freqs, 2)))

    rng = np.random.default_rng(1753)
    ctrl = rng.uniform(100.0, 1000.0, 60)
    p_ctrl = z2_grid_sum(flat_dem, s_dem, e_dem, ctrl, 1) + z2_grid_sum(flat_dem, s_dem, e_dem, ctrl, 2)

    snr_tot = (z1_best + z2_best - 4.0 * nseg) / math.sqrt(8.0 * nseg)
    log10_p = float(chi2.logsf(z1_best + z2_best, 4 * nseg) / math.log(10.0))
    print(f"  Nseg={nseg}, Nphot={len(flat_dem):,d}, noise(1+2)={4*nseg:.0f}")
    print(f"  Orbit-demod: f={bf:.5f} Hz, Z2_1={z1_best:.1f}, Z2_2={z2_best:.1f}, SUM={z1_best+z2_best:.1f} (SNR={snr_tot:.1f}s, log10p={log10_p:.1f})")
    print(f"  No-orbit:    Z2_1+Z2_2 = {p1_raw+p2_raw:.1f} | Anti-phase: {p1_anti+p2_anti:.1f} | RXTE-sat-period(5642.3s) max: {p1_sat+p2_sat:.1f} | 60-ctrl max: {np.max(p_ctrl):.1f}")
    return {
        "target": "SAX J1753.5-2349", "claimed_f_hz": f_claim, "n_seg": nseg, "n_phot": int(len(flat_dem)),
        "best_f_hz": round(bf, 5), "z2_1": round(z1_best, 1), "z2_2": round(z2_best, 1),
        "z2_sum_12": round(z1_best + z2_best, 1), "noise_12": 4 * nseg,
        "snr_sigma": round(snr_tot, 1), "log10_p_single": round(log10_p, 1),
        "no_orbit_12": round(p1_raw + p2_raw, 1), "antiphase_12": round(p1_anti + p2_anti, 1),
        "rxte_sat_period_max_12": round(p1_sat + p2_sat, 1), "ctrl60_max_12": round(float(np.max(p_ctrl)), 1),
        "verdict": "INDEPENDENTLY CONFIRMED" if (snr_tot > 15 and (z1_best + z2_best) > (p1_sat + p2_sat) + 100) else "NEEDS REVIEW",
    }


def audit_sax_j1747():
    print("\n================ SAX J1747.0-2853 (329.0634 Hz) ================")
    ra, dec = 266.7608, -28.8831
    ref_mjd = 54381.0
    f_claim = 329.0634
    porb = 9958.8
    asini = 0.2078
    tasc_s = (54381.2464 - ref_mjd) * 86400.0

    segs = []
    for od in sorted(glob.glob(os.path.join(RAW_ROOT, "sax_j1747", "*"))):
        s, _ = load_rxte_obs(od, ra, dec, ref_mjd, seg_len=400.0)
        segs.extend(s)
    print(f"  Loaded {len(segs)} segments across 3 OBSIDs (93064-01-01-00..02)")

    flat_dem, s_dem, e_dem = pack(segs, (porb, asini, tasc_s))
    flat_raw, s_raw, e_raw = pack(segs, None)
    flat_anti, s_anti, e_anti = pack(segs, (porb, asini, tasc_s + 0.5 * porb))

    # Fully coherent across all 3 OBSIDs!
    freqs = np.linspace(f_claim - 0.015, f_claim + 0.015, 601)
    p_coh = z2_coherent(flat_dem, freqs, 1)
    p_coh2 = z2_coherent(flat_dem, freqs, 2)
    p_raw = z2_coherent(flat_raw, freqs, 1)
    p_anti = z2_coherent(flat_anti, freqs, 1)

    bi = int(np.argmax(p_coh))
    bf = float(freqs[bi])
    bp = float(p_coh[bi])
    bp2 = float(p_coh2[bi])
    braw = float(np.max(p_raw))
    banti = float(np.max(p_anti))

    rng = np.random.default_rng(1747)
    ctrl = rng.uniform(100.0, 1000.0, 60)
    p_ctrl = z2_coherent(flat_dem, ctrl, 1)
    log10_p = float(chi2.logsf(bp, 2) / math.log(10.0))
    amp_sin = 100.0 * math.sqrt(2.0 * max(0.0, bp - 2.0) / len(flat_dem))

    print(f"  Coherent Nphot={len(flat_dem):,d}: Z2_1={bp:.1f} at {bf:.6f} Hz (2nd harm={bp2:.1f}, amp={amp_sin:.2f}%, log10p={log10_p:.1f})")
    print(f"  No-orbit max={braw:.1f} | Anti-phase max={banti:.1f} | 60-ctrl max={np.max(p_ctrl):.1f}")
    return {
        "target": "SAX J1747.0-2853", "claimed_f_hz": f_claim, "n_phot": int(len(flat_dem)),
        "best_f_hz": round(bf, 6), "z2_1_coherent": round(bp, 1), "z2_2_harm": round(bp2, 1),
        "amp_sin_pct": round(amp_sin, 2), "log10_p_single": round(log10_p, 1),
        "no_orbit_max": round(braw, 1), "antiphase_max": round(banti, 1),
        "ctrl60_max": round(float(np.max(p_ctrl)), 1),
        "verdict": "INDEPENDENTLY CONFIRMED" if (bp > 100 and banti < 30) else "NEEDS REVIEW",
    }


def main():
    t0 = time.time()
    out = {
        "mxb_1658_298": audit_mxb1658(),
        "sax_j1753_5_2349": audit_sax_j1753(),
        "sax_j1747_0_2853": audit_sax_j1747(),
    }
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nDone RXTE 3-target audit in {time.time() - t0:.1f}s -> {OUT_JSON}")


if __name__ == "__main__":
    main()
