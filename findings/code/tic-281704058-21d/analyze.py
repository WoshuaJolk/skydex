"""Tests of the signal, dip by dip, in both light curves.
usage: python3 analyze.py          reads fit.json and model.csv, writes results.json and dips.csv; takes seconds
Every dip is measured with the shape of model.csv and its own parabola for the light around it (0.45 days to either side). Error of a dip = scatter of the same measurement at all other moments of that sector (never less than the formal error)."""
import json, glob, numpy as np, pandas as pd
from lightcurves import read, mad, hours, STAR
F = json.load(open("fit.json")); S = F["star"]; P, eP = S["period_days"]; T, eT = S["mid_dip_bjd_tdb"]; H = S["length_hours"][0]; M = pd.read_csv("model.csv"); SHAPE = M.loss_ppm.values / M.loss_ppm.max(); DEPTH = float(M.loss_ppm.max())
def shape(x, m): return sum(np.interp((x + o * m) * 24, M.hours.values, SHAPE) for o in (-1 / 3, 0, 1 / 3)) / 3          # x and exposure length m in days
def depth(t, y, m, c):
    """light missing at the moment c in ppm and its formal error for points of error 1; None without enough light in and beside the dip"""
    g = np.abs(t - c) < .45; x = t[g] - c; n = np.abs(x) < H / 48
    if n.sum() * m < .6 * H / 24 or ((x < -H / 48).sum() * m < .1) or ((x > H / 48).sum() * m < .1): return None
    A = np.c_[np.ones(len(x)), x, x * x, -shape(x, m)]; C = np.linalg.inv(A.T @ A); return float((C @ A.T @ y[g])[3] * 1e6), float(C[3, 3]**.5 * 1e6), int(n.sum())
def run(kind):
    """depth at every ten minutes of every sector, and the dips"""
    L = read(kind, dips=(P, T, H)); D, R = [], []
    for s, d in L.groupby("sector"):
        t, y, m, e = d.t.values, d.y.values, d.minutes.iloc[0] / 1440, d.e.iloc[0]; c = np.arange(t[0], t[-1], 1 / 144); v = [(x, depth(t, y, m, x)) for x in c]; v = np.array([(x, q[0], q[1] * e) for x, q in v if q]); far = np.abs(hours(v[:, 0], P, T)) > 1.5 * H + 1; f = max(1., mad(v[far, 1] / v[far, 2])); D += [(int(s), x, q, w * f) for x, q, w in v]
        for n in range(int(np.ceil((t[0] - T) / P)), int(np.floor((t[-1] - T) / P)) + 1):
            c = T + n * P; q = depth(t, y, m, c)
            if q is None: continue
            z = np.arange(-1.5, 1.501, .02); g = np.abs(t - c) < .45; x = t[g] - c; ok = np.ones(len(x), bool); X = []
            for h in z: A = np.c_[np.ones(len(x)), x, x * x, -shape(x - h / 24, m)]; X.append((((y[g] - A @ np.linalg.lstsq(A, y[g], rcond=None)[0]) / (e * f))**2).sum())
            X = np.array(X); k = int(X.argmin()); near = np.flatnonzero(X < X[k] + 1); R.append(dict(light=kind, cycle=n, sector=int(s), predicted_bjd_tdb=round(c, 4), measured_bjd_tdb=round(c + z[k] / 24, 4), time_error_days=round(max(z[near[-1]] - z[near[0]], .04) / 48, 4), loss_ppm=round(q[0]), error_ppm=round(q[1] * e * f), points=q[2]))
    return np.array(D), pd.DataFrame(R)
def mean(v, e): w = 1 / np.asarray(e, float)**2; return float((w * v).sum() / w.sum()), float(w.sum()**-.5)
def pair(x): return [round(x[0]), round(x[1])]
def at(D, phase):
    """mean depth at one phase of the orbit over all cycles that are covered there"""
    c = np.round((D[:, 1] - T) / P - phase); h = np.abs(D[:, 1] - T - (c + phase) * P); k = [np.flatnonzero(c == n)[h[c == n].argmin()] for n in np.unique(c[h < 1 / 288 + 1e-6])]; k = [i for i in k if h[i] < 1 / 288 + 1e-6]; return (*mean(D[k, 2], D[k, 3]), len(k)) if len(k) else (np.nan, np.nan, 0)
def line(q):
    """straight line through the measured times: middle, period and their errors at cycle 0, chi2"""
    n = q.cycle.values.astype(float); t, e = q.measured_bjd_tdb.values - T - n * P, q.time_error_days.values; A = np.c_[np.ones(len(n)), n] / e[:, None]; C = np.linalg.inv(A.T @ A); b = C @ A.T @ (t / e); return b, C, float((((t - b[0] - b[1] * n) / e)**2).sum())
if __name__ == "__main__":
    R = dict(period_days=[P, eP], mid_dip_bjd_tdb=[T, eT], length_hours=H); A = []
    for kind in ("light_curve", "image_light"):
        if not glob.glob(kind + "_s*.csv"): continue
        D, q = run(kind); A.append(q); v, e = q.loss_ppm.values, q.error_ppm.values; o = dict(dips=len(q), depth_in_the_middle_ppm=pair(mean(v, e)), sigma=round(mean(v, e)[0] / mean(v, e)[1], 1), all_dips_equal_chi2=[round(float((((v - mean(v, e)[0]) / e)**2).sum()), 1), len(q) - 1])
        for name, g in (("odd", q.cycle % 2 == 1), ("even", q.cycle % 2 == 0)): o[name + "_dips_ppm"] = pair(mean(v[g], e[g])) if g.any() else None
        h = np.arange(0, 1, min(.25 * H / 24 / P, .002)); far = h[np.abs((h + .5) % 1 - .5) * P * 24 > 1.5 * H + 1]; Q = np.array([at(D, x) for x in far]); ok = Q[:, 2] >= 3; z = Q[ok, 0] / Q[ok, 1]; o["halfway_ppm"] = [*pair(at(D, .5)), at(D, .5)[2]] if at(D, .5)[2] else None
        c = np.round((D[:, 1] - T) / P - .5); h = np.abs(D[:, 1] - T - (c + .5) * P); L = []                                              # the moments halfway between the dips, one by one
        for n in np.unique(c[h < 1 / 144]): i = np.flatnonzero(c == n)[h[c == n].argmin()]; L.append(dict(sector=int(D[i, 0]), bjd_tdb=round(float(T + (n + .5) * P), 3), loss_ppm=pair(D[i, 2:4])))
        o["halfway_one_by_one"] = L
        o["other_phases"] = dict(number_with_3_or_more_moments=int(ok.sum()), highest_sigma=round(float(z.max()), 1), at_phase=round(float(far[ok][z.argmax()]), 3), scatter_sigma=round(float(mad(z)), 2)); b, C, x2 = line(q); o["line_through_the_times"] = dict(period_days=[round(P + b[1], 6), round(C[1, 1]**.5, 6)], mid_dip_bjd_tdb=[round(T + b[0], 4), round(C[0, 0]**.5, 4)], chi2=round(x2, 1), degrees_of_freedom=len(q) - 2)
        k = np.abs(hours(D[:, 1], P, T)) > 1.5 * H + 1; X = D[k][np.argsort(-D[k, 2] / D[k, 3])]; L = []                                     # the strongest dips of the same shape at all other moments
        for x in X:
            if all(abs(x[1] - y[1]) > H / 12 for y in L): L.append(x)
            if len(L) == 5: break
        o["strongest_dips_elsewhere"] = [dict(sector=int(x[0]), bjd_tdb=round(x[1] + 2457000 * (x[1] < 1e6), 2), loss_ppm=round(x[2]), sigma=round(x[2] / x[3], 1)) for x in L]; o["days_of_light_searched_for_them"] = round(len(X) / 144)
        old, new = q[q.sector < 100], q[q.sector >= 100]
        if len(old) > 2 and len(new):
            b, C, _ = line(old); o["later_dips_predicted_by_sectors_before_100"] = dict(period_from_the_older_sectors=[round(P + b[1], 5), round(C[1, 1]**.5, 5)], dips=[dict(sector=int(r.sector), predicted=round(T + b[0] + (P + b[1]) * r.cycle, 4), error=round(float((C[0, 0] + 2 * r.cycle * C[0, 1] + r.cycle**2 * C[1, 1])**.5), 4), measured=r.measured_bjd_tdb, measured_error=r.time_error_days, loss_ppm=[r.loss_ppm, r.error_ppm]) for r in new.itertuples()], together_ppm=pair(mean(new.loss_ppm, new.error_ppm)))
        R[kind] = o
    pd.concat(A).to_csv("dips.csv", index=False)
    try:                                                         # next dips as seen from the Earth
        from astropy.time import Time; from astropy.coordinates import SkyCoord, EarthLocation; import astropy.units as u
        n = np.arange(int(np.ceil((2461406.5 - T) / P)), int(np.ceil((2461406.5 - T) / P)) + 8); t = Time(T + n * P, format="jd", scale="tdb", location=EarthLocation.from_geocentric(0, 0, 0, unit=u.m)); t = t - t.light_travel_time(SkyCoord(STAR["ra"], STAR["dec"], unit="deg")); R["next_dips_utc"] = [x[:16] for x in t.utc.iso]; R["next_dips_error_minutes"] = round(float(((eT**2 + (n[0] * eP)**2)**.5) * 1440))
    except ImportError: pass
    json.dump(R, open("results.json", "w"), indent=1); print(json.dumps(R, indent=1)); print(pd.concat(A).to_string(index=False))
