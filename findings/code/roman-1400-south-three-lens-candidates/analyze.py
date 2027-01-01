#!/usr/bin/env python3
"""Check and recompute the numbers quoted for three Roman strong-lens candidates.

Offline, standard library only. Reads measurements.json and candidates.csv beside this file.
It recomputes derived quantities (BIC differences, detector agreement, blind-test ratios, masses)
from the frozen measurements. It does not refit the images. Exits with 1 if any check fails.
"""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MEASUREMENTS_SHA256 = "88f7acb8ac8537f02e953c248f73efb4333e8734c2ca7cb9d41b5a94d396c823"
C_KM_S, C_M_S, G, MPC_M, MSUN_KG = 299792.458, 299792458.0, 6.6743e-11, 3.0856775815e22, 1.98841e30
ARCSEC = math.pi / 648000
failures = []


def check(label, ok):
    if not ok:
        failures.append(label)


def near(a, b, rel=2e-3, absolute=0.0):
    return math.isclose(a, b, rel_tol=rel, abs_tol=absolute)


def digest(name):
    # Line endings are normalized so that a Windows checkout gives the same digest.
    return hashlib.sha256((HERE / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def reject_constant(value):
    raise ValueError(f"non-finite number in measurements.json: {value}")


def comoving_mpc(z, h0, om, n=400):
    """Line-of-sight comoving distance in flat LambdaCDM (Simpson's rule)."""
    f = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    h = z / n
    total = f(0) + f(z) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return C_KM_S / h0 * total * h / 3


def einstein(theta_arcsec, z_l, z_s, h0, om):
    """Mass inside the Einstein radius (Suns) and isothermal velocity dispersion (km/s)."""
    chi_l, chi_s = comoving_mpc(z_l, h0, om), comoving_mpc(z_s, h0, om)
    d_l, d_s, d_ls = chi_l / (1 + z_l), chi_s / (1 + z_s), (chi_s - chi_l) / (1 + z_s)
    theta = theta_arcsec * ARCSEC
    mass = theta**2 * C_M_S**2 / (4 * G) * d_l * d_s / d_ls * MPC_M / MSUN_KG
    return mass, C_KM_S * math.sqrt(theta / (4 * math.pi) * d_s / d_ls)


def tension(a, b):
    return abs(a[0] - b[0]) / math.hypot(a[1], b[1])


def main():
    check("measurements.json digest", digest("measurements.json") == MEASUREMENTS_SHA256)
    data = json.loads((HERE / "measurements.json").read_text(encoding="utf-8"), parse_constant=reject_constant)
    check("candidates.csv digest", digest("candidates.csv") == data["candidates_csv_sha256"])
    with open(HERE / "candidates.csv", encoding="utf-8", newline="") as handle:
        table = {row["name"]: row for row in csv.DictReader(handle)}
    check("three candidates in both files", len(data["candidates"]) == 3 and set(table) == {c["name"] for c in data["candidates"]})

    s = data["search"]
    print(f"Search: {s['galaxies_screened']} galaxies screened, {s['galaxies_scored']} scored, {s['coadds_processed']} coadds, {s['area_deg2']:.2f} deg2")
    for mag, r in s["injection_recovery"].items():
        print(f"  simulated arcs at {float(mag):.0f} AB: {r['recovered']}/{r['injected']} = {100 * r['recovered'] / r['injected']:.0f}% recovered")
    k = s["control_false_positives"]
    print(f"  ordinary galaxies flagged: {k['k']}/{k['n']} = {100 * k['k'] / k['n']:.1f}%")

    cosmo = data["cosmology"]
    h0, om = cosmo["H0_km_s_Mpc"], cosmo["omega_m"]
    for c in data["candidates"]:
        row, lens, bic, blind, parts = table[c["name"]], c["lens_model"], c["bic"], c["blind_arc_only"], c["separate_detectors"]
        name = c["name"]
        for column, value in (("ra_deg", c["ra_deg"]), ("dec_deg", c["dec_deg"]), ("theta_e_arcsec", lens["theta_e_arcsec"][0]), ("theta_e_err", lens["theta_e_arcsec"][1]),
                              ("axis_ratio", lens["axis_ratio"][0]), ("shear", lens["shear"][0]), ("magnification", lens["magnification"][0]), ("chi2_red", lens["chi2_red"]),
                              ("g_minus_r", c["des_mag_auto"]["g"] - c["des_mag_auto"]["r"]), ("flux_ratio_observed", blind["flux_ratio_observed"][0]),
                              ("blind_flux_ratio_predicted", blind["flux_ratio_predicted"]), ("blind_p_flux", blind["p_flux"])):
            digits = len(row[column].partition(".")[2])
            check(f"{name} {column} table agrees", abs(float(row[column]) - value) <= 0.5001 * 10**-digits)

        print(f"\n{name}  (DES {c['des_coadd_object_id']}, {c['band']}, {c['n_exposures']} exposures): {lens['reading']}")
        print(f"  Einstein radius {lens['theta_e_arcsec'][0]:.3f} +/- {lens['theta_e_arcsec'][1]:.3f} arcsec, magnification {lens['magnification'][0]:.1f} +/- {lens['magnification'][1]:.1f}")
        unlensed = {m: bic[m] for m in ("smooth_galaxy", "galaxy_plus_arc", "galaxy_plus_arc_plus_companion", "galaxy_plus_two_arcs")}
        best = min(unlensed, key=unlensed.get)
        best_gap, no_shear_gap = unlensed[best] - bic["lens_with_shear"], unlensed[best] - bic["lens_without_shear"]
        print(f"  delta BIC (positive favors lens): {unlensed['smooth_galaxy'] - bic['lens_with_shear']:+.0f} over smooth galaxy; best unlensed = {best}: {best_gap:+.0f} with shear, {no_shear_gap:+.0f} without")
        check(f"{name} reading follows from BIC", (best_gap > 10) == (lens["reading"] == "lens preferred"))

        a, b = parts["half_a"], parts["half_b"]
        label = lambda h: "+".join(h["detectors"])
        check(f"{name} detectors differ", not set(a["detectors"]) & set(b["detectors"]))
        check(f"{name} exposure count", len(a["exposures"]) + len(b["exposures"]) == c["n_exposures"] < s["exposures_required_by_preset_rule"])
        for part, text in (("whole", "all lensed light"), ("counter", "counter feature")):
            print(f"  {text}, observed/model: {label(a)} {a[part][0]:.2f} +/- {a[part][1]:.2f}, {label(b)} {b[part][0]:.2f} +/- {b[part][1]:.2f} -> differ by {tension(a[part], b[part]):.1f} sigma")
        if "separate_visit" in parts:
            v = parts["separate_visit"]
            print(f"  separate visit {label(v)}: all light {v['whole'][0]:.2f} +/- {v['whole'][1]:.2f}, counter feature {v['counter'][0]:.2f} +/- {v['counter'][1]:.2f}")

        (px, py), (ox, oy), (ratio, ratio_err) = blind["predicted_xy_arcsec"], blind["observed_xy_arcsec"], blind["flux_ratio_observed"]
        low, high = blind["flux_ratio_95"]
        print(f"  blind arc-only test: position miss {math.hypot(ox - px, oy - py):.3f} arcsec; counter/arc flux {blind['flux_ratio_predicted']:.3f} predicted (95%: {low:.2f} to {high:.2f}), "
              f"{ratio:.3f} +/- {ratio_err:.3f} seen, ratio {ratio / blind['flux_ratio_predicted']:.2f}, p = {blind['p_flux']:.3f}: {blind['outcome']}")
        if not blind["outcome"].startswith("no secure"):
            check(f"{name} blind outcome follows from p", blind["outcome"].startswith("consistent") == (min(blind["p_flux"], blind["p_position"]) > 0.046))

        color = c["decam_arc_bluer_sigma"]
        check(f"{name} 14 color checks", len(color["all_checks"]) == 14)
        print(f"  DECam arc bluer than galaxy: {color['nominal']:.1f} sigma, {min(color['all_checks'].values()):.1f} in the worst of 14 checks; failed checks: {len(color['failed_checks'])}")

        masses = []
        for g in c["illustrative_masses"]:
            mass, sigma = einstein(lens["theta_e_arcsec"][0], g["z_l"], g["z_s"], h0, om)
            check(f"{name} mass at z {g['z_l']}, {g['z_s']}", near(mass, g["mass_msun"]) and near(sigma, g["sigma_km_s"]))
            masses.append((g["z_l"], g["z_s"], mass, sigma))
        z_l, z_s, mass, sigma = next(m for m in masses if m[:2] == (0.4, 1.8))
        print(f"  if z = {z_l} and {z_s} (assumed, not measured): mass {mass / 1e11:.1f}e11 Suns, sigma {sigma:.0f} km/s")

    print(f"\n{'FAILED: ' + '; '.join(failures) if failures else 'All checks passed.'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
