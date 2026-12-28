#!/usr/bin/env python3
"""Step 2: does the star's light follow the orbit? Uses the 41 raw spectra, not Gaia's own (invalid) speeds.
Run after orbit.py. Writes speeds.json and curves.npz (about 4 minutes)."""
from scipy.special import wofz
from common import *
orb = json.load(open(path("orbit.json")))["best_orbit"]; sp = Spectra(); ok = sp.good; allv = np.arange(sp.n); out = {}
shape = speed_shape(sp.t, orb["P"], orb["e"], np.radians(orb["w"]), orb["tp"])
comp = np.genfromtxt(path("comparison_spectra.csv"), delimiter=",", names=True); star = {k: star_line(comp[k]) for k in comp.dtype.names[1:]}
sp.fit_noise(np.array([star["c51"](v) for v in 80 * shape])); par = np.array(sp.par)
out["spectra"] = dict(used=len(ok), left_out=["s%d" % (i + 1) for i in DAMAGED], ripple_size_left_out=rnd(par[DAMAGED, 1]), ripple_size_median=rnd(np.median(par[ok, 1]))[0])

# line shapes fitted freely: calcium triplet (narrow) and hydrogen Paschen lines (broad), vacuum wavelengths
CA = np.array([850.036, 854.444, 866.452]); PA = np.array([844.04, 846.96, 850.48, 854.77, 860.07, 866.74, 875.29]); LEVEL = np.array([18, 17, 16, 15, 14, 13, 12])
def voigt(x, s, g): z = s * np.sqrt(2); return np.real(wofz((x + 1j * g) / z)) / np.real(wofz(1j * g / z))
def lines(q, v, which="both"):
    lam = WB / (1 + np.asarray(v, float)[..., None] / C); d = np.zeros(lam.shape)
    if which != "H":
        for a, c in zip(q[:3], CA): d += a * np.exp(-.5 * ((lam - c) / np.hypot(q[3], .014)) ** 2)
    if which != "Ca":
        for n, c in zip(LEVEL, PA): d += q[4] * max(1 + q[5] * (14 - n), 0) * voigt(lam - c, abs(q[6]) + .02, abs(q[7]) + .01)
    return -d
def fit_shapes(K=None):
    fr = lambda p: (sp.white((sp.F - 1 - lines(p[:8], p[8] + (p[9] if K is None else K) * shape))[:, None], 3)[ok, 0]).ravel()
    p0 = [.2, .28, .2, .08, .23, .12, .55, .1, 0] + ([80.] if K is None else []); return least_squares(fr, p0, x_scale=[.05, .05, .05, .05, .05, .05, .1, .1, 20] + ([20] if K is None else []), max_nfev=30)
mov, still = fit_shapes(), fit_shapes(0.); err = np.sqrt(np.diag(np.linalg.inv(mov.jac.T @ mov.jac)))
out["free_line_shapes"] = dict(K=rnd([mov.x[9], err[9]], 1), gamma=rnd([mov.x[8], err[8]], 1), gain_over_no_motion=round(2 * (still.cost - mov.cost), 1)); print(out)
own = lambda q: (lambda v: 1 + lines(q, v)); shapes = {"own": own(mov.x), "c51": star["c51"], "c59": star["c59"], "c47": star["c47"], "own_no_motion": own(still.x)}
CV = {(n, b): sp.curves(f, b) for n, f in shapes.items() for b in (3, 24)}; np.savez_compressed(path("curves.npz"), **{f"{n}_{b}": c for (n, b), c in CV.items()})
rng = np.random.default_rng(7); perms = [rng.permutation(len(ok)) for _ in range(2000)]
out["swing_on_positions_orbit"] = {}
for (n, b), c in CV.items():
    K, e, g, gam = swing(c[ok], shape[ok]); sh = np.array([swing(c[ok], shape[ok][p])[2] for p in perms])
    out["swing_on_positions_orbit"][f"{n}, {b} background terms"] = dict(K=round(K, 1), error=round(e, 1), gain=round(g, 1), all_41=rnd(swing(c, shape)[:3], 1), shuffles_as_good=int((sh >= g).sum()), shuffles=len(sh)); print(n, b, out["swing_on_positions_orbit"][f"{n}, {b} background terms"])
c = CV["c51", 3]; mid = np.median(sp.t); num = np.arange(sp.n) + 1
out["subsets_c51"] = {k: rnd(swing(c[m], shape[m])[:3], 1) for k, m in dict(first_half=ok[sp.t[ok] < mid], second_half=ok[sp.t[ok] >= mid], odd=ok[num[ok] % 2 == 1], even=ok[num[ok] % 2 == 0], no_deblended=ok[~sp.deblended[ok]]).items()}
loo = [swing(c[np.setdiff1d(ok, i)], shape[np.setdiff1d(ok, i)])[:3] + (i + 1,) for i in ok]; w = min(loo, key=lambda z: z[2]); out["strongest_single_spectrum_c51"] = dict(name=f"s{w[3]}", without_it=rnd(w[:3], 1), K_range=rnd([min(z[0] for z in loo), max(z[0] for z in loo)], 1)); print(out["subsets_c51"], out["strongest_single_spectrum_c51"])

# period from the spectra alone, circular orbits
f = np.arange(1 / 400, 1 / 20, 1 / 18900); out["period_from_spectra_alone"] = {}
for n in ("own", "c51", "own_no_motion"):
    for lab, ep in (("39", ok), ("41", allv)):
        g = np.array([max(swing(CV[n, 3][ep], np.sin(2 * np.pi * (sp.t[ep] * x + p)))[2] for p in np.arange(8) / 16) for x in f]); top = []
        for j in np.argsort(-g):
            if all(abs(f[j] - f[k]) > .5 / 1890 for k in top): top.append(j)
            if len(top) == 4: break
        out["period_from_spectra_alone"][f"{n}, {lab} spectra"] = [[round(1 / f[j], 1), round(float(g[j]), 1)] for j in top]
print(out["period_from_spectra_alone"])

# do calcium and hydrogen move together? and how well is a known swing recovered with the real noise?
A = {k: sp.white(np.broadcast_to(np.array([lines(mov.x, v, k) for v in VG]), (sp.n, len(VG), NB)), 3) for k in ("Ca", "H")}
N = {k: (a ** 2).sum(-1) for k, a in A.items()}; X = np.einsum("evn,eun->evu", A["Ca"], A["H"]); base = sp.white((sp.F - 1)[:, None], 3)[:, 0]
near = lambda v: np.clip(np.rint((v - VG[0]) / 6).astype(int), 0, len(VG) - 1); K1, K2, G = np.arange(0., 181, 12), np.arange(-180., 241, 12), np.arange(-30., 31, 10)
i1 = near(G[:, None, None] + K1[None, :, None] * shape[ok]); i2 = near(G[:, None, None] + K2[None, :, None] * shape[ok]); cross = X[ok, i1[:, :, None], i2[:, None]].sum(-1)
def split(d):
    a = (N["Ca"][ok] - 2 * np.einsum("evn,en->ev", A["Ca"][ok], d[ok])); b = (N["H"][ok] - 2 * np.einsum("evn,en->ev", A["H"][ok], d[ok])); k = np.arange(len(ok))
    c = a[k, i1].sum(-1)[:, :, None] + b[k, i2].sum(-1)[:, None] + 2 * cross; j = np.unravel_index(c.argmin(), c.shape)
    ksame = np.array([[np.argmin(abs(K2 - x))] for x in K1])[:, 0]; same = c[:, np.arange(len(K1)), ksame]; js = np.unravel_index(same.argmin(), same.shape); return K1[j[1]], K2[j[2]], same.min() - c.min(), K1[js[1]]
real = split(base); v0 = near(mov.x[8] + mov.x[9] * shape); k = np.arange(sp.n); left = base - A["Ca"][k, v0] - A["H"][k, v0]; sim = {}
for Kt in (0., 60., 92.):
    v = near(Kt * shape); m = A["Ca"][k, v] + A["H"][k, v]; sim[Kt] = np.array([split(m + rng.choice([-1, 1], sp.n)[:, None] * left) for _ in range(500)])
s = sim[92.]; out["calcium_and_hydrogen"] = dict(K_calcium=float(real[0]), K_hydrogen=float(real[1]), gain_of_separate_speeds=round(float(real[2]), 1), chance_of_such_a_gap=round(float((abs(s[:, 0] - s[:, 1]) >= real[0] - real[1]).mean()), 3), chance_of_such_a_gain=round(float((s[:, 2] >= real[2]).mean()), 3), scatter_K_hydrogen=round(float(s[:, 1].std()), 0), simulations=500)
out["known_swing_recovered"] = {str(int(a)): dict(mean=round(float(b[:, 3].mean()), 1), scatter=round(float(b[:, 3].std()), 1)) for a, b in sim.items() if a > 0}; print(out["calcium_and_hydrogen"], out["known_swing_recovered"])
save("speeds.json", out)
