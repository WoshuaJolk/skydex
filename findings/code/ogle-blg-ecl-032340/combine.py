"""combine.py out.csv fit_*.json: puts the fits of fit_images.py on one scale with steady stars of the same box and writes one line per image.
star and neighbour are in units of the neighbour's median light. Images are left out if their steady stars scatter by more than 4.5% or the star images are wider than 1.8 arcsec. A second run with the word 'without' leaves out the unlisted star 0.9 arcsec south."""
import json, sys, csv, numpy as np
A = [a for a in sys.argv[1:] if a != 'without']; ex = 0 if 'without' in sys.argv else 1; T, N = '4060399684359090688', '4060399688724744192'
R = [r for f in A[1:] for r in map(json.loads, open(f)) if r['extra'] == ex]; out = []
for b in 'grizY':
    Q = [r for r in R if r['band'] == b]
    if len(Q) < 3: continue
    ids = sorted({k for r in Q for k in r['F'] if k not in (T, '1')}); M = np.array([[r['F'].get(k, np.nan) for k in ids] for r in Q]); med = np.nanmedian(M, 0); good = (np.isfinite(M).mean(0) > .8) & (med > 0)
    s = np.nanmedian(M[:, good] / med[good], 1); top = np.zeros(len(ids), bool); top[np.argsort(-np.where(good, med, 0))[:60]] = True; iN = ids.index(N)
    for _ in range(10):
        q = M / s[:, None]; med = np.nanmedian(q, 0); v = q / med; sc = 1.4826 * np.nanmedian(abs(v - 1), 0); use = top & (sc < max(.025, np.nanpercentile(sc[top], 40))); use[iN] = False; s = s * np.nanmedian(v[:, use], 1)
    v = M / s[:, None] / np.nanmedian(M / s[:, None], 0); ss = 1.4826 * np.nanmedian(abs(v[:, use] - 1), 1); fw = np.array([r['fwhm'] for r in Q]) * .263; fN = np.nanmedian(M[:, iN] / s); ok = (ss < .045) & (fw < 1.8)
    print('%s: %d of %d images kept, %d steady stars, neighbour scatter %.1f%%' % (b, ok.sum(), len(Q), use.sum(), 100 * 1.4826 * np.nanmedian(abs(v[ok, iN] - 1))))
    out += [(b, r['mjd'] + 2400000.5, r['F'][T] / s[i] / fN, v[i, iN], fw[i], r['file']) for i, r in enumerate(Q) if ok[i] and T in r['F']]
with open(A[0], 'w') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow('band,jd,star,neighbour,seeing_arcsec,file'.split(',')); w.writerows([o[0], '%.5f' % o[1], '%.4f' % o[2], '%.4f' % o[3], '%.2f' % o[4], o[5]] for o in sorted(out, key=lambda o: o[1]))
