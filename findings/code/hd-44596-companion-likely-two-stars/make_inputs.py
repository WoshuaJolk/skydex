"""How the small tables were made from the raw ESA downloads (epoch astrometry and epoch RVS spectra, CSV).
usage: python -I make_inputs.py visits <epoch astrometry csv> <out csv>
       python -I make_inputs.py spectra <folder of epoch RVS csv> <csv with transit_id,bjd> <out csv>
A visit is the weighted mean of its CCD positions, without outliers, with 0.05 mas as the smallest error.
A spectrum has its smooth shape removed; its date comes from the transit number, set by the listed dates."""
import csv, glob, math, sys
import numpy as np
csv.field_size_limit(10**8)
val = lambda x: {'true': 1., 'T': 1., 'false': 0., 'F': 0.}.get(x) if x in ('true', 'T', 'false', 'F') else (float(x) if x not in ('', 'null', 'NaN') else math.nan)
arr = lambda s: np.array([val(x.strip().strip('"')) for x in s.strip('()[]" ').split(',')])
if sys.argv[1] == 'visits':
    out = []
    for r in csv.DictReader(open(sys.argv[2], encoding='utf8')):
        t, y, e, u, a = (arr(r[k]) for k in ('obs_time_tcb', 'centroid_pos_al', 'centroid_pos_error_al', 'used_by_agis_al', 'scan_pos_angle')); n = min(map(len, (t, y, e, u, a))); t, y, e, u, a = (v[:n] for v in (t, y, e, u, a)); g = (u > 0) & np.isfinite(t + y + e + a); p = arr(r['parallax_factor_al'])[0]
        if g.sum() < 3: continue
        y0 = np.median(y[g]); g &= np.abs(y - y0) < 5*max(1.4826*np.median(np.abs(y[g] - y0)), .05)
        if g.sum() < 3: continue
        t, y, e, a = t[g], y[g], e[g], np.radians(a[g]); n = len(y)
        out.append((t.mean()/86400e9 - 7.5*365.25, np.arctan2(np.sin(a).mean(), np.cos(a).mean()), p, np.median(y) if n < 5 else np.average(y, weights=e**-2), math.hypot(max((e**-2).sum()**-.5, y.std(ddof=1)/math.sqrt(n)), .05)))
    w = csv.writer(open(sys.argv[3], 'w', newline='\n'), lineterminator='\n'); w.writerow('days_from_JD2457936,scan_angle_rad,parallax_factor,position_mas,error_mas'.split(','))
    for r in sorted(out): w.writerow(['%.4f' % r[0], '%.6f' % r[1], '%.6f' % r[2], '%.4f' % r[3], '%.4f' % r[4]])
    print(len(out), 'visits')
else:
    raw = lambda k: 204800*((int(k) >> 17) & 0x3FFFFFFFFFF)/86400e9; c = [(raw(r['transit_id']), float(r['bjd'])) for r in csv.DictReader(open(sys.argv[3]))]; off = np.median([b - a for a, b in c]); T, F, E = [], [], []; lam = np.arange(846.5, 869.7, .025)
    for f in glob.glob(sys.argv[2] + '/*.csv'):
        r = [q for q in csv.DictReader(open(f)) if q['flux'] and q['flux_error']]
        if len(r) < 400: continue
        wl, fl, er = (np.array([float(q[k]) for q in r]) for k in ('wavelength', 'flux', 'flux_error')); m = np.isfinite(fl) & np.isfinite(er) & (er > 0); wl, fl, er = wl[m], fl[m], er[m]; md = np.median(fl); u = np.log(wl) - np.log(wl).mean(); z = fl/md - np.polyval(np.polyfit(u, fl/md, 3), u); er = er/abs(md); m = np.abs(z - np.median(z)) < 6*er
        a, b = np.full(len(lam), math.nan), np.full(len(lam), math.nan); j = np.rint((wl - lam[0])/.025).astype(int); g = m & (j >= 0) & (j < len(lam)); a[j[g]] = z[g]; b[j[g]] = er[g]; T.append(raw(r[0]['transit_id']) + off); F.append(a); E.append(b)
    o = np.argsort(T); w = csv.writer(open(sys.argv[4], 'w', newline='\n'), lineterminator='\n'); w.writerow(['wavelength_nm'] + ['%.4f' % T[i] for i in o]*2); s = lambda v: '' if not math.isfinite(v) else ('%.3f' % v).replace('0.', '.', 1)
    for k, l in enumerate(lam): w.writerow(['%.3f' % l] + [s(F[i][k]) for i in o] + [s(E[i][k]) for i in o])
    print(len(T), 'spectra; columns: flux of each (header: BJD), then its error')
