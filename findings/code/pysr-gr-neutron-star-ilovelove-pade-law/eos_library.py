"""
Exact, thermodynamically consistent Equation of State (EoS) library for General Relativistic
Neutron Star, Quark Star, and Hybrid Star structure & tidal perturbation calculations.

All internal calculations use geometric units where length is in km (G = c = 1):
    - 1 M_sun = G M_sun / c^2 = 1.47662503805 km
    - energy density eps [km^-2] = eps_cgs [g/cm^3] * RHO_CGS_TO_KM2
    - pressure p [km^-2] = p_cgs [dyne/cm^2] * P_CGS_TO_KM2
    - rest-mass density rho0 [km^-2] = rho0_cgs [g/cm^3] * RHO_CGS_TO_KM2

Every EoS class provides:
    - eps_of_p(p): total energy density eps(p) [km^-2]
    - rho0_of_p(p): baryonic rest-mass density rho0(p) [km^-2]
    - deps_dp(p): exact d(eps)/dp = 1/c_s^2 (dimensionless)
    - p_of_rho0(rho0): pressure p(rho0) [km^-2] (for sampling central densities)
    - surface_eps: energy density at p = 0 (nonzero for self-bound quark / incompressible stars)
    - phase_transitions: list of (p_trans, delta_eps) tuples for exact interior Maxwell jumps
"""

from __future__ import annotations
import numpy as np

# Physical constants (CODATA / IAU exact)
C_CGS = 2.99792458e10          # cm / s
G_CGS = 6.67430e-8             # cm^3 / (g s^2)
M_SUN_KM = 1.476625038050125   # G M_sun / c^2 in km
KM_TO_CM = 1.0e5

# Unit conversions CGS -> km^-2 (G = c = 1)
RHO_CGS_TO_KM2 = (G_CGS / C_CGS**2) * (KM_TO_CM**2)   # ~7.42616027e-19 km^-2 / (g/cm^3)
P_CGS_TO_KM2 = (G_CGS / C_CGS**4) * (KM_TO_CM**2)     # ~8.26273026e-40 km^-2 / (dyne/cm^2)
RHO_NUC_CGS = 2.7e14                                   # nuclear saturation density g/cm^3


class BaseEoS:
    name: str = "base"
    family: str = "base"
    split: str = "train"
    surface_eps: float = 0.0
    phase_transitions: list[tuple[float, float]] = []

    def eps_of_p(self, p: float) -> float:
        raise NotImplementedError

    def rho0_of_p(self, p: float) -> float:
        raise NotImplementedError

    def deps_dp(self, p: float) -> float:
        raise NotImplementedError

    def p_of_rho0(self, rho0: float) -> float:
        raise NotImplementedError


class IncompressibleEoS(BaseEoS):
    """Exact constant energy density star: eps(p) = eps0, rho0(p) = eps0, d(eps)/dp = 0."""

    def __init__(self, eps0_cgs: float = 5.0e14, name: str = "Incompressible"):
        self.name = name
        self.family = "incompressible"
        self.split = "benchmark"
        self.eps0 = eps0_cgs * RHO_CGS_TO_KM2
        self.surface_eps = self.eps0
        self.phase_transitions = []

    def eps_of_p(self, p: float) -> float:
        return self.eps0

    def rho0_of_p(self, p: float) -> float:
        return self.eps0

    def deps_dp(self, p: float) -> float:
        return 0.0

    def p_of_rho0(self, rho0: float) -> float:
        return 0.0


class PolytropeEoS(BaseEoS):
    """
    Relativistic rest-mass polytrope:
        p = K * rho0^Gamma
        eps = rho0 + p / (Gamma - 1)
    Note: dimensionless observables (C, I_bar, k_l, Lambda_l, f_b) are strictly independent of K.
    We pick K so that M ~ 1.4 M_sun has R ~ 10-15 km.
    """

    def __init__(self, gamma: float, K_km: float | None = None, name: str | None = None, split: str = "train"):
        self.gamma = float(gamma)
        self.n = 1.0 / (self.gamma - 1.0)
        self.name = name or f"Poly_G{gamma:.2f}"
        self.family = "polytrope"
        self.split = split
        self.surface_eps = 0.0
        self.phase_transitions = []
        if K_km is None:
            # Choose K so p / rho0 = 0.1 at rho0 = 2 * rho_nuc (gives realistic km-scale stars)
            rho_ref = 2.0 * RHO_NUC_CGS * RHO_CGS_TO_KM2
            self.K = 0.1 * (rho_ref ** (1.0 - self.gamma))
        else:
            self.K = float(K_km)

    def rho0_of_p(self, p: float) -> float:
        if p <= 0.0:
            return 0.0
        return (p / self.K) ** (1.0 / self.gamma)

    def eps_of_p(self, p: float) -> float:
        if p <= 0.0:
            return 0.0
        rho0 = (p / self.K) ** (1.0 / self.gamma)
        return rho0 + p / (self.gamma - 1.0)

    def deps_dp(self, p: float) -> float:
        if p <= 0.0:
            return 0.0
        rho0 = (p / self.K) ** (1.0 / self.gamma)
        # deps/dp = d(rho0)/dp + 1/(Gamma - 1) = rho0 / (Gamma * p) + 1 / (Gamma - 1)
        return rho0 / (self.gamma * p) + 1.0 / (self.gamma - 1.0)

    def p_of_rho0(self, rho0: float) -> float:
        return self.K * (rho0 ** self.gamma)


class PiecewisePolytropeEoS(BaseEoS):
    """
    Read, Lackey, Owen & Friedman (2009) Phys. Rev. D 79, 124032 7-segment piecewise polytrope:
    4-piece SLy low-density crust (Table II) matched continuously in (p, eps) to a 3-piece core
    parameterized by (log10_p1_cgs, gamma1, gamma2, gamma3) with dividing densities
    rho1 = 10^14.7 g/cm^3 and rho2 = 10^15.0 g/cm^3.
    """

    # SLy crust (Read et al. 2009 Table II): p/c^2 = K_cgs * rho_cgs^Gamma
    CRUST_K_CGS = [6.80110e-9, 1.06186e-6, 5.32697e1, 3.99874e-8]
    CRUST_G = [1.58425, 1.28733, 0.62223, 1.35692]

    def __init__(
        self,
        name: str,
        log10_p1: float,
        gamma1: float,
        gamma2: float,
        gamma3: float,
        split: str = "train",
        family: str = "hadronic",
    ):
        self.name = name
        self.family = family
        self.split = split
        self.surface_eps = 0.0
        self.phase_transitions = []

        # Build crust segments in CGS (p in dyne/cm^2, rho in g/cm^3)
        c2 = C_CGS**2
        K_crust = [k * c2 for k in self.CRUST_K_CGS]
        G_crust = list(self.CRUST_G)

        # Crust transition densities (exact intersection points)
        rho_crust_bounds = [0.0]
        for i in range(3):
            rt = (K_crust[i + 1] / K_crust[i]) ** (1.0 / (G_crust[i] - G_crust[i + 1]))
            rho_crust_bounds.append(rt)

        # Core pieces in CGS
        rho1 = 10.0**14.7
        rho2 = 10.0**15.0
        p1 = 10.0**log10_p1
        K1 = p1 / (rho1**gamma1)
        K2 = p1 / (rho1**gamma2)
        p2 = K2 * (rho2**gamma2)
        K3 = p2 / (rho2**gamma3)

        # Match core piece 1 to crust: find highest crust segment where intersection lies in range
        # Usually intersects crust segment 3 (above 2.628e12 g/cm^3), but check downward just in case.
        matched_idx = None
        rho_join = None
        for idx in [3, 2, 1, 0]:
            if abs(gamma1 - G_crust[idx]) < 1e-12:
                continue
            rj = (K_crust[idx] / K1) ** (1.0 / (gamma1 - G_crust[idx]))
            r_lo = rho_crust_bounds[idx]
            r_hi = rho_crust_bounds[idx + 1] if idx < 3 else rho1
            if r_lo < rj < r_hi:
                matched_idx = idx
                rho_join = rj
                break
        if matched_idx is None:
            # Fallback to segment 3
            matched_idx = 3
            rho_join = (K_crust[3] / K1) ** (1.0 / (gamma1 - G_crust[3]))

        # Assemble full segment lists in CGS
        K_cgs_list = K_crust[: matched_idx + 1] + [K1, K2, K3]
        G_list = G_crust[: matched_idx + 1] + [gamma1, gamma2, gamma3]
        rho_bounds_cgs = rho_crust_bounds[: matched_idx + 1] + [rho_join, rho1, rho2]

        # Convert all segments to geometric km^-2 units:
        # p_km = p_cgs * P_CGS_TO_KM2, rho_km = rho_cgs * RHO_CGS_TO_KM2
        # p_km = K_km * rho_km^G  =>  K_km = K_cgs * P_CGS_TO_KM2 / (RHO_CGS_TO_KM2^G)
        self.gammas = np.array(G_list, dtype=np.float64)
        self.Ks = np.array(
            [kc * P_CGS_TO_KM2 / (RHO_CGS_TO_KM2**g) for kc, g in zip(K_cgs_list, G_list)],
            dtype=np.float64,
        )
        self.rho_bounds = np.array(rho_bounds_cgs, dtype=np.float64) * RHO_CGS_TO_KM2
        self.p_bounds = np.zeros_like(self.rho_bounds)
        for i in range(1, len(self.rho_bounds)):
            self.p_bounds[i] = self.Ks[i] * (self.rho_bounds[i] ** self.gammas[i])

        # Exact thermodynamic continuity constants a_i:
        # eps(rho) = (1 + a_i) * rho + p / (Gamma_i - 1)
        self.a_consts = np.zeros_like(self.gammas)
        self.a_consts[0] = 0.0
        for i in range(1, len(self.gammas)):
            r_b = self.rho_bounds[i]
            p_b = self.p_bounds[i]
            eps_prev = (1.0 + self.a_consts[i - 1]) * r_b + p_b / (self.gammas[i - 1] - 1.0)
            self.a_consts[i] = (eps_prev - p_b / (self.gammas[i] - 1.0)) / r_b - 1.0

    def _seg_idx_from_p(self, p: float) -> int:
        # Fast linear search from top (most of the star's mass is in the core)
        n = len(self.p_bounds)
        for i in range(n - 1, -1, -1):
            if p >= self.p_bounds[i]:
                return i
        return 0

    def _seg_idx_from_rho(self, rho0: float) -> int:
        n = len(self.rho_bounds)
        for i in range(n - 1, -1, -1):
            if rho0 >= self.rho_bounds[i]:
                return i
        return 0

    def rho0_of_p(self, p: float) -> float:
        if p <= 0.0:
            return 0.0
        i = self._seg_idx_from_p(p)
        return (p / self.Ks[i]) ** (1.0 / self.gammas[i])

    def eps_of_p(self, p: float) -> float:
        if p <= 0.0:
            return 0.0
        i = self._seg_idx_from_p(p)
        g = self.gammas[i]
        rho0 = (p / self.Ks[i]) ** (1.0 / g)
        return (1.0 + self.a_consts[i]) * rho0 + p / (g - 1.0)

    def deps_dp(self, p: float) -> float:
        if p <= 0.0:
            return 0.0
        i = self._seg_idx_from_p(p)
        g = self.gammas[i]
        rho0 = (p / self.Ks[i]) ** (1.0 / g)
        # deps/dp = (1 + a_i) * d(rho0)/dp + 1/(g - 1)
        return (1.0 + self.a_consts[i]) * rho0 / (g * p) + 1.0 / (g - 1.0)

    def p_of_rho0(self, rho0: float) -> float:
        if rho0 <= 0.0:
            return 0.0
        i = self._seg_idx_from_rho(rho0)
        return self.Ks[i] * (rho0 ** self.gammas[i])


class CausalStiffenedEoS(BaseEoS):
    """
    Hadronic outer EoS smoothly transitioning continuously (no density jump) at rho_t to
    a constant-sound-speed causal/stiffened core:
        p(eps) = p_t + cs2 * (eps - eps_t),   eps >= eps_t
    Thermodynamically exact baryonic density in the core from d(rho0)/rho0 = d(eps)/(eps+p):
        eps + p = (eps_t + p_t) + (1 + cs2) * (eps - eps_t)
        rho0(eps) = rho_t * [ (eps + p) / (eps_t + p_t) ]^(1 / (1 + cs2))
    """

    def __init__(
        self,
        name: str,
        base_eos: PiecewisePolytropeEoS,
        rho_trans_cgs: float,
        cs2: float,
        split: str = "train",
    ):
        self.name = name
        self.family = "causal"
        self.split = split
        self.base = base_eos
        self.cs2 = float(cs2)
        self.surface_eps = 0.0
        self.phase_transitions = []

        self.rho_t = rho_trans_cgs * RHO_CGS_TO_KM2
        self.p_t = self.base.p_of_rho0(self.rho_t)
        self.eps_t = self.base.eps_of_p(self.p_t)
        self.h_t = self.eps_t + self.p_t

    def eps_of_p(self, p: float) -> float:
        if p <= self.p_t:
            return self.base.eps_of_p(p)
        return self.eps_t + (p - self.p_t) / self.cs2

    def rho0_of_p(self, p: float) -> float:
        if p <= self.p_t:
            return self.base.rho0_of_p(p)
        eps = self.eps_of_p(p)
        return self.rho_t * ((eps + p) / self.h_t) ** (1.0 / (1.0 + self.cs2))

    def deps_dp(self, p: float) -> float:
        if p <= self.p_t:
            return self.base.deps_dp(p)
        return 1.0 / self.cs2

    def p_of_rho0(self, rho0: float) -> float:
        if rho0 <= self.rho_t:
            return self.base.p_of_rho0(rho0)
        # (eps + p) / h_t = (rho0 / rho_t)^(1 + cs2)
        # eps + p = h_t + (1 + 1/cs2) * (p - p_t)
        ep_sum = self.h_t * ((rho0 / self.rho_t) ** (1.0 + self.cs2))
        return self.p_t + (ep_sum - self.h_t) / (1.0 + 1.0 / self.cs2)


class QuarkStarEoS(BaseEoS):
    """
    Self-bound strange quark star EoS (generalized MIT Bag Model):
        p = cs2 * (eps - eps_s)
    For standard free MIT bag: cs2 = 1/3, eps_s = 4B.
    Exact baryonic rest-mass density from d(rho0)/rho0 = d(eps)/(eps+p):
        eps + p = eps_s + (1 + 1/cs2) * p
        rho0(p) = rho_s * (1 + (1 + 1/cs2) * p / eps_s)^(1 / (1 + cs2))
    where we set rho_s = eps_s (gravitational binding energy relative to zero-pressure quark matter).
    """

    def __init__(
        self,
        name: str,
        cs2: float = 1.0 / 3.0,
        eps_s_cgs: float = 4.2e14,
        split: str = "ood_quark",
    ):
        self.name = name
        self.family = "quark"
        self.split = split
        self.cs2 = float(cs2)
        self.eps_s = eps_s_cgs * RHO_CGS_TO_KM2
        self.surface_eps = self.eps_s
        self.phase_transitions = []

    def eps_of_p(self, p: float) -> float:
        if p <= 0.0:
            return self.eps_s
        return self.eps_s + p / self.cs2

    def rho0_of_p(self, p: float) -> float:
        if p <= 0.0:
            return self.eps_s
        eps = self.eps_of_p(p)
        return self.eps_s * ((eps + p) / self.eps_s) ** (1.0 / (1.0 + self.cs2))

    def deps_dp(self, p: float) -> float:
        return 1.0 / self.cs2

    def p_of_rho0(self, rho0: float) -> float:
        if rho0 <= self.eps_s:
            return 0.0
        ep_sum = self.eps_s * ((rho0 / self.eps_s) ** (1.0 + self.cs2))
        return (ep_sum - self.eps_s) / (1.0 + 1.0 / self.cs2)


class HybridPhaseTransitionEoS(BaseEoS):
    """
    Hadronic outer EoS with a sharp Maxwell constant-pressure first-order phase transition
    at pressure p_t: energy density jumps from eps_t (hadronic) to eps_t + delta_eps (quark core),
    above which the core has constant sound speed cs2_q:
        p(eps) = p_t + cs2_q * (eps - (eps_t + delta_eps)),  p > p_t.
    Exact thermodynamic consistency across Maxwell jump:
        Chemical potential mu = (eps + p) / rho0 is continuous at p_t!
        Therefore rho0 jumps across p_t as:
            rho_q_t = rho_h_t * (eps_t + delta_eps + p_t) / (eps_t + p_t)
    Exposes self.phase_transitions = [(p_t, delta_eps)] for exact tidal jump handling!
    """

    def __init__(
        self,
        name: str,
        base_eos: PiecewisePolytropeEoS,
        rho_trans_cgs: float,
        delta_eps_frac: float,
        cs2_q: float = 0.6,
        split: str = "ood_hybrid",
    ):
        self.name = name
        self.family = "hybrid"
        self.split = split
        self.base = base_eos
        self.cs2_q = float(cs2_q)
        self.surface_eps = 0.0

        self.rho_h_t = rho_trans_cgs * RHO_CGS_TO_KM2
        self.p_t = self.base.p_of_rho0(self.rho_h_t)
        self.eps_h_t = self.base.eps_of_p(self.p_t)
        self.delta_eps = float(delta_eps_frac) * self.eps_h_t
        self.eps_q_t = self.eps_h_t + self.delta_eps
        self.h_q_t = self.eps_q_t + self.p_t
        # Continuity of baryon chemical potential mu = (eps + p) / n_b across Maxwell transition:
        self.rho_q_t = self.rho_h_t * (self.h_q_t / (self.eps_h_t + self.p_t))
        self.phase_transitions = [(self.p_t, self.delta_eps)]

    def eps_of_p(self, p: float) -> float:
        if p <= self.p_t:
            return self.base.eps_of_p(p)
        return self.eps_q_t + (p - self.p_t) / self.cs2_q

    def rho0_of_p(self, p: float) -> float:
        if p <= self.p_t:
            return self.base.rho0_of_p(p)
        eps = self.eps_of_p(p)
        return self.rho_q_t * ((eps + p) / self.h_q_t) ** (1.0 / (1.0 + self.cs2_q))

    def deps_dp(self, p: float) -> float:
        if p <= self.p_t:
            return self.base.deps_dp(p)
        return 1.0 / self.cs2_q

    def p_of_rho0(self, rho0: float) -> float:
        if rho0 <= self.rho_h_t:
            return self.base.p_of_rho0(rho0)
        if rho0 <= self.rho_q_t:
            return self.p_t
        ep_sum = self.h_q_t * ((rho0 / self.rho_q_t) ** (1.0 + self.cs2_q))
        return self.p_t + (ep_sum - self.h_q_t) / (1.0 + 1.0 / self.cs2_q)


def build_eos_catalog() -> dict[str, BaseEoS]:
    """
    Construct the full catalog of 55 diverse Equations of State cleanly partitioned into:
      - 'train': 18 hadronic piecewise polytropes + 11 single polytropes + 6 causal stiffened (35 EoSs)
      - 'ood_hadronic': 8 held-out hadronic piecewise polytropes (never seen in PySR training)
      - 'ood_quark': 5 held-out self-bound strange quark stars (MIT bag + interacting QCD)
      - 'ood_hybrid': 6 held-out strong first-order phase-transition hybrid stars
    """
    catalog: dict[str, BaseEoS] = {}

    # 1. Canonical hadronic piecewise polytropes (Read et al. 2009 Table III + Skyrme/RMF)
    # Format: name: (log10_p1, Gamma1, Gamma2, Gamma3, split)
    hadronic_specs = {
        # Training set (18 diverse hadronic EoSs: soft, medium, stiff, hyperonic)
        "SLy":    (34.384, 3.005, 2.988, 2.851, "train"),
        "APR4":   (34.269, 2.830, 3.445, 3.348, "train"),
        "APR3":   (34.392, 3.166, 3.573, 3.281, "train"),
        "MPA1":   (34.495, 3.446, 3.572, 2.887, "train"),
        "ENG":    (34.437, 3.514, 3.130, 3.168, "train"),
        "H4":     (34.669, 2.909, 2.246, 2.144, "train"),
        "MS1":    (34.858, 3.224, 3.033, 1.325, "train"),
        "MS1b":   (34.855, 3.456, 3.011, 1.425, "train"),
        "ALF2":   (34.616, 4.070, 2.411, 1.890, "train"),
        "WFF1":   (34.031, 2.519, 3.791, 3.660, "train"),
        "WFF2":   (34.233, 2.888, 3.475, 3.517, "train"),
        "GNH3":   (34.648, 2.664, 2.194, 2.304, "train"),
        "BSk20":  (34.380, 3.160, 3.280, 2.850, "train"),
        "BSk21":  (34.505, 3.285, 3.250, 2.650, "train"),
        "PAL6":   (34.380, 2.227, 2.189, 2.159, "train"),
        "AP1":    (33.943, 2.442, 3.256, 2.908, "train"),
        "NL3":    (34.770, 3.400, 3.150, 2.400, "train"),
        "PCL2":   (34.507, 2.554, 1.880, 1.977, "train"),
        # Held-out OOD hadronic set (8 EoSs covering full soft-to-stiff range)
        "WFF3":   (34.283, 3.329, 2.952, 2.589, "ood_hadronic"),
        "ALF4":   (34.314, 3.009, 3.438, 1.803, "ood_hadronic"),
        "BGN1H1": (34.623, 3.258, 1.472, 2.464, "ood_hadronic"),
        "FPS":    (34.283, 2.985, 2.863, 2.600, "ood_hadronic"),
        "H3":     (34.646, 2.787, 1.951, 1.901, "ood_hadronic"),
        "BBB2":   (34.331, 3.418, 2.835, 2.832, "ood_hadronic"),
        "DD2":    (34.560, 3.300, 3.050, 2.550, "ood_hadronic"),
        "SFHo":   (34.330, 2.950, 2.950, 2.700, "ood_hadronic"),
    }
    for name, (lp1, g1, g2, g3, split) in hadronic_specs.items():
        catalog[name] = PiecewisePolytropeEoS(name, lp1, g1, g2, g3, split=split, family="hadronic")

    # 2. Single polytropes (11 EoSs, Gamma in [1.7, 3.8])
    for gamma in [1.70, 1.85, 2.00, 2.15, 2.30, 2.50, 2.75, 3.00, 3.30, 3.60, 3.80]:
        eos = PolytropeEoS(gamma=gamma, split="train")
        catalog[eos.name] = eos

    # 3. Relativistic causal / stiffened EoSs (6 EoSs, cs^2 -> 0.6, 0.8, 1.0)
    causal_specs = [
        ("Causal_SLy_15n_cs10", "SLy",  1.5 * RHO_NUC_CGS, 1.00),
        ("Causal_SLy_25n_cs10", "SLy",  2.5 * RHO_NUC_CGS, 1.00),
        ("Causal_APR4_20n_cs08", "APR4", 2.0 * RHO_NUC_CGS, 0.80),
        ("Causal_APR4_15n_cs10", "APR4", 1.5 * RHO_NUC_CGS, 1.00),
        ("Causal_H4_20n_cs06",  "H4",   2.0 * RHO_NUC_CGS, 0.60),
        ("Causal_WFF1_20n_cs09", "WFF1", 2.0 * RHO_NUC_CGS, 0.90),
    ]
    for name, base_name, rho_t, cs2 in causal_specs:
        catalog[name] = CausalStiffenedEoS(
            name=name,
            base_eos=catalog[base_name],  # type: ignore[arg-type]
            rho_trans_cgs=rho_t,
            cs2=cs2,
            split="train",
        )

    # 4. Held-out OOD Self-Bound Strange Quark Stars (5 EoSs)
    quark_specs = [
        ("MIT_Bag_cs13_B145", 1.0 / 3.0, 4.09e14),
        ("MIT_Bag_cs13_B160", 1.0 / 3.0, 6.06e14),
        ("QS_soft_cs025",     0.25,      4.50e14),
        ("QS_stiff_cs050",    0.50,      4.50e14),
        ("QS_causal_cs100",   1.00,      4.50e14),
    ]
    for name, cs2, eps_s in quark_specs:
        catalog[name] = QuarkStarEoS(name=name, cs2=cs2, eps_s_cgs=eps_s, split="ood_quark")

    # 5. Held-out OOD Strong First-Order Phase-Transition Hybrid Stars (6 EoSs)
    hybrid_specs = [
        ("Hybrid_SLy_PT18n_d05_cs05",  "SLy",  1.8 * RHO_NUC_CGS, 0.50, 0.50),
        ("Hybrid_SLy_PT22n_d08_cs08",  "SLy",  2.2 * RHO_NUC_CGS, 0.80, 0.80),
        ("Hybrid_APR4_PT20n_d06_cs10", "APR4", 2.0 * RHO_NUC_CGS, 0.60, 1.00),
        ("Hybrid_MPA1_PT16n_d07_cs07", "MPA1", 1.6 * RHO_NUC_CGS, 0.70, 0.70),
        ("Hybrid_MS1b_PT15n_d10_cs09", "MS1b", 1.5 * RHO_NUC_CGS, 1.00, 0.90),
        ("Hybrid_ENG_PT25n_d04_cs04",  "ENG",  2.5 * RHO_NUC_CGS, 0.40, 0.40),
    ]
    for name, base_name, rho_t, de_frac, cs2_q in hybrid_specs:
        catalog[name] = HybridPhaseTransitionEoS(
            name=name,
            base_eos=catalog[base_name],  # type: ignore[arg-type]
            rho_trans_cgs=rho_t,
            delta_eps_frac=de_frac,
            cs2_q=cs2_q,
            split="ood_hybrid",
        )

    return catalog
