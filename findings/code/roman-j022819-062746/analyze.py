#!/usr/bin/env python3
"""Reproducible astrometric, SED blackbody, and cosmology check for Roman J022819.08-062746.7.

Reads derived Roman WFI Level-4 photometry (`photometry.csv`) and Level-3 raw-pixel
null-control results (`null_control.json`) from NASA Roman Space Telescope Program 1400
(XMM-LSS, skycell 038m06x64y42).
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
H_C_OVER_K_UM_K = 14387.77  # h*c/k_B in um * K


def angular_diameter_distance_mpc(z: float, h0: float = 67.4, om: float = 0.315) -> float:
    """Flat-LambdaCDM angular diameter distance D_A(z) in Mpc via midpoint quadrature."""
    c_km_s = 299792.458
    n = 1000
    zs = (np.arange(n) + 0.5) * (z / n)
    ez = np.sqrt(om * (1.0 + zs) ** 3 + (1.0 - om))
    dc = (c_km_s / h0) * float(np.sum(1.0 / ez) * (z / n))
    return dc / (1.0 + z)


def fit_blackbody_ab(lam_um: np.ndarray, abmag: np.ndarray) -> tuple[float, float, float]:
    """Fit an observed-frame Planck blackbody spectrum to AB magnitudes."""
    def model(temp_k: float) -> tuple[np.ndarray, float]:
        f_nu = (lam_um ** -3) / (np.exp(H_C_OVER_K_UM_K / (lam_um * temp_k)) - 1.0)
        m_raw = -2.5 * np.log10(f_nu)
        offset = float(np.mean(abmag - m_raw))
        return m_raw + offset, offset

    res = minimize_scalar(
        lambda t: float(np.sqrt(np.mean((abmag - model(t)[0]) ** 2))),
        bounds=(2000.0, 30000.0),
        method="bounded",
    )
    t_best = float(res.x)
    _, off = model(t_best)
    return t_best, float(res.fun), off


def main() -> None:
    with (HERE / "photometry.csv").open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    ras = np.array([float(r["ra_deg"]) for r in rows])
    decs = np.array([float(r["dec_deg"]) for r in rows])
    ra_mean = float(np.mean(ras))
    dec_mean = float(np.mean(decs))
    cdec = math.cos(math.radians(dec_mean))
    pos_rms_arcsec = float(np.hypot(np.std(ras) * cdec, np.std(decs)) * 3600.0)

    by_filter: dict[str, list[tuple[float, float, float]]] = {}
    for r in rows:
        by_filter.setdefault(r["filter"], []).append(
            (float(r["lambda_um"]), float(r["aper04_abmag"]), float(r["host_kron_abmag"]))
        )

    lams, sn_mags, host_mags = [], [], []
    for flt in ("F087", "F106", "F129", "F146", "F213"):
        pts = by_filter[flt]
        lams.append(pts[0][0])
        sn_mags.append(float(np.median([p[1] for p in pts])))
        host_mags.append(float(np.median([p[2] for p in pts])))

    lams_arr = np.array(lams)
    sn_arr = np.array(sn_mags)
    t_obs, bb_rms, bb_off = fit_blackbody_ab(lams_arr, sn_arr)

    # Host galaxy DES J022819.16-062746.5 / Legacy DR9 8000293135005139 (z_phot = 0.79 +- 0.23)
    host_ra, host_dec = 37.079838, -6.462936
    offset_arcsec = float(math.hypot((host_ra - ra_mean) * cdec, host_dec - dec_mean) * 3600.0)
    z_phot = 0.79
    da_mpc = angular_diameter_distance_mpc(z_phot)
    dl_mpc = da_mpc * (1.0 + z_phot) ** 2
    scale_kpc_per_arcsec = da_mpc * 1000.0 * (math.pi / (180.0 * 3600.0))
    proj_kpc = offset_arcsec * scale_kpc_per_arcsec
    dist_mod = 5.0 * math.log10(dl_mpc * 1e6 / 10.0)
    t_rest = t_obs * (1.0 + z_phot)
    # Approximate rest-frame ~485 nm (g/B-band) absolute magnitude including -2.5*log10(1+z) bandwidth term
    m_abs_rest = sn_mags[0] - dist_mod + 2.5 * math.log10(1.0 + z_phot)

    null_data = json.loads((HERE / "null_control.json").read_text(encoding="utf-8"))

    print(f"Target: Roman J022819.08-062746.7 (n={len(rows)} visits, 5 bands)")
    print(f"  Mean J2000: RA = {ra_mean:.6f} deg, Dec = {dec_mean:.6f} deg (RMS = {pos_rms_arcsec:.4f}\")")
    print(f"  5-band SN SED (AB): " + ", ".join(f"{f}={m:.2f}" for f, m in zip(("F087","F106","F129","F146","F213"), sn_mags)))
    print(f"  5-band Host SED (AB): " + ", ".join(f"{f}={m:.2f}" for f, m in zip(("F087","F106","F129","F146","F213"), host_mags)))
    print(f"  Planck BB fit: T_obs = {t_obs:.0f} K (rms = {bb_rms:.4f} mag) -> T_rest(z={z_phot}) = {t_rest:.0f} K")
    print(f"  Host offset: {offset_arcsec:.2f}\" -> {proj_kpc:.1f} kpc at z={z_phot} (D_L={dl_mpc:.0f} Mpc, mu={dist_mod:.2f}, M_485nm={m_abs_rest:.2f})")
    print(f"  Raw-pixel ASDF null control: {json.dumps(null_data)}")


if __name__ == "__main__":
    main()
