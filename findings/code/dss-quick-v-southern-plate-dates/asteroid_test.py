"""Is each photo's asteroid where it should be at the listed time, and nowhere else on the days around it? The rules are in RULES.md.

The objects measured on each photo come from the Guide Star Catalog 1.2 (VizieR I/254), fetched photo by photo (about 1 hour the first time)."""
import csv, os, subprocess, sys, time, urllib.parse, urllib.request
from collections import Counter, defaultdict
import numpy as np
from orbits import H, NAME, NUM, places
from plates import *

GSC = os.path.join(DATA, "gsc"); os.makedirs(GSC, exist_ok=True)
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?"           # official mirror of VizieR
log = ukst_log(); rows = [r for r in stsci() if r["Survey"] in ("Pal-QV", "SERC-J", "SERC-EJ", "SERC-QV")]
BRIGHT = (H < 12.7)                                                   # asteroids of the written test; fainter ones serve only the corrected photos


def objects(r):
    """ra, dec, magnitude, class, epoch of everything the catalogue took from this photo"""
    f = os.path.join(GSC, r["plateID"] + ".npy")
    if not os.path.exists(f):
        q = {"-source": "I/254/out", "-out.max": "unlimited", "-out": "RAJ2000,DEJ2000,Pmag,Class,Epoch", "Plate": "=" + r["plateID"], "-c": f"{r['ra']:.4f}{r['dec']:+.4f}", "-c.eq": "J2000"}
        q.update({"-c.rd": "6.2"} if abs(r["dec"]) > 78 else {"-c.bd": "8.4x8.4"})
        for k in range(5):
            try:
                with urllib.request.urlopen(VIZIER + urllib.parse.urlencode(q), timeout=300) as h: t = h.read().decode("latin-1")
                if "#Title" in t: break
            except OSError: time.sleep(5 * (k + 1))
        else: raise SystemExit("no answer for " + r["plateID"])
        out = []
        for l in t.split("\n"):
            c = l.split("\t")
            try: out.append([float(x) for x in c[:5]])
            except ValueError: continue
        np.save(f, np.array([x for x in out if len(x) == 5], dtype="f8").reshape(-1, 5))
    return np.load(f)


def site(r): return PALOMAR if r["Survey"] == "Pal-QV" else SIDING_SPRING


def exposure(r): return 20.0 if r["Survey"] == "Pal-QV" else ((log.get(r["number"]) or {}).get("exp") or 60.0)


def offsets(ra, de, r):
    """place on the photo in degrees from its centre"""
    a, d, A, D = map(np.radians, (ra, de, r["ra"], r["dec"])); c = np.sin(D) * np.sin(d) + np.cos(D) * np.cos(d) * np.cos(a - A)
    return np.degrees(np.cos(d) * np.sin(a - A) / c), np.degrees((np.cos(D) * np.sin(d) - np.sin(D) * np.cos(d) * np.cos(a - A)) / c), c


def expected(r, j, vmax, mask):
    """asteroids brighter than vmax inside the central 6.3 degrees, with their motion in arcsec per hour"""
    ra, de, v = places(j, site(r)); x, y, c = offsets(ra, de, r); i = np.where(mask & (v < vmax) & (c > 0) & (abs(x) < 3.15) & (abs(y) < 3.15))[0]
    if not len(i): return []
    a, d, _ = places(j + 1 / 24, site(r), i); cd = np.cos(np.radians(de[i])); mx, my = ((a - ra[i] + 180) % 360 - 180) * cd * 3600, (d - de[i]) * 3600
    return [dict(k=k, ra=ra[k], de=de[k], v=v[k], x=x[k], y=y[k], mx=p, my=q) for k, p, q in zip(i, mx, my)]


def hit(e, G, exp, shift=(0, 0)):
    """nearest object on the asteroid's track, or None: (minutes from the predicted time, arcsec across the track, magnitude)"""
    cd = np.cos(np.radians(e["de"])); ra, de = e["ra"] + shift[0] / cd, e["de"] + shift[1]; w = (abs(G[:, 1] - de) < .03) & (abs((G[:, 0] - ra + 180) % 360 - 180) * cd < .03); g = G[w]
    if not len(g): return None
    dx, dy, sp = ((g[:, 0] - ra + 180) % 360 - 180) * np.cos(np.radians(de)) * 3600, (g[:, 1] - de) * 3600, np.hypot(e["mx"], e["my"])
    al, ac = (dx * e["mx"] + dy * e["my"]) / sp, (dx * e["my"] - dy * e["mx"]) / sp
    ok = (abs(ac) <= 1.5) & (abs(al) <= max(3.0, sp * (exp / 2 + 5) / 60)) & (g[:, 2] >= e["v"] - 2.6) & (g[:, 2] <= e["v"] + 1.8)
    if not ok.any(): return None
    k = np.where(ok)[0][np.argmin(abs(al[ok]))]; return al[k] / sp * 60, ac[k], g[k, 2]


if __name__ == "__main__":
    test, detail, control = [], [], [0, 0]; fix = {(r["survey"], r["plate_label"]): r for r in csv.DictReader(open(os.path.join(HERE, "corrections.csv")))}
    groups = {"Quick V": [r for r in rows if r["Survey"] == "Pal-QV"], "South": [r for r in rows if r["Survey"] != "Pal-QV"]}
    for name, group in groups.items():
        found = []
        for r in group:
            j = parse(r["listed"])
            if j is None: continue
            E = {k: expected(r, j + k, 15.0, BRIGHT) for k in range(-3, 4)}
            if any(E.values()): found.append((r, E))
        found.sort(key=lambda z: z[0]["plateID"]); limit = 14.0 if name == "Quick V" else 13.5
        for q, (r, E) in enumerate(found):                            # every 8th photo was the pilot
            G = objects(r); exp = exposure(r); n = {k: sum(hit(e, G, exp) is not None for e in E[k]) for k in E}
            bright = sum(e["v"] < limit and abs(e["x"]) < 3 and abs(e["y"]) < 3 for e in E[0]); other = max(n[k] for k in n if k)
            status = "NOT IN CATALOGUE" if len(G) < 200 else "PASS" if n[0] and n[0] > other else "SUSPECT" if not n[0] and bright else "UNTESTED"
            for e in E[0]:
                if len(G) >= 200:
                    for s in ((0, .15), (0, -.15), (.15, 0), (-.15, 0)): control[0] += hit(e, G, exp, s) is not None; control[1] += 1
            test.append(dict(group=name, survey=r["Survey"], plate_id=r["plateID"], plate_label=r["plateLabel"], listed_UT=r["listed"][:16], pilot=int(q % 8 == 0), status=status, bright_expected=bright,
                             **{f"expected_{k:+d}": len(E[k]) for k in E}, **{f"hits_{k:+d}": n[k] for k in E}))
    # the asteroids themselves: at the listed time for every photo; to V = 15.6 with all orbits for photos that failed or are corrected, those at both times
    status = {(t["survey"], t["plate_label"]): t for t in test}
    for r in rows:
        c = fix.get((r["Survey"], r["plateLabel"])); times = [("listed", parse(r["listed"]))] + ([("corrected", parse(c["corrected_UT_middle"]) if "T" in c["corrected_UT_middle"] else None)] if c else [])
        t = status.get((r["Survey"], r["plateLabel"])); wide = bool(c) or bool(t and t["status"] == "SUSPECT")
        if not c and not t: continue
        G = objects(r)
        if len(G) < 200: continue
        for when, j in times:
            if j is None: continue
            for e in expected(r, j, 15.6 if wide else 15.0, H < 14.2 if wide else BRIGHT):
                h = hit(e, G, exposure(r))
                detail.append(dict(survey=r["Survey"], plate_label=r["plateLabel"], when=when, UT=cal(j), asteroid=NUM[e["k"]], name=NAME[e["k"]], V=f"{e['v']:.2f}", x_deg=f"{e['x']:.2f}", y_deg=f"{e['y']:.2f}",
                                   found=int(h is not None), minutes=f"{h[0]:+.1f}" if h else "", across_arcsec=f"{h[1]:+.2f}" if h else "", catalogue_mag=f"{h[2]:.2f}" if h else ""))
    epochs = []
    for r in rows:
        c = fix.get((r["Survey"], r["plateLabel"]))
        if c and len(G := objects(r)):
            right = c["corrected_UT_middle"]; y = int(right[:4]); j = parse(right if "T" in right else right + "T12:00"); true = y + (j - jd(dt.date(y, 1, 1))) / (366 if y % 4 == 0 else 365)
            epochs.append(dict(survey=r["Survey"], plate_label=r["plateLabel"], plate_id=r["plateID"], entries=len(G), epoch_in_GSC=f"{np.median(G[:, 4]):.3f}", true_epoch=f"{true:.3f}", difference_years=f"{np.median(G[:, 4]) - true:+.2f}"))
    for name, table in (("asteroid_test.csv", test), ("asteroid_checks.csv", detail), ("guide_star_epochs.csv", epochs)):
        with open(os.path.join(HERE, name), "w", newline="") as f:
            w = csv.DictWriter(f, table[0].keys()); w.writeheader(); w.writerows(table)
    found = {(d["survey"], d["plate_label"]) for d in detail if d["when"] == "listed" and d["found"]}; f = os.path.join(HERE, "passed.csv"); P = list(csv.DictReader(open(f, newline="")))
    for p in P:                                                       # say for each photo that passes whether an asteroid vouches for its day
        t = status.get((p["survey"], p["plate_label"]))
        p["asteroid_on_listed_day"] = "" if not t or t["status"] in ("UNTESTED", "NOT IN CATALOGUE") else "yes" if t["status"] == "PASS" else "a fainter one" if (p["survey"], p["plate_label"]) in found else "expected but not found"
    with open(f, "w", newline="") as h:
        w = csv.DictWriter(h, P[0].keys()); w.writeheader(); w.writerows(P)
    open(os.path.join(HERE, "control.txt"), "w").write(f"{control[0]} false hits in {control[1]} displaced places (0.15 degrees north, south, east and west)\n")
    for g in groups:
        t = [x for x in test if x["group"] == g and not x["pilot"]]; c = Counter(x["status"] for x in t); print(g, dict(c), f"pass share {c['PASS']}/{c['PASS'] + c['SUSPECT']}", "| hits by day", [sum(x[f"hits_{k:+d}"] for x in t) for k in range(-3, 4)], "| pilot", dict(Counter(x["status"] for x in test if x["group"] == g and x["pilot"])))
    print("control:", control)
