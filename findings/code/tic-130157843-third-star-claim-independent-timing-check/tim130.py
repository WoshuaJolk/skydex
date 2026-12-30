"""Independent eclipse timings of TIC 130157843 from TESS FFI cutouts (all sectors).

Own photometry (11x11 cutout, r=2 px aperture, median background), own detrending,
own template. Each half-sector (one TESS orbit) gives one primary and one secondary time,
measured by sliding an empirical folded template. Times are minutes late against
P = 0.945834 d (the clock used in Zenodo 25774252), zero point free.
Usage: python tim130.py <cutdir> <outdir> [r_ap]
"""
import sys, os, glob, json
import numpy as np
sys.argv, _a = sys.argv[:1] + ['x', 'x', os.environ.get('TEMP', '.')], sys.argv
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score4.py')).read()
exec(src.split('def one(')[0])          # imports + cutout()
sys.argv = _a
CUT, OUT = sys.argv[1:3]
R = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
os.makedirs(OUT, exist_ok=True)
P = 0.945834


def load():
    segs = []
    for p in sorted(glob.glob(os.path.join(CUT, 'tic130157843_s*_cut.zip'))):
        s = int(p.split('_s')[-1].split('_')[0])
        t, f, e = cutout(p, R)
        gaps = np.where(np.diff(t) > 1.0)[0]
        for a, b in zip(np.r_[0, gaps + 1], np.r_[gaps + 1, len(t)]):
            if b - a > 200:
                segs.append(dict(sector=s, t=t[a:b], f=f[a:b]))
    return segs


def detrend(t, f, inecl, w=1.0):
    g = np.empty_like(f)
    for i in range(len(t)):
        m = (np.abs(t - t[i]) < w / 2) & ~inecl
        g[i] = np.median(f[m]) if m.sum() > 10 else np.nan
    return f / g


segs = load()
T = np.concatenate([s['t'] for s in segs]); F = np.concatenate([s['f'] for s in segs])
# rough T0: deepest point of a coarse fold
ph = (T / P) % 1
bins = np.linspace(0, 1, 201); idx = np.digitize(ph, bins) - 1
prof = np.array([np.median(F[idx == k]) if (idx == k).sum() > 5 else 1 for k in range(200)])
T0 = (bins[np.argmin(prof)] + 0.0025) * P
print('rough T0 phase', T0, 'depth', 1 - prof.min())
HW = 0.07  # half window around each eclipse (d); refined below


def phase(t, t0):
    return ((t - t0) / P + 0.25) % 1 - 0.25    # primary at 0, secondary near 0.5


for s in segs:
    p = phase(s['t'], T0)
    inecl = (np.abs(p) < 0.08) | (np.abs(p - 0.5) < 0.08)
    s['d'] = detrend(s['t'], s['f'], inecl)
    ok = np.isfinite(s['d']); s['t'], s['d'] = s['t'][ok], s['d'][ok]


def template(shifts):
    ps, ds = [], []
    for s, sh in zip(segs, shifts):
        ps.append(phase(s['t'] - sh / 1440, T0)); ds.append(s['d'])
    ps, ds = np.concatenate(ps), np.concatenate(ds)
    edges = np.linspace(-0.25, 0.75, 1001); c = (edges[1:] + edges[:-1]) / 2
    k = np.digitize(ps, edges) - 1
    tm = np.array([np.median(ds[k == j]) if (k == j).sum() > 3 else np.nan for j in range(1000)])
    ok = np.isfinite(tm)
    return lambda x: np.interp(x, c[ok], tm[ok])


grid = np.arange(-60, 60.01, 0.1)


def measure(s, tmpl, which):
    cen = 0.0 if which == 'p' else 0.5
    out = []
    for sh in grid:
        p = phase(s['t'] - sh / 1440, T0)
        m = np.abs(p - cen) < 0.09
        y = s['d'][m]; x = tmpl(p[m])
        A = np.c_[np.ones_like(x), x - 1]
        c, *_ = np.linalg.lstsq(A, y - 1, rcond=None)
        out.append(np.sum((y - 1 - A @ c) ** 2))
    chi = np.array(out)
    p = phase(s['t'], T0); m = np.abs(p - cen) < 0.09
    n = m.sum()
    j = np.argmin(chi)
    sig2 = chi[j] / (n - 3)
    chi = chi / sig2
    lo = max(j - 30, 0); hi = min(j + 31, len(grid))
    a, b, _ = np.polyfit(grid[lo:hi], chi[lo:hi], 2)
    best = -b / (2 * a); err = 1 / np.sqrt(a)
    return best, err, int(n)


shifts = np.zeros(len(segs))
for it in range(4):
    tmpl = template(shifts)
    rows = []
    for s in segs:
        bp, ep, n1 = measure(s, tmpl, 'p'); bs, es, n2 = measure(s, tmpl, 's')
        rows.append(dict(sector=s['sector'], t_mid=float(np.median(s['t'])), prim=bp, eprim=ep,
                         sec=bs, esec=es, n_p=n1, n_s=n2))
    new = np.array([(r['prim'] / r['eprim'] ** 2 + r['sec'] / r['esec'] ** 2) /
                    (1 / r['eprim'] ** 2 + 1 / r['esec'] ** 2) for r in rows])
    print('iter', it, 'max change', np.max(np.abs(new - shifts)).round(2))
    shifts = new
for r, sh in zip(rows, shifts):
    r['comb'] = float(sh); r['ecomb'] = float((1 / r['eprim'] ** 2 + 1 / r['esec'] ** 2) ** -0.5)
    print(f"S{r['sector']:<5d} {r['t_mid']:9.2f}  prim {r['prim']:7.2f}±{r['eprim']:.2f}  "
          f"sec {r['sec']:7.2f}±{r['esec']:.2f}  comb {r['comb']:7.2f}±{r['ecomb']:.2f}")
xs = np.linspace(-0.25, 0.75, 2001)
json.dump(dict(P=P, T0=T0, r_ap=R, rows=rows, tmpl_phase=xs.tolist(), tmpl_flux=template(shifts)(xs).tolist()), open(os.path.join(OUT, f'tim130_r{R}.json'), 'w'), indent=1)
