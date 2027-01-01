"""Orbit fits, masses and chart residuals from positions.csv. Needs numpy and scipy; takes under a minute.

    python3 check.py

Each row is the place of Xiangliu from Gonggong at one Hubble visit. Errors run along and across the line between the two, or east and north for
the two published places. An orbit has seven numbers: period, size, eccentricity, three angles, and the longitude at JD 2457000.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).parent
KM_PER_AU, G, EPOCH = 149597870.7, 6.6743e-20*86400.0**2, 56999.5
PUBLISHED = {"prograde": [25.22073, 24021, 0.2908, 83.08, 205.57, 31.99, 109.05],       # Kiss et al. 2019, Table 2
             "retrograde": [25.22385, 24274, 0.2828, 119.14, 294.47, 104.09, 199.15]}
PUBLISHED_MASS, PUBLISHED_ERROR, EXTRA_ERROR = 1.75, 0.07, 0.10                          # 1e21 kg


def place(orbit, row):
    """East and north of Gonggong, mas."""
    days, km, e, *angles = orbit
    inclination, longitude, node, pericentre = np.radians(angles)
    mean = longitude-pericentre+2*np.pi*(row["mjd"]-EPOCH)/days
    mean = (mean+np.pi) % (2*np.pi)-np.pi
    angle = mean+e*np.sin(mean)
    for _ in range(20):
        angle -= (angle-e*np.sin(angle)-mean)/(1-e*np.cos(angle))
    x, y = np.cos(angle)-e, np.sqrt(1-e*e)*np.sin(angle)
    w = pericentre-node
    u, v = x*np.cos(w)-y*np.sin(w), x*np.sin(w)+y*np.cos(w)
    px = u*np.cos(node)-v*np.sin(node)*np.cos(inclination)
    py = u*np.sin(node)+v*np.cos(node)*np.cos(inclination)
    pz = v*np.sin(inclination)
    ra, dec = np.radians([row["ra"], row["dec"]])
    scale = km*np.degrees(1)*3.6e6/(row["distance"]*KM_PER_AU)
    return np.array([-np.sin(ra)*px+np.cos(ra)*py, -np.sin(dec)*(np.cos(ra)*px+np.sin(ra)*py)+np.cos(dec)*pz])*scale


def read():
    rows = []
    with (HERE/"positions.csv").open() as f:
        for r in csv.DictReader(f):
            seen, errors = np.array([float(r["east_mas"]), float(r["north_mas"])]), np.array([float(r["error_1_mas"]), float(r["error_2_mas"])])
            along = seen/np.hypot(*seen)
            axes = np.eye(2) if r["error_axes"] == "east/north" else np.array([along, [-along[1], along[0]]])
            rows.append(dict(date=r["date"], filters=r["filters"], old=r["source"] != "this work", mjd=float(r["mjd_light_left"]), ra=float(r["ra_deg"]),
                             dec=float(r["dec_deg"]), distance=float(r["distance_au"]), seen=seen, whiten=axes/errors[:, None], error=float(np.sqrt(np.mean(errors**2)))))
    return rows


def pulls(orbit, rows):
    return np.concatenate([r["whiten"]@(place(orbit, r)-r["seen"]) for r in rows])


def fit(rows, start, tries=25):
    random, best = np.random.default_rng(1), None
    for k in range(tries):
        first = np.array(start)+(k > 0)*random.normal(0, [0.005, 400, 0.04, 3, 5, 3, 10])
        first[2] = np.clip(first[2], 0.01, 0.9)
        r = least_squares(pulls, first, args=(rows,), x_scale=[1e-3, 300, 0.01, 1, 2, 1, 3], bounds=([22, 1e4, 0, 0, -720, -720, -720], [28, 5e4, 0.95, 180, 720, 720, 720]))
        if best is None or r.cost < best.cost:
            best = r
    errors = np.linalg.inv(best.jac.T@best.jac)
    slope = np.array([-2/best.x[0], 3/best.x[1], 0, 0, 0, 0, 0])
    mass = 4*np.pi**2*best.x[1]**3/(G*best.x[0]**2)/1e21
    return best.x, np.sqrt(np.diag(errors)), 2*best.cost, mass, mass*float(np.sqrt(slope@errors@slope))


if __name__ == "__main__":
    everything = read()
    old, new = [r for r in everything if r["old"]], [r for r in everything if not r["old"] and r["filters"] == "all"]
    rows = old+new
    for sense, start in PUBLISHED.items():
        x, e, chi2, mass, error = fit(rows, start)
        print(f"{sense}: chi2 {chi2:.1f} for {2*len(rows)-7} degrees of freedom, published orbit {np.sum(pulls(start, rows)**2):.0f}; mass {mass:.2f} ± {error:.2f}e21 kg\n"
              f"   period {x[0]:.4f} ± {e[0]:.4f} d, a {x[1]:.0f} ± {e[1]:.0f} km, e {x[2]:.3f} ± {e[2]:.3f}")
        if sense == "prograde":
            ours, full, full_error = x, mass, error
    difference = full-PUBLISHED_MASS
    residuals = np.array([place(ours, r) - r["seen"] for r in rows])
    east, north = np.sqrt(np.mean(residuals**2, axis=0))
    lengths = np.linalg.norm(pulls(ours, rows).reshape(-1, 2), axis=1)
    print(f"RMS east {east:.1f} mas, north {north:.1f} mas. Maximum normalized residual {lengths.max():.2f} on {rows[lengths.argmax()]['date']}")
    print(f"Mass increase {100*difference/PUBLISHED_MASS:.0f}%. Ratios ignoring shared data (not significance estimates): "
          f"{difference/np.hypot(full_error, PUBLISHED_ERROR):.1f} formal, "
          f"{difference/np.sqrt(full_error**2+PUBLISHED_ERROR**2+EXTRA_ERROR**2):.1f} with assumed systematic allowance of 0.10")
    print(f"density {1.74*full/PUBLISHED_MASS:.2f} ± {1.74*full/PUBLISHED_MASS*np.hypot(3*50/1230, np.hypot(full_error, EXTRA_ERROR)/full):.2f} g/cm3 for 1,230 ± 50 km")
    few = PUBLISHED["prograde"]
    cases = {"without 2009 and 2010": new, "2009, 2010 and 2017": [r for r in rows if r["date"] < "2018"]}
    cases |= {f"without {r['date']}": [q for q in rows if q is not r] for r in new}
    single = [r for r in everything if not r["old"] and r["filters"] != "all"]
    cases |= {"F350LP only": old+[r for r in single if r["filters"] == "F350LP"], "F606W and F814W only": old+[r for r in single if r["filters"] != "F350LP"]}
    for name, own in cases.items():
        *_, chi2, mass, error = fit(own, few)
        print(f"{name}: mass {mass:.2f} ± {error:.2f}, chi2 {chi2:.1f} for {2*len(own)-7}")
    with (HERE/"misses.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["visit", "date", "published_orbit_mas", "new_orbit_mas", "error_mas"])
        for k, r in enumerate(rows, 1):
            miss = [float(np.hypot(*(place(o, r)-r["seen"]))) for o in (few, ours)]
            out.writerow([k, r["date"], *(f"{m:.1f}" for m in miss), f"{r['error']:.1f}"])
            print(f"visit {k}, {r['date']}: {miss[0]:.0f} mas from the published orbit, {miss[1]:.0f} from the new one, error {r['error']:.0f}")

    # Keep the true visit number and use a separate coordinate for display.
    with (HERE/"misses.csv").open() as source, (HERE/"plot.csv").open("w", newline="") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(["visit", "date", "orbit", "display_x", "offset_mas", "measurement_error_mas"])
        for row in csv.DictReader(source):
            for label, shift, column in [("Kiss et al. (2019)", -0.14, "published_orbit_mas"),
                                          ("This work", 0.14, "new_orbit_mas")]:
                writer.writerow([row["visit"], row["date"], label, f"{int(row['visit'])+shift:.2f}",
                                 row[column], row["error_mas"]])
