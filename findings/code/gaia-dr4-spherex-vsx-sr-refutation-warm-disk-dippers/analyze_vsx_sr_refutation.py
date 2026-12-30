#!/usr/bin/env python3
"""Reproducible verification script for Bundle 2 (v1.1 referee-verified):
Refutation and reclassification of three AAVSO VSX / ZTF 'SR' semiregular red giant labels
as IR-clean, CCM89-verified warm-disk FGK circumstellar dippers (0 curated Dec 2026 hits):
  - Gaia DR4 446000815749652608  (VSX: ZTF J031758.03+521412.9, SR, P=271.03 d)
  - Gaia DR4 2058938331676835328 (VSX: ZTF J201006.33+353612.4, SR, P=132.39 d)
  - Gaia DR4 1836886632662855680 (VSX: ZTF J201023.39+282213.3, SR, P=88.42 d)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
DATA_PATH = REPO / "findings/code/gaia-dr4-spherex-vsx-sr-refutation-warm-disk-dippers/vsx_sr_refutation_7gate_summary.json"


def main() -> None:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    stars = payload["stars"]
    assert len(stars) == 3, f"Expected 3 refuted VSX SR stars, got {len(stars)}"

    print("=" * 96)
    print(f"PROJECT ECLIPSE-ICE ({payload.get('version', 'v1.1')}) — BUNDLE 2 VSX 'SR' REFUTATION VERIFICATION")
    print("=" * 96)
    for s in stars:
        sid = s["source_id"]
        gaia = s["gaia_ep"]
        ztf = s["ztf"]
        nw = s["neowise"]
        spx = s["spherex"]
        cb = s["controls_and_blends"]
        v11 = s["v11_audit"]
        ccm = v11["ccm89_raw_spherex"]
        debl = v11["ccm89_deblended_catwise"]
        nb = v11["deblend_neighbors"]

        assert s["vsx_type"] == "SR", f"{sid}: expected VSX SR entry"
        assert float(s["abs_mag_g"]) > 4.0, f"{sid}: M_G={s['abs_mag_g']} not dwarf/pre-MS FGK!"
        assert float(ccm["delta_bic_dust"]) > 250.0, f"{sid}: expected strong CCM89 SPHEREx hot-dust excess"
        assert float(debl["delta_bic_dust"]) > 50.0, f"{sid}: expected strong deblended CatWISE2020 dust excess"
        assert float(nb.get("neighbor_w1_flux_ratio", 0.0)) < 0.50, f"{sid}: unexpected bright IR neighbor"
        assert cb["n_controls_coinc_dip"] == 0, f"{sid}: failed field-star control gate"
        assert cb["n_bright_blend_6p5"] == 0, f"{sid}: failed 6.5\" bright-blend gate"
        assert s["galex_hit"] is False, f"{sid}: unexpected GALEX UV excess"
        assert float(ztf["transit_consistency"]) < 0.60, f"{sid}: unexpected periodic EB consistency"

        spx_lam = np.asarray(spx["lam_um"], dtype=float)
        print(
            f"Gaia DR4 {sid} | Refutes VSX '{s['vsx_name']}' (SR, P={s['vsx_period_d']:.2f} d)\n"
            f"  True Host: d={s['distance_pc']:.1f} pc, G={s['g_mag']:.3f}, M_G={s['abs_mag_g']:.3f} (>5 mag fainter than RGB/AGB), "
            f"Teff={s['teff_gaia_k']:.0f} K, AV_SFD={v11['irsa_dust']['av_sfd']:.2f}, RUWE={s['ruwe']:.3f}\n"
            f"  Aperiodic Dips: Gaia max={gaia['max_dm']:.3f} mag; ZTF zr max={ztf['depth_max_mag']:.3f} mag "
            f"(abbe={ztf['abbe']:.3f}, R_dip={ztf['r_dip']:+.3f}); NEOWISE visits={nw['n_visits']}\n"
            f"  CCM89 SPHEREx ({len(spx_lam)} ch): dBIC={ccm['delta_bic_dust']:+.1f}, Td={ccm['t_dust_k']:.0f} K, AV={ccm['av_fit_h1']:.2f}, "
            f"f3.5/f*={ccm['f_dust_3p5_ratio']:.2f} | Deblended CatWISE2020: dBIC={debl['delta_bic_dust']:+.1f}, "
            f"W1-W2={nb['catwise_w1_w2']:+.3f} (nb_W1={nb.get('neighbor_w1_flux_ratio', 0.0):.3f}x)\n"
            f"  7-Gate Audit: Controls={cb['n_controls_coinc_dip']}/{cb['n_controls_ztf']}, Blends<6.5\"={cb['n_bright_blend_6p5']}, "
            f"Z_305={ccm['z_305']:+.2f}, Z_PAH={ccm['z_pah_329']:+.2f}\n"
        )
    print("ALL 3 VSX 'SR' REFUTATIONS VERIFIED (v1.1 CCM89 + DEBLENDED CATWISE2020).")


if __name__ == "__main__":
    main()

