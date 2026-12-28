"""Step 2. The brightest each candidate gets for anyone on the Earth's night side: asteroid at least 10 degrees up, Sun at
least 12 degrees down, asteroid outside the Earth's shadow. Paths from JPL Horizons. Writes brightness.csv."""
import json, re, time, urllib.parse, urllib.request, warnings
import numpy as np, pandas as pd
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
warnings.filterwarnings("ignore")
AU, RE, N = 149597870.7, 6378., 3000
i = np.arange(N) + .5
p, q = np.arccos(1 - 2 * i / N), np.pi * (1 + 5 ** .5) * i
SITES = np.array([np.cos(q) * np.sin(p), np.sin(q) * np.sin(p), np.cos(p)]).T        # 3,000 places spread evenly over the Earth


def path(des, a, b, steps):
    """Rows of [JD TDB, x, y, z] in km from the Earth's centre, and the slope G if JPL gives one."""
    cmd = f"{des};" if str(des).isdigit() else f"DES={des};"
    w = {"format": "json", "COMMAND": f"'{cmd}'", "OBJ_DATA": "'YES'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
         "CENTER": "'500@399'", "START_TIME": f"'JD{a:.6f}'", "STOP_TIME": f"'JD{b:.6f}'", "STEP_SIZE": f"'{steps}'",
         "REF_PLANE": "'FRAME'", "OUT_UNITS": "'KM-S'", "VEC_TABLE": "'1'", "CSV_FORMAT": "'YES'"}
    t = json.load(urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(w), timeout=60))["result"]
    if "$$SOE" not in t:
        return None, None
    g = re.search(r"\bG=\s*([-\d.]+)", t)
    rows = [l.split(",") for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n")]
    return np.array([[float(r[0])] + [float(x) for x in r[2:5]] for r in rows]), float(g[1]) if g else .15


def sun(t):
    return (get_body_barycentric("sun", t) - get_body_barycentric("earth", t)).xyz.to_value("km").T


def magnitude(H, G, ast, sn, sites):
    """Brightness for each site, 99 where it is not dark or the asteroid is too low."""
    d = ast - RE * sites
    x = np.linalg.norm(d, axis=1)
    su = sn / np.linalg.norm(sn)
    ok = ((d * sites).sum(1) / x > np.sin(np.radians(10))) & (sites @ su < -np.sin(np.radians(12)))
    along = ast @ su
    if along < 0 and np.linalg.norm(ast - along * su) < RE * (1 + along / 1.38e6):          # inside the Earth's shadow
        return np.full(len(sites), 99.), x
    r = np.linalg.norm(ast - sn)
    tan = np.tan(np.arccos(np.clip(d @ (ast - sn) / x / r, -1, 1)) / 2)
    phase = (1 - G) * np.exp(-3.33 * tan ** .63) + G * np.exp(-1.87 * tan ** 1.22)
    return np.where(ok, H + 5 * np.log10(x * r / AU ** 2) - 2.5 * np.log10(np.maximum(phase, 1e-9)), 99.), x


if __name__ == "__main__":
    out = []
    for r in pd.read_csv("candidates.csv", dtype={"des": str}).itertuples():
        km = r.dist * AU
        w = min(3., max(.12, km / 8 / 86400 * 6)) if km < 5e6 else 20
        V, G = path(r.des, r.jd - w, r.jd + w, 720)
        if V is None:                                                 # Bennu's JPL path ends soon after its 2135 pass
            V, G = path(r.des, r.jd - w / 4, r.jd + w / 6, 400)
        if V is None:
            print("no path for", r.fullname)
            continue
        t = Time(V[:, 0], format="jd", scale="tdb")
        S, best, curve = sun(t), (99., "", 0), []
        for k in range(len(V)):
            m, x = magnitude(r.h, G, V[k, 1:], S[k], SITES)
            j = m.argmin()
            curve.append(m[j])
            if m[j] < best[0]:
                best = (m[j], t[k].utc.iso[:16], x[j])
        hours = (np.array(curve) < 6).sum() * (V[1, 0] - V[0, 0]) * 24
        out.append((r.fullname.strip(), best[1], round(best[0], 2), round(hours, 1), round(best[2]), r.h))
        time.sleep(.15)
    R = pd.DataFrame(out, columns="asteroid brightest_utc best_magnitude hours_brighter_than_6 km_from_observer H".split())
    R = R.sort_values("best_magnitude")
    R.to_csv("brightness.csv", index=False)
    print(R.head(12).to_string(index=False))
