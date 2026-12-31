"""For reading only: this program needs the light curves of the whole search of 2,825 stars (folder SEARCH), which are not in this folder.
The halves test (each half of the campaign searched by itself, then the other half looked at only at the predicted times) on other light.
halves_many.py star NAME | down I N | mixK I N (scrambled, seed K) | fake I N   ->  halves_<mode>_<I>.jsonl     (down, mix: saved dip grids of all stars; fake: FAKE planets of S 10 to 20 and P 1.5 to 6 d, put into the pixels again)"""
import os; [os.environ.setdefault(k, '1') for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')]
import sys, json, time, zlib, numpy as np; H = 'SEARCH/'; sys.path[:0] = [H + 'faint', H]; import phot
def halves(M):
    lo, hi = M[0][2], M[0][2] + M[0][1] * M[0][3].shape[1]; mid = (lo + hi) / 2; o = [[], []]
    for d, st, l, X in M: i = int((mid - d - l) / st) + 1; j = int((mid + d - l) / st) + 1; o[0].append((d, st, l, X[:, :i])); o[1].append((d, st, l + j * st, X[:, j:]))
    return o
def strength(W, P, T0, d): t, n, e = phot.dips(W, P, T0, d); return float(n.sum() / np.sqrt(e.sum())) if len(n) else 0.
def test(M):
    Q = halves(M); f = [phot.search(q, pmax=30., pmin=.6) for q in Q]; r = []
    for a in (0, 1):
        s, P, T0, d = f[a]; B = Q[1 - a]
        if s <= 0: r.append((0., 0., 0., 0.)); continue
        x = next(x for x in Q[a] if x[0] == d); y = next(x for x in B if x[0] == d); L = x[1] * x[3].shape[1]; n = max(len(phot.dips(Q[a], P, T0, d)[0]), 1); k = abs((y[2] + y[1] * y[3].shape[1] / 2 - T0) / P); dt = k * d * P / (L * np.sqrt(n)) + d / 4; r.append((round(s, 2), round(P, 5), round(max(strength(B, P, T0 + u, d) for u in np.arange(-dt, dt + 1e-9, d / 8)), 2), round(24 * d, 1)))
    same = r[0][1] > 0 and r[1][1] > 0 and abs(r[0][1] / r[1][1] - 1) < .003; return dict(first=r[0], second=r[1], same=bool(same), PASS=bool(same and min(r[0][2], r[1][2]) >= 6))
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'star':
        import vet; Q = json.load(open(H + f'cand/{sys.argv[2]}.json')); r, O, off, Z = vet.load(Q['camp'], Q['gaia']); print(test(phot.Star(Z, O, off).grid())); raise SystemExit
    if mode == 'chance':                                     # upside-down, two scrambled orders and the real light in one reading of the files -> chance_<kind>_<I>.jsonl
        from passes import rows; I, N = int(sys.argv[2]), int(sys.argv[3]); D = 'SEARCH/data/'; t0 = time.time(); R, W = rows('real'), rows('down'); top = lambda d: d['two'][0][0] if d.get('two') else 0.; O = {m: open(H + f'cand/chance_{m}_{I}.jsonl', 'w') for m in ('down', 'mix0', 'mix1', 'real')}
        for s, c in sorted(R)[I::N]:
            with np.load(D + f'grids1/{s}_c{c:02d}.npz') as z: G = [(float(z[f'm{i}'][0]), float(z[f'm{i}'][1]), float(z[f'm{i}'][2]), z[f'x{i}'].astype(float)) for i in range(4)]
            for m, h in O.items():
                M = [(*g[:3], g[3].copy()) for g in G]; M = M if m == 'real' else phot.turn(M) if m == 'down' else phot.scr(M, 1000 * int(m[3:]) + zlib.crc32(s.encode())); h.write(json.dumps(dict(gaia=s, camp=c, other=top(R[s, c]) if m == 'down' else top(W[s, c]), own=top(R[s, c]), **test(M))) + '\n'); h.flush()
        print('done', round(time.time() - t0), 's'); raise SystemExit
    from passes import rows; I, N = int(sys.argv[2]), int(sys.argv[3]); D = 'SEARCH/data/'; h = open(H + f'cand/halves_{mode}_{I}.jsonl', 'w'); t0 = time.time(); R, W = rows('real'), rows('down'); top = lambda d: d['two'][0][0] if d.get('two') else 0.; K = sorted(R)
    if mode == 'fake':
        import run, heads, offs, vet; F = rows('FAKE'); C = [k for k in sorted(F) if F[k].get('two') and 10 <= F[k]['two'][0][0] <= 20 and 1.5 < F[k]['P'] < 6 and abs(F[k]['two'][0][1] / F[k]['P'] - 1) < .005]; C = [C[i] for i in np.random.default_rng(7).permutation(len(C))][:120]; print(len(C), 'FAKE planets', flush=True)
        for s, c in C[I::N]:
            f = F[s, c]; r, O, off, Z = vet.load(c, s); S = phot.Star(Z, O, off); q = np.random.default_rng(zlib.crc32(s.encode()) + c); rs = r['rad']; Rp = float(np.exp(q.uniform(np.log(1.5), np.log(5)))); P = float(np.exp(q.uniform(np.log(1.5), np.log(34)))); T0 = float(np.nanmin(Z['t'][Z['t'] > 0]) + q.uniform(1, 1 + P)); b = float(q.uniform(0, .95)); t = np.nan_to_num(Z['t']); g = run.dip(t, P, T0, Rp / 109.2 / rs, b, rs); yy, xx = np.mgrid[:Z['ap'].shape[0], :Z['ap'].shape[1]]; p = phot.psf(xx, yy, S.x + q.normal(0, .08), S.y + q.normal(0, .08), np.clip(S.w + q.normal(0, .04), .33, .8)); M = phot.Star({**Z, 'cube': Z['cube'].astype(float) - S.F * g[:, None, None] * p * Z['ap']}, O, off).grid(); h.write(json.dumps(dict(FAKE=True, gaia=s, camp=c, P=round(P, 5), Rp=round(Rp, 2), saved=f['two'][0][0], again=round(phot.search(M)[0], 2), **test(M))) + '\n'); h.flush()
    else:
        for s, c in K[I::N]:
            with np.load(D + f'grids1/{s}_c{c:02d}.npz') as z: M = [(float(z[f'm{i}'][0]), float(z[f'm{i}'][1]), float(z[f'm{i}'][2]), z[f'x{i}'].astype(float)) for i in range(4)]
            M = phot.turn(M) if mode == 'down' else phot.scr(M, 1000 * int(mode[3:]) + zlib.crc32(s.encode())); h.write(json.dumps(dict(gaia=s, camp=c, other=top(R[s, c]) if mode == 'down' else top(W[s, c]), own=top(R[s, c]), **test(M))) + '\n')
    h.close(); print('done', round(time.time() - t0), 's')
