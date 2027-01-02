"""Added after T4b failed (explanation only, changes no verdict): do the positions behind each exception also fit ANOTHER plate at that plate's H1 date?
Control: the same question for the plates that agree with H1, and for all positions moved by whole days."""
import runpy, io, contextlib
from common import *
with contextlib.redirect_stdout(io.StringIO()): G = runpy.run_path(os.path.join(HERE, "t4b_match.py"))
P, k, obs, rows = G["P"], G["k"], G["obs"], G["rows"]; tol = 5 / 1440
t, ra, de = np.array([o[1:4] for o in obs], float).T; pr, pd, t0, le, h1 = (np.asarray(P[c], float)[k] for c in ("ra", "de", "mjd", "day", "h1"))
near = (np.abs(pd - de[:, None]) < 2.6) & (np.abs((pr - ra[:, None] + 180) % 360 - 180) * np.cos(np.radians(de[:, None])) < 2.6)
on = lambda s, move=0.: near & (t0 + s - tol <= t[:, None] + move) & (t[:, None] + move <= t0 + s + le + tol)      # positions x plates
H = on(h1); col = {str(P["id"][i]): j for j, i in enumerate(k)}; out = []
for r in rows:
    j = col[str(r["plate"])]; mine = on(float(r["shift"]))[:, j]; o = H[mine].copy(); o[:, j] = False
    out.append(dict(plate=str(r["plate"]), shift=int(r["shift"]), ok=bool(r["shift"] == r["expected"]), positions=int(mine.sum()), owned_by_other=int(o.any(1).sum()), others=" ".join(str(P["id"][k[q]]) for q in np.where(o.any(0))[0])))
ex = [r for r in out if not r["ok"]]; good = [r for r in out if r["ok"]]
for r in ex: print(r)
f = lambda R: (sum(r["owned_by_other"] == r["positions"] for r in R), len(R))
print("all positions owned by another plate at its H1 date: exceptions %d of %d; agreeing plates %d of %d" % (f(ex) + f(good)))
n = {s: int(on(h1, s).any(1).sum()) for s in range(-6, 7)}; print("of", len(obs), "positions, on some plate at its H1 date when moved by s days:", n)
save("t4b_why.json", dict(exceptions=ex, exceptions_owned=f(ex), agreeing_owned=f(good), positions=len(obs), positions_on_a_plate_by_move={str(a): b for a, b in n.items()}))
