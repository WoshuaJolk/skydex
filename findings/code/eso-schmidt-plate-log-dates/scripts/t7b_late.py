"""Exploratory, after T7b: the ~7 min offset of MPC times in 1989-91. Is it in the MPC times or in the log? Per plate: exposure, offset; and the star times of the SuperCOSMOS list and the trail fits by year."""
import runpy, io, contextlib, collections
from common import *
b = io.StringIO()
with contextlib.redirect_stdout(b): G = runpy.run_path(os.path.join(HERE, "t7b_minutes.py"))
P = G["P"]; idx = G["idx"]
for r in G["R"]:
    if r[1] >= 1986: i = idx[r[0]]; print(r[0], r[1], "exp %.0f min" % (P["exp"][i] / 60), "offset %.1f" % r[5], "n=%d" % len(G["M"][i][1]), P["object"][i], sorted({round(x[1] + 3.93 - 3.93 * 0, 1) for x in G["M"][i][1]})[:6])
