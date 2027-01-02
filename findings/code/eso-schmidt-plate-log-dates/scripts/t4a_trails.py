"""T4a and T6: measured mid-exposures (Alay-Eddine) and star times (SuperCOSMOS, via Colegrove) against the WFPDB rows"""
from common import *
P = plates("ESO100"); ix = {}
for i, (n, s) in enumerate(zip(P["n"], P["id"])):
    if s.isdigit() and np.isfinite(P["mjd"][i]): ix.setdefault(int(n), i)
rows = []
for r in read("others/alay_eddine_plates.csv"):
    if r["observatory"] != "La Silla": continue
    i = ix.get(int(r["plate"]))
    if i is None: rows.append(dict(plate=r["plate"], verdict="not in WFPDB with a date")); continue
    sep = np.degrees(np.arccos(np.clip(np.sin(np.radians(P["de"][i])) * np.sin(np.radians(float(r["dec"]))) + np.cos(np.radians(P["de"][i])) * np.cos(np.radians(float(r["dec"]))) * np.cos(np.radians(P["ra"][i] - float(r["ra"]))), -1, 1)))
    d = float(r["middle_MJD"]) - P["mjd"][i] - P["day"][i] / 2; e = d - P["h1"][i]
    rows.append(dict(plate=r["plate"], year=int(P["epoch"][i]), listed_start_mjd=round(P["mjd"][i], 5), exposure_min=P["exp"][i] / 60, their_exposure_min=r["exposure_min"], measured_middle_mjd=r["middle_MJD"], middle_from=r["middle_from"], asteroids=r["asteroids"], centre_sep_deg=round(float(sep), 2), measured_minus_listed_days=round(d, 5), minutes_after_h1=round(e * 1440, 1), verdict="h1" if abs(e) <= 30 / 1440 else "listed" if abs(d) <= 30 / 1440 else "neither"))
J = [r for r in rows if "year" in r]; A = [r for r in J if r["verdict"] == "h1"]; x = np.array([r["minutes_after_h1"] for r in A if r["listed_start_mjd"] % 1 < .5 and r["middle_from"] == "asteroids"]); rng = np.random.default_rng(1)
b = np.median(rng.choice(x, (10000, len(x))), 1); ci = [float(q) for q in np.quantile(b, [.005, .995])]; f = len(A) / len(J)
size = "H1b sidereal" if ci[0] <= -3.93 <= ci[1] and not ci[0] <= 0 <= ci[1] else "H1a solar" if ci[0] <= 0 <= ci[1] and not ci[0] <= -3.93 <= ci[1] else "undecided"
print(len(rows), "ESO plates with trails;", len(J), "joined; H1", len(A), "listed", sum(r["verdict"] == "listed" for r in J), "neither", sum(r["verdict"] == "neither" for r in J), "PASS" if f >= .95 else "FAIL", "%.3f" % f)
print("years", {y: sum(r["year"] == y for r in A) for y in sorted({r["year"] for r in J})}); print("minutes after H1a: median %.2f, 99%% %s, n=%d," % (np.median(x), np.round(ci, 2), len(x)), "quartiles", np.quantile(x, [.1, .25, .75, .9]).round(1), size)
for r in J:
    if r["verdict"] != "h1": print("  exception", r)
write("t4a_trails.csv", sorted(J, key=lambda r: int(r["plate"])))
# T6: star time + evening's date -> UT hour of the WFPDB?
lon = SITE["ESO100"][0]; D = []; same = other = 0
for r in read("others/colegrove_eso.csv"):
    i = ix.get(int(r["plate"]))
    if i is None: continue
    h, m = r["star_time"].split(":"); L = (int(h) + int(m) / 60) * 15; d0 = np.floor(P["mjd"][i])
    off = lambda day: (((L - lst(day + P["mjd"][i] % 1, lon) + 180) % 360) - 180) * 4 * SIDEREAL
    D.append((off(d0), off(d0 + P["h1"][i]), P["hour"][i] < 12, r["plate"])); import datetime as dt
    day = (dt.date.fromisoformat(r["archive_day"]) - dt.date(1858, 11, 17)).days; same += day == d0; other += day != d0
q = np.array([d[:2] for d in D if d[2]]); g = np.abs(q[:, 0]) < 30
print("T6:", len(D), "plates in both lists; same day", same, "other day", other, "| star time minus listed UT (min): with the listed day median %.2f (10-90%% %s), with the next day %.2f; within 30 min %d of %d" % (np.median(q[g, 0]), np.quantile(q[g, 0], [.1, .9]).round(2), np.median(q[g, 1]), g.sum(), len(q)))
save("t4a_t6.json", dict(joined=len(J), h1=len(A), share=f, passed=f >= .95, median_min=float(np.median(x)), ci99=ci, n_size=len(x), size=size, t6=dict(n=len(D), same_day=same, other_day=other, median_listed_day=float(np.median(q[g, 0])), median_next_day=float(np.median(q[g, 1])), within30=int(g.sum()), of=len(q))))
