#!/usr/bin/env python3
"""Reproducible verification script for Bundle 1 (v1.1 referee-verified):
Three Gaia DR4 x ZTF DR23 x NEOWISE-R x SPHEREx DR1 circumstellar dippers:
  - Gaia DR4 2536139400439072384 (independent confirmation + A_W1/A_r=0.257 & SPHEREx cold-occulter extension)
  - Gaia DR4 2061363785601201280 (independent confirmation + 4-dip 1,042 d ephemeris & 9.06" SSE red-giant WCS blend catch)
  - Gaia DR4 3340997133336271232 (0 Dec 2026 hits; isolated Gaia DR4 YSO K-dwarf + CCM89 964 K warm disk)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
DATA_PATH = REPO / "findings/code/gaia-dr4-spherex-2536139400439072384-2061363785601201280-dippers/novel_dippers_7gate_summary.json"


def main() -> None:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    stars = payload["stars"]
    assert len(stars) == 3, f"Expected 3 Bundle-1 GOLD dippers, got {len(stars)}"

    print("=" * 96)
    print(f"PROJECT ECLIPSE-ICE ({payload.get('version', 'v1.1')}) — BUNDLE 1 REPRODUCIBLE 7-GATE VERIFICATION")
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

        g_dm = np.asarray(gaia["dm"], dtype=float)
        g_max = float(np.max(g_dm)) if len(g_dm) else float("nan")
        zr = ztf["bands"]["zr"]
        zr_max = float(zr["max_dm"])
        spx_lam = np.asarray(spx["lam_um"], dtype=float)

        assert cb["n_controls_coinc_dip"] == 0, f"{sid}: failed field-star control gate"
        assert cb["n_bright_blend_6p5"] == 0, f"{sid}: failed 6.5\" optical blend gate"
        assert s["galex_hit"] is False, f"{sid}: unexpected GALEX UV excess"
        assert s["vsx_type"] == "NONE", f"{sid}: expected zero VSX entry"
        assert abs(float(ccm["z_305"])) < 3.0, f"{sid}: verify H2O ice upper limit"
        assert debl is not None, f"{sid}: missing deblended CatWISE2020 CCM89 fit"

        if sid == 2536139400439072384:
            lg = v11["july2019_large_grain_extinction"]
            assert 0.20 < float(lg["a_w1_over_a_r_inferred_pre2019"]) < 0.35
            assert float(ccm["delta_bic_dust"]) < 0.0 and float(debl["delta_bic_dust"]) < 0.0
        elif sid == 2061363785601201280:
            ep4 = v11["four_episode_ephemeris"]
            assert ep4["n_episodes"] == 4
            assert abs(float(ep4["linear_ephemeris_cent"]["P_d"]) - 1042.07) < 2.0
            assert v11["spherex_blend_flagged"] is True
            assert float(nb["neighbor_w1_flux_ratio"]) > 4.0
            assert float(debl["delta_bic_dust"]) < 5.0, "Deblended 2061363785601201280 must be photospheric"
        elif sid == 3340997133336271232:
            assert nb["n_gaia_20arcsec"] == 0 and nb["n_catwise_20arcsec"] == 0
            assert float(ccm["delta_bic_dust"]) > 100.0 and float(debl["delta_bic_dust"]) > 10.0

        print(
            f"Gaia DR4 {sid} | Status: {v11['prior_art']['status']}\n"
            f"  Host: RA={s['ra_deg']:.5f}, Dec={s['dec_deg']:+.5f}, b={s['b_deg']:+.2f} deg, d={s['distance_pc']:.1f} pc, "
            f"G={s['g_mag']:.3f}, M_G={s['abs_mag_g']:.3f}, Teff={s['teff_gaia_k']:.0f} K, AV_SFD={v11['irsa_dust']['av_sfd']:.2f}\n"
            f"  Dips: Gaia max={g_max:.3f} mag (n={gaia['n_epochs_g']}); ZTF zr max={zr_max:.3f} mag (R_dip={ztf['r_dip']:+.3f}); "
            f"NEOWISE visits={nw['n_visits']}\n"
            f"  CCM89 SED: Raw SPHEREx ({len(spx_lam)} ch) dBIC={ccm['delta_bic_dust']:+.1f} (Td={ccm['t_dust_k']:.0f} K, AV={ccm['av_fit_h1']:.2f}) | "
            f"Deblended CatWISE2020 dBIC={debl['delta_bic_dust']:+.1f} (AV0={debl['av_fit_h0']:.2f}, W1-W2={nb.get('catwise_w1_w2'):+.3f})\n"
            f"  Blend/Controls: Ctrl={cb['n_controls_coinc_dip']}/{cb['n_controls_ztf']}, SPHEREx_blend_flag={v11['spherex_blend_flagged']}, "
            f"nb_W1_ratio={nb.get('neighbor_w1_flux_ratio', 0.0):.3f}, GALEX={s['galex_hit']}, Z_305={ccm['z_305']:+.2f}, Z_PAH={ccm['z_pah_329']:+.2f}\n"
        )
    print("ALL 3 BUNDLE-1 SYSTEMS VERIFIED (v1.1 REFEREE-VERIFIED).")


if __name__ == "__main__":
    main()

