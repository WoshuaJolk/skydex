#!/usr/bin/env python3
"""Step 3: what is the companion? Giant's weight, one star or two in the spectra, ordinary stars, dark or shining.
Run after speeds.py. Writes nature.json (about 4 minutes)."""
import itertools, os
from common import *
orb_all = json.load(open(path("orbit.json"))); orb = orb_all["best_orbit"]; sp = Spectra(); ok = sp.good; out = {}
shape = speed_shape(sp.t, orb["P"], orb["e"], np.radians(orb["w"]), orb["tp"]); cv = np.load(path("curves.npz")); d = unpack(np.load(path("samples.npz"))["S"][::4])
shp = speed_shape(sp.t[ok], d["P"], d["e"], d["w"], d["tp"]); USE = [f"{n}_{b}" for n in ("own", "c51", "c59", "c47") for b in (3, 24)]

# --- the giant, if it is a normal star: Gaia's own evolution tracks for stars of its temperature and brightness
DIST = float(np.median(1000 / d["plx"])); G, AG = 15.2627, 4.7423; L = 171.08 * (DIST / 1982.38) ** 2; R = 7.590 * DIST / 1982.38; MG = G - AG - 5 * np.log10(DIST / 10)
ev = table("evolved_stars.csv"); m = (ev["lum_flame"] > .85 * L) & (ev["lum_flame"] < 1.18 * L) & (ev["teff_gspphot"] < 7850); g = lambda mass: float(4.438 + np.log10(mass / R ** 2))
out["giant"] = dict(distance_pc=round(DIST), luminosity_sun=round(L), radius_sun=round(R, 1), abs_mag_G=round(MG, 2), mass_if_normal_5_50_95=rnd(np.percentile(ev["mass_flame"][m], [5, 50, 95])), stars_compared=int(m.sum()), log_g_expected={str(q): round(g(q), 2) for q in (.5, 1., 2.7)}, log_g_from_Gaia=3.15); print(out["giant"])

# --- which real stars does the spectrum look like, and is a second star needed?
sp.fit_noise(np.array([star_line(np.genfromtxt(path("comparison_spectra.csv"), delimiter=",", names=True)["c51"])(v) for v in 80 * shape]))
total = lambda T, nb=3: float((sp.white((sp.F - T)[:, None], nb)[ok, 0] ** 2).sum()); flat = total(np.ones((sp.n, NB)))
moving = lambda y, K, g: np.array([star_line(y)(v) for v in g + K * shape]); GG = (-15., -5., 5., 15.)
if os.path.exists(path("raw/comparison_all.csv")):
    allc = np.genfromtxt(path("raw/comparison_all.csv"), delimiter=",", names=True); rows = list(csv.DictReader(open(path("comparison_stars.csv"))))
    with open(path("comparison_fit.csv"), "w") as f:
        f.write("name,source_id,temperature_K,log_g,line_broadening_kms,bp_rp,chi2_gain_over_no_lines\n")
        for r in rows: f.write(",".join([r[k] for k in ("name", "source_id", "temperature_K", "log_g", "line_broadening_kms", "bp_rp")]) + ",%.1f\n" % (flat - min(total(moving(allc[r["name"]], 85., q)) for q in GG)))
fit = sorted(csv.DictReader(open(path("comparison_fit.csv"))), key=lambda r: -float(r["chi2_gain_over_no_lines"]))
out["best_matching_stars"] = [[r["source_id"], int(r["temperature_K"]), float(r["log_g"]), float(r["chi2_gain_over_no_lines"])] for r in fit[:5]]
slow = [r for r in fit if float(r["line_broadening_kms"]) < 75 and 7000 < float(r["temperature_K"]) < 9000]; gain = lambda lo, hi: rnd([float(r["chi2_gain_over_no_lines"]) for r in slow if lo <= float(r["log_g"]) < hi], 0)
out["gain_of_slowly_turning_stars_7000_9000K"] = {"log g 3.3 to 3.7": gain(3.3, 3.7), "log g 2.4 to 3.3": gain(2.4, 3.3)}; print(out["best_matching_stars"], out["gain_of_slowly_turning_stars_7000_9000K"])
co = np.genfromtxt(path("comparison_spectra.csv"), delimiter=",", names=True); F = np.arange(0, .95, .1); res = {}
for a in ("c51", "c47", "c59", "c53"):
    for q in GG:
        A = moving(co[a], 85., q)
        for b in ("c64", "c87", "c51", "c33"):
            for lab, K2 in (("moving with it", 85.), ("at rest", 0.), ("opposite", -40.), ("opposite", -80.)):
                B = moving(co[b], K2, q)
                for f in F: k = (lab, round(f, 1)); res[k] = min(res.get(k, 1e9), total((1 - f) * A + f * B))
one = min(res[k] for k in res if k[1] == 0); out["second_star_in_spectra"] = {lab: {"%.1f" % f: round(res[lab, round(f, 1)] - one, 1) for f in F} for lab in ("moving with it", "at rest", "opposite")}; out["second_star_in_spectra"]["note"] = "chi2 minus the best single star, by share of the light; negative = better"; print(out["second_star_in_spectra"])

# --- dark companion: positions and spectra together
W = {}
for u in USE: lw = spectra_weight(cv[u][ok], d["K"], shp); W[u] = np.exp(lw - lw.max()); W[u] /= W[u].sum()
w = sum(W.values()) / len(W); rng = np.random.default_rng(4); normal = np.clip(rng.normal(2.7, .45, len(w)), .5, None); M = {str(q): mass_from_x(d["x"], q) for q in (.5, 1., 1.5, 2., 2.7, 3.2)}; M["2.70 +- 0.45"] = mass_from_x(d["x"], normal)
above = lambda v, lim, w=w: round(float((w * (v > lim)).sum() / w.sum()), 4)
out["dark_companion"] = {k: dict(mass=rnd(quant(v, w)), above_2p3=above(v, 2.3), above_3=above(v, 3.)) for k, v in M.items()}
out["dark_companion_by_line_shape"] = {u: rnd(quant(M["2.70 +- 0.45"], W[u])) for u in USE}; out["joint_orbit"] = dict(K=rnd(quant(d["K"], w), 1), e=rnd(quant(d["e"], w)))
for k, v in out["dark_companion"].items(): print(k, v)
print(out["dark_companion_by_line_shape"], out["joint_orbit"])

# --- companion that gives a share f of the light (giant of 2.7 Suns)
out["shining_companion"] = {}; ref = None
for f in (0., .1, .2, .3, .4, .5):
    m2 = mass_from_x(d["x"], 2.7, f); b = m2 / (2.7 + m2); good = np.isfinite(m2); K1 = np.where(good, d["K"] * b / (b - f), 999.); ev_ = []; tot = np.zeros(len(b))
    for u in USE: lw = spectra_weight(cv[u][ok], K1, shp); l0 = spectra_weight(cv[u][ok], d["K"], shp); s = l0.max(); ev_.append((np.exp(lw - s) * good).sum() / np.exp(l0 - s).sum()); q = np.exp(lw - s) * good; tot += q / q.sum()
    out["shining_companion"][str(f)] = dict(mass=rnd(quant(np.nan_to_num(m2, nan=9999), tot), 1), support_relative_to_dark=round(float(np.mean(ev_)), 2)); print(f, out["shining_companion"][str(f)])

# --- ordinary stars: worst-to-best cost in the positions, their own light included
p = Positions(orb_all["error_scale_used_below"]); b0 = p.fit()
def res_x(q, x):
    P, h, k, l, ci, O, plx = q; e = min(np.hypot(h, k), .95); wq = np.arctan2(k, h); tp = (l - wq) / (2 * np.pi) * P; ci = np.clip(ci, -1, 1); a = max(plx + BIAS, .05) * x * (P / YR) ** (2 / 3)
    cw, sw, cO, sO = np.cos(wq), np.sin(wq), np.cos(O), np.sin(O); o = p.orbit_columns(P, e, tp) @ np.array([a * (cw * cO - sw * sO * ci), a * (cw * sO + sw * cO * ci), a * (-sw * cO - cw * sO * ci), a * (-sw * sO + cw * cO * ci)])
    return p.project((p.y - plx * p.pf - o) / p.sig)
wq = np.radians(b0["w"]); q0 = np.array([b0["P"], b0["e"] * np.cos(wq), b0["e"] * np.sin(wq), 2 * np.pi * b0["tp"] / b0["P"] + wq, np.cos(np.radians(b0["inc"])), np.radians(b0["node"]), b0["plx"]])
grid = np.r_[np.arange(b0["x"], .15, -.03)]; cost = []; q = q0
for x in grid: r = min((least_squares(res_x, s, args=(x,), x_scale=[.3, .1, .1, .3, .1, .1, .05]) for s in (q, q0)), key=lambda r: r.cost); q = r.x; cost.append(2 * r.cost - b0["chi2"])
rise = lambda x: float(np.interp(min(x, b0["x"]), grid[::-1], np.array(cost)[::-1]))
ms = table("main_sequence.csv"); sizes = np.arange(1., 7.01, .25)
def bright(m, col): t = ms[col]; return np.where(m < 1.95, t[0] + (1.95 - m) * 2., np.interp(m, ms["mass_sun"], t)) + .25      # +0.25: hot stars give less of their light in the red
out["ordinary_stars_cost_in_chi2"] = {}
for m1 in (.5, 1., 1.5, 2., 2.7, 3.2):
    row = {}
    for n in (1, 2, 3):
        v = []
        for whole in (MG + .4, MG, MG - .5):
            for col in ("abs_mag_G_median", "abs_mag_G_faint90"):
                best = -9
                for c in itertools.combinations_with_replacement(sizes, n):
                    c = np.array(c); f = (10 ** (-.4 * bright(c, col))).sum() / 10 ** (-.4 * whole)
                    if f < .95: best = max(best, abs(c.sum() / (m1 + c.sum()) - f) * (m1 + c.sum()) ** (1 / 3))
                v.append(rise(best))
        row[f"{n} star" + "s" * (n > 1)] = rnd([min(v), max(v)], 0)
    out["ordinary_stars_cost_in_chi2"][str(m1)] = row; print(m1, row)
save("nature.json", out)
