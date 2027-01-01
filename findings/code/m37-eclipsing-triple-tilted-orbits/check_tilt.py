#!/usr/bin/env python3
"""Tilt of the wide orbit of Gaia DR4 3451181560082149376 (M37), from Gaia DR4 positions.

Needs numpy; reads wide_orbit_transits.csv next to it (one mean position per Gaia transit,
made from the public EPOCH_ASTROMETRY table) and calls check_close_tilt.py for the close orbit. About 30 s.
"""
import csv, math, os, time
import numpy as np

from check_close_tilt import limit

HERE = os.path.dirname(os.path.abspath(__file__))
R1, RATIO = 0.1833, 0.4379      # bright star radius / close separation, and radius ratio (eclipse fit)


def nelder_mead(f, x0, step=None, maxiter=2500, xtol=1e-4, ftol=1e-5):
    """Pure-numpy Nelder-Mead simplex minimizer (zero scipy dependency)."""
    x0 = np.asarray(x0, dtype=np.float64)
    n = len(x0)
    simplex = np.zeros((n + 1, n), dtype=np.float64)
    simplex[0] = x0
    for i in range(n):
        y = x0.copy()
        d = step[i] if step is not None else (0.05 * abs(y[i]) if y[i] != 0 else 0.05)
        y[i] += d
        simplex[i + 1] = y
    fvals = np.array([f(x) for x in simplex], dtype=np.float64)

    for _ in range(maxiter):
        order = np.argsort(fvals)
        simplex = simplex[order]
        fvals = fvals[order]
        if (fvals[-1] - fvals[0] < ftol) and (np.max(np.abs(simplex[1:] - simplex[0])) < xtol):
            break
        centroid = np.mean(simplex[:-1], axis=0)
        xr = centroid + 1.0 * (centroid - simplex[-1])
        fr = f(xr)
        if fvals[0] <= fr < fvals[-2]:
            simplex[-1], fvals[-1] = xr, fr
        elif fr < fvals[0]:
            xe = centroid + 2.0 * (xr - centroid)
            fe = f(xe)
            if fe < fr:
                simplex[-1], fvals[-1] = xe, fe
            else:
                simplex[-1], fvals[-1] = xr, fr
        else:
            xc = centroid + 0.5 * (simplex[-1] - centroid)
            fc = f(xc)
            if fc < fvals[-1]:
                simplex[-1], fvals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    simplex[i] = simplex[0] + 0.5 * (simplex[i] - simplex[0])
                    fvals[i] = f(simplex[i])
    return simplex[0], float(fvals[0])


def solve_kepler(M, e):
    M = np.mod(M, 2.0 * np.pi)
    E = M + e * np.sin(M) + 0.5 * e * e * np.sin(2.0 * M)
    for _ in range(10):
        dE = (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
        E -= dE
        if np.max(np.abs(dE)) < 1e-12:
            break
    return E


def ti_to_campbell(A, B, F, G):
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    a0 = math.sqrt(u + math.sqrt(max(u * u - v * v, 0.0)))
    cos_i = max(-1.0, min(1.0, v / max(a0 * a0, 1e-18)))
    i_deg = math.degrees(math.acos(cos_i))
    w_p = math.atan2(B - F, A + G)
    w_m = math.atan2(-B - F, A - G)
    w = 0.5 * (w_p + w_m)
    O = 0.5 * (w_p - w_m)
    if O < 0:
        O += math.pi
        w += math.pi
    return a0, i_deg, math.degrees(w) % 360.0, math.degrees(O) % 180.0


def campbell_to_ti(a0, i_rad, w_rad, O_rad):
    cw, sw = math.cos(w_rad), math.sin(w_rad)
    cO, sO = math.cos(O_rad), math.sin(O_rad)
    ci = math.cos(i_rad)
    return (
        a0 * (cw * cO - sw * sO * ci),
        a0 * (cw * sO + sw * cO * ci),
        a0 * (-sw * cO - cw * sO * ci),
        a0 * (-sw * sO + cw * cO * ci),
    )


def main():
    t_start = time.time()
    with open(os.path.join(HERE, "wide_orbit_transits.csv"), encoding="utf-8") as f:
        t, psi, plx, y, sig = np.array([[float(x) for x in r] for r in list(csv.reader(f))[1:]]).T
    n = len(t)
    t0 = float(np.mean(t))
    dt_yr = (t - t0) / 365.25
    s, c = np.sin(psi), np.cos(psi)
    inv_sig = 1.0 / sig
    base = np.column_stack([s, c, dt_yr * s, dt_yr * c, plx])
    bw = base * inv_sig[:, None]
    yw = y * inv_sig

    def chi2_ti(p):
        P, e, Tp = p
        if P < 100.0 or P > 3500.0 or e < 0.0 or e >= 0.95:
            return 1e18
        E = solve_kepler(2.0 * np.pi * (t - Tp) / P, e)
        X = np.cos(E) - e
        Y = math.sqrt(1.0 - e * e) * np.sin(E)
        D = np.column_stack([base, X * c, X * s, Y * c, Y * s])
        th, _, _, _ = np.linalg.lstsq(D * inv_sig[:, None], yw, rcond=None)
        r = (y - D @ th) * inv_sig
        return float(np.sum(r * r))

    # Blind coarse search over P = 200..2500 d
    best_init = (1e18, 1000.0, 0.3, t0)
    for P0 in np.geomspace(200.0, 2500.0, 30):
        for e0 in (0.15, 0.45):
            for ph0 in (0.0, 0.25, 0.5, 0.75):
                cv = chi2_ti([P0, e0, t0 + ph0 * P0])
                if cv < best_init[0]:
                    best_init = (cv, P0, e0, t0 + ph0 * P0)

    x_opt, chi2_best = nelder_mead(
        chi2_ti, [best_init[1], best_init[2], best_init[3]],
        step=[40.0, 0.05, 30.0], maxiter=2500
    )
    P_best, e_best, Tp_best = x_opt
    E = solve_kepler(2.0 * np.pi * (t - Tp_best) / P_best, e_best)
    X, Y = np.cos(E) - e_best, math.sqrt(1.0 - e_best * e_best) * np.sin(E)
    D = np.column_stack([base, X * c, X * s, Y * c, Y * s])
    th, _, _, _ = np.linalg.lstsq(D * inv_sig[:, None], yw, rcond=None)
    a0_best, i2_best, w_best, O_best = ti_to_campbell(*th[5:9])
    dof = n - 12
    red_chi2 = chi2_best / dof

    # Profile i2 from i2_best upward to find 3-sigma (dchi2_scl = 9) upper bound
    cur = np.array([P_best, e_best, Tp_best, a0_best, math.radians(w_best), math.radians(O_best)])
    i2_scan = [25.0, 30.0, 35.0, 38.0, 39.0, 40.0, 41.0, 42.0, 45.0]
    prof = [(i2_best, 0.0)]
    for iv in i2_scan:
        i_rad = math.radians(iv)
        def obj_i(p):
            P, e, Tp, a0, w, O = p
            if P < 200.0 or P > 3000.0 or e < 0.0 or e >= 0.95 or a0 <= 0.0 or a0 > 5.0:
                return 1e18
            Ev = solve_kepler(2.0 * np.pi * (t - Tp) / P, e)
            Xv = np.cos(Ev) - e
            Yv = math.sqrt(1.0 - e * e) * np.sin(Ev)
            A, B, F, G = campbell_to_ti(a0, i_rad, w, O)
            orb_al = (A * Xv + F * Yv) * c + (B * Xv + G * Yv) * s
            rhs = (y - orb_al) * inv_sig
            th5, _, _, _ = np.linalg.lstsq(bw, rhs, rcond=None)
            r = rhs - bw @ th5
            return float(np.sum(r * r))
        cur, cv = nelder_mead(obj_i, cur, step=[10.0, 0.02, 10.0, 0.02, 0.08, 0.08], maxiter=2500)
        prof.append((iv, max(0.0, (cv - chi2_best) / red_chi2)))

    i2_3sig_upper = 180.0
    for j in range(len(prof) - 1):
        if prof[j][1] <= 9.0 < prof[j + 1][1]:
            x0, y0 = prof[j]
            x1, y1 = prof[j + 1]
            i2_3sig_upper = x0 + (9.0 - y0) * (x1 - x0) / (y1 - y0)
            break

    I1_LOW = limit()                # 3-sigma lower limit on the tilt of the close orbit, from the eclipses
    total = math.degrees(math.acos(R1 * (1 - RATIO)))
    print(f"{n} transits, {time.time() - t_start:.0f} s")
    print(f"wide orbit: P = {P_best:.1f} d, e = {e_best:.3f}, a0 = {a0_best:.3f} mas, tilt = {i2_best:.1f} deg, chi2 = {chi2_best:.1f} for {dof}")
    print("tilt, scaled chi2 above best:", ", ".join(f"{a:.0f}: {b:.1f}" for a, b in prof))
    print(f"3-sigma upper limit on the wide tilt: {i2_3sig_upper:.1f} deg")
    print(f"smallest angle between the orbits: {I1_LOW - i2_3sig_upper:.1f} deg (close tilt > {I1_LOW:.1f}, eclipse fit), {total - i2_3sig_upper:.1f} deg (total eclipse alone, close tilt > {total:.1f})")


if __name__ == "__main__":
    main()
