#!/usr/bin/env python3
"""Recompute every number in the finding from the files beside this script. Needs numpy only; runs offline.
Writes chart.csv. Times are BJD - 2455197.5."""
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
def read(f): return list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8')))
def arr(rows, k, *cols): return [np.array([float(r[c]) for r in rows if int(r['k']) == k]) for c in cols]
stars, rv, gmag, tess, all77 = read('stars.csv'), read('rv.csv'), read('g.csv'), read('tess.csv'), read('light_test_77.csv')

def waves(t, period, nh):
    a = 2 * np.pi * t / period
    return np.column_stack([fn(h * a) for h in range(1, nh + 1) for fn in (np.cos, np.sin)])

def vfit(t, v, e, period, nh=1):
    """Weighted harmonic fit; period free within 0.1 per cent."""
    best = None
    for p in period * np.linspace(0.999, 1.001, 2001):
        A = np.column_stack([np.ones_like(t), waves(t, p, nh)]) / e[:, None]
        c = np.linalg.lstsq(A, v / e, rcond=None)[0]
        chi = float(((v / e - A @ c) ** 2).sum())
        if best is None or chi < best[0]:
            best = (chi, p, c)
    return best

def lfit(t, f, seg, period):
    """Two orbital harmonics with one level per TESS segment; 5 sigma clipping."""
    X = waves(t, period, 2)
    keep = np.ones(len(t), bool)
    for _ in range(5):
        Xc, fc = X.copy(), f.copy()
        for s in np.unique(seg):
            m = seg == s
            Xc[m] -= X[m & keep].mean(0)
            fc[m] -= f[m & keep].mean()
        c = np.linalg.lstsq(Xc[keep], fc[keep], rcond=None)[0]
        r = fc - Xc @ c
        sd = 1.4826 * np.median(np.abs(r - np.median(r)))
        keep = np.abs(r) < 5 * max(sd, 1e-5)
    return c

def wrap(x): return (x + 0.5) % 1 - 0.5

out, n_pass = [], 0
for s in stars:
    k, P = int(s['k']), float(s['listed_period_d'])
    t, v, e = arr(rv, k, 't', 'y', 'e')
    e = np.hypot(e, 1.0)
    gm = arr(gmag, k, 'y')[0]
    grange = float(np.percentile(gm, 95) - np.percentile(gm, 5))
    row = dict(s, n_rv=len(t), g_range=grange)
    if s['group'] == 'cepheid_control':
        chi, p, c = vfit(t, v, e, P, 3 if len(t) >= 16 else 2)
        a = 2 * np.pi * np.linspace(0, 1, 2000)
        nh = (len(c) - 1) // 2
        model = sum(c[2*h-1] * np.cos(h*a) + c[2*h] * np.sin(h*a) for h in range(1, nh + 1))
        row['swing'] = float(model.max() - model.min())
    else:
        one = vfit(t, v, e, P)
        chi, p, c = vfit(t, v, e, 2 * P)
        row['red_p'], row['red_2p'] = one[0] / (len(t) - 3), chi / (len(t) - 3)
        row['K'] = float(np.hypot(c[1], c[2]))
        row['swing'] = 2 * row['K']
        row['period'] = p
        tt, f = arr(tess, k, 't', 'f')
        seg = arr(tess, k, 'seg')[0].astype(int)
        lc = lfit(tt, f, seg, p)
        a1, a2 = np.hypot(*lc[:2]), np.hypot(*lc[2:])
        ids = np.unique(seg)
        jk = np.array([lfit(tt[seg != i], f[seg != i], seg[seg != i], p)[2:] for i in ids])
        err = np.sqrt((len(ids) - 1) / len(ids) * ((jk - jk.mean(0)) ** 2).sum())
        ph = np.arange(0, 1, 0.001)
        model = waves(ph, 1.0, 2) @ lc
        mins = ph[(model < np.roll(model, 1)) & (model <= np.roll(model, -1))]
        # orbital phases where the velocity equals the centre velocity
        x0 = (np.arctan2(c[2], c[1]) + np.pi / 2) / (2 * np.pi)
        cross = [x0 % 1, (x0 + 0.5) % 1]
        off = [max(abs(wrap(mins[i] - cross[0])), abs(wrap(mins[1-i] - cross[1]))) for i in (0, 1)] if len(mins) == 2 else [1]
        row.update(offset=float(min(off)), a1=float(a1), a2=float(a2), a2_err=float(err))
        vel_ok = row['red_2p'] < 5 and row['red_p'] / row['red_2p'] > 4
        row['pass'] = bool(vel_ok and row['offset'] <= 0.07 and a2 > a1 and a2 > 3 * err)
        n_pass += row['pass']
    out.append(row)

claim = [r for r in out if r['group'] == 'claim']
ceph = [r for r in out if r['group'] == 'cepheid_control']
print(f'listed stars passing both tests: {n_pass} of {len(claim)}')
for r in claim:
    print(f"  {r['name']:30s} {r['vsx_type']:8s} P={r['listed_period_d']} orbit={r['period']:.4f} K={r['K']:.1f} n={r['n_rv']} "
          f"chi2r {r['red_p']:.0f}->{r['red_2p']:.2f} offset={r['offset']:.3f} a2/a1={r['a2']/r['a1']:.1f} a2/err={r['a2']/r['a2_err']:.0f} "
          f"G range={r['g_range']:.2f} pass={r['pass']}")
def span(key, rows=claim): return min(float(r[key]) for r in rows), max(float(r[key]) for r in rows)
for key in ('listed_period_d', 'period', 'K', 'n_rv', 'red_p', 'red_2p', 'offset', 'g_range', 'swing'):
    print(key, 'from %.4g to %.4g' % span(key))
print('DR4 orbit period / listed period from %.4f to %.4f' % (min(float(r['dr4_orbit_period_d']) / float(r['listed_period_d']) for r in claim), max(float(r['dr4_orbit_period_d']) / float(r['listed_period_d']) for r in claim)))
per = np.median([r['swing'] / r['g_range'] for r in ceph])
print(f'DR4 Cepheid controls: {len(ceph)}, median swing per magnitude of G range {per:.1f} km/s, from {min(r["swing"]/r["g_range"] for r in ceph):.0f} to {max(r["swing"]/r["g_range"] for r in ceph):.0f}')
for r in claim:
    r['ratio'] = r['swing'] / (per * r['g_range'])
    print(f"  {r['name']:30s} swing {r['swing']:.0f} km/s, Cepheid-like expectation {per*r['g_range']:.0f} km/s, ratio {r['ratio']:.1f}")
print('swing / expectation from %.2f to %.2f, median %.2f' % (min(r['ratio'] for r in claim), max(r['ratio'] for r in claim), np.median([r['ratio'] for r in claim])))
for grp in ('claim', 'ctl_binary', 'ctl_pulsator'):
    q = [r for r in all77 if r['group'] == grp and r['tested'] == 'True']
    print(grp, 'tested', len(q), 'light', sum(r['light'] == 'True' for r in q), 'minima only', sum(r['two_minima_at_crossings'] == 'True' for r in q),
          'light and velocity', sum(r['light'] == 'True' and r['B'] == 'True' for r in q))
sl = [r['swing'] / r['g_range'] for r in claim]
cl = [r['swing'] / r['g_range'] for r in ceph]
print(f'swing per magnitude: listed stars {min(sl):.0f} to {max(sl):.0f}, Cepheid controls up to {max(cl):.0f} km/s')
assert min(sl) > max(cl)
m = [r for r in claim if r['dr4_m2_lower']]
print('DR4 mass rows', len(m), 'companion lower limit from', min(float(r['dr4_m2_lower']) for r in m), 'to', max(float(r['dr4_m2_lower']) for r in m), 'Suns; above the visible star in', sum(float(r['dr4_m2_lower']) > float(r['dr4_m1']) for r in m))
with open(os.path.join(H, 'chart.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(['g_range', 'swing_listed', 'swing_cepheid', 'name'])
    for r in out:
        c = r['group'] == 'claim'
        w.writerow([f"{r['g_range']:.3f}", f"{r['swing']:.1f}" if c else '', '' if c else f"{r['swing']:.1f}", r['name']])

# Second look: blind orbit search, Gaia G light of the star itself, size against the Roche lobe, pulsation limit
def chi1(t, v, e, p):
    A = np.column_stack([np.ones_like(t), waves(t, p, 1)]) / e[:, None]
    return float(((v / e - A @ np.linalg.lstsq(A, v / e, rcond=None)[0]) ** 2).sum())
def radius(gm, col, plx, e_col):
    """Suns, from parallax, G, a giant colour-temperature relation and a G bolometric correction; e_col = reddening in BP-RP."""
    c = col - e_col; T = 5040 / (0.5323 + 0.4775 * c - 0.0344 * c * c); d = T - 5772
    bc = (0.06 + 6.731e-5*d - 6.647e-8*d**2 + 2.859e-11*d**3 - 7.197e-15*d**4 if T > 4000
          else 1.749 + 1.977e-3*d + 3.737e-7*d**2 - 8.966e-11*d**3 - 4.183e-14*d**4)
    return 10 ** (-0.2 * (gm - 1.9 * e_col + 5 * np.log10(plx / 100) + bc - 4.74)) * (5772 / T) ** 2
blind = gaia_ok = 0
above = []
for r in claim:
    k, P = int(r['k']), float(r['listed_period_d'])
    t, v, e = arr(rv, k, 't', 'y', 'e'); e = np.hypot(e, 1.0)
    fr = np.arange(0.01, 1, 1 / np.ptp(t) / 12)
    f0 = min(fr, key=lambda f: chi1(t, v, e, 1 / f))
    f0 = min(np.linspace(f0 - fr[1] + fr[0], f0 + fr[1] - fr[0], 101), key=lambda f: chi1(t, v, e, 1 / f))
    blind += abs(1 / f0 / (2 * P) - 1) < 0.005
    tg, mg = arr(gmag, k, 't', 'y'); p = r['period']; y = -mg; keep = np.ones(len(y), bool)
    for _ in range(5):
        X = np.column_stack([np.ones_like(tg), waves(tg, p, 2)]); c = np.linalg.lstsq(X[keep], y[keep], rcond=None)[0]
        q = y - X @ c; keep = abs(q) < 5 * 1.4826 * np.median(abs(q[keep] - np.median(q[keep])))
    sig = np.hypot(c[3], c[4]) / (q[keep].std() * (2 / keep.sum()) ** 0.5)
    m = waves(ph, 1.0, 2) @ c[1:]; mins = ph[(m < np.roll(m, 1)) & (m <= np.roll(m, -1))]
    cv = vfit(t, v, e, 2 * P)[2]; x0 = (np.arctan2(cv[2], cv[1]) + np.pi / 2) / (2 * np.pi)
    o = min(max(abs(wrap(mins[i] - x0)), abs(wrap(mins[1 - i] - x0 - 0.5))) for i in (0, 1)) if len(mins) == 2 else 1
    gaia_ok += sig > 4 and o <= 0.07
    A = np.column_stack([np.ones_like(t), waves(t, p, 2)]) / e[:, None]; cc = np.linalg.lstsq(A, v / e, rcond=None)[0]
    red = max(1, ((v / e - A @ cc) ** 2).sum() / (len(t) - 5)); cov = np.linalg.inv(A.T @ A) * red
    lim = 2 * (np.hypot(cc[3], cc[4]) + 1.645 * ((cov[3, 3] + cov[4, 4]) / 2) ** 0.5)
    if lim > per * r['g_range']: above.append(r['name'])
    fm = 1.0361e-7 * r['K'] ** 3 * p; col = float(r['bp_rp']); best = []
    for ec in {0, max(0, col - 1.2)}:
        R = radius(float(r['g_mean']), col, float(r['parallax_mas']), ec)
        for m1 in (0.6, 1, 1.5, 2, 3):
            m2 = min(np.linspace(0.01, 10, 5000), key=lambda z: abs(z ** 3 / (m1 + z) ** 2 - fm)); a = 4.2083 * (p * p * (m1 + m2)) ** (1 / 3)
            z = (m1 / m2) ** (1 / 3); lobe = a * 0.49 * z * z / (0.6 * z * z + np.log(1 + z))
            best.append((R, R / lobe, 1.59 * m2 / m1 * (R / a) ** 3))
    print(f"  {r['name']:30s} blind orbit {1/f0:.3f}, Gaia G wave {np.hypot(c[3], c[4]):.3f} mag ({sig:.0f} sigma, offset {o:.3f}), pulsation swing under {lim:.1f} km/s, "
          f"radius {min(b[0] for b in best):.0f}-{max(b[0] for b in best):.0f} Suns, lobe share {min(b[1] for b in best):.2f}-{max(b[1] for b in best):.2f}, expected wave {min(b[2] for b in best):.3f}-{max(b[2] for b in best):.3f}")
    assert min(b[1] for b in best) < 1 and min(b[2] for b in best) <= np.hypot(c[3], c[4]) <= max(b[2] for b in best)
print('blind orbit at twice the listed period:', blind, '; Gaia light in step:', gaia_ok, '; pulsation limit above the Cepheid expectation:', above)
assert blind == gaia_ok == 11
assert n_pass == len(claim) == 11
