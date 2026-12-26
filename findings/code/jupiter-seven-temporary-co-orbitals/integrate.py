"""Follow the seven asteroids for 1,000 years and print how their angle from Jupiter swings.
A body in step with Jupiter swings back and forth; one that is not runs right round (over 360 degrees).
Needs numpy, astropy, rebound. About a minute. --nojupiter takes Jupiter's pull away as a control."""
import csv, os, sys
import numpy as np, rebound
from astropy.coordinates import get_body_barycentric_posvel
from astropy.time import Time
GM = 0.01720209895 ** 2
MASS = dict(sun=1., mercury=1/6023600, venus=1/408523.71, earth=1/328900.56, mars=1/3098708, jupiter=1/1047.3486,
            saturn=1/3497.898, uranus=1/22902.98, neptune=1/19412.24)
if "--nojupiter" in sys.argv: MASS["jupiter"] = 1e-12
c, s = np.cos(np.radians(23.4392911)), np.sin(np.radians(23.4392911))
ROT = np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
H = os.path.dirname(os.path.abspath(__file__))
for r in csv.DictReader(open(os.path.join(H, "catalog.csv"))):
    t = Time(float(r["epoch_jd_tdb"]), format="jd", scale="tdb")
    sim = rebound.Simulation(); sim.G = GM; sim.integrator = "whfast"; sim.dt = 8.
    for n, m in MASS.items():
        p, v = get_body_barycentric_posvel(n, t)
        p, v = ROT @ p.xyz.to_value("au"), ROT @ v.xyz.to_value("au/d")
        sim.add(m=m, x=p[0], y=p[1], z=p[2], vx=v[0], vy=v[1], vz=v[2])
    q = lambda k: np.radians(float(r[k]))
    sim.add(primary=sim.particles[0], a=float(r["a_au"]), e=float(r["e"]), inc=q("i_deg"), Omega=q("node_deg"), omega=q("peri_deg"), M=q("M_deg"))
    sim.move_to_com(); ang = []
    for k in range(12175):
        sim.integrate(k * 30., exact_finish_time=0)
        S, J, A = sim.particles[0], sim.particles[5], sim.particles[-1]
        ang.append(A.orbit(primary=S).l - J.orbit(primary=S).l)
    a = np.degrees(np.unwrap(ang)); a -= 360 * np.round(a[0] / 360)
    print("%-11s swings from %+5.0f to %+5.0f deg, span %4.0f: %s" % (r["designation"], a.min(), a.max(), a.max() - a.min(), "in step" if a.max() - a.min() < 360 else "not held"), flush=True)
