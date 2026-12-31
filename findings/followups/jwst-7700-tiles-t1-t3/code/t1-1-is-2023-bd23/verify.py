"""Recompute the numbers of the follow-up from the tables beside this file. Standard library only.
usage: python3 verify.py <the follow-up's .md file>. It does not redo the orbit fits (known_strict.py, bd23.py) or read images."""
import csv, json, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; T = Path(sys.argv[1]).read_text(encoding="utf8"); bad = 0
def check(n, c, note=""):
    global bad; bad += not c; print("PASS" if c else "FAIL", n, "" if c else note)
def need(n, t): check(n, T.count(t) >= 1, "missing: " + t)
def table(n): return list(csv.DictReader(open(H / n, encoding="utf8")))
S = table("strict_fits.csv"); F = float; pair = {(r["object"], r["known_2023"]): r for r in S if r["set"] == "pair"}
near = sorted(F(r["chi2"]) for r in S if r["set"] == "moved 20-120 arcsec"); field = sorted(F(r["chi2"]) for r in S if r["set"] == "anywhere in the 2023 field")
r = pair["T1-1", "JPB16"]; n = len({k for o, k in pair if o == "T3-1"})
need("joint fit", f"largest miss {F(r['max_miss_arcsec']):.3f} arcsec; chi2 {F(r['chi2']):.1f} for {r['dof']} degrees of freedom"); check("100 + 100 controls", len(near) == len(field) == 100)
LIM = 21.03   # 95 per cent point of chi-square with 12 degrees of freedom
check("controls that fit: 1 near, 0 in the field", (sum(x < LIM for x in near), sum(x < LIM for x in field)) == (1, 0)); need("chance", f"none fits (lowest chi2 {field[0]:.0f}). Moved by 20-120 arcsec: 1 of 100 fits ({near[0]:.1f}), the next has {near[1]:.0f}.")
q = pair["T1-1", "JPB40"]; need("JPB40 and T1-1", f"(chi2 {F(q['chi2']):.1f} for {q['dof']} degrees of freedom), but only with a = {F(q['a_au']):.0f} au and e = {F(q['e']):.2f}")
t3 = [x for (o, k), x in pair.items() if o == "T3-1"]; b = min(t3, key=lambda x: F(x["chi2"])); j40, j33 = pair["T3-1", "JPB40"], pair["T3-1", "JPB33"]
need("T3-1", f"None of the {n} objects of the 2023 survey fits: best chi2 {F(b['chi2']):.0f} for {b['dof']} degrees of freedom. JPB40 has {F(j40['chi2']):.0f}, JPB33 {F(j33['chi2']):.0f}.")
need("T3-1 misses", f"JPB40 misses by {F(j40['max_miss_arcsec']):.2f} arcsec and JPB33 by {F(j33['max_miss_arcsec']):.2f}."); check("no fit for T3-2, mover 1, mover 2", all(F(x["chi2"]) > 40 for (o, k), x in pair.items() if o not in ("T1-1",)))
need("mover 2", f"(chi2 {F(pair['mover 2', 'JPB40']['chi2']):.0f} and {F(pair['mover 2', 'JPB33']['chi2']):.0f} for 2 degrees of freedom)")
O = json.load(open(H / "orbit.json")); X, V = O["state_au_auday"][:3], O["state_au_auday"][3:]; MU = 2.9591220828559e-4 * 1.00134089; R = math.hypot(*X); a = -MU / 2 / (sum(v * v for v in V) / 2 - MU / R)
L = [X[1] * V[2] - X[2] * V[1], X[2] * V[0] - X[0] * V[2], X[0] * V[1] - X[1] * V[0]]; h = math.hypot(*L); e = math.sqrt(1 - h * h / MU / a); eps = math.radians(23.43928); inc = math.degrees(math.acos((L[2] * math.cos(eps) - L[1] * math.sin(eps)) / h))
check("elements from the state vector", abs(a - O["a"][0]) < 2e-3 and abs(e - O["e"][0]) < 1e-4 and abs(inc - O["i"][0]) < 1e-3, f"{a} {e} {inc}"); need("orbit", f"a {a:.2f} +- {O['a'][1]:.2f} au, e {e:.3f} +- {O['e'][1]:.3f}, i {inc:.3f} deg"); need("distance", f"{R:.1f} au from the Sun")
P = table("positions.csv"); check("six positions over 3.5 years", len(P) == 6 and 3.4 < (F(P[-1]["mjd_utc"]) - F(P[0]["mjd_utc"])) / 365.25 < 3.5)
C = table("t1_1_in_2023.csv"); xs = [F(c["ra_deg_mjd59968.8"]) * math.cos(math.radians(10.76)) for c in C]; ys = [F(c["dec_deg"]) for c in C]; mx, my = sum(xs) / len(xs), sum(ys) / len(ys); need("orbits in the figure", f"of {len(C):,} orbits")
sxx = sum((x - mx) ** 2 for x in xs) / len(xs); syy = sum((y - my) ** 2 for y in ys) / len(ys); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / len(xs); dx, dy = F(P[0]["ra_deg"]) * math.cos(math.radians(10.76)) - mx, F(P[0]["dec_deg"]) - my
check("2023 BD23 within 0.5 sigma of the centre of the places predicted from 2026", (dx * dx * syy - 2 * dx * dy * sxy + dy * dy * sxx) / (sxx * syy - sxy ** 2) < .25)
G = [c for c in table("coverage.csv") if c["object"] not in ("T1-1", "T3-rejected")]; g = lambda s: {c["object"]: 100 * int(c["orbits_in_2023_images"]) / int(c["orbits"]) for c in G if c["position_error_arcsec"] == s}
check("14 candidates, none in the 2023 images at 0.02 arcsec", len(g("0.02")) == 14 and not any(g("0.02").values())); w = g("0.05"); check("at 0.05 arcsec only T3-1 and T3-2", {k for k, x in w.items() if x} == {"T3-1", "T3-2"}); need("shares", f"{w['T3-1']:.0f} per cent of those of T3-1 and {w['T3-2']:.0f} per cent of those of T3-2")
need("July 2027", f"at least {min(F(c['nearest_july_2027_pointing_arcmin']) for c in G):.0f} arcmin away")
W = json.load(open(H / "f322w2_first_tile.json"))["links"]; check("F322W2 rule", [x["link"] for x in W if x["sn"] > 4 and x["sn"] > x["displaced_max"]] == [1, 2]); need("F322W2", f"(S/N {W[0]['sn']:.1f}, {W[1]['sn']:.1f}); 3, 4 and 5 not ({W[2]['sn']:.1f}, {W[3]['sn']:.1f}, {W[4]['sn']:.1f})")
M = table("mpc_nearest.csv"); check("nearest listed object", len(M) == 14 and {m["nearest_listed"] for m in M} == {"2023 BC23"}); need("Minor Planet Center", f"{min(F(m['arcmin']) for m in M):.1f} to {max(F(m['arcmin']) for m in M):.1f} arcmin from them")
sep = math.hypot((211.047705 - 210.965497) * math.cos(math.radians(11.6)), 11.658388 - 11.596959) * 60; need("JPL's predicted place (Horizons, 31 December 2026)", f"{sep:.1f} arcmin from where we found it")
print("FAILED" if bad else "ALL PASS", bad); sys.exit(1 if bad else 0)
