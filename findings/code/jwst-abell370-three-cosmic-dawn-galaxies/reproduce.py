#!/usr/bin/env python3
"""Offline pure-stdlib verification script for jwst-abell370-three-cosmic-dawn-galaxies.

Run with:
    python3 -I findings/code/jwst-abell370-three-cosmic-dawn-galaxies/reproduce.py
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def inv_var_stack(rows: list[dict[str, str]], bands: set[str]) -> tuple[float, float, float]:
    num = 0.0
    den = 0.0
    for r in rows:
        if r["band"] in bands:
            fl = float(r["flux_nJy"])
            er = float(r["err_nJy"])
            if er > 0:
                w = 1.0 / (er * er)
                num += w * fl
                den += w
    if den <= 0:
        return float("nan"), float("nan"), float("nan")
    fl_m = num / den
    er_m = math.sqrt(1.0 / den)
    return fl_m, er_m, fl_m / er_m


def main() -> None:
    cat = load_csv("catalog.csv")
    sed = load_csv("sed_plot.csv")
    s2 = load_csv("stage2_dithers.csv")
    canucs = load_csv("canucs_z135_audit.csv")

    assert len(cat) == 3, f"Expected 3 galaxies in catalog.csv, got {len(cat)}"
    assert len(canucs) == 15, f"Expected 15 CANUCS Z_ML>13.5 audit rows, got {len(canucs)}"

    # Verify all 3 objects appear in sed_plot.csv and satisfy strict blue non-detections & strong LW continuum
    by_obj: dict[str, list[dict[str, str]]] = {}
    for r in sed:
        by_obj.setdefault(r["object"], []).append(r)
    assert len(by_obj) == 3, f"Expected 3 SED series, got {len(by_obj)}"

    print("=== Abell 370 Three Cosmic-Dawn Galaxies: Offline Verification ===")
    for c in cat:
        tid = c["target_id"]
        obj_key = [k for k in by_obj if k.startswith(tid)][0]
        rows = by_obj[obj_key]
        z_p = float(c["z_phot_15band"])
        # Strict blue bands strictly blueward of rest-frame Ly-alpha
        blue_set = {"F090W", "F115W", "F150W"} if z_p >= 12.5 else {"F090W", "F115W"}
        lw_set = {"F277W", "F356W", "F360M", "F444W"}
        fb, eb, snr_b = inv_var_stack(rows, blue_set)
        fl, el, snr_l = inv_var_stack(rows, lw_set)
        brk_2sig = 2.5 * math.log10(max(fl, 1e-6) / max(fb, 2.0 * eb))

        # Check Stage-2 dithers for this target
        s2_t = [r for r in s2 if r["target_id"] == tid]
        n_clean = sum(int(r["n_clean"]) for r in s2_t)
        dq419 = sum(int(r["dq4194308_hits"]) for r in s2_t)
        max_shift = max(float(r["max_det_shift_px"]) for r in s2_t)

        assert abs(snr_b) < 2.0, f"{tid} blue stack exceeded 2 sigma: {snr_b:.2f}"
        assert snr_l >= 5.0, f"{tid} LW stack below 5 sigma: {snr_l:.2f}"
        assert dq419 == 0, f"{tid} had DQ=4194308 hit"
        assert n_clean == int(c["s2_clean_dithers_total"]), f"{tid} Stage-2 clean count mismatch"
        assert float(c["delta_bic_r150"]) >= 3.0, f"{tid} r=0.15\" dBIC < 3.0"
        assert float(c["epoch4yr_f277_var_sigma"]) < 2.0, f"{tid} not static over 4 yr"

        print(
            f"  [PASS] {tid:14s} | z={z_p:6.3f} (alt={c['z_phot_alt']}) | "
            f"blue({','.join(sorted(blue_set))})={snr_b:+5.2f}s | LW={snr_l:+5.2f}s | "
            f"break_2s>={brk_2sig:.2f}m | dBIC(r0.15)={float(c['delta_bic_r150']):+.2f} | "
            f"S2_clean={n_clean} (max_shift={max_shift:.1f}px, DQ419=0) | 4yr_var={float(c['epoch4yr_f277_var_sigma']):.2f}s"
        )

    # Verify CANUCS DR1 Z_ML > 13.5 refutation ledger (1 survivor, 14 refuted)
    n_surv = sum(1 for r in canucs if r["verdict"].startswith("CONFIRMED"))
    n_ref = sum(1 for r in canucs if r["verdict"].startswith("REFUTED"))
    assert n_surv == 1 and n_ref == 14, f"Expected 1 survivor / 14 refuted, got {n_surv}/{n_ref}"
    print(f"  [PASS] CANUCS DR1 Z_ML>13.5 audit: {n_surv} confirmed survivor (2104152), {n_ref} decisively refuted.")
    print("ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
