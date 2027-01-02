#!/usr/bin/env python3
"""Standalone verification script for [D75b] Star 6 (Gaia DR4 509781389340597888).

Reproduces:
  1. Exact 3x3 ICRS -> Galactic (U, V, W) and peculiar velocity after flat-disk
     rotation subtraction (V_c = 235 km/s, R_0 = 8.2 kpc, Schonrich+2010 solar reflex)
     across Gaia DR3, Gaia DR4 zero-point-corrected, and Gaia DR4 raw parallaxes.
  2. Gaia DR3 vs DR4 astrometric stability (Delta_plx = 0.45 sigma, Delta_pm = 0.142 mas/yr).
  3. Dust-insensitive K-band absolute magnitude M_K and AllWISE W1-W4 dust excess.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

AG = [
    [-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
    [ 0.4941094278755837, -0.4448296299600112,  0.7469822444972189],
    [-0.8676661490190047, -0.1980763734312015,  0.4559837761750669],
]

RA_DEG = 23.79046309201007
DEC_DEG = 60.286108578512284

DATA = {
    "dr3": {"plx": 0.1499, "plx_err": 0.0380, "pmra": 0.077, "pmdec": 0.960, "rv": -56.564},
    "dr4_zp": {"plx": 0.13232463 - (-0.06022241), "plx_err": 0.00885913, "pmra": 0.213844, "pmdec": 0.998214, "rv": -56.564},
    "dr4_raw": {"plx": 0.13232463, "plx_err": 0.00885913, "pmra": 0.213844, "pmdec": 0.998214, "rv": -56.564},
}
K_2MASS = 5.262
J_2MASS = 6.849
W1_ALLWISE = 5.167
W4_ALLWISE = 4.265


def mv(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


def kinematics(plx: float, pmra: float, pmdec: float, rv: float) -> dict[str, float]:
    ra, dec = math.radians(RA_DEG), math.radians(DEC_DEG)
    p = [-math.sin(ra), math.cos(ra), 0.0]
    q = [-math.sin(dec) * math.cos(ra), -math.sin(dec) * math.sin(ra), math.cos(dec)]
    r = [math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)]
    r_gal = mv(AG, r)
    d_kpc = 1.0 / plx
    k = 4.74047 / plx
    v_icrs = [rv * r[i] + k * (pmra * p[i] + pmdec * q[i]) for i in range(3)]
    uh, vh, wh = mv(AG, v_icrs)
    R0, Vc = 8.2, 235.0
    x, y, z = R0 - d_kpc * r_gal[0], d_kpc * r_gal[1], d_kpc * r_gal[2]
    R = math.hypot(x, y)
    u_circ, v_circ = Vc * (y / R), Vc * (x / R)
    du = (uh + 11.1) - u_circ
    dv = (vh + 12.24 + Vc) - v_circ
    dw = wh + 7.25
    v3 = math.sqrt(du * du + dv * dv + dw * dw)
    m_k = K_2MASS - 5.0 * math.log10(d_kpc * 1000.0) + 5.0
    return {
        "d_kpc": round(d_kpc, 2),
        "z_kpc": round(z, 3),
        "R_kpc": round(R, 2),
        "dU_kms": round(du, 1),
        "dV_kms": round(dv, 1),
        "dW_kms": round(dw, 1),
        "v_pec_3d_kms": round(v3, 1),
        "M_K": round(m_k, 2),
    }


def main() -> int:
    out = {
        "source_id": 509781389340597888,
        "simbad_id": "[D75b] Star 6",
        "allwise_id": "J013509.72+601710.1",
        "dr3_dr4_plx_sigma": round(abs(DATA["dr4_raw"]["plx"] - DATA["dr3"]["plx"]) / math.hypot(DATA["dr4_raw"]["plx_err"], DATA["dr3"]["plx_err"]), 2),
        "J_minus_K": round(J_2MASS - K_2MASS, 2),
        "W1_minus_W4": round(W1_ALLWISE - W4_ALLWISE, 2),
        "lpv_period_d": 1600.1,
        "kinematics": {k: kinematics(v["plx"], v["pmra"], v["pmdec"], v["rv"]) for k, v in DATA.items()},
    }
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
