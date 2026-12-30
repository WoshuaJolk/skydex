"""Astrometric J2000 places of about 116,000 numbered asteroids at any date from 1974 to 2002, to a fraction of an arcsecond.

These are the numbered asteroids of absolute magnitude H < 16.6 that can get brighter than V = 17.9 as seen from the Earth.

Orbits: JPL Small-Body Database. Planets: JPL DE421 (package skyfield-data). Motion: integrate.c (compiled on first use).
Needs numpy, scipy, jplephem, skyfield-data and a C compiler."""
import json, os, subprocess, urllib.parse, urllib.request, warnings
import numpy as np
from plates import DATA, HERE, gmst, jd, dt
warnings.filterwarnings("ignore")
from jplephem.spk import SPK
import skyfield_data

AU, C, GM = 149597870.700, 173.1446326742403, 0.2959122082855911e-3
STEP, KEEP, HMAX, VBEST = -2.0, 4, 16.6, 17.9                        # days per step; keep every 4th step; faintest absolute and best apparent magnitude
FIRST, LAST = jd(dt.date(1974, 1, 1)), jd(dt.date(2003, 1, 1))
K = SPK.open(os.path.join(skyfield_data.get_skyfield_data_path(), "de421.bsp"))
path = lambda n: os.path.join(DATA, n)


def _best(r):
    """the brightest an asteroid can get: nearest to the Sun and opposite to it in the sky"""
    q = float(r[4]) * (1 - float(r[3])); return float(r[9]) + 5 * np.log10(q * (q - 1)) if q > 1.05 else -99.0


def _prepare():
    os.makedirs(DATA, exist_ok=True)
    if not os.path.exists(path("orbits.json")):
        q = {"fields": "pdes,name,epoch,e,a,i,om,w,ma,H,G", "sb-kind": "a", "sb-ns": "n", "full-prec": "true", "sb-cdata": '{"AND":["H|LT|%s"]}' % HMAX}
        with urllib.request.urlopen("https://ssd-api.jpl.nasa.gov/sbdb_query.api?" + urllib.parse.urlencode(q), timeout=300) as r:
            open(path("orbits.json"), "wb").write(r.read())
    data = json.load(open(path("orbits.json")))["data"]; epoch = max(set(r[2] for r in data), key=[r[2] for r in data].count)
    rows = [r for r in data if r[2] == epoch and _best(r) < VBEST]; t0 = float(epoch); steps = int(np.ceil((t0 - FIRST) / -STEP / KEEP)) * KEEP; first = int((LAST - t0) / (STEP * KEEP))
    meta = dict(t0=t0, first=first, num=[r[0] for r in rows], name=[r[1] or "" for r in rows], H=[float(r[9]) for r in rows], G=[float(r[10] or .15) for r in rows])
    if not os.path.exists(path("states.bin")):
        from scipy.integrate._ivp import dop853_coefficients as rk
        t = (t0 + STEP * (np.arange(steps)[:, None] + rk.C[:12][None, :])).ravel(); pos = lambda a, b: K[a, b].compute(t).T / AU; emb = pos(0, 3)
        np.stack([pos(0, 10), pos(0, 1), pos(0, 2), emb + pos(3, 399), emb + pos(3, 301)] + [pos(0, i) for i in range(4, 10)], 1).tofile(path("planets.bin"))
        np.concatenate([rk.A[:12, :12].ravel(), rk.B]).astype("f8").tofile(path("rk.bin"))
        e, a, i, om, w, M = (np.array([float(r[j]) for r in rows]) for j in range(3, 9)); i, om, w, M = map(np.radians, (i, om, w, M)); E = M.copy()
        for _ in range(60): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        n = np.sqrt(GM / a ** 3); f = 1 - e * np.cos(E); b = np.sqrt(1 - e * e); eps = np.radians(84381.448 / 3600)
        P = np.cos(om) * np.cos(w) - np.sin(om) * np.sin(w) * np.cos(i), np.sin(om) * np.cos(w) + np.cos(om) * np.sin(w) * np.cos(i), np.sin(w) * np.sin(i)
        Q = -np.cos(om) * np.sin(w) - np.sin(om) * np.cos(w) * np.cos(i), -np.sin(om) * np.sin(w) + np.cos(om) * np.cos(w) * np.cos(i), np.cos(w) * np.sin(i)
        def turn(x, y):
            X, Y, Z = (p * x + q * y for p, q in zip(P, Q)); return np.stack([X, Y * np.cos(eps) - Z * np.sin(eps), Y * np.sin(eps) + Z * np.cos(eps)], 1)
        sp, sv = K[0, 10].compute_and_differentiate(t0)
        np.concatenate([turn(a * (np.cos(E) - e), a * b * np.sin(E)) + sp / AU, turn(-a * n / f * np.sin(E), a * n * b / f * np.cos(E)) + sv / AU], 1).tofile(path("start.bin"))
        exe = path("integrate"); subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-fopenmp", os.path.join(HERE, "integrate.c"), "-o", exe, "-lm"], check=True)
        subprocess.run([exe, DATA, str(steps), str(len(rows)), str(KEEP), str(STEP), str(first)] + [str(meta["num"].index(x)) for x in ("1", "2", "4", "10")], check=True)
    return meta


META = _prepare(); NUM, NAME, H, G = META["num"], META["name"], np.array(META["H"]), np.array(META["G"])
STATES = np.memmap(path("states.bin"), dtype="f8", mode="r").reshape(-1, len(NUM), 6)


def places(j_ut, site, idx=None):
    """ra, dec in degrees and V magnitude at the UT Julian date j_ut, seen from site = (degrees east, degrees north, km)"""
    t = j_ut + np.interp(2000 + (j_ut - 2451545) / 365.25, [1973, 1975, 1978, 1980, 1982, 1984, 1986, 1988, 1990, 1993, 1996, 1999, 2003], [43.4, 45.5, 48.5, 50.5, 52.2, 53.8, 54.9, 55.8, 56.9, 59.1, 61.6, 63.5, 64.5]) / 86400
    i = int(round((t - META["t0"]) / (STEP * KEEP))); tn = META["t0"] + i * STEP * KEEP; S = np.array(STATES[i - META["first"]] if idx is None else STATES[i - META["first"]][idx])
    sp, sv = K[0, 10].compute_and_differentiate(tn); r, v = S[:, :3] - sp / AU, S[:, 3:] - sv / AU
    la, th = np.radians(site[1]), np.radians(gmst(j_ut) * 15 + site[0]); c = 1 / np.sqrt(np.cos(la) ** 2 + (1 - 1 / 298.257) ** 2 * np.sin(la) ** 2)
    x, z = (6378.137 * c + site[2]) * np.cos(la), (6378.137 * c * (1 - 1 / 298.257) ** 2 + site[2]) * np.sin(la)
    obs = (K[0, 3].compute(t) + K[3, 399].compute(t) + np.array([x * np.cos(th), x * np.sin(th), z])) / AU
    r2 = (r * r).sum(1); u = GM / r2 ** 1.5; p = (r * v).sum(1) / r2; q = (v * v).sum(1) / r2 - u; lt = 0.0; sun = K[0, 10].compute(t) / AU
    for _ in range(3):
        d = t - lt - tn
        f = 1 - u * d ** 2 / 2 + u * p * d ** 3 / 2 + u * (3 * q - 15 * p * p + u) * d ** 4 / 24 + u * p * (7 * p * p - 3 * q - u) * d ** 5 / 8
        g = d - u * d ** 3 / 6 + u * p * d ** 4 / 4 + u * (9 * q - 45 * p * p + u) * d ** 5 / 120
        h = r * f[:, None] + v * g[:, None]; y = h + sun - obs; D = np.sqrt((y * y).sum(1)); lt = D / C
    R = np.sqrt((h * h).sum(1)); e2 = ((obs - sun) ** 2).sum(); ph = np.tan(np.arccos(np.clip((R * R + D * D - e2) / (2 * R * D), -1, 1)) / 2); HH, GG = (H, G) if idx is None else (H[idx], G[idx])
    V = HH + 5 * np.log10(R * D) - 2.5 * np.log10((1 - GG) * np.exp(-3.33 * ph ** .63) + GG * np.exp(-1.87 * ph ** 1.22))
    return np.degrees(np.arctan2(y[:, 1], y[:, 0])) % 360, np.degrees(np.arcsin(y[:, 2] / D)), V


def horizons(num, times, code):
    """The same places from JPL Horizons, to check this file."""
    q = dict(format="text", COMMAND=f"'{num};'", OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", CENTER=f"'{code}@399'", TLIST="'" + " ".join(map(str, times)) + "'", TLIST_TYPE="'JD'", QUANTITIES="'1'", ANG_FORMAT="'DEG'", EXTRA_PREC="'YES'", CSV_FORMAT="'YES'")
    with urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q, safe="'"), timeout=120) as r: t = r.read().decode()
    return [tuple(float(x) for x in l.split(",")[3:5]) for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n")]


if __name__ == "__main__":
    from plates import PALOMAR
    rng = np.random.default_rng(3); T = [2442500.75, 2444300.6, 2445200.8, 2446000.7, 2447400.65]; worst = 0
    for i in list(rng.choice(np.where(H < 11)[0], 8, replace=False)) + list(rng.choice(np.where(H > 12.7)[0], 8, replace=False)):
        for j, (ra, de) in zip(T, horizons(NUM[i], T, 675)):
            a, d, _ = places(j, PALOMAR, [i]); worst = max(worst, np.hypot((a[0] - ra) * np.cos(np.radians(de)), d[0] - de) * 3600)
    print(f"{len(NUM)} asteroids; largest difference from JPL Horizons on 16 asteroids and 5 dates: {worst:.2f} arcsec")
