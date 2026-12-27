"""Recomputes the numbers on the page from the tables in this folder.   uv run --with numpy python measure.py"""
import csv, numpy as np

T0 = 3400.0                                           # reference day; all times are JD - 2455197.5 on TESS's clock (TDB)
STARS = ('SA114-750', 'SA95-190', 'Feige56')


def load():
    """Gaia brightness per star and band, TESS brightness per star and sector: rows of time, mmag"""
    G, T = {}, {}
    for r in csv.DictReader(open('gaia.csv')):
        for b in ('G', 'BP', 'RP'):                   # Gaia's clock (TCB) runs 20 s ahead of TDB
            if r[b]: G.setdefault((r['star'], b), []).append((float(r['time']) - 20.4 / 86400, 1e3 * float(r[b])))
    for r in csv.DictReader(open('tess.csv')):        # TESS times are JD - 2457000
        T.setdefault((r['star'], int(r['sector'])), []).append((float(r['time']) + 1802.5, float(r['mmag'])))
    return {k: np.array(v) for k, v in G.items()}, {k: np.array(v) for k, v in T.items()}


def waves(t, f, nh=2):
    """a sine of frequency f and its first overtone"""
    return np.concatenate([[np.cos(2 * np.pi * h * f * (t - T0)), np.sin(2 * np.pi * h * f * (t - T0))] for h in range(1, nh + 1)]).T


def base(t, tess):
    """Gaia: a constant. TESS: a constant and a slope for each of the two orbits of a sector (split at the longest gap)"""
    if not tess: return np.ones((len(t), 1))
    first = t <= t[np.argmax(np.diff(t))]; o = []
    for q in (first, ~first):
        if q.sum() > 5: o += [q * 1., q * (t - t[q].mean()) / 10]
    return np.array(o).T


def fit(t, y, f, nh=2, tess=False, clip=5.):
    """least squares; points further than `clip` robust sigma are left out"""
    A = np.hstack([base(t, tess), waves(t, f, nh)]); k = np.ones(len(t), bool)
    for _ in range(8):
        c = np.linalg.lstsq(A[k], y[k], rcond=None)[0]; r = y - A @ c; s = 1.4826 * np.median(abs(r[k] - np.median(r[k]))); n = abs(r) < clip * s
        if (n == k).all(): break
        k = n
    w = c[-2 * nh:]; swing = waves(np.linspace(T0, T0 + 1 / f, 400), f, nh) @ w
    return dict(keep=k, res=r, rms=r[k].std(), half=np.hypot(w[0], w[1]), phase=np.arctan2(-w[1], -w[0]) / 2 / np.pi % 1, swing=np.ptp(swing), far=abs(swing).max(), wave=w, flat=y - A[:, :-2 * nh] @ c[:-2 * nh])


def wrap(x): return (x + .5) % 1 - .5


def errors(t, y, f, tess, rng):
    """error of half-amplitude and phase: signs of the residuals flipped in blocks (1 day for TESS, half a day for Gaia), 300 times"""
    q = fit(t, y, f, 2, tess); k = q['keep']; m = (y - q['res'])[k]; r = q['res'][k]; _, i = np.unique(np.floor(t[k] / (1. if tess else .5)), return_inverse=True); o = []
    for _ in range(300):
        w = fit(t[k], m + r * rng.choice([-1, 1], i.max() + 1)[i], f, 2, tess, 99); o.append((w['half'], wrap(w['phase'] - q['phase'])))
    return np.std(o, 0)


def power(t, y, F):
    """share of the scatter (variance) that a sine explains, for each frequency"""
    y = y - y.mean(); C, S = np.cos(2 * np.pi * np.outer(F, t)), np.sin(2 * np.pi * np.outer(F, t)); C -= C.mean(1)[:, None]; S -= S.mean(1)[:, None]
    cc, ss, cs, yc, ys = (C * C).sum(1), (S * S).sum(1), (C * S).sum(1), C @ y, S @ y
    return (yc**2 * ss + ys**2 * cc - 2 * yc * ys * cs) / (cc * ss - cs * cs) / (y @ y)


def one_clock(sets, err, f, h):
    """best frequency when all data sets share the phase of maximum; each keeps its own level, strength and shape"""
    good = {b: fit(v[0], v[1], f, 2, v[2])['keep'] for b, v in sets.items()}; rms = {b: fit(v[0], v[1], f, 2, v[2])['rms'] for b, v in sets.items()}; w = np.array([1 / err[b][1]**2 for b in sets])
    def chi(f):
        q = [fit(t[good[b]], y[good[b]], f, 2, z, 99) for b, (t, y, z) in sets.items()]; p = np.array([x['phase'] for x in q]); z = np.angle(np.sum(w * np.exp(2j * np.pi * p))) / 2 / np.pi
        return sum(((x['res'] / rms[b])**2).sum() for x, b in zip(q, sets)) + np.sum(w * wrap(p - z)**2), z % 1
    for _ in range(3):
        F = f + np.linspace(-h, h, 81); c = np.array([chi(x)[0] for x in F]); near = c < c.min() + max(4, .02 * np.ptp(c)); a, b, _ = np.polyfit(F[near] - f, c[near], 2); f -= b / 2 / a; h = min(h, 4 / np.sqrt(a))
    return f, 1 / np.sqrt(a), chi(f)[1]


def star(name, G, T, rng, talk=True):
    say = print if talk else lambda *a: None; t, y = G[name, 'G'].T; F = np.arange(.002, 6, 1 / 2e4)
    p = np.concatenate([power(t, y, x) for x in np.array_split(F, 60)]); f = F[p.argmax()]
    if talk: chance = max(max(power(t, z, x).max() for x in np.array_split(F[::3], 20)) for z in (rng.permutation(y) for _ in range(50))); say(f'\n== {name}\nGaia G, all periods from 4 hours to 500 days: best {1 / f:.4f} d, explains {p.max():.2f} of the variance; best of 50 shuffled copies {chance:.2f}')
    sets = {b: (*G[name, b].T, False) for b in ('G', 'BP', 'RP')}; sectors = sorted(s for a, s in T if a == name); sets.update({f'TESS {s}': (*T[name, s].T, True) for s in sectors})
    err = {b: errors(t, y, f, z, rng) for b, (t, y, z) in sets.items()}; own = {b: sets[b] for b in ('G', 'BP', 'RP')}
    fg, eg, pg = one_clock(own, err, f, 2e-4); fj, ej, pj = one_clock(sets, err, fg, 5e-5); tg = sets['G'][0].mean()
    say(f'period: Gaia alone {1 / fg:.5f} +- {eg / fg**2:.5f} d, Gaia and TESS {1 / fj:.5f} +- {ej / fj**2:.5f} d; brightest at BJD(TDB) {2455197.5 + T0 + pj / fj:.2f}')
    for b, (t, y, z) in sets.items():
        q = fit(t, y, fj, 2, z); s = f'  {b:8s} n {q["keep"].sum():3d}, left out {(~q["keep"]).sum()}, mean year {2000 + (t.mean() + 3653) / 365.25:.1f}: half-amplitude {q["half"]:5.2f} +- {err[b][0]:.2f} mmag, full swing {q["swing"]:4.1f}, at most {q["far"]:.1f} from the mean, scatter around the fit {q["rms"]:.2f}'
        if z: s += f'; brightest {wrap(fit(t, y, fg, 2, z)["phase"] - pg):+.3f} +- {np.hypot(err[b][1], eg * abs(t.mean() - tg)):.3f} of a period from the time Gaia alone predicts'
        say(s)
    for s in sectors: t, y = T['comparison-' + name, s].T; say(f'  comparison star in TESS {s}: half-amplitude {fit(t, y, fj, 1, True)["half"]:.2f} mmag at this period')
    return dict(f=fj, phase=pj, sets=sets, sectors=sectors)


def neighbours():
    R = list(csv.DictReader(open('neighbours.csv')))
    for a in STARS[:2]:
        q = [float(r['share']) for r in R if r['around'] == a]; print(f'{a}: {len(q) - 1} other Gaia stars within 1.5 degrees and 1.5 mag; the period explains {q[0]:.2f} of the variance of the star itself and at most {max(q[1:]):.2f} of any other')


def shared(G, found):
    """Gaia's own small errors: the median change of the steady neighbours at each passage, its size at the star's period, and the star without it"""
    R = list(csv.DictReader(open('shared.csv')))
    for a, b in (STARS[:2], STARS[1::-1]):
        t, y = G[a, 'G'].T; m = np.array([float(r['change_mmag']) for r in R if r['star'] == a]); f = found[a]['f']; A = np.hstack([np.ones((len(t), 1)), waves(t, f, 1)]); c = np.linalg.lstsq(A, m, rcond=None)[0]
        print(f"{a}: {min(int(r['neighbours']) for r in R if r['star'] == a)} or more steady neighbours at each passage; half-amplitude they share at this period {np.hypot(c[1], c[2]):.2f} mmag; the star {fit(t, y, f)['half']:.1f} mmag, without the shared part {fit(t, y - m, f)['half']:.1f}; share of its variance explained by its own period {power(t, y, np.array([f]))[0]:.2f}, by the period of {b} {power(t, y, np.array([found[b]['f']]))[0]:.2f}")


def group(limit=5.):
    """share of stars whose G scatter is `limit` mmag above the usual one at that brightness, and whose BP and RP follow G"""
    A, B = ({k: np.array([float(r[k] or 'nan') for r in csv.DictReader(open(f))]) for k in ('G', 'bp_rp', 'scatter_mmag', 'follows')} for f in ('standards.csv', 'control_stars.csv'))
    grid = np.arange(6, 19, .25); usual = []
    for g in grid:
        for h in (.25, .5, 1, 2, 3):
            q = B['scatter_mmag'][abs(B['G'] - g) < h]
            if len(q) >= 40: break
        usual.append(np.median(q) if len(q) >= 40 else np.nan)
    usual = np.array(usual); ok = np.isfinite(usual); share = []
    for D in (A, B):
        n = np.interp(D['G'], grid[ok], usual[ok]); D['moves'] = (D['scatter_mmag'] > 2 * n) & (D['scatter_mmag']**2 - n**2 > limit**2) & (D['follows'] == 1)
        D['cell'] = np.digitize(np.nan_to_num(D['bp_rp'], nan=1), [-2, -.3, 0, .3, .5, .8, 1, 1.2, 1.5, 1.8, 2.2, 9]) * 10 + np.digitize(D['G'], [0, 10, 12, 14, 15, 16, 20])
    C = {c: B['moves'][B['cell'] == c] for c in np.unique(B['cell'])}; e = np.array([C[c].mean() if c in C and len(C[c]) >= 10 else np.nan for c in A['cell']]); k = np.isfinite(e); m = A['moves'][k]
    print(f'above {limit:.0f} mmag: {A["moves"].sum()} of {len(k)} Landolt stars; of the {k.sum()} with at least 10 Gaia stars of like brightness and colour {m.sum()} = {100 * m.mean():.1f} +- {100 * np.sqrt(m.mean() * (1 - m.mean()) / k.sum()):.1f}%, against {100 * e[k].mean():.1f}% of those Gaia stars')


if __name__ == '__main__':
    G, T = load(); rng = np.random.default_rng(1)
    found = {s: star(s, G, T, rng) for s in STARS}
    print(); neighbours(); shared(G, found); print(); group(5.); group(10.)
