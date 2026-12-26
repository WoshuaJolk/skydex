"""Integrate Francis-1 and 30 orbit clones for 3 Myr with the four giant planets and
follow the 2:1 resonant angle 2*lambda - lambda_Neptune - varpi. Needs rebound, astropy."""
import json
import os
import numpy as np
import rebound
from astropy.coordinates import get_body_barycentric_posvel
from astropy.time import Time

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "results.json")))
s, C, t0 = np.array(R["state"]), np.array(R["covariance"]), R["epoch_mjd_tdb"]
eps = np.radians(23.4392911)
ROT = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
sim = rebound.Simulation()
sim.G = 0.00029591220828559
for name, m in (("sun", 1.0000060), ("jupiter", 9.5479e-4), ("saturn", 2.8588e-4), ("uranus", 4.3662e-5),
                ("neptune", 5.1514e-5)):
    p, v = get_body_barycentric_posvel(name, Time(t0, format="mjd", scale="tdb"))
    y = np.r_[ROT @ p.xyz.to_value("AU"), ROT @ v.xyz.to_value("AU/d")]
    if name == "sun":
        sun = y
    sim.add(m=m, x=y[0], y=y[1], z=y[2], vx=y[3], vy=y[4], vz=y[5])
clones = np.vstack([s, np.random.default_rng(1).multivariate_normal(s, C, 30, method="eigh")]) + sun
for y in clones:
    sim.add(m=0, x=y[0], y=y[1], z=y[2], vx=y[3], vy=y[4], vz=y[5])
sim.N_active = 5
sim.move_to_com()
sim.integrator = "whfast"
sim.dt = 180.0
ang = []
for t in np.linspace(0, 3e6 * 365.25, 3000):
    sim.integrate(t, exact_finish_time=0)
    o = [sim.particles[i].orbit(primary=sim.particles[0]) for i in range(4, 5 + len(clones))]
    ang.append([np.degrees(2 * (k.M + k.pomega) - (o[0].M + o[0].pomega) - k.pomega) % 360 for k in o[1:]])
ang = np.array(ang)
lo, hi = ang.min(0), ang.max(0)
out = dict(clones=len(clones), librating=int(((lo > 5) & (hi < 355) & (hi - lo < 180)).sum()),
           best_fit_range_deg=[float(lo[0]), float(hi[0])], years=3e6)
json.dump(out, open(os.path.join(HERE, "resonance.json"), "w"), indent=1)
print(out)
