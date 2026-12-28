#!/usr/bin/env python3
"""
Self-contained verification script for 3D Gaia DR4 + HGCA + RV orbital fit.
Requires only numpy, scipy, and pandas. Reads data/ in the script directory.
"""
import json, math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize, minimize_scalar

YR = 365.25
JD0 = 2457936.874771001
MJ = 1.0 / 1047.5655
KC = 28.4329
TAU = 2.0 * np.pi
LO = np.array([0.4, -0.5, -0.87, -0.87, -1.0, -1e9, -1e9, -9.0, -2.0])
HI = np.array([2.5, 2.9, 0.87, 0.87, 1.0, 1e9, 1e9, 0.0, 4.5])

def kep(M, e):
    M = (M + np.pi) % TAU - np.pi
    E = M + e * np.sin(M) + 0.5 * e * e * np.sin(2.0 * M)
    for _ in range(12):
        s = np.sin(E)
        f = E - e * s - M
        p = 1.0 - e * np.cos(E)
        d = f / (p - 0.5 * f * e * s / p)
        E = E - d
        if np.abs(d).max() < 1e-11:
            break
    return E

def load_local(base=Path(".")):
    meta = json.loads((base / "data" / "best_fit_and_posterior.json").read_text())
    t = pd.read_csv(base / "data" / "gaia_dr4_transits.csv")
    rv = pd.read_csv(base / "data" / "radial_velocities.csv")
    hg = json.loads((base / "data" / "hgca_brandt2021.json").read_text())
    f = lambda k: float(hg[k])
    a, b, r = f("e_pmRAhg"), f("e_pmDEhg"), f("pmRApmDEhg")
    C = np.array([[a * a, r * a * b], [r * a * b, b * b]])
    s, c_, dt = t.s.values, t.c.values, t.dt_yr.values
    return dict(
        meta=meta, m1=meta["m1"], plx=1000.0 / meta["dpc"],
        t=t.t_rel_d.values, s=s, c=c_, dt=dt, w=t.w_mas.values, we=t.we_mas.values,
        X=np.column_stack([s, c_, t.pf.values, dt * s, dt * c_, t.cf.values]),
        tv=rv.bjd.values - JD0, yv=rv.rv.values, ev=rv.err.values,
        idx=[np.where(rv.inst == u)[0] for u in sorted(set(rv.inst))],
        pm=np.array([f("pmRAhg"), f("pmDEhg")]),
        iL=np.linalg.inv(np.linalg.cholesky(C)),
        LD=float(np.linalg.slogdet(TAU * C)[1]),
        dtr=f("EpochRAgaia") - f("EpochRAhip"),
        dtd=f("EpochDEgaia") - f("EpochDEhip"),
        rv=rv,
    )

def ll(p, d):
    p = np.atleast_2d(p)
    q = p[:, :9]
    ok = ((q >= LO) & (q <= HI)).all(1) & (q[:, 2] ** 2 + q[:, 3] ** 2 < 0.75)
    out = np.full(len(p), -np.inf)
    if not ok.any():
        return out
    lp, lm, sc, ss, ci, Om, ph, la, lr = q[ok].T
    e = (sc * sc + ss * ss)[:, None]
    P = 10.0 ** lp
    m2 = (10.0 ** lm) * MJ
    mt = d["m1"] + m2
    om = np.arctan2(ss, sc)
    a0 = ((P * P * mt) ** (1.0 / 3.0)) * (m2 / mt) * d["plx"]
    qq = np.sqrt(1.0 - e * e)
    tg = -1.5 * YR
    tt = np.concatenate([d["t"], [tg, tg - d["dtr"] * YR, tg - d["dtd"] * YR], d["tv"]])
    n = len(d["t"])
    E = kep(TAU * tt / (P * YR)[:, None] + ph[:, None], e)
    x = np.cos(E) - e
    y = qq * np.sin(E)
    co, so, cO, sO = np.cos(om), np.sin(om), np.cos(Om), np.sin(Om)
    A, B, F, G = [(a0 * v)[:, None] for v in (
        co * cO - so * sO * ci, co * sO + so * cO * ci,
        -so * cO - co * sO * ci, -so * sO + co * cO * ci
    )]
    ra = B * x + G * y
    de = A * x + F * y
    r = d["w"] - ra[:, :n] * d["s"] - de[:, :n] * d["c"]
    X = d["X"]
    va = d["we"] ** 2 + np.exp(2.0 * la)[:, None]
    N = np.einsum("ki,bk,kj->bij", X, 1.0 / va, X)
    bb = np.einsum("ki,bk->bi", X, r / va)
    XH = np.zeros((2, 6))
    XH[0, 3] = XH[1, 4] = 1.0
    XH = d["iL"] @ XH
    dp = np.stack([(ra[:, n] - ra[:, n + 1]) / d["dtr"], (de[:, n] - de[:, n + 2]) / d["dtd"]], 1)
    yh = (d["pm"] - dp) @ d["iL"].T
    N = N + XH.T @ XH
    bb = bb + yh @ XH
    be = np.linalg.solve(N, bb[..., None])[..., 0]
    rr = r - be @ X.T
    L1 = -0.5 * (rr ** 2 / va + np.log(TAU * va)).sum(1)
    L2 = -0.5 * (((yh - be @ XH.T) ** 2).sum(1) + d["LD"])
    Ev = E[:, n + 3:]
    nu = 2.0 * np.arctan2(np.sqrt(1.0 + e) * np.sin(0.5 * Ev), np.sqrt(1.0 - e) * np.cos(0.5 * Ev))
    K = KC * (10.0 ** lm) * np.sqrt(1.0 - ci * ci) * (P ** (-1.0 / 3.0)) * (mt ** (-2.0 / 3.0)) / qq[:, 0]
    z = d["yv"] - K[:, None] * (np.cos(nu + om[:, None]) + e * np.cos(om)[:, None])
    vv = d["ev"] ** 2 + np.exp(2.0 * lr)[:, None]
    L3 = np.zeros_like(L1)
    for i in d["idx"]:
        g = (z[:, i] / vv[:, i]).sum(1) / (1.0 / vv[:, i]).sum(1)
        L3 = L3 - 0.5 * ((z[:, i] - g[:, None]) ** 2 / vv[:, i] + np.log(TAU * vv[:, i])).sum(1)
    out[ok] = L1 + L2 + L3
    return out

def gls(X, y, v0, lo=-9.0, hi=5.0):
    def f(l):
        v = v0 ** 2 + math.exp(2.0 * l)
        s = 1.0 / np.sqrt(v)
        b = np.linalg.lstsq(X * s[:, None], y * s, rcond=None)[0]
        r = y - X @ b
        return 0.5 * float((r * r / v + np.log(TAU * v)).sum())
    g = np.linspace(lo, hi, 60)
    k = int(np.argmin([f(a) for a in g]))
    m = minimize_scalar(f, bounds=(g[max(k - 1, 0)], g[min(k + 1, 59)]), method="bounded")
    return -min(m.fun, f(lo))

def local_lnL(d, ast, rvdeg):
    s, c, dt, X = d["s"], d["c"], d["dt"], d["X"]
    C = [X]
    if ast >= 7:
        C.append(np.column_stack([dt ** 2 * s, dt ** 2 * c]))
    if ast >= 9:
        C.append(np.column_stack([dt ** 3 * s, dt ** 3 * c]))
    L = gls(np.column_stack(C), d["w"], d["we"]) - 0.5 * d["LD"]
    o = np.zeros((len(d["yv"]), len(d["idx"])))
    for j, i in enumerate(d["idx"]):
        o[i, j] = 1.0
    ty = (d["tv"] - d["tv"].mean()) / 3000.0
    V = np.column_stack([o] + [ty ** k for k in range(1, rvdeg + 1)])
    return L + gls(V, d["yv"], d["ev"], -2.0, 6.0)

def orbit_rv_pred(x, m1, t_yr):
    lp, lm, sc, ss, ci, Om, ph = x[:7]
    P = 10.0 ** lp
    m2 = (10.0 ** lm) * MJ
    mt = m1 + m2
    e = sc * sc + ss * ss
    om = math.atan2(ss, sc)
    qq = math.sqrt(1.0 - e * e)
    t0_yr = 2000.0 + (JD0 - 2451545.0) / YR
    E = kep(TAU * (np.asarray(t_yr, float) - t0_yr) / P + ph, e)
    nu = 2.0 * np.arctan2(math.sqrt(1.0 + e) * np.sin(0.5 * E), math.sqrt(1.0 - e) * np.cos(0.5 * E))
    K = KC * (10.0 ** lm) * math.sqrt(1.0 - ci * ci) * (P ** (-1.0 / 3.0)) * (mt ** (-2.0 / 3.0)) / qq
    return K * (np.cos(nu + om) + e * math.cos(om))

def main():
    base = Path(__file__).resolve().parent
    d = load_local(base)
    meta = d["meta"]
    x = np.array(meta["map_x"], float)
    lnL_orb = float(ll(x, d)[0])
    N_tot = len(d["t"]) + 2 + len(d["yv"])
    k_orb = 15 + len(d["idx"])
    lnN = math.log(N_tot)
    dbic = {}
    for label, ast, deg, extra_k in [
        ("line", 7, 1, 13), ("quad", 7, 2, 14), ("cubic", 7, 3, 15), ("jerkquad", 9, 2, 16)
    ]:
        L0 = local_lnL(d, ast, deg)
        k0 = extra_k + len(d["idx"])
        dbic[label] = round(float(2.0 * (lnL_orb - L0) - (k_orb - k0) * lnN), 2)

    print(f"Target: {meta['name']} (Gaia DR4 {meta['sid']})")
    print(f"Data:   {len(d['t'])} Gaia DR4 transits ({meta['n_ccd']} CCDs), HGCA, {len(d['yv'])} RVs ({meta['rv_span_yr']:.2f} yr)")
    print(f"MAP:    lnL={lnL_orb:.3f} (ref {meta['map_lnL']:.3f}) | P={10**x[0]:.2f} yr, M2={10**x[1]:.2f} M_Jup ({10**x[1]*MJ:.4f} M_sun)")
    print(f"dBIC:   line={dbic['line']:+.2f}, quad={dbic['quad']:+.2f}, cubic={dbic['cubic']:+.2f}, jerkquad={dbic['jerkquad']:+.2f}")
    assert abs(lnL_orb - meta["map_lnL"]) < 0.05, f"lnL mismatch: {lnL_orb} vs {meta['map_lnL']}"
    for k in dbic:
        assert abs(dbic[k] - meta["dbic"][k]) < 0.25, f"dBIC mismatch on {k}: {dbic[k]} vs {meta['dbic'][k]}"

    rvs_path = base / "data" / "gaia_dr4_rvs_blind.csv"
    if rvs_path.exists():
        rdf = pd.read_csv(rvs_path)
        t_yr = rdf["year"].values
        rv_ms = rdf["rv_kms"].values * 1000.0
        err_ms = rdf["rv_err_kms"].values * 1000.0
        pred = orbit_rv_pred(x, d["m1"], t_yr)
        w = 1.0 / (err_ms ** 2)
        g = float(np.sum(w * (rv_ms - pred)) / np.sum(w))
        mu0 = float(np.sum(w * rv_ms) / np.sum(w))
        chi2_c = float(np.sum(((rv_ms - mu0) / err_ms) ** 2))
        chi2_o = float(np.sum(((rv_ms - g - pred) / err_ms) ** 2))
        print(f"Blind DR4 RVS ({len(rdf)} unfitted epochs): chi2 {chi2_c:.1f} -> {chi2_o:.1f} (dchi2 = +{chi2_c - chi2_o:.1f})")

    if meta["key"] == "HIP116374_v2":
        t_yr = 2000.0 + (d["rv"].bjd.values - 2451545.0) / YR
        m_pre = t_yr < 2022.0
        m_new = t_yr >= 2022.0
        d_pre = dict(d)
        rv_p = d["rv"][m_pre].reset_index(drop=True)
        d_pre["tv"] = rv_p.bjd.values - JD0
        d_pre["yv"] = rv_p.rv.values
        d_pre["ev"] = rv_p.err.values
        d_pre["idx"] = [np.where(rv_p.inst == u)[0] for u in sorted(set(rv_p.inst))]
        res = minimize(lambda q: -float(ll(q, d_pre)[0]) if np.isfinite(ll(q, d_pre)[0]) else 1e12,
                       x.copy(), method="Nelder-Mead", options=dict(maxiter=4000, maxfev=4000, adaptive=True))
        xv1 = res.x
        m_pp = (d["rv"].inst.values == "HARPS_post_DRS") & m_pre
        pred_pp = orbit_rv_pred(xv1, d["m1"], t_yr[m_pp])
        vv_pp = d["ev"][m_pp] ** 2 + math.exp(2.0 * xv1[8])
        g_pp = float(np.sum((d["yv"][m_pp] - pred_pp) / vv_pp) / np.sum(1.0 / vv_pp))
        pred_new = orbit_rv_pred(xv1, d["m1"], t_yr[m_new]) + g_pp
        resid_o = d["yv"][m_new] - pred_new
        chi2_o = float(np.sum((resid_o ** 2) / (d["ev"][m_new] ** 2 + math.exp(2.0 * xv1[8]))))
        rms_o = float(np.sqrt(np.mean(resid_o ** 2)))
        c_lin = np.polyfit(t_yr[m_pp], d["yv"][m_pp], 1)
        resid_l = d["yv"][m_new] - np.polyval(c_lin, t_yr[m_new])
        chi2_l = float(np.sum((resid_l ** 2) / (d["ev"][m_new] ** 2 + math.exp(2.0 * xv1[8]))))
        rms_l = float(np.sqrt(np.mean(resid_l ** 2)))
        print(f"Blind 2022-2025.7 HARPS test ({int(m_new.sum())} epochs): v1.0 RMS={rms_o:.2f} m/s (chi2={chi2_o:.2f}) vs linear RMS={rms_l:.1f} m/s (chi2={chi2_l:.1f}, dchi2=+{chi2_l - chi2_o:.1f})")

    print("VERIFICATION PASSED.")

if __name__ == "__main__":
    main()
