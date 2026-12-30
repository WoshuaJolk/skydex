"""Shared-light test on Gaia DR4 velocity orbits between 38 and 100 parsecs.

Needs numpy. Run: python analyze.py
Inputs: orbits_100pc.csv, position_orbits.csv, light_curves.csv, main_sequence.csv, white_dwarf_models.csv

If the companion were a normal star, both stars would share the measured light. The
visible star is then at least as bright as its partner, so its light is at least half
of the total. The heaviest partner allowed is an equal twin at half the light each.
An orbit that needs more than that cannot hold two normal stars.
"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NEW = {"6674686147888434944": ("J2033-4612", 21.349), "6147690946248757120": ("J1210-4250", 18.157),
       "5471856680920486144": ("J1040-2225", 22.922), "5639282237067225856": ("J0844-3303", None)}


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


SEQ = [(float(r["mass"]), float(r["abs_g"])) for r in table("main_sequence.csv")]


def star_mass(abs_g, abs_k):
    if abs_k > 4.5:  # Mann et al. 2019, red dwarfs
        return 10 ** sum(c * (abs_k - 7.5) ** i for i, c in enumerate((-0.642, -0.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4)))
    return float(np.interp(-abs_g, [-m for _, m in SEQ], [m for m, _ in SEQ]))


def mass_function(period, k1, ecc):
    return 1.0361e-7 * k1**3 * period * (1 - ecc**2) ** 1.5


def companion(m1, fm):
    m2 = 0.3
    for _ in range(300):
        m2 = (fm * (m1 + m2) ** 2) ** (1 / 3)
    return m2


stars = []
for r in table("orbits_100pc.csv"):
    d = 1000 / float(r["parallax_mas"])
    mod = 5 * math.log10(d / 10)
    g, k = float(r["g_mag"]) - mod, float(r["k_mag"]) - mod
    p, k1, dk, e = (float(r[c]) for c in ("period_days", "k1_km_s", "k1_error", "eccentricity"))
    m1 = star_mass(g, k)
    twin = star_mass(g + 2.5 * math.log10(2), k + 2.5 * math.log10(2))
    # careful version: velocity two errors lower, twin mass 10 % higher; equal twins edge-on give mass/4
    ratio = mass_function(p, max(k1 - 2 * dk, 0), e) / (1.1 * twin / 4)
    stars.append(dict(id=r["gaia_dr4"], d=d, g=g, k=k, p=p, k1=k1, dk=dk, e=e, m1=m1, twin=twin, ratio=ratio,
                      m2=companion(m1, mass_function(p, k1, e)), sig=float(r["significance"])))
passed = [s for s in stars if s["ratio"] > 1 and s["k1"] / s["dk"] > 12 and s["sig"] > 20 and s["m2"] < 1.5]
short = sorted((s for s in passed if s["p"] < 25), key=lambda s: s["p"])
position = {r["gaia_dr4"]: {k: float(v) for k, v in r.items() if k not in ("gaia_dr4", "solution")} for r in table("position_orbits.csv")}
rng = np.random.default_rng(1)
for s in short:
    o = position.get(s["id"])
    if not o:
        continue
    inc = np.radians(np.r_[o["inclination_deg"], rng.normal(o["inclination_deg"], o["inclination_error"], 1500)])
    k = np.r_[s["k1"], rng.normal(s["k1"], s["dk"], 1500)]
    m1 = s["m1"] * np.r_[1, rng.normal(1, 0.03, 1500)]
    m2 = np.array([companion(a, mass_function(s["p"], b, s["e"]) / math.sin(c) ** 3) for a, b, c in zip(m1, k, inc)])
    s["true"], s["low"], s["high"] = m2[0], *np.percentile(m2[1:], [16, 84])
    star_orbit = k * s["p"] * 86400 * math.sqrt(1 - s["e"] ** 2) / (2 * math.pi) / 1.495979e8 / np.sin(inc)  # au
    size = np.r_[o["size_mas"], rng.normal(o["size_mas"], o["size_error"], 1500)] / o["parallax_mas"]
    light = (1 - size / star_orbit) / (1 + m1 / m2)  # part of the light that comes from the companion
    s["light"], s["light_error"], s["inc"] = light[0], light[1:].std(), o["inclination_deg"]
    s["period_diff"] = o["period_days"] / s["p"] - 1
    # smallest light of a companion made of two normal stars: two equal red dwarfs
    s["pair"] = 2 * 10 ** (-0.4 * (float(np.interp(m2[0] / 2, [a for a, _ in SEQ], [b for _, b in SEQ])) - s["g"]))

if __name__ == "__main__":
    print(f"{len(stars)} orbits, {len(passed)} pass, {len(short)} with periods below 25 days, {sum('true' in s for s in short)} of them with a position orbit")
    for s in short:
        line = f"{s['id']} {s['d']:.1f} pc P {s['p']:.4f} d ratio {s['ratio']:.2f} star {s['m1']:.2f} companion at least {s['m2']:.2f}"
        if "true" in s:
            line += f" | period differs {100 * s['period_diff']:+.4f} %, tilt {s['inc']:.0f}, true mass {s['true']:.2f} ({s['low']:.2f}-{s['high']:.2f}), companion light {s['light']:+.3f} +- {s['light_error']:.3f}, dwarf pair would give {s['pair']:.2f}"
        print(line + (" NEW" if s["id"] in NEW else ""))
    t = [s for s in short if "true" in s]
    w = np.array([s["light_error"] ** -2 for s in t])
    print(f"mean companion light {np.dot(w, [s['light'] for s in t]) / w.sum():+.4f} +- {w.sum() ** -0.5:.4f}; true masses {min(s['true'] for s in t):.2f} to {max(s['true'] for s in t):.2f}, median {np.median([s['true'] for s in t]):.2f}")
    print(f"largest period difference {100 * max(abs(s['period_diff']) for s in t):.4f} %")
    curves, models = table("light_curves.csv"), table("white_dwarf_models.csv")
    for s in short:
        if s["id"] not in NEW:
            continue
        name, nuv = NEW[s["id"]]
        best = []
        for sector in sorted({r["sector"] for r in curves if r["gaia_dr4"] == s["id"]}, key=int):
            q = [r for r in curves if r["gaia_dr4"] == s["id"] and r["sector"] == sector]
            x, y = np.array([float(r["time_days"]) for r in q]), np.array([float(r["brightness_ppt"]) for r in q])
            x = x - x.mean()
            y = y - np.polyval(np.polyfit(x, y, 1), x)
            power = []
            freq = np.linspace(1 / 14, 6, 3000)
            for f in freq:
                a = np.column_stack([np.cos(2 * np.pi * f * x), np.sin(2 * np.pi * f * x), np.ones(len(x))])
                c, res, *_ = np.linalg.lstsq(a, y, rcond=None)
                power.append(1 - res[0] / ((y - y.mean()) ** 2).sum())
            best.append((round(1 / freq[int(np.argmax(power))], 2), round(100 * max(power))))
        print(name, f"orbit {s['p']:.3f} d; strongest TESS period and its share in percent per sector:", best)
        if nuv:
            target = nuv - 5 * math.log10(s["d"] / 10)
            temps = []
            for m in sorted({r["mass"] for r in models}, key=lambda m: abs(float(m) - s["true"]))[:2]:
                q = sorted(((float(r["nuv"]), float(r["teff"])) for r in models if r["mass"] == m))
                temps.append(float(np.interp(target, [a for a, _ in q], [b for _, b in q])))
            print(f"  ultraviolet: absolute magnitude {target:.1f}, white dwarf at most {min(temps):.0f} to {max(temps):.0f} K")
