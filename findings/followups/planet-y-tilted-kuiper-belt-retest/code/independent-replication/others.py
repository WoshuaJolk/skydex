"""The entry's 250 other objects: does another program, with other orbits and another sorting for resonance, also rule out the published plane?
Run:  uv run --with numpy,scipy python others.py [swaps]     (default 1,000 swaps, a few minutes; others.json holds 30,000)

Statistic: that of the entry. Each object counts as (1-p) f(pole | tilted plane) + p f(pole | plane of the planets), p = its resonant share, f = the paper's law
exp(gamma J.m) / I0(gamma sin(m,r)). Chance: at the place of discovery an orbit and its mirror image are equally likely, so they are swapped at random
(about the plane that is tested; the resonant share always about the plane of the planets) and the fit is repeated in full."""
import csv, json, sys
import numpy as np
from scipy.special import i0e, i1e
from scipy.optimize import minimize, minimize_scalar
from measure import INV, normal, poles, hat

rows = list(csv.DictReader(open('others.csv'))); G = lambda c: np.array([[float(o[k]) for k in c] for o in rows]); num = lambda c: np.array([float(o[c]) if o[c] else np.nan for o in rows])
J, r = poles(G(('x_disc', 'y_disc', 'z_disc')), G(('vx_disc', 'vy_disc', 'vz_disc'))); theirs, ours = num('entry_resonant_share'), num('our_resonant_share'); PRINTED = normal(15, 120)

def cost(k, J, r, p):                                              # minus log likelihood and its slope; k = gamma m
    g = np.linalg.norm(k); q = k - (r @ k)[:, None]*r; x = np.maximum(np.sqrt((q*q).sum(1)), 1e-12); e = i0e(x); la = J @ k - np.log(e) - x; da = J - (i1e(x)/e/x)[:, None]*q
    s = np.sqrt(1 - (r @ INV)**2); y = g*s; e = i0e(y); lb = g*(J @ INV) - np.log(e) - y; db = (J @ INV - i1e(y)/e*s)[:, None]*(k/g)
    t = np.maximum(la, lb); u, v = (1 - p)*np.exp(la - t), p*np.exp(lb - t); return -(t + np.log(u + v)).sum(), -((u/(u + v))[:, None]*da + (v/(u + v))[:, None]*db).sum(0)
def best(J, r, p, starts): o = min((minimize(cost, k, (J, r, p), jac=True, method='BFGS', options=dict(gtol=1e-4)) for k in starts), key=lambda z: z.fun); return -o.fun, o.x
def at(J, r, p, m): return -minimize_scalar(lambda g: cost(np.exp(g)*m, J, r, p)[0], bounds=(0, 5), method='bounded', options=dict(xatol=1e-4)).fun
def mirror(J, r, m): t = hat(np.cross(m, r)); return J - 2*(J*t).sum(1)[:, None]*t

def test(sel, p, n, seed=11):
    j, q, p = J[sel], r[sel], np.minimum(p[sel], 1 - 1e-9); L, k = best(j, q, p, [10*INV, 10*PRINTED]); m = hat(k); a, b = mirror(j, q, INV), mirror(j, q, PRINTED)
    flat, printed = 2*(L - at(j, q, p, INV)), 2*(L - at(j, q, p, PRINTED)); rng = np.random.default_rng(seed); nf = nc = 0
    for _ in range(n):
        s = rng.random(len(j)) < .5; y = np.where(s[:, None], a, j); nf += 2*(best(y, q, p, [10*INV])[0] - at(y, q, p, INV)) >= flat - 1e-3
        locked = rng.random(len(j)) < p; y = np.where((s & ~locked)[:, None], b, np.where((s & locked)[:, None], a, j)); nc += 2*(best(y, q, p, [10*PRINTED])[0] - at(y, q, p, PRINTED)) >= printed - 1e-3
    return dict(objects=len(j), not_resonant=round(float((1 - p).sum()), 1), incl=round(float(np.degrees(np.arccos(m[2]))), 1), node=round(float(np.degrees(np.arctan2(m[0], -m[1])) % 360)), tilt=round(float(np.degrees(np.arccos(m @ INV))), 1),
                flat_2dlogL=round(float(flat), 2), flat_chance=round((nf + 1)/(n + 1), 5), printed_2dlogL=round(float(printed), 2), printed_as_far=int(nc), swaps=n)

def control(sel, p, n=1000, seed=5):
    """belts drawn flat, and drawn with the printed plane, at the same places with the same shares: how often is the printed plane rejected (2 dlogL > 11.83, p < 0.0027)?"""
    j, q, p = J[sel], r[sel], np.minimum(p[sel], 1 - 1e-9); g = np.linalg.norm(best(j, q, p, [10*INV, 10*PRINTED])[1]); rng = np.random.default_rng(seed); out = {}
    def draw(m): t = m - (q @ m)[:, None]*q; s = np.linalg.norm(t, axis=1); t /= s[:, None]; f = rng.vonmises(0, g*s); return np.cos(f)[:, None]*t + np.sin(f)[:, None]*np.cross(q, t)
    for nm, m in (('flat', INV), ('printed', PRINTED)):
        c = 0
        for _ in range(n): y = np.where((rng.random(len(q)) < p)[:, None], draw(INV), draw(m)); c += 2*(best(y, q, p, [10*m])[0] - at(y, q, p, PRINTED)) > 11.83
        out[f'belts drawn {nm}: printed plane rejected'] = c/n
    return out

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; has = np.isfinite(ours); mpc = np.array([o['our_clones_from'] == 'MPC' for o in rows]); out = {}
    print('objects', len(rows), 'with our own share', has.sum(), 'of these from MPC error matrices', mpc.sum(), '; correlation of the shares %.2f' % np.corrcoef(theirs[has], ours[has])[0, 1])
    for nm, sel, p, k in (("entry's shares, our orbits and program", has | True, theirs, n), ("our shares", has, ours, n), ("entry's shares, same objects", has, theirs, n//3), ("our shares, MPC error matrices only", mpc, ours, n//3)):
        out[nm] = test(sel, p, k); print(nm, out[nm], flush=True)
    out['control, our shares'] = control(has, ours); print(out['control, our shares'])
    json.dump(out, open('others.json' if n >= 30000 else 'others_quick.json', 'w'), indent=1)
