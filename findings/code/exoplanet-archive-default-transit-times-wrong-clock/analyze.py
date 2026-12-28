#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the CSV files beside it and writes results.json. Needs only numpy.
Not recomputed here: the test with artificial transits (0.7 +- 1.4 s), which needs the light curves; see notes.txt.
Usage: python3 analyze.py"""
import csv, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(x):
    try:
        return float(x)
    except ValueError:
        return float("nan")


def tdb_minus_utc(jd):
    """Seconds: 32.184 plus the leap seconds in force."""
    leap = 32
    for start, n in ((2453736.5, 33), (2454832.5, 34), (2456109.5, 35), (2457204.5, 36), (2457754.5, 37)):
        if jd >= start:
            leap = n
    return 32.184 + leap


def clipped_mean(x, e, k=4.0):
    """Weighted mean after k-sigma clipping; the error is scaled up if the scatter is larger than the errors."""
    x, e = np.asarray(x, float), np.asarray(e, float)
    good = np.ones(len(x), bool)
    for _ in range(30):
        w = e[good] ** -2.0
        m = np.sum(w * x[good]) / w.sum()
        new = np.abs(x - m) < k * e
        if (new == good).all():
            break
        good = new
    w = e[good] ** -2.0
    m = np.sum(w * x[good]) / w.sum()
    chi2 = np.sum(w * (x[good] - m) ** 2) / max(good.sum() - 1, 1)
    return m, np.sqrt(max(chi2, 1.0) / w.sum()), int(good.sum()), chi2


out = {}
rows = read("archive_default_times.csv")
tran = {r["planet"] for r in rows if r["transiting"] == "1"}
T0 = {r["planet"]: num(r["T0"]) for r in rows}
corr = read("corrections.csv")
assert len({r["planet"] for r in corr}) == len(corr) and all(r["planet"] in tran for r in corr)
assert all(abs(T0[r["planet"]] - num(r["archive_T0"])) < 1e-6 for r in corr)
utc = [r for r in corr if r["problem"].startswith("on UTC")]
other = [r for r in corr if not r["problem"].startswith("on UTC")]
kep = [r for r in utc if "Kepler files" in r["problem"]]
said = [r for r in utc if "stated in the paper" in r["problem"]]
mixed = [r for r in utc if "in part" in r["problem"]]
unsettled = [r for r in utc if r["shift_s"] == ""]  # clock not shown for this planet or its paper: no corrected time is given
print(f"default rows with a transit time: {len(rows)}, of these transiting planets: {len(tran)}")
print(f"on UTC without the label saying so: {len(utc)} = {100*len(utc)/len(tran):.1f}% of the transiting planets, {100*len(utc)/len(rows):.1f}% of all rows")
out["default_rows"], out["transiting"], out["on_utc"], out["on_utc_percent"] = len(rows), len(tran), len(utc), round(100 * len(utc) / len(tran), 1)

# the size of each correction is the clock difference on that date
for r in utc:
    if r in mixed or r in unsettled:
        continue
    assert abs(num(r["shift_s"]) - tdb_minus_utc(num(r["archive_T0"]))) < 0.2, r["planet"]
s = [num(r["shift_s"]) for r in utc if r not in mixed and r not in unsettled]
print(f"  size of the correction: {min(s):.1f} to {max(s):.1f} s; for {len(mixed)} planets on mixed clocks {min(num(r['shift_s']) for r in mixed):.0f} to {max(num(r['shift_s']) for r in mixed):.0f} s")
print(f"  not settled: {len(unsettled)}")
out["on_mixed_clocks"], out["not_settled"] = len(mixed), len(unsettled)
out["correction_range_s"] = [min(s), max(s)]
for name, group in (("Kepler files from before the 2013 repair", kep), ("paper says UTC, archive label does not", said), ("paper says UTC, light curves on two clocks", mixed), ("UTC likely, paper silent", [r for r in utc if r not in kep and r not in said and r not in mixed])):
    ev = {}
    for r in group:
        ev[r["evidence"]] = ev.get(r["evidence"], 0) + 1
    print(f"  {name}: {len(group)}  {ev}")
    out[name] = dict(planets=len(group), evidence=ev)
inferred = sum(r["evidence"].startswith("inferred") for r in utc)
print(f"  inferred only: {inferred}")
out["inferred_only"] = inferred
src = {}
for r in kep:
    src[r["source"]] = src.get(r["source"], 0) + 1
print("  largest Kepler sources:", sorted(src.items(), key=lambda a: -a[1])[:4])
out["rowe_2014_rows_on_utc"] = src["Rowe et al. 2014"]
out["rowe_2014_default_rows"] = sum(r["source"] == "Rowe et al. 2014" for r in rows)
err = [(num(r["archive_T0_err_s"]), num(r["shift_s"]) if r["shift_s"] else tdb_minus_utc(num(r["archive_T0"]))) for r in utc]
big = sum(e == e and d > e for e, d in err)
rowe_err = [num(r["archive_T0_err_s"]) for r in kep if r["source"] == "Rowe et al. 2014"]
print(f"  clock error larger than the printed uncertainty: {big} of {len(utc)}; Rowe et al. 2014: {sum(e < 66.184 for e in rowe_err)} of {len(rowe_err)} (median printed uncertainty {np.nanmedian(rowe_err):.0f} s); papers that say UTC, one clock or not tested: {sum(num(r['archive_T0_err_s']) < 65 for r in said)} of {len(said)}")
out["clock_error_exceeds_printed_uncertainty"] = big
out["rowe_median_printed_uncertainty_s"] = round(float(np.nanmedian(rowe_err)))

# Kepler's own light curves: real transit minus listed time
k = [r for r in read("kepler_light_curve_offsets.csv") if r["used_in_average"] == "1"]
out["kepler_check_s"] = {}
print("Kepler light curves (repaired files): real transit minus listed time")
for name in ("Rowe et al. 2014", "Marcy et al. 2014", "Morton et al. 2016"):
    g = [(num(r["offset_s"]), num(r["err_s"])) for r in k if r["source"] == name]
    m, e, n, c = clipped_mean(*zip(*g))
    print(f"  {name}: {m:+.1f} +- {e:.1f} s ({len(g)} planets, chi2/dof {c:.2f}); from 0: {abs(m)/e:.1f} sigma, from 66.2 s: {abs(m-66.184)/e:.1f} sigma")
    out["kepler_check_s"][name] = [round(m, 1), round(e, 1), len(g)]
early = {r["planet"] for r in kep if r["evidence"].startswith("inferred from the date")}
g = []
for r in read("kepler_light_curve_offsets.csv"):
    if r["planet"] in early and r["ttv_flag"] == "0" and r["moving"] == "0" and r["listed_T0_far_off"] == "0":
        g.append((num(r["offset_s"]), np.hypot(num(r["err_s"]), np.nan_to_num(num(r["listed_err_s"])))))
m, e, n, c = clipped_mean(*zip(*g))
print(f"  the planets inferred from the date of the paper: {m:+.1f} +- {e:.1f} s ({len(g)} planets, printed uncertainties included): undecided")
out["kepler_check_s"]["inferred from the date"] = [round(m, 1), round(e, 1), len(g)]
for p in ("Kepler-41 b", "Kepler-77 b", "Kepler-15 b"):
    r = next(r for r in read("kepler_light_curve_offsets.csv") if r["planet"] == p)
    e = np.hypot(num(r["err_s"]), num(r["listed_err_s"]))
    print(f"  {p}: {num(r['offset_s']):+.1f} +- {e:.1f} s (label {r['time_label']})")
    out["kepler_check_s"][p] = [num(r["offset_s"]), round(float(e), 1)]

g = [(num(r["offset_s"]), num(r["err_s"])) for r in k if r["source"] == "Marcy et al. 2014" and r["planet"] != "Kepler-94 b"]
m, e, n, c = clipped_mean(*zip(*g))
print(f"  Marcy et al. 2014 without Kepler-94 b: {m:+.1f} +- {e:.1f} s ({len(g)} planets)")
g = [num(r["offset_s"]) for r in k if r["source"] == "Rowe et al. 2014"]
b = np.random.default_rng(1).choice(g, (4000, len(g)))
print(f"  Rowe et al. 2014, plain median: {np.median(g):+.0f} +- {np.median(b, axis=1).std():.0f} s")

# Kepler's own candidate tables: the same planets in the last table made before and the first made after the repair
g = [(num(r["step_s"]), num(r["err_s"])) for r in read("kepler_tables_step.csv")]
m, e, n, c = clipped_mean(*zip(*g))
print(f"Kepler candidate tables, Q1-Q12 minus Q1-Q8: {m:+.1f} +- {e:.1f} s ({len(g)} candidates, median {np.median([a for a, _ in g]):.1f} s)")
out["kepler_tables_step_s"] = [round(m, 1), round(e, 1), len(g)]
dr = sum(r["source"] == "Rowe et al. 2014" and r["dr25_T0_bjd_tdb"] != "" for r in kep)
print(f"Rowe et al. 2014 planets with a time in the final Kepler table (DR25): {dr}")
out["rowe_with_dr25_time"] = dr

# papers that state UTC: listed time against a line through independent transits
h = [r for r in read("utc_papers_timing.csv") if r["default_row"] == "1"]
x, e, d = (np.array([num(r[c]) for r in h]) for c in ("listed_minus_line_s", "total_err_s", "tdb_minus_utc_s"))
m, er, n, c = clipped_mean(x, e)
print(f"papers that say UTC: listed time minus independent timing {m:+.1f} +- {er:.1f} s ({n} planets); expected {-np.sum(d/e**2)/np.sum(e**-2.):.1f} s for UTC, 0 for TDB")
out["utc_papers_check_s"] = [round(m, 1), round(er, 1), n]
out["utc_papers"] = len(read("papers_stating_utc.csv"))

# the rows that are wrong for other reasons
kinds = {}
for r in other:
    kinds.setdefault(r["problem"], []).append(r["planet"])
print(f"wrong for another reason: {len(other)}; slip made at the archive: {[r['planet'] for r in other if r['entered_at'] == 'archive']}; only likely: {[r['planet'] for r in other if r['evidence'].startswith('likely')]}")
out["slips_made_at_the_archive"] = sum(r["entered_at"] == "archive" for r in other)
for a, b in kinds.items():
    print(f"  {a}: {len(b)}  {', '.join(b)}")
out["wrong_otherwise"] = dict(planets=len(other), kinds={a: len(b) for a, b in kinds.items()})
chk = read("light_curve_checks.csv")
nodip = [r["planet"] for r in chk if abs(num(r["depth_at_listed_ppm"])) < 3 * num(r["err_listed_ppm"]) and num(r["depth_at_corrected_ppm"]) > 5 * num(r["err_corrected_ppm"]) and abs(num(r["offset_from_nearest_transit_h"])) > num(r["duration_used_h"])]
dflt = {r["planet"] for r in chk if r["default_row"] == "1"}
a, b = [p for p in nodip if p in dflt], [p for p in nodip if p not in dflt]
print(f"no dip at the listed time, clear dip at the corrected time: {len(a)} default rows ({', '.join(a)}); {len(b)} other rows ({', '.join(b)})")
out["no_dip_at_listed_time"] = dict(default=a, not_default=b)
out["all_corrected"] = len(corr)
usable = sum(r["corrected_T0"] != "" for r in corr)
print(f"corrected times given: {usable} of {len(corr)}")
out["corrected_times_given"] = usable
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
