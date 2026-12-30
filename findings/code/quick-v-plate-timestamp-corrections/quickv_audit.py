"""Reproduce the Palomar Quick-V timestamp audit.

  python3 quickv_audit.py                   recompute the reported numbers from the attached tables
  python3 quickv_audit.py --screen          rerun the metadata screen and plate selection on the STScI plate list
  python3 quickv_audit.py --remeasure N483  fetch Horizons positions, DSS cutouts and Gaia stars again and rescore one plate

--remeasure needs numpy, astropy and sep.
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
MAST = "https://outerspace.stsci.edu/download/attachments/176435492/SurveyPlateListLatest.csv"
AVAILABLE = "https://gsss.stsci.edu/SkySurveys/DSS/DSS/DSSListFiles/palqv.v30.lis"
SUSPECT = ("wrong month", "swapped timestamps", "wrong hour", "out of sequence", "placeholder")


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch(url, timeout=120, tries=6, expect=None):
    last = b""
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "quickv-timestamp-audit"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                last = r.read()
            if expect is None or expect in last[:4000]:
                return last
        except OSError:
            pass
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"no usable response from {url[:80]}: {last[:80]!r}")


def summary():
    plates, meas, corr = read("tested_plates.csv"), read("asteroid_measurements.csv"), read("corrections.csv")
    scored = [m for m in meas if m["scored"] == "1"]
    tally = defaultdict(lambda: [0, 0])
    for m in scored:
        key = (m["region"], m["candidate"])
        tally[key][0] += m["hit"] == "1"
        tally[key][1] += 1

    def total(pred):
        sel = [m for m in scored if m["test"] == "main" and pred(m)]
        return sum(m["hit"] == "1" for m in sel), len(sel)

    by = {p["region"]: p for p in plates}
    for p in plates:
        reg = p["region"]
        (ha, na), (hb, nb) = tally[(reg, p["candidate_a"])], tally[(reg, p["candidate_b"])]
        assert [ha, na, hb, nb] == [int(p[k]) for k in ("hits_a", "tested_a", "hits_b", "tested_b")]
        win = p["candidate_a"] if (ha and not hb) or ha - hb >= 2 else p["candidate_b"] if (hb and not ha) or hb - ha >= 2 else ""
        best = max(tally[(reg, f"night{d:+d}")][0] for d in (-3, -2, -1, 1, 2, 3)) if win else None
        res = "unresolved" if not win else "confirmed" if tally[(reg, win)][0] >= 2 and tally[(reg, win)][0] > best else "provisional"
        assert (win, res) == (p["supported"], p["result"]), reg
        print(f"{reg} {p['plate']:6} {p['group']:19} {p['candidate_a']} {ha}/{na}  {p['candidate_b']} {hb}/{nb}  -> {win or '-':9} {res}")

    confirmed = {c["region"] for c in corr if c["status"] == "confirmed"}
    print(f"corrections: {len(confirmed)} confirmed, {len(corr) - len(confirmed)} provisional")
    print("confirmed plates, corrected time: %d/%d" % total(lambda m: m["region"] in confirmed and m["candidate"] == "corrected"))
    print("all suspects, alternative time: %d/%d" % total(lambda m: by[m["region"]]["group"] in SUSPECT and m["candidate"] != "corrected"))
    print("controls, recorded time: %d/%d" % total(lambda m: by[m["region"]]["group"] == "control" and m["candidate"] == "recorded"))
    print("controls, next day: %d/%d" % total(lambda m: by[m["region"]]["group"] == "control" and m["candidate"] == "next_day"))
    for reg in ("N558", "N269", "N466", "N240"):
        print(f"{reg} recorded time: %d/%d" % tuple(tally[(reg, "recorded")]))
    other = [m for m in scored if m["test"] == "other_night"]
    print(f"neighbouring nights: {sum(m['hit'] == '1' for m in other)}/{len(other)}")
    uniq = {(m["region"], m["asteroid"], m["ra"]): m for m in scored}
    print(f"shifted positions: {sum(int(m['null_hits']) for m in uniq.values())}/{4 * len(uniq)}")
    hits = [m for m in scored if m["test"] == "main" and m["hit"] == "1"]
    off = [float(m["offset_min"]) for m in hits]
    print(f"{len(hits)} hits: median separation {statistics.median(float(m['sep_arcsec']) for m in hits):.2f} arcsec, "
          f"offset median {statistics.median(off):+.2f} min, sd {statistics.stdev(off):.2f} min")
    med = [float(c["median_offset_min"]) for c in corr if c["status"] == "confirmed"]
    print(f"confirmed plate offsets {min(med):+.2f} to {max(med):+.2f} min")
    good = lambda m: m["candidate"] == "corrected" or (m["candidate"] == "recorded" and by[m["region"]]["group"] in ("control", "suspect label"))
    for lo, hi in ((0, 17.5), (17.5, 18), (18, 19)):
        print(f"recovery V {lo}-{hi}: %d/%d" % total(lambda m: good(m) and lo <= float(m["V"]) < hi))
    stats = defaultdict(int)
    for r in read("all_plates.csv"):
        stats[r["status"]] += 1
    for k, v in stats.items():
        print(f"  {v:3} {k}")
    for row in read("hits_by_plate.csv"):
        p = next(x for x in plates if x["plate"] == row["plate"])
        assert (row["corrected"], row["other"]) == (p["hits_a"], p["hits_b"])
    explore = read("n558_n269_search.csv")
    print(f"exploratory N558/N269 search: {sum(1 for e in explore if e['asteroid'])} asteroids, "
          f"{sum(int(e['sources_on_track'] or 0) for e in explore)} sources on track")


def screen():
    rows = [r for r in csv.DictReader(io.StringIO(fetch(MAST).decode("utf-8"))) if r["Survey"] == "Pal-QV"]
    T = lambda r: datetime.fromisoformat(r["UTobservation"][:16])
    num = lambda r: int(r["plateLabel"][2:])
    valid = sorted((r for r in rows if T(r).year > 1960), key=num)
    print(f"{len(rows)} Pal-QV plates")
    print("placeholders:", ", ".join(f"{r['Region']} ({r['plateLabel']})" for r in rows if T(r).year < 1960))
    for a, r, b in zip(valid, valid[1:], valid[2:]):
        if T(a) < T(b) and T(b) - T(a) < timedelta(hours=12) and not T(a) < T(r) < T(b):
            print(f"out of sequence: {r['Region']} {r['plateLabel']} {T(r)} between {a['plateLabel']} {T(a)} and {b['plateLabel']} {T(b)}")
    for r in valid:
        t = T(r)
        if abs(t.year + (t.timetuple().tm_yday - 1) / 365.25 - float(r["Epoch"])) > 3 / 365.25:
            print(f"epoch mismatch: {r['Region']} {r['plateLabel']} {t} vs {r['Epoch']}")
    night = defaultdict(list)
    for r in valid:
        h = float(r["hourangle"])
        night[T(r).date()].append((T(r), num(r), r["Region"], h - 24 if h >= 12 else h))
    for d, l in sorted(night.items()):
        l.sort()
        if len(l) < 3:
            continue
        mid = sorted(x[3] for x in l)[len(l) // 2]
        for x in l:
            if abs(x[3] - mid) > 1.5:
                print(f"hour-angle outlier: {d} {x[2]} ST{x[1]} {x[3]:+.2f} h vs {mid:+.2f} h")
        ns = [x[1] for x in l]
        if ns != sorted(ns):
            print(f"numbering out of order: {d} {ns}")

    plates = read("tested_plates.csv")
    mast = {r["Region"]: r for r in rows}
    listed = {s.split()[0] for s in fetch(AVAILABLE).decode("utf-8").replace("\n", "").split("$") if s.startswith("N")}

    def elat(reg):
        ra, dec, e = (math.radians(float(x)) for x in (mast[reg]["RightAscension"], mast[reg]["Declination"], 23.439))
        return math.degrees(math.asin(math.sin(dec) * math.cos(e) - math.cos(dec) * math.sin(e) * math.sin(ra)))

    taken = {p["region"] for p in plates if p["group"] != "control"} | {"N573"}
    pool = sorted(r for r in mast if r in listed and r not in taken and T(mast[r]).year > 1960 and abs(elat(r)) < 10)
    random.Random(20261231).shuffle(pool)
    assert pool[:6] == [p["region"] for p in plates if p["group"] == "control"], "control selection changed"
    labels = {r["plateLabel"]: r for r in rows}
    for p in plates:
        r = labels[p["plate"]]
        assert r["plateID"] == p["plate_id"]
        for k in "ab":
            if p[f"candidate_{k}"] == "recorded":
                assert p[f"time_{k}_ut"] == r["UTobservation"][:16], p["region"]
    print("control selection and recorded times reproduced")


def horizons(num_, times):
    jd = [(t - datetime(2000, 1, 1, 12)).total_seconds() / 86400 + 2451545.0 for t in times]
    q = dict(format="text", COMMAND=f"'{num_};'", OBJ_DATA="'NO'", EPHEM_TYPE="'OBSERVER'", CENTER="'675@399'",
             TLIST=" ".join(f"'{j:.6f}'" for j in jd), QUANTITIES="'1'", ANG_FORMAT="'DEG'", EXTRA_PREC="'YES'", CSV_FORMAT="'YES'")
    url = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q)
    for i in range(6):
        txt = fetch(url).decode()
        if "$$SOE" in txt:
            break
        time.sleep(3 * (i + 1))
    rows = [r.split(",") for r in txt.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]
    pos = {datetime.strptime(r[0].strip().split(".")[0], "%Y-%b-%d %H:%M:%S"): (float(r[3]), float(r[4])) for r in rows}
    return [min(pos.items(), key=lambda kv: abs((kv[0] - t).total_seconds()))[1] for t in times]


def gaia(ra, dec):
    q = ("SELECT ra,dec,pmra,pmdec,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),"
         f"CIRCLE('ICRS',{ra},{dec},0.12)) AND phot_g_mean_mag<20")
    try:
        txt = fetch("https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
            dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q)), tries=3, expect=b"ra,").decode()
        return [[float(v) if v else 0.0 for v in r] for r in list(csv.reader(io.StringIO(txt)))[1:]]
    except RuntimeError:
        txt = fetch(f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c={ra}{dec:+}&-c.rd=0.12"
                    "&-out=RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag&Gmag=%3C20&-out.max=unlimited").decode()
        lines = [ln for ln in txt.splitlines() if ln.strip() and not ln.startswith("#")]
        return [[float(v) if v.strip() else 0.0 for v in ln.split("\t")] for ln in lines[3:]]


def remeasure(reg):
    import warnings
    import numpy as np
    import sep
    from astropy.io import fits
    from astropy.wcs import WCS
    warnings.filterwarnings("ignore")
    for m in (x for x in read("asteroid_measurements.csv") if x["region"] == reg and x["test"] == "main" and x["scored"] == "1"):
        t = datetime.fromisoformat(m["time_ut"])
        pos = horizons(m["asteroid"], [t - timedelta(minutes=10), t, t + timedelta(minutes=10)])
        ra, dec = pos[1]
        h = fits.open(io.BytesIO(fetch(f"https://archive.stsci.edu/cgi-bin/dss_search?v=quickv&r={ra}&d={dec}"
                                       "&e=J2000&h=8&w=8&f=fits&c=none&fov=NONE&v3=", expect=b"SIMPLE")))[0]
        assert h.header["REGION"].strip() == reg
        d = np.ascontiguousarray(h.data.astype("f4"))
        bg = sep.Background(d, bw=32, bh=32)
        src = sep.extract(d - bg.back(), 5.0, err=max(bg.globalrms, 1e-3), minarea=4)
        xy, w, sc, V = np.c_[src["x"], src["y"]], WCS(h.header), abs(h.header["CD1_1"]) * 3600, float(m["V"])
        g = np.array(gaia(ra, dec)).reshape(-1, 5)
        dt = t.year + t.timetuple().tm_yday / 365.25 - 2016.0
        gdec = g[:, 1] + g[:, 3] * dt / 3.6e6
        gra = g[:, 0] + g[:, 2] * dt / 3.6e6 / np.cos(np.radians(gdec))
        gx, gy = w.all_world2pix(gra, gdec, 0)
        sel = (g[:, 4] > 14) & (g[:, 4] < 18) & (gx > 5) & (gy > 5) & (gx < d.shape[1] - 5) & (gy < d.shape[0] - 5)
        offs = []
        for x, y in zip(gx[sel], gy[sel]):
            dd = xy - [x, y]
            r = np.hypot(*dd.T)
            j = int(np.argmin(r))
            if r[j] * sc < 5:
                offs.append(dd[j])
        off = np.median(offs, axis=0) if len(offs) >= 5 else np.zeros(2)
        px = lambda p: np.array(w.all_world2pix(*p, 0), float)
        v = (px(pos[2]) - px(pos[0])) / 20
        sp = float(np.hypot(*v)) or 1e-9
        rel = xy - (px(pos[1]) + off)
        dist = np.hypot(*rel.T) * sc
        al = rel @ v / sp ** 2
        cr = (rel[:, 1] * v[0] - rel[:, 0] * v[1]) / sp * sc
        score = np.maximum(np.abs(cr) / 2.0, np.abs(al) / 10.0) if m["loose"] == "1" else dist / 3.0
        i = int(np.argmin(score))
        sra, sdec = w.all_pix2world(*(xy[i] - off), 0)
        gs = np.hypot((gra - sra) * np.cos(np.radians(sdec)), gdec - sdec) * 3600
        blend = bool(((gs < 4) & (g[:, 4] < V + 1.5)).any())
        hit = int(score[i] <= 1 and not blend)
        print(f"{reg} {m['candidate']:10} {m['asteroid']:7} sep {dist[i]:7.2f} arcsec hit {hit} (table {m['hit']}, {m['sep_arcsec']})", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--screen", action="store_true")
    ap.add_argument("--remeasure", metavar="REGION")
    a = ap.parse_args()
    if a.screen:
        screen()
    elif a.remeasure:
        remeasure(a.remeasure)
    else:
        summary()


if __name__ == "__main__":
    main()
