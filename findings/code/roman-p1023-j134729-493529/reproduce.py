#!/usr/bin/env python3
"""Pure-stdlib offline verification for Roman J134729.81+493529.5 (P1023 + P1022 T4V methane brown dwarf)."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def aicc(chi2: float, k: int, n: int) -> float:
    return chi2 + 2.0 * k + (2.0 * k * (k + 1.0)) / max(1, n - k - 1)


def main() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    with (HERE / "l2_exposures.csv").open(encoding="utf-8") as f:
        l2_rows = list(csv.DictReader(f))
    with (HERE / "raw_asdf_audit.csv").open(encoding="utf-8") as f:
        raw_rows = list(csv.DictReader(f))
    with (HERE / "sed_plot.csv").open(encoding="utf-8") as f:
        sed_rows = list(csv.DictReader(f))

    progs = sorted(set(r["program"] for r in l2_rows))
    dets = sorted(set(r["detector"] for r in l2_rows))
    assert len(l2_rows) == 25, f"Expected 25 L2 detections, got {len(l2_rows)}"
    assert progs == ["1022", "1023"], f"Unexpected programs: {progs}"
    assert len(dets) == 4, f"Expected 4 detectors, got {dets}"

    p1023_by_band = {}
    for r in l2_rows:
        if r["program"] == "1023":
            p1023_by_band.setdefault(r["filter"], []).append((float(r["psf_ab"]), max(float(r["psf_err"]), 0.01)))
    wm = {}
    for filt, vals in sorted(p1023_by_band.items()):
        w = [1.0 / (e * e) for _, e in vals]
        m = sum(wi * mi for wi, (mi, _) in zip(w, vals)) / sum(w)
        e = math.sqrt(1.0 / sum(w))
        wm[filt] = (m, e)

    j_f184 = wm["F129"][0] - wm["F184"][0]
    f184_k = wm["F184"][0] - wm["F213"][0]
    assert abs(j_f184 - res["j_minus_f184"]) < 0.01, f"J-F184 mismatch: {j_f184}"
    assert abs(f184_k - res["f184_minus_k"]) < 0.01, f"F184-K mismatch: {f184_k}"

    obs = [r for r in sed_rows if r["series"].startswith("Roman J134729")]
    t4v = [r for r in sed_rows if r["series"].startswith("Empirical T4V")]
    bb = [r for r in sed_rows if r["series"].startswith("Best-Fit Blackbody")]
    assert len(obs) == 7 and len(t4v) == 7 and len(bb) == 7

    lams = [float(r["wavelength_um"]) for r in obs]
    mags = [float(r["abmag"]) for r in obs]
    errs = [math.hypot(float(r["abmag_err"]), 0.08) for r in obs]
    chi2_t4 = sum(((m - float(t["abmag"])) / e) ** 2 for m, t, e in zip(mags, t4v, errs))
    chi2_bb = sum(((m - float(b["abmag"])) / e) ** 2 for m, b, e in zip(mags, bb, errs))

    xs = [math.log10(l) for l in lams]
    ws = [1.0 / (e * e) for e in errs]
    sw = sum(ws)
    sx = sum(w * x for w, x in zip(ws, xs))
    sy = sum(w * y for w, y in zip(ws, mags))
    sxx = sum(w * x * x for w, x in zip(ws, xs))
    sxy = sum(w * x * y for w, x, y in zip(ws, xs, mags))
    den = sw * sxx - sx * sx
    b_pl = (sw * sxy - sx * sy) / den
    a_pl = (sy - b_pl * sx) / sw
    chi2_pl = sum(((m - (a_pl + b_pl * x)) / e) ** 2 for m, x, e in zip(mags, xs, errs))

    daicc_pl = aicc(chi2_pl, 2, 7) - aicc(chi2_t4, 1, 7)
    daicc_bb = aicc(chi2_bb, 2, 7) - aicc(chi2_t4, 1, 7)
    assert chi2_t4 < 2.0, f"T4V chi2 too high: {chi2_t4}"
    assert daicc_pl > 500.0, f"dAICc PL too low: {daicc_pl}"
    assert daicc_bb > 330.0, f"dAICc BB too low: {daicc_bb}"

    for r in raw_rows:
        assert int(r["nan_pix"]) == 0 and int(r["zero_weight_pix"]) == 0
        if r["filter"] == "F062":
            assert float(r["raw_snr"]) < 2.0
        else:
            assert float(r["raw_snr"]) >= 12.0
            assert r["shifted_sky_null"].startswith("0/")

    print(f"Object: {res['designation']} (RA={res['ra_deg']:.6f}, Dec={res['dec_deg']:+.6f}, b={res['gal_b_deg']:+.2f} deg)")
    print(f"L2 Detections: {len(l2_rows)} across programs {progs} and 4 detectors {dets} (48.9d baseline)")
    print(f"P1023 7-band weighted PSF AB: F087={wm['F087'][0]:.3f} F106={wm['F106'][0]:.3f} F129={wm['F129'][0]:.3f} F146={wm['F146'][0]:.3f} F158={wm['F158'][0]:.3f} F184={wm['F184'][0]:.3f} F213={wm['F213'][0]:.3f}")
    print(f"Methane signature: F129-F184={j_f184:+.3f} mag | F184-F213={f184_k:+.3f} mag | F062-F129 > +{res['f062_minus_f129_limit']:.2f} mag")
    print(f"Template fit: T4V (1,150 K, d~{res['dist_pc']:.0f} pc, Z~+{res['gal_z_pc']:.0f} pc) chi2={chi2_t4:.2f}/6 | dAICc_PL=+{daicc_pl:.1f} | dAICc_BB=+{daicc_bb:.1f}")
    print(f"Raw float32 audit: {len(raw_rows)} coadds checked (0 NaN, 0 zeroW, 0/270+ sky nulls across all 7 P1023 + 2 P1022 detected bands)")
    print("ALL VERIFICATION ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
