#!/usr/bin/env python3
"""Third round: flare rates of quiet Sun-like stars from flares that sit on the star itself, and the rate expected from hidden companions.

Reads third_round.json (flares per star in energy bins, star-years, share of planted flares found and placed on the star).
Needs numpy only. Usage: python3 third_round_rates.py [--json out.json]
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "third_round.json")))
SLOPES = np.array(D["slopes"])
PRIOR = np.exp(-0.5 * ((SLOPES - 1.9) / 0.5) ** 2)  # weak prior on the slope of the energy distribution
M = D["one_minute_data"]
SPREAD = np.log(M["high"] / M["low"]) / 3.92


def slope_weights(counts, found):
    p = found / found.sum(1, keepdims=True)
    like = (counts * np.log(p + 1e-9)).sum(1)
    w = np.exp(like - like.max()) * PRIOR
    return w / w.sum()


def rate(g, strong=False, one_minute=True, beside=False, draws=20000, seed=8):
    """Best value and draws. The star is the unit: gamma for the number of flaring stars, Bayesian bootstrap over their flares."""
    rng = np.random.default_rng(seed)
    found = np.array(g["found_strong" if strong else "found_all"])
    c = np.array(g[("strong_" if strong else "") + "flares_per_star" + ("_beside_the_star" if beside else "")], float).reshape(-1, found.shape[1])
    keep, keep_draws = 1.0, np.ones(draws)
    if "ordinary_searched" in g:
        a, n = g["ordinary_with_short_period"], g["ordinary_searched"]
        keep, keep_draws = 1 - a / n, 1 - rng.beta(a + 0.5, n - a + 0.5, draws)
    ratio = M["ratio"] if one_minute else 1.0
    ratio_draws = ratio * np.exp(rng.normal(0, SPREAD, draws)) if one_minute else np.ones(draws)
    years, total = g["star_years"], found.sum(1)
    best = 1e3 * c.sum() / (years * keep) * (slope_weights(c.sum(0), found) / (total * ratio)).sum()
    out = np.empty(draws)
    for i in range(draws):
        x = rng.dirichlet(np.ones(len(c))) @ c * rng.gamma(len(c) + 0.5)
        s = rng.choice(len(SLOPES), p=slope_weights(x, found))
        out[i] = 1e3 * x.sum() / (years * keep_draws[i]) / (total[s] * rng.normal(1, 0.04) * ratio_draws[i])
    return int(c.sum()), len(c), years * keep, best, out


def companions(draws=40000, seed=6):
    """Flares per 1,000 years expected from companions of 0.3 to 0.75 solar masses closer than 0.6 arcsec."""
    rng = np.random.default_rng(seed)
    p, s = D["partners_tess"], D["simulated_companions"]
    c = np.array(p["flares_per_partner"], float)
    each = 1e3 * rng.gamma(len(c) + 0.5, 1, draws) * (rng.dirichlet(np.ones(len(c)), draws) @ c) / p["star_years"] / rng.uniform(*p["found"], draws)
    freq = s["frequency"] * rng.lognormal(0, 0.23, draws)  # share of stars with a companion, and the mix of masses and separations
    marked = s["frequency"] * s["marked_all"]
    return dict(each=each, no_mark=s["hidden_03_075"] * freq / (1 - marked) * each, mark=s["marked_03_075"] * freq / (marked + 0.02) * each)


def main():
    res = {}
    for strong, tag in ((False, "1e34-1e35"), (True, "3e34-1e35")):
        for one_minute in (True, False):
            print(f"\nQuiet stars, 5500 to 6000 K, flares of {tag} erg on the star per 1,000 years (95% range)" + ("" if one_minute else ", without the 1-minute correction"))
            for name, g in D["groups"].items():
                n, k, y, best, d = rate(g, strong, one_minute)
                lo, hi = np.percentile(d, [2.5, 97.5])
                res[f"{name} [{tag}]" + ("" if one_minute else " no 1-minute correction")] = dict(flares=n, stars=k, star_years=round(y), rate=round(best, 2), low=round(lo, 2), high=round(hi, 2))
                print(f"{name:40s} {n:3d} flares, {k:3d} stars, {y:7.0f} yr: {best:6.2f} ({lo:.2f} to {hi:.2f})")
    print("\nExpected from hidden companions, per 1,000 years (median, 95% range)")
    for name, d in companions().items():
        lo, md, hi = np.percentile(d, [2.5, 50, 97.5])
        res[f"companions, {name}"] = dict(rate=round(md, 1), low=round(lo, 1), high=round(hi, 1))
        print(f"{name:10s} {md:5.1f} ({lo:.1f} to {hi:.1f})")
    print("\nFlares seen against flares expected if every star had the companions of the model")
    for name in ("no mark, period of 20 days or more", "no mark, no known period"):
        g = D["groups"][name]
        e = np.interp(1.9, SLOPES, np.array(g["found_all"]).sum(1)) * M["ratio"]
        y = g["star_years"] * (1 - g["ordinary_with_short_period"] / g["ordinary_searched"])
        exp = res["companions, no_mark"]["rate"] * y * e / 1e3
        seen = sum(map(sum, g["flares_per_star"]))
        res[f"seen and expected, {name}"] = dict(seen=seen, expected=round(exp))
        print(f"{name:40s} seen {seen}, expected {exp:.0f}")
    print("\nThe same stars, flares of neighbours beside them (star-years are the same)")
    for name in ("no mark, period of 20 days or more", "no mark, no known period"):
        g = D["groups"][name]
        on, be = g["flares_per_star"], g["flares_per_star_beside_the_star"]
        res[f"flaring stars, {name}"] = dict(on=len(on), beside=len(be), star_years=g["star_years"])
        print(f"{name:40s} on the star: {len(on)} stars, beside: {len(be)} stars, {g['star_years']:.0f} yr")
    if "--json" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)


if __name__ == "__main__":
    main()
