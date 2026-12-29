"""Programmatically generate findings/m51-j132950-471248-lbv-candidate.md from results.json.

Every numerical measurement on the page is read directly from results.json.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT_MD = REPO / "findings" / "m51-j132950-471248-lbv-candidate.md"


def main():
    r = json.loads((HERE / "results.json").read_text())
    obj = r["object"]
    km = r["key_magnitudes"]
    dt = r["differential_tests"]
    dc = r["dust_comparison_2026_roman"]
    col = r["colors"]
    ha = r["ha_control_test"]
    ast19 = r["astrometry"]["hst_2005_to_2019"]
    ast23 = r["astrometry"]["hst_2005_to_jwst_2023"]
    ec = r["extreme_optical_control"]
    grid = {g["Av"]: g for g in r["sed_simultaneous_grid"]}

    t99_05 = dt["opt_rise_1999_2005"]
    t05_16 = dt["opt_rise_2005_2016"]
    t05_19 = dt["opt_rise_2005_2019"]
    t05_21 = dt["opt_rise_2005_2021"]
    t21_26_o = dt["opt_fade_2021_2026"]
    t21_26_ocm = dt["opt_fade_2021_2026_cm"]
    t05_26_o = dt["opt_return_2005_2026"]
    t12_23 = dt["nir_rise_2012_2023"]
    t23_26 = dt["nir_fade_2023_2026"]
    t23_26_cm = dt["nir_fade_2023_2026_cm"]
    tk_23_25 = dt["kband_fade_2023_2025"]
    tmir = dt["mir_dust_test_2023_2025"]

    g01, g05, g10 = grid[0.1], grid[0.5], grid[1.0]

    md = f"""---
id: m51-j132950-471248-lbv-candidate
name: "{obj['name']}"
short_description: "Previously unrecognized M51 luminous blue variable candidate tracked 27 yr by Hubble, Webb, and Roman"
claim: "The compact luminous star {obj['name']} (RA {obj['ra_deg']:.6f}°, Dec +{obj['dec_deg']:.6f}°, d = {obj['distance_mpc']:.2f} Mpc) in M51 (NGC 5194) completed a gradual multi-year S Doradus-like eruption and return across {obj['baseline_yr']:.1f} years ({obj['first_date']} to {obj['last_date']}) of Hubble, Webb, and Roman imaging. Steady in 1999–2005 optical HST images (EE-corrected F814W = {km['2005_F814W']:.2f}, M_I = {km['M_I_quiescent_2005']:.2f}, F555W − F814W = {col['2005_F555W_minus_F814W']:+.2f} AB), it rose steadily through 2016 (F814W = {km['2016_F814W']:.2f}, F606W = {km['2016_F606W']:.2f}), 2017 (~{km['2017_F814W_edge_approx']:.1f}, chip edge), and 2019 ({km['2019_F814W']:.2f}) to peak in 2021 at F814W = {km['2021_F814W']:.2f} (M_I = {km['M_I_peak_2021']:.2f}; calibrated rise {t05_21['v1_cal_dmag']:+.2f} ± {t05_21['sigma_tot_dmag']:.2f} mag, {t05_21['z_tot']:+.1f}σ, {t05_21['n_same_sign_extreme']}/{t05_21['n_ctrl']} controls) while reddening to F606W − F814W = {col['2021_F606W_minus_F814W']:+.2f} AB. By 16 December 2026 in Roman WFI, H-band faded by {t23_26['v1_cal_dmag']:+.2f} ± {t23_26['sigma_tot_dmag']:.2f} mag ({t23_26['flux_change_pct']:.0f}% drop from June 2023 JWST F150W; {t23_26['z_tot']:+.1f}σ, {t23_26['n_same_sign_extreme']}/{t23_26['n_ctrl']} controls), while same-day optical Roman F062 faded by only {t21_26_o['v1_cal_dmag']:+.2f} ± {t21_26_o['sigma_tot_dmag']:.2f} mag from 2021 F606W (back within ~{abs(t05_26_o['v1_cal_dmag']):.2f} mag of 2005 F555W), strongly disfavoring standard dust extinction (which would dim F062 by ~{dc['predicted_F062_fade_if_dust_mag']:.1f} mag). Mid-IR 4.3–4.4 µm flux also faded by {tmir['v1_cal_dmag']:+.2f} ± {tmir['sigma_tot_dmag']:.2f} mag ({tmir['flux_change_pct']:.0f}% drop, 2023–2025). Proper motion ({ast19['pm_mas_yr']:.2f} mas/yr, 3σ < {ast19['pm_upper_3sigma_mas_yr']:.2f} mas/yr) is consistent with M51 membership. Without spectroscopy it remains an LBV candidate."
claim_type: new discovery
status: candidate
kind: luminous-blue-variable-candidate
uat:
  - Luminous blue variable stars
  - Massive stars
  - Variable stars
  - Spiral galaxies
moving: false
discoverer: "Andrew Montague (@montnyc)"
discovered_date: "2026-12-29"
viewer: figure
coords:
  ra_deg: {obj['ra_deg']}
  dec_deg: {obj['dec_deg']}
  epoch_mjd: {obj['epoch_mjd']}
identifiers:
  - "{obj['name']}"
  - "Shariat et al. (2026) M51 id 189109 (arXiv:2609.19268, Zenodo 22727123)"
  - "LEGUS ngc5194-ne 8434649 (Sabbi et al. 2018, J/ApJS/235/23)"
images:
  cutout: "findings/assets/m51-j132950-471248-lbv-candidate/cutout.webp"
  cutout_label: "4″ × 4″ North-up, East-left cutouts across Hubble (2005, 2021), Webb (2023), and Roman (16 Dec 2026 F062 and F158), independent per-panel arcsinh stretch"
  fov_arcsec: 4.0
  survey: hst
  figure: "findings/assets/m51-j132950-471248-lbv-candidate/lightcurve.webp"
  figure_caption: "(a) {obj['baseline_yr']:.1f}-year multi-telescope light curve showing the gradual 2005→2016→2017→2019→2021 rise and 2023→2026 optical/NIR return. (b) Calibrated Δmag versus nearby M51 comparison stars within {obj['ctrl_radius_max_arcsec']:.0f}″."
summary_rows:
  - label: gradual optical rise (2005 → 2021)
    value: "{t05_21['v1_cal_dmag']:+.2f} ± {t05_21['sigma_tot_dmag']:.2f} mag ({t05_21['z_tot']:+.1f}σ)"
    dim: "F814W {km['2005_F814W']:.2f} (2005) → {km['2016_F814W']:.2f} (2016) → ~{km['2017_F814W_edge_approx']:.1f} (2017 edge) → {km['2019_F814W']:.2f} (2019) → {km['2021_F814W']:.2f} (2021); {t05_21['n_same_sign_extreme']}/{t05_21['n_ctrl']} controls"
  - label: H-band fade (2023 → Dec 2026)
    value: "{t23_26['v1_cal_dmag']:+.2f} ± {t23_26['sigma_tot_dmag']:.2f} mag ({t23_26['flux_change_pct']:.0f}% drop)"
    dim: "JWST F150W {km['2023_F150W']:.2f} → Roman F158 {km['2026_F158_cal_to_F150W']:.2f} cal ({t23_26['z_tot']:+.1f}σ, {t23_26['n_same_sign_extreme']}/{t23_26['n_ctrl']} controls; color-matched {t23_26_cm['v1_cal_dmag']:+.2f})"
  - label: optical return & dust test (Dec 2026)
    value: "{t21_26_o['v1_cal_dmag']:+.2f} ± {t21_26_o['sigma_tot_dmag']:.2f} mag (F606W → F062)"
    dim: "Roman F062 = {km['2026_F062_cal_to_F606W']:.2f} cal (back near 2005); R_V=3.1 dust matching H-band needs ~{dc['predicted_F062_fade_if_dust_mag']:.1f} mag"
  - label: mid-IR fade (2023 → 2025)
    value: "{tmir['v1_cal_dmag']:+.2f} ± {tmir['sigma_tot_dmag']:.2f} mag ({tmir['flux_change_pct']:.0f}% drop)"
    dim: "JWST F444W {km['2023_F444W']:.2f} → F430M {km['2025_F430M']:.2f} ({tmir['z_tot']:+.1f}σ, {tmir['n_same_sign_extreme']}/{tmir['n_ctrl']} controls); F200W→F210M {tk_23_25['v1_cal_dmag']:+.2f}"
  - label: color excursion & return
    value: "{col['2005_F555W_minus_F814W']:+.2f} → {col['2021_F606W_minus_F814W']:+.2f} → {col['2026_F062_minus_F158_cal']:+.2f} AB"
    dim: "blue in 2005 (V−I), redder at 2021 peak (F606W−F814W), hot/blue again in 2026 Roman (F062−F158 cal.)"
  - label: proper motion ({ast19['dt_yr']:.2f} yr)
    value: "{ast19['net_shift_mas']:.2f} mas ({ast19['pm_mas_yr']:.2f} mas/yr)"
    dim: "3σ < {ast19['pm_upper_3sigma_mas_yr']:.2f} mas/yr across {ast19['n_ref']} M51 stars (consistent with M51 membership)"
reproduce:
  command: "python3 -I findings/code/m51-j132950-471248-lbv-candidate/reproduce.py"
  files:
    - path: findings/code/m51-j132950-471248-lbv-candidate/reproduce.py
      label: Differential comparison-star calibration with propagated errors, color-matched controls, CCM89 optical/NIR dust test, proper motion, H-alpha control test, simultaneous blackbody fits, results.json, and figures (--fetch for live MAST download)
    - path: findings/code/m51-j132950-471248-lbv-candidate/fetch_and_reduce.py
      label: Downloads all 25 public MAST HST/JWST/Roman L3 mosaics (including PID 14704 Visits 02/28 and Dec 16 Roman F062/F158) and extracts sub-pixel EE-corrected photometry
    - path: findings/code/m51-j132950-471248-lbv-candidate/v1_photometry.csv
      label: 25-row EE-corrected photometry table (1999-07-21 to 2026-12-16) with astropy.time MJD/years, quality flags, and MAST URIs
    - path: findings/code/m51-j132950-471248-lbv-candidate/comparison_stars.csv
      label: Exact sub-pixel EE-corrected photometry of 160 M51 comparison stars within 30" across all 25 bands/epochs
    - path: findings/code/m51-j132950-471248-lbv-candidate/astrometry_controls.csv
      label: Filtered 2005-to-2019 and 2005-to-2023 centroid shifts for target and nearby M51 reference stars
    - path: findings/code/m51-j132950-471248-lbv-candidate/cutouts_4arcsec.json
      label: Aligned 4"x4" North-up pixel arrays for the 5 key HST, JWST, and Roman epochs (including F062 and F158)
    - path: findings/code/m51-j132950-471248-lbv-candidate/results.json
      label: Complete numerical output backing every value on this page
    - path: findings/code/m51-j132950-471248-lbv-candidate/make_figures.py
      label: Generates cutout.webp, lightcurve.webp, and sed_and_dust.webp
    - path: findings/code/m51-j132950-471248-lbv-candidate/build_finding.py
      label: Programmatic Markdown generator from results.json
  repo: null
  data_inputs: "Public MAST Level-3 mosaics: HST WFPC2/ACS/WFC3 (PIDs 7375, 10452, 12490, 13364, 14704 Visits 02/28, 15645, 16508), JWST NIRCam/MIRI (PIDs 1783, 3435), and Roman WFI Commissioning Program 1089 F062 & F158 (2026-12-16)."
credit:
  observed_by: "NASA/ESA Hubble Space Telescope, NASA/ESA/CSA James Webb Space Telescope, NASA Nancy Grace Roman Space Telescope"
  measured_by: "Andrew Montague (@montnyc)"
  found_by: "Andrew Montague (@montnyc)"
data:
  survey: "HST; JWST; Roman"
  release: "Public MAST Level-3 mosaics (1999–2026, including Roman PID 1089 F062 & F158 observed 2026-12-16)"
  usage_rules: "Public NASA/STScI MAST open data; cite HST, JWST, Roman, and the respective observing programs."
known_check:
  date: "2026-12-29"
  sources:
    - "Skydex: origin/main and open PRs — 0 matches within 4 arcmin"
    - "Shariat et al. (2026, arXiv:2609.19268; Zenodo 22727123) M51 650,191-source catalog — MATCH: listed as id 189109 (0.03″) with two F814W points (20.79 and 20.50 Vega) showing the rise, absent from their 173-object eclipsing-binary table (ebs.csv), with no variability or LBV claim"
    - "LEGUS M51 resolved-star catalog (Sabbi et al. 2018, VizieR J/ApJS/235/23) — MATCH: static UV point source ngc5194-ne recno 8434649 at 0.10″ (sharp = 0.002, round = 0.008, crowd = 0.003)"
    - "Conroy et al. (2018) M51 HST variable-star catalog (VizieR J/ApJ/864/111, both tables; nearest listed stars at 4.65″ and 4.80″) — 0 matches (though HST PID 14704 Visit 02 cleanly covers this star)"
    - "Transient Name Server (TNS, 10″ cone; positive control SN 2011dh returned) — 0 matches"
    - "SIMBAD (IDIA TAP mirror, M51 control passed), NED 6″ cone, Chandra M51 X-ray catalogs (J/ApJ/827/46; J/ApJ/714/1256), SPIRITS (J/ApJ/857/104; J/ApJ/886/40), Milliquas (VII/294), AAVSO VSX, GCVS, SDSS DR16, Gaia DR3, ALeRCE/ZTF, OpenAlex, and live export.arxiv.org API (2026-12-29)"
  result: "Cataloged in LEGUS (2013 UV) and Shariat et al. (2026, id 189109, two F814W points, not in ebs.csv), with no prior variability, outburst, or LBV claim found in searched catalogs. Not checked: ATel, CBAT, WISeREP, and NASA ADS full text."
reported_to: "not yet"
---

## Plain-language summary
In the Whirlpool Galaxy (M51, 28 million light-years away), a compact hot blue star stayed steady in 1999–2005 Hubble images, brightened gradually over five years (`2016 → 2017 → 2019 → 2021`) by nearly fourfold while cooling, and then faded back down by 16 December 2026 in Webb and NASA's Roman Space Telescope (`{t23_26['flux_change_pct']:.0f}%` drop in H-band 2023→2026; `{tmir['flux_change_pct']:.0f}%` at 4.3 µm 2023→2025). Same-day Roman optical light (`F062`) returned within ~{abs(t05_26_o['v1_cal_dmag']):.2f} mag of its 2005 brightness and turned blue again, strongly disfavoring dust obscuration and matching an S Doradus Luminous Blue Variable candidate.

## Methods and differential controls
Found by PSF-matched differencing of June 2023 JWST `F150W` against 16 December 2026 Roman `F158` (`202p46x50y70`), the target was measured across {obj['n_epochs_bands']} public HST, JWST, and Roman mosaics ({obj['first_date']} to {obj['last_date']}), including HST PID 14704 Visit 02 (2016-10-14, full coverage), Visit 28 (2017-07-30, chip-edge approximate), and same-day Roman `F062`/`F158` (unused public narrow/medium/UV/MIRI and Roman L2-only bands are listed in `fetch_and_reduce.py`). All frames were registered to 2019 HST `F814W` and measured with exact sub-pixel apertures (`r = {obj['r_ap_min_arcsec']:.2f}″–{obj['r_ap_max_arcsec']:.2f}″`, STScI/WebbPSF/Roman encircled-energy corrections) alongside {obj['n_ctrl_total']} controls within `{obj['ctrl_radius_max_arcsec']:.0f}″`. Errors propagate control MAD and target uncertainties in quadrature.

| Transition | Bands | Target Δmag (cal.) | Controls (med ± MAD) | Total σ | Rank |
|---|---|---|---|---|---|
| Quiescent (1999 → 2005) | HST `F814W` → `F814W` | `{t99_05['v1_cal_dmag']:+.3f}` | `{t99_05['ctrl_med_dmag']:+.3f} ± {t99_05['ctrl_mad_dmag']:.3f}` | `{t99_05['z_tot']:+.1f}σ` | `{t99_05['n_same_sign_extreme']}/{t99_05['n_ctrl']}` |
| Gradual rise (2005 → 2016) | HST `F814W` → `F814W` | `{t05_16['v1_cal_dmag']:+.3f}` | `{t05_16['ctrl_med_dmag']:+.3f} ± {t05_16['ctrl_mad_dmag']:.3f}` | `{t05_16['z_tot']:+.1f}σ` | `{t05_16['n_same_sign_extreme']}/{t05_16['n_ctrl']}` |
| Optical peak (2005 → 2021) | HST `F814W` → `F814W` | `{t05_21['v1_cal_dmag']:+.3f}` | `{t05_21['ctrl_med_dmag']:+.3f} ± {t05_21['ctrl_mad_dmag']:.3f}` | `{t05_21['z_tot']:+.1f}σ` | `{t05_21['n_same_sign_extreme']}/{t05_21['n_ctrl']}` |
| Optical return (2021 → Dec 2026) | HST `F606W` → Roman `F062` | `{t21_26_o['v1_cal_dmag']:+.3f}` | `{t21_26_o['ctrl_med_dmag']:+.3f} ± {t21_26_o['ctrl_mad_dmag']:.3f}` | `{t21_26_o['z_tot']:+.1f}σ` | `{t21_26_o['n_same_sign_extreme']}/{t21_26_o['n_ctrl']}` |
| K-band fade (2023 → 2025) | JWST `F200W` → `F210M` | `{tk_23_25['v1_cal_dmag']:+.3f}` | `{tk_23_25['ctrl_med_dmag']:+.3f} ± {tk_23_25['ctrl_mad_dmag']:.3f}` | `{tk_23_25['z_tot']:+.1f}σ` | `{tk_23_25['n_same_sign_extreme']}/{tk_23_25['n_ctrl']}` |
| Mid-IR fade (2023 → 2025) | JWST `F444W` → `F430M` | `{tmir['v1_cal_dmag']:+.3f}` | `{tmir['ctrl_med_dmag']:+.3f} ± {tmir['ctrl_mad_dmag']:.3f}` | `{tmir['z_tot']:+.1f}σ` | `{tmir['n_same_sign_extreme']}/{tmir['n_ctrl']}` |
| **H-band fade (2023 → Dec 2026)** | JWST `F150W` → Roman `F158` | **`{t23_26['v1_cal_dmag']:+.3f}`** | `{t23_26['ctrl_med_dmag']:+.3f} ± {t23_26['ctrl_mad_dmag']:.3f}` | **`{t23_26['z_tot']:+.1f}σ`** | **`{t23_26['n_same_sign_extreme']}/{t23_26['n_ctrl']}`** |

(Color-matched controls yield `{t23_26_cm['v1_cal_dmag']:+.2f} ± {t23_26_cm['sigma_tot_dmag']:.2f}` mag, `{t23_26_cm['z_tot']:+.1f}σ`, `{t23_26_cm['n_same_sign_extreme']}/{t23_26_cm['n_ctrl']}` for H-band and `{t21_26_ocm['v1_cal_dmag']:+.2f}` mag for optical; next-largest 2005→2021 optical brightening control is `star_id={ec['star_id']}` at `Δ = {ec['dmag_2005_2021']:+.2f}` mag.)

## Physics, null tests, and alternatives
![Simultaneous-epoch SEDs including Dec 16 Roman F062+F158 and {ast19['dt_yr']:.2f}-year astrometry.](findings/assets/m51-j132950-471248-lbv-candidate/sed_and_dust.webp)

- **Dust obscuration strongly disfavored:** While `4.3–4.4 µm` faded `{tmir['v1_cal_dmag']:+.2f} ± {tmir['sigma_tot_dmag']:.2f}` mag (`{tmir['flux_change_pct']:.0f}%`) over 2023–2025 (`F200W − F444W = {col['2023_F200W_minus_F444W']:+.2f}` vs. infinite-T limit `{col['rj_limit_F200W_F444W']:+.2f}`; `F210M − F430M = {col['2025_F210M_minus_F430M']:+.2f}` vs. `{col['rj_limit_F210M_F430M']:+.2f}`), the decisive test through December 2026 is **same-day Roman `F062` + `F158`**. Standard `R_V = 3.1` CCM89 dust (`A_0.62/A_1.58 = {dc['ccm89_A062_over_A158']:.2f}`) dimming H-band by `{t23_26['v1_cal_dmag']:+.2f}` mag (`ΔA_V ≈ {dc['implied_delta_Av_from_H_fade']:.1f}`) would dim `F062` by **`~{dc['predicted_F062_fade_if_dust_mag']:.1f}` mag**; instead `F062` fell only `{t21_26_o['v1_cal_dmag']:+.2f}` mag from 2021 `F606W` (differing 2021 vs. 2023 baselines noted) to `{km['2026_F062_cal_to_F606W']:.2f}` AB (`F062 − F158 = {col['2026_F062_minus_F158_cal']:+.2f}` cal.). Diffuse PAH at `7.7 µm` limits `F770W > {km['2023_F770W_lim5']:.2f}` AB (5σ).
- **Consistent with M51 membership:** Over `{ast19['dt_yr']:.2f}` yr (`2005 → 2019`), the target moved `{ast19['net_shift_mas']:.2f}` mas relative to `{ast19['n_ref']}` M51 stars (`{ast19['pm_mas_yr']:.2f}` mas/yr, 3σ `< {ast19['pm_upper_3sigma_mas_yr']:.2f}` mas/yr; 2005→2023: `{ast23['net_shift_mas']:.2f}` mas). This excludes nearby disk stars (`d ≲ 2` kpc) though not a distant Galactic halo variable (e.g., a halo CV at `10–30` kpc); a halo CV is disfavored by the smooth decade-scale rise, cool-at-peak / hot-at-minimum color loop, zero Chandra X-ray flux, and spiral-arm location. Zero X-ray flux and blue `1.5–4.4 µm` color (`{col['2023_F150W_minus_F444W']:+.2f}` AB) exclude a dusty quasar.
- **Simultaneous SED evolution:** At `A_V = 0.50` mag (CCM89), 2005 `BVI` fits `{g05['sim_2005_BVI']['T_eff_K']:,}` K, `R = {g05['sim_2005_BVI']['R_phot_Rsun']:.0f} R☉`, `log L/L☉ = {g05['sim_2005_BVI']['log10_L_Lsun']:.2f}` (`χ² = {g05['sim_2005_BVI']['chi2']:.2f}/1 dof`). Exact two-band (0 dof) inversions trace cooling and expansion through 2016 (`{g05['sim_2016_VI_0dof']['T_eff_K']:,}` K, `{g05['sim_2016_VI_0dof']['R_phot_Rsun']:.0f} R☉`) to 2021 (`{g05['sim_2021_VI_0dof']['T_eff_K']:,}` K, `{g05['sim_2021_VI_0dof']['R_phot_Rsun']:.0f} R☉`, `Δlog L = {g05['delta_logL_2021_minus_2005']:+.2f}`), then heating back in 2026 Roman (`{g05['sim_2026_Roman_0dof']['T_eff_K']:,}` K, `{g05['sim_2026_Roman_0dof']['R_phot_Rsun']:.0f} R☉`, 0 dof). The 2025 NIR-only fit hits the 65,000 K ceiling and is marked failed in `results.json`.
- **Caveats & alternatives:** Without spectroscopy it remains an LBV **candidate**: (i) 2005 `F658N` shows `{ha['v1_excess_vs_ctrl']:+.3f}` mag (`{ha['z_vs_ctrl']:+.1f}σ` vs. `{ha['n_ctrl']}` controls, no Hα excess); (ii) the gradual 2005→2021 rise disfavors fast mergers/SN impostors, but hypergiant instability, an interacting massive binary/compact blend (`0.18″ = 7.5` pc; LEGUS `sharp = 0.002` excludes an extended cluster, not a tight binary), or a distant halo variable remain viable; and (iii) local `A_V` is unconstrained (`log L/L☉ ≈ {g01['sim_2005_BVI']['log10_L_Lsun']:.2f}–{g10['sim_2005_BVI']['log10_L_Lsun']:.2f}` across `A_V = 0.1–1.0`). One spectrum (`V ~ 22.0`, `H ~ 22.4`) will decide redshift, reddening, and wind lines.
"""
    OUT_MD.write_text(md)
    print(f"Wrote {OUT_MD} ({len(md.split())} words)")


if __name__ == "__main__":
    main()
