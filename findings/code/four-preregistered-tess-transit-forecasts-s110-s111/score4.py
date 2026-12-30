"""Independent score of four pre-registered TESS transit forecasts (Sectors 110-111).

Same method for every star: per predicted transit, fit a quadratic to the out-of-transit
flux within +-3 T14 (the +-0.75 T14 core masked), measure the mean drop inside +-T14/2
(times in BTJD). The sector depth is the inverse-variance mean over transits. The noise is
measured by placing the same windows at random times away from the predictions (null).
Usage: python score4.py <lcdir> <prefdir> <outdir>
"""
import sys, os, json, glob, zipfile, io, csv
import numpy as np
from astropy.io import fits

LC, PF, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(20261230)


def spoc(path):
    with fits.open(path) as h:
        d = h[1].data
        m = (d['QUALITY'] == 0) & np.isfinite(d['PDCSAP_FLUX']) & np.isfinite(d['TIME'])
        t, f, e = d['TIME'][m], d['PDCSAP_FLUX'][m], d['PDCSAP_FLUX_ERR'][m]
    med = np.nanmedian(f)
    return t, f / med, e / med


def cutout(path, r_ap):
    z = zipfile.ZipFile(path)
    name = [n for n in z.namelist() if n.endswith('.fits')][0]
    with fits.open(io.BytesIO(z.read(name))) as h:
        d = h[1].data
        img = d['FLUX']
        ny, nx = img.shape[1:]
        yy, xx = np.mgrid[:ny, :nx]
        rr = np.hypot(yy - (ny - 1) / 2, xx - (nx - 1) / 2)
        ap, bk = rr <= r_ap, rr > 4
        good = (d['QUALITY'] == 0) & np.isfinite(d['TIME'])
        bkg = np.nanmedian(img[:, bk], axis=1)
        f = np.nansum(img[:, ap], axis=1) - bkg * ap.sum()
        t = d['TIME']
    m = good & np.isfinite(f) & (f > 0)
    t, f = t[m], f[m]
    f = f / np.nanmedian(f)
    # white noise estimate from point-to-point scatter
    e = np.full_like(f, 1.4826 * np.nanmedian(np.abs(np.diff(f))) / np.sqrt(2))
    return t, f, e


def one(t, f, tc, T14, need=0.6):
    """Depth (ppm) and its error for one window, or None if not testable."""
    half = T14 / 2
    loc = np.abs(t - tc) < 3 * T14
    inn = np.abs(t - tc) < half
    oot = loc & (np.abs(t - tc) > 0.75 * T14)
    cad = np.median(np.diff(t))
    if inn.sum() < need * T14 / cad or (oot & (t < tc)).sum() < 0.5 * T14 / cad or (oot & (t > tc)).sum() < 0.5 * T14 / cad:
        return None
    x = t[oot] - tc
    c = np.polyfit(x, f[oot], 2)
    res = f[oot] - np.polyval(c, x)
    sig = 1.4826 * np.median(np.abs(res - np.median(res)))
    model_in = np.polyval(c, t[inn] - tc)
    d = np.mean(model_in - f[inn])
    # error: white noise in window plus trend error, inflated by red noise via binned oot scatter
    nb = max(1, int(round(T14 / cad)))
    err = sig / np.sqrt(inn.sum()) * np.sqrt(1 + inn.sum() / max(oot.sum(), 1))
    return d * 1e6, err * 1e6


def sector_depth(t, f, tcs, T14):
    rows = []
    for tc in tcs:
        r = one(t, f, tc, T14)
        rows.append((tc, None, None) if r is None else (tc, r[0], r[1]))
    ok = [(d, e) for _, d, e in rows if d is not None]
    if not ok:
        return rows, None, None, 0
    d = np.array([x[0] for x in ok]); e = np.array([x[1] for x in ok])
    w = 1 / e**2
    return rows, float(np.sum(w * d) / np.sum(w)), float(1 / np.sqrt(np.sum(w))), len(ok)


def null(t, f, tcs, T14, P, ntr=2000):
    """Mean depth for the same number of windows at random epochs, away from the predictions."""
    lo, hi = t.min() + 3 * T14, t.max() - 3 * T14
    vals = []
    tries = 0
    n = len(tcs)
    while len(vals) < ntr and tries < ntr * 20:
        tries += 1
        shift = rng.uniform(0.15, 0.85) * P  # keeps windows away from the predicted transits
        fake = [tc + shift for tc in tcs]
        fake = [x for x in fake if lo < x < hi] or [rng.uniform(lo, hi)]
        _, d, e, k = sector_depth(t, f, fake, T14)
        if d is not None:
            vals.append(d)
    return np.array(vals)


def scan(t, f, tcs, T14, window_d, step_d):
    """Common time offset maximising SNR, scanned over +-window."""
    best = None
    for off in np.arange(-window_d, window_d + step_d / 2, step_d):
        _, d, e, k = sector_depth(t, f, [x + off for x in tcs], T14)
        if d is None:
            continue
        snr = d / e
        if best is None or snr > best[0]:
            best = (snr, off, d, e)
    return best


def peak_shift(t, f, tcs, T14):
    """Common time shift (min) at the peak of mean depth vs shift: parabola over +-0.4 T14
    around the best grid point; error from a jackknife over the transits."""
    def pk(ts):
        offs = np.arange(-0.6 * T14, 0.6 * T14 + 1e-9, 2 / 1440)
        dep = np.array([sector_depth(t, f, [x + o for x in ts], T14)[1] or np.nan for o in offs])
        j = int(np.nanargmax(dep))
        sel = np.abs(offs - offs[j]) <= 0.4 * T14
        c = np.polyfit(offs[sel], dep[sel], 2)
        return float(-c[1] / (2 * c[0])) * 1440 if c[0] < 0 else float(offs[j]) * 1440
    best = pk(tcs)
    used = [x for x in tcs if one(t, f, x, T14) is not None]
    n = len(used)
    if n < 2:
        return best, None
    jk = np.array([pk([x for k, x in enumerate(used) if k != i]) for i in range(n)])
    return best, float(np.sqrt((n - 1) / n * np.sum((jk - jk.mean()) ** 2)))


def rsd(x):
    return float(1.4826 * np.median(np.abs(x - np.median(x))))


results = {}

# ---- 1. Drack, TIC 143901397, Sector 111 (rules O1-O4 of prereg_S111.json) ----
pre = json.load(open(os.path.join(PF, '24304534', 'prereg_S111.json')))
eph = pre['ephemeris']
T14 = eph['duration_h'] / 24
P = eph['period_d']
tcs = [x['btjd'] for x in pre['predicted_transits']]
half = [x['bjd'] - 2457000 for x in pre['half_phase_windows']]
exp = eph['expected_depth_ppm']
win = pre['timing']['window_min'] / 1440
for r_ap in (1.5, 2.5):
    t, f, e = cutout(os.path.join(LC, 'tic143901397_s111_cut.zip'), r_ap)
    rows, d, de, k = sector_depth(t, f, tcs, T14)
    nul = null(t, f, tcs, T14, P)
    sc = scan(t, f, tcs, T14, 2 * win, 5 / 1440)  # "scanned over +-2 windows"
    snr, off, dd, ee = sc
    odd = sector_depth(t, f, [x['btjd'] for x in pre['predicted_transits'] if x['parity'] == 'odd'], T14)
    even = sector_depth(t, f, [x['btjd'] for x in pre['predicted_transits'] if x['parity'] == 'even'], T14)
    hp = sector_depth(t, f, half, T14)
    s_cmp = np.hypot(ee, 0.15 * exp)
    if snr >= 3:
        conds = {
            'offset_in_window': abs(off) <= win,
            'depth_within_2sig': abs(dd - exp) <= 2 * s_cmp,
            'odd_even_ok': (odd[1] is None or even[1] is None) or abs(odd[1] - even[1]) <= 3 * np.hypot(odd[2], even[2]),
            'no_half_phase_dip': hp[1] is None or not (hp[1] / hp[2] >= 3 and hp[1] > 0.5 * dd),
        }
        outcome = 'O1 recovered' if all(conds.values()) else 'O2 inconsistent'
    else:
        conds = {}
        outcome = 'O3 excluded' if (exp - dd) / s_cmp > 3 else 'O4 insufficient'
    if k < 2:
        outcome = 'O4 insufficient'
    results[f'TIC 143901397 S111 (aperture r<={r_ap} px)'] = dict(
        expected_ppm=exp, n_transits_with_data=k, depth_at_prediction_ppm=round(d, 1), err_ppm=round(de, 1),
        best_offset_min=round(off * 1440, 1), depth_at_best_ppm=round(dd, 1), snr_at_best=round(snr, 2),
        window_min=pre['timing']['window_min'], sigma_compare_ppm=round(s_cmp, 1),
        null_p99_9_ppm=round(float(np.percentile(nul, 99.9)), 1), null_robust_sd_ppm=round(rsd(nul), 1),
        peak_shift_min=[round(v, 1) if v is not None else None for v in peak_shift(t, f, tcs, T14)],
        odd_ppm=[None if odd[1] is None else round(odd[1], 1), None if odd[2] is None else round(odd[2], 1)],
        even_ppm=[None if even[1] is None else round(even[1], 1), None if even[2] is None else round(even[2], 1)],
        half_phase_ppm=[None if hp[1] is None else round(hp[1], 1), None if hp[2] is None else round(hp[2], 1)],
        conditions=conds, outcome=outcome, per_transit=[[round(a, 4), None if b is None else round(b, 1), None if c is None else round(c, 1)] for a, b, c in rows])
    # Sector 110 as an extra, non-registered check (data existed before the freeze? no: S110 began 2026-10-31,
    # but the prediction was frozen 2026-11-14 while S110 was being observed; not part of the registered test)

# ---- 2. Rabtsevich, TIC 4206066, Sector 110 (2-min SPOC), signals A and B ----
E = json.load(open(glob.glob(os.path.join(PF, '23175179', 'zip', '*', 'ephemeris_final.json'))[0]))
expd = {'A': (442, 52), 'B': (586, 137)}
t, f, e = spoc(glob.glob(os.path.join(LC, 'tic4206066_s110_lc.fits'))[0])
for s in ('A', 'B'):
    ep = E[s]
    T14 = ep['T14']
    tcs = [x['tc_btjd'] for x in ep['epochs']]
    sg = np.mean([x['sigma_pred_min'] for x in ep['epochs']])
    rows, d, de, k = sector_depth(t, f, tcs, T14)
    nul = null(t, f, tcs, T14, ep['P'])
    thr = float(np.percentile(nul, 99.9))
    sd = rsd(nul)
    ex, exe = expd[s]
    allowed = (ex - 2 * np.hypot(sd, exe), ex + 2 * np.hypot(sd, exe))
    # sensitivity: injected box at the expected depth, shifted null realisations
    sens = float(np.mean(nul + ex > thr))
    if d is not None and d > thr:
        tm, tme = peak_shift(t, f, tcs, T14)
        t_ok = abs(tm) <= 3 * np.hypot(tme, sg)
        outcome = 'O1 recovered' if (allowed[0] <= d <= allowed[1] and t_ok) else 'O2 inconsistent'
    else:
        tm = tme = None
        outcome = 'O3 excluded' if (d is not None and d < allowed[0] and sens >= 0.95) else 'O4 insufficient'
    results[f'TIC 4206066 signal {s} S110'] = dict(
        expected_ppm=[ex, exe], n_transits_with_data=k, of=len(tcs), depth_ppm=None if d is None else round(d, 1),
        err_ppm=None if de is None else round(de, 1), null_threshold_99_9_ppm=round(thr, 1), null_robust_sd_ppm=round(sd, 1), snr_vs_null=None if d is None else round(d / sd, 2),
        allowed_ppm=[round(allowed[0], 1), round(allowed[1], 1)], sensitivity=round(sens, 3),
        timing_shift_min=None if tm is None else round(tm, 1), timing_err_min=None if tme is None else round(tme, 1),
        pred_sigma_min=round(sg, 1), outcome_simplified=outcome,
        per_transit=[[round(a, 4), None if b is None else round(b, 1), None if c is None else round(c, 1)] for a, b, c in rows])

# ---- 3. Patil, TIC 152439533 and TIC 97797589, Sector 110 (no registered rules) ----
for rec, tic, zipn in (('24182428', 152439533, 'tic152439533_s110_cut.zip'), ('24182150', 97797589, 'tic97797589_s110_cut.zip')):
    row = [r for r in csv.DictReader(open(os.path.join(PF, rec, 'ephemerides.csv'))) if int(r['tic']) == tic][0]
    P, T0, T14 = float(row['period_d']), float(row['t0_bjd_tdb']) - 2457000, float(row['t14_h']) / 24
    ex, exe = float(row['depth_ppm']), float(row['depth_err_ppm'])
    t, f, e = cutout(os.path.join(LC, zipn), 1.5)
    n0, n1 = int(np.ceil((t.min() - T0) / P)), int(np.floor((t.max() - T0) / P))
    tcs = [T0 + n * P for n in range(n0, n1 + 1)]
    pe = float(row['period_err_d']); te = float(row['t0_err_d']); rho = float(row['rho_period_t0'])
    nmid = np.mean(range(n0, n1 + 1))
    sg = np.sqrt(te**2 + (nmid * pe)**2 + 2 * rho * nmid * pe * te) * 1440
    rows, d, de, k = sector_depth(t, f, tcs, T14)
    nul = null(t, f, tcs, T14, P)
    thr_raw = float(np.percentile(nul, 99.9)); sd = rsd(nul); thr = 3.09 * sd
    tm = tme = None
    if d is not None and d > thr:
        tm, tme = peak_shift(t, f, tcs, T14)
    results[f'TIC {tic} S110'] = dict(
        expected_ppm=[ex, exe], predicted_times_btjd=[round(x, 4) for x in tcs], pred_sigma_min=round(float(sg), 1),
        n_transits_with_data=k, depth_ppm=None if d is None else round(d, 1), err_ppm=None if de is None else round(de, 1),
        null_threshold_robust_ppm=round(thr, 1), null_p99_9_raw_ppm=round(thr_raw, 1), null_robust_sd_ppm=round(sd, 1),
        snr_vs_null=None if d is None else round(d / sd, 2),
        depth_minus_expected_sigma=None if d is None else round((d - ex) / np.hypot(sd, exe), 2),
        detected=bool(d is not None and d > thr), timing_shift_min=None if tm is None else round(tm, 1),
        timing_err_min=None if tme is None else round(tme, 1),
        per_transit=[[round(a, 4), None if b is None else round(b, 1), None if c is None else round(c, 1)] for a, b, c in rows])

json.dump(results, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
print("done")
