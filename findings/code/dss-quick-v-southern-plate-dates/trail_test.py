"""Are the asteroid trails on the images of 1990 to 2002 where the listed time puts them, or four minutes earlier? The rules are in RULES.md.

Small cutouts come from the archive's image server (archive.stsci.edu), one per photograph. Usage: trail_test.py [pilot]"""
import csv, hashlib, math, os, sys, time, urllib.parse, urllib.request
import numpy as np
from orbits import H, NAME, NUM, places
from plates import *

CUT = os.path.join(DATA, "cutouts"); os.makedirs(CUT, exist_ok=True)
SERVER = {"SERC-ER": "poss2ukstu_red", "AAO-SES": "poss2ukstu_red", "SERC-I": "poss2ukstu_ir"}
PILOT, MAIN = 6, 60                                                   # photographs per group


def candidates():
    """for each photograph the brightest asteroid of V 11.5 to 15.0 well inside it, moving at least 20 arcsec per hour"""
    log = ukst_log(); P = list(csv.DictReader(open(os.path.join(HERE, "passed.csv")))); done = {(p["survey"], p["plate_label"]) for p in P}; out = []
    if "star_time_slip" not in P[0]: raise SystemExit("run compare_lists.py first, and final_tables.py after this")
    for r in stsci():
        u = log.get(r["number"])
        if r["Survey"] not in SERVER or (r["Survey"], r["plateLabel"]) not in done or not u or u["lst"] is None or not u["exp"] or not 50 <= u["exp"] <= 100 or r["dec"] < -45: continue
        j = parse(r["listed"]); ra, de, v = places(j, SIDING_SPRING); c = np.cos(np.radians(r["dec"])); x, y = ((ra - r["ra"] + 180) % 360 - 180) * c, de - r["dec"]
        i = np.where((abs(x) < 2.2) & (abs(y) < 2.2) & (v > 11.5) & (v < 15.0) & (H < 14.2))[0]      # H < 14.2: the orbits used when the rules were written
        for k in i[np.argsort(v[i])]:
            a, d, _ = places(j + 1 / 24, SIDING_SPRING, [k]); mx, my = ((a[0] - ra[k] + 180) % 360 - 180) * 3600 * math.cos(math.radians(de[k])), (d[0] - de[k]) * 3600
            if math.hypot(mx, my) >= 20: out.append(dict(r=r, u=u, j=j, k=int(k), ra=float(ra[k]), de=float(de[k]), v=float(v[k]), mx=mx, my=my, late=star_time_slip(u))); break
    return sorted(out, key=lambda e: hashlib.sha256(e["r"]["plateID"].encode()).hexdigest())


def cutout(e):
    f = os.path.join(CUT, e["r"]["plateID"] + ".fits")
    if not os.path.exists(f):
        q = dict(v=SERVER[e["r"]["Survey"]], r=f"{e['ra']:.6f}", d=f"{e['de']:.6f}", e="J2000", h=4, w=4, f="fits"); b = b""
        for k in range(3):
            try:
                with urllib.request.urlopen("https://archive.stsci.edu/cgi-bin/dss_search?" + urllib.parse.urlencode(q), timeout=90) as h: b = h.read()
                if b.startswith(b"SIMPLE"): break
            except OSError: pass
            time.sleep(3 * (k + 1))
        if not b: raise SystemExit("no answer from the image server")
        if not b.startswith(b"SIMPLE"): return None, None
        open(f, "wb").write(b); time.sleep(0.5)
    b = open(f, "rb").read(); h = {}; i = 0
    while not b[i:i + 4] == b"END ":
        c = b[i:i + 80].decode("ascii", "replace"); i += 80
        if c[8:10] == "= ": h[c[:8].strip()] = c[10:].split(" /")[0].strip().strip("'").strip()
    o = (i + 2879) // 2880 * 2880; nx, ny = int(h["NAXIS1"]), int(h["NAXIS2"])
    return h, np.frombuffer(b[o:o + nx * ny * 2], ">i2").reshape(ny, nx).astype("f8")


def measure(e, h, A):
    """slide a straight trail of the right length and direction over the image; best place in minutes along and arcsec across, and its signal"""
    F = lambda k: float(h[k]); a0, d0 = math.radians(F("CRVAL1")), math.radians(F("CRVAL2")); a, d = math.radians(e["ra"]), math.radians(e["de"])
    c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0); X = math.degrees(math.cos(d) * math.sin(a - a0) / c); Y = math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c)
    ny, nx = A.shape; yy, xx = np.mgrid[1:ny + 1, 1:nx + 1]; dx, dy = xx - F("CRPIX1"), yy - F("CRPIX2")
    E = ((F("CD1_1") * dx + F("CD1_2") * dy) - X) * 3600; N = ((F("CD2_1") * dx + F("CD2_2") * dy) - Y) * 3600        # arcsec east and north of the predicted place
    sp = math.hypot(e["mx"], e["my"]); ux, uy = e["mx"] / sp, e["my"] / sp; al, ac = E * ux + N * uy, E * uy - N * ux; half = sp * e["u"]["exp"] / 120; rate = sp / 60
    sky = np.median(A); s = 1.4826 * np.median(abs(A - sky)); B = np.clip(A - sky, -5 * s, 12 * s); near = (abs(ac) < 12) & (abs(al) < half + 12 * rate + 8); al, ac, B = al[near], ac[near], B[near]
    def score(tm, q, w=1.7):
        z = np.exp(-(ac - q) ** 2 / (2 * w * w)) * (1 / (1 + np.exp(-(half - abs(al - tm * rate)) / 0.8))); z = z - z.mean()
        return (B * z).sum() / math.sqrt((z * z).sum())
    T, Q = np.arange(-11, 11.01, 0.5), np.arange(-3, 3.01, 0.5); S = np.array([[score(t, q) for q in Q] for t in T]); i, k = np.unravel_index(S.argmax(), S.shape)
    fine = [(score(t, q), t, q) for t in np.arange(T[i] - .5, T[i] + .51, .05) for q in np.arange(Q[k] - .5, Q[k] + .51, .1)]; g, t, q = max(fine)
    return t, q, g / s


if __name__ == "__main__":
    pilot = sys.argv[1:] == ["pilot"]; C = candidates(); out = []
    for late in (True, False):
        group = [e for e in C if e["late"] == late]; print("late" if late else "on time", "candidates:", len(group), flush=True); n = 0
        for e in group[:PILOT] if pilot else group[PILOT:]:
            if n >= (PILOT if pilot else MAIN): break
            h, A = cutout(e); served = h.get("PLATEID") == e["r"]["plateID"] if h else False
            if not served: continue
            t, q, g = measure(e, h, A); n += 1; m = log_middle(e["u"])
            out.append(dict(survey=e["r"]["Survey"], plate_id=e["r"]["plateID"], plate_label=e["r"]["plateLabel"], star_time_slip="yes" if late else "no", listed_UT=e["r"]["listed"][:16], log_middle_UT=cal(m), exposure_min=e["u"]["exp"], asteroid=NUM[e["k"]], name=NAME[e["k"]],
                            V=f"{e['v']:.1f}", arcsec_per_hour=f"{math.hypot(e['mx'], e['my']):.0f}", trail_minus_listed_min=f"{t:+.2f}", trail_minus_log_min=f"{t + (e['j'] - m) * 1440:+.2f}", across_arcsec=f"{q:+.1f}", signal=f"{g:.0f}"))
            if pilot: print(list(out[-1].values()), flush=True)
    name = os.path.join(DATA, "trail_pilot.csv") if pilot else os.path.join(HERE, "trail_test.csv")
    with open(name, "w", newline="") as f: w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
    for late in ("yes", "no"):
        x = [o for o in out if o["star_time_slip"] == late]; a, b = (np.array([float(o[k]) for o in x]) for k in ("trail_minus_listed_min", "trail_minus_log_min"))
        print(f"slip {late}: {len(x)} photographs; trail minus listed time {np.median(a):+.2f} min, trail minus log {np.median(b):+.2f} min; scatter {1.4826 * np.median(abs(b - np.median(b))):.1f} min")
