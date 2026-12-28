"""HD 7977: where the star stood on Hamburg plates (tests A and B of preregistration.md), against comparison stars measured the same way.

    python3 old_positions.py                   the test itself, from hamburg_offsets.csv and catalogue_offsets.csv (seconds)
    python3 old_positions.py fetch DIR         downloads the detections from APPLAUSE DR4 and Gaia DR3, UCAC5, 2MASS, URAT1 stars (about an hour)
    python3 old_positions.py measure DIR       measures every star again from those downloads (a few minutes)

An "offset" is a star's place minus the straight line of its own Gaia DR3 position and motion, in mas. "Amplitude" is how much of the offset
expected from the published orbit is seen: 0 is the straight line of Gaia DR3, 1 is the orbit.
"""
import collections
import csv
import json
import math
import os
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PARENT = HERE.parents[3] / "code" / "hd-7977-missed-the-solar-system"
sys.path.insert(0, str(PARENT))
RA, DEC, STAR = 20.131651824091296, 61.88252154515668, "510911618569239040"
APPLAUSE = "https://www.plate-archive.org/tap/sync"
VIZIER = "https://vizier.idia.ac.za/viz-bin/asu-tsv"
MAS = 3.6e6
# frozen on the comparison stars before HD 7977 was measured: degree in place, degree in magnitude, colour term, radius (deg), magnitude window below and above
FROZEN = (2, 2, 1, 1.5, 2.5, 2.5)
CATALOGUE_SETTINGS = (1, 1, 1, 1.0, 1.5, 1.0)
CATALOGUES = {"UCAC5": ("I/340/ucac5", "EPucac", .009), "2MASS": ("II/246/out", "JD", .05), "URAT1": ("I/329/urat1", "Epoch", .010)}
GROUPS = {
    "Schmidt 1962-69": lambda t: t["telescope"] == "Grosser Schmidt-Spiegel",
    "Lippert <1940": lambda t: t["telescope"].startswith("Lippert") and t["year"] < 1940,
    "Lippert 1954": lambda t: t["telescope"].startswith("Lippert") and t["year"] > 1950,
    "AG 1929": lambda t: t["telescope"].startswith("AG") and t["year"] < 1940,
    "AG 1956": lambda t: t["telescope"].startswith("AG") and t["year"] > 1950,
    "Schmidt 1985": lambda t: t["telescope"] == "Hamburger Schmidt-Spiegel",        # seen before the freeze: reported, not in the test
}


# ---------------------------------------------------------------- downloads
def applause(sql, tries=3):
    """The server sometimes refuses a query that it answers a moment later."""
    try:
        return ask(sql)
    except Exception:
        if tries == 0:
            raise
        time.sleep(4)
        return applause(sql, tries - 1)


def ask(sql):
    body = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="votable", QUERY=sql)).encode()
    text = urllib.request.urlopen(urllib.request.Request(APPLAUSE, body, {"User-Agent": "curl/8"}), timeout=110).read().decode("utf8", "replace")
    if 'QUERY_STATUS" value="ERROR' in text:
        raise RuntimeError(text[:500])
    return re.findall(r'<FIELD name="([^"]+)"', text), [re.findall(r"<TD[^>]*?(?:/>|>(.*?)</TD>)", x, re.S) for x in re.findall(r"<TR>(.*?)</TR>", text, re.S)]


def vizier(source, path, radius="130", **cuts):
    q = {"-source": source, "-c": f"{RA:.6f} {DEC:+.6f}", "-c.rm": radius, "-out.max": "unlimited", "-oc.form": "dec", **cuts}
    path.write_bytes(urllib.request.urlopen(VIZIER + "?" + urllib.parse.urlencode(q) + "&-out.all", timeout=170).read())


def fetch(d):
    d.mkdir(exist_ok=True)
    vizier("I/355/gaiadr3", d / "gaia.tsv", radius="170", Gmag="<13")
    vizier("I/340/ucac5", d / "UCAC5.tsv", **{"f.mag": "<12.2"})
    vizier("II/246/out", d / "2MASS.tsv", Jmag="<10.5")
    vizier("I/329/urat1", d / "URAT1.tsv", **{"f.mag": "<12.2"})
    names, rows = applause("SELECT source_id,plate_id,scan_id,archive_id FROM applause_dr4.source_calib WHERE gaiaedr3_id = " + STAR)
    csv.writer(open(d / "scans.csv", "w")).writerows([names] + rows)
    plates = sorted({q[1] for q in rows})
    for name, table, columns in (("plates.csv", "plate", "plate_id,archive_id,telescope,numexp"), ("exposures.csv", "exposure", "plate_id,exposure_num,year_mid")):
        got = []
        for i in range(0, len(plates), 100):
            head, part = applause(f"SELECT {columns} FROM applause_dr4.{table} WHERE plate_id IN ({','.join(plates[i:i + 100])})")
            got += part
        csv.writer(open(d / name, "w")).writerows([head] + got)
    archives = ",".join(sorted({q[3] for q in rows}))
    ids = list(gaia_stars(d))

    def pull(batch, tries=0):          # only lists of Gaia numbers are fast on this server; long ones run into its time limit
        try:
            return ask("SELECT scan_id,gaiaedr3_id,ra_icrs,dec_icrs,solution_num FROM applause_dr4.source_calib "
                            f"WHERE gaiaedr3_id IN ({','.join(batch)}) AND archive_id IN ({archives})")[1]
        except Exception:
            if tries > 6:
                raise
            time.sleep(3)
            half = len(batch) // 2
            return pull(batch[:half], tries + 1) + pull(batch[half:], tries + 1) if half > 1 else pull(batch, tries + 1)

    with ThreadPoolExecutor(3) as pool, open(d / "detections.csv", "w") as f:
        w = csv.writer(f)
        w.writerow("scan_id source_id ra dec solution".split())
        for part in pool.map(pull, [ids[i:i + 15] for i in range(0, len(ids), 15)]):
            w.writerows(part)


# ---------------------------------------------------------------- places
def tsv(path):
    lines = [q.rstrip("\n") for q in open(path) if q.strip() and not q.startswith("#")]
    head = lines[0].split("\t")
    return [dict(zip(head, q.split("\t"))) for q in lines[3:] if len(q.split("\t")) == len(head)]


def num(x):
    return float(x) if x.strip() else math.nan


def gaia_stars(d):
    keys = dict(ra="RA_ICRS", dec="DE_ICRS", plx="Plx", pmra="pmRA", pmdec="pmDE", ruwe="RUWE", g="Gmag", bp="BPmag", rp="RPmag")
    out = {q["Source"].strip(): {k: num(q[v]) for k, v in keys.items()} for q in tsv(d / "gaia.tsv")}
    return {s: q for s, q in out.items() if all(math.isfinite(q[k]) for k in ("pmra", "bp", "rp"))}


def tangent(ra, dec):
    a, b, b0 = np.radians(np.asarray(ra) - RA), np.radians(np.asarray(dec)), math.radians(DEC)
    c = np.sin(b0) * np.sin(b) + np.cos(b0) * np.cos(b) * np.cos(a)
    return np.degrees(np.cos(b) * np.sin(a) / c), np.degrees((np.cos(b0) * np.sin(b) - np.sin(b0) * np.cos(b) * np.cos(a)) / c)


def on_line(s, year):
    """Place on the star's straight Gaia DR3 line, with parallax (circular orbit of the Earth, good to 2% of the parallax)."""
    L, tilt, a, b, t = math.radians(280.46 + 360 * (year - 2000)), math.radians(23.439), math.radians(s["ra"]), math.radians(s["dec"]), year - 2016.0
    X, Y, Z = -math.cos(L), -math.sin(L) * math.cos(tilt), -math.sin(L) * math.sin(tilt)
    east, north = X * math.sin(a) - Y * math.cos(a), X * math.cos(a) * math.sin(b) + Y * math.sin(a) * math.sin(b) - Z * math.cos(b)
    return s["ra"] + (s["pmra"] * t + s["plx"] * east) / MAS / math.cos(b), s["dec"] + (s["pmdec"] * t + s["plx"] * north) / MAS


def table(G, places, year, **more):
    """places: {star: (ra, dec) or (ra, dec, year)}"""
    ids = list(places)
    line = np.array([on_line(G[s], places[s][2] if len(places[s]) > 2 else year) for s in ids])
    X, Y = tangent(*line.T)
    x, y = tangent([places[s][0] for s in ids], [places[s][1] for s in ids])
    return dict(ids=ids, x=X, y=Y, east=(x - X) * MAS, north=(y - Y) * MAS, year=year, g=np.array([G[s]["g"] for s in ids]),
                colour=np.clip([G[s]["bp"] - G[s]["rp"] for s in ids], -.2, 2.2), good=np.array([G[s]["ruwe"] < 1.6 for s in ids]), **more)


def plate_tables(d, G):
    plate_of = {q["scan_id"]: q["plate_id"] for q in csv.DictReader(open(d / "scans.csv"))}
    telescope = {q["plate_id"]: q["telescope"] for q in csv.DictReader(open(d / "plates.csv"))}
    exposures = collections.defaultdict(list)
    for q in csv.DictReader(open(d / "exposures.csv")):
        exposures[q["plate_id"]].append(q)
    found = collections.defaultdict(dict)
    for q in csv.DictReader(open(d / "detections.csv")):
        if q["source_id"] in G and q["scan_id"] in plate_of:
            k = (q["scan_id"], q["solution"] or "1")
            found[k][q["source_id"]] = None if q["source_id"] in found[k] else (float(q["ra"]), float(q["dec"]))     # listed twice: dropped
    out = []
    for (scan, solution), stars in found.items():
        p = plate_of[scan]
        e = exposures[p]
        if not e:
            continue
        year = num(e[min(int(solution) - 1, len(e) - 1)]["year_mid"] or e[0]["year_mid"])
        stars = {s: v for s, v in stars.items() if v}
        if math.isfinite(year) and len(stars) >= 30:
            out.append(table(G, stars, year, plate=p, telescope=telescope[p]))
    return out


def catalogue_table(d, G, name):
    from scipy.spatial import cKDTree
    _, epoch, _ = CATALOGUES[name]
    rows = tsv(d / f"{name}.tsv")
    ra, dec = ("RAICRS", "DEICRS") if name == "URAT1" else ("RAJ2000", "DEJ2000")
    P = np.array([[num(q[ra]), num(q[dec]), num(q[epoch])] for q in rows])
    if name == "2MASS":
        P[:, 2] = 2000 + (P[:, 2] - 2451545) / 365.25
    ids, c = list(G), math.cos(math.radians(DEC))
    near, i = cKDTree([(G[s]["ra"] * c, G[s]["dec"]) for s in ids]).query(np.c_[P[:, 0] * c, P[:, 1]])
    places = {}
    for k in np.argsort(near):
        if near[k] < 1.2 / 3600 and ids[i[k]] not in places and np.isfinite(P[k]).all():
            places[ids[i[k]]] = tuple(P[k])
    return table(G, places, places[STAR][2])


# ---------------------------------------------------------------- local solution around each star
def terms(dx, dy, m, c, place, light, colour):
    cols = [np.ones_like(dx)] + [dx**(i - j) * dy**j for i in range(1, place + 1) for j in range(i + 1)] + [m**i for i in range(1, light + 1)]
    return np.array(cols + ([c] if colour else [])).T


def local(t, targets, place, light, colour, radius, fainter, brighter):
    """Offset of each target from what its neighbours show; the target itself is left out."""
    out, index = {}, {s: i for i, s in enumerate(t["ids"])}
    good = t["good"] & (np.hypot(t["east"], t["north"]) < 4000)
    for s in targets:
        if s not in index:
            continue
        j = index[s]
        dx, dy, m, c = (t["x"] - t["x"][j]) / radius, (t["y"] - t["y"][j]) / radius, t["g"] - t["g"][j], t["colour"] - t["colour"][j]
        r = np.hypot(dx, dy)
        u = good & (r < 1) & (m > -fainter) & (m < fainter + brighter)
        u[j] = False
        X = terms(dx[u], dy[u], m[u], c[u], place, light, colour)
        if len(X) < 2 * X.shape[1] + 8:
            continue
        w0 = (1 - r[u]**2) * np.exp(-.5 * m[u]**2) + .02
        w, Y = w0, np.c_[t["east"][u], t["north"][u]]
        for _ in range(8):
            A = X.T * w
            coef = np.linalg.solve(A @ X + 1e-9 * np.eye(X.shape[1]), A @ Y)
            miss = np.hypot(*(Y - X @ coef).T)
            sigma = np.median(miss) / 1.177
            w = w0 / (1 + (miss / sigma / 2)**2)**1.5
        out[s] = (t["east"][j] - coef[0, 0], t["north"][j] - coef[0, 1], sigma)
    return out


def _local(a):
    return local(*a)


def plate_mean(tables, results, s, group):
    """Robust mean over plates; the scans of one plate are averaged first."""
    per = collections.defaultdict(list)
    for t, q in zip(tables, results):
        if group(t) and s in q:
            per[t["plate"]].append(q[s])
    if not per:
        return None
    a = np.array([np.mean(v, 0) for v in per.values()])
    w, m = 1 / (a[:, 2]**2 + 100**2), np.median(a[:, :2], 0)
    for _ in range(10):
        miss = np.hypot(*(a[:, :2] - m).T)
        sigma = max(np.median(miss) / 1.177, 40) if len(a) > 2 else 300
        k = w / (1 + (miss / sigma / 2.5)**2)
        m = (k[:, None] * a[:, :2]).sum(0) / k.sum()
    return m[0], m[1], len(a)


def spread(v):
    v = np.asarray(v)
    return 1.4826 * np.median(abs(v - np.median(v)))


def comparison(G, low, high, radius):
    return [s for s, q in G.items() if low < q["g"] < high and q["ruwe"] < 1.4 and s != STAR and np.hypot(*tangent(q["ra"], q["dec"])) < radius]


def measure(d):
    G = gaia_stars(d)
    tables, targets = plate_tables(d, G), comparison(G, 8.0, 9.8, 1.9)
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(_local, [(t, targets + [STAR], *FROZEN) for t in tables], chunksize=4))
    with open(HERE / "hamburg_offsets.csv", "w") as f:
        w = csv.writer(f)
        w.writerow("group mean_year source_id star east_mas north_mas plates".split())
        for name, group in GROUPS.items():
            m = {s: plate_mean(tables, results, s, group) for s in [STAR] + targets}
            m = {s: v for s, v in m.items() if v}
            most, year = max(v[2] for v in m.values()), np.mean([t["year"] for t in tables if group(t)])
            for s, v in m.items():
                if s == STAR or v[2] >= most / 2 or name == "Schmidt 1985":
                    w.writerow([name, round(year, 2), s, "HD 7977" if s == STAR else "comparison", round(v[0], 1), round(v[1], 1), v[2]])
    with open(HERE / "catalogue_offsets.csv", "w") as f:
        w = csv.writer(f)
        w.writerow("group mean_year source_id star east_mas north_mas".split())
        for name in CATALOGUES:
            t = catalogue_table(d, G, name)
            for s, v in local(t, [STAR] + comparison(G, 8.92 - .8, 8.92 + .8, 2.0), *CATALOGUE_SETTINGS).items():
                w.writerow([name, round(t["year"], 2), s, "HD 7977" if s == STAR else "comparison", round(v[0], 1), round(v[1], 1)])


# ---------------------------------------------------------------- the test
def expected(year, light):
    """Mean offset from the DR3 line expected by the 1,500 orbits published with the parent entry."""
    import reproduce as r
    rows = list(csv.reader(open(PARENT / "orbit_samples.csv")))
    q = dict(zip(rows[0], np.array(rows[1:], float).T))
    p, mass = r.PARALLAX, q["mass_star"] + q["mass_companion"]
    state = np.c_[q["x_mas"] / p, q["y_mas"] / p, q["z_au"], q["vx_mas_yr"] / p, q["vy_mas_yr"] / p, q["vz_au_yr"]]
    pos, _ = r.propagate(state, mass, np.array([year - r.T0]))
    k = q["mass_companion"] / mass - light
    return np.array([(q["offset_east"] + q["pm_east"] * (year - r.T0) - k * pos[:, 0, 0] * p).mean() - .144 * (year - 2016),
                     (q["offset_north"] + q["pm_north"] * (year - r.T0) - k * pos[:, 0, 1] * p).mean() - .010 * (year - 2016)])


def read(path, light):
    out = {}
    for q in csv.DictReader(open(path)):
        g = out.setdefault(q["group"], dict(year=float(q["mean_year"]), stars={}))
        g["stars"][q["source_id"]] = np.array([float(q["east_mas"]), float(q["north_mas"])])
    for name, g in out.items():
        g["here"] = g["stars"].pop(STAR)
        M = np.array(list(g["stars"].values()))
        g["middle"], g["error"], g["orbit"] = np.median(M, 0), np.array([spread(M[:, 0]), spread(M[:, 1])]), expected(g["year"], light[name] if light else .003)
    return out


def amplitude(groups, place):
    top = low = 0
    for g in groups.values():
        o = place(g)
        if o is not None:
            top += ((o - g["middle"]) / g["error"]**2) @ g["orbit"]
            low += (g["orbit"]**2 / g["error"]**2).sum()
    return top / low, low**-.5


def show(groups):
    for name, g in groups.items():
        o, M = g["here"] - g["middle"], np.array(list(g["stars"].values())) - g["middle"]
        print(f"  {name:16s} {g['year']:.1f}  east {o[0]:+7.1f} +- {g['error'][0]:.0f}  north {o[1]:+7.1f} +- {g['error'][1]:.0f}   orbit {g['orbit'][0]:+6.1f} {g['orbit'][1]:+6.1f}"
              f"   as far along the prediction: {(M @ g['orbit'] >= o @ g['orbit']).sum()} of {len(M)}")


def test():
    plates = read(HERE / "hamburg_offsets.csv", None)
    late = {"Schmidt 1985": plates.pop("Schmidt 1985")} if "Schmidt 1985" in plates else {}
    print("Hamburg plates (test A, blind)")
    show(plates)
    stars = sorted({s for g in plates.values() for s in g["stars"]})
    stars = [s for s in stars if sum(s in g["stars"] for g in plates.values()) >= 4]
    A, B = amplitude(plates, lambda g: g["here"])[0], np.array([amplitude(plates, lambda g: g["stars"].get(s))[0] for s in stars])
    print(f"  amplitude {A:.2f} +- {spread(B):.2f}; as large among comparison stars: {(B >= A).sum()} of {len(B)}")
    print("Hamburg Schmidt 1985 (seen before, not in the test)")
    show(late)
    cats = read(HERE / "catalogue_offsets.csv", {k: v[2] for k, v in CATALOGUES.items()})
    print("Catalogues (test B, not blind)")
    show(cats)
    two = {k: cats[k] for k in ("UCAC5", "2MASS")}
    b, e = amplitude(two, lambda g: g["here"])
    rng = np.random.default_rng(0)
    pick = {k: list(g["stars"].values()) for k, g in two.items()}
    draws = np.array([sum(((pick[k][rng.integers(len(pick[k]))] - g["middle"]) / g["error"]**2) @ g["orbit"] for k, g in two.items()) for _ in range(20000)]) * e * e
    print(f"  UCAC5 and 2MASS: amplitude {b:.2f} +- {e:.2f}; share of comparison draws as large {(draws >= b).mean():.3f}")
    json.dump(dict(hamburg_amplitude=[round(A, 2), round(spread(B), 2)], catalogue_amplitude=[round(b, 2), round(e, 2)]), open(HERE / "amplitudes.json", "w"))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] in ("fetch", "measure"):
        dict(fetch=fetch, measure=measure)[sys.argv[1]](pathlib.Path(sys.argv[2]))
    else:
        test()
