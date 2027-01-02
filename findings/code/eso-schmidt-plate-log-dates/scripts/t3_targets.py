"""T3: named comets, planets and numbered asteroids against JPL Horizons. One request per target and observatory, cached."""
import re, time, urllib.parse, urllib.request
from common import *
API = "https://ssd.jpl.nasa.gov/api/horizons.api"; NAMES = {"P/HAL": "DES=1P;CAP<1990", "P/CRO": "DES=27P;CAP<1990", "P/GUN": "DES=65P;CAP<1990", "P/V-B": "DES=53P;CAP<1990", "P/W-H": "DES=123P;CAP<1995", "PLUTO": "999", "URANUS": "799", "NEPTUNE": "899", "SATURN": "699", "JUPITER": "599"}
UA = os.environ.get("FETCH_UA", "eso-schmidt-dates script")


def horizons(cmd, t, code):
    """apparent-free ICRF RA, Dec at the given UT MJDs"""
    key = re.sub(r"\W+", "_", f"hz_{cmd}_{code}"); f = os.path.join(HERE, "..", "cache", key + ".txt")
    if not os.path.exists(f):
        out = []
        for a in range(0, len(t), 60):
            q = dict(format="text", COMMAND=f"'{cmd}'", OBJ_DATA="NO", MAKE_EPHEM="YES", EPHEM_TYPE="OBSERVER", CENTER=f"'{code}@399'", TLIST="'" + " ".join("%.5f" % (x + 2400000.5) for x in t[a:a + 60]) + "'", TLIST_TYPE="JD", QUANTITIES="'1'", ANG_FORMAT="DEG", CSV_FORMAT="YES")
            r = urllib.request.Request(API + "?" + urllib.parse.urlencode(q), headers={"User-Agent": UA}); s = urllib.request.urlopen(r, timeout=60).read().decode()
            if "$$SOE" not in s: raise SystemExit(cmd + ": " + s[-600:])
            out += [l for l in s.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]; time.sleep(1)
        open(f, "w").write("\n".join(out))
    L = [l.split(",") for l in open(f)]; assert len(L) == len(t), (cmd, len(L), len(t)); return np.array([float(l[3]) for l in L]), np.array([float(l[4]) for l in L])


def run(inst, sel, code, expected):
    P = plates(inst); rows = []
    for cmd, idx in sel(P).items():
        mid = P["mjd"][idx] + P["day"][idx] / 2; t = np.sort(np.unique(np.round((mid[:, None] + SHIFTS).ravel(), 5))); ra, de = horizons(cmd, t, code)
        for i, m in zip(idx, mid):
            k = np.searchsorted(t, np.round(m + SHIFTS, 5) - 2e-6); a, d = ra[k], de[k]; c = np.cos(np.radians(P["de"][i])); sep = np.hypot(((a - P["ra"][i] + 180) % 360 - 180) * c, d - P["de"][i]) * 60
            mo = float(np.hypot(((a[4] - a[3] + 180) % 360 - 180) * c, d[4] - d[3]) * 60); o = np.argsort(sep); dec = mo >= 6 and sep[o[0]] <= 10 and sep[o[1]] >= 2 * sep[o[0]]
            rows.append(dict(inst=inst, plate=P["id"][i], object=P["object"][i], target=cmd.split(";")[0], year=int(P["epoch"][i]), listed_hour=round(float(P["hour"][i]), 2), motion_arcmin_day=round(mo, 1), nearest_shift=int(SHIFTS[o[0]]), sep_arcmin=round(float(sep[o[0]]), 1), next_sep_arcmin=round(float(sep[o[1]]), 1), sep_at_listed=round(float(sep[3]), 1), sep_at_plus1=round(float(sep[4]), 1), decides=bool(dec), expected=int(P["h1"][i]) if expected is None else expected))
    return rows


def eso(P):
    S = {}
    for i, o in enumerate(P["object"]):
        m = re.fullmatch(r"\((\d+)\)", o.strip()); c = NAMES.get(o.strip()) or (m.group(1) + ";" if m else None)
        if c and np.isfinite(P["mjd"][i]) and np.isfinite(P["ra"][i]): S.setdefault(c, []).append(i)
    return {k: np.array(v) for k, v in S.items()}


def ukst(P): return {"DES=1P;CAP<1990": np.where((P["object"] == "COMET") & (P["epoch"] > 1985.66) & (P["epoch"] < 1987))[0]}


if __name__ == "__main__":
    E = run("ESO100", eso, "809", None); U = run("SID124", ukst, "413", 0); write("t3_targets.csv", E + U); res = {}
    for n, R in (("ESO", E), ("UK Schmidt control", U)):
        D = [r for r in R if r["decides"]]; c = {int(s): sum(r["nearest_shift"] == s for r in D) for s in SHIFTS}; ok = sum(r["nearest_shift"] == r["expected"] for r in D); res[n] = dict(plates=len(R), deciding=len(D), by_shift=c, as_expected=ok); print(n, res[n])
        for r in D:
            if r["nearest_shift"] != r["expected"]: print("   exception", r)
    e = res["ESO"]; e["passed"] = e["deciding"] >= 10 and e["as_expected"] >= .9 * e["deciding"]; print("PASS" if e["passed"] else "FAIL"); save("t3_targets.json", res)
