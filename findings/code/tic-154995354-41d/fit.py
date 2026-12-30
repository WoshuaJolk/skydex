"""Shape of the dips and size of the planet: a dark disc crossing the star on a circular orbit, fitted to all dips of the main light curve together. Needs numpy, scipy and pandas; takes about a minute.
usage: python3 fit.py          reads the best period of search.json, writes fit.json, model.csv and folded_light_curve.csv
Every dip has its own parabola for the light around it (0.45 days to either side). The errors of a sector are raised until averages over 3 hours scatter as much as they really do.
Two fits: "free" lets the density of the star free between 0.05 and 50 times the Sun's (the length of the dips is then a test), "star" uses the density of the star from star.json. Both are explored with 200 walkers (affine-invariant sampler)."""
import json, numpy as np, pandas as pd
from lightcurves import read, mad, hours, STAR
U1, U2 = STAR["limb_darkening"]; K = np.r_[np.linspace(.004, .08, 39), np.linspace(.09, .3, 22)]; Z = np.linspace(0, 1.32, 265)          # size ratio and distance between the centres, in radii of the star
def table():
    """lost light for every K and Z: average brightness of the star (quadratic limb darkening) under the disc times its area"""
    n = 24; r = np.sqrt((np.arange(n) + .5) / n); a = np.linspace(0, 2 * np.pi, 32, endpoint=False); o = np.zeros((len(K), len(Z)))
    for i, k in enumerate(K): X = Z[:, None, None] + k * r[None, :, None] * np.cos(a); Y = k * r[None, :, None] * np.sin(a); q = X * X + Y * Y; m = np.sqrt(np.clip(1 - q, 0, 1)); o[i] = k * k * np.where(q < 1, 1 - U1 * (1 - m) - U2 * (1 - m)**2, 0).mean((1, 2)) / (1 - U1 / 3 - U2 / 6)
    return o
TAB = table()
def loss(z, k):
    i = np.clip(np.searchsorted(K, k) - 1, 0, len(K) - 2); g = ((k - K[i]) / (K[i + 1] - K[i]))[:, None]; x = np.clip(z / Z[1], 0, len(Z) - 1.001); j = x.astype(int); h = x - j; i = i[:, None]; f = lambda a: TAB[a, j] * (1 - h) + TAB[a, j + 1] * h
    return np.where(z >= Z[-1], 0, f(i) * (1 - g) + f(i + 1) * g)
def a_over_r(rho, P): return (rho * 1408 * 6.674e-11 * (P * 86400)**2 / 3 / np.pi)**(1 / 3)
def windows(L, P, T, length):
    """the light around every dip: cycle, sector, days from the predicted middle, light, parabola, error, length of an exposure"""
    W = []
    for s, d in L.groupby("sector"):
        t, y, m = d.t.values, d.y.values, d.minutes.iloc[0] / 1440; first = len(W)
        for n in range(int(np.ceil((t[0] - T) / P - .01)), int(np.floor((t[-1] - T) / P + .01)) + 1):
            x = t - T - n * P; g = np.abs(x) < .45; dip = np.abs(x) < length / 48
            if (g & dip).sum() * m < .4 * length / 24 or (g & ~dip).sum() * m < .25: continue
            x, v = x[g], y[g]; A = np.c_[np.ones(len(x)), x, x * x]; out = np.abs(x) > length / 48 + .02; r = v - A @ np.linalg.lstsq(A[out], v[out], rcond=None)[0]; e = mad(r[out]); ok = ~out | (np.abs(r) < 4 * e); b = max(1, int(round(.125 / m))); w = [r[out][j:j + b].mean() for j in range(0, out.sum() - b + 1, b)]
            W.append(dict(cycle=n, sector=int(s), x=x[ok], y=v[ok], A=A[ok], e=e, m=m, slow=np.array(w), b=b))
        if len(W) > first:
            w = np.concatenate([q["slow"] for q in W[first:]]); f = float(np.clip(np.sqrt(np.mean(w**2)) / np.mean([q["e"] / q["b"]**.5 for q in W[first:]]), 1, 3))
            for q in W[first:]: q["e"] *= f; q["raised"] = f; q["M"] = np.eye(len(q["x"])) - q["A"] @ np.linalg.pinv(q["A"]); q["My"] = q["M"] @ q["y"]; q["near"] = np.flatnonzero(np.abs(q["x"]) < length / 48 + .1); q["Mn"] = q["M"][:, q["near"]].T
    return W
def separation(x, P, rho, b): a = a_over_r(rho, P)[:, None]; f = 2 * np.pi * x / P[:, None]; return np.where(np.abs(f) < 1, a * np.sqrt(np.sin(f)**2 + (b[:, None] / a * np.cos(f))**2), 9)
def fit(W, P0, star, steps=900, burn=450, nw=200, seed=3):
    R0 = STAR["mass"] / STAR["radius"]**3; E0 = R0 * STAR["density_error_fraction"]
    def lnp(v):
        k, b, lr, dp, dt = v.T; ok = (k > .005) & (k < .29) & (b >= 0) & (b < 1 + k) & (lr > np.log(.05)) & (lr < np.log(50)) & (np.abs(dp) < 200) & (np.abs(dt) < 10); k_, b_, lr_ = np.clip(k, .005, .29), np.clip(b, 0, 1.29), np.clip(lr, -3, 4); P = P0 + dp * 1e-4; X = 0.
        for q in W: x = q["x"][q["near"]][None] - (dt * .01 + q["cycle"] * dp * 1e-4)[:, None]; D = sum(loss(separation(x + o * q["m"], P, np.exp(lr_), b_), k_) for o in (-1 / 3, 0, 1 / 3)) / 3; X = X + (((q["My"][None] + D @ q["Mn"]) / q["e"])**2).sum(1)
        X = -.5 * X
        if star: X = X - .5 * ((np.exp(lr) - R0) / E0)**2 + lr
        return np.where(ok & np.isfinite(X), X, -np.inf)
    g = np.random.default_rng(seed); v = np.c_[np.abs(g.normal(.028, .004, nw)), g.uniform(.05, .8, nw), np.log(R0) + g.normal(0, .15, nw), g.normal(0, 1, nw), g.normal(0, .3, nw)]; l = lnp(v); out = []
    for i in range(steps):
        for h in (0, 1): a = np.flatnonzero(np.arange(nw) % 2 == h); o = v[np.arange(nw) % 2 != h][g.integers(nw // 2, size=nw // 2)]; z = (g.random(nw // 2) + 1)**2 / 2; p = o + z[:, None] * (v[a] - o); q = lnp(p); u = np.log(g.random(nw // 2)) < 4 * np.log(z) + q - l[a]; v[a[u]] = p[u]; l[a[u]] = q[u]
        if i in (burn // 3, 2 * burn // 3): lost = l < l.max() - 12; v[lost] = v[g.choice(np.flatnonzero(~lost), lost.sum())]; l[lost] = lnp(v[lost])          # walkers left behind start again beside the others
        if i >= burn and i % 3 == 0: out.append(np.c_[v, l])
    return np.concatenate(out)
def numbers(c, P0, T0, seed=0):
    k, b, lr, dp, dt, l = c.T; P = P0 + dp * 1e-4; T = T0 + dt * .01; a = a_over_r(np.exp(lr), P); T14 = P / np.pi * np.arcsin(np.clip(np.sqrt(np.clip((1 + k)**2 - b * b, 0, None)) / a / np.sqrt(1 - (b / a)**2), 0, 1)) * 24; depth = loss(b[:, None], k)[:, 0] * 1e6; Rp = k * np.random.default_rng(seed).normal(STAR["radius"], STAR["radius_error"], len(k)) * 109.076
    r = lambda x, n: [round(float(v), n) for v in np.percentile(x, [50, 15.87, 84.13, 2.28, 97.72])]
    return dict(period_days=[round(float(np.median(P)), 6), round(float(P.std()), 6)], mid_dip_bjd_tdb=[round(float(np.median(T)), 4), round(float(T.std()), 4)], length_hours=r(T14, 2), depth_in_the_middle_ppm=r(depth, 0), size_ratio=r(k, 4), closest_approach=r(b, 2), star_density_sun=r(np.exp(lr), 2), radius_earth=r(Rp, 2))
if __name__ == "__main__":
    s = json.load(open("search.json"))["best_periods"][0]; P, T, H = s["period_days"], s["mid_dip_bjd_tdb"], s["hours"]
    for _ in range(2):                                          # first a quick fit for the exact period, middle and length, then the final one with these
        W = windows(read(dips=(P, T, H)), P, T, H); c = fit(W, P, False, 400, 250); n = numbers(c, P, T); P, T, H = n["period_days"][0], n["mid_dip_bjd_tdb"][0], n["length_hours"][0]
    W = windows(read(dips=(P, T, H)), P, T, H); R = dict(start=dict(period_days=P, mid_dip_bjd_tdb=T, hours=H), dips=len(W), errors_raised_by={"S%d" % q["sector"]: round(q["raised"], 2) for q in W}); flat = sum(((q["My"] / q["e"])**2).sum() for q in W)
    for star in (False, True):
        c = fit(W, P, star); R["star" if star else "free"] = numbers(c, P, T)
        if not star: R["free"].update(chi2_no_dips=round(float(flat), 1), chi2_best=round(float(-2 * c[:, 5].max()), 1), points=int(sum(len(q["x"]) for q in W)))
        else: best = c[c[:, 5].argmax()]
        print(json.dumps(R["star" if star else "free"]), flush=True)
    S = R["star"]; a = STAR["mass"]**(1 / 3) * (S["period_days"][0] / 365.25)**(2 / 3); R["orbit"] = dict(distance_au=round(a, 4), light_earth=round(STAR["luminosity"] / a**2, 1), temperature_without_air_kelvin=round(278.6 * (STAR["luminosity"] / a**2)**.25), density_of_the_star_itself=[round(STAR["mass"] / STAR["radius"]**3, 2), round(STAR["mass"] / STAR["radius"]**3 * STAR["density_error_fraction"], 2)]); json.dump(R, open("fit.json", "w"), indent=1)
    x = np.arange(-12, 12.001, 1 / 30); k, b, lr = best[:3]; P1 = P + best[3] * 1e-4; T1 = T + best[4] * .01; m = loss(separation(x[None] / 24, np.array([P1]), np.exp(np.array([lr])), np.array([b])), np.array([k]))[0]; pd.DataFrame(dict(hours=x.round(4), loss_ppm=(m * 1e6).round(2))).to_csv("model.csv", index=False)
    D = []; step = .5 if S["length_hours"][0] > 2.5 else 1 / 3                       # the dips on top of each other, for the graph
    X, Y, E = [np.concatenate(v) for v in zip(*[((q["x"] - (T1 - T) - q["cycle"] * (P1 - P)) * 24, q["y"] - q["A"] @ np.linalg.lstsq(q["A"], q["y"] + np.interp((q["x"] - (T1 - T) - q["cycle"] * (P1 - P)) * 24, x, m), rcond=None)[0], np.full(len(q["x"]), q["e"])) for q in W])]
    for h in np.arange(-10, 10.01, step):
        g = np.abs(X - h) < step / 2
        if g.sum() > 2: D.append(dict(hours=round(h, 3), flux=round(float(1 + np.average(Y[g], weights=E[g]**-2)), 6), error=round(float((E[g]**-2).sum()**-.5), 6), model=round(float(1 - np.interp(h, x, m)), 6)))
    pd.DataFrame(D).to_csv("folded_light_curve.csv", index=False)
