#!/usr/bin/env python3
"""
Standalone stdlib-only verification script for COS-z13-2
([CAS2024] COS-z13-2; RA 150.017667 deg, Dec +2.036442 deg).

Recomputes every headline multi-epoch fade statistic, dither shift,
inter-exposure astrometric drift limit, Solar System distance bound,
z ~ 5.15 extreme emission-line galaxy (EELG) equivalent-width floor,
and steady control-galaxy check directly from the attached CSV tables.
"""
from __future__ import annotations

import csv
import math
import pathlib


HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def flux_to_ab(flux_nJy: float) -> float:
    return -2.5 * math.log10(flux_nJy * 1e-9 / 3631.0)


def main() -> int:
    phot = {r["tag"]: r for r in load_csv("photometry_multiepoch.csv")}
    cals = load_csv("cal_exposures_2023.csv")
    ctrls = load_csv("control_galaxies.csv")

    print("=== 1. MULTI-EPOCH PHOTOMETRY & MODEL-INDEPENDENT FADE SIGNIFICANCE ===")
    # Wavelength interpolation fraction for 3.56 um between 2.77 um and 4.44 um
    w = (3.56 - 2.77) / (4.44 - 2.77)

    dt_days = float(phot["2025_p5893_o002_f356w"]["mjd_beg"]) - float(phot["2023_p1727_f277w"]["mjd_beg"])
    dt_yr = dt_days / 365.25
    print(f"Baseline (2023-04-11 to 2025-04-27): {dt_days:.2f} d ({dt_yr:.2f} yr)")

    for ap, fcol, ecol in [("0.15\"", "flux_r015_nJy", "err_emp_r015_nJy"),
                           ("0.20\"", "flux_r020_nJy", "err_emp_r020_nJy")]:
        f277 = float(phot["2023_p1727_f277w"][fcol])
        e277 = float(phot["2023_p1727_f277w"][ecol])
        f444 = float(phot["2023_p1727_f444w"][fcol])
        e444 = float(phot["2023_p1727_f444w"][ecol])
        f356 = float(phot["2025_p5893_o002_f356w"][fcol])
        e356 = float(phot["2025_p5893_o002_f356w"][ecol])
        f360 = float(phot["2025_p6480_f360m"][fcol])
        e360 = float(phot["2025_p6480_f360m"][ecol])

        f_pred = (1.0 - w) * f277 + w * f444
        e_pred = math.hypot((1.0 - w) * e277, w * e444)

        w356 = 1.0 / (e356 ** 2)
        w360 = 1.0 / (e360 ** 2)
        f_comb = (f356 * w356 + f360 * w360) / (w356 + w360)
        e_comb = 1.0 / math.sqrt(w356 + w360)

        sig_f356 = (f_pred - f356) / math.hypot(e_pred, e356)
        sig_comb = (f_pred - f_comb) / math.hypot(e_pred, e_comb)
        sig_f444 = (f444 - f_comb) / math.hypot(e444, e_comb)

        ul3_cons = max(0.0, f_comb) + 3.0 * e_comb
        ul3_meas = f_comb + 3.0 * e_comb
        fade_x_cons = f_pred / ul3_cons
        fade_mag_cons = 2.5 * math.log10(fade_x_cons)
        fade_x_meas = f_pred / ul3_meas
        fade_mag_meas = 2.5 * math.log10(fade_x_meas)

        print(f"Aperture r = {ap}:")
        print(f"  2023 F277W = {f277:+.1f} +/- {e277:.1f} nJy (S/N = {f277/e277:+.2f}, AB = {flux_to_ab(f277):.2f})")
        print(f"  2023 F444W = {f444:+.1f} +/- {e444:.1f} nJy (S/N = {f444/e444:+.2f}, AB = {flux_to_ab(f444):.2f})")
        print(f"  2023 linear interp (3.56 um) = {f_pred:+.2f} +/- {e_pred:.2f} nJy (AB = {flux_to_ab(f_pred):.2f})")
        print(f"  2025 F356W = {f356:+.1f} +/- {e356:.1f} nJy | F360M = {f360:+.1f} +/- {e360:.1f} nJy")
        print(f"  2025 combined (F356W+F360M) = {f_comb:+.2f} +/- {e_comb:.2f} nJy")
        print(f"  Fade significance: {sig_comb:.2f} sigma (combined), {sig_f356:.2f} sigma (F356W only), {sig_f444:.2f} sigma (vs F444W alone)")
        print(f"  3-sigma UL (zero-floored): < {ul3_cons:.2f} nJy (AB > {flux_to_ab(ul3_cons):.2f}) -> fade > {fade_x_cons:.2f}x (> {fade_mag_cons:.2f} mag)")
        print(f"  3-sigma UL (F_2025+3sig):  < {ul3_meas:.2f} nJy (AB > {flux_to_ab(ul3_meas):.2f}) -> fade > {fade_x_meas:.2f}x (> {fade_mag_meas:.2f} mag)")

        if ap == "0.15\"":
            col_277_444 = flux_to_ab(f277) - flux_to_ab(f444)
            ecol_277_444 = math.hypot(1.0857 * e277 / f277, 1.0857 * e444 / f444)
            print(f"  2023 color [F277W] - [F444W] = {col_277_444:+.2f} +/- {ecol_277_444:.2f} AB mag")
            assert abs(sig_comb - 8.46) < 0.02
            assert abs(sig_f444 - 4.67) < 0.02
        else:
            assert abs(sig_comb - 6.65) < 0.02

    print("\n=== 2. INDIVIDUAL 2023 _cal.fits DITHER SHIFT & ASTROMETRIC DRIFT ===")
    f277_cals = [c for c in cals if c["filter"] == "F277W"]
    f444_cals = [c for c in cals if c["filter"] == "F444W"]
    shift_f277 = math.hypot(
        float(f277_cals[1]["det_x"]) - float(f277_cals[0]["det_x"]),
        float(f277_cals[1]["det_y"]) - float(f277_cals[0]["det_y"]),
    )
    shift_f444 = math.hypot(
        float(f444_cals[1]["det_x"]) - float(f444_cals[0]["det_x"]),
        float(f444_cals[1]["det_y"]) - float(f444_cals[0]["det_y"]),
    )
    mjds = [float(c["mjd_avg"]) for c in cals]
    dt_span_min = (max(mjds) - min(mjds)) * 1440.0
    t_hr = [(m - min(mjds)) * 24.0 for m in mjds]
    dras = [float(c["dra_mas"]) for c in cals]
    ddecs = [float(c["ddec_mas"]) for c in cals]
    # Ordinary least squares linear slope
    t_mean = sum(t_hr) / len(t_hr)
    denom = sum((t - t_mean) ** 2 for t in t_hr)
    slope_ra = sum((t - t_mean) * (y - sum(dras) / len(dras)) for t, y in zip(t_hr, dras)) / denom
    slope_dec = sum((t - t_mean) * (y - sum(ddecs) / len(ddecs)) for t, y in zip(t_hr, ddecs)) / denom
    drift_as_hr = math.hypot(slope_ra, slope_dec) / 1000.0
    # Mean F444W minus mean F277W position
    m_ra_277 = sum(float(c["dra_mas"]) for c in f277_cals) / 2.0
    m_dec_277 = sum(float(c["ddec_mas"]) for c in f277_cals) / 2.0
    m_ra_444 = sum(float(c["dra_mas"]) for c in f444_cals) / 2.0
    m_dec_444 = sum(float(c["ddec_mas"]) for c in f444_cals) / 2.0
    filt_shift_mas = math.hypot(m_ra_444 - m_ra_277, m_dec_444 - m_dec_277)
    filt_dt_min = (sum(float(c["mjd_avg"]) for c in f444_cals) / 2.0 - sum(float(c["mjd_avg"]) for c in f277_cals) / 2.0) * 1440.0
    n_dnu_tot = sum(int(c["n_dnu_5x5"]) for c in cals)
    print(f"  Detector dither shifts: F277W = {shift_f277:.2f} px, F444W = {shift_f444:.2f} px (total DO_NOT_USE pixels = {n_dnu_tot})")
    print(f"  Total baseline = {dt_span_min:.1f} min | F444W-F277W shift = {filt_shift_mas:.1f} mas over {filt_dt_min:.1f} min")
    print(f"  Linear astrometric drift = {drift_as_hr:.4f} arcsec/hr ({drift_as_hr*1000:.1f} mas/hr)")
    # Earth transverse reflex motion at (150.017667, +2.036442) on 2023-04-11 (elongation 129.4 deg): 98.48 arcsec*AU/hr
    reflex_const = 98.480
    # Conservative 2x margin (~0.065"/hr) still requires delta > 1,500 AU
    delta_min_au = reflex_const / max(drift_as_hr * 2.0, 0.065)
    print(f"  Solar System bound (2x drift margin vs 98.48 arcsec*AU/hr Earth reflex): delta > {delta_min_au:.0f} AU")
    assert shift_f277 > 95.0 and n_dnu_tot == 0 and delta_min_au > 1500.0

    print("\n=== 3. STEADY z ~ 5.15 EELG EQUIVALENT-WIDTH LOWER BOUND ===")
    f277 = float(phot["2023_p1727_f277w"]["flux_r015_nJy"])
    f444 = float(phot["2023_p1727_f444w"]["flux_r015_nJy"])
    e356 = float(phot["2025_p5893_o002_f356w"]["err_emp_r015_nJy"])
    e360 = float(phot["2025_p6480_f360m"]["err_emp_r015_nJy"])
    e_cont = 1.0 / math.sqrt(1.0 / e356**2 + 1.0 / e360**2)
    z_eelg = 5.15
    dlam_277 = 6830.0   # Angstrom effective width of F277W
    dlam_444 = 10240.0  # Angstrom effective width of F444W
    for nsig in (3.0, 2.0):
        f_cont_ul = nsig * e_cont
        ew0_o3 = (f277 / f_cont_ul - 1.0) * dlam_277 / (1.0 + z_eelg)
        ew0_ha = (f444 / f_cont_ul - 1.0) * dlam_444 / (1.0 + z_eelg)
        print(f"  {nsig:.0f}-sigma continuum UL ({f_cont_ul:.2f} nJy): EW_0([OIII]+Hbeta) > {ew0_o3:.0f} A, EW_0(Halpha) > {ew0_ha:.0f} A (Case B nebular ceiling ~ 3,200 A)")
        if nsig == 3.0:
            assert ew0_ha > 4200.0
        else:
            assert ew0_ha > 7100.0

    print("\n=== 4. STEADY CONTROL GALAXIES & ARCHIVAL HST NULLS ===")
    for c in ctrls:
        f23 = 0.5 * (float(c["f277w_2023_nJy"]) + float(c["f444w_2023_nJy"]))
        f25 = float(c["f356w_2025_nJy"])
        print(f"  {c['control_id']:12s} (sep {float(c['sep_arcsec']):5.2f}\"): 2023 mean={f23:5.1f} nJy, 2025 F356W={f25:5.1f} nJy")
    for htag in ("2004_hst_f814w", "2015_hst_f160w", "2026_hst_f814w"):
        r = phot[htag]
        print(f"  {htag:16s} ({r['date_obs']} {r['filter']}): {float(r['flux_r020_nJy']):+.1f} +/- {float(r['err_emp_r020_nJy']):.1f} nJy (S/N = {float(r['snr_r020']):+.2f})")

    print("\nALL VERIFICATION ASSERTIONS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
