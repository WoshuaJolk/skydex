"""V0739 Pup: pulse delay by six methods, orbit size from timing and velocities, brightness of a blend.

    python analysis.py    # numpy, scipy; about a minute; reads only tables in this repository

Method names in windows.csv: template = shift of an eight-harmonic template in windows of 3 or 4 pulsation cycles;
first = phase of the first harmonic in pieces of 1 day, 4 cycles or 1.5 days. The two velocity tables come from the
same 40 Gaia visits, so they are fitted separately and never combined.
Main-sequence colors and bolometric corrections: E. Mamajek, table version 2022.04.16.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, least_squares

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
PARENT = "binary-evolution-pulsators-gaia-dr4"
P1, PORB, DAY, C, T0 = 0.33571210277, 20.235, 86400.0, 299792.458, 936.875  # T0: J2017.5 in BTJD
F1 = 1 / P1
PAIR = {8: 7, 35: 34, 62: 61, 89: 88}  # consecutive sectors share one line
WIDTH = {"template_4cyc_pair": 4 * P1, "template_4cyc": 4 * P1, "template_3cyc": 3 * P1, "first_1d": 1.0, "first_4cyc": 4 * P1, "first_1.5d": 1.5}
trig = lambda x: [np.cos(x), np.sin(x)]
rows = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))


def wls(A,y,w):
    """weighted least squares with a very small ridge"""
    AtW=(A*w[:,None]).T; M=AtW@A; M[np.diag_indices_from(M)]*=1+1e-9; M[np.diag_indices_from(M)]+=1e-9
    return np.linalg.solve(M,AtW@y)


def sine(R, sectors=None, pair=False, width=None):
    """semi-amplitude and error of the delay at the orbital period, with a free line per sector or per pair"""
    if sectors:
        R = R[np.isin(R[:, 1], sectors)]
    t, s, y, e = R.T
    b = np.array([PAIR.get(int(i), int(i)) for i in s]) if pair else s
    B = []
    for g in np.unique(b):
        k = b == g
        B += [k * 1.0, k * (t - t[k].mean())]
    A = np.column_stack(B + trig(2 * np.pi * t / PORB))
    w = 1 / np.hypot(e, 12) ** 2
    ok = np.ones(len(t), bool)
    for _ in range(4):
        c = wls(A[ok], y[ok], w[ok])
        r = y - A @ c
        ok = abs(r) < 4 * 1.4826 * np.median(abs(r[ok]))
    C = np.linalg.inv((A[ok] * w[ok][:, None]).T @ A[ok]) * (w[ok] * r[ok] ** 2).sum() / (ok.sum() - A.shape[1])
    q = 1 / np.sinc(width / PORB) if width else 1  # averaging over a window lowers the amplitude slightly
    return [float(np.hypot(*c[-2:]) * q), float(np.sqrt((C[-1, -1] + C[-2, -2]) / 2) * q), float(r[ok].std())]


def curves(t, P, ph, h, k):
    """velocity and delay (s) for K = 1 km/s; ph is the mean longitude at J2017.5, h = e cos w, k = e sin w"""
    e, w = np.hypot(h, k), np.arctan2(k, h)
    M = 2 * np.pi * t / P + ph - w
    E = M + e * np.sin(M)
    for _ in range(40):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    size = P * DAY / 2 / np.pi / C * np.sqrt(1 - e * e)
    return np.cos(nu + w) + e * np.cos(w), size * (1 - e * e) / (1 + e * np.cos(nu)) * np.sin(nu + w)


def fit(tv, v, sv, T, st, ecc=False, mode="one"):
    """mode: 'v' velocities only, 't' delays only, 'one' both with one size, 'two' both with a free size each"""
    Av = np.column_stack([np.ones(len(tv))] + [f(2 * np.pi * j * tv / P1) for j in (1, 2) for f in (np.sin, np.cos)])
    Qv, _ = np.linalg.qr(Av)
    tt, y = T[:, 0] - T0, T[:, 2]
    w = 1 / np.hypot(T[:, 3], st)
    b = np.array([PAIR.get(int(i), int(i)) for i in T[:, 1]])
    Qt, _ = np.linalg.qr(np.column_stack([q for g in np.unique(b) for q in ((b == g) * w, (b == g) * (tt - tt[b == g].mean()) * w)]))

    def res(q):
        h, k = (q[3], q[4]) if ecc else (0.0, 0.0)
        r = []
        if mode != "t":
            z = v - q[2] * curves(tv, q[0], q[1], h, k)[0]
            r.append((z - Qv @ (Qv.T @ z)) / sv)
        if mode != "v":
            z = (y - q[-1 if mode == "two" else 2] * curves(tt, q[0], q[1], h, k)[1]) * w
            r.append(np.clip(z - Qt @ (Qt.T @ z), -5, 5))
        return np.concatenate(r)

    n = 3 + 2 * ecc + (mode == "two")
    lo = [20.1, -10, 0] + [-0.6, -0.6] * ecc + [0] * (mode == "two")
    hi = [20.37, 10, 200] + [0.6, 0.6] * ecc + [200] * (mode == "two")
    best = None
    for P0 in (20.22, 20.233, 20.25):
        for ph in np.arange(-3, 3.2, 1.0):
            for s in ((0.05, 0.05), (-0.1, 0.1)) if ecc else ((),):
                o = least_squares(res, [P0, ph, 45.0, *s] + [45.0] * (mode == "two"), bounds=(lo, hi), x_scale=[0.002, 0.2, 5] + [0.1, 0.1] * ecc + [5] * (mode == "two"))
                if best is None or o.cost < best.cost:
                    best = o
    cv = np.linalg.pinv(best.jac.T @ best.jac)
    d = dict(chi2=float(2 * best.cost), n_par=n, P=float(best.x[0]), eP=float(cv[0, 0] ** 0.5), phase=float(best.x[1] / 2 / np.pi), ephase=float(cv[1, 1] ** 0.5 / 2 / np.pi), K=float(best.x[2]), eK=float(cv[2, 2] ** 0.5))
    if ecc:
        d.update(e=float(np.hypot(*best.x[3:5])), ee=float(np.sqrt((cv[3, 3] + cv[4, 4]) / 2)))
    if mode == "two":
        d.update(K_timing=float(best.x[-1]), eK_timing=float(cv[-1, -1] ** 0.5))
    return d


def windows(method, tag):
    m = "template_4cyc_pair" if method == "template_4cyc" else method
    return np.array([[float(r[k]) for k in ("btjd", "sector", "shift_s", "err_s")] for r in rows(HERE / "windows.csv") if r["method"] == m and r["extra_mode"] == tag])


def velocities():
    a = [r for r in rows(ROOT / "findings/code" / PARENT / "velocities.csv") if r["gaia_dr4_id"] == "5535693054726123136"]
    b = [r for r in rows(ROOT / "findings/followups" / PARENT / "code/combination-peaks-and-early-tess-delays/velocities_new.csv") if r["target"] == "pup"]
    dr4 = np.array([(float(r["days_from_j2017p5"]), float(r["rv_kms"])) for r in a]).T
    new = np.array([(float(r["t_day"]), float(r["velocity_peak"])) for r in b]).T
    return dr4, new


def companion(f, m1):
    """least companion mass for mass function f, and Roche-lobe radius of the pulsator (Eggleton)"""
    m2 = brentq(lambda m: m**3 / (m1 + m) ** 2 - f, 0.01, 20)
    q = (m1 / m2) ** (1 / 3)
    a = 4.2083 * ((m1 + m2) * PORB**2) ** (1 / 3)
    return m2, a * 0.49 * q * q / (0.6 * q * q + np.log(1 + q))


def timing():
    print("1. DELAY (semi-amplitude at 20.235 d, s)      extra mode kept    removed")
    val = []
    for n, w in WIDTH.items():
        r = [sine(windows(n, tag), None, n.endswith("pair"), w) for tag in ("kept", "removed")]
        val.append(r[1][0])
        print("   %-22s %22.1f +- %.1f %10.1f +- %.1f" % (n, *r[0][:2], *r[1][:2]))
    print("   range with the extra mode removed: %.1f-%.1f s" % (min(val), max(val)))
    T = np.array([(float(r["days_from_j2017p5"]) + T0, int(r["sector"]), float(r["pulsation_phase_s"]), 0) for r in rows(ROOT / "findings/code" / PARENT / "tess_timing.csv") if r["gaia_dr4_id"] == "5535693054726123136"])
    print("   the parent's own table, same sine fit: %.1f +- %.1f s" % tuple(sine(T, width=1.0)[:2]))
    for star, f, x in (("V0739 Pup", F1, 0.6834), ("V1047 Cas", 1 / 0.334406, 0.682)):
        b = f * (1 - x)
        print("   %s: beat %.3f c/d; seen once per window it looks like %s" % (star, b, ", ".join("%.1f d (%s)" % (1 / abs(b - round(b * w) / w), n) for n, w in (("1 d", 1.0), ("3 cycles", 3 / f), ("4 cycles", 4 / f), ("1.5 d", 1.5)))))


def orbit():
    dr4, new = velocities()
    i = np.argmin(dr4[1])
    print("\n2. ORBIT. Visit at day %.2f: DR4 %.0f km/s, remeasured spectrum %+.0f km/s" % (dr4[0, i], dr4[1, i], new[1, np.argmin(abs(new[0] - dr4[0, i]))]))
    T = windows("template_4cyc_pair", "removed")
    st = 7.0
    for _ in range(6):
        st *= (fit(*new, 25.0, T, st, False, "t")["chi2"] / (len(T) - 11)) ** 0.8
    for ecc in (False, True):
        for name, (tv, v) in (("DR4, all visits", dr4), ("DR4 without it", np.delete(dr4, i, 1)), ("remeasured", new)):
            sv = 25.0
            for _ in range(2):
                r = fit(tv, v, sv, T, st, ecc, "v")
                sv *= np.sqrt(r["chi2"] / (len(v) - 5 - r["n_par"]))
            r, one, two = (fit(tv, v, sv, T, st, ecc, m) for m in ("v", "one", "two"))
            e = " e(joint) %.2f +- %.2f" % (one["e"], one["ee"]) if ecc else ""
            print("   %-10s %-16s velocities: K %.1f +- %.1f, scatter %.0f km/s; timing K %.1f +- %.1f; one size costs chi2 %.1f%s" % ("eccentric" if ecc else "circular", name, r["K"], r["eK"], sv, two["K_timing"], two["eK_timing"], one["chi2"] - two["chi2"], e))
    for lab, K in (("timing", 36.6), ("DR4 without the visit", 50.7)):
        f = 1.0361e-7 * K**3 * PORB
        print("   circular, %s: K %.1f km/s, mass function %.3f; least companion / Roche radius: " % (lab, K, f) + "; ".join("%.2f Msun / %.1f Rsun for a %.2f Msun pulsator" % (*companion(f, m), m) for m in (0.25, 0.65)))


def brightness():
    rng = np.random.default_rng(11)
    N = 200_000
    G, BPRP, PLX, EPLX, P = 11.699493, 11.780771 - 11.534607, 0.6306, 0.0056, 0.335712
    PTP = (0.36015996 / 0.27688894, 0.0147)  # Gaia DR4 peak-to-peak BP / RP and its error
    # Teff, BP-RP, G-V, BC_V
    T = np.array([[6350, 0.640, -0.13, -0.03], [6550, 0.587, -0.11, -0.02], [6820, 0.490, -0.08, -0.005], [7020, 0.434, -0.07, 0.005], [7220, 0.377, -0.06, 0.01],
                  [7400, 0.327, -0.05, 0.02], [7760, 0.263, -0.03, 0.01], [8100, 0.194, -0.015, 0.0], [8600, 0.110, -0.005, -0.04], [9300, 0.005, 0.01, -0.14],
                  [9700, -0.037, 0.015, -0.21], [10400, -0.087, 0.017, -0.36], [10700, -0.120, 0.018, -0.42], [12300, -0.16, 0.016, -0.73], [14000, -0.21, 0.012, -1.05]])
    color = lambda t: np.interp(t, T[:, 0], T[:, 1])
    bcg = lambda t: np.interp(t, T[:, 0], T[:, 3] - T[:, 2])
    Q = {"fundamental": 0.033, "first overtone": 0.0252}
    KG = 1.9  # A_G / E(BP-RP), as in the Wesenheit index used by Skydex
    pct = lambda x: [float(q) for q in np.percentile(x, [2.5, 16, 50, 84, 97.5])]
    mod = 5 * np.log10(rng.normal(PLX, EPLX, N) / 100)
    out = {}

    # 1. all the light from one pulsator of 2 Msun: predicted against observed magnitude
    t1 = rng.uniform(6400, 7800, N)
    for m, q in Q.items():
        R = (2 * (P / (q * rng.normal(1, 0.05, N))) ** 2) ** (1 / 3)
        MG = 4.74 - 2.5 * np.log10(R**2 * (t1 / 5772) ** 4) - bcg(t1)
        AG = KG * (BPRP - color(t1))
        out[f"2 Msun, {m}, single star"] = dict(R=pct(R), M_G_predicted=pct(MG), A_G_needed=pct(G + mod - MG), A_G_from_color=pct(AG), too_faint_mag=pct(G + mod - np.maximum(AG, 0) - MG))
    out["M_G_no_extinction"] = pct(G + mod)

    # 2. two stars
    ratio0 = rng.normal(1.63, 0.07, N)  # intrinsic amplitude ratio: median and robust scatter of bright RRc stars
    r = rng.normal(*PTP, N) / ratio0  # = share of the pulsator in BP / share in RP
    t2 = rng.uniform(8500, 14000, N)
    g = 10 ** (0.4 * (color(t1) - color(t2)))  # (F2/F1)_BP / (F2/F1)_RP
    x = (1 - r) / (r * g - 1)  # F2/F1 in RP
    ok = (r < 1) & (x > 0) & (x < 20)
    xg = x * np.sqrt(g)
    c0 = color(t1) - 2.5 * np.log10((1 + x * g) / (1 + x))
    AG = KG * (BPRP - c0)
    phys = ok & (AG > -0.05)
    Mg = G + mod - np.clip(AG, 0, None) + 2.5 * np.log10(1 + xg)
    L = 10 ** (-0.4 * (Mg + bcg(t1) - 4.74))
    R = np.sqrt(L) * (5772 / t1) ** 2
    Mg2 = G + mod - np.clip(AG, 0, None) + 2.5 * np.log10(1 + 1 / xg)
    two = dict(kept=float(phys.mean()), pulsator_share_G=pct(1 / (1 + xg[phys])), A_G=pct(AG[phys]), M_G_pulsator=pct(Mg[phys]), M_G_companion=pct(Mg2[phys]), R_pulsator=pct(R[phys]), T_companion=pct(t2[phys]))
    for m, q in Q.items():
        M = R**3 * (q * rng.normal(1, 0.05, N) / P) ** 2
        two[f"pulsation mass, {m}"] = pct(M[phys])
        two[f"share above 1.5 Msun, {m}"] = float((M[phys] > 1.5).mean())
        for lo, hi in ((-0.05, 0.2), (0.2, 0.4), (0.4, 0.7), (0.7, 1.2)):
            k = phys & (AG > lo) & (AG < hi)
            two[f"A_G {lo}-{hi}, {m}"] = [float(k.sum() / phys.sum())] + (pct(M[k])[1:4] if k.sum() > 50 else [])
    out["two stars"] = two
    a = np.array([float(r["ag_gspphot_mag"]) for r in rows(HERE / "neighbours.csv")])
    print("\n3. BRIGHTNESS. A_G of %d stars of 6500-10500 K within 0.5 deg at 0.56-0.70 mas: median %.2f, 16-84%% %.2f-%.2f" % (len(a), *np.percentile(a, [50, 16, 84])))
    s = out["2 Msun, fundamental, single star"]
    print("   single 2 Msun star: A_G needed %.2f (%.2f-%.2f); A_G allowed by its color %.2f (%.2f-%.2f)" % (*np.array(s["A_G_needed"])[[2, 1, 3]], *np.array(s["A_G_from_color"])[[2, 1, 3]]))
    for k, v in out["two stars"].items():
        if isinstance(v, list) and not k.startswith("A_G "):
            print("   blend, %s: %.2f (%.2f-%.2f; 95%% %.2f-%.2f)" % (k, v[2], v[1], v[3], v[0], v[4]))


if __name__ == "__main__":
    np.seterr(invalid="ignore")
    timing()
    orbit()
    brightness()
