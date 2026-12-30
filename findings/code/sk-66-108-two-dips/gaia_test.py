"""Does Gaia DR4 see the two dips of Sk -66 108? Dates from the ASAS-SN light curve alone, nothing refitted.
Usage: python3 gaia_test.py VISITS.csv OUTPUT_FOLDER
VISITS.csv: g_obs_time (Gaia time, BJD - 2455197.5), g_flux, bp_flux, rp_flux, transit_proc_flags: one row a visit, 131 rows, from Gaia DR4 epoch photometry of source 4660212934107323776.
The table is not copied here: the visits are ESA/Gaia/DPAC data under CC BY-NC 3.0 IGO. Get them from the Gaia archive, or from the public copy at data.lsdb.io, where we read them."""
import csv, json, os, sys
import numpy as np
P, T0, T2 = 136.700, 2350.121, 2350.121 + 46.2
R = list(csv.DictReader(open(sys.argv[1]))); os.makedirs(sys.argv[2], exist_ok=True)
col = lambda c: np.array([float(r[c]) if r[c] not in ('', 'nan', 'None') else np.nan for r in R])
t = col('g_obs_time') - 1802.5; F = {b: col(b + '_flux') for b in ('g', 'bp', 'rp')}
off = lambda t0: (t - t0 + P / 2) % P - P / 2
d1, d2 = off(T0), off(T2); near = np.minimum(abs(d1), abs(d2)); quiet = near > 2.5
def measure(b, m):
    f = F[b]; q = f[quiet & np.isfinite(f)]; med = np.median(q); s = 1.4826 * np.median(abs(q - med)) / med
    x = 1 - f[m & np.isfinite(f)] / med
    return dict(n=len(x), loss=float(x.mean()) if len(x) else None, scatter=float(s), score=float(x.mean() / (s / len(x) ** .5)) if len(x) else None)
inn = near <= 1.5; res = dict(visits=len(R), with_g=int(np.isfinite(F['g']).sum()), quiet=int(quiet.sum()), dips={b: measure(b, inn) for b in F},
    main={b: measure(b, abs(d1) <= 1.5) for b in F}, second={b: measure(b, abs(d2) <= 1.5) for b in F})
fakes = []
for s in np.arange(3, 133.75, .5):
    c = [T0 + s, T2 + s]
    if min(abs((x - y + P / 2) % P - P / 2) for x in c for y in (T0, T2)) < 3: continue
    r = measure('g', np.minimum(abs(off(c[0])), abs(off(c[1]))) <= 1.5)
    if r['n'] >= 3: fakes.append(r['score'])
res['fake_dates'] = len(fakes); res['best_fake_score'] = max(fakes)
g = res['dips']['g']; ok = lambda b: res['dips'][b]['loss'] > 0 and res['dips'][b]['score'] >= 3
res['verdict'] = "can't tell" if g['n'] < 3 else 'PASS' if g['loss'] >= .015 and g['score'] >= 5 and g['score'] > max(fakes) and ok('bp') and ok('rp') else 'FAIL'
med = {b: np.nanmedian(F[b][quiet]) for b in F}; order = np.argsort(np.where(np.isfinite(F['g']), F['g'], np.inf))
res['in_dips'] = [dict(btjd=round(float(t[i]), 2), dip='main' if abs(d1[i]) <= 1.5 else 'second', days_from_middle=round(float(d1[i] if abs(d1[i]) <= 1.5 else d2[i]), 2),
    faintest_rank=int(np.where(order == i)[0][0]) + 1, **{b + '_loss_percent': round(float(100 * (1 - F[b][i] / med[b])), 1) for b in F}) for i in np.where(inn)[0]]
res['separate_dips'] = len({(d['dip'], round((d['btjd'] - (T0 if d['dip'] == 'main' else T2)) / P)) for d in res['in_dips']})
# the same test with only the visits that carry the commonest processing flag
fl = [r.get('transit_proc_flags', '') for r in R]; common = max(set(fl), key=fl.count); keep = np.array([x == common for x in fl])
def score(c, half=1.5):
    q = keep & quiet & np.isfinite(F['g']); med2 = np.median(F['g'][q]); s = 1.4826 * np.median(abs(F['g'][q] - med2)) / med2
    m = keep & np.isfinite(F['g']) & (np.minimum(abs(off(c[0])), abs(off(c[1]))) <= half); x = 1 - F['g'][m] / med2
    return len(x), float(x.mean() / (s / len(x) ** .5)) if len(x) else 0.0
moved = [score((T0 + s, T2 + s)) for s in np.arange(3, 133.75, .5) if min(abs((x - y + P / 2) % P - P / 2) for x in (T0 + s, T2 + s) for y in (T0, T2)) >= 3]
res['only_commonest_flag'] = dict(flag=common, visits=int(keep.sum()), in_dips=score((T0, T2))[0], score=score((T0, T2))[1], best_fake_score=max(b for a, b in moved if a >= 3))
json.dump(res, open(os.path.join(sys.argv[2], 'gaia.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
