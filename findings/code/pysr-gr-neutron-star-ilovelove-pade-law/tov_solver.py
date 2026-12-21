"""
High-precision (rtol=1e-10, atol=1e-12) General-Relativistic stellar structure & perturbation ODE solver.

Solves simultaneously on smooth EoS segments using SciPy DOP853 with exact event-driven
handling of piecewise-polytrope transitions and interior Maxwell first-order phase transitions:
  1. TOV hydrostatic equilibrium: m(r), p(r) -> M, R, C = M/R
  2. Baryonic mass: m_b(r) -> M_b, binding energy fractions f_b = (M_b - M)/M, e_b = (M_b - M)/M_b
  3. Hartle-Thorne slow-rotation frame-dragging Riccati ODE: w(r) = r * wbar'/wbar -> I_bar = I/M^3
  4. Exact l=2 (quadrupolar) and l=3 (octupolar) electric tidal perturbation Riccati ODEs:
     y_2(r), y_3(r) -> k_2, k_3, Lambda_2 = (2/3) k_2 C^-5, Lambda_3 = (2/15) k_3 C^-7

Includes:
  - Exact O(r_0^2) / O(r_0^3) regularity expansion at r = r_0
  - Exact interior phase-transition jump: Delta y_l = -4 pi r_t^3 Delta_eps / (m_t + 4 pi r_t^3 p_t)
  - Exact surface density-jump correction for self-bound stars: Delta y_l = -4 pi R^3 eps_s / M
  - Cancellation-free exact evaluation of k_2(C, y_2) and k_3(C, y_3) valid down to C -> 0.
"""

from __future__ import annotations
import math
import numpy as np
from scipy.integrate import solve_ivp

from eos_library import (
    BaseEoS,
    PiecewisePolytropeEoS,
    CausalStiffenedEoS,
    HybridPhaseTransitionEoS,
    IncompressibleEoS,
    M_SUN_KM,
    RHO_CGS_TO_KM2,
)


def _log1m_rem_div_Cpow(C: float, order: int) -> float:
    """
    Compute R_order(2C) / C^(order+1) where
        ln(1 - 2C) = -sum_{k=1}^{order} (2C)^k / k - R_order(2C)
        R_order(u) = sum_{k=order+1}^{inf} u^k / k
    So R_order(2C) / C^(order+1) = 2^(order+1) * sum_{j=0}^{inf} (2C)^j / (j + order + 1).
    Converges to float64 machine precision for 2C <= 0.5 (C <= 0.25) with all positive terms.
    """
    u = 2.0 * C
    s = 0.0
    term = 1.0
    m = order + 1
    for j in range(200):
        add = term / (j + m)
        s += add
        if add <= 1e-17 * s:
            break
        term *= u
    return (2.0**m) * s


def compute_k2(C: float, y: float) -> float:
    """Exact GR quadrupolar (l=2) tidal Love number k_2(C, y), cancellation-free for all C in (0, 0.5)."""
    if C <= 0.0 or C >= 0.5:
        return 0.0
    om2C = 1.0 - 2.0 * C
    factor = 2.0 - y + 2.0 * C * (y - 1.0)
    if C < 0.30:
        num = 8.0 * (om2C**2) * factor
        rem_poly = (C**2) * (96.0 - 96.0 * y) + C * (80.0 * y - 128.0) - 16.0 * y + 48.0
        Q2 = 3.0 * (om2C**2) * factor
        rem_log = -Q2 * _log1m_rem_div_Cpow(C, 4)
        den = 5.0 * (rem_poly + rem_log)
        return num / den
    else:
        num = 8.0 * (C**5) * (om2C**2) * factor
        P2 = (
            2.0 * C * (6.0 - 3.0 * y + 3.0 * C * (5.0 * y - 8.0))
            + 4.0 * (C**3) * (13.0 - 11.0 * y + C * (3.0 * y - 2.0) + 2.0 * (C**2) * (1.0 + y))
        )
        Q2 = 3.0 * (om2C**2) * factor
        den = 5.0 * (P2 + Q2 * math.log(om2C))
        return num / den


def compute_k3(C: float, y: float) -> float:
    """Exact GR octupolar (l=3) tidal Love number k_3(C, y), cancellation-free for all C in (0, 0.5)."""
    if C <= 0.0 or C >= 0.5:
        return 0.0
    om2C = 1.0 - 2.0 * C
    factor = 2.0 * (C**2) * (y - 1.0) - 3.0 * C * (y - 2.0) + (y - 3.0)
    if C < 0.35:
        num = 8.0 * (om2C**2) * factor
        rem_poly = (
            (C**3) * (8960.0 - 8960.0 * y)
            + (C**2) * (17024.0 * y - 30464.0)
            + C * (24416.0 - 10080.0 * y)
            + (1904.0 * y - 5824.0)
        )
        Q3 = 105.0 * (om2C**2) * factor
        rem_log = -Q3 * _log1m_rem_div_Cpow(C, 6)
        den = rem_poly + rem_log
        return num / den
    else:
        num = 8.0 * (C**7) * (om2C**2) * factor
        P3 = (
            (C**6) * (56.0 * y + 56.0)
            + (C**5) * (252.0 * y - 56.0)
            + (C**4) * (2520.0 - 1960.0 * y)
            + (C**3) * (2590.0 * y - 5040.0)
            + (C**2) * (3150.0 - 1260.0 * y)
            + C * (210.0 * y - 630.0)
        )
        Q3 = 105.0 * (om2C**2) * factor
        den = P3 + Q3 * math.log(om2C)
        return num / den


def _collect_breakpoints(eos: BaseEoS, p_c: float, p_surf: float) -> list[tuple[float, float]]:
    """
    Return descending list of (p_stop, delta_eps) breakpoints strictly between p_c and p_surf,
    followed by (p_surf, 0.0).
    delta_eps > 0 only at Maxwell first-order phase transitions; delta_eps == 0 at continuous kinks.
    """
    pts: dict[float, float] = {}

    # Collect piecewise transition pressures (continuous kinks)
    base = eos
    if isinstance(eos, (CausalStiffenedEoS, HybridPhaseTransitionEoS)):
        if p_surf < eos.p_t < p_c:
            pts[eos.p_t] = 0.0
        base = eos.base
    if isinstance(base, PiecewisePolytropeEoS):
        for pb in base.p_bounds:
            if p_surf < pb < p_c:
                if pb not in pts:
                    pts[float(pb)] = 0.0

    # Add Maxwell phase transitions (overwrite delta_eps)
    for pt, de in eos.phase_transitions:
        if p_surf < pt < p_c:
            pts[float(pt)] = float(de)

    # Sort descending and filter out points too close together
    sorted_pts = sorted(pts.items(), key=lambda kv: -kv[0])
    filtered: list[tuple[float, float]] = []
    prev_p = p_c
    for p_b, de in sorted_pts:
        if prev_p - p_b > 1e-14 * prev_p or de > 0.0:
            filtered.append((p_b, de))
            prev_p = p_b
    filtered.append((p_surf, 0.0))
    return filtered


def solve_star(
    eos: BaseEoS,
    p_c: float,
    rtol: float = 1e-10,
    atol: float = 1e-12,
    p_surf_rel: float = 1e-15,
) -> dict[str, float]:
    """
    Solve the coupled TOV + baryonic mass + Hartle-Thorne frame-dragging + l=2,3 tidal ODEs
    for a star with central pressure p_c [km^-2].

    Returns dict with:
        M_sun, M_km, R_km, C, M_b_sun, M_b_km, f_b, e_b,
        I_bar, k2, k3, Lambda2, Lambda3, y2_surf, y3_surf, w_surf,
        p_c, eps_c, rho0_c, max_cs2
    """
    if p_c <= 0.0:
        raise ValueError("Central pressure p_c must be positive.")

    eps_c = eos.eps_of_p(p_c)
    rho0_c = eos.rho0_of_p(p_c)
    deps_dp_c = eos.deps_dp(p_c)

    # Characteristic length scale R_scale ~ 1 / sqrt(eps_c)
    r_scale = 1.0 / math.sqrt(eps_c)
    r0 = 1.0e-5 * r_scale

    # Exact center regularity Taylor expansion at r = r0 (accurate to O((r0/r_scale)^4) ~ 1e-20):
    m0 = (4.0 * math.pi / 3.0) * eps_c * (r0**3)
    p0 = p_c - (2.0 * math.pi / 3.0) * (eps_c + p_c) * (eps_c + 3.0 * p_c) * (r0**2)
    mb0 = (4.0 * math.pi / 3.0) * rho0_c * (r0**3) * (1.0 + (4.0 * math.pi / 5.0) * eps_c * (r0**2))
    w0 = (16.0 * math.pi / 5.0) * (eps_c + p_c) * (r0**2)
    y2_0 = 2.0 - (4.0 * math.pi / 7.0) * (
        (1.0 / 3.0) * eps_c + 11.0 * p_c + (eps_c + p_c) * deps_dp_c
    ) * (r0**2)
    y3_0 = 3.0 - (4.0 * math.pi / 9.0) * (
        -4.0 * eps_c + 12.0 * p_c + (eps_c + p_c) * deps_dp_c
    ) * (r0**2)

    state = np.array([m0, p0, mb0, w0, y2_0, y3_0], dtype=np.float64)

    # Surface stopping pressure: 0 for self-bound stars (surface_eps > 0), tiny fraction of p_c otherwise
    p_surf = 0.0 if eos.surface_eps > 0.0 else p_c * p_surf_rel
    breakpoints = _collect_breakpoints(eos, p0, p_surf)

    r_curr = r0
    r_max = 100.0 * r_scale  # generous upper bound
    max_cs2 = (1.0 / deps_dp_c) if deps_dp_c > 0.0 else 0.0

    # State vector: [m, p, m_b, w, y2, y3]
    # Segment-by-segment exact integration
    for seg_idx, (p_stop, delta_eps) in enumerate(breakpoints):
        # Use a slight bias inside the segment for piecewise evaluations near boundary
        p_upper = state[1]
        p_lower = p_stop

        def make_rhs(p_hi: float, p_lo: float):
            # Inside this segment, p is in [p_lo, p_hi].
            # For HybridPhaseTransitionEoS right at p_t, clamp evaluation side cleanly:
            def rhs(r: float, Y: np.ndarray) -> np.ndarray:
                m, p, mb, w, y2, y3 = Y
                p_eval = p
                if p_eval <= 0.0:
                    p_eval = 0.0
                elif p_lo > 0.0 and p_eval < p_lo:
                    # Slight overshoot during trial step: stay on the upper branch of a phase transition
                    p_eval = p_lo * (1.0 + 1e-13)
                eps = eos.eps_of_p(p_eval)
                rho0 = eos.rho0_of_p(p_eval)
                dedp = eos.deps_dp(p_eval)

                r2 = r * r
                r3 = r2 * r
                f_metric = 1.0 - 2.0 * m / r
                if f_metric <= 1e-14:
                    f_metric = 1e-14
                inv_f = 1.0 / f_metric

                four_pi_r2 = 4.0 * math.pi * r2
                dm_dr = four_pi_r2 * eps
                dmb_dr = four_pi_r2 * rho0 * math.sqrt(inv_f)

                mp4pr3p = m + 4.0 * math.pi * r3 * p_eval
                dp_dr = -(eps + p_eval) * mp4pr3p * inv_f / r2

                # Hartle-Thorne frame-dragging Riccati ODE
                dw_dr = -w * (w + 3.0) / r + 4.0 * math.pi * r * (eps + p_eval) * inv_f * (w + 4.0)

                # Tidal Riccati ODEs (l=2 and l=3 share F and nu'^2)
                F_r = (1.0 - four_pi_r2 * (eps - p_eval)) * inv_f
                r_nup = 2.0 * (m / r + four_pi_r2 * p_eval) * inv_f
                r2_nup2 = r_nup * r_nup
                common_matter = four_pi_r2 * (5.0 * eps + 9.0 * p_eval + (eps + p_eval) * dedp)

                r2_Q2 = (common_matter - 6.0) * inv_f - r2_nup2
                r2_Q3 = (common_matter - 12.0) * inv_f - r2_nup2

                dy2_dr = -(y2 * y2 + y2 * F_r + r2_Q2) / r
                dy3_dr = -(y3 * y3 + y3 * F_r + r2_Q3) / r

                return np.array([dm_dr, dp_dr, dmb_dr, dw_dr, dy2_dr, dy3_dr], dtype=np.float64)
            return rhs

        def make_event(p_target: float):
            def ev(r: float, Y: np.ndarray) -> float:
                return Y[1] - p_target
            ev.terminal = True
            ev.direction = -1
            return ev

        rhs_fn = make_rhs(p_upper, p_lower)
        ev_fn = make_event(p_stop)

        # Scaled atol per component so tiny pressures in outer crust maintain full relative precision
        p_scale = max(p_stop, p_upper * 1e-6, 1e-30)
        atol_vec = np.array([
            atol * max(state[0], 1e-6),
            min(atol, rtol * p_scale * 1e-2),
            atol * max(state[2], 1e-6),
            atol,
            atol,
            atol,
        ], dtype=np.float64)

        sol = solve_ivp(
            rhs_fn,
            (r_curr, r_max),
            state,
            method="DOP853",
            events=ev_fn,
            rtol=rtol,
            atol=atol_vec,
            max_step=0.25 * r_scale,
        )

        if not sol.success or len(sol.t_events[0]) == 0:
            raise RuntimeError(
                f"ODE integration failed for {eos.name} at p_c={p_c:.4e}, seg {seg_idx} (p_stop={p_stop:.4e}): {sol.message}"
            )

        r_curr = float(sol.t_events[0][0])
        state = sol.y_events[0][0].copy()

        # Track maximum sound speed inside star
        if p_upper > 0.0:
            dedp_mid = eos.deps_dp(0.5 * (p_upper + max(p_lower, 0.0)))
            if dedp_mid > 0.0:
                max_cs2 = max(max_cs2, 1.0 / dedp_mid)

        # Apply exact interior Maxwell first-order phase transition jump if delta_eps > 0
        if delta_eps > 0.0:
            m_t = state[0]
            p_t = max(state[1], 0.0)
            jump = -4.0 * math.pi * (r_curr**3) * delta_eps / (m_t + 4.0 * math.pi * (r_curr**3) * p_t)
            state[4] += jump
            state[5] += jump
            # Nudge p infinitesimally below p_t so next segment evaluates on hadronic branch
            state[1] = p_stop * (1.0 - 1e-14)

    R_km = r_curr
    M_km = float(state[0])
    Mb_km = float(state[2])
    w_surf = float(state[3])
    y2_in = float(state[4])
    y3_in = float(state[5])

    # Exact surface density jump correction for self-bound quark / incompressible stars
    if eos.surface_eps > 0.0:
        surf_jump = -4.0 * math.pi * (R_km**3) * eos.surface_eps / M_km
    else:
        surf_jump = 0.0

    y2_out = y2_in + surf_jump
    y3_out = y3_in + surf_jump

    C = M_km / R_km
    I_bar = w_surf / (2.0 * (C**3) * (3.0 + w_surf))
    k2 = compute_k2(C, y2_out)
    k3 = compute_k3(C, y3_out)
    Lambda2 = (2.0 / 3.0) * k2 * (C ** (-5))
    Lambda3 = (2.0 / 15.0) * k3 * (C ** (-7))

    f_b = (Mb_km - M_km) / M_km
    e_b = (Mb_km - M_km) / Mb_km

    return {
        "M_sun": M_km / M_SUN_KM,
        "M_km": M_km,
        "R_km": R_km,
        "C": C,
        "M_b_sun": Mb_km / M_SUN_KM,
        "M_b_km": Mb_km,
        "f_b": f_b,
        "e_b": e_b,
        "I_bar": I_bar,
        "k2": k2,
        "k3": k3,
        "Lambda2": Lambda2,
        "Lambda3": Lambda3,
        "y2_surf": y2_out,
        "y3_surf": y3_out,
        "w_surf": w_surf,
        "p_c": p_c,
        "eps_c": eps_c,
        "rho0_c": rho0_c,
        "max_cs2": max_cs2,
    }


def solve_star_rho0(eos: BaseEoS, rho0_c_cgs: float, **kwargs) -> dict[str, float]:
    """Convenience wrapper taking central rest-mass density in g/cm^3."""
    p_c = eos.p_of_rho0(rho0_c_cgs * RHO_CGS_TO_KM2)
    return solve_star(eos, p_c, **kwargs)
