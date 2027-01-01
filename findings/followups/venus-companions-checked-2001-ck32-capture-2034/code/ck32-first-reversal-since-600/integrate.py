"""Joint orbit and A2 draws. Run one of groups 0 through 8 in the work directory."""

import sys
import json
import numpy as np
import reboundx
import orbits as ap
from core import planet, system, add, get
import ctypes as ct
import reboundx.extras as ex

idx = int(sys.argv[1])
moon = idx == 8
o = json.load(open("322756.json"))["orbit"]
c = o["covariance"]
jd = float(c["epoch"])
D = {p["name"]: float(p["value"]) for p in c["elements"]}
D.update(node=D["om"], peri=D["w"], A2=float(o["model_pars"][0]["value"]))
m = np.array([D[k] for k in c["labels"]])
C = np.array(c["data"], float)
sd = np.sqrt(C.diagonal())
L = np.linalg.cholesky(C / sd / sd[:, None])
assert np.allclose((L @ L.T) * sd * sd[:, None], C, rtol=1e-10, atol=1e-26)
# Draw in correlation coordinates to avoid losing the small A2 variance.
samples = np.random.default_rng(20270101).standard_normal((32, 7)) @ L.T * sd + m
if idx == 0:
    np.savetxt(
        "draws.csv",
        np.vstack([m, samples]),
        header=",".join(c["labels"]),
        delimiter=",",
        comments="",
    )
A = np.vstack([m, samples[4 * idx : 4 * idx + 4]])
if moon:
    A = np.vstack([m, m])
    A[1, -1] = 0
e, q, tp, O, w, I, a2 = A.T
a = q / (1 - e)
X, V = ap.kepstate(e, a, *np.deg2rad([I, O, w]), np.sqrt(ap.GMS / a**3) * (jd - tp))
lib = ct.CDLL("./drag.so")


def setup(jd, X, V):
    s = system(jd)
    if moon:
        for k, num in [(3, 399), (9, 301)]:
            x, v = planet(3, jd)
            dx, dv = ap.spkf[3, num].compute_and_differentiate(jd)
            if k == 9:
                s.add(m=0)
            p = s.particles[k]
            p.xyz = x + ap.RE @ dx / ap.AU
            p.vxyz = v + ap.RE @ dv / ap.AU
            p.m = (81.30057 if k == 3 else 1) / 82.30057 / ap.INV[3]
        s.N_active = 10
    add(s, X, V, *planet(10, jd))
    s.move_to_com()
    rx = reboundx.Extras(s)
    gr = rx.load_force("gr_potential")
    rx.add_force(gr)
    gr.params["c"] = 173.1446326742403
    f = rx.create_force("thermal")
    f.force_type = "vel"
    cb = ex.FORCEFUNCPTR(("thermal", lib))
    f._update_accelerations = cb
    rx.add_force(f)
    ct.c_int.in_dll(lib, "offset").value = s.N_active
    (ct.c_double * 100).in_dll(lib, "a2")[: len(a2)] = a2
    return s, rx, cb, f


s, rx, cb, f = setup(jd, X, V)
s.integrate(ap.JD - jd)
x, v = get(s)
d = {z["name"]: np.array([float(z["value"])]) for z in o["elements"]}
X0, V0 = ap.kepstate(d["e"], d["a"], *np.deg2rad([d["i"], d["om"], d["w"], d["ma"]]))
# Transfer the offsets to the published osculating epoch and recenter on solution 64.
X = X0 + (x[s.N_active :] - x[s.N_active])
V = V0 + (v[s.N_active :] - v[s.N_active])
np.savez("init%d" % idx, X=X, V=V, a2=a2)
for sign, years in [(-1, 1520), (1, 2600)]:
    s, rx, cb, f = setup(ap.JD, X, V)
    out = []
    for j in range(5 * years + 1):
        s.integrate(sign * j * 365.25 / 5)
        p = s.particles
        S = p[0]
        l = p[2].orbit(primary=S).l
        out.append([p[k].orbit(primary=S).l - l for k in range(s.N_active, s.N)])
        if j % 1000 == 0 or j == 5 * years:
            np.save("angles%d_%d" % (idx, sign), np.rad2deg(np.unwrap(out, axis=0)))
            print(sign, j // 5, flush=True)
