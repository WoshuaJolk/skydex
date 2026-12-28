"""On which clock are the three WASP-17 b times of Southworth et al. 2012? Needs numpy, scipy, astropy, batman-package. Writes wasp17_clock.json.
Part 1: is the published light curve on TDB? Its first and last stamps are turned back into UT and compared with the paper's observing log.
Part 2: does the light curve, taken as TDB, give the printed transit times? If the printed ones were HJD on UTC, the fit would come out about 67 s later."""
import json, os
import batman, numpy as np
import astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
from astropy.utils import iers
from scipy.optimize import least_squares
iers.conf.auto_download = False
HERE = os.path.dirname(os.path.abspath(__file__)); DAY = 86400.
t, m, e = np.loadtxt(os.path.join(HERE, "wasp17_light_curves.csv"), delimiter=",", skiprows=1).T
night = np.r_[0, np.cumsum(np.diff(t) > .5)]; out = {"log": []}
LOG = [("2011-04-28 03:48", "2011-04-28 10:10", 120), ("2011-05-28 00:58", "2011-05-28 03:55", 120),        # start, end (UT), exposure (s); their Table 1
       ("2011-06-11 23:51", "2011-06-12 06:51", 100), ("2011-06-26 23:32", "2011-06-27 05:54", 100)]
site = EarthLocation.from_geodetic(-70.7403 * u.deg, -29.2567 * u.deg, 2350 * u.m); star = SkyCoord(239.9619 * u.deg, -28.0617 * u.deg)
print("start of the exposure minus the logged minute (0 to 60 s expected)")
for i, (a, b, ex) in enumerate(LOG):
    for lab, x, ref in (("first", t[night == i][0], a), ("last", t[night == i][-1], b)):
        T = Time(ref, scale="utc", location=site); light = T.light_travel_time(star, "barycentric").to_value("s")
        clock = ((T.tdb.jd1 - T.utc.jd1) + (T.tdb.jd2 - T.utc.jd2)) * DAY; d = (x - T.utc.jd1 - T.utc.jd2) * DAY - light - ex / 2
        out["log"].append([lab, ref, round(d - clock), round(d)]); print(f"  {lab:5s} {ref}: {d - clock:+.0f} s if the stamps are TDB, {d:+.0f} s if UTC")
P = 3.7354845; use = []
for x in (2455679.82838, 2455724.65322, 2455739.59522):            # the printed times
    k = abs(t - x) < .3; use.append((x, t[k] - x, m[k], e[k]))
def mag(x, s):
    p = batman.TransitParams(); p.t0 = 0; p.per = P; p.rp, p.a = s[0], s[1]; p.inc = np.degrees(np.arccos(s[2] / s[1])); p.ecc = 0; p.w = 90
    p.limb_dark = "quadratic"; p.u = [s[3], s[4]]; return -2.5 * np.log10(batman.TransitModel(p, x, supersample_factor=3, exp_time=130 / DAY).light_curve(p))
def res(p, D, deg):
    r = []
    for j, (_, x, y, s) in enumerate(D):
        z = (y - mag(x - p[5 + j] / DAY, p[:5])) / s; B = np.vander(x, deg + 1) / s[:, None]; r.append(z - B @ np.linalg.lstsq(B, z, rcond=None)[0])
    return np.concatenate(r + [[(p[3] - .35) / .1, (p[4] - .27) / .1]])
def run(D, deg):
    s = least_squares(res, [.123, 7., .35, .35, .27] + [1.] * len(D), args=(D, deg), x_scale=[.002, .2, .1, .1, .1] + [20.] * len(D), diff_step=1e-4,
                      bounds=([.05, 3, 0, 0, 0] + [-900] * len(D), [.2, 12, 1, 1, 1] + [900] * len(D)))
    q = 2 * s.cost / (sum(len(d[1]) for d in D) - 5 - len(D) * (deg + 2)); C = np.linalg.inv(s.jac.T @ s.jac) * max(1, q); return s.x[5:], np.sqrt(np.diag(C))[5:], C[5:, 5:], q
for deg in (0, 1, 2):
    v, s, C, q = run(use, deg); W = np.linalg.inv(C); one = np.ones(len(v)); mean = one @ W @ v / (one @ W @ one); em = (one @ W @ one)**-.5
    sh = run([(a, b + 67.4 / DAY, c, d) for a, b, c, d in use], deg)[0] - v
    out[f"baseline_degree_{deg}"] = dict(fit_minus_printed_s=v.round(1).tolist(), err_s=s.round(1).tolist(), mean_s=round(mean, 1), mean_err_s=round(em, 1))
    print(f"baseline degree {deg}: fit minus printed {v.round(1)} +- {s.round(1)} s, mean {mean:+.1f} +- {em:.1f} s (reduced chi2 {q:.2f}); stamps moved by 67.4 s are found moved by {sh.round(1)} s")
json.dump(out, open(os.path.join(HERE, "wasp17_clock.json"), "w"), indent=1)
