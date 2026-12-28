"""Standalone verification script: reproduces all manuscript, Zenodo, and SkyDex counts from CSV tables."""
import csv
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data") if os.path.isdir(os.path.join(HERE, "data")) else HERE


def load_csv(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def is_true(v):
    return str(v).strip().lower() in ("true", "1")


def fval(v):
    try:
        x = float(v)
        return x if math.isfinite(x) else float("nan")
    except Exception:
        return float("nan")


def median(vals):
    s = sorted(x for x in vals if math.isfinite(x))
    n = len(s)
    assert n > 0
    return 0.5 * (s[n // 2 - 1] + s[n // 2]) if n % 2 == 0 else s[n // 2]


def main():
    passes = load_csv("passes.csv")
    controls = load_csv("controls.csv")
    s1_p = load_csv("single_exp_passes.csv")
    s1_c = load_csv("single_exp_controls.csv")
    vet_m = load_csv("VETTED_MISCLASSIFICATIONS.csv")
    vet_s1 = load_csv("VETTED_SINGLE_EXP_MISCLASS.csv")
    m20 = load_csv("MASTER_20_MISCLASSIFIED_ZPIX_PHOTOZ.csv")
    hor = load_csv("HORIZONS_AUDIT.csv")
    orb = load_csv("orbit_check_all326.csv")
    f2 = load_csv("second_flux_measurement.csv")
    tax = load_csv("desi_asteroid_reflectance_taxonomy.csv")
    with open(os.path.join(DATA, "VERIFICATION_GATES.json"), encoding="utf-8") as fh:
        gates = json.load(fh)

    # Pillar 1: Detection counts & negative controls
    meas = [r for r in passes if math.isfinite(fval(r["s_tot"]))]
    m_tgt = [r for r in meas if r["mode"] == "multi_exp_tgt"]
    m_sky = [r for r in meas if r["mode"] == "sky_fibre"]
    det_tgt = sum(1 for r in m_tgt if is_true(r["detected"]))
    det_sky = sum(1 for r in m_sky if is_true(r["detected"]))
    det_s3 = det_tgt + det_sky

    def is_gold(r):
        if not is_true(r["detected"]) or not (fval(r["s_tot"]) > 6.0):
            return False
        arms = [fval(r["s_b"]), fval(r["s_r"]), fval(r["s_z"])]
        valid = [a for a in arms if math.isfinite(a)]
        return len(valid) >= 2 and all(a > 1.5 for a in valid)

    gold_real = sum(1 for r in meas if is_gold(r))
    c_sh = [r for r in controls if r["control_type"] == "shifted_sky" and math.isfinite(fval(r["s_tot"]))]
    c_na = [r for r in controls if r["control_type"] == "non_asteroid_exposure" and math.isfinite(fval(r["s_tot"]))]
    c_st = [r for r in controls if r["control_type"] == "standard_star_same_exposure" and math.isfinite(fval(r["s_tot"]))]

    s1_det = sum(1 for r in s1_p if is_true(r.get("phot_excess_detected", "")))
    s1_tot = sum(1 for r in s1_p if math.isfinite(fval(r.get("s_phot_tot", ""))))
    s1c_det = sum(1 for r in s1_c if is_true(r.get("phot_excess_detected", "")))
    s1c_tot = sum(1 for r in s1_c if math.isfinite(fval(r.get("s_phot_tot", ""))))

    assert (det_tgt, len(m_tgt)) == (241, 429)
    assert (det_sky, len(m_sky)) == (13, 29)
    assert (det_s3, len(meas)) == (254, 458)
    assert gold_real == 219
    assert (sum(1 for r in c_sh if is_true(r["detected"])), len(c_sh)) == (13, 308)
    assert sum(1 for r in c_sh if is_gold(r)) == 5
    assert (sum(1 for r in c_na if is_true(r["detected"])), len(c_na)) == (30, 639)
    assert (sum(1 for r in c_st if is_true(r["detected"])), len(c_st)) == (71, 4974)
    assert (s1_det, s1_tot) == (72, 363)
    assert (s1c_det, s1c_tot) == (9, 120)
    assert det_s3 + s1_det == 326

    # Pillar 2: Independent Horizons, DOP853 orbit check, and second flux code
    assert all(v["passed"] for v in gates.values())
    h_diffs = [fval(r["diff_miss_arcsec"]) for r in hor if math.isfinite(fval(r["diff_miss_arcsec"]))]
    h_diffs += [abs(fval(r["horizons_miss_arcsec"]) - fval(r["miss_arcsec"])) for r in vet_s1 if math.isfinite(fval(r["horizons_miss_arcsec"]))]
    h_med = median(h_diffs)
    assert len(h_diffs) == 34 and h_med < 0.02

    assert len(orb) == 326 and len({r["asteroid"] for r in orb}) == 326
    dop_diffs = [fval(r["diff_arcsec"]) for r in orb]
    assert all(d < 1.32 for d in dop_diffs)
    assert sum(1 for d in dop_diffs if d < 0.10) == 323
    dop_med = median(dop_diffs)
    assert dop_med < 0.005

    f2_col = "detected_second"
    f2_conf = sum(1 for r in f2 if is_true(r[f2_col]))
    assert len(f2) == 254 and f2_conf == 236

    # Pillar 3: 20 ZWARN=0 misclassifications (16 confirmed + 4 probable; 17/20 zpix primary corrupted; 20/20 photo-z)
    assert len(vet_m) == 116 and len(m20) == 20
    zpix_corr = sum(1 for r in m20 if is_true(r["zpix_primary_corrupted"]))
    has_zphot = sum(1 for r in m20 if math.isfinite(fval(r["z_phot_median"])) and fval(r["z_phot_median"]) > 0.20)
    spec_repaired = sum(1 for r in m20 if str(r["zpix_clean_alt"]).strip() != "")
    n_confirmed = sum(
        1 for r in m20
        if r["prior_verdict"].startswith("CONFIRMED_") or r["TARGETID"] == "39627836708885278"
    )
    n_probable = len(m20) - n_confirmed
    assert (n_confirmed, n_probable) == (16, 4)
    assert zpix_corr == 17 and spec_repaired == 3 and has_zphot == 20

    # Pillar 4: 98-asteroid 3-arm ADC reflectance taxonomy
    assert len(tax) == 98
    n_prior_tax = sum(1 for r in tax if str(r["spec_T"]).strip() != "" or str(r["spec_B"]).strip() != "")
    n_unclass = len(tax) - n_prior_tax
    n_alb = sum(1 for r in tax if math.isfinite(fval(r["albedo"])))
    assert (n_prior_tax, n_unclass, n_alb) == (1, 97, 48)

    print(
        f"ALL 4 PILLARS VERIFIED OK: detected={det_s3 + s1_det} unique asteroids "
        f"(multi_tgt={det_tgt}/{len(m_tgt)}, sky={det_sky}/{len(m_sky)}, single_exp={s1_det}/{s1_tot}); "
        f"gold={gold_real}/{len(meas)} vs shifted=5/{len(c_sh)}; "
        f"Horizons_med={h_med:.4f}\" (N={len(h_diffs)}), DOP853_med={dop_med:.4f}\" (326/326), second_flux={f2_conf}/254; "
        f"misclassified=20 ({n_confirmed} confirmed + {n_probable} probable, {zpix_corr}/20 zpix primary corrupted, {has_zphot}/20 extragalactic photo-z); "
        f"taxonomy={len(tax)} asteroids ({n_unclass} newly classified, {n_alb} with WISE/IRAS albedos)."
    )


if __name__ == "__main__":
    main()
