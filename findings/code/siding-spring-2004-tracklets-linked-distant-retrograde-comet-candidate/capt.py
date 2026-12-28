"""Second search: objects bound to the Sun on steep or backwards orbits (inclination > 60 deg), where captured interstellar objects are most likely to be told from ordinary ones.

    python capt.py OUT real|control FIRST LAST [WORKER N_WORKERS] [every STEP windows]
Same linking as link.py; only the energy range, the tilt cut and the fakes differ."""
import json, sys, time
from link import *
import plant, run
CE, SE = np.cos(np.radians(23.4392911)), np.sin(np.radians(23.4392911))
CUT, FINAL = np.cos(np.radians(50.)), 60.       # looser while linking, because single tracklets are uncertain
EMIN, EMAX = -GM / (2 * 1.7), (4 / KMS) ** 2 / 2


def grid_bound():
    g = []
    for u in np.arange(1 / RMAX, 1 / RMIN, .009):
        r = 1 / u; dv = min(max(.0009 * r * r, .8 / KMS), 14 / KMS); vm = np.sqrt(2 * GM / r); n = int(np.ceil(vm / dv)); g += [(r, x) for x in np.linspace(-vm, vm, 2 * n + 1)]
    return np.array(g)


@njit(error_model='numpy', cache=True)
def steep(out, idx, k, cut):
    """keep only states tilted by more than the cut; packs them in place"""
    m = 0
    for i in range(k):
        x = out[i, :3]; v = out[i, 3:]
        hx = x[1] * v[2] - x[2] * v[1]; hy = x[2] * v[0] - x[0] * v[2]; hz = x[0] * v[1] - x[1] * v[0]
        if (-SE * hy + CE * hz) < cut * np.sqrt(hx * hx + hy * hy + hz * hz):
            for j in range(6): out[m, j] = out[i, j]
            idx[m] = idx[i]; m += 1
    return m


def tilt(X, cov):
    """inclination and its error, degrees"""
    f = lambda Y: elements(Y)['i']; i = f(X); J = np.array([(f(X + d) - f(X - d)) / (2 * h) for h, d in zip([1e-6] * 3 + [1e-8] * 3, np.diag([1e-6] * 3 + [1e-8] * 3))]); return i, np.sqrt(max(J @ cov @ J, 0))


def search_steep(dw, t0, G, stats=None):
    w = prepare(dw); core = np.flatnonzero(np.abs(dw['mjd'] - t0) < HALF); g = {k: v[core] for k, v in w.items()}; S = stats if stats is not None else {}
    n = len(core); out = np.empty((n, 6)); idx = np.empty(n, int); seen = {}; fits = {}
    day = np.floor(g['T'] - t0 + HALF + 1).astype(np.int64); near = np.empty((n, int(2 * HALF) + 3), np.int64); dist = np.empty(near.shape)
    ev = 1.3 * g['sr'] / np.sqrt(2) / g['st'] * TV; ep = ev / TV * np.abs(g['T'] - t0)
    for r0, rd in G:
        k = carry(r0, rd, t0, g['T'], g['P'], g['V'], g['U'], g['W'], EMIN, EMAX, out, idx); k = steep(out, idx, k, CUT)
        if k < SEED_NIGHTS: continue
        A = out[:k].copy(); I = idx[:k].copy(); p = cKDTree(A).query_pairs(EPS, output_type='ndarray')
        for i in np.flatnonzero(nearest(A, p, day[I], near[:k], dist[:k], ep[I], ev[I]) >= SEED_NIGHTS):
            m = np.r_[i, near[i][near[i] >= 0]]; ii = np.sort(I[m]); key = ii.tobytes(); tight = A[m].std(0).max(); old = seen.get(key, (9., 0))
            if old[1] < 0 or old[1] > 5 or tight > .8 * old[0]: continue
            seen[key] = (tight, old[1] + 1); c = A[m].mean(0) * r0; S['groups'] = S.get('groups', 0) + 1
            z = solve(g, ii, np.r_[c[:3], c[3:] / TV], t0, SEED_NIGHTS)
            if z is None: continue
            seen[key] = (tight, -1); key = z[0].tobytes()
            if key not in fits or z[3] < fits[key][3]: fits[key] = z
    S['seed fits'] = len(fits); best = {}
    for ii, X, cov, chi in fits.values():
        i, si = tilt(X, cov)
        if i < 40 and i + 3 * si < FINAL: S['flat'] = S.get('flat', 0) + 1; continue
        ii, X, cov, chi = extend(w, core[ii], X, cov, chi, t0)
        if nights(w['T'][ii]) < MIN_NIGHTS: continue
        i, si = tilt(X, cov); e, s = vinf_sigma(X, cov); f = dict(ii=ii, X=X, cov=cov, chi=chi, e=e, sigma=s, si=si, nights=nights(w['T'][ii])); k = ii.tobytes()
        if k not in best or chi < best[k]['chi']: best[k] = f
    return sorted(best.values(), key=lambda f: (-f['nights'], f['chi'])), w


def population(n, rng):
    """bound, tilted 60-180 deg: distance now uniform in 2-14 au, a log-uniform 2-300 au, perihelion > 1.5 au, directions otherwise random"""
    Q = []
    while len(Q) < n:
        r = rng.uniform(2, 14); a = np.exp(rng.uniform(np.log(2), np.log(300))); v2 = 2 * GM / r - GM / a
        if v2 <= 0: continue
        x = rng.normal(size=3); x *= r / np.linalg.norm(x); v = rng.normal(size=3); v *= np.sqrt(v2) / np.linalg.norm(v); X = np.r_[x, v]; el = elements(X)
        if el['i'] > FINAL and el['q'] > 1.5: Q.append(X)
    return np.array(Q)


def fakes(d, t0, rng, n=1000):
    g = prepare(d); Q = []; T = []
    for X in population(n, rng):
        q = plant.observe(d, g, X, t0, rng)
        if q is None: continue
        c = np.sort(q['mjd'][np.abs(q['mjd'] - t0) < HALF])
        if len(c) and nights(c) >= SEED_NIGHTS and nights(np.sort(q['mjd'])) >= MIN_NIGHTS:
            el = elements(X); q['own'] = np.full(len(q['mjd']), len(Q)); Q.append(q); T.append(dict(r=float(el['r']), i=float(el['i']), e=float(el['e']), nights=int(nights(np.sort(q['mjd'])))))
    return Q, T


if __name__ == '__main__':
    out, mode, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); wk, nw = (int(x) for x in sys.argv[5:7]) if len(sys.argv) > 6 else (0, 1); step = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    os.makedirs(out, exist_ok=True); D = load('data/tracklets_705fixed.npz'); G = grid_bound()
    for j, t0 in enumerate(np.arange(a, b, 15. * step)):
        p = f'{out}/{mode}_{t0:.0f}.json'
        if j % nw != wk or os.path.exists(p): continue
        d = window(D, t0, WIDE); core = int((np.abs(d['mjd'] - t0) < HALF).sum()); own = None; T = []; t = time.time(); st = {}
        if core < 50: continue
        if mode == 'control':
            rng = np.random.default_rng(int(t0) + 7); Q, T = fakes(d, t0, rng); d = scramble(d, rng); d['own'] = np.full(len(d['mjd']), -1)
            if Q: d = {k: np.concatenate([d[k]] + [q[k] for q in Q]) for k in d}
            o = np.argsort(d['mjd']); d = {k: v[o] for k, v in d.items()}; own = d.pop('own')
        F, w = search_steep(d, t0, G, st); R = [dict(run.record(f, w, d, own), si=round(float(f['si']), 3)) for f in F]
        json.dump(dict(t0=t0, core=core, stats=st, seconds=round(time.time() - t, 1), fakes=T, found=R), open(p + '.tmp', 'w')); os.rename(p + '.tmp', p)
        print(mode, int(t0), core, st, len(F), '%.0f s' % (time.time() - t), flush=True)
