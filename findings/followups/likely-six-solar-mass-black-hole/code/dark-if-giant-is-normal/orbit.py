#!/usr/bin/env python3
"""Step 1: the orbit from Gaia's positions alone. Writes orbit.json and samples.npz (about 4 minutes)."""
from common import *
p = Positions(); chi0, plx0, r0 = p.straight(); b = p.fit(); out = dict(passes=p.n, chi2_straight_path=round(chi0, 1), chi2_orbit=round(b["chi2"], 1), dof_orbit=p.n - 12)
out["best_orbit"] = {k: round(v, 4) for k, v in b.items()}; out["corrected_parallax_mas"] = round(b["plx"] + BIAS, 3); print(out)
scale = float(np.sqrt(b["chi2"] / (p.n - 12))); out["error_scale_used_below"] = round(scale, 3)

def search(y):
    """Best chi2 at each period from 20 to 2500 days (e = 0, .3, .5, .7; 12 phases)."""
    f = np.arange(1 / 2500, 1 / 20, 1 / 7600); A0 = np.c_[p.base, p.pf] / p.sig[:, None]; Q = np.linalg.qr(A0)[0]; y = y - Q @ (Q.T @ y); best = np.full(len(f), np.inf)
    for i, H in enumerate(GRID):
        b = np.einsum("jnk,n->jk", H[0], y); best[i] = y @ y - np.einsum("jk,jk->j", b, H[1](b)).max()
    return 1 / f, best
f = np.arange(1 / 2500, 1 / 20, 1 / 7600); Q0 = np.linalg.qr(np.c_[p.base, p.pf] / p.sig[:, None])[0]; GRID = []
for fr in f:
    O = np.array([p.orbit_columns(1 / fr, e, ph / fr) / p.sig[:, None] for e in (0, .3, .5, .7) for ph in np.arange(12) / 12]); O = O - np.einsum("nk,jkm->jnm", Q0, np.einsum("nk,jnm->jkm", Q0, O))
    H = np.linalg.inv(np.einsum("jna,jnb->jab", O, O) + 1e-9 * np.eye(4)); GRID.append((O, lambda b, H=H: np.einsum("jab,jb->ja", H, b)))
per, c = search(p.y / p.sig); far = abs(1 / per - 1 / b["P"]) > 3 / 1896
out["period_search"] = dict(best_days=round(float(per[c.argmin()]), 1), best_chi2=round(float(c.min()), 1), next_days=round(float(per[far][c[far].argmin()]), 1), next_chi2=round(float(c[far].min()), 1))
rng = np.random.default_rng(5); s = [search(r0[rng.permutation(p.n)])[1].min() for _ in range(300)]
out["shuffled_positions"] = dict(trials=300, lowest_chi2=round(float(min(s)), 1), median_chi2=round(float(np.median(s)), 1)); print(out["period_search"], out["shuffled_positions"])

ph = ((p.t - b["tp"]) / b["P"] + .5) % 1 - .5; out["phase_gap_at_closest_approach"] = rnd([ph[ph < 0].max(), ph[ph >= 0].min()], 3)
pair = np.where(abs(p.t / YR + 2017.5 - 2018.8850) < 4e-4)[0]; out["two_visits_that_matter_most"] = rnd(2017.5 + p.t[pair] / YR, 4)
keep = {}
for name, drop in (("all", []), ("without_2018.885_pair", pair)):
    q = Positions(scale, drop); S = np.concatenate([q.sample(q.fit(), seed=k) for k in (1, 2)]); d = unpack(S); m = mass_from_x(d["x"], np.clip(np.random.default_rng(3).normal(2.7, .45, len(S)), .5, None))
    out["positions_only_" + name] = dict(mass=rnd(quant(m)), K=rnd(quant(d["K"]), 1), e=rnd(quant(d["e"])), corrected_parallax=rnd(quant(d["plx"]), 3), distance_pc=rnd(quant(1000 / d["plx"]), 0)); keep[name] = S; print(name, out["positions_only_" + name])
np.savez_compressed(path("samples.npz"), S=keep["all"].astype("f8")); out["quantiles"] = [.15, 2.5, 16, 50, 84, 97.5, 99.85]; save("orbit.json", out)
