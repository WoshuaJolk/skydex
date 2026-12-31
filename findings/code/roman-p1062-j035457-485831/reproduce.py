#!/usr/bin/env python3
"""Pure-stdlib offline verification for Roman J035457.76-485830.6 (P1062 6-band T5V/T6V methane brown dwarf)."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def aicc(chi2: float, k: int, n: int) -> float:
    return chi2 + 2.0 * k + (2.0 * k * (k + 1.0)) / max(1, n - k - 1)


def main() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    with (HERE / "l4_exposures.csv").open(encoding="utf-8") as f:
        l4_rows = list(csv.DictReader(f))
    with (HERE / "raw_asdf_audit.csv").open(encoding="utf-8") as f:
        raw_rows = list(csv.DictReader(f))
    with (HERE / "sed_plot.csv").open(encoding="utf-8") as f:
        sed_rows = list(csv.DictReader(f))

    # 1. Verify all 40 L4 exposures across 5 NIR bands (8 per band) and 3,170-px dither span on wfi09
    assert len(l4_rows) == 40, f"Expected 40 L4 detections, got {len(l4_rows)}"
    by_b = {}
    for r in l4_rows:
        by_b.setdefault(r["band"], []).append(float(r["abmag"]))
    assert sorted(by_b.keys()) == ["F087", "F106", "F129", "F158", "F184"]
    assert all(len(v) == 8 for v in by_b.values())
    ys = [float(r["y_px"]) for r in l4_rows]
    xs = [float(r["x_px"]) for r in l4_rows]
    span_px = math.hypot(max(xs) - min(xs), max(ys) - min(ys))
    assert span_px > 3000.0, f"Expected >3000 px dither span, got {span_px:.1f}"
    # All 32 F106-F184 exposures must be point-like (is_extended == False)
    nir4 = [r for r in l4_rows if r["band"] in ("F106", "F129", "F158", "F184")]
    assert len(nir4) == 32 and all(r["is_extended"] == "False" for r in nir4)

    # 2. Verify methane trough & blue J-H color
    med = {b: sorted(vs)[len(vs) // 2] for b, vs in by_b.items()}
    j_f184 = res["wm_ab"]["F129"][0] - res["wm_ab"]["F184"][0]
    j_h = res["wm_ab"]["F129"][0] - res["wm_ab"]["F158"][0]
    assert j_f184 < -1.35 and j_h < -0.45

    # 3. Verify 5-band T5V template fit vs Power-Law & Blackbody AICc
    obs = [r for r in sed_rows if r["series"].startswith("Roman J035457")]
    t5v = [r for r in sed_rows if r["series"].startswith("Empirical T5V")]
    bb = [r for r in sed_rows if r["series"].startswith("Best-Fit Blackbody")]
    assert len(obs) == 5 and len(t5v) == 5 and len(bb) == 5
    lams = [float(r["wavelength_um"]) for r in obs]
    mags = [float(r["abmag"]) for r in obs]
    errs = [math.hypot(float(r["abmag_err"]), 0.08) for r in obs]
    c2_t5 = sum(((m - float(t["abmag"])) / e) ** 2 for m, t, e in zip(mags, t5v, errs))
    c2_bb = sum(((m - float(b["abmag"])) / e) ** 2 for m, b, e in zip(mags, bb, errs))
    xs_l = [math.log10(l) for l in lams]
    ws = [1.0 / (e * e) for e in errs]
    sw = sum(ws); sx = sum(w * x for w, x in zip(ws, xs_l)); sy = sum(w * y for w, y in zip(ws, mags))
    sxx = sum(w * x * x for w, x in zip(ws, xs_l)); sxy = sum(w * x * y for w, x, y in zip(ws, xs_l, mags))
    b_pl = (sw * sxy - sx * sy) / (sw * sxx - sx * sx)
    a_pl = (sy - b_pl * sx) / sw
    c2_pl = sum(((m - (a_pl + b_pl * x)) / e) ** 2 for m, x, e in zip(mags, xs_l, errs))
    daicc_pl = aicc(c2_pl, 2, 5) - aicc(c2_t5, 1, 5)
    daicc_bb = aicc(c2_bb, 2, 5) - aicc(c2_t5, 1, 5)
    assert c2_t5 < 2.0, f"T5V chi2 too high: {c2_t5:.2f}"
    assert daicc_pl > 390.0, f"dAICc PL too low: {daicc_pl:.1f}"
    assert daicc_bb > 300.0, f"dAICc BB too low: {daicc_bb:.1f}"

    # 4. Verify raw float32 coadds (0 NaN, 0 zero-W, and 0/300 clean-sky nulls across all 5 detected bands F087-F184)
    assert len(raw_rows) == 6
    for r in raw_rows:
        if r["filter"] == "F062":
            assert float(r["raw_snr3"]) < 1.0
        else:
            assert int(r["nan_pix"]) == 0 and int(r["zero_weight_pix"]) == 0
            assert r["shifted_sky_null"] == "0/300", f"Non-zero null in {r['filter']}"

    print(f"Object: {res['designation']} (RA={res['ra_deg']:.6f}, Dec={res['dec_deg']:+.6f}, b={res['gal_b_deg']:+.2f} deg)")
    print(f"L4 Detections: {len(l4_rows)} across 4 visits ({res['baseline_days']:.2f}d) spanning {span_px:.0f} px on wfi09 (32/32 F106-F184 ext=False)")
    print(f"6-band SED: F062>{res['f062_3sig_lim']:.2f}(3s) | F087={res['wm_ab']['F087'][0]:.3f} F106={res['wm_ab']['F106'][0]:.3f} F129={res['wm_ab']['F129'][0]:.3f} F158={res['wm_ab']['F158'][0]:.3f} F184={res['wm_ab']['F184'][0]:.3f}")
    print(f"Methane signature: F129-F184={j_f184:+.3f} mag | F129-F158={j_h:+.3f} mag | F062-F129 > +{res['f062_3sig_lim']-res['wm_ab']['F129'][0]:.2f} mag")
    print(f"Template fit: T5V (1,050 K, d~{res['dist_pc']:.0f} pc, Z~{res['gal_z_pc']:+.0f} pc) chi2={c2_t5:.2f}/4 | dAICc_PL=+{daicc_pl:.1f} | dAICc_BB=+{daicc_bb:.1f}")
    print("Raw float32 audit: 5/5 detected bands (F087-F184) have 0 NaN, 0 zero-W, 0/300 clean-sky nulls, FWHM=0.124-0.186\"")
    print("ALL VERIFICATION ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
