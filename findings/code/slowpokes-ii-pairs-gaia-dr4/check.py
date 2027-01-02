#!/usr/bin/env python3
"""Recompute the numbers in the entry from the tables beside this file (numpy only, a few seconds)."""
import csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent


def read(*names):
    rows = [r for n in names for r in csv.DictReader(open(HERE / n))]
    return {k: np.array([r[k] for r in rows]) for k in rows[0]}


num = lambda x: np.array([float(v) if v else np.nan for v in x])
PARTS = ("plx", "pmra", "pmdec")


def star(t, p, pick=None):
    k = np.maximum(1, num(t[p + "ruwe"]))
    val = [num(t[p + n]) for n in PARTS]
    err = [np.maximum(fl, k * num(t[p + "e_" + n])) for n, fl in zip(PARTS, (.02, .03, .03))]
    flag = t[p + "flag"] == "1"
    return [x if pick is None else x[pick] for x in val + err + [flag]]


def verdict(a, b, sep):
    """shares, does not, unclear or not testable; also True where the parallaxes agree."""
    near = a[3] <= b[3]                                     # the star with the smaller parallax error sets the distance
    w, ew = np.where(near, a[0], b[0]), np.where(near, a[3], b[3])
    dp, sp = abs(a[0] - b[0]), np.hypot(a[3], b[3])
    dv = 4.74 / w * np.hypot(a[1] - b[1], a[2] - b[2])
    sv = 4.74 / w * np.maximum(np.hypot(a[4], b[4]), np.hypot(a[5], b[5]))
    lim = 2 + 42.1 * np.sqrt(2 / (1000 * sep / np.where(w > 0, w, np.nan)))    # km/s: 2 plus the escape speed for 2 solar masses
    v = np.where((dp < 3 * sp) & (dv < lim + 3 * sv), "shares",
                 np.where(((dp > 5 * sp) & (dp > .05 * w)) | (dv > lim + 5 + 3 * sv), "does not", "unclear"))
    return np.where(a[6] | b[6] | (w < 5 * ew), "not testable", v), dp < 3 * sp, dv, 1000 * sep / w


count = lambda v: {k: int((v == k).sum()) for k in ("shares", "does not", "unclear", "not testable")}
frac = lambda v: (v == "does not").sum() / max(1, ((v == "does not") | (v == "shares")).sum())

P = read("pairs_1.csv", "pairs_2.csv", "pairs_3.csv")
A, B = star(P, "a_"), star(P, "b_")
v, agree_plx, dv, au = verdict(A, B, num(P["sep"]))
by_plx = (abs(A[0] - B[0]) > 5 * np.hypot(A[3], B[3])) & (abs(A[0] - B[0]) > .05 * np.where(A[3] <= B[3], A[0], B[0]))
print("verdict column agrees:", bool((v == P["verdict"]).all()))
prob, sep, dist, cat = num(P["printed"]), num(P["sep"]), num(P["dist"]), num(P["cat_sep"])
clean = (num(P["a_ruwe"]) < 1.4) & (num(P["b_ruwe"]) < 1.4)

E = read("equal_pairs.csv")
e = verdict(star(E, "a_"), star(E, "b_"), num(E["target_sep"]))[0]
n = (e != "not testable").sum()
W = read("equal_pairs_wide.csv")                          # testable equal pairs at 1.5 to 14 arcsec, and the unrelated ones at 20 to 40 (ring)
ring, ws, wp, wv, we = W["group"] == "ring", num(W["sep"]), num(W["plx"]), num(W["dv"]), num(W["e_dv"])
tot = np.zeros(4)
for lo, hi in ((1.5, 4), (4, 6), (6, 8), (8, 14)):
    s = np.where(ring, np.sqrt((lo * lo + hi * hi) / 2), ws)
    lim = 2 + 42.1 * np.sqrt(2 * wp / (1000 * s))
    no = (W["far_plx"] == "1") | (wv > lim + 5 + 3 * we)
    yes = (W["same_plx"] == "1") & (wv < lim + 3 * we)
    z = ~ring & (ws >= lo) & (ws < hi)
    r = np.array([z.sum(), (yes & z).sum(), (no & z).sum(), (no & ring).sum() * (hi * hi - lo * lo) / 1200])
    if lo == 1.5:
        CHANCE = r[3] / r[0]                              # unrelated pairs expected among the close testable ones
    tot += r
    print("EQUAL PAIRS %4.1f to %2d arcsec: %d tested, %d share, %d do not, %.1f unrelated expected from the ring" % (lo, hi, *r))
print("   together: %d tested, %d share, %d do not, %.0f expected" % tuple(tot))
loss = max(0, (e == "does not").sum() / n - CHANCE)
print("EQUAL PAIRS", count(e), "share %.3f, do not %.3f, expected unrelated %.3f, loss %.3f" % ((e == "shares").sum() / n, (e == "does not").sum() / n, CHANCE, loss))

F = read("field_1.csv", "field_2.csv")
at = {i: k for k, i in enumerate(P["a_id"])}
in_table = np.array([i in at for i in F["a_id"]])           # the host of a few field stars is not in the table (pairs of M7 or later)
F = {k: x[in_table] for k, x in F.items()}
f, agree, _, _ = verdict(star(P, "a_", [at[i] for i in F["a_id"]]), star(F, "b_"), num(F["sep"]))
f1 = (f == "shares").sum() / (f != "not testable").sum()
f2 = (f[agree & (f != "not testable")] == "shares").mean()
print("FIELD STARS", count(f), "share %.4f; of the %d with equal parallax %.4f" % (f1, (agree & (f != "not testable")).sum(), f2))

for name, m in (("ALL", np.ones(len(v), bool)), ("CLEAN", clean)):
    s, tested = v[m], m & (v != "not testable")
    x, k = frac(s), count(s)
    print(name, len(s), k, "do not share %.4f, less the loss %.4f, printed chance %.4f, ratio %.1f" % (x, x - loss, prob[tested].mean(), (x - loss) / prob[tested].mean()),
          "| sharing by chance %.0f to %.0f" % (k["does not"] * f1 / (1 - f1), k["does not"] * f2 / (1 - f2)))
    for label, q, edges in (("printed", prob, (0, .005, .01, .02, .03, .04, .051)), ("separation", cat, (1, 2, 4, 8, 12, 21)), ("distance", dist, (0, 600, 1000, 1500, 9999))):
        for lo, hi in zip(edges, edges[1:]):
            z = m & (q >= lo) & (q < hi)
            print("   %-10s %6s to %-6s %5d decided, do not share %.3f, printed %.4f" % (label, lo, hi, np.isin(v[z], ("shares", "does not")).sum(), frac(v[z]), prob[z].mean()))
    C = read("cells.csv")
    cell = lambda p, t, d: (np.searchsorted((0, .01, .025, 1), p, "right"), np.searchsorted((0, 4, 8, 12, 99), t, "right"), np.searchsorted((0, 600, 1000, 1500, 9999), d, "right"))
    c, tot, got = np.array(cell(prob, cat, dist)), 0, 0
    for a, b, d, size in zip(*(num(C[q]).astype(int) for q in ("printed_bin", "sep_bin", "dist_bin", "pairs"))):
        z = m & (c[0] == a) & (c[1] == b) & (c[2] == d)
        if np.isin(v[z], ("shares", "does not")).sum() >= 10:
            got += size; tot += size * frac(v[z])
    print("   weighted to the list: %.3f, over cells that hold %.2f of it (%d pairs)" % (tot / got, got / num(C["pairs"]).sum(), got))

decided = np.isin(v, ("shares", "does not"))
bad = v == "does not"
say = lambda label, z: print("%-34s %5d decided, %5d do not share, %.3f" % (label, (z & decided).sum(), (z & bad).sum(), frac(v[z])))
say("printed 0.01 or less", prob <= .01)
say("within 4 arcsec", cat < 4)
say("beyond 8 arcsec", cat >= 8)
say("beyond 8 arcsec, printed <= 0.01", (cat >= 8) & (prob <= .01))
g = num(P["b_g"])
for lo, hi in ((0, 17), (17, 18), (18, 19), (19, 21)):
    say("4 to 8 arcsec, second star G %d-%d" % (lo, hi), (cat >= 4) & (cat < 8) & (g >= lo) & (g < hi))
print("pairs that do not share: half differ in speed by more than %.0f km/s, nine in ten by more than %.0f; sharing pairs: half under %.1f km/s" % (np.median(dv[bad]), np.percentile(dv[bad], 10), np.median(dv[v == "shares"])))
lim = 2 + 42.1 * np.sqrt(2 / np.where(au > 0, au, np.nan))
print("of them, over the speed limit by 5 km/s alone: %d of %d" % ((bad & (dv > lim + 5)).sum(), bad.sum()))

print("of them, %d differ in parallax by over 5 errors and 5 per cent; %d have parallaxes within 3 errors" % (by_plx[bad].sum(), agree_plx[bad].sum()))

# spectra: both stars with a DESI DR1 velocity, the whole list
D = read("desi.csv")
d = verdict(star(D, "a_"), star(D, "b_"), num(D["sep"]))[0]
sa, sb = star(D, "a_"), star(D, "b_")                     # testable by the same limits on the errors
small = 3 * 4.74 * np.maximum(np.hypot(sa[4], sb[4]), np.hypot(sa[5], sb[5])) * num(D["dist"]) / 1000 < 10
small &= 1000 / num(D["dist"]) > 6 * np.minimum(sa[3], sb[3])
d = np.where(small, d, "not testable")
va, vb, er = num(D["a_rv"]), num(D["b_rv"]), np.sqrt(num(D["a_e_rv"]) ** 2 + num(D["b_e_rv"]) ** 2 + 4)
differ = abs(va - vb) > np.maximum(10, 4 * er)
for k in ("shares", "does not", "unclear", "not testable"):
    print("DESI velocities, Gaia says %-12s %4d pairs, %3d differ by over 10 km/s and 4 errors" % (k, (d == k).sum(), (differ & (d == k)).sum()))
o = np.argsort(num(D["dist"]), kind="stable")
mix = np.mean([(abs(va[o][:-k] - vb[o][k:]) > np.maximum(10, 4 * er[o][k:])).mean() for k in range(1, 6)])
print("   stars of different pairs differ in %.2f" % mix)
for lo, hi in ((0, 2), (2, 4), (4, 8), (8, 12), (12, 21)):
    z = (num(D["cat_sep"]) > lo) & (num(D["cat_sep"]) <= hi)
    print("   %2d to %2d arcsec: %3d of %3d differ, unrelated share %.2f" % (lo, hi, differ[z].sum(), z.sum(), differ[z].mean() / mix))

# star counts: candidate pairs found with the list's own cuts, and after shifting the sky by 1.5 to 4 arcmin
S = {k: num(x) for k, x in read("star_counts.csv").items()}
ch = np.minimum(1, S["pairs_shifted"] / np.maximum(1, S["pairs_found"]))
print("STAR COUNTS: expected unrelated, tested pairs %.3f, whole list %.3f" % ((ch * S["in_test"]).sum() / S["in_test"].sum(), (ch * S["in_list"]).sum() / S["in_list"].sum()))
for lo in np.unique(S["sep_from"]):
    z = S["sep_from"] == lo
    y = decided & (cat >= lo) & (cat < S["sep_to"][z][0])
    print("   %2d to %2d arcsec: expected %.2f, found %.2f" % (lo, S["sep_to"][z][0], (ch * S["in_test"])[z].sum() / S["in_test"][z].sum(), bad[y].mean()))

# looser test with the list's own distances, motions only
L = {k: num(x) if k != "slw" else x for k, x in read("list_distance.csv").items()}
lim = 2 + 42.1 * np.sqrt(2 / (L["sep"] * L["dist"]))
no, yes = L["dv"] > lim + 5 + 3 * L["e_dv"], L["dv"] < lim + 3 * L["e_dv"]
print("LIST DISTANCES: %d pairs, %d move together, %d do not, %.3f" % (len(no), yes.sum(), no.sum(), no.sum() / (no | yes).sum()))
lc, tot, got = cell(L["printed"], L["sep"], L["dist"]), 0, 0
for a, b, e_, size in zip(*(num(C[q]).astype(int) for q in ("printed_bin", "sep_bin", "dist_bin", "pairs"))):
    z = (no | yes) & (lc[0] == a) & (lc[1] == b) & (lc[2] == e_)
    if z.sum() >= 10:
        got += size; tot += size * no[z].mean()
print("   weighted to the list %.3f" % (tot / got))

# spread of the weighted share, from 300 redraws of the tested pairs
rng, key = np.random.default_rng(1), np.array(c[0] * 100 + c[1] * 10 + c[2])
size = {int(a) * 100 + int(b) * 10 + int(d): int(k) for a, b, d, k in zip(C["printed_bin"], C["sep_bin"], C["dist_bin"], C["pairs"])}
i, out = np.flatnonzero(decided), []
for _ in range(300):
    j = rng.choice(i, len(i)); t = s = 0
    for k, n_all in size.items():
        z = key[j] == k
        if z.sum() >= 10:
            s += n_all; t += n_all * bad[j][z].mean()
    out.append(t / s)
print("weighted share, spread from redraws: +- %.3f" % np.std(out))

# a rule for users: separation (arcsec) times printed distance (pc) below a limit, set on the tested pairs, tried on the others
T = dict(zip(*(read("list_size.csv")[k] for k in ("limit_au", "pairs_below"))))
size_p, size_l = cat * dist, L["sep"] * L["dist"]
LIMIT = max(g for g in range(500, 20000, 250) if (decided & (size_p < g)).sum() >= 50 and bad[decided & (size_p < g)].mean() <= .10)
used = {(i, round(float(s), 1)) for i, s, x in zip(P["slw"], cat, v) if x != "not testable"}
new = np.array([(i, round(float(s), 1)) not in used for i, s in zip(L["slw"], L["sep"])]) & (no | yes)
b_, t_ = decided & (size_p < LIMIT), new & (size_l < LIMIT)
print("RULE: below %d au, %s pairs of %s; set on %d of %d = %.3f; other pairs %d of %d = %.3f, against %.3f of all %d others" % (
    LIMIT, T[str(LIMIT)], T["all"], bad[b_].sum(), b_.sum(), bad[b_].mean(), no[t_].sum(), t_.sum(), no[t_].mean(), no[new].mean(), new.sum()))
assert (LIMIT, T[str(LIMIT)], int(bad[b_].sum()), int(b_.sum()), int(no[t_].sum()), int(t_.sum())) == (2750, "21511", 147, 1473, 50, 330)
print("stars searched per pair in the list: %.0f" % (24036982 / 105537))

# the chart: measured share against the mean printed probability, by catalogue separation
chart = [("printed_probability", "under_4_arcsec", "4_to_8_arcsec", "over_8_arcsec", "printed_itself")]
for a, b in zip((0, .005, .01, .02, .03, .04), (.005, .01, .02, .03, .04, .051)):
    m = decided & (prob >= a) & (prob < b)
    chart.append(("%.4f" % prob[m].mean(), *("%.3f" % bad[m & (cat >= lo) & (cat < hi)].mean() for lo, hi in ((0, 4), (4, 8), (8, 99))), "%.4f" % prob[m].mean()))
saved = [tuple(r) for r in csv.reader(open(HERE / "chart.csv"))] if (HERE / "chart.csv").exists() else None
if saved is None:
    csv.writer(open(HERE / "chart.csv", "w", newline=""), lineterminator="\n").writerows(chart)
print("chart.csv agrees:", saved == chart)
