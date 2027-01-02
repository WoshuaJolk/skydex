"""T7b: MPC times of code 809 minus the middle of the exposure, with the steps model and with one sidereal day only. One value per plate (median of its positions)."""
import runpy, io, contextlib, datetime as dt, collections
from common import *
with contextlib.redirect_stdout(io.StringIO()): G = runpy.run_path(os.path.join(HERE, "t4b_match.py"))
P, M, rows = G["P"], G["M"], G["rows"]; idx = {str(P["id"][i]): i for i in M}; R = []
for r in rows:
    if r["shift"] != r["expected"]: continue
    i = idx[str(r["plate"])]; d = dt.date(1858, 11, 17) + dt.timedelta(days=int(P["mjd"][i] + 1e-6)); L = float(lst(P["mjd"][i], -70.73)); st = int(L + 70.73 >= 360) - (d.month in (4, 9)) - 31 * ((d.month, d.day) == (1, 31))
    m = float(np.median([x[1] for x in M[i][r["shift"]]])); late = r["listed_hour"] < 12      # minutes after listed middle + whole day
    R.append((str(r["plate"]), d.year, st, m, m + 3.9318 * late, m - (st - late) * 3.9318))
mad = lambda v: 1.4826 * np.median(np.abs(v - np.median(v))); a = np.array([r[3:] for r in R]); o = {}
for j, n in enumerate(("solar day", "sidereal day", "with steps")): o[n] = dict(median=round(float(np.median(a[:, j])), 2), scatter=round(float(mad(a[:, j])), 2)); print(n, o[n])
for s in sorted({r[2] for r in R}): v = [r[4] for r in R if r[2] == s]; print("  step", s, len(v), "median after one sidereal day", round(np.median(v), 2))
for y in sorted({r[1] for r in R}): v = [r[5] for r in R if r[1] == y]; print("  year", y, len(v), "median with steps", round(np.median(v), 2))
A, B = o["sidereal day"], o["with steps"]; ok = B["scatter"] < A["scatter"] or abs(B["median"]) < abs(A["median"]); print("T7b", "PASS" if ok else "FAIL"); save("t7b_minutes.json", dict(n=len(R), **o, passed=bool(ok)))
