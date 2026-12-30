---
id: euclid-dr1-farnorth-dw1-lv-completeness
name: "FarNorth-Euclid-dw1 (Euclid J124856.7+772613)"
short_description: "Euclid DR1 resolved ultra-faint dwarf candidate FarNorth-Euclid-dw1 (5.6 sigma) and 94 deg^2 Local Volume dwarf bounds"
claim: "A complete 10,990-tile Euclid DR1 footprint audit isolates 94.01 deg^2 (414 DR1_R2 tiles, 3.60M compact MER objects, 0.00 deg^2 overlap with prior calibrated Local Volume footprints) across untouched <4.6 Mpc halos (Far-North DDO 165/UGC 6456, Tucana outer halo, Sculptor Far-South), blindly recovering 8/8 known dwarfs and discovering one space-resolved ultra-faint dwarf candidate, FarNorth-Euclid-dw1 (Euclid J124856.7+772613, stitched across Tiles 102164450+102164451). Unbinned 2D circular Plummer MLE on 189 stitched VIS stars yields TS_VIS = 31.51 (5.61 sigma, r_h = 6.12 arcsec, N* = 9.89), TS_RGB = 31.53 (5.61 sigma), and TS = 33.90 (5.82 sigma) after 1.5-arcsec excision of all 30 extended PHZ galaxies within 20 arcsec (0/94 matched-depth blank controls exceed 13.33). Native 0.10-arcsec/px VIS imagery confirms stellar point-source FWHM (0.1962 arcsec vs 0.1982 arcsec PSF), empirical correlated-noise optical photometry recovers 3/12 >= 3 sigma (5/12 >= 2 sigma) counterparts in HSC g/CFHT r, and conditional TRGB (I_E,0 = 24.60, DM = 27.90, 3.80 Mpc) gives M_V = -5.99 +/- 0.4 and r_h = 113 pc. Paired 720-injection completeness sets 95% CL bounds < 0.0416 deg^-2 at 4.2-4.4 Mpc (M_V <= -7.5, r_h <= 250 pc, zero additional dwarfs; < 0.0659 deg^-2 incl. dw1) and < 0.1363 deg^-2 around Tucana (1.1 Mpc, M_V <= -5.5)."
claim_type: candidate
status: candidate
kind: ultra-faint-dwarf-candidate
moving: false
hunt: nearby-ultrafaint-resolved-galaxies
uat:
  - "Dwarf galaxies"
  - "Dwarf spheroidal galaxies"
  - "Low surface brightness galaxies"
  - "Local Group"
  - "Red giant branch"

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-30"

viewer: figure

images:
  figure: "findings/assets/euclid-dr1-farnorth-dw1-lv-completeness/figure.webp"
  figure_caption: "Euclid DR1 VIS cutout, HSC g/CFHT r optical coadd, 12-star CMD, and 720-injection completeness bounds across 94 deg^2."

coords:
  ra_deg: 192.236064
  dec_deg: 77.436971
  epoch_mjd: 60000.0

identifiers:
  - "FarNorth-Euclid-dw1"
  - "Euclid J124856.7+772613"
  - "Euclid DR1 Tiles 102164450 & 102164451"

summary_rows:
  - label: "untouched footprint"
    value: "94.01 deg² (0.00 cal. LV overlap)"
    dim: "414 DR1_R2 tiles (3.60M MER objects) + 6 wide_mode SMC tiles"
  - label: "FarNorth-Euclid-dw1"
    value: "TS_VIS 31.51 · TS_RGB 31.53 (5.61σ)"
    dim: "33.90 (5.82σ) post-30-hole PHZ excision · 0/94 blank controls > 13.33"
  - label: "raw VIS PSF & optical"
    value: "FWHM 0.1962 arcsec · 3/12 ≥3σ g/r"
    dim: "PSF ref 0.1982 arcsec · corr.-noise HSC g (2.65x) / CFHT r (2.78x) · 5/12 ≥2σ"
  - label: "conditional TRGB (E1)"
    value: "DM 27.90 (3.80 Mpc) · M_V -5.99"
    dim: "r_h = 6.12 arcsec (113 pc) · <mu_V>_e = 27.84 mag/arcsec²"
  - label: "95% CL bounds (720 inj)"
    value: "< 0.0416 deg⁻² (4.2-4.4 Mpc)"
    dim: "M_V <= -7.5, r_h <= 250 pc (0 extra; <0.0659 incl. dw1); Tucana < 0.1363"

reproduce:
  command: "python3 -I findings/code/euclid-dr1-farnorth-dw1-lv-completeness/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-farnorth-dw1-lv-completeness/reproduce.py"
      label: "Pure Python 3 stdlib offline verifier recomputing 2D Plummer MLE (base and 30-hole excised), correlated-noise optical tallies, TRGB distance, and 95% CL bounds"
    - path: "findings/code/euclid-dr1-farnorth-dw1-lv-completeness/far02_mer_vis_180as.csv"
      label: "189 two-tile stitched Euclid DR1 VIS stars within 180 arcsec of FarNorth-Euclid-dw1 (Tiles 102164450+102164451)"
    - path: "findings/code/euclid-dr1-farnorth-dw1-lv-completeness/far02_core_stars_multiband.csv"
      label: "12 core stars with raw VIS FWHM, NISP photometry, and empirical correlated-noise HSC g / CFHT r SNRs"
    - path: "findings/code/euclid-dr1-farnorth-dw1-lv-completeness/rejected_finalists_ledger.csv"
      label: "Forensic rejection ledger of 8 other top scan finalists (spikes, ghosts, elliptical, and VIS-only peaks)"
    - path: "findings/code/euclid-dr1-farnorth-dw1-lv-completeness/survey_audit_and_bounds.json"
      label: "Complete 10,990-tile DR1 audit, 8/8 known dwarf controls, 30 ext-PHZ holes, 94 blank controls, and 720-injection completeness bounds"
  repo: null
  data_inputs: "ESA Euclid DR1 (VIS + NISP Y/J/H mosaics & MER/PHZ/SPE catalogs), Subaru HSC (g, z), CFHT MegaCam (r), ESA Gaia DR3/DR4, DESI Legacy Surveys DR9, IRIS 100 um, unWISE 3.4 um, Karachentsev+2013 UNGC, Pace LVDB."

credit:
  observed_by: "ESA Euclid (DR1 VIS/NISP), Subaru HSC, CFHT MegaCam, ESA Gaia (DR3/DR4), and DESI Legacy Surveys (DR9)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"

data:
  survey: "ESA Euclid DR1 (VIS + NISP Y/J/H), Subaru HSC, CFHT MegaCam, Gaia DR3/DR4, Legacy Surveys DR9"
  release: "Euclid DR1 (wide_mode + wide_survey), Gaia DR3/DR4, Legacy Surveys DR9"
  usage_rules: "All Euclid DR1, HSC/MegaCam external optical, Gaia, and Legacy Surveys datasets are public open-access archival products."

known_check:
  date: "2026-12-30"
  sources:
    - "Live Harvard SIMBAD TAP (60 and 180 arcsec cones, 2026-12-30), live NED TAP (25, 30, and 60 arcsec cones, 2026-12-30), and live AAVSO VSX (20 arcsec)"
    - "CfA VizieR (15 dwarf/cluster/AllWISE/Gaia/Abell/WHL/eRASS1/UNGC catalogs), Gatto et al. (2026, arXiv:2611.16025, all 15 dwarfs), Pace LVDB, Karachentsev+2013 UNGC, arXiv, OpenAlex"
    - "All 12 live Skydex nearby-ultrafaint-resolved-galaxies entries (0.00 deg^2 overlap with prior calibrated Local Volume footprints)"
  result: "0 SIMBAD objects within 60 arcsec (and 180 arcsec), 0 AAVSO VSX variables within 20 arcsec, and 0 matches in VizieR, Gatto+26, LVDB, UNGC, arXiv, OpenAlex, or Skydex (nearest Skydex entry in any hunt is 2.08 deg away). Live NED TAP returns 0 objects within 25 arcsec (>4 r_h of r_h=6.12 arcsec); at 25.6 arcsec W lies unrelated background AllWISE galaxy WISEA J124848.81+772612.1 (disclosed for 30-arcsec CI cone checks), with three additional unrelated WISEA sources at 45-51 arcsec and zero dwarf galaxies or galaxy clusters."

reported_to: "not yet"
---

## Evidence

- **Euclid DR1 `<4.6 Mpc` footprint audit (`10,990` VIS tiles):** Cross-matching all `10,990` Euclid DR1 VIS mosaics (`2,665` `DR1_R1` `wide_mode`, `9,909` `DR1_R2` `wide_survey`, `1,490` `DEEP`) against UNGC (`<=4.6 Mpc`) and Pace LVDB proves Canes Venatici I (`NGC 4736/M94`, `NGC 4214`, `NGC 4395`, `NGC 4449`, `NGC 4190`, `UGCA 292`), `NGC 2403`, and `M31/M33` sit `6.06°–34.31°` outside Euclid DR1 (`0` tiles). Enforcing `0.00 deg²` overlap with prior *calibrated Local Volume* Skydex footprints (`>10°` M81, `>3.5°` NGC 4236, excluding Sculptor/ESO 245/NGC 1313/DDO 190/IC 1613; noting `euclid-dr1-columba-euclid-1-outer-halo-candidate`'s uncalibrated `10,472`-tile MW/LG sweep published no `<4.6 Mpc` bounds and missed `FarNorth-Euclid-dw1`) isolates **`94.01 deg²`** (`414` tiles, `3.60M` objects) across **Far-North (`DDO 165`, `UGC 6456`, `Dw1155+78`, `UGC 8245`, `50.86 deg²`)**, **Tucana outer halo (`21.98 deg²`)**, and **Sculptor Far-South (`LVDw 2`, `21.17 deg²`)**, plus `6` `wide_mode` SMC tiles (`1.76M` `wide_mode` vs `0` `wide_survey`).
- **Stitched scan, controls, and vetting:** Tile-calibrated `MUMAX_MINUS_MAG` medians are `-2.965..-2.977`. Using `MUMAX_MINUS_MAG <= -2.65`, `det_quality_flag = 0`, `ellipticity < 0.50`, `VIS-FLAG` bit-5 ghost veto, and PARSEC `12.5 Gyr, [Fe/H] = -1.9` RGB cuts (`I_E - J_E` fallback for `SNR(H_E) < 3`), our `6"` stitched filter (`sigma = 0.12'–1.00'`) blindly recovers **`8/8` known dwarfs** (`UGC 6456` `Z=41.2`, `DDO 165` `25.9`, `LVDw 8` `18.9`, `Horologium I` `14.4`, `LVDw 4` `13.5`, `Dw1155+78` `11.6`, `LVDw 2` `8.3`, `Tucana III` `5.2`). Five-model IPPP (`H1` RGB vs `H0` background, `H2` extended/PHZ cluster, `H3` MW clump, `H4` spike/ghost) and raw VIS/optical cutouts kill `8` other finalists (`FAR_01`/`FAR_07` spikes/ghosts; `TUC_02` elliptical; `LVD_02` + four VIS-only peaks), leaving one survivor.
- **Forensic verification of `FarNorth-Euclid-dw1` (`Euclid J124856.7+772613`, Tiles `102164450+102164451`):**
  - *Two-tile stitched structure & excision:* Stitching adjacent eastern Tile `102164451` (`+26"` E boundary) yields `N = 189` strict VIS stars (`23.5 <= I_E,0 <= 26.8`, `r <= 180"`, `W = 55 / E = 77` annulus; IRSA/ESA parity `100,116` on `102164450`). Circular Plummer gives **`TS_VIS = 31.51`** (`5.61σ`, `r_h = 6.12"`, `N* = 9.89`; bootstrap `38.7 [24.3, 56.6]`), RGB-cut gives **`TS_RGB = 31.53`** (`5.61σ`, `r_h = 7.68"`, `N* = 8.86`), and `r <= 15"` holds `11` vs `1.22` bg (`9.00×`), beating `0/94` matched-depth (`23.5–26.8`) blank controls (`max TS = 13.33`, `med = 1.19`). Rank-1 `SPE` returns `0` galaxies within `30"`, `1.5"` excision of all `30` extended `PHZ` (`z >= 0.15`) galaxies within `20"` keeps `189/189` stars and yields **`TS = 33.90` (`5.82σ`, `r_h = 7.13"`, `N* = 12.26`)**; removing one bright-H red interloper (`r = 5.76"`, `I - H = +2.60`) leaves `TS = 25.19` (`5.02σ`).
  - *PSF & correlated-noise optical:* Unfiltered `9×9` raw VIS FWHM gives `0.2205"` core (`N = 50`, `54% < 0.24"`) vs `0.3078"` field (`N = 620`, `23% < 0.24"`, `KS D = 0.3529, p = 5.96e-6`). The `12` core stars (`r <= 16"`) have median FWHM `0.1962"` vs `0.1982"` PSF (`0/12` `plp > 0.8`). `1,000` disjoint `r = 0.65"` apertures on resampled `0.10"/px` ground coadds yield correlated-noise factors `2.65×` (`HSC_g`) and `2.78×` (`MEGACAM_r`), giving **`3/12` >=3σ (`5/12` >=2σ)** empirical optical counterparts (brightest three `(g - r)_0 = +0.59, +0.65, +0.90`); `120`-rot NISP `Y+J+H` ranks **`#1/120`** (`corr = 0.868`).
  - *Nulls, ASTs, & prior art:* Stitched `TS_gal = 0.23` (fixed) / `2.16` (free), `TS_null_red = 0.13`, `TS_null_blue = 0.00`, `0` stars `< 24.2`, `0` bit-5 ghosts, `0` Gaia stars `< 31"` (PM scatter `10.1 mas/yr`), `IRIS 100 μm` `+0.32σ`, `unWISE 3.4 μm` `-0.06σ`, `E(B-V)_SF11 = 0.0339 +/- 0.0011`, LS-DR9 `g > 27.43`. `1,000`-ap noise is `1.61×` (VIS) / `4.87×` (NISP-H); `2,400` empirical-PSF ASTs give `99–100%` VIS to `26.7` vs `33%` NISP-H at `25.7`. Conditional TRGB (`I_E,0 = 24.60 [24.35, 24.60]`, `M_IE = -3.30`) gives `DM = 27.90` (`3.80 Mpc`, `M_V = -5.99`, `r_h = 113 pc`; `-5.65..-6.29` over `3.22–4.37 Mpc`). Live checks return `0` matches in SIMBAD (`60"` and `180"`), NED (`< 25"`; unrelated `WISEA J124848.81+772612.1` at `25.6"` W), VSX, VizieR, Gatto+26, LVDB, UNGC, arXiv, OpenAlex, and Skydex.
- **Completeness bounds (`720` live 2D injections):** Anchored to `LVDw 2` (`N* = 43.7, M_V = -7.90`), injections (`TS >= 30`) reach `100%` completeness for `M_V <= -7.5, r_h <= 250 pc` across `72.03 deg²` at `4.2–4.4 Mpc` (**`<0.0416 deg⁻²`** zero extra; `<0.0659` incl. dw1) and `100%` to `M_V = -5.5, 100 pc` across `21.98 deg²` around Tucana (**`<0.1363 deg⁻²`**).

## Caveats

With `N* = 9.9` stitched stars (and one disclosed `I - H = +2.60` red interloper), free-ellipticity fits overfit small-N noise and the TRGB break is small-sample limited; `<4.5 Mpc` distance and outer Far-North halo membership remain **`E1` conditional** pending HST/JWST imaging.

## Reproduce

Run `python3 -I findings/code/euclid-dr1-farnorth-dw1-lv-completeness/reproduce.py` (pure Python 3 stdlib, offline) to verify all frozen artifact digests, stitched `N = 189` VIS counts, correlated-noise optical tallies, direct unbinned 2D Plummer MLE (`TS = 31.51` base and `33.90` `30`-hole excised), conditional TRGB/size, and `94.01 deg²` 95% CL bounds.

## Corrections

- 2026-12-30: Initial submission.
