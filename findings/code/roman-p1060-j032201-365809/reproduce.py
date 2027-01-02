#!/usr/bin/env python3
"""Pure-stdlib offline verifier for Roman J032201.46-365809.3 (Program 1060 Fornax V-shaped LRD candidate)."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    results = json.loads((HERE / "results.json").read_text())
    with (HERE / "l4_exposures.csv").open() as fp:
        exps = list(csv.DictReader(fp))
    with (HERE / "raw_asdf_audit.csv").open() as fp:
        raw = {r["filter"]: r for r in csv.DictReader(fp)}

    # 1. Verify all 18/18 single-exposure NIR detections across 2 WFI detectors and large dither span
    assert len(exps) == 18, f"Expected 18 NIR detections, got {len(exps)}"
    by_flt = {}
    xs, ys, dets, seps = [], [], set(), []
    for r in exps:
        by_flt.setdefault(r["filter"], []).append(float(r["kron_abmag"]))
        xs.append(float(r["x_px"]))
        ys.append(float(r["y_px"]))
        dets.add(r["detector"])
        seps.append(float(r["sep_arcsec"]))
        assert int(r["warning_flags"]) == 0, f"Non-zero warning_flags in {r['exposure_file']}"

    for flt in ("F146", "F158", "F213"):
        assert len(by_flt[flt]) == 6, f"Expected 6 detections in {flt}"
    dx = max(xs) - min(xs)
    dy = max(ys) - min(ys)
    assert dets == {"wfi03", "wfi06"}, f"Unexpected detectors: {dets}"
    assert dx > 2500.0 and dy > 900.0, f"Dither span too small: dx={dx}, dy={dy}"
    assert max(seps) < 0.06, f"Astrometric scatter too large: {max(seps)}"

    # 2. Verify raw float32 coadd audit (0 NaN, 0 zero-weight, 0/300 clean-sky nulls in NIR)
    for flt in ("F146", "F158", "F213"):
        r = raw[flt]
        assert int(r["nan_in_21x21"]) == 0
        assert int(r["zero_weight_in_21x21"]) == 0
        assert int(r["null_exceed_300"]) == 0
        assert float(r["raw_snr_3px"]) > 75.0
    assert raw["F062"]["l4_kron_abmag"] == ""
    assert int(raw["F062"]["n_exposures"]) == 12
    f062_lim = float(raw["F062"]["f062_3sig_limit_ab"])

    # 3. Recompute UV/optical spectral slopes and single power-law chi^2 (1 dof)
    m146, e146 = float(raw["F146"]["l4_kron_abmag"]), float(raw["F146"]["l4_kron_err"])
    m158, e158 = float(raw["F158"]["l4_kron_abmag"]), float(raw["F158"]["l4_kron_err"])
    m213, e213 = float(raw["F213"]["l4_kron_abmag"]), float(raw["F213"]["l4_kron_err"])

    c_uv = m146 - m158
    c_opt = m158 - m213
    beta_uv = -2.0 - 0.4 * (m158 - m146) / math.log10(1.577 / 1.464)
    beta_opt = -2.0 - 0.4 * (m213 - m158) / math.log10(2.125 / 1.577)

    lams = [1.464, 1.577, 2.125]
    mags = [m146, m158, m213]
    errs = [e146, e158, e213]
    xs_l = [math.log10(l) for l in lams]
    ws = [1.0 / (e * e) for e in errs]
    wsum = sum(ws)
    xm = sum(w * x for w, x in zip(ws, xs_l)) / wsum
    ym = sum(w * m for w, m in zip(ws, mags)) / wsum
    slope = sum(w * (x - xm) * (m - ym) for w, x, m in zip(ws, xs_l, mags)) / sum(
        w * (x - xm) ** 2 for w, x in zip(ws, xs_l)
    )
    inter = ym - slope * xm
    chi2_pl = sum(((m - (inter + slope * x)) / e) ** 2 for x, m, e in zip(xs_l, mags, errs))

    assert abs(c_uv - results["colors"]["F146_minus_F158"]) < 1e-3
    assert abs(c_opt - results["colors"]["F158_minus_F213"]) < 1e-3
    assert chi2_pl > 75.0, f"Single power-law chi2 unexpectedly low: {chi2_pl}"

    # 4. Verify archival novelty counts
    pa = results["prior_art_audit"]
    for k in ("zenodo_25378333_roman_1060_lrds", "gaia_dr3_10as", "hsc_v3_10as", "catwise_2020_5as", "tic_15as", "ned_15as"):
        assert pa[k] == 0, f"Non-zero prior-art hit for {k}: {pa[k]}"

    print("PASS: Roman J032201.46-365809.3 offline verification succeeded")
    print(f"  18/18 NIR L4 dets (0/12 F062) | detectors={sorted(dets)} | dxy=({dx:.0f}, {dy:.0f}) px | max_sep={max(seps):.4f} arcsec")
    print(f"  F062 > {f062_lim:.2f} (3sig) | F146={m146:.3f} | F158={m158:.3f} | F213={m213:.3f} AB")
    print(f"  F146-F158={c_uv:+.3f} (beta_UV={beta_uv:+.2f}) | F158-F213={c_opt:+.3f} (beta_opt={beta_opt:+.2f}) | 1-PL chi2={chi2_pl:.1f} (1 dof)")


if __name__ == "__main__":
    main()
