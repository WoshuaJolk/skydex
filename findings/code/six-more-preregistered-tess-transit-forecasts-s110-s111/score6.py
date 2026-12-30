"""Independent check of six more pre-registered TESS transit forecasts (Sectors 110-111).
Same method as score4.py (its functions are loaded from it).
Usage: python score6.py <lcdir> <recdir> <outdir>
"""
import sys, os, json, csv, zipfile
import numpy as np

LC, PF, OUT = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'score4.py'), encoding='utf8').read().split('results = {}')[0]
argv = sys.argv
sys.argv = ['x', LC, PF, OUT]
exec(src)
sys.argv = argv
os.makedirs(OUT, exist_ok=True)


def rnd(x, n=1):
    return None if x is None else round(float(x), n)


def measure(t, f, tcs, T14, P, ex):
    rows, d, de, k = sector_depth(t, f, tcs, T14)
    nul = null(t, f, tcs, T14, P)
    sd = rsd(nul)
    res = dict(n_transits_with_data=k, of=len(tcs), depth_ppm=rnd(d), err_ppm=rnd(de), null_robust_sd_ppm=rnd(sd),
               snr_vs_null=None if d is None else rnd(d / sd, 2), expected_ppm=ex,
               expected_snr=rnd(ex / sd, 2), fap=None if d is None else rnd((np.sum(nul >= d) + 1) / (len(nul) + 1), 4),
               per_transit=[[round(a, 4), rnd(b), rnd(c)] for a, b, c in rows])
    if d is not None and d / sd >= 3:
        s, se = peak_shift(t, f, tcs, T14)
        res['peak_shift_min'], res['peak_shift_err_min'] = rnd(s), rnd(se)
    return res, d, sd


results = {}
ph = lambda name, sec, r=1.5: cutout(os.path.join(LC, f'tic{name}_s{sec}_cut.zip'), r)

# ---- Bastidas Acosta: TIC 65973133 (24045879), TIC 66979777 and TIC 49773023 (24040695); no registered rule ----
for rec, tic, secs in (('24045879', 65973133, (110, 111)), ('24040695', 66979777, (110,)), ('24040695', 49773023, (110,))):
    par = json.load(open(os.path.join(PF, rec, f'TIC{tic}_parameters.json')))
    T14 = par['t14_h'][1] / 24
    P = par['period_d'][1]
    ex = par['depth_ppm_model']
    pred = [float(r['btjd']) for r in csv.DictReader(open(os.path.join(PF, rec, f'TIC{tic}_predicted_transits.csv')))]
    ts, fs = [], []
    for s in secs:
        t, f, e = ph(tic, s); ts.append(t); fs.append(f)
    t, f = np.concatenate(ts), np.concatenate(fs)
    tcs = [x for x in pred if t.min() - 0.2 < x < t.max() + 0.2]
    res, d, sd = measure(t, f, tcs, T14, P, ex)
    res['sectors'] = list(secs)
    res['T14_h'] = rnd(T14 * 24, 2)
    res['depth_minus_expected_sigma'] = None if d is None else rnd((d - ex) / sd, 2)
    res['verdict'] = ('dip present' if res['snr_vs_null'] and res['snr_vs_null'] >= 5 else
                      'weak dip' if res['snr_vs_null'] and res['snr_vs_null'] >= 3 else
                      'not seen' if res['snr_vs_null'] is not None and res['snr_vs_null'] < 1 and res['expected_snr'] >= 3 else 'undecided')
    results[f'TIC {tic}'] = res

# ---- Barve, TIC 50099421 (23957985), Sector 110; rule fixed in advance ----
rows = list(csv.DictReader(open(os.path.join(PF, '23957985', 'TIC50099421_predicted_transits.csv'))))
t, f, e = ph(50099421, 110)
tcs = [float(r['t_mid_bjd_tdb']) - 2457000 for r in rows if t.min() - 0.2 < float(r['t_mid_bjd_tdb']) - 2457000 < t.max() + 0.2]
T14, P, ex = 2.60 / 24, 5.537492, 889.0
res, d, sd = measure(t, f, tcs, T14, P, ex)
snr = res['snr_vs_null']
if snr is not None and snr >= 5 and abs(d - ex) <= 2 * sd:
    v = 'CONFIRMED (author rule)'
elif snr is not None and snr < 2 and ex / sd >= 5:
    v = 'REFUTED (author rule)'
else:
    v = 'neither (author rule): undecided'
res.update(verdict=v, rule='confirmed if SNR >= 5 and depth within 2 sigma of 889 ppm; refuted if the data reach the expected sensitivity and SNR < 2')
results['TIC 50099421'] = res

# ---- Barve, TIC 458191673 (23293798), Sector 111 only (rule is for 111-113 combined: interim) ----
rows = list(csv.DictReader(open(os.path.join(PF, '23293798', 'TIC458191673_predicted_transits.csv'))))
t, f, e = ph(458191673, 111)
tcs = [float(r['t_mid_bjd_tdb']) - 2457000 for r in rows if t.min() - 0.2 < float(r['t_mid_bjd_tdb']) - 2457000 < t.max() + 0.2]
sig_t = float(rows[0]['sigma_min'])
T14, P, ex = 1.68 / 24, 2.570687, 802.0
res, d, sd = measure(t, f, tcs, T14, P, ex)
snr = res['snr_vs_null']
if snr is not None and snr >= 3 and abs(d - ex) <= 2 * sd:
    s, se = peak_shift(t, f, tcs, T14)
    ok_t = abs(s) <= T14 * 1440 / 2 + 3 * sig_t
    v = 'RECURS (author rule, S111 only)' if ok_t else 'INCONCLUSIVE (timing)'
elif snr is not None and snr < 1 and ex / sd >= 3:
    v = 'NOT SEEN (author rule, S111 only)'
else:
    v = 'INCONCLUSIVE (author rule, S111 only)'
res.update(verdict=v, interim=True, rule='RECURS if depth >= 3 sigma (empirical error), scan peak within T14/2 + 3 sigma_t, depth within 2 sigma of 802 ppm; NOT SEEN if < 1 sigma while 802 ppm would give >= 3 sigma; combined Sectors 111-113')
results['TIC 458191673'] = res

# ---- Brown, TOI-6284 = TIC 286763141 (23297362): S110 2-min + S111 FFI; interim (official run after S113) ----
z = zipfile.ZipFile(os.path.join(PF, '23297362', 'preregistration_package.zip'))
pre = json.loads(z.read('prereg/prereg_TOI-6284.json'))
pt = [r for r in csv.reader(io.StringIO(z.read('prereg/predicted_transits.csv').decode())) if r and r[0] == 'TOI-6284']
pred = [float(r[2]) - 2457000 for r in pt]
T14, P, ex_mid, k2 = pre['T14_h'] / 24, pre['P'], pre['depth_ppm'], pre['k2_ppm']
kn = pre['known'][0]


def mask_known(t, f):
    ph_ = ((t - kn['t0']) / kn['p'] + 0.5) % 1 - 0.5
    m = np.abs(ph_ * kn['p']) > (kn['dur_h'] / 24 / 2 + 0.03)
    return t[m], f[m]


t1, f1, _ = spoc(os.path.join(LC, 'tic286763141_s110_lc.fits'))
t2, f2, _ = ph(286763141, 111, 2.0)
out = {}
for lab, (t, f) in (('S110 2-min', (t1, f1)), ('S111 FFI', (t2, f2))):
    t, f = mask_known(t, f)
    tcs = [x for x in pred if t.min() - 0.2 < x < t.max() + 0.2]
    r, d, sd = measure(t, f, tcs, T14, P, k2)
    out[lab] = (r, d, sd, t, f, tcs)
    results[f'TOI-6284 {lab}'] = r
# combined (inverse-variance on the null spread)
(rA, dA, sA, *_), (rB, dB, sB, *_) = out['S110 2-min'], out['S111 FFI']
w = np.array([1 / sA**2, 1 / sB**2]); dd = np.array([dA, dB])
dc, sc = float(np.sum(w * dd) / np.sum(w)), float(1 / np.sqrt(np.sum(w)))
n = rA['n_transits_with_data'] + rB['n_transits_with_data']
t, f = out['S110 2-min'][3], out['S110 2-min'][4]
tcs = out['S110 2-min'][5]
odd = sector_depth(t, f, [x for x in tcs if round((x - pre['T0_btjd']) / P) % 2], T14)
even = sector_depth(t, f, [x for x in tcs if not round((x - pre['T0_btjd']) / P) % 2], T14)
results['TOI-6284 combined S110+S111 (interim)'] = dict(
    n_transits=n, depth_ppm=rnd(dc), err_ppm=rnd(sc), snr=rnd(dc / sc, 2), predicted_k2_ppm=k2, predicted_mid_ppm=ex_mid,
    depth_over_k2=rnd(dc / k2, 2), odd_even_S110=[rnd(odd[1]), rnd(odd[2]), rnd(even[1]), rnd(even[2])],
    fail_condition_met=bool(dc + 3 * sc < ex_mid / 2),
    note='Box mean depth over T14 compared with (Rp/R*)^2; the author compares a limb-darkened model scale with 528 ppm at mid-transit. Official run after Sector 113.')

json.dump(results, open(os.path.join(OUT, 'results6.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
for k, v in results.items():
    print('==', k); print({a: b for a, b in v.items() if a != 'per_transit'})
