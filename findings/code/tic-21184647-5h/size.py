"""Size of the companion of 2MASS J08350126+1229083 (TIC 21184647): a dark disc crossing a limb-darkened dwarf on a circular orbit. Reads the light_curve_sNNN.csv files, results.json and flux_scale.json, writes size.json and size_grid.csv. Under a minute.
Every sector is divided by its brightness scale from flux_scale.py first (the light curve scales come out 0.75 to 1.01); "unscaled" gives the result without that step.
Dwarf: 0.1293 +- 0.005 solar radii (Mann et al. 2015) and 0.104 +- 0.010 solar masses (Mann et al. 2019) from its 2MASS K magnitude and Gaia parallax. Every closest approach b is taken as equally likely, and every size equally likely per factor (log scale)."""
import json, glob, numpy as np, pandas as pd
R = json.load(open("results.json"))["fit"]; P, T = R["period_days"], R["mid_dip_bjd_tdb"]; RS, MS, RE = .1293, .1043, .0091705      # Earth radius in solar radii
SC = {r["sector"]: r["scale"] for r in json.load(open("flux_scale.json"))["sectors"]}
def folded(scale):       # one point per minute of the orbit and exposure time
    L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))]); h = ((L.bjd_tdb.values - T + P / 2) % P - P / 2) * 24; k = L.sector.map(SC).values if scale else 1.; y, W, c = (L.flux.values - 1) / k, (k / L.error.values)**2, L.minutes.values
    g = pd.DataFrame(dict(b=np.round(h * 60), c=c, h=h * W, y=y * W, W=W))[np.abs(h) < 1.05].groupby(["b", "c"]).sum().reset_index(); return g.h.values / g.W.values, g.y.values / g.W.values, g.W.values, g.c.values / 60
SUB = np.linspace(-.4, .4, 5)[:, None]; rr = (np.arange(60) + .5) / 60
def table(u1, u2, k, z=np.linspace(0, 2.4, 481)):      # share of the dwarf's light hidden by a disc of size ratio k at separation z
    mu = np.sqrt(1 - rr**2); w = rr * (1 - u1 * (1 - mu) - u2 * (1 - mu)**2); w /= w.sum(); z = np.maximum(z, 1e-6)[:, None]; x = np.clip((z**2 + rr**2 - k**2) / (2 * z * rr), -1, 1); return (np.where(rr + z <= k, 1, np.where(np.abs(rr - z) >= k, 0, np.arccos(x) / np.pi)) * w).sum(1)
G = np.linspace(0, 2.4, 481); K = np.exp(np.linspace(np.log(.04), np.log(1.15), 70)); F = np.linspace(0, .995, 60); TAB = [table(.25, .35, k) for k in K]      # TESS band
def grid(scale):
    h, y, W, c = folded(scale); rows = []
    for k, A in zip(K, TAB):
        for f in F:
            b = f * (1 + k); best = 9e9
            for a in (-1.5, -.75, 0, .75, 1.5):            # orbit size in dwarf radii, varied within its uncertainty of 5 percent
                aR = (MS * (P / 365.25)**2)**(1 / 3) * 215.03 / RS * (1 + .05 * a); sep = lambda x: np.hypot(aR * np.sin(2 * np.pi * x / (24 * P)), b)
                for dt in (-.03, -.015, 0, .015, .03):
                    m = np.interp(sep(h + SUB * c - dt), G, A, right=0).mean(0); o = (W * (y + m)).sum() / W.sum(); best = min(best, (W * (y - o + m)**2).sum() + a * a)
            rows.append((k, b, k * RS / RE, best))
    o = (W * y).sum() / W.sum(); return pd.DataFrame(rows, columns=["size_ratio", "closest_approach", "earth_radii", "chi2"]).round(4), (W * (y - o)**2).sum()
u, u0 = grid(False); d, d0 = grid(True); d.to_csv("size_grid.csv", index=False); out = dict(chi2_gained=round(d0 - d.chi2.min(), 1)); w = np.exp(-.5 * (u.chi2 - u.chi2.min())) * (1 + u.size_ratio); m = w.groupby(u.earth_radii).sum(); q = (m.cumsum() - m / 2) / m.sum(); out["unscaled_earth_radii_percentiles_16_50_84"] = [round(float(np.interp(x, q, m.index)), 2) for x in (.16, .5, .84)]
def common(r): return np.select([r < 1.5, r < 2, r < 3, r < 4, r < 8], [.25 / np.log(1.5), .16 / np.log(4 / 3), .02 / np.log(1.5), .003 / np.log(4 / 3), .002 / np.log(2)], .004 / np.log(14 / 8))      # rough numbers of planets per red dwarf within 10 days, per unit of log size: Gillis et al. 2026 (arXiv 2602.23364); above 3 Earth radii only limits exist, so these are guesses below them
like = np.exp(-.5 * (d.chi2 - d.chi2.min())) * (1 + d.size_ratio)
for name, w in (("every_size_equally_likely", like), ("weighted_with_how_common_each_size_is", like * common(d.earth_radii.values))):
    m = w.groupby(d.earth_radii).sum(); u = (m.cumsum() - m / 2) / m.sum(); p = lambda lo, hi: round(float(w[(d.earth_radii >= lo) & (d.earth_radii < hi)].sum() / w.sum()), 2); out[name] = dict(earth_radii_percentiles_2p5_16_50_84_97p5=[round(float(np.interp(x, u, m.index)), 2) for x in (.025, .16, .5, .84, .975)], share_below_4=p(0, 4), share_4_to_8=p(4, 8), share_above_8=p(8, 99))
f = d[d.closest_approach <= 1 - d.size_ratio]; f = f.loc[f.chi2.idxmin()]; e = d[d.closest_approach <= 1]; out["best_full_crossing"] = dict(earth_radii=round(float(f.earth_radii), 2), closest_approach=round(float(f.closest_approach), 2), chi2_worse_than_best=round(float(f.chi2 - d.chi2.min()), 1)); q = e[e.chi2 < d.chi2.min() + 4]; out["sizes_allowed_if_its_centre_crosses_the_dwarf"] = [round(float(q.earth_radii.min()), 2), round(float(q.earth_radii.max()), 2)]
au = (MS * (P / 365.25)**2)**(1 / 3); out["orbit"] = dict(distance_au=round(au, 4), light_compared_with_earth=round(RS**2 * (2827 / 5772)**4 / au**2, 1), density_needed_to_hold_together_g_cm3=[round((11.3 / (24 * P))**2, 1), round((12.6 / (24 * P))**2, 1)], note="dwarf at 2827 K (TESS Input Catalog); density: Rappaport et al. 2013, with and without a dense core"); json.dump(out, open("size.json", "w"), indent=1); print(json.dumps(out, indent=1))
