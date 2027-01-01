#!/usr/bin/env python3
"""Recompute every number in the entry from the two tables beside this script (numpy only).
Peculiar tangential velocity is built in galactic l and b: measured motion + solar motion + change of circular velocity."""
import csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
K = 4.74047
AG, DG, LN = np.radians([192.85948, 27.12825, 122.93192])   # galactic pole and longitude of the celestial pole


def load(name):
    return {int(r["hip"]): r for r in csv.DictReader(open(HERE / name))}


def vtan(ra, dec, plx, pmra, pmde, R0=8.0, Vc=225.0, sun=(10.4, 11.6, 6.1), slope=0.0, zero=0.0):
    """slope: change of rotation speed per kpc; zero: added to the parallax (mas)."""
    plx = plx + zero
    a, d = np.radians(ra), np.radians(dec)
    sb = np.sin(DG) * np.sin(d) + np.cos(DG) * np.cos(d) * np.cos(a - AG)
    b = np.arcsin(sb)
    y = np.cos(d) * np.sin(a - AG)
    x = np.cos(DG) * np.sin(d) - np.sin(DG) * np.cos(d) * np.cos(a - AG)
    l = LN - np.arctan2(y, x)
    # turn the proper motion from equatorial to galactic
    c1 = np.sin(DG) * np.cos(d) - np.cos(DG) * np.sin(d) * np.cos(a - AG)
    c2 = np.cos(DG) * np.sin(a - AG)
    n = np.hypot(c1, c2)
    pml, pmb = (c1 * pmra + c2 * pmde) / n, (-c2 * pmra + c1 * pmde) / n
    dist = 1.0 / plx
    px, py = dist * np.cos(b) * np.cos(l), dist * np.cos(b) * np.sin(l)
    R = np.hypot(R0 - px, py)
    Vs = Vc + slope * (R - R0)
    ux, uy, uz = sun[0] - Vs * py / R, sun[1] + Vc - Vs * (R0 - px) / R, sun[2]
    vl = K * pml / plx - ux * np.sin(l) + uy * np.cos(l)
    vb = K * pmb / plx - ux * np.cos(l) * np.sin(b) - uy * np.sin(l) * np.sin(b) + uz * np.cos(b)
    return np.hypot(vl, vb)


S, D = load("stars2011.csv"), load("dr4.csv")
flag = {h for h, r in S.items() if r["p_vtpec"] and float(r["p_vtpec"]) > 0.5}
cand = {h for h, r in S.items() if r["in2547"] == "1"}
hip = {h: vtan(*(float(S[h][c]) for c in ("ra", "dec", "plx", "pmra", "pmde"))) for h in S if float(S[h]["plx"]) > 0}
use = [h for h, r in D.items() if r["plx"] and float(r["plx"]) > 0]


def dr4(h, **kw):
    return vtan(*(float(D[h][c]) for c in ("ra", "dec", "plx", "pmra", "pmde")), **kw)


def err(h, **kw):
    p = [float(D[h][c]) for c in ("ra", "dec", "plx", "pmra", "pmde")]
    v0, s = vtan(*p, **kw), 0.0
    for i, name in ((2, "eplx"), (3, "epmra"), (4, "epmde")):
        e = float(D[h][name] or 0)
        q = list(p)
        q[i] += e
        s += (vtan(*q, **kw) - v0) ** 2
    return s ** 0.5


V = {h: dr4(h) for h in use}
E = {h: err(h) for h in use}
gate = [abs(hip[h] - float(S[h]["vtpec2011"])) for h in S if h in hip and S[h]["vtpec2011"]]
print(f"stars in the 2011 young-star table {len(S)}, candidates {len(cand)}, flagged on tangential velocity {len(flag)}")
print(f"method: my Hipparcos velocity against the 2011 value, median difference {np.median(gate):.2f} km/s ({len(gate)} stars)")

m = [h for h in flag if h in V]
above = [h for h in m if V[h] > 20]
print(f"flagged with a DR4 velocity {len(m)}, above 20 km/s {len(above)} ({len(above)/len(m):.1%}); "
      f"all unmeasured below or above: {len(above)/len(flag):.1%} to {(len(above)+len(flag)-len(m))/len(flag):.1%}")
bn = [h for h in m if D[h]["route"] == "b"]
print(f"first route only: {len(bn)} stars, {sum(V[h] > 20 for h in bn)} above ({sum(V[h] > 20 for h in bn)/len(bn):.1%})")
both = [h for h in m if h in hip]
print(f"same stars with Hipparcos values: {sum(hip[h] > 20 for h in both)/len(both):.1%} above")
print(f"flagged measured with RUWE below 1.4: {np.mean([V[h] > 20 for h in m if float(D[h]['ruwe'] or 9) < 1.4]):.1%}")

rest = [h for h in V if h in S and h not in flag]
print(f"not flagged, with a DR4 velocity {len(rest)}: above 20 km/s {sum(V[h] > 20 for h in rest)} "
      f"({np.mean([V[h] > 20 for h in rest]):.1%}); with Hipparcos values {np.mean([hip[h] > 20 for h in rest if h in hip]):.1%}")
new = [h for h in rest if V[h] > 20]
none = [h for h in new if h not in cand]
for name, group in (("not flagged on tangential velocity", new), ("not among the 2547 candidates at all", none)):
    ratio = np.median([float(D[h]["plx"]) / float(S[h]["plx"]) for h in group if float(S[h]["plx"]) > 0])
    print(f"{name}: {len(group)}; above 20 by over 3 errors {sum(V[h]-20 > 3*E[h] for h in group)}; above 30 "
          f"{sum(V[h] > 30 for h in group)}; median DR4/Hipparcos parallax {ratio:.2f}; RUWE above 1.4 or not given "
          f"{sum(float(D[h]['ruwe'] or 9) > 1.4 for h in group)}")
q = lambda g: sum(float(D[h]["ruwe"] or 9) < 1.4 for h in g)
print(f"with RUWE below 1.4: {q(new)} not flagged, {q(none)} not candidates")
near = [h for h in rest if float(D[h]["plx"]) > 1 and float(D[h]["ruwe"] or 9) < 1.4]
print(f"nearer than 1 kpc, RUWE below 1.4, not flagged: {sum(V[h] > 20 for h in near)} of {len(near)} above 20; with Hipparcos {sum(hip.get(h, 0) > 20 for h in near)}")
lost = [h for h in m if V[h] <= 20]
print(f"flagged now below 20: {len(lost)}; below by over 3 errors {sum(20-V[h] > 3*E[h] for h in lost)}; below 10: {sum(V[h] < 10 for h in lost)}")

print("other Galaxy models (flagged share; not flagged above 20; of those not candidates):")
for label, kw in (("R0 7.6 kpc", {"R0": 7.6}), ("R0 8.5 kpc", {"R0": 8.5}), ("rotation 210", {"Vc": 210.0}),
                  ("rotation 240", {"Vc": 240.0}), ("solar motion of Schoenrich et al. 2010", {"sun": (11.1, 12.24, 7.25)})):
    W = {h: dr4(h, **kw) for h in m + rest}
    n = [h for h in rest if W[h] > 20]
    print(f"  {label}: {np.mean([W[h] > 20 for h in m]):.1%}; {len(n)}; {sum(h not in cand for h in n)}")

listed = load("fast_not_flagged.csv")
assert set(listed) == set(new), "list file does not match"
assert max(abs(float(listed[h]["vtpec_dr4"]) - V[h]) for h in new) < 0.3
print(f"list file: {len(listed)} stars, matches; in a later runaway or bow-shock paper: "
      f"{sum(bool(r['later_papers']) for r in listed.values())} (of the non-candidates {sum(bool(listed[h]['later_papers']) for h in none)})")

ru = lambda h: float(D[h]["ruwe"]) if D[h]["ruwe"] else None
print(f"RUWE of the non-candidates: above 1.4 {sum((ru(h) or 0) > 1.4 for h in none)}, not given {sum(ru(h) is None for h in none)}")

# firm core: see Methods
sch = (11.1, 12.24, 7.25)
GAL = [{}, {"Vc": 220.0}, {"Vc": 230.0}, {"Vc": 240.0}, {"slope": -2.3}, {"slope": 2.0}, {"sun": sch},
       {"sun": (10.0, 5.25, 7.17)}, {"R0": 8.2, "Vc": 233.0, "sun": sch}, {"zero": 0.04}]
firm = {h for h in none if all(dr4(h, **k) - 20 > 3 * err(h, **k) for k in GAL)}
clean = {h for h in none if ru(h) is not None and ru(h) < 1.4 and listed[h]["dr4_orbit"] == "0"
         and abs(float(listed[h]["g_mag"]) - float(listed[h]["hp_mag"])) < 1 and listed[h]["simbad_class"] not in ("RR*", "HS*", "PN")}
core = firm & clean
assert core == {h for h in listed if listed[h]["firm_core"] == "1"}, "core does not match the list"
dist = np.array([1 / float(D[h]["plx"]) for h in core])
print(f"above 20 by 3 errors in all ten models {len(firm)}; firm core {len(core)}; above 30 km/s {sum(V[h] > 30 for h in core)}; "
      f"named in later papers {sum(bool(listed[h]['later_papers']) for h in core)}; "
      f"by distance, under 0.5, 0.5-1, 1-2, over 2 kpc: {np.histogram(dist, [0, .5, 1, 2, 99])[0].tolist()}")
fewest = min(sum(dr4(h, **k) > 20 for h in none) for k in GAL)
print(f"non-candidates still above 20 in the least favourable model: {fewest}")


def mixed(h, plx, motion):
    return vtan(float(D[h]["ra"]), float(D[h]["dec"]), float(plx[h]["plx"]), float(motion[h]["pmra"]), float(motion[h]["pmde"]))


for name, g in (("non-candidates", none), ("firm core", core)):
    g = [h for h in g if float(S[h]["plx"]) > 0]
    print(f"{name}: above 20 with the Gaia parallax and Hipparcos motion {np.mean([mixed(h, D, S) > 20 for h in g]):.0%}; "
          f"with the Hipparcos parallax and Gaia motion {np.mean([mixed(h, S, D) > 20 for h in g]):.0%}")

# noise control: Gaia taken as true, Hipparcos errors and the 2011 distance cut added, 2011 rule run again
rng = np.random.default_rng(5)
hs = [h for h in V if S.get(h, {}).get("e_plx") and float(S[h]["plx"]) > 0]
ra, dec, p0, a0, d0 = (np.array([float(D[h][c]) for h in hs]) for c in ("ra", "dec", "plx", "pmra", "pmde"))
e = np.array([float(S[h]["e_plx"]) for h in hs])
true = np.array([V[h] > 20 for h in hs])
out = []
for _ in range(15):
    p = np.full(len(hs), -9.0)
    for _ in range(300):
        b = p - e < 1 / 3
        p[b] = (p0 + rng.normal(0, 1, len(hs)) * e)[b]
    ok = p - e > 1 / 3
    a, d = a0 + rng.normal(0, 1, len(hs)) * e, d0 + rng.normal(0, 1, len(hs)) * e
    frac = np.zeros(len(hs))
    for _ in range(40):
        q = np.maximum(p + rng.normal(0, 1, len(hs)) * e, 0.05)
        frac += vtan(ra, dec, q, a + rng.normal(0, 1, len(hs)) * e, d + rng.normal(0, 1, len(hs)) * e) > 20
    f = ok & (frac > 20)
    out.append([(f & true).sum() / f.sum(), (ok & ~f & true).sum(), np.median((p0 / p)[ok & ~f & true])])
out = np.mean(out, 0)
real = [h for h in new if h in set(hs)]
print(f"noise control: flags that would hold {out[0]:.0%}; fast stars that would be missed {out[1]:.0f} (found {len(real)}); their parallax ratio {out[2]:.2f}")

edges = np.arange(0.0, 3.01, 0.2)
groups = (("missed", new), ("held", above), ("fell", lost))
cols = {n: np.histogram([float(D[h]["plx"]) / float(S[h]["plx"]) for h in g if float(S[h]["plx"]) > 0], edges)[0] for n, g in groups}
with open(HERE / "chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["ratio", "held", "missed", "fell"])
    for i in range(len(edges) - 1):
        w.writerow([round(float(edges[i]) + 0.1, 1), cols["held"][i], cols["missed"][i], cols["fell"][i]])
