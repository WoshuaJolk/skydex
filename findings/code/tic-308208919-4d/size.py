"""Size of the companion of TIC 308208919: a dark disc crossing a limb-darkened dwarf on a circular orbit. Reads the light_curve_sNNN.csv files, gaia_passages.csv and results.json, writes size.json and size_grid.csv. Under a minute.
Dwarf: 0.1244 +- 0.005 solar radii (Mann et al. 2015) and 0.100 +- 0.010 solar masses (Mann et al. 2019) from its 2MASS K magnitude and Gaia parallax. Every closest approach b is taken as equally likely, and every size equally likely per factor (log scale)."""
import json, glob, numpy as np, pandas as pd
R = json.load(open("results.json"))["fit"]; P, T = R["period_days"], R["mid_dip_bjd_tdb"]; RS, MS, RE = .1244, .100, .0091705      # Earth radius in solar radii
L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))]); h = ((L.bjd_tdb.values - T + P / 2) % P - P / 2) * 24; q = np.abs(h) < 4; h, y, W, c = h[q], L.flux.values[q] - 1, 1 / L.error.values[q]**2, L.minutes.values[q] / 60
g = pd.read_csv("gaia_passages.csv"); hg = ((g.bjd_tdb.values - T + P / 2) % P - P / 2) * 24; q = np.abs(hg) < 4; hg, yg = hg[q], g.g_flux.values[q] - 1; sg = 1.4826 * np.median(np.abs(g.g_flux - g.g_flux.median())); SUB = np.linspace(-.4, .4, 5)[:, None]
rr = (np.arange(60) + .5) / 60
def table(u1, u2, k, z=np.linspace(0, 2.4, 481)):      # share of the dwarf's light hidden by a disc of size ratio k at separation z
    mu = np.sqrt(1 - rr**2); w = rr * (1 - u1 * (1 - mu) - u2 * (1 - mu)**2); w /= w.sum(); z = np.maximum(z, 1e-6)[:, None]; x = np.clip((z**2 + rr**2 - k**2) / (2 * z * rr), -1, 1); return (np.where(rr + z <= k, 1, np.where(np.abs(rr - z) >= k, 0, np.arccos(x) / np.pi)) * w).sum(1)
G = np.linspace(0, 2.4, 481); K = np.exp(np.linspace(np.log(.06), np.log(1.15), 60)); F = np.linspace(0, .995, 60); rows = []
for k in K:
    A, B = table(.25, .35, k), table(.45, .35, k)      # TESS band, Gaia G band
    for f in F:
        b = f * (1 + k); best = [9e9, 9e9]
        for a in (-1.5, -.75, 0, .75, 1.5):            # orbit size in dwarf radii, varied within its uncertainty of 5 percent
            aR = (MS * (P / 365.25)**2)**(1 / 3) * 215.03 / RS * (1 + .05 * a); sep = lambda x: np.hypot(aR * np.sin(2 * np.pi * x / (24 * P)), b)
            for dt in (-.06, -.03, 0, .03, .06):
                m = np.interp(sep(h + SUB * c - dt), G, A, right=0).mean(0); o = (W * (y + m)).sum() / W.sum(); t = (W * (y - o + m)**2).sum() + a * a; v = np.interp(sep(hg - dt), G, B, right=0); s = t + (((yg - (yg + v).mean() + v) / sg)**2).sum(); best = [min(best[0], t), min(best[1], s)]
        rows.append((k, b, k * RS / RE, *best))
d = pd.DataFrame(rows, columns=["size_ratio", "closest_approach", "earth_radii", "chi2_tess", "chi2_tess_gaia"]).round(4); d.to_csv("size_grid.csv", index=False); o = (W * y).sum() / W.sum(); none = ((W * (y - o)**2).sum(), (W * (y - o)**2).sum() + (((yg - yg.mean()) / sg)**2).sum()); out = dict(chi2_gained=dict(tess=round(none[0] - d.chi2_tess.min(), 1), tess_and_gaia=round(none[1] - d.chi2_tess_gaia.min(), 1)))
def common(r): return np.select([r < 1.5, r < 2, r < 3, r < 4, r < 8], [.25 / np.log(1.5), .16 / np.log(4 / 3), .02 / np.log(1.5), .003 / np.log(4 / 3), .002 / np.log(2)], .004 / np.log(14 / 8))      # rough numbers of planets per red dwarf within 10 days, per unit of log size: Gillis et al. 2026 (arXiv 2602.23364); above 3 Earth radii only limits exist, so these are guesses below them
like = np.exp(-.5 * (d.chi2_tess_gaia - d.chi2_tess_gaia.min())) * (1 + d.size_ratio)
for name, w in (("every_size_equally_likely", like), ("weighted_with_how_common_each_size_is", like * common(d.earth_radii.values))):
    m = w.groupby(d.earth_radii).sum(); u = (m.cumsum() - m / 2) / m.sum(); p = lambda lo, hi: round(float(w[(d.earth_radii >= lo) & (d.earth_radii < hi)].sum() / w.sum()), 2); out[name] = dict(earth_radii_percentiles_2p5_16_50_84_97p5=[round(float(np.interp(x, u, m.index)), 1) for x in (.025, .16, .5, .84, .975)], share_below_4=p(0, 4), share_4_to_8=p(4, 8), share_above_8=p(8, 99))
f = d[d.closest_approach <= 1 - d.size_ratio]; f = f.loc[f.chi2_tess_gaia.idxmin()]; e = d[d.closest_approach <= 1]; out["best_full_crossing"] = dict(earth_radii=round(float(f.earth_radii), 1), closest_approach=round(float(f.closest_approach), 2), chi2_worse_than_best=round(float(f.chi2_tess_gaia - d.chi2_tess_gaia.min()), 1)); q = e[e.chi2_tess_gaia < d.chi2_tess_gaia.min() + 4]; out["sizes_allowed_if_its_centre_crosses_the_dwarf"] = [round(float(q.earth_radii.min()), 1), round(float(q.earth_radii.max()), 1)]
au = (MS * (P / 365.25)**2)**(1 / 3); out["orbit"] = dict(distance_au=round(au, 4), light_compared_with_earth=round(RS**2 * (2690 / 5772)**4 / au**2, 2), note="dwarf at 2690 K (Hardegree-Ullman et al. 2023)"); json.dump(out, open("size.json", "w"), indent=1); print(json.dumps(out, indent=1))
