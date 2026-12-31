"""Recompute the page's numbers from the attached tables. usage: verify.py <attachments> <entry.md>   (Python standard library, a few seconds)
Computed here from the tables: false-match rates and verdicts, the counts, all orbit fits (own code: straight path plus the Sun's pull, light time, Roman's place), ranges with any one pass left out, perihelion limits, the poor fits, S049, the
comparison for S059. The numbers go into the page's template, and the page must then agree with it line by line, front matter and body apart.
Taken over from other_numbers.json, not recomputed: false places per brightness bin, neighbours of the missed places, motion during an exposure, distances of known objects, published distances of others, the JPL and SkyBoT comparison, the catalogues already on disk, the search circle of P007, the distance of 2025 VG39 from another orbit, the share of faint sources lost beside brighter ones (after4.py).
Typed into the template from other pages: 98.5 au (97-101), 33 of 34, 5 arcsec from a very bright star, the image test's results, S059 reported to the Minor Planet Center, the paragraph on orbits since then. The two commit hashes are not checked."""
import csv, json, math, random, re, sys
from operator import mul
from pathlib import Path
from statistics import median
A, page = Path(sys.argv[1]), Path(sys.argv[2]).read_text("utf8"); rd = lambda f: list(csv.DictReader(open(A / f, encoding="utf8"))); J = json.loads((A / "other_numbers.json").read_text("utf8")); PR = json.loads((A / "prior.json").read_text("utf8")); F = float; bad = 0
def ok(c, what):
    global bad
    bad += not c; print("PASS" if c else "FAIL", what)
OB = {r["id"]: r for r in rd("objects.csv")}; PO, EX = {}, {}
for r in rd("positions.csv"): PO.setdefault(r["id"], []).append(r)
for r in rd("exposures.csv"): EX.setdefault(r["id"], []).append(r)
SH = rd("shifted.csv"); RO = [[F(v) for v in r.values()] for r in rd("roman.csv")]; SUN = J["sun_bary_au_mjd61400"]; T0, LT, AS, UT = 61400.0, 173.144632674, 206264.80624709636, 69.184 / 86400; GM = 0.01720209895**2 * (1 + 1 / 1047.3486 + 1 / 3497.898 + 1 / 22902.98 + 1 / 19412.24)
# ---- orbit fit
def roman(utc):
    t = utc + UT; i = min(int((t - RO[0][0]) / 0.125), len(RO) - 2); a, b = RO[i], RO[i + 1]; h = b[0] - a[0]; s = (t - a[0]) / h; return [(2 * s**3 - 3 * s**2 + 1) * a[k] + (s**3 - 2 * s**2 + s) * h * a[k + 3] + (3 * s**2 - 2 * s**3) * b[k] + (s**3 - s**2) * h * b[k + 3] for k in (1, 2, 3)]
def frame(ra, de): a, d = math.radians(ra), math.radians(de); return ((-math.sin(a), math.cos(a), 0.0), (-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d)), (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)))
dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def tan(ra, de, B): e = frame(ra, de)[2]; w = dot(e, B[2]); return dot(e, B[0]) / w * AS, dot(e, B[1]) / w * AS
def path(p, obs):
    """offsets (arcsec) in the frame of the object; obs: time and Roman's place in that frame; p as in orbit.py"""
    g = p[2]; x, v = (p[0] / g, p[1] / g, 1 / g), (p[3] / g, p[4] / g, p[5] / g); q = -GM / dot(x, x) ** 1.5 / 2; out = []
    for t, ob in obs:
        l = 0.0
        for _ in range(3): d = t - l - T0; z = [x[k] * (1 + q * d * d) + v[k] * d - ob[k] for k in (0, 1, 2)]; l = math.sqrt(dot(z, z)) / LT
        out += [z[0] / z[2] * AS, z[1] / z[2] * AS]
    return out
def solve(M, b):
    n = len(b); M = [r[:] + [v] for r, v in zip(M, b)]
    for i in range(n):
        k = max(range(i, n), key=lambda j: abs(M[j][i])); M[i], M[k] = M[k], M[i]
        for j in range(i + 1, n):
            f = M[j][i] / M[i][i]
            if f: M[j] = [a - f * c for a, c in zip(M[j], M[i])]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
STEP = (1e-6, 1e-6, 1e-5, 1e-8, 1e-8, 1e-7); SC = (1e-5, 1e-5, 1e-2, 1e-5, 1e-5, 1e-5)
class Fit:
    """weighted least squares with the weak bound-orbit prior of the run"""
    def __init__(s, rows, r0, B=None, p=None):
        s.B = B or frame(F(rows[0]["ra_deg"]), F(rows[0]["dec_deg"])); s.t = [F(r["mjd_utc_mid"]) for r in rows]; s.obs = [(t + UT, [dot(roman(t), b) for b in s.B]) for t in s.t]; s.y = [c for r in rows for c in tan(F(r["ra_deg"]), F(r["dec_deg"]), s.B)]; s.w = [1000 / F(r["err_mas"]) for r in rows for _ in (0, 1)]
        s.p = [sum(s.y[0::2]) / len(rows) / AS, sum(s.y[1::2]) / len(rows) / AS, 1 / r0, 0, 0, 0]; s.p = list(p or s.p); s.keep = [1] * len(rows); s.run(7)
    def normal(s, keep):
        w = [a * keep[i // 2] for i, a in enumerate(s.w)]; ve = 2 * GM * s.p[2] ** 3; P = [0, 0, 0, 1 / ve, 1 / ve, 4 / ve]; G = [[x * y * SC[a] for x, y in zip(s.D[a], w)] for a in range(6)]; N = [[0.0] * 6 for _ in range(6)]; y = [a * b for a, b in zip(w, s.r)]
        for a in range(6):
            for b in range(a + 1): N[a][b] = N[b][a] = sum(map(mul, G[a], G[b])) + (P[a] * SC[a] ** 2 if a == b else 0)
        return N, [sum(map(mul, G[a], y)) - P[a] * s.p[a] * SC[a] for a in range(6)]
    def look(s): m = path(s.p, s.obs); s.r = [a - b for a, b in zip(s.y, m)]; s.D = [[(a - b) / STEP[k] for a, b in zip(path([q + (STEP[k] if j == k else 0) for j, q in enumerate(s.p)], s.obs), m)] for k in range(6)]
    def run(s, n):
        for _ in range(n):
            s.look(); d = [x * c for x, c in zip(solve(*s.normal(s.keep)), SC)]
            while s.p[2] + d[2] <= 0.002: d = [x / 2 for x in d]
            s.p = [a + b for a, b in zip(s.p, d)]
            if abs(d[2]) < 1e-9: break
        s.look(); s.N = s.normal(s.keep)[0]; s.chi = [(s.r[2 * i] * s.w[2 * i]) ** 2 + (s.r[2 * i + 1] * s.w[2 * i + 1]) ** 2 for i in range(len(s.t))]; s.chi2 = sum(c * k for c, k in zip(s.chi, s.keep)); e = [0, 0, 1, 0, 0, 0]; s.sg = math.sqrt(solve(s.N, e)[2]) * SC[2]
    def bary(s, p=None): p = p or s.p; return [sum((p[0], p[1], 1.0)[k] / p[2] * s.B[k][j] for k in range(3)) for j in range(3)]
    def dist(s, p=None): x = s.bary(p); return math.dist(x, SUN)
    def range95(s): h = s.dist() - 1 / s.p[2]; return 1 / (s.p[2] + 1.96 * s.sg) + h, 1 / (s.p[2] - 1.96 * s.sg) + h
    def without(s, drop): """distance after one more step with some positions left out"""; k = [a * (i not in drop) for i, a in enumerate(s.keep)]; d = solve(*s.normal(k)); return s.dist([a + x * c for a, x, c in zip(s.p, d, SC)])
def from_roman(f, ts):
    """distance from Roman at the mean of the given times (UTC)"""
    t = sum(ts) / len(ts); d = t + UT - T0; g = f.p[2]; x, v = (f.p[0] / g, f.p[1] / g, 1 / g), (f.p[3] / g, f.p[4] / g, f.p[5] / g); q = -GM / dot(x, x) ** 1.5 / 2; ob = [dot(roman(t), b) for b in f.B]; return math.dist([x[k] * (1 + q * d * d) + v[k] * d for k in (0, 1, 2)], ob)
FT, F1, RG = {}, {}, {}; tag = lambda r: r["exposure"][8:11]; worst = [0.0] * 5
for i, r in OB.items():
    q = PO[i]; first = [x for x in q if x["part"] == "first"]; f = FT[i] = Fit(q, F(r["page_dist_best_au"])); g = F1[i] = Fit(first, F(r["page_dist_best_au"])); lo, hi = f.range95(); l = [f.dist()]
    for ps in {tag(x) for x in q}:
        d = {k for k, x in enumerate(q) if tag(x) == ps}
        if len(q) - len(d) >= 4: h = Fit([x for k, x in enumerate(q) if k not in d], f.dist(), f.B, f.p); l.append(h.dist())
    RG[i] = (lo, hi) if hi - lo >= max(l) - min(l) else (min(l), max(l)); s = F(r["sigma_au"]); worst = [max(a, b) for a, b in zip(worst, (abs(f.dist() - F(r["dist_au"])) / s, abs(f.sg / f.p[2] ** 2 / s - 1), abs(f.chi2 - F(r["chi2"])) / max(F(r["chi2"]), 5), abs(1 / g.p[2] - F(r["refit_first_dist_au"])) / F(r["refit_first_sigma_au"]), abs(max(l) - min(l) - (F(r["dist_hi_without_a_pass"]) - F(r["dist_lo_without_a_pass"]))) / s))]
ok(worst[0] < .1 and worst[1] < .03 and worst[2] < .03 and worst[3] < .1, "%d orbits refitted here agree with objects.csv (distance within %.2f sigma, error within %.1f per cent, chi2 within %.1f per cent)" % (len(FT), worst[0], 100 * worst[1], 100 * worst[2]))
# ---- verdicts
def cdf(k, n, p): return sum(math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * math.log(p) + (n - j) * math.log1p(-p)) for j in range(k + 1))
def upper(n, N):
    a, b = 1e-9, 0.5
    for _ in range(60): m = math.sqrt(a * b); a, b = (m, b) if cdf(n, N, m) > .05 else (a, m)
    return a
def atmost(k, p):
    d = [1.0]
    for q in p: d = [(d[j] if j < len(d) else 0) * (1 - q) + (d[j - 1] * q if j else 0) for j in range(len(d) + 1)]
    return sum(d[:k + 1])
def kmax(p):
    """the largest number of matches that would still be 'not confirmed'"""
    k = -1
    while k < len(p) and atmost(k + 1, p) < .01: k += 1
    return k
bin_ = lambda m: "<25" if m < 25 else "25-26" if m < 26 else ">=26"; up = {b: upper(*v) for b, v in J["false_places"].items()}; seen_rule = lambda k, n, g, b: g >= 2 and 1 - cdf(k - 1, n, up[b]) < 1e-4; ok(all(u < .03 for u in up.values()), "false-match rates below 3 per cent in every bin"); VD, EXP, FEW, HIT = {}, {}, {}, {}
for i, r in OB.items():
    e = [x for x in EX.get(i, []) if x["counts"] == "1"]; h = [x for x in e if x["match"] == "1"]; p = [F(x["chance_to_detect"]) for x in e]; EXP[i], FEW[i], HIT[i] = sum(p), atmost(len(h), p), h; VD[i] = "seen again" if h and seen_rule(len(h), len(e), len({x["group"] for x in h}), bin_(F(r["mag_ab"]))) else "not confirmed" if EXP[i] >= 3 and FEW[i] < .01 else "not testable"
ok(all(VD[i] == r["verdict"] for i, r in OB.items()), "verdicts recomputed from exposures.csv agree with objects.csv"); ok(all(len(HIT[i]) == int(r["later_matches"]) for i, r in OB.items()), "matches per object"); ok(all({x["exposure"] for x in EX.get(i, []) if x["match"] == "1"} == {x["exposure"] for x in PO[i] if x["part"] == "later"} for i in OB), "every match has a position, and every later position a match")
nsh = sum(int(x["matched"]) > 0 and seen_rule(int(x["matched"]), int(x["covering"]), int(x["groups"]), bin_(F(OB[x["id"]]["mag_ab"]))) for x in SH); ok(nsh == 0 and len(SH) == 8 * len(OB), "no shifted path is seen again"); ok(not J["bodies"]["candidate_matches"] and J["bodies"]["candidates"] == len(OB) and {q[1].strip("()") for q in J["bodies"]["known_matches"]} == {"2015 TP362", "2017 RZ137", "2025 VG39"}, "JPL and SkyBoT: no candidate matches, the three known ones do")
# ---- values
acc = [i for i in OB if OB[i]["group"] == "accepted"]; prov = [i for i in OB if i not in set(acc)]; S = [i for i in acc if VD[i] == "seen again"]; sh = lambda i: i.replace("R1400-", ""); n = lambda g, v, b=None: sum(VD[i] == v and (b is None or bin_(F(OB[i]["mag_ab"])) == b) for i in g)
def names(v): v = [sh(i) for i in v]; return v[0] if len(v) == 1 else ", ".join(v[:-1]) + " and " + v[-1]
hw = lambda i: (RG[i][1] - RG[i][0]) / 2; fw = lambda i: 1.96 * F1[i].sg / F1[i].p[2] ** 2; arc = lambda q: max(F(x["mjd_utc_mid"]) for x in q) - min(F(x["mjd_utc_mid"]) for x in q); h0, h1 = median(map(fw, S)), median(map(hw, S)); nt = [i for i in acc if VD[i] == "not testable"]; ntz = [i for i in nt if EXP[i] < .05]; GR = lambda i: len({x['group'] for x in HIT[i]}); nt1 = [i for i in nt if i not in ntz and GR(i) == 1]; nt2 = [i for i in nt if GR(i) > 1]; ok(all(len(HIT[i]) == 2 for i in nt2) and len(ntz) + len(nt1) + len(nt2) == len(nt), 'not testable: three kinds'); nu = [i for i in S if not any(x['group'][:2] in ('63', '75', '76') for x in HIT[i])]; RV = J['review']
def alone(ids, passes):
    c = k1 = k2 = 0; ch = 0.0
    for i in ids:
        e = [x for x in EX.get(i, []) if x["counts"] == "1" and x["group"][:2] in passes]; k = sum(x["match"] == "1" for x in e)
        if len(e) >= 2: c += 1; k1 += k >= 1; k2 += k >= 2; a, b = J["false_places"][bin_(F(OB[i]["mag_ab"]))]; ch += 1 - (1 - a / b) ** len(e)
    return c, k1, k2, ch
NU = alone(acc, ("63", "75", "76")); NX = alone([i for i in acc if OB[i]["looked_at_before_in_63_75_76"] == "0"], ("63", "75", "76")); N63 = alone(acc, ("63",)); NF = alone(acc, ("75", "76"))
V = dict(date=PR["date"], prior=PR["text"], code_line=PR["code_line"], acc=len(acc), prov=len(prov), all=len(OB), seen=len(S), nc=n(acc, "not confirmed"), nt=len(nt), pseen=n(prov, "seen again"), pnc=n(prov, "not confirmed"), pnt=n(prov, "not testable"), arc0=f"{median(arc([x for x in PO[i] if x['part'] == 'first']) for i in S):.1f}", arc1=f"{median(arc(PO[i]) for i in S):.1f}", hw0=f"{h0:.2f}", hw1=f"{h1:.2f}", hw0s=f"{h0:.1f}", hw1s=f"{h1:.1f}", shifted=f"{len(SH):,}",
         nc_ids=names(i for i in acc if VD[i] == "not confirmed"), pnc_ids=names(i for i in prov if VD[i] == "not confirmed"), nt_zero=len(ntz), nt_zero_ids=names(ntz), nt_one=len(nt1), nt_one_ids=names(nt1), nt_two=len(nt2), nt_two_ids=names(nt2), nu_n=len(nu), nu_lo=f"{min(arc(PO[i]) for i in nu):.1f}", nu_hi=f"{max(arc(PO[i]) for i in nu):.1f}", new_n=NU[0], new_once=NU[1], new_twice=NU[2], new_chance=f"{NU[3]:.1f}", newx_n=NX[0], newx_once=NX[1], early_acc=sum(OB[i]["looked_at_before_in_63_75_76"] == "1" for i in acc), p63_n=N63[0], p63_once=N63[1], f213_n=NF[0], f213_once=NF[1])
for k, w in (("seen", "seen again"), ("nc", "not confirmed"), ("nt", "not testable")): V.update({f"{k}_{a}": n(acc, w, b) for a, b in (("b", "<25"), ("m", "25-26"), ("f", ">=26"))})
KN = J["known_controls"]["known"]; kd = [100 * abs(k["ours"] - k["true"]) / k["true"] for k in KN.values() if "true" in k]; ok(all(k["verdict"] == "seen again" for k in KN.values()), "all known objects seen again"); V.update(kn_jpl=sum("JPL" in k.get("source", "") for k in KN.values()), kn_pub=sum("published" in k.get("source", "") for k in KN.values()), vg_pub=f"{RV['vg39']['from_sun_12_year_orbit']:.2f}", vg_us=f"{RV['vg39']['ours']:.2f}", vg_s=f"{RV['vg39']['sigma']:.2f}", kn_n=len(KN), kn_dist=len(kd), kn_pct=f"{math.ceil(max(kd) * 10) / 10:.1f}")
b = lambda i: math.sqrt(dot(*[FT[i].bary()] * 2)); sig = lambda i: FT[i].sg / FT[i].p[2] ** 2; o8, o7 = (J["others"][i] for i in ("R1400-S084", "R1400-S107")); V.update(o84_pub=o8["published"], o107_pub=o7["published"], o84=f"{b('R1400-S084'):.2f}", o84_s=f"{sig('R1400-S084'):.2f}", o107=f"{b('R1400-S107'):.2f}", o107_s=f"{sig('R1400-S107'):.2f}", o107_m=len(HIT["R1400-S107"])); ok(VD["R1400-S107"] == "not testable", "S107 is not testable")
z = [(FT[i].dist() - 1 / F1[i].p[2]) / math.sqrt((F1[i].sg / F1[i].p[2] ** 2) ** 2 - sig(i) ** 2) for i in S]; ok(max(map(abs, z)) < 3, "no distance moved by more than 3 sigma"); V["mv_rms"] = f"{math.sqrt(sum(x * x for x in z) / len(z)):.1f}"; FR = {i: from_roman(FT[i], [F(x["mjd_utc_mid"]) for x in PO[i] if x["part"] == "first"]) for i in OB}; ok(all(abs(FR[i] - F(OB[i]["dist_from_roman_au"])) < .1 * F(OB[i]["sigma_au"]) + .002 for i in OB), "distances from Roman agree with objects.csv"); ok(all(F(OB[i]["page_dist_lo_au"]) < FR[i] < F(OB[i]["page_dist_hi_au"]) for i in S), "all of them, from Roman, inside the main page's 3-sigma ranges (also from Roman)"); less = [FT[i].dist() - FR[i] for i in S]; V.update(fr_lo=f"{min(less):.1f}", fr_hi=f"{max(less):.1f}")
def peri(f, m=4000):
    """2.5 per cent point of the perihelion over bound orbits drawn from the fit"""
    L = [[0.0] * 6 for _ in range(6)]; C = [solve(f.N, [float(k == j) for k in range(6)]) for j in range(6)]; R = random.Random(7); q = []
    for a in range(6):
        for c in range(a + 1): v = C[a][c] - sum(L[a][k] * L[c][k] for k in range(c)); L[a][c] = math.sqrt(max(v, 0)) if a == c else v / L[c][c]
    for _ in range(m):
        g = [R.gauss(0, 1) for _ in range(6)]; p = [f.p[a] + SC[a] * sum(map(mul, L[a], g)) for a in range(6)]; x, v = (p[0] / p[2], p[1] / p[2], 1 / p[2]), (p[3] / p[2], p[4] / p[2], p[5] / p[2]); r = math.sqrt(dot(x, x)); e = dot(v, v) / 2 - GM / r
        if e < 0: h = (x[1] * v[2] - x[2] * v[1], x[2] * v[0] - x[0] * v[2], x[0] * v[1] - x[1] * v[0]); q.append(-GM / 2 / e * (1 - math.sqrt(max(0, 1 + 2 * e * dot(h, h) / GM**2))))
    return sorted(q)[int(.025 * len(q))]
far = sorted((i for i in OB if VD[i] == "seen again" and FT[i].dist() >= 60), key=lambda i: -FT[i].dist()); V["far_n"] = len(far); ok(set(far) == set(J["far"]) and set(far) <= set(acc), "objects beyond 60 au"); pe = {i: J["far"][i]["perihelion_if_bound"] for i in far}; own = {i: peri(FT[i]) for i in far}; ok(all(abs(own[i] - pe[i]) < 1 for i in far), "perihelion limits drawn again here: within 1 au")
dq = 0.0
for i in far:
    for ps, v in J["far"][i]["perihelion_without"].items(): q = [x for x in PO[i] if tag(x) != ps]; dq = max(dq, abs(peri(Fit(q, FT[i].dist(), FT[i].B, FT[i].p), 1000) - v))
ok(dq < 1.6, "the same with any one pass left out: within %.1f au" % dq)
V["far_rows"] = "\n".join("| {} | {:.1f} | {:.0f}-{:.0f} | {:.1f} | {:.1f}-{:.1f} | {:.0f} ({:.0f}-{:.0f}) |".format(sh(i), F(OB[i]["mag_ab"]), F(OB[i]["page_dist_lo_au"]), F(OB[i]["page_dist_hi_au"]), FT[i].dist(), *RG[i], pe[i], min(J["far"][i]["perihelion_without"].values()), max(J["far"][i]["perihelion_without"].values())) for i in far)
N4 = J["neighbours"]; ok(all(q["chance_no_detection_at_these"] > .1 for i, q in N4.items() if i in ("R1400-S035", "R1400-S060")), "S035 and S060: misses explained by brighter neighbours"); V.update(ch_exp=f"{sum(atmost(kmax(p), p) for p in ([F(x['chance_to_detect']) for x in EX.get(i, []) if x['counts'] == '1'] for i in acc if EXP[i] >= 3)):.1f}", s125_e=f"{N4['R1400-S125']['expected_with_neighbours']:.0f}", s125_c=f"{100 * N4['R1400-S125']['chance_no_detection_at_these']:.0f}", s49_73all=J["catalogues"]["s049"]["73"]["exposures"])
low = [i for i in acc if VD[i] == "seen again" and EXP[i] >= 3 and FEW[i] < .01]; t3 = sum(EXP[i] >= 3 for i in acc); V.update(tested=t3, ch_max=f"{t3 / 100:.1f}", low_n=len(low), low_ids=names(low)); nb = lambda i, k: J["next_to"]["R1400-" + i][k]
ok(all(nb(i[6:], "misses") == sum(x["counts"] == "1" and x["match"] == "0" and not x["exposure"].endswith("f213") for x in EX[i]) for i in OB if VD[i] == "not confirmed"), "misses of the not-confirmed objects"); ok(nb("S035", "beside_bright") == nb("S035", "misses"), "all misses of S035 beside a bright source"); ok([len(HIT["R1400-" + i]) for i in ("S035", "S060", "S120", "S049", "S104", "S125", "P007")] == [2, 2, 2, 0, 0, 0, 0], "matches of the not-confirmed objects")
V.update(s35_m=nb("S035", "misses"), s60_b=nb("S060", "beside_bright"), s60_m=nb("S060", "misses"), nb_far=f"{max(nb('S035', 'farthest'), nb('S060', 'farthest')):.1f}", s120_e=f"{nb('S120', 'clear_expected'):.1f}", s125_b=nb("S125", "beside_bright"), s125_m=nb("S125", "misses"))
e4 = [x for x in EX["R1400-S104"] if x["counts"] == "1" and F(x["chance_to_detect"]) > 0]; q4 = [F(x["chance_to_detect"]) for x in e4 if x["exposure"] not in J["image_test_s104"]]; p7 = RV["R1400-P007"]["all"]; ok(abs(p7["chance_none"] - FEW["R1400-P007"]) < 1e-3, "P007: chance of no match"); od = RV["on_disk_before"]; ok(od["matches"] == sum(x["part"] == "later" for q in PO.values() for x in q), "all matches counted")
V.update(s104_n=len(e4), s104_x=len(e4) - len(q4), s104_e=f"{sum(q4):.1f}", s104_c=f"{100 * atmost(0, q4):.1f}", p7_c0=f"{100 * FEW['R1400-P007']:.1f}", p7_c1=f"{100 * p7['chance_none_with_circle']:.0f}", od_before=f"{od['before']:,}", od_named=f"{od['in_named_passes']:,}", od_m=od["matches_in_them"], od_mall=f"{od['matches']:,}")
# S049: its first detections without the one of pass 72, with the later positions beside the path
i = "R1400-S049"; Q = rd("s049.csv"); fst = [x for x in PO[i] if x["part"] == "first"]; mg = median(F(x["mag_ab"]) for x in fst); f = Fit([x for x in fst if tag(x) != "072"] + Q, F(OB[i]["page_dist_best_au"])); off = {}
for ps in ("73", "63"): g = [x for x in Q if x["pass_"] == ps]; q = Fit(fst, F(OB[i]["page_dist_best_au"])); m = path(q.p, [(F(x["mjd_utc_mid"]) + UT, [dot(roman(F(x["mjd_utc_mid"])), c) for c in q.B]) for x in g]); y = [tan(F(x["ra_deg"]), F(x["dec_deg"]), q.B) for x in g]; off[ps] = (len(g), math.hypot(sum(y[k][0] - m[2 * k] for k in range(len(g))) / len(g), sum(y[k][1] - m[2 * k + 1] for k in range(len(g))) / len(g)))
ok(sum(tag(x) == "072" for x in fst) == 1 and all(abs(F(x["mag_ab"]) - mg) < .75 for x in Q) and off["63"][0] == J["catalogues"]["s049"]["63"]["exposures"], "S049: one first detection in pass 72; later sources of its brightness, in all exposures of pass 63"); V.update(s49_73=f"{off['73'][1]:.1f}", s49_73n=off["73"][0], s49_63=f"{off['63'][1]:.1f}", s49_63n=off["63"][0], s49_left=len(fst) - 1, s49_n1=len(f.t), s49_c=f"{f.chi2:.0f}", s49_d=2 * len(f.t) - 6, s49_dist=f"{f.dist():.1f}", s49_sig=f"{1.96 * f.sg / f.p[2] ** 2:.1f}", s49_best=f"{F(OB[i]['page_dist_best_au']):.0f}", s49_lo=f"{F(OB[i]['page_dist_lo_au']):.0f}", s49_hi=f"{F(OB[i]['page_dist_hi_au']):.0f}")
# poor fits: leave out the worst position until chi2 per degree of freedom is 2 or less and none is beyond 4 sigma, or three are gone
al = [c for i in OB if VD[i] == "seen again" for c in FT[i].chi]; po, rm, pa = {}, [], []
def along(f, j):
    """offset of position j along and across the motion, and the motion in one exposure of 297 s"""
    t = f.t[j]; m = path(f.p, [(u + UT, [dot(roman(u), c) for c in f.B]) for u in (t - 1 / 48, t + 1 / 48)]); vx, vy = m[2] - m[0], m[3] - m[1]; v = math.hypot(vx, vy); x, y = f.r[2 * j], f.r[2 * j + 1]; return (x * vx + y * vy) / v, (y * vx - x * vy) / v, v * J['motion']['exposure_s'][1] / 3600
for i in OB:
    f = FT[i]; d = 2 * len(f.t) - 6
    if VD[i] != "seen again" or not (f.chi2 / d > 2 or max(f.chi) > 16): continue
    g = Fit(PO[i], f.dist(), f.B, f.p); k0 = 0
    while k0 < 3:
        c = [a if k else -1 for a, k in zip(g.chi, g.keep)]
        if g.chi2 / (2 * sum(g.keep) - 6) <= 2 and max(c) <= 16: break
        j = c.index(max(c)); s0 = math.sqrt(c[j]); g.keep[j] = 0; g.run(3); rm.append((s0, s0 / g.w[2 * j])); k0 += 1
    pa += [along(g, j) for j, k in enumerate(g.keep) if not k]; po[i] = (k0, abs(g.dist() - f.dist()), g.chi2, 2 * sum(g.keep) - 6)
MO = J["motion"]["poor"]; ok({i: p[0] for i, p in po.items()} == {i: 2 if i == "R1400-S156" else 1 for i in MO}, "poor fits: one position each, two for S156"); good = [x for x in pa if abs(x[0]) > abs(x[1])]; ok(len(good) == len(pa), "positions left out: all shifted more along the motion than across it"); w35 = [along(FT[i], j) for i in OB if VD[i] == "seen again" for j, c in enumerate(FT[i].chi) if c > 3.5**2]
V.update(poor_n=len(po), poor_ids=names(sorted(po, key=lambda i: (i[6] == "P", i))), seen_all=len(S) + V["pseen"], po_min=f"{min(r[1] for r in rm):.2f}", po_max=f"{max(r[1] for r in rm):.2f}", ps_min=f"{min(r[0] for r in rm):.1f}", ps_max=f"{max(r[0] for r in rm):.1f}", po_shift=f"{math.ceil(max(p[1] for p in po.values()) * 100) / 100:.2f}", pa_n=len(pa), pa_along=len(good), pa_frac=f"{max(abs(x[0]) / x[2] for x in good):.1f}", b35_along=sum(abs(x[0]) > abs(x[1]) for x in w35), b35=sum(c > 3.5**2 for c in al), b35e=f"{len(al) * math.exp(-3.5**2 / 2):.0f}", npos=f"{len(al):,}")
ls = [math.hypot((F(x["ra_ours"]) - F(x["ra_98au_object"])) * math.cos(math.radians(F(x["dec_ours"]))), F(x["dec_ours"]) - F(x["dec_98au_object"])) * 3600 for x in rd("s059.csv")]; ok({x["exposure"] for x in rd("s059.csv")} == {x["exposure"] for x in PO["R1400-S059"] if x["part"] == "later"}, "S059: all its later positions compared"); V.update(refused=J["catalogues"]["refused"], planned=f"{J['catalogues']['planned']:,}", s59_n=len(ls), s59_max=f"{math.ceil(max(ls) * 1000) / 1000:.3f}", s59_d=f"{FT['R1400-S059'].dist():.1f}", s59_lo=f"{RG['R1400-S059'][0]:.1f}", s59_hi=f"{RG['R1400-S059'][1]:.1f}")
# ---- the page, line by line; the points of the graph within 1 per cent
fill = lambda t: re.sub(r"\{(\w+)\}", lambda m: str(V.get(m[1], "{" + m[1] + "}")), t); want = fill(fill((A / "template.md").read_text("utf8"))); hx = re.compile(r"\b[0-9a-f]{40}\b"); clean = lambda s: hx.sub("<commit>", s); pts = re.compile(r"^    points: (.*)$", re.M); got = [json.loads(x) for x in pts.findall(page)]; need = [[[1 / F1[i].p[2], fw(i)] for i in sorted(S)], [[FT[i].dist(), hw(i)] for i in sorted(S)]]
ok(len(got) == 2 and all(len(a) == len(b) and all(abs(x[0] - y[0]) < .05 + .01 * y[1] and abs(x[1] - y[1]) < .02 + .05 * y[1] for x, y in zip(a, b)) for a, b in zip(got, need)), "points of the graph"); page, want = pts.sub("    points: <points>", page), pts.sub("    points: <points>", want)
for part, p, q in zip(("start", "front matter", "body"), clean(page).split("---\n", 2), clean(want).split("---\n", 2)):
    a, c = p.split("\n"), q.split("\n"); diff = [(x, y) for x, y in zip(a, c) if x != y]; ok(not diff and len(a) == len(c), f"{part}: {len(c)} lines agree with the recomputed page")
    for x, y in diff[:6]: print("   page:      ", x[:420]); print("   recomputed:", y[:420])
print("ALL PASS" if not bad else f"{bad} FAIL"); sys.exit(bool(bad))
