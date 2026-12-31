"""Recompute the numbers of this page from the attached tables and compare the page with them word by word.
usage: verify.py <attachments> <page.md>        Python standard library only, about half a minute
Recomputed: distance ranges of the eight objects in detections.csv (all detections, each one left out, and E1 and E2 without the last epoch), with the same grid as code/freedist.py; the acceptance rule for all 16 objects; the share of planted
objects accepted; false links; asteroids; areas; the F213 test; the January places (a simpler path than the one used, so only to within the stated errors).
Taken over: the chi-square of the linker (rule_chi2), the objects of others in objects.csv, the number of covering exposures, the blind review, the comparison with published objects and with the Minor Planet Center file, the shares accepted in
area B and its smaller part, the S/N expected in F213, the missed objects and their reasons. All fixed words stand in template.md."""
import csv, math, re, sys
from pathlib import Path
from statistics import median
A, P = Path(sys.argv[1]), Path(sys.argv[2]); rd = lambda f: list(csv.DictReader(open(A / f, encoding="utf8"))); F = float; bad = 0
def ok(c, what):
    global bad
    bad += not c; print("PASS" if c else "FAIL", what)
# ---- distance with free motion: constant pull of the Sun, bound paths only (code/freedist.py)
ARC, GM, RA0, DE0, MJD0, UT = 206264.80624709636, 0.01720209895**2, math.radians(35.65), math.radians(-4.85), 61397.0, 69.184 / 86400
EA = (-math.sin(RA0), math.cos(RA0), 0.0); ED = (-math.sin(DE0) * math.cos(RA0), -math.sin(DE0) * math.sin(RA0), math.cos(DE0)); LOS = (math.cos(DE0) * math.cos(RA0), math.cos(DE0) * math.sin(RA0), math.sin(DE0)); dot = lambda a, b: sum(x * y for x, y in zip(a, b))
GRID = [math.exp(math.log(.5) + i * (math.log(300) - math.log(.5)) / 1599) for i in range(1600)]; VR = [-.9 + .075 * i for i in range(25)]; RO = [[F(v) for v in r.values()] for r in rd("roman_xyz.csv")]
def roman(t):
    """Roman's place from the Sun; polynomial through the 6 nearest hourly rows, or the row itself (January)"""
    q = t + UT + MJD0 + 2400000.5; k = min(range(len(RO)), key=lambda i: abs(RO[i][0] - q))
    if abs(RO[k][0] - q) < 1e-6: return RO[k][1:]
    k = max(0, min(k - 3, 153)); R = RO[k:k + 6]; out = [0.0] * 3
    for a in R:
        w = 1.0
        for b in R:
            if b is not a: w *= (q - b[0]) / (a[0] - b[0])
        out = [o + w * v for o, v in zip(out, a[1:])]
    return out
def tan(ra, de): a, d = math.radians(ra), math.radians(de); e = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)); w = dot(e, LOS); return dot(e, EA) / w, dot(e, ED) / w
class Track:
    def __init__(s, rows):
        s.n = len(rows); s.tr = sum(r["t"] for r in rows) / s.n; s.O = roman(s.tr); s.X = [r["x"] for r in rows]; s.Y = [r["y"] for r in rows]; s.dt = [r["t"] - s.tr for r in rows]; s.w = [1 / r["s"]**2 for r in rows]
        pp = [[o - v for o, v in zip(s.O, roman(r["t"]))] for r in rows]; s.p = [(dot(p, EA), dot(p, ED), dot(p, LOS)) for p in pp]; mx, my = sum(s.X) / s.n, sum(s.Y) / s.n; s.r0 = [l + mx * a + my * b for l, a, b in zip(LOS, EA, ED)]; s.c = {}
    def solve(s, D):
        """lowest chi-square at distance D, with the path that gives it"""
        r = [o + D * u for o, u in zip(s.O, s.r0)]; R = math.sqrt(dot(r, r)); g = [-GM / R**3 * v for v in r]; ve = math.sqrt(2 * GM / R); ax, ay, az = dot(g, EA), dot(g, ED), dot(g, LOS); best = (1e99,)
        for fr in VR:
            S = St = Stt = Bx = Bxt = By = Byt = 0.0; q = []
            for x, y, t, w, (px, py, pz) in zip(s.X, s.Y, s.dt, s.w, s.p):
                h = .5 * t * t; z = D + h * az + pz + fr * ve * t; bx = x * z - h * ax - px; by = y * z - h * ay - py; w *= (D / z)**2; q.append((t, w, bx, by)); S += w; St += w * t; Stt += w * t * t; Bx += w * bx; Bxt += w * bx * t; By += w * by; Byt += w * by * t
            d = S * Stt - St * St; vx = (S * Bxt - St * Bx) / d; vy = (S * Byt - St * By) / d; vt = ve * math.sqrt(1 - fr * fr); v = math.hypot(vx, vy)
            if v > vt: vx *= vt / v; vy *= vt / v
            x0 = (Bx - vx * St) / S; y0 = (By - vy * St) / S; c = sum(w * ((bx - x0 - vx * t)**2 + (by - y0 - vy * t)**2) for t, w, bx, by in q) * (ARC / D)**2
            if c < best[0]: best = (c, x0, y0, vx, vy, fr * ve, ax, ay, az, D)
        return best
    def chi(s, i):
        if i not in s.c: s.c[i] = s.solve(GRID[i])
        return s.c[i][0]
    def range(s):
        """distances with chi-square within 9 of the lowest (more if the fit is worse than 1 per degree of freedom); walked on the full grid, and every 16th step of it checked for other minima"""
        m = min(range(0, 1600, 16), key=s.chi); m = min(range(max(0, m - 16), min(1600, m + 17)), key=s.chi); lim = s.chi(m) + 9 * max(1, s.chi(m) / max(2 * s.n - 6, 1)); a = b = m
        while a > 0 and s.chi(a - 1) <= lim: a -= 1
        while b < 1599 and s.chi(b + 1) <= lim: b += 1
        out = [i for i in range(0, 1600, 16) if (i < a or i > b) and s.chi(i) <= lim]; s.m = m; return min([a] + out), m, max([b] + out)
    def at(s, t):
        """place at time t on the best path, tangent plane in arcsec"""
        c, x0, y0, vx, vy, vz, ax, ay, az, D = s.c[s.m]; d = t - s.tr; h = .5 * d * d; o = [a - b for a, b in zip(s.O, roman(t))]; z = D + h * az + dot(o, LOS) + vz * d; return (x0 + vx * d + h * ax + dot(o, EA)) / z * ARC, (y0 + vy * d + h * ay + dot(o, ED)) / z * ARC
OB = {r["object"]: r for r in rd("objects.csv")}; DE = {}; EP = lambda r: r["exposure"][8:11] + r["exposure"][-4:]
for r in rd("detections.csv"): r["x"], r["y"] = tan(F(r["ra_deg"]), F(r["dec_deg"])); r["t"] = F(r["mjd_utc_mid"]) - MJD0; r["s"] = F(r["err_mas"]) / 1000 / ARC; r["s"] *= ARC; DE.setdefault(r["object"], []).append(r)
TR, LOW, DROP = {}, {}, {}; r2 = lambda i: round(GRID[i], 2)
for k, q in DE.items():
    o = OB[k]; T = TR[k] = Track(q); a, m, b = T.range(); LOW[k] = min(r2(Track(q[:i] + q[i + 1:]).range()[0]) for i in range(len(q)))
    ok((r2(a), r2(m), r2(b), LOW[k]) == tuple(F(o[c]) for c in ("dist_lo_au", "dist_best_au", "dist_hi_au", "dist_lo_any_one_left_out_au")) and abs(T.chi(m) - F(o["free_chi2"])) < .051, f"{k}: {r2(a)}-{r2(b)} au, best {r2(m)}, chi2 {T.chi(m):.1f}; with any one detection left out above {LOW[k]}")
    t = [r["t"] for r in q]; e = {EP(r) for r in q}; ok(len(q) == int(o["n_det"]) and len(e) == int(o["n_epochs"]) and abs(max(t) - min(t) - F(o["arc_days"])) < .0006 and abs(median(F(r["mag_ab"]) for r in q) - F(o["mag_ab"])) < .006 and all(r["warning_flag"] == "0" for r in q), f"{k}: detections, epochs, arc, brightness, no warning flag")
last = "063f146"
for k in ("R1400-E1", "R1400-E2"): DROP[k] = GRID[Track([r for r in DE[k] if EP(r) != last]).range()[0]]
rule = lambda o: int(o["n_det"]) >= 6 and int(o["n_epochs"]) >= 3 and (int(o["n_det"]) >= 8 or int(o["n_epochs"]) >= 4) and F(o["rule_chi2"]) / int(o["rule_dof"]) < 4.5 and F(o["dist_lo_au"]) >= 8 and F(o["dist_lo_any_one_left_out_au"]) >= 8
ok(len(OB) == 16 and all(map(rule, OB.values())), "all 16 objects meet the rule"); V = {}
# ---- checks of the search
pl = rd("planted.csv")
for n, a, b in (("p0", 22.5, 24), ("p1", 24, 25), ("p2", 25, 26), ("p3", 26, 26.5), ("p4", 26.5, 27)): z = [int(r["accepted"]) for r in pl if a <= F(r["mag_ab"]) < b]; V[n] = f"{100 * sum(z) / len(z):.0f}"
fl = rd("false_links.csv"); ok(len(fl) == 52 and all(r["accepted"] == "0" for r in fl), "no accepted object in 52 runs on broken data"); V["false_runs"] = sum(r["search"] == "without F213" for r in fl)
a_ = rd("asteroids.csv"); num = "planted_with_6_detections_in_3_epochs"
for n, w in (("old", "chosen"), ("new", "fresh")): z = [r for r in a_ if r["sets"].startswith(w)]; V[f"ast_{n}_n"] = f"{sum(int(r[num]) for r in z):,}"; V[f"ast_{n}_before"] = sum(int(r["accepted_by_old_rule"]) for r in z); V[f"ast_{n}"] = sum(int(r["accepted"]) for r in z)
zo = {}
for r in rd("zone.csv"): zo[r["area"]] = zo.get(r["area"], 0) + 1e-4 * math.cos(math.radians(F(r["dec_deg"])))
V.update(area_a=f"{zo['A']:.2f}", area_b=f"{zo['B1'] + zo['B not searched']:.2f}", area_b1=f"{zo['B1']:.2f}", area_no=f"{zo['B not searched']:.2f}")
f2 = {}
for r in rd("f213.csv"): f2.setdefault(r["object"], {}).setdefault(r["place"], []).append((lambda v: sum(v) / len(v))([F(r[f"flux{i}_njy"]) for i in (1, 2, 3) if r[f"flux{i}_njy"]]))  # empty: bad pixels in that image
def pct(v, p): v = sorted(v); h = (len(v) - 1) * p / 100; i = int(h); return v[i] + (h - i) * (v[min(i + 1, len(v) - 1)] - v[i])
for n, k in (("e1", "R1400-E1"), ("e2", "R1400-E2"), ("c", "RXL0217")): b = f2[k]["blank"]; v = f2[k]["predicted place"][0]; ok(len(b) == 400, f"{k}: 400 blank places"); V[f"f_{n}"] = f"{(v - median(b)) / ((pct(b, 84) - pct(b, 16)) / 2):.1f}"; V[f"fb_{n}"] = sum(x >= v for x in b); V[f"fm_{n}"] = f"{31.4 - 2.5 * math.log10(v):.1f}"
ok(F(V["f_e1"]) >= 4 > F(V["f_e2"]) and F(V["f_c"]) >= 4, "F213 test: E1 and the control pass, E2 does not")
# ---- January
JA = rd("january.csv")
sd = [math.sqrt(dot(r[1:], r[1:])) for r in RO[-5:]]  # the Earth is at 0.9833 au then, Roman near L2, about 0.01 au farther out; the first version of roman_xyz.csv had the Earth's own place here
ok(all(.007 < d - .9833 < .012 for d in sd), "Roman's place in January lies %.4f to %.4f au farther from the Sun than the Earth" % (min(sd) - .9833, max(sd) - .9833))
for r in JA:
    x, y = TR[r["object"]].at(F(r["mjd_utc"]) - MJD0); u, v = (ARC * c for c in tan(F(r["ra_deg"]), F(r["dec_deg"]))); p = math.radians(F(r["long_axis_deg_east_of_north"])); dx, dy = u - x, v - y; r["off"] = (dx * math.sin(p) + dy * math.cos(p), dx * math.cos(p) - dy * math.sin(p))
ok(all(abs(r["off"][0]) < 1.5 * F(r["sigma_long_arcsec"]) and abs(r["off"][1]) < .3 for r in JA), "January places agree with a second path: at most %.1f sigma along the long axis and %.2f arcsec across" % (max(abs(r["off"][0]) / F(r["sigma_long_arcsec"]) for r in JA), max(abs(r["off"][1]) for r in JA)))
# ---- values for the page
r1 = lambda k, c: f"{F(OB[k][c]):.1f}"; day = lambda t: f"{int(t - 61374)}"  # MJD 61375 = 1 December 2026
for n, k in (("e1", "R1400-E1"), ("e2", "R1400-E2"), ("s49", "R1400-S049"), ("p5", "R1400-P005"), ("p20", "R1400-P020"), ("p21", "R1400-P021"), ("p22", "R1400-P022"), ("p23", "R1400-P023")):
    o, q = OB[k], DE[k]; V.update({f"{n}_{a}": b for a, b in dict(ra=f"{F(o['ra_deg']):.4f}", de=f"{F(o['dec_deg']):.4f}", lo=r1(k, "dist_lo_au"), hi=r1(k, "dist_hi_au"), best=r1(k, "dist_best_au"), one=f"{LOW[k]:.1f}", n=o["n_det"], ep=o["n_epochs"], arc=r1(k, "arc_days"), rate=f"{F(o['rate_arcsec_h']):.2f}", mag=r1(k, "mag_ab"), chi=f"{F(o['rule_chi2']):.1f}", dof=o["rule_dof"], new=sum(r["on_an_earlier_page"] == "no" for r in q)).items()})
    V[f"{n}_days"] = sorted({int(day(F(r["mjd_utc_mid"]))) for r in q})
def move(a, b): a, b = (next(r for r in DE["R1400-E1"] if r["exposure"] == e) for e in (a, b)); return 3600 * math.hypot((F(a["ra_deg"]) - F(b["ra_deg"])) * math.cos(math.radians(F(a["dec_deg"]))), F(a["dec_deg"]) - F(b["dec_deg"]))
ok(V["e1_days"] == [25, 27] and V["e2_days"] == [24, 25, 27], f"nights: E1 {V['e1_days']}, E2 {V['e2_days']} December"); V.update(e1_drop=f"{DROP['R1400-E1']:.1f}", e2_drop=f"{DROP['R1400-E2']:.1f}", moved=f"{move('r0140001073001001026_0003_wfi18_f129', 'r0140001073001002008_0001_wfi18_f106'):.1f}", s49_new_w={1: "one"}[V["s49_new"]])
z = [int(r["accepted"]) for r in pl if 24 <= F(r["mag_ab"]) < 25 and 10 <= F(r["dist_au"]) < 15]; V["near"] = f"{100 * sum(z) / len(z):.0f}"; g = lambda k: sum(r["area"] == k for r in OB.values()); V["na"] = g("A"); ok(g("A") == 9 and sum(r["area"] == "A" and r["status"] == "new" for r in OB.values()) == 2 and g("B1") == 2, "nine objects in the main area, two of them new; two in the smaller area")
for k in ("E1", "E2"): V[f"jan_{k.lower()}"] = "\n".join("| {} | {} | {} | {} | {} x {} |".format(k, r["mjd_utc"], r["ra_deg"], r["dec_deg"], r["sigma_long_arcsec"], r["sigma_short_arcsec"]) for r in JA if r["object"].endswith(k))
want = re.sub(r"\{(\w+)\}", lambda m: str(V[m[1]]), (A / "template.md").read_text("utf8"))
if sys.argv[3:] == ["write"]: P.write_text(want, "utf8", newline="\n")
got = P.read_text("utf8").split("\n"); w = want.split("\n"); diff = [(a, b) for a, b in zip(got, w) if a != b]; ok(not diff and len(got) == len(w), f"the page agrees with the recomputed one ({len(w)} lines)")
for a, b in diff[:6]: print("   page:      ", a[:300]); print("   recomputed:", b[:300])
print("ALL PASS" if not bad else f"{bad} FAIL"); sys.exit(bool(bad))
