"""Three red dwarfs within 40 pc with unseen companions: search, minimum masses, light test, periods, tides, temperatures.

Needs numpy. Run: python analyze.py
Inputs: orbits_40pc.csv, three_stars.csv, light_curves.csv, main_sequence.csv, white_dwarf_models.csv, red_dwarf_uv.csv
"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RSUN_PER_AU = 215.03


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


MS = sorted((float(r["mass"]), float(r["abs_g"])) for r in table("main_sequence.csv"))
MASS, ABSG = np.array([m for m, _ in MS]), np.array([g for _, g in MS])


def abs_g(mass):
    return float(np.interp(mass, MASS, ABSG))


def mass_function(period, k1, ecc):
    return 1.0361e-7 * k1**3 * period * (1 - ecc**2) ** 1.5


def companion(m1, fm, sin_i=1.0):
    """Companion mass for a given star mass, mass function and tilt."""
    m2 = 0.3
    for _ in range(500):
        m2 = (fm / sin_i**3 * (m1 + m2) ** 2) ** (1 / 3)
    return m2


def light(m2, star_abs_g):
    """Light of one normal star, and of two equal ones, in units of the whole system."""
    return 10 ** (-0.4 * (abs_g(m2) - star_abs_g)), 2 * 10 ** (-0.4 * (abs_g(m2 / 2) - star_abs_g))


def power(t, y, freq):
    """Share of the scatter explained by a sine at each frequency."""
    y, t, out = y - y.mean(), t - t.mean(), np.empty(len(freq))
    for a in range(0, len(freq), 1000):
        w = 2 * np.pi * np.outer(freq[a : a + 1000], t)
        c, s = np.cos(w), np.sin(w)
        cy, sy, cc, ss, cs = c @ y, s @ y, (c * c).sum(1), (s * s).sum(1), (c * s).sum(1)
        out[a : a + 1000] = (ss * cy**2 + cc * sy**2 - 2 * cs * cy * sy) / (cc * ss - cs**2)
    return out / (y @ y)


# 1. search: all Gaia DR4 velocity orbits within 40 pc with a mass function above 0.05
orbits = table("orbits_40pc.csv")
for r in orbits:
    g = float(r["g_mag"]) + 5 * math.log10(float(r["parallax_mas"]) / 100)
    r["abs_g"] = g
    r["m1"] = float(np.interp(-g, -ABSG, MASS))
    r["m2"] = companion(r["m1"], mass_function(float(r["period_days"]), float(r["k1_km_s"]), float(r["eccentricity"])))
    r["one"], r["pair"] = light(r["m2"], g)
if __name__ == "__main__":
    print(f"{len(orbits)} velocity orbits within 40 pc; a normal companion would outshine the system in {sum(r['one'] > 1 for r in orbits)}:")
    for r in sorted(orbits, key=lambda r: -r["one"]):
        if r["one"] > 1:
            print(f"  {r['gaia_dr4']:20s} {r['name']:17s} {r['group']:18s} {1000 / float(r['parallax_mas']):5.1f} pc  P {float(r['period_days']):8.3f} d  companion > {r['m2']:5.2f}  one star {r['one']:7.1f}x  pair {r['pair']:7.2f}x")

    curves = table("light_curves.csv")
    models = table("white_dwarf_models.csv")
    for s in table("three_stars.csv"):
        o = next(r for r in orbits if r["gaia_dr4"] == s["gaia_dr4"])
        parsec = 1000 / float(o["parallax_mas"])
        modulus = 5 * math.log10(parsec / 10)
        mk = float(s["ks_mag"]) - modulus
        # Mann et al. 2019 (mass) and 2015 (radius) from the infrared brightness, which a white dwarf does not disturb
        m1 = 10 ** sum(c * (mk - 7.5) ** i for i, c in enumerate((-0.642, -0.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4)))
        radius = 1.9515 - 0.3520 * mk + 0.01680 * mk**2
        period, k1, dk, ecc = (float(s[k]) for k in ("period_days", "k1_km_s", "k1_error", "eccentricity"))
        fm = mass_function(period, k1, ecc)
        m2 = companion(m1, fm)
        low, high = companion(0.97 * m1, mass_function(period, k1 - dk, ecc)), companion(1.03 * m1, mass_function(period, k1 + dk, ecc))
        one, pair = light(m2, o["abs_g"])
        axis = ((m1 + m2) * (period / 365.25) ** 2) ** (1 / 3) * RSUN_PER_AU
        tide = 1300 * m2 / m1 * (radius / axis) ** 3
        print(f"\n{s['name']}: {parsec:.1f} pc, red dwarf {m1:.2f} solar masses and {radius:.2f} solar radii, orbit {period:.4f} d = {24 * period:.1f} h, {axis:.1f} solar radii wide")
        print(f"  companion at least {m2:.2f} solar masses ({low:.2f}-{high:.2f}); a normal star would give {one:.1f}x the light of the whole system, a pair {pair:.2f}x; a neutron star of 1.4 needs a tilt below {math.degrees(math.asin((fm / (1.4**3 / (m1 + 1.4) ** 2)) ** (1 / 3))):.0f} deg")

        # 2. periods in the light curves
        mine = [r for r in curves if r["star"] == s["name"]]
        parts = sorted({r["data"] for r in mine}, key=lambda d: (len(d), d))
        t = np.array([float(r["time_bjd_minus_2457000"]) for r in mine])
        y = np.array([float(r["brightness_ppt"]) for r in mine])
        part = np.array([parts.index(r["data"]) for r in mine])
        for k in range(len(parts)):
            y[part == k] -= np.median(y[part == k])
        if parts[0].startswith("TESS"):
            best, half = [], []
            for k in range(len(parts)):
                q = part == k
                flat = y[q] - np.polyval(np.polyfit(t[q], y[q], 1), t[q])
                freq = np.arange(0.08, 8, 0.002)
                peak = freq[power(t[q], flat, freq).argmax()]
                fine = 1 / np.linspace(0.93 / peak, 1.07 / peak, 1401)
                best.append(1 / fine[power(t[q], flat, fine).argmax()])
            best = np.array(best)
            print(f"  strongest period in each of {len(best)} TESS sectors: {', '.join(f'{b:.3f}' for b in best)}; mean {best.mean():.4f} +- {best.std(ddof=1) / math.sqrt(len(best)):.4f} d, {100 * (best.mean() / period - 1):+.2f} % from Gaia")
        else:
            ok = np.zeros(len(t), bool)
            for k in range(len(parts)):
                q = part == k
                ok |= q & (np.abs(y) < 4 * 1.4826 * np.median(np.abs(y[q])))
            freq = np.arange(0.5, 14, 1e-4)
            p = power(t[ok], y[ok], freq)
            print(f"  {ok.sum()} ZTF points, strongest period between 0.07 and 2 d: {1 / freq[p.argmax()]:.5f} d, explains {100 * p.max():.0f} % of the scatter")
            # 3. tide: two waves per orbit, highest when the star moves fastest towards or away from us
            zero = 936.875 + float(s["t_periastron"]) - math.radians(float(s["arg_periastron_deg"])) * period / (2 * np.pi)
            angle = 2 * np.pi * (t - zero) / period
            year = np.minimum(np.floor((t - 1150.5) / 365.25), 3).astype(int)
            waves = []
            for n in range(4):
                q = year == n
                cols = [(part[q] == k) * 1.0 for k in np.unique(part[q])] + [f(m * angle[q]) for m in (1, 2) for f in (np.cos, np.sin)]
                a, w = np.column_stack(cols), np.ones(q.sum())
                for _ in range(8):
                    c = np.linalg.lstsq(a * w[:, None], y[q] * w, rcond=None)[0]
                    rest = y[q] - a @ c
                    w = (np.abs(rest) < 4 * 1.4826 * np.median(np.abs(rest))) * 1.0
                waves.append((math.hypot(c[-2], c[-1]), math.degrees(math.atan2(c[-1], c[-2])) / 2, math.hypot(c[-4], c[-3]), int(w.sum())))
                print(f"    season {2018 + n}: {waves[-1][3]} points, spots {waves[-1][2]:.0f} ppt, double wave {waves[-1][0]:.0f} ppt, highest {waves[-1][1]:+.0f} deg from the expected point")
            a = np.array([w[0] for w in waves])
            print(f"  double wave {a.mean():.0f} +- {a.std(ddof=1) / 2:.0f} ppt; a tide should give up to {tide:.0f} ppt; the star fills {100 * radius / (axis * 0.49 * (m1 / m2) ** (2 / 3) / (0.6 * (m1 / m2) ** (2 / 3) + math.log(1 + (m1 / m2) ** (1 / 3)))):.0f} % of its Roche lobe")
            print(f"  eclipses if tilted by more than {math.degrees(math.acos(radius / axis)):.0f} deg, up to {24 * 60 * period * math.asin(radius / axis) / math.pi:.0f} minutes long; companion farthest away at BJD {2457000 + zero + 0.75 * period:.3f} + n x {period:.7f}")

        # 4. white dwarf temperature if all the ultraviolet light came from it
        target, temps = float(s["nuv_mag"]) - modulus, []
        for mass in (m2, m2 + 0.2):
            grid = sorted({float(r["mass"]) for r in models})
            near = min(grid, key=lambda x: abs(x - mass))
            row = sorted((float(r["teff"]), float(r["nuv"]), float(r["g"])) for r in models if float(r["mass"]) == near)
            temps.append(np.interp(-target, [-r[1] for r in row], [r[0] for r in row]))
        print(f"  ultraviolet: absolute magnitude {target:.1f}, white dwarf at most {temps[0]:.0f} to {temps[1]:.0f} K")
        ratio = 3631 * 10 ** (-0.4 * float(s["nuv_mag"])) / (1594 * 10 ** (-0.4 * float(s["j_mag"])))
        others = sorted(float(r["nuv_over_j"]) for r in table("red_dwarf_uv.csv"))
        print(f"  ultraviolet against infrared {ratio:.1e}, {ratio / others[len(others) // 2]:.1f} times the middle of {len(others)} red dwarfs; {sum(x > ratio for x in others)} of them are brighter")

        # 5. J0037-1343: Gaia's positions against Gaia's velocities
        if s["pos_A"]:
            A, B, F, G = (float(s["pos_" + k]) for k in "ABFG")
            u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
            size = math.sqrt(u + math.sqrt(u * u - v * v))
            tilt = math.degrees(math.acos(v / size**2))
            by_position = size / float(s["pos_parallax"])
            by_velocity = k1 * period * 86400 * math.sqrt(1 - ecc**2) / (2 * math.pi) / 1.495979e8 / math.sin(math.radians(tilt))
            phase = (float(s["arg_periastron_deg"]) + 360 * (float(s["pos_t"]) - float(s["t_periastron"])) / period) % 360
            print(f"  positions: period {float(s['pos_period']):.5f} +- {float(s['pos_period_error']):.5f} d (velocities {period:.5f}), swing {size:.2f} mas, tilt {tilt:.0f} deg, true companion mass {companion(m1, fm, math.sin(math.radians(tilt))):.2f}")
            print(f"  orbit size positions / velocities {by_position / by_velocity:.2f} +- {by_position / by_velocity / float(s['pos_significance']):.2f}; phase {phase:.0f} deg against {float(s['pos_arg_deg']) + 180:.0f} deg")
