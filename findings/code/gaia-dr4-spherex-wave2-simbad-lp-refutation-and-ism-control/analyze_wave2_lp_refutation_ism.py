#!/usr/bin/env python3
"""Standalone reproducible verification script for Project Eclipse-Ice Wave 2 Bundle 2:
  - Gaia DR4 5534852134489437952: Refutation of SIMBAD LP? giant candidate into a hot-disk UXOR/Herbig dipper in BRAN 103
  - Gaia DR4 5525357782860223232: Vela warm-disk dipper + mandatory dense D4 SPHEREx ISM foreground PAH control catch
"""
from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DATA_PATH = REPO / "findings/code/gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control/wave2_lp_refutation_ism_7gate.json"


def main() -> None:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    stars = payload["stars"]
    assert len(stars) == 2, f"Expected 2 Wave 2 Bundle 2 systems, got {len(stars)}"

    print("=" * 98)
    print(f"PROJECT ECLIPSE-ICE ({payload['version']}) — WAVE 2 BUNDLE 2: LP? REFUTATION & ISM CONTROL BENCHMARK")
    print("=" * 98)
    for s in stars:
        sid = s["source_id"]
        sed = s["spherex_dr1"]["sed_ccm89"]
        wcs = s["spherex_dr1"]["wcs_centroid"]
        bl = s["blends_20arcsec"]
        fc = s["field_controls_15"]

        assert s["dec_deg"] < -30.0
        assert s["prior_art_dec2026_hits"] == 0
        assert bl["is_ir_contaminated_15arcsec"] is False
        assert bl["n_gaia_6arcsec_bright"] == 0
        assert wcs["peak_on_target"] is True and float(wcs["centroid_offset_arcsec"]) < 1.0
        assert fc["n_coincident_dips"] == 0 and fc["n_with_dip_overlap"] >= 5
        assert float(sed["delta_bic_dust"]) > 200.0

        if sid == 5534852134489437952:
            assert s["abs_mag_k0_ccm89"] > 0.0, "M_K0 must refute AGB/LPV giant luminosity (M_K ~ -6 to -9)"
            assert float(sed["delta_bic_dust"]) > 900.0
        elif sid == 5525357782860223232:
            ism = fc["spherex_ism_controls_dense_d4"]
            assert len(ism) == 3
            assert max(float(c["z_pah_329"]) for c in ism) > 20.0, "Dense D4 controls must confirm foreground Vela PAH ISM"

        print(
            f"Gaia DR4 {sid} ({s['designation_2mass']}) | dec={s['dec_deg']:+.2f}, b={s['b_deg']:+.2f}, d={s['distance_pc']:.1f} pc\n"
            f"  Luminosity: M_G={s['abs_mag_g']:.2f}, M_G0={s['abs_mag_g0_ccm89']:.2f}, M_K0={s['abs_mag_k0_ccm89']:.2f} (refutes AGB/LPV)\n"
            f"  SPHEREx ({s['spherex_dr1']['n_valid_channels']} ch): CCM89 dBIC={sed['delta_bic_dust']:+.1f}, Td={sed['t_dust_k']:.0f} K, Av={sed['av_fit_h1']:.2f}, WCS_off={wcs['centroid_offset_arcsec']}\"\n"
            f"  Controls: {fc['n_coincident_dips']}/{fc['n_with_dip_overlap']} coincident dips, Z_PAH={sed['z_pah_329']:+.2f}, ISM_D4={len(fc['spherex_ism_controls_dense_d4'])}\n"
        )
    print("ALL 2 WAVE 2 BUNDLE-2 SYSTEMS VERIFIED (7/7 GATES GREEN).")


if __name__ == "__main__":
    main()

