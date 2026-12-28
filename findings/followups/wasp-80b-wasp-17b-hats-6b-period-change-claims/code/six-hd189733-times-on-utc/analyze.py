"""Every number of the follow-up that rests on published times. Needs numpy only: python analyze.py. Writes results.json and corrected_rows.csv.
Times are days (BJD), errors seconds. TDB minus UTC was 65.184 s in 2007-08 and 66.184 s in 2009-11."""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DAY = 86400.; YEAR_MS = 365.25 * DAY * 1e3; UTC2TDB = 65.184
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n)))); out = {}

def fit(E, t, e, deg=1):
    """weighted polynomial in cycle number: T0, eT0, P, eP (days), rate, error, error scaled to the scatter (ms/yr), chi2"""
    E, e = np.asarray(E, float), np.asarray(e, float); i0 = np.argmin(E); t0, E0 = t[i0], E[i0]; P0 = np.polyfit(E - E0, t - t0, 1)[0]
    x = (E - E0) / 1e3; y = (t - t0 - (E - E0) * P0) * DAY; X = np.vander(x, deg + 1, increasing=True); w = X / e[:, None]
    C = np.linalg.inv(w.T @ w); c = C @ (w.T @ (y / e)); chi = float((((y - X @ c) / e)**2).sum()); s = C.diagonal()**.5
    r = dict(T0=t0 + c[0] / DAY, eT0=s[0] / DAY, P=P0 + c[1] / 1e3 / DAY, eP=s[1] / 1e3 / DAY, chi2=chi, n=len(E), E0=int(E0), cov=C)
    if deg == 2: k = 2 / 1e6 / P0 / DAY * YEAR_MS; r.update(rate=k * c[2], err=k * s[2], err_scaled=k * s[2] * max(1, (chi / (len(E) - 3))**.5))
    return r

def change(E, t, e):
    a, b = fit(E, t, e), fit(E, t, e, 2); return dict(rate=b["rate"], err=b["err"], err_scaled=b["err_scaled"], chi2_constant=a["chi2"], chi2_changing=b["chi2"], dBIC=a["chi2"] - b["chi2"] - np.log(len(E)), n=len(E))
say = lambda n, r: print(f"  {n:36s} {r['rate']:+7.2f} +- {r['err']:.2f} ms/yr (+- {r['err_scaled']:.2f} scaled to the scatter), chi2 {r['chi2_constant']:.1f} -> {r['chi2_changing']:.1f}, dBIC {r['dBIC']:+.1f}, n {r['n']}")

# ---- HD 189733 b
R = rows("hd189733_times.csv"); t = np.array([float(r["time_as_used_by_wu2026"]) for r in R]); src = np.array([r["source"] for r in R]); mv = src == "Morvan2020"
e = np.array([float(r["err_s"]) for r in R]); ew = np.array([float(r["err_s_with_wu2026_floor"]) for r in R]); E = np.round((t - 2453702.6073) / 2.218575).astype(int)
S = rows("tess_times.csv"); ts = np.array([float(r["bjd_tdb"]) for r in S]); es = np.array([float(r["err_s"]) for r in S]); sec = np.array([int(r["sector"]) for r in S]); Es = np.round((ts - 2453702.6073) / 2.218575).astype(int)
col = lambda k: np.array([float(r[k]) for r in R if r["source"] == "Morvan2020"])
mo, emo, ag, eag = col("morvan2020_printed"), col("morvan2020_err_s"), col("agol2010_printed_bjd_utc"), col("agol2010_err_s")
d = (mo - ag) * DAY; s = np.hypot(emo, eag)
print("1. Same six transits: Morvan et al. 2020 as printed minus Agol et al. 2010 as printed (BJD in UTC), s:", d.round(1), "median %.1f, mean %.1f" % (np.median(d), d.mean()))
print("   chi2 if both are on UTC %.1f, if Morvan were on TDB %.1f; without the last transit %.1f and %.1f" % (((d / s)**2).sum(), (((d - UTC2TDB) / s)**2).sum(), ((d / s)**2)[:5].sum(), (((d - UTC2TDB) / s)**2)[:5].sum()))
out["morvan_minus_agol_s"] = d.round(1).tolist(); out["chi2_same_clock_and_other_clock"] = [((d / s)**2).sum(), (((d - UTC2TDB) / s)**2).sum()]
rep = t + mv * UTC2TDB / DAY; own = t.copy(); own[mv] = ag + UTC2TDB / DAY
print("2. Straight-line ephemeris from the 37 times of Wu et al. 2026 with their error floors. They print T0 2453702.6073468(439), P 2.218575184(16)")
L = {"as listed": fit(E, t, ew), "six rows +65.184 s": fit(E, rep, ew), "Agol et al. times +65.184 s": fit(E, own, ew), "six rows left out": fit(E[~mv], t[~mv], ew[~mv])}
for n, r in L.items(): print(f"  {n:28s} T0 {r['T0']:.7f} +- {r['eT0']:.7f}  P {r['P']:.9f} +- {r['eP']:.9f}  chi2 {r['chi2']:.1f} | T0 {(r['T0'] - L['as listed']['T0']) * DAY:+.1f} s = {(r['T0'] - L['as listed']['T0']) / L['as listed']['eT0']:+.1f} of its errors, P {(r['P'] - L['as listed']['P']) * DAY * 1e3:+.1f} ms = {(r['P'] - L['as listed']['P']) / L['as listed']['eP']:+.1f}")
out["ephemeris"] = {n: {k: v for k, v in r.items() if k != "cov"} for n, r in L.items()}
EX3, EX4 = (2456194.067619, 2.218574944, 3.4e-5, 3e-8), (2457119.213381, 2.218574947, 3.5e-5, 3e-8)
for n in ("as listed", "six rows +65.184 s", "Agol et al. times +65.184 s"): print(f"  period, {n}, minus ExoClock 2023: {(L[n]['P'] - EX3[1]) * DAY * 1e3:+.1f} ms = {(L[n]['P'] - EX3[1]) / np.hypot(L[n]['eP'], EX3[3]):+.1f} sigma")
print("3. Observed minus predicted, mean over each TESS sector (our timing; sector 81, July and August 2024, is in none of the fits to the Wu list), s")
def miss(T0, P, k):
    r = (ts[k] - T0 - P * np.round((ts[k] - T0) / P)) * DAY; w = es[k]**-2.; m = (r * w).sum() / w.sum(); return m, w.sum()**-.5 * max(1, (((r - m)**2 * w).sum() / (k.sum() - 1))**.5)
out["observed_minus_predicted_s"] = {}
for n, T0, P in (("Wu et al. 2026, as printed", 2453702.6073468, 2.218575184), ("Ivshina & Winn 2022, as printed", 2454632.190460, 2.218575143), ("Wu list, six rows +65.184 s", L["six rows +65.184 s"]["T0"], L["six rows +65.184 s"]["P"]),
                 ("Wu list, Agol times +65.184 s", L["Agol et al. times +65.184 s"]["T0"], L["Agol et al. times +65.184 s"]["P"]), ("Wu list, six rows left out", L["six rows left out"]["T0"], L["six rows left out"]["P"]), ("ExoClock 2023 (Kokori et al.)", *EX3[:2]), ("ExoClock 2026 (Kokori et al.)", *EX4[:2])):
    q = {k: miss(T0, P, sec == k) for k in (41, 54, 81)}; out["observed_minus_predicted_s"][n] = {k: [round(x, 1) for x in v] for k, v in q.items()}
    print(f"  {n:32s}", "  ".join(f"S{k} {a:+6.1f} +- {b:.1f}" for k, (a, b) in q.items()))
for n in ("as listed", "six rows +65.184 s", "Agol et al. times +65.184 s"):
    r = L[n]; v = np.array([1, (Es[sec == 81].mean() - r["E0"]) / 1e3]); print(f"   own error of the line '{n}' in sector 81: {(v @ r['cov'] @ v)**.5:.1f} s")
print(f"   own error of the ExoClock 2023 line in sector 81: {np.hypot(EX3[2], EX3[3] * (ts[sec == 81].mean() - EX3[0]) / EX3[1]) * DAY:.1f} s")
for n in ("six rows +65.184 s", "Agol et al. times +65.184 s"):      # how far the 2026 transits move
    N = np.round((np.array([2461041.5, 2461406.5]) - 2453702.6073) / 2.218575); z = ((L[n]["T0"] - 2453702.6073468) + N * (L[n]["P"] - 2.218575184)) * DAY
    out[f"transits_of_2026_corrected_minus_printed_s, {n}"] = z.round(1).tolist(); print(f"   transits of January and December 2026, {n}, minus the line Wu et al. print: {z[0]:+.1f} and {z[1]:+.1f} s")
KN = np.array([2455189.052491, 2455559.554550]) + 66.184 / DAY; eKN = np.array([3.2e-5, 3.5e-5]) * DAY      # Knutson et al. 2012, Table 1, stated BJD_UTC; in neither fit
print("3b. Two other Spitzer transits (Knutson et al. 2012, stated UTC, put on TDB), observed minus predicted, s; errors", eKN.round(1)); out["knutson2012_observed_minus_predicted_s"] = {}
for n, T0, P in (("Wu et al. 2026, as printed", 2453702.6073468, 2.218575184), *((f"Wu list, {k}", L[k]["T0"], L[k]["P"]) for k in L if k != "as listed")):
    z = (KN - T0 - P * np.round((KN - T0) / P)) * DAY; out["knutson2012_observed_minus_predicted_s"][n] = z.round(1).tolist(); print(f"  {n:36s}", z.round(1))
print("4. Period change")
gr, wa = src == "Winn2007", src == "Wang2024"; out["period_change"] = {}
def lists(tess):
    X = (E[wa], t[wa], e[wa]) if tess == "Wang" else (Es, ts, es)
    for n, k, a, b in (("as listed", mv, t[mv], emo), ("six rows +65.184 s", mv, t[mv] + UTC2TDB / DAY, emo), ("Agol times +65.184 s", mv, ag + UTC2TDB / DAY, eag), ("six rows left out", mv & False, [], [])):
        yield n, np.r_[E[gr], E[k], X[0]], np.r_[t[gr], a, X[1]], np.r_[e[gr], b, X[2]], len(X[0])
for tess, lab in (("Wang", "Wang et al. 2024 list, TESS to 2022"), ("own", "our TESS times, to August 2024")):
    print(" ", lab)
    for n, a, b, c, k in lists(tess): r = change(a, b, c); out["period_change"][f"{lab}; {n}"] = r; say(n, r)
print("  Wang et al. 2024 list, TESS errors times 10**0.5 (they print -8.44 +- 2.44)")
for n, a, b, c, k in lists("Wang"): c = c.copy(); c[-k:] *= 10**.5; r = change(a, b, c); out["period_change"][f"Wang list, wider TESS errors; {n}"] = r; say(n, r)
# do the six rows sit early against space telescopes alone?
j = src == "Wu2026"; g = [(int(Es[sec == k].mean().round()), sec == k) for k in (41, 54, 81)]; P0 = 2.2185749
Tm = lambda n, k: ts[k][0] + np.average(ts[k] - ts[k][0] - (Es[k] - n) * P0, weights=es[k]**-2.)
a = np.r_[[n for n, k in g], E[j]].astype(float); b = np.r_[[Tm(n, k) for n, k in g], t[j]]; c = np.hypot(np.r_[[miss(b0, P0, k)[1] for (n, k), b0 in zip(g, [Tm(n, k) for n, k in g])], e[j]], 3.)
r = fit(a, b, c); f = max(1, r["chi2"] / (len(a) - 2)); X = np.column_stack([np.ones(6), (E[mv] - r["E0"]) / 1e3])
for n, y, q in (("rows as listed", t[mv], emo), ("Agol as printed", ag, eag)):
    z = (y - r["T0"] - (E[mv] - r["E0"]) * r["P"]) * DAY; W = np.linalg.inv(np.diag(q**2 + 25) + f * X @ r["cov"] @ X.T); o = np.ones(6); m, em = o @ W @ z / (o @ W @ o), (o @ W @ o)**-.5
    print(f"  against a line through TESS and JWST alone (3 s added to each): {n} {m:+.0f} +- {em:.0f} s; -65 expected for UTC"); out["against_space_line_s, " + n] = [m, em]

# ---- WASP-12 b
print("5. WASP-12 b, 147 times of the table"); R = rows("wasp12_times.csv"); E = np.array([int(r["epoch"]) for r in R]); t = np.array([float(r["bjd_tdb_as_listed"]) for r in R]); e = np.array([float(r["err_s"]) for r in R]); k = np.array(["2012ApJ...747...82C" in r["source_bibcode"] for r in R])
for n, a in (("as listed", 0), ("two Cowan et al. rows +66.184 s", 66.184)): r = change(E, t + k * a / DAY, e); out["WASP-12 b; " + n] = r; say(n, r)
x = E / 1e3; A = np.c_[np.vander(x, 3), k] / e[:, None]; C = np.linalg.inv(A.T @ A); q = C @ (A.T @ ((t - t[0]) * DAY / e)); print(f"  the two rows sit {q[3]:+.0f} +- {C[3, 3]**.5:.0f} s from the curve through all others"); out["WASP-12 b; two rows off by s"] = [q[3], C[3, 3]**.5]

# ---- WASP-17 b, with the times and the method of the parent entry
print("6. WASP-17 b, list of the parent entry"); R = rows("wasp17_times.csv"); E = np.array([int(r["epoch"]) for r in R]); t = np.array([float(r["bjd_tdb_as_listed"]) for r in R]); e = np.array([float(r["err_s"]) for r in R]); sw = np.array([r["southworth2012_printed"] != "" for r in R]); be = np.array(["1511B" in r["source"] for r in R])
fix = np.array([float(r["southworth2012_printed"] or r["bjd_tdb_as_listed"]) for r in R]); k = np.array([r["source"] != "TESS" or float(r["bjd_tdb_as_listed"]) < 2460230 for r in R]) & np.array([r["source"] not in ("HST", "JWST") for r in R])
print("  listed minus printed, s:", ((t - fix)[sw] * DAY).round(1))
for n, T in (("three rows as listed", t), ("three rows as printed", fix)):
    r = change(E[k], T[k], e[k]); say(n, r); out["WASP-17 b; " + n] = r; r = change(E[k], (T - be * 314 / DAY)[k], e[k]); say(n + ", 2008 time -314 s", r); out["WASP-17 b; " + n + ", 2008 time -314 s"] = r

W = [("HD 189733 b", r["time_as_used_by_wu2026"], r["morvan2020_printed"], "BJD, no clock named", "Morvan et al. 2020, 2020AJ....159..109M", f"{float(r['morvan2020_printed']) + UTC2TDB / DAY:.6f}", f"{float(r['agol2010_printed_bjd_utc']) + UTC2TDB / DAY:.6f}", "on UTC (inferred): add 65.184 s; Agol et al. 2010 value for the same transit in the last column") for r in rows("hd189733_times.csv") if r["source"] == "Morvan2020"]
W += [("WASP-12 b", a, b, "BMJD from the Spitzer keyword BMJD_OBS", "Cowan et al. 2012, 2012ApJ...747...82C", c, "", "on UTC: add 66.184 s") for a, b, c in (("2455518.54070", "55518.0407", "2455518.541466"), ("2455542.55210", "55542.0521", "2455542.552866"))]
W += [("WASP-17 b", r["bjd_tdb_as_listed"], r["southworth2012_printed"], "headed HJD, but on BJD(TDB)", "Southworth et al. 2012, 2012MNRAS.426.1338S", r["southworth2012_printed"], "", "already on TDB: take the 67.4 s off") for r in rows("wasp17_times.csv") if r["southworth2012_printed"]]
with open(os.path.join(HERE, "corrected_rows.csv"), "w", newline="") as g: w = csv.writer(g, lineterminator="\n"); w.writerow("planet,listed_as_bjd_tdb,printed_in_paper,label_in_paper,source,corrected_bjd_tdb,agol2010_bjd_tdb,note".split(",")); w.writerows(W)
print("corrected_rows.csv:", len(W), "rows"); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
