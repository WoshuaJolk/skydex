# Every number on the page, from the small tables in this folder. Needs numpy only: python3 reproduce.py
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STAR, COMP = "2572221764290136192", "2572220076368030336"
MJUP = 1047.57          # Jupiter masses in one solar mass
STAR_MASS = (3.03, .12)  # Jofre et al. 2015, A&A 574, A50
KM = 4.74047            # km/s for 1 arcsec/yr at 1 parsec


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def num(r):
    o = {}
    for k, v in r.items():
        try:
            o[k] = float(v)
        except (TypeError, ValueError):
            o[k] = v
    return o


raw = {r["source_id"]: num(r) for r in rows("gaia_dr4.csv")}
s, c = raw[STAR], raw[COMP]
cosd = math.cos(math.radians(s["dec"]))

print("1. Distance and motion, Gaia DR4 (2017.5)")
dist = 1000 / s["parallax"]
print(f"   star      parallax {s['parallax']:.3f} +- {s['parallax_error']:.3f} mas, motion {s['pmra']:.2f}, {s['pmdec']:.2f} mas/yr")
print(f"   companion parallax {c['parallax']:.2f} +- {c['parallax_error']:.2f} mas, motion {c['pmra']:.2f} +- {c['pmra_error']:.2f}, {c['pmdec']:.2f} +- {c['pmdec_error']:.2f} mas/yr")
print(f"   distance of the star {dist:.1f} pc = {dist * 3.26156:.0f} light-years")
print(f"   parallaxes differ by {abs(c['parallax'] - s['parallax']) / math.hypot(c['parallax_error'], s['parallax_error']):.1f} sigma")
dx, dy = (c["ra"] - s["ra"]) * cosd * 3600, (c["dec"] - s["dec"]) * 3600
sep = math.hypot(dx, dy)
au = sep * dist
print(f"   separation {sep:.1f} arcsec, position angle {math.degrees(math.atan2(dx, dy)) % 360:.1f} deg, {au:.0f} au on the sky")
ex, ey = c["pmra"] - s["pmra"], c["pmdec"] - s["pmdec"]
dpm = math.hypot(ex, ey)
err = math.hypot(ex * math.hypot(c["pmra_error"], s["pmra_error"]), ey * math.hypot(c["pmdec_error"], s["pmdec_error"])) / dpm
print(f"   motions differ by {dpm:.2f} +- {err:.2f} mas/yr = {KM * dpm / s['parallax']:.2f} +- {KM * err / s['parallax']:.2f} km/s")
print(f"   escape speed at that separation, star of {STAR_MASS[0]} Suns: {42.13 * math.sqrt(STAR_MASS[0] / au):.2f} km/s")
h = num(rows("hipparcos.csv")[0])
T = 2017.5 - 1991.25
lx, ly = (s["ra"] - h["ra"]) * cosd * 3.6e6 / T, (s["dec"] - h["dec"]) * 3.6e6 / T
print(f"   star's average motion 1991 to 2017 (Hipparcos to Gaia): {lx:.2f}, {ly:.2f} mas/yr; against that the companion differs by "
      f"{KM * math.hypot(c['pmra'] - lx, c['pmdec'] - ly) / s['parallax']:.1f} km/s")
d3 = num(rows("gaia_dr3.csv")[0])
print(f"   Gaia DR3 entry: parallax {d3['parallax'] or 'none'}, motion {d3['pmra'] or 'none'}")

print("2. Older surveys, on their own")
surv = {}
for r in rows("surveys_raw.csv"):
    surv.setdefault(r["survey"], {})[r["field"]] = r["value"]
epoch = {"2MASS": 2000 + (265.5 / 366), "UKIDSS LAS DR9": float(surv["UKIDSS LAS DR9"]["Epoch"]),
         "Pan-STARRS1": 2000 + (float(surv["Pan-STARRS1"]["Epoch"]) - 51544.5) / 365.25}
perr = {"2MASS": .10, "UKIDSS LAS DR9": .08, "Pan-STARRS1": .03}   # position error used for each survey, arcsec
track = []
for k, v in surv.items():
    ra, dec, t = float(v["RAJ2000"]), float(v["DEJ2000"]), epoch[k]
    mx, my = (c["ra"] - ra) * cosd * 3.6e6 / (2017.5 - t), (c["dec"] - dec) * 3.6e6 / (2017.5 - t)
    e = perr[k] * 1000 / (2017.5 - t)
    miss = math.hypot(mx - s["pmra"], my - s["pmdec"]) / e
    still = math.hypot(mx, my) / e
    print(f"   {k:15s} {t:.2f}: motion to 2017.5 is {mx:.0f}, {my:.0f} +- {e:.0f} mas/yr; {miss:.1f} sigma from the star's motion, {still:.0f} sigma from standing still")
    track.append((k, t, (ra - c["ra"]) * cosd * 3600, (dec - c["dec"]) * 3600, perr[k]))

print("3. Chance of an unrelated star")
look = [num(r) | {"id": r["source_id"]} for r in rows("lookalikes.csv")]
near = [r for r in look if r["id"] not in (STAR, COMP) and abs(r["parallax"] - s["parallax"]) < 3 * math.hypot(r["parallax_error"], .05)]
same = [r for r in near if math.hypot(r["pmra"] - s["pmra"], r["pmdec"] - s["pmdec"]) < dpm]
frac = (sep / 3600 / 6) ** 2
print(f"   other stars within 6 deg with the same distance (3 sigma): {len(near)} inside +-11 mas/yr, {len(same)} as close in motion as the companion")
print(f"   95% upper limit on the number expected inside {sep:.0f} arcsec: {3.0 * frac:.1e}")

print("4. What it is")
two, uk, ps = surv["2MASS"], surv["UKIDSS LAS DR9"], surv["Pan-STARRS1"]
dm = 5 * math.log10(dist / 10)
J, K = float(two["Jmag"]), float(two["Kmag"])
eJ, eK = float(two["e_Jmag"]), float(two["e_Kmag"])
print(f"   absolute G {c['phot_g_mean_mag'] - dm:.2f}, J {J - dm:.2f} +- {eJ:.2f}, K {K - dm:.2f} +- {eK:.2f}; UKIDSS K {float(uk['Kmag']) - dm:.2f}")
print(f"   colours: G-J {c['phot_g_mean_mag'] - J:.2f}, J-K {J - K:.2f}, i-z {float(ps['imag']) - float(ps['zmag']):.2f}, z-y {float(ps['zmag']) - float(ps['ymag']):.2f}")
grid = {}
for r in rows("bhac15.csv"):
    grid.setdefault(float(r["age_gyr"]), []).append([float(r[k]) for k in ("mass_msun", "abs_j", "abs_k")])
for age in sorted(grid):
    g = np.array(grid[age])
    m = []
    for col, v, e in ((1, J - dm, eJ), (2, K - dm, eK)):
        i = np.argsort(g[:, col])
        m += [np.interp(v + e, g[i, col], g[i, 0]), np.interp(v - e, g[i, col], g[i, 0])]
    print(f"   if {age:.3g} billion years old: {min(m):.3f} to {max(m):.3f} Suns = {min(m) * MJUP:.0f} to {max(m) * MJUP:.0f} Jupiters")
print("   (the hydrogen-burning limit is about 0.072 to 0.075 Suns, or 75 to 79 Jupiters)")

print("5. The wider search")
t = rows("companions.csv")
strong = [r for r in t if r["strong"] == "yes"]
print(f"   companions in none of the lists checked: {len(t)}; unlikely to be chance: {len(strong)}; of those, first distance in Gaia DR4: {sum(r['new_distance_in_dr4'] == 'yes' for r in strong)}")
