#!/usr/bin/env python3
"""Standalone reproducible verification script for Project Eclipse-Ice Wave 2 Bundle 1:
Four Southern Sky (dec < -30 deg, 0 Dec 2026 Gaia DR4 dipper hits) multi-archive circumstellar disk dippers:
  - Gaia DR4 5540986034983495040 (uncatalogued 1.58-mag anti-correlated seesaw disk dipper, dBIC=+307.5)
  - Gaia DR4 5875610269978669952 (quadruple-archive UNCLASSIFIED 1,615 K hot-rim dipper, dBIC=+342.2)
  - Gaia DR4 6731268601100885888 (first quadruple-archive dipper & SPHEREx DR1 study of ALMA Class II disk CrA-52, Cazzoletti+ 2019; tentative localized 2.41 sigma 3.05 um dip)
  - Gaia DR4 5543419872695742208 (nearby 364.5 pc red-dwarf disk dipper, dBIC=+553.0, dBIC_noAv=+457.0)
"""
from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DATA_PATH = REPO / "findings/code/gaia-dr4-spherex-wave2-southern-sky-dippers/wave2_southern_dippers_7gate.json"


def main() -> None:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    stars = payload["stars"]
    assert len(stars) == 4, f"Expected 4 Wave 2 Bundle 1 Southern dippers, got {len(stars)}"

    print("=" * 98)
    print(f"PROJECT ECLIPSE-ICE ({payload['version']}) — WAVE 2 BUNDLE 1: SOUTHERN SKY DIPPERS VERIFICATION")
    print("=" * 98)
    for s in stars:
        sid = s["source_id"]
        sed = s["spherex_dr1"]["sed_ccm89"]
        wcs = s["spherex_dr1"]["wcs_centroid"]
        bl = s["blends_20arcsec"]
        fc = s["field_controls_15"]

        assert s["dec_deg"] < -30.0, f"{sid}: must lie in Southern Sky (dec < -30)"
        assert s["prior_art_dec2026_hits"] == 0, f"{sid}: prior-art hit detected"
        assert bl["is_ir_contaminated_15arcsec"] is False, f"{sid}: failed 15 arcsec IR blend gate"
        assert bl["n_gaia_6arcsec_bright"] == 0, f"{sid}: failed 6 arcsec optical blend gate"
        assert wcs["peak_on_target"] is True and float(wcs["centroid_offset_arcsec"]) < 1.0, f"{sid}: failed WCS gate"
        assert fc["n_coincident_dips"] == 0 and fc["n_with_dip_overlap"] >= 10, f"{sid}: failed matched-control gate"
        assert float(sed["delta_bic_dust"]) > 50.0, f"{sid}: failed CCM89 warm-dust gate"

        if sid == 6731268601100885888:
            ism = fc["spherex_ism_controls_dense_d4"]
            assert len(ism) == 3, "Expected 3 dense D4 ISM foreground controls"
            assert all(abs(float(c["z_305"])) < 1.0 for c in ism), "Foreground ISM controls must show zero ice"
            assert float(sed["z_305"]) > 2.0, "Target must show >2 sigma 3.05 um dip"

        print(
            f"Gaia DR4 {sid} ({s['designation_2mass']}) | dec={s['dec_deg']:+.2f}, b={s['b_deg']:+.2f}, d={s['distance_pc']:.1f} pc\n"
            f"  Gaia: G={s['g_mag']:.2f}, M_G={s['abs_mag_g']:.2f}, RUWE={s['ruwe']}, range={s['gaia_variability']['range_mag_g_fov']:.2f}, cls={s['gaia_variability']['classifier_best_class']}\n"
            f"  Archives: SM_bands={list(s['skymapper_dr4'].keys())}, NEOWISE={s['neowise_r']['n_visits']}vis(W1_dmax={s['neowise_r']['w1_dmax_mag']:.2f}), TESS={s['tess_mast']['n_binned_epochs']}bins(dmax={s['tess_mast']['dmax_mag']})\n"
            f"  SPHEREx ({s['spherex_dr1']['n_valid_channels']} ch): CCM89 dBIC={sed['delta_bic_dust']:+.1f}, Td={sed['t_dust_k']:.0f} K, Av={sed['av_fit_h1']:.2f}, WCS_off={wcs['centroid_offset_arcsec']}\", W1-W3={s['ir_photometry']['allwise_w1_w3']}\n"
            f"  Controls: {fc['n_coincident_dips']}/{fc['n_with_dip_overlap']} coincident dips (med p98={fc['median_control_p98_dm']:.3f}), Z305={sed['z_305']:+.2f}\n"
        )
    print("ALL 4 WAVE 2 BUNDLE-1 SOUTHERN SKY DIPPERS VERIFIED (7/7 GATES GREEN).")


if __name__ == "__main__":
    main()

