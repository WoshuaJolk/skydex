"""Rerun 2025 LP2 fits with Kete 3.3.0, NumPy and Astropy (tested with Python 3.12).
Kete can fetch its standard SPICE kernels on first import. No observations are sent.
'Selected' refers to the exploratory DECam screen, decided after inspection.
Both July Rubin alerts informed initial field selection even when omitted from a fit.
"""
import json
from pathlib import Path
import numpy as np
import kete as k
from astropy.time import Time
from astropy.utils import iers

iers.conf.auto_download = False
data = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf8"))

def propagate(state, jd):
    return k.propagate_n_body([state], float(jd), suppress_errors=False)[0]

def start():
    r = data["jpl_seed"]
    a,e,i,q,node,peri,m,t = [float(r[z]) for z in ("a","e","i","q","om","w","ma","epoch")]
    tp = t - np.radians((m+180)%360-180)*a**1.5/0.01720209895
    elements = k.CometElements(data["target"], t, e, i, q, peri, tp, node)
    return propagate(elements.state, 2460890.5)

def row(r, t, site, ra_sigma, de_sigma, rho=0.):
    observer = k.spice.mpc_code_to_ecliptic(site, t.tdb.jd)
    ra, de = float(r["ra"]), float(r["dec"])
    obs = k.orbit_fitting.Observation.optical(observer, ra, de, ra_sigma, de_sigma,
                                              sigma_corr=rho, time_sigma=0.1)
    return dict(utc=t.utc.isot, jd=t.tdb.jd, obs=obs, site=observer, ra=ra, dec=de, band=r["band"])

def residual(state, r):
    # Observed minus calculated in tangent-plane arcseconds, positive east and north.
    site = r["site"].change_center(0)
    dt = 0.
    for _ in range(4):
        delta = propagate(state,site.jd-dt).change_center(0).pos - site.pos
        dt = delta.r*149597870.7/299792.458/86400.
    return np.array([((r["ra"]-delta.ra+180)%360-180)*np.cos(np.deg2rad(r["dec"])),
                     r["dec"]-delta.dec])*3600

def solve(rows):
    obs = [r["obs"] for r in sorted(rows,key=lambda r:r["jd"])]
    f = k.orbit_fitting.fit_orbit(start(), obs, max_reject_passes=0)
    assert f.converged and len(f.residuals)==len(obs)
    return f

def main():
    # These are fitting weights. The attached input table preserves reported values separately.
    mpc = [row(r,Time(r["obstime"],scale="utc"),r["stn"],max(float(r["rmsra"] or .15),.1),
               max(float(r["rmsdec"] or .15),.1),float(r["rmscorr"] or 0)) for r in data["mpc"]]
    july = [row(r,Time(float(r["midpointMjdTai"]),format="mjd",scale="tai"),"X05",.15,.15)
            for r in data["rubin"]]
    decam = [row(r,Time(r["mjd_utc"],format="mjd",scale="utc"),"W84",.20,.20)
             for r in data["decam"] if "ra" in r]
    selected = [o for o,r in zip(decam,[p for p in data["decam"] if "ra" in p]) if r["included"]]
    june = [r for r in decam if r["utc"].startswith("2026-06-26")]
    assert (len(mpc),len(july),len(selected),len(june)) == (37,2,4,2)
    span = lambda rows: np.ptp([r["jd"] for r in rows])
    full = mpc+selected+july
    assert len(set(x["jd"] for x in full)) == 43
    f = solve(full)
    s = f.state
    rms = np.sqrt(np.mean(np.array(f.residuals)**2))
    print("Arc (days)",span(mpc),span(full),"RMS per coordinate (arcsec)",rms)
    print("Heliocentric ecliptic a, e, i, node, peri, M, n, JD TDB")
    print(s.semi_major,s.eccentricity,s.inclination,s.lon_of_ascending%360,s.peri_arg%360,
          s.mean_anomaly%360,s.mean_motion,s.jd)
    clones = f.uncertain_state.sample(512,seed=42)[0]
    print("Formal local covariance, 16/50/84 percentiles of a (au)",
          np.percentile([p.semi_major for p in clones],[16,50,84]))
    for tag, extra in [("MPC only",[]),("with DECam",selected),
                       ("without May r",[r for r in selected if not (r["utc"][:10]=="2026-05-12" and r["band"]=="r")]),
                       ("without May",[r for r in selected if r["utc"][:7]!="2026-05"])]:
        state = solve(mpc+extra).state
        print("July withheld, radial misses (arcsec)",tag,[float(np.linalg.norm(residual(state,r))) for r in july])
    for label, rows in [("before DECam",mpc+july),
                        ("both June withheld",[r for r in full if r["utc"][:10]!="2026-06-26"]),
                        ("main, first June included",full),("both June included",full+[june[1]])]:
        state = solve(rows).state
        for r in june:
            e,n = residual(state,r)
            print(label,r["utc"],"east north radius (arcsec)",round(e,6),round(n,6),round(np.hypot(e,n),6))
    print("One new UTC date omitted at a time")
    for d in sorted({r["utc"][:10] for r in selected+july}):
        state = solve([r for r in full if r["utc"][:10]!=d]).state
        for r in full:
            if r["utc"][:10]==d:
                print(r["utc"],r["band"],float(np.linalg.norm(residual(state,r))))
    assert abs(rms-.09755)<.001

if __name__=="__main__":
    main()
