from read import *
import rebound, functools
from jplephem.spk import SPK
from scipy.interpolate import CubicHermiteSpline
from pathlib import Path
import os

au = 149597870.7
k = SPK.open(os.environ.get("KERNEL", "de440s.bsp"))
masses = {
    10: 132712440041.27942,
    1: 22031.86855,
    2: 324858.592,
    399: 398600.435507,
    301: 4902.800118,
    4: 42828.375816,
    5: 126712764.1,
    6: 37940584.84,
    7: 5794556.4,
    8: 6836527.1,
}


@functools.lru_cache(maxsize=400)
def base(epoch):
    s = rebound.Simulation()
    s.G = masses[10] * 86400**2 / au**3
    eps = np.radians(23.439291111)
    c = np.cos(eps)
    z = np.sin(eps)
    rot = np.array([[1, 0, 0], [0, c, z], [0, -z, c]])
    for id, m in masses.items():
        if id <= 10:
            p, v = k[0, id].compute_and_differentiate(epoch)
        else:
            p, v = np.array(k[0, 3].compute_and_differentiate(epoch)) + np.array(
                k[3, id].compute_and_differentiate(epoch)
            )
        x, y, u = rot @ p / au
        vx, vy, vz = rot @ v / au
        s.add(m=m / masses[10], x=x, y=y, z=u, vx=vx, vy=vy, vz=vz)
    s.integrator = "ias15"
    s.ri_ias15.epsilon = 1e-9
    return s


def run(i):
    r = d.iloc[i]
    s = base(float(r.epoch)).copy()
    s.add(
        primary=s.particles[0],
        a=r.q / (1 - r.e),
        e=r.e,
        inc=np.deg2rad(r.i),
        Omega=np.deg2rad(r.om),
        omega=np.deg2rad(r.w),
        T=r.tp - r.epoch,
    )
    t = r["dt"]
    da = np.clip(0.007 * au / 86400 / r.v_rel, 0.3, 4.0)
    knots = np.unique(
        np.r_[np.linspace(-da, da, 37), np.linspace(-0.06, 0.06, 13), 0.0]
    )
    if t < 0:
        knots = knots[::-1]
    rows = []
    for dt in knots:
        s.integrate(t + dt)
        ps = s.particles
        p = ps[-1] - ps[3]
        e = ps[3] - ps[0]
        rows.append([*p.xyz, *p.vxyz, *e.xyz, *e.vxyz])
    if t < 0:
        rows.reverse()
        knots = knots[::-1]
    val = np.array(rows) * au
    tt = np.linspace(-da, da, int(da * 3000) + 1)
    v = CubicHermiteSpline(knots, val[:, :3], val[:, 3:6])(tt)
    u = CubicHermiteSpline(knots, val[:, 6:9], val[:, 9:12])(tt)
    u = u / np.linalg.norm(u, axis=1)[:, None]
    l = np.sum(v * u, axis=1)
    impact = np.linalg.norm(v - u * l[:, None], axis=1)
    obj = impact - 0.00466 * l + np.maximum(-l, 0) * 10
    idx = np.argmin(obj)
    q = np.argmin(np.abs(tt))
    return [
        i,
        r.des,
        r.cd,
        r.jd + tt[idx],
        round(impact[idx], 1),
        round(l[idx], 1),
        round(obj[idx], 1),
        round(np.linalg.norm(v[q]) - r.dist * au, 1),
        r.H,
        r["dt"],
    ]


if __name__ == "__main__":
    import csv

    with open("scan.csv", "w") as f:
        w = csv.writer(f)
        w.writerow("idx des date jd off proj limit error H age".split())
        for n, i in enumerate(d.dt.abs().sort_values().index):
            a1 = run(i)
            w.writerow(a1)
            if n % 50 == 0 or a1[6] < 8000:
                print(n, a1[1:3], a1[4:8], flush=True)
                f.flush()
