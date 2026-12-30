"""Can N waves of constant size, close together in rhythm (within LIM per day of 13.1617), make the whole record?   python steady_waves.py [COPIES] [LIM] [NMAX]
Data: Gaia G, ASAS-SN V and g, TESS. Every survey may see every wave with its own size and phase; only the N rhythms are shared. That is the most forgiving version.
The yardstick is a separate wave in every stretch of data (7 Gaia windows, half seasons of ASAS-SN, TESS sectors); errors are set so that it fits as well as it should.
"worse by": chi2 of the N steady waves minus chi2 of the yardstick. By chance alone it would be about the difference in free numbers.
Copies: the best N-wave model plus noise, fitted in the same way; they show how badly a truly steady star would do by chance.
"shared": the stricter version in which the surveys differ only by one factor per band."""
import sys, os, itertools, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from wave import *
NC, LIM, NM = int(sys.argv[1]) if len(sys.argv) > 1 else 0, float(sys.argv[2]) if len(sys.argv) > 2 else .0035, int(sys.argv[3]) if len(sys.argv) > 3 else 3
rng = np.random.default_rng(1); FINE = LIM/350; grid = np.arange(-350, 351)*FINE; J = len(grid); D = {}
def add(b, t, y, e, O, stretch, sm=1.):
    w = 1/e; O = O*w[:, None]; Q, _ = np.linalg.qr(O); a = TAU*(F0 + grid)*(t - ZERO)[:, None]; proj = lambda X: X - Q@(Q.T@X)
    D.setdefault(b, []).append((proj((np.concatenate([np.cos(a), np.sin(a)], 1)*sm*w[:, None])), proj(y*w), stretch, Q))
t, m, e = gaia(); W = [2014, 2015.5, 2016.5, 2017.5, 2018.2, 2018.6, 2019.3, 2020.1]; y0 = year(t); k = np.ones(len(t), bool); r = np.zeros(len(t))
for a, b in zip(W[:-1], W[1:]):        # the same wild visits left out as in measure.py
    i = np.flatnonzero((y0 >= a) & (y0 < b)); i = i[abs(m[i] - np.median(m[i])) < .06]; k[(y0 >= a) & (y0 < b)] = False
    for _ in range(4):
        z = abs(fit(t[i], m[i], e[i])[2]/e[i])
        if z.max() < 4*max(1, 1.4826*np.median(z)): break
        i = np.delete(i, z.argmax())
    k[i] = True
t, m, e = t[k], m[k], e[k]; add('Gaia G', t, m - np.median(m), e, np.ones((len(t), 1)), np.digitize(year(t), W))
d = pd.read_csv(H + 'asassn.csv')
for b in ('V', 'g'):
    v = visits(d[d.band == b]); v = v[year(v.t) >= 2015.3]; yr = year(v.t.values); st = np.floor(2*(yr - .2 - .02)); s, n = np.unique(st, return_counts=True)
    for q in s[n < 20]: st[st == q] = s[n >= 20][np.argmin(abs(s[n >= 20] - q))]
    add('ASAS-SN ' + b, v.t.values, v.y.values, v.e.values, pd.get_dummies(v.camera).values.astype(float), st)
d = pd.read_csv(H + 'tess.csv')
for s in d.sector.unique():
    t, y, e, O, sm = tess(s, d); p, C, _ = tess_wave(s, d); C1 = fit(t, y, e, O, smear=sm)[1]; add('TESS', t, y, e*np.sqrt(C[0, 0]/(np.trace(C1)/2)), O, np.zeros(len(t)), sm)
mid = 350; dof = 0; S = {}
def own(b, y):      # chi2 left by a separate wave in every stretch of one survey
    c2, i0 = 0, 0
    for X_, _, st, _ in D[b]:
        z = y[i0:i0 + len(st)]; i0 += len(st)
        for q in np.unique(st): M = X_[st == q][:, [mid, mid + J]]; v = z[st == q]; c2 += v@v - (M.T@v)@np.linalg.solve(M.T@M, M.T@v)
    return c2
for b, L in D.items():
    n = sum(len(z[1]) - 2*len(np.unique(z[2])) - z[3].shape[1] for z in L); f = own(b, np.concatenate([z[1] for z in L]))/n; S[b] = f if b != 'TESS' else max(1, f); dof += sum(2*len(np.unique(z[2])) for z in L)
    print(f'{b:9s} {sum(len(z[1]) for z in L):5d} points in {sum(len(np.unique(z[2])) for z in L)} stretches; errors multiplied by {np.sqrt(S[b]):.2f}')
X = {b: np.concatenate([z[0] for z in L])/np.sqrt(S[b]) for b, L in D.items()}; Y = {b: np.concatenate([z[1] for z in L])/np.sqrt(S[b]) for b, L in D.items()}; N = {b: x.T@x for b, x in X.items()}; B = list(X)
ref = lambda Y_: sum(own(b, Y_[b]*np.sqrt(S[b]))/S[b] for b in B); R0 = ref(Y); print(f'a separate wave in every stretch ({dof} numbers): chi2 {R0:.0f}'); RIDGE = 1/.1**2     # ridge: sizes above 100 mmag are unwelcome
def chi(ix, h, yy, kb=None):
    """chi2 for many sets of rhythms at once; ix (sets, n) into the fine grid"""
    I = np.concatenate([ix, ix + J], 1); n = I.shape[1]; E = np.eye(n)*RIDGE
    if kb: M = sum(kb[b]**2*N[b][I[:, :, None], I[:, None, :]] for b in B) + E; v = sum(kb[b]*h[b][I] for b in B); return sum(yy.values()) - (v*np.linalg.solve(M, v[:, :, None])[:, :, 0]).sum(1)
    o = 0
    for b in B: v = h[b][I]; o = o + yy[b] - (v*np.linalg.solve(N[b][I[:, :, None], I[:, None, :]] + E, v[:, :, None])[:, :, 0]).sum(1)
    return o
def descend(ix, h, yy, kb=None):
    ix = np.array(ix); best = np.inf
    for step in (12, 4, 1, 1):
        for _ in range(8):
            for i in range(len(ix)):
                lo = np.arange(J) if step == 12 else np.clip(ix[i] + np.arange(-30, 31)*step, 0, J - 1); T = np.repeat(ix[None], len(lo), 0); T[:, i] = lo; T = T[(abs(np.delete(T, i, 1) - lo[:, None]) >= 6).all(1)]
                if len(T): c = chi(T, h, yy, kb); ix = T[c.argmin()].copy()
            now = chi(ix[None], h, yy, kb)[0]
            if best - now < .02: best = min(best, now); break
            best = now
    return best, np.sort(ix)
COM = {}
def search(n, h, yy, step, top, extra=(), kb=None):
    if (n, step) not in COM: COM[n, step] = np.array(list(itertools.combinations(range(350 % step, J, step), n)), dtype=np.int32)
    G = COM[n, step]; c = np.concatenate([chi(G[i:i + 20000], h, yy, kb) for i in range(0, len(G), 20000)]); o = []
    for j in np.argsort(c)[:3000]:
        if all(abs(G[j] - q).max() > step for q in o): o.append(G[j])
        if len(o) >= top: break
    return min((descend(q, h, yy, kb) for q in o + list(extra)), key=lambda r: r[0])
h0 = {b: X[b].T@Y[b] for b in B}; y2 = {b: Y[b]@Y[b] for b in B}; out = dict(numbers_of_separate_waves=int(dof))
for n in range(2, NM + 1):
    c, ix = search(n, h0, y2, 10 if n < 4 else 14, 20, [np.sort(rng.choice(J, n, False)) for _ in range(20)]); nd = dof - n - 2*n*len(B); coef = {b: np.linalg.solve(N[b][np.ix_(q, q)] + np.eye(2*n)*RIDGE, h0[b][q]) for q in [np.r_[ix, ix + J]] for b in B}
    print(f'{n} steady waves: chi2 worse than separate waves by {c - R0:.0f}, with {nd} numbers fewer; rhythms {" ".join("%+.5f" % (grid[i]) for i in ix)}', flush=True); out[f'{n} waves'] = dict(worse_by=round(c - R0), fewer_numbers=int(nd))
    print('     sizes in mmag: ' + '; '.join(b + ' ' + ' '.join('%.1f' % (1e3*np.hypot(coef[b][i], coef[b][i + n])) for i in range(n)) for b in B))
    if NC:
        o = []
        for _ in range(NC):
            hc, yc, z_ = {}, {}, {}
            for b in B:
                z = X[b][:, np.r_[ix, ix + J]]@coef[b]; w = []        # the noise loses its constants and trends as the data did
                for x_, y_, _, Q in D[b]: u = rng.normal(size=len(y_)); w.append(u - Q@(Q.T@u))
                z = z + np.concatenate(w); hc[b] = X[b].T@z; yc[b] = z@z; z_[b] = z
            o.append(search(n, hc, yc, 14 if n < 4 else 20, 5, [ix])[0] - ref(z_))
        o = np.array(o); print(f'     {NC} copies of a truly steady star: worse by {np.median(o):.0f} in the middle, {o.max():.0f} at most; as bad as the star: {(o >= c - R0).sum()}', flush=True); out[f'{n} waves'].update(copies=NC, copies_median=round(float(np.median(o))), copies_largest=round(float(o.max())))
    kb = {'Gaia G': 1., 'ASAS-SN V': 1.2, 'ASAS-SN g': 1.4, 'TESS': .85}; ix2 = ix
    for _ in range(6):      # shared sizes and phases, one factor per band
        c2, ix2 = search(n, h0, y2, 10, 10, [ix2], kb) if _ == 0 and n < 4 else descend(ix2, h0, y2, kb); q = np.r_[ix2, ix2 + J]; M = sum(kb[b]**2*N[b][np.ix_(q, q)] for b in B); a = np.linalg.solve(M + np.eye(2*n)*RIDGE, sum(kb[b]*h0[b][q] for b in B)); kb = {b: 1. if b == 'Gaia G' else float(a@h0[b][q]/(a@N[b][np.ix_(q, q)]@a)) for b in B}
    print(f'     shared version: worse by {c2 - R0:.0f}, with {dof - 3*n - 3} numbers fewer; factors {" ".join("%s %.2f" % (b, kb[b]) for b in B[1:])}', flush=True); out[f'{n} waves'].update(shared_worse_by=round(c2 - R0), shared_fewer_numbers=int(dof - 3*n - 3))
if LIM == .0035: json.dump(out, open(H + f'steady_waves_{NC}_copies.json' if NC else H + 'steady_waves.json', 'w'), indent=1)
