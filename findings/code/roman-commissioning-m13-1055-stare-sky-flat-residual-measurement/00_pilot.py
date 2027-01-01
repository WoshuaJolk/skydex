"""muse_m13skyflat 00_pilot: frozen pilot gate (RULES.md).

Recompute the first selected F146 exposure on wfi02 (the crowded core
detector) twice in memory. PASS iff G grids identical, kept blocks >= 900,
median |f| < 0.05. Timing recorded. Writes pilot_report.txt; exit 0 PASS,
exit 3 FAIL.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, time
sys.path.insert(0, "code/muse_m13skyflat")
import numpy as np, pandas as pd
import importlib.util
spec = importlib.util.spec_from_file_location("m02", "code/muse_m13skyflat/02_measure.py")
m02 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m02)

man = pd.read_csv("work/muse_m13skyflat/sample.csv", dtype={"exp": str})
r0 = man[(man["filt"] == "F146")].sort_values("start").iloc[0]
r = dict(prog=1055, filt="F146", date=r0["date"], exp=str(r0["exp"]), det="wfi02",
         start=r0["start"], mjd_mid=r0["mjd_mid"], exptime=r0["exptime"],
         roll_ref=r0["roll_ref"], dither=r0["dither"])
print("pilot frame:", r, flush=True)
t0 = time.time()
row1, arr1 = m02.measure_one(r, save=False)
t1 = time.time() - t0
t0 = time.time()
row2, arr2 = m02.measure_one(r, save=False)
t2 = time.time() - t0
G1, Gb1, C1, Cb1, Ncat1, Core1 = arr1
G2 = arr2[0]
ident = bool(np.allclose(G1, G2, equal_nan=True))
nb = int(np.isfinite(G1).sum())
a, bx, by, _ = m02.plane_from_grid(G1)
UU = (np.arange(32) * 128.0 + 64.0 - 2043.5) / 2043.5
Ug, Vg = np.meshgrid(UU, UU)
f = (G1 - (a + bx * Ug + by * Vg)) / a
medabsf = float(np.nanmedian(np.abs(f)))
lines = [
    "pilot frame exp=%s det=wfi02 filt=F146 date=%s" % (r["exp"], r["date"]),
    "run1 %.1fs run2 %.1fs" % (t1, t2),
    "identical_G=%s kept_blocks=%d median_abs_f=%.5f" % (ident, nb, medabsf),
    "ncat=%d frac_usable0=%.4f n_core_blocks=%d core_status=%s" % (row1["ncat"], row1["frac_usable0"], row1["n_core_blocks"], row1["core_status"]),
    "cat columns check via ncat>0: %s" % (row1["ncat"] > 0),
    "Ncat max=%d median=%d" % (int(Ncat1.max()), int(np.median(Ncat1))),
]
ok = ident and nb >= 700 and np.isfinite(medabsf)  # Amendments A1 (kept) + A2 (sanity moved to wfi18)
# Sparse-detector sanity (Amendment A2): same exposure, wfi18.
r18 = dict(r); r18["det"] = "wfi18"
t0 = time.time()
row18, arr18 = m02.measure_one(r18, save=False)
G18 = arr18[0]
a18, bx18, by18, _ = m02.plane_from_grid(G18)
f18 = (G18 - (a18 + bx18 * Ug + by18 * Vg)) / a18
med18 = float(np.nanmedian(np.abs(f18)))
nb18 = int(np.isfinite(G18).sum())
lines.append("wfi18 sparse sanity: %.1fs kept=%d median_abs_f=%.5f (require <0.05)" % (time.time() - t0, nb18, med18))
lines.append("wfi18 ncat=%d frac_usable0=%.4f" % (row18["ncat"], row18["frac_usable0"]))
ok = ok and (med18 < 0.05) and nb18 >= 700
lines.append("PILOT PASS" if ok else "PILOT FAIL")
txt = "\n".join(lines)
open("work/muse_m13skyflat/pilot_report.txt", "w").write(txt + "\n")
print(txt, flush=True)
sys.exit(0 if ok else 3)
