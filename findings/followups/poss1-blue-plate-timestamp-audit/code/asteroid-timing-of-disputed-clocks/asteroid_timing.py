"""Summarise and re-check asteroid timings on POSS-I blue plates.

  python3 asteroid_timing.py                     recompute the reported numbers from the attached tables
  python3 asteroid_timing.py --select            rebuild the plate selection and hour-angle check from public catalogues
  python3 asteroid_timing.py --remeasure XO617   fetch Horizons positions, DSS cutouts and Gaia stars again and rescore

--select and --remeasure need numpy, astropy and sep.
"""

import argparse
import csv
import io
import math
import random
import statistics
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT_CSV = HERE.parents[3] / "code" / "poss1-blue-plate-timestamp-audit" / "poss1_blue_audit.csv"
MAST = "https://outerspace.stsci.edu/download/attachments/176435492/SurveyPlateListLatest.csv"
VI25 = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VI/25/nposs&-out.all&-out.max=unlimited"
AVAILABLE = "https://gsss.stsci.edu/SkySurveys/DSS/DSS/DSSListFiles/poss1_blue.v30.lis"
SEARCHES = {
    "main": "3 deg cone, V < 17, SkyBoT error < 3 arcsec, six brightest, 3 arcsec match",
    "faint": "same cone, 17 <= V < 18.5, five brightest, 1.5 arcsec match",
    "exploratory": "4.6 deg cone, V < 19.5, SkyBoT error < 10 arcsec, six brightest on the plate, 1.5 arcsec match",
    "timing": "as main, four brightest",
}
RADIUS = {"main": 3.0, "timing": 3.0, "faint": 1.5, "exploratory": 1.5}


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch(url, timeout=120, tries=6, expect=None):
    last = b""
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "poss1-blue-asteroid-timing"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                last = r.read()
            if expect is None or expect in last[:4000]:
                return last
        except OSError:
            pass
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"no usable response from {url[:80]}: {last[:80]!r}")


def summary(plates, meas):
    per = defaultdict(list)
    for m in meas:
        if m["scored"] == "1":
            per[m["region"]].append(m)
    tally = defaultdict(lambda: [0, 0, 0, 0, 0])
    offsets = defaultdict(list)
    for p in plates:
        ms = per[p["region"]]
        first = sum(m["hit"] == "1" for m in ms if m["candidate"] == "catalogue")
        second = sum(m["hit"] == "1" for m in ms if m["candidate"] != "catalogue")
        win = "catalogue" if (first and not second) or first - second >= 2 else \
            p["second_candidate"] if (second and not first) or second - first >= 2 else ""
        vals = [float(m["offset_min"]) for m in ms if win and m["candidate"] == win and m["offset_min"]]
        med = statistics.median(vals) if vals else None
        if med is not None:
            offsets["disputed" if p["group"] == "disputed" else "agreeing"].append((p["plate"], round(med, 2)))
        t = tally["disputed" if p["group"] == "disputed" else "agreeing"]
        t[0] += 1
        t[1] += bool(win)
        t[2] += len(ms) // 2
        t[3] += max(first, second) if win else 0
        t[4] += min(first, second) if win else first + second
        print(f"{p['region']} {p['plate']:6} {p['group']:13} scored {len(ms) // 2}  catalogue {first}  "
              f"{p['second_candidate']} {second}  -> {win or '-':10} {'' if med is None else f'{med:+.2f} min'}")
    for g, (n, w, s, h, o) in tally.items():
        off = [v for _, v in offsets[g]]
        print(f"{g}: {w}/{n} plates resolved, {h}/{s} asteroids at the supported time, {o} at the other; "
              f"offset median {statistics.median(off):+.2f}, sd {statistics.stdev(off):.2f}, range {min(off):+.2f} to {max(off):+.2f} min")
    scored = [m for m in meas if m["scored"] == "1"]
    seps = [float(m["sep_arcsec"]) for m in scored if m["hit"] == "1"]
    print(f"all hits {len(seps)}, median separation {statistics.median(seps):.2f} arcsec; "
          f"shifted-position hits {sum(int(m['null_hits']) for m in scored)}/{4 * len(scored)}")
    chart = {r["plate"]: float(r["offset_min"]) for r in read("clock_offsets.csv")}
    assert chart == dict(offsets["disputed"] + offsets["agreeing"]), "clock_offsets.csv disagrees with the measurements"


def select():
    from astropy.coordinates import EarthLocation
    from astropy.time import Time
    import warnings
    warnings.filterwarnings("ignore")
    mast = {r["Region"]: r for r in csv.DictReader(io.StringIO(fetch(MAST).decode("utf-8")))}
    log = {}
    for line in fetch(VI25).decode("utf-8").splitlines():
        c = [x.strip() for x in line.split("\t")]
        if c[0].isdigit() and len(c) > 20:
            log.setdefault(c[2], c)
    listed = {s.split()[0] for s in fetch(AVAILABLE).decode("utf-8").split("$") if s.startswith("XO")}
    with PARENT_CSV.open(encoding="utf-8") as f:
        audit = list(csv.DictReader(f))

    def elat(reg):
        ra, dec, e = (math.radians(float(x)) for x in (mast[reg]["RightAscension"], mast[reg]["Declination"], 23.439))
        return math.degrees(math.asin(math.sin(dec) * math.cos(e) - math.cos(dec) * math.sin(e) * math.sin(ra)))

    disputed = [r["region"] for r in audit if abs(float(r["catalogue_minus_decimal_clock_seconds"] or 0)) > 600
                and r["region"] not in ("XO864", "XO217")]
    ok = [r for r in audit if r["catalogue_minus_decimal_clock_seconds"] and abs(float(r["catalogue_minus_decimal_clock_seconds"])) <= 60
          and r["status"] == "catalogue comparison" and abs(elat(r["region"])) < 8]
    pool = [r["region"] for r in ok if r["catalogue_minus_archive_days"] == "1"]
    random.Random(20261229).shuffle(pool)
    controls = [r for r in pool if r in listed][:5]
    done = set(disputed + controls)
    more = {d: [r["region"] for r in ok if r["catalogue_minus_archive_days"] == d and r["region"] in listed and r["region"] not in done]
            for d in ("1", "0")}
    rng = random.Random(20261230)
    rng.shuffle(more["1"])
    rng.shuffle(more["0"])
    chosen = disputed + controls + more["1"][:10] + more["0"][:5]
    by = {r["region"]: r for r in audit}
    plates = {p["region"]: p for p in read("plates.csv")}
    assert chosen == list(plates), "plate selection changed"
    for reg in chosen:
        r = by[reg]
        day = r["original_blue_log_date_ut"] or r["palomar_catalogue_start_ut"][:10]
        assert plates[reg]["catalogue_start_ut"] == day + r["palomar_catalogue_start_ut"][10:19]
        if reg in disputed:
            assert plates[reg]["second_start_ut"] == day + r["decimal_clock_same_date"][10:19]
        assert float(plates[reg]["exposure_min"]) == float(log[r["palomar_mlp"]][17] or 12)
    print(f"selection reproduced: {len(disputed)} disputed, {len(chosen) - len(disputed)} agreeing")

    site = EarthLocation.from_geodetic(-116.864, 33.356, 1700)

    def ha_offset(stamps, ls):
        lst = Time(stamps).sidereal_time("mean", site).hour * 60
        out = []
        for x, l in zip(lst, ls):
            h, m, s = map(float, l[20].split())
            a, b = map(int, l[14].split(":"))
            oha = (-1 if l[15] == "E" else 1) * (a * 60 + b)
            out.append(((x - (h * 60 + m + s / 60) - oha) + 720) % 1440 - 720)
        return out

    rows = [(r["palomar_catalogue_start_ut"], log[r["palomar_mlp"]]) for r in audit
            if r["palomar_mlp"] in log and log[r["palomar_mlp"]][14] and r["palomar_catalogue_start_ut"]]
    offs = ha_offset([s for s, _ in rows], [l for _, l in rows])
    mid = statistics.median(offs)
    print(f"hour angle matches the VI/25 start within 5 min on {sum(abs(o - mid) <= 5 for o in offs)}/{len(offs)} plates")
    ls = [log[by[g]["palomar_mlp"]] for g in disputed]
    own = ha_offset([by[g]["decimal_clock_same_date"][:19] for g in disputed], ls)
    cat = ha_offset([plates[g]["catalogue_start_ut"] for g in disputed], ls)
    arc = ha_offset([plates[g]["second_start_ut"] for g in disputed], ls)
    print("hour-angle offsets in minutes: archive on its own date | catalogue | archive, both on the corrected date")
    for g, a, b, c in zip(disputed, own, cat, arc):
        print(f"  {g} {by[g]['plate_label']:6} {a:+7.1f} {b:+7.1f} {c:+7.1f}")


def horizons(num, times):
    jd = [(t - datetime(2000, 1, 1, 12)).total_seconds() / 86400 + 2451545.0 for t in times]
    q = dict(format="text", COMMAND=f"'{num};'", OBJ_DATA="'NO'", EPHEM_TYPE="'OBSERVER'", CENTER="'675@399'",
             TLIST=" ".join(f"'{j:.6f}'" for j in jd), QUANTITIES="'1'", ANG_FORMAT="'DEG'", EXTRA_PREC="'YES'", CSV_FORMAT="'YES'")
    txt = fetch("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q), expect=None).decode()
    if "$$SOE" not in txt:
        time.sleep(5)
        txt = fetch("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q)).decode()
    rows = [r.split(",") for r in txt.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]
    pos = {datetime.strptime(r[0].strip().split(".")[0], "%Y-%b-%d %H:%M:%S"): (float(r[3]), float(r[4])) for r in rows}
    return [min(pos.items(), key=lambda kv: abs((kv[0] - t).total_seconds()))[1] for t in times]


def remeasure(reg, plates, meas):
    import warnings
    import numpy as np
    import sep
    from astropy.io import fits
    from astropy.wcs import WCS
    warnings.filterwarnings("ignore")
    p = next(x for x in plates if x["region"] == reg)
    starts = {"catalogue": p["catalogue_start_ut"], p["second_candidate"]: p["second_start_ut"]}
    for m in (x for x in meas if x["region"] == reg and x["scored"] == "1"):
        mid = datetime.fromisoformat(starts[m["candidate"]]) + timedelta(minutes=float(p["exposure_min"]) / 2)
        ra, dec = horizons(m["asteroid"], [mid - timedelta(minutes=5), mid, mid + timedelta(minutes=5)])[1]
        h = fits.open(io.BytesIO(fetch(f"https://archive.stsci.edu/cgi-bin/dss_search?v=poss1_blue&r={ra}&d={dec}"
                                       "&e=J2000&h=8&w=8&f=fits&c=none&fov=NONE&v3=", expect=b"SIMPLE")))[0]
        assert h.header["REGION"].strip() == reg
        d = np.ascontiguousarray(h.data.astype("f4"))
        bg = sep.Background(d, bw=64, bh=64)
        src = sep.extract(d - bg.back(), 5.0, err=max(bg.globalrms, 1e-3), minarea=4)
        w, sc, V = WCS(h.header), abs(h.header["CD1_1"]) * 3600, float(m["V"])
        q = ("SELECT ra,dec,pmra,pmdec,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),"
             f"CIRCLE('ICRS',{ra},{dec},0.12)) AND phot_g_mean_mag<20")
        txt = fetch("https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
            dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q)), expect=b"ra,").decode()
        g = np.array([[float(r[k]) if r[k] else 0.0 for k in ("ra", "dec", "pmra", "pmdec", "phot_g_mean_mag")]
                      for r in csv.DictReader(io.StringIO(txt))])
        dt = mid.year + mid.timetuple().tm_yday / 365.25 - 2016.0
        gdec = g[:, 1] + g[:, 3] * dt / 3.6e6
        gra = g[:, 0] + g[:, 2] * dt / 3.6e6 / np.cos(np.radians(gdec))
        x, y = w.all_world2pix(ra, dec, 0)
        sepv = np.hypot(src["x"] - x, src["y"] - y) * sc
        i = int(np.argmin(sepv))
        sra, sdec = w.all_pix2world(src["x"][i], src["y"][i], 0)
        gs = np.hypot((gra - sra) * np.cos(np.radians(sdec)), gdec - sdec) * 3600
        blend = bool(((gs < 4) & (g[:, 4] < V + 1.5)).any())
        hit = int(sepv[i] <= RADIUS[m["search"]] and not blend)
        print(f"{reg} {m['asteroid']} {m['candidate']:11} sep {sepv[i]:6.2f} arcsec hit {hit} (table {m['hit']}, {m['sep_arcsec']})", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--select", action="store_true")
    ap.add_argument("--remeasure", metavar="REGION")
    a = ap.parse_args()
    plates, meas = read("plates.csv"), read("asteroid_measurements.csv")
    if a.select:
        select()
    elif a.remeasure:
        remeasure(a.remeasure, plates, meas)
    else:
        summary(plates, meas)


if __name__ == "__main__":
    main()
