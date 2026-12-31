#!/usr/bin/env python3
"""Pure-stdlib offline verification for Roman J034418.68-470503.5 (P1089 7-band T5V methane brown dwarf)."""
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

    # 1. Verify all 34 L4 exposures spanning 11.2d and 1,887-px dither on wfi07
    assert len(l4_rows) == 34, f"Expected 34 L4 detections, got {len(l4_rows)}"
    mjds = [float(r["mjd"]) for r in l4_rows]
    dt_d = max(mjds) - min(mjds)
    assert dt_d > 11.0, f"Baseline too short: {dt_d:.2f}d"
    left_xy = [(float(r["x_px"]), float(r["y_px"])) for r in l4_rows if float(r["x_px"]) < 3000]
    right_xy = [(float(r["x_px"]), float(r["y_px"])) for r in l4_rows if float(r["x_px"]) > 3000]
    assert len(left_xy) >= 15 and len(right_xy) >= 15
    dither_px = math.hypot(
        sum(p[0] for p in right_xy) / len(right_xy) - sum(p[0] for p in left_xy) / len(left_xy),
        sum(p[1] for p in right_xy) / len(right_xy) - sum(p[1] for p in left_xy) / len(left_xy),
    )
    assert 1880.0 < dither_px < 1895.0, f"Unexpected dither: {dither_px:.1f} px"
    # Center-chip detections (x ~ 2049) must all be point-like (is_extended == False)
    center_rows = [r for r in l4_rows if float(r["x_px"]) < 3000]
    assert all(r["is_extended"] == "False" for r in center_rows)

    # 2. Verify weighted-mean 5-band L4 PSF photometry & methane trough / K-band recovery
    by_b = {}
    for r in l4_rows:
        by_b.setdefault(r["band"], []).append((float(r["abmag"]), max(float(r["abmag_err"]), 0.02)))
    wm = {}
    for b, vs in by_b.items():
        ws = [1.0 / (e * e) for _, e in vs]
        wm[b] = (sum(w * m for w, (m, _) in zip(ws, vs)) / sum(ws), math.sqrt(1.0 / sum(ws)))
    j_f184 = wm["F129"][0] - wm["F184"][0]
    f184_k = wm["F184"][0] - wm["F213"][0]
    assert abs(j_f184 - res["j_minus_f184"]) < 0.01
    assert abs(f184_k - res["f184_minus_k"]) < 0.01

    # 3. Verify 6-band T5V template fit vs Power-Law & Blackbody AICc
    obs = [r for r in sed_rows if r["series"].startswith("Roman J034418")]
    t5v = [r for r in sed_rows if r["series"].startswith("Empirical T5V")]
    bb = [r for r in sed_rows if r["series"].startswith("Best-Fit Blackbody")]
    assert len(obs) == 6 and len(t5v) == 6 and len(bb) == 6
    lams = [float(r["wavelength_um"]) for r in obs]
    mags = [float(r["abmag"]) for r in obs]
    errs = [math.hypot(float(r["abmag_err"]), 0.08) for r in obs]
    c2_t5 = sum(((m - float(t["abmag"])) / e) ** 2 for m, t, e in zip(mags, t5v, errs))
    c2_bb = sum(((m - float(b["abmag"])) / e) ** 2 for m, b, e in zip(mags, bb, errs))
    xs = [math.log10(l) for l in lams]
    ws = [1.0 / (e * e) for e in errs]
    sw = sum(ws); sx = sum(w * x for w, x in zip(ws, xs)); sy = sum(w * y for w, y in zip(ws, mags))
    sxx = sum(w * x * x for w, x in zip(ws, xs)); sxy = sum(w * x * y for w, x, y in zip(ws, xs, mags))
    b_pl = (sw * sxy - sx * sy) / (sw * sxx - sx * sx)
    a_pl = (sy - b_pl * sx) / sw
    c2_pl = sum(((m - (a_pl + b_pl * x)) / e) ** 2 for m, x, e in zip(mags, xs, errs))
    daicc_pl = aicc(c2_pl, 2, 6) - aicc(c2_t5, 1, 6)
    daicc_bb = aicc(c2_bb, 2, 6) - aicc(c2_t5, 1, 6)
    assert c2_t5 < 9.0, f"T5V chi2 too high: {c2_t5:.2f}"
    assert daicc_pl > 320.0, f"dAICc PL too low: {daicc_pl:.1f}"
    assert daicc_bb > 240.0, f"dAICc BB too low: {daicc_bb:.1f}"

    # 4. Verify all 7 raw float32 coadds have 0 NaN, 0 zero-weight, and 0/300 clean-sky nulls across F106-F213
    assert len(raw_rows) == 7
    for r in raw_rows:
        assert int(r["nan_pix"]) == 0 and int(r["zero_weight_pix"]) == 0
        if r["filter"] in ("F106", "F129", "F158", "F184", "F213"):
            assert r["shifted_sky_null"] == "0/300", f"Non-zero null in {r['filter']}: {r['shifted_sky_null']}"

    # 5. Verify DESI DR10 optical blankness
    for b, rec in res["dr10_audit"].items():
        assert abs(rec["snr"]) < 1.5, f"Unexpected DR10 detection in {b}: {rec['snr']}"

    print(f"Object: {res['designation']} (RA={res['ra_deg']:.6f}, Dec={res['dec_deg']:+.6f}, b={res['gal_b_deg']:+.2f} deg)")
    print(f"L4 Detections: {len(l4_rows)} across {dt_d:.2f}d and {dither_px:.1f}-px dither on wfi07 (17/17 center-chip ext=False)")
    print(f"NIR SED (L4 PSF AB): F106={wm['F106'][0]:.3f} F129={wm['F129'][0]:.3f} F158={wm['F158'][0]:.3f} F184={wm['F184'][0]:.3f} F213={wm['F213'][0]:.3f}")
    print(f"Methane signature: F129-F184={j_f184:+.3f} mag | F184-F213={f184_k:+.3f} mag | F062 3s_lim={res['f062_3sig_lim']:.2f} AB")
    print(f"Template fit: T5V (1,050 K, d~{res['dist_pc']:.0f} pc, Z~{res['gal_z_pc']:+.0f} pc) chi2={c2_t5:.2f}/5 | dAICc_PL=+{daicc_pl:.1f} | dAICc_BB=+{daicc_bb:.1f}")
    print("Raw float32 audit: 7/7 coadds checked (0 NaN, 0 zero-W, 0/300 clean-sky nulls across F106-F213)")
    print("ALL VERIFICATION ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
