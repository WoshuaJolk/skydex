---
id: gaia-dr4-parallax-bias-accreted-halo-planet-null
name: "Gaia DR4 Parallax-Bias 6D Chemodynamical Audit & Accreted-Halo Exoplanet Null"
claim_type: null-result
kind: exoplanet-population-audit
hunt: extragalactic-origin-host-planets
status: null-result
short_description: "17.3% Gaia DR4 parallax-bias halo FP rate, 4 newly exposed halo TOI SB1s, and calibrated <0.086% accreted-planet null"
claim: "A dual raw versus tentative_parallax_bias-corrected 6D Galactic orbit census (MWPotential2014 + 3D symplectic leapfrog + 300-draw 5D-covariance Monte Carlo) of 4,877 NASA Exoplanet Archive confirmed hosts (3,478 clean 6D) and 7,841 TESS TOI hosts (5,681 clean 6D) paired with non-circular 5-fold cross-validated GALAH DR4 pure-GSE versus thick-disk benchmarks (N = 148 vs 400; ROC-AUC = 0.9792, TPR = 93.2%, FPR = 4.5%) yields zero undisputed confirmed extragalactic-origin (M1) exoplanets (0/3,478; Clopper-Pearson 95% upper limit < 0.0861% raw, < 0.0923-0.0973% completeness-corrected). Uncorrected Gaia DR4 tentative_parallax_bias (median -0.059 mas) generates a 17.3% all-6D (9/52; CP 95% CI 8.2-30.3%) and 11.9% clean-6D (5/42; CP 95% CI 4.0-25.6%) raw kinematic-halo false-positive rate and shifts BD+20 2457 from Sequoia-like L_z = -565 into the GSE box (L_z = -374 kpc km/s). Strictly filtered Gaia DR4 RvsEpochParametersSingle (rv_validity_flag = True) and bit-12-masked EpochPhotometry further expose four previously uncited active halo TOI planet candidates absent from Gaia DR4 NSS (TOI-3462.01, TOI-5579.01, TOI-2867.01, TOI-3209.01) as spectroscopic/eclipsing binaries."
discovered_date: "2026-12-29"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
moving: false
uat:
  - "Exoplanets"
  - "Milky Way stellar halo"
  - "Galactic archaeology"
  - "Stellar kinematics"
  - "Space astrometry"
reported_to: "not yet"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-parallax-bias-accreted-halo-planet-null/figure.webp"
  figure_caption: "Gaia DR4 parallax-bias halo FP audit (17.3% raw, 11.9% clean-6D), 4 SB1/EB refutations, and 0/3,478 accreted-halo planet null."
summary_rows:
  - label: "Confirmed M1 Null"
    value: "0 / 3,478 clean-6D confirmed hosts (< 0.0861% at 95% CL)"
    dim: "Completeness-corrected 95% UL < 0.0923% (3D GALAH chem) / < 0.0973% (2D chem)"
  - label: "Parallax-Bias Halo FPs"
    value: "9/52 = 17.3% all-6D; 5/42 = 11.9% clean-6D raw halo FPs"
    dim: "Collapse into thin/thick disk once Gaia DR4 tentative_parallax_bias (-0.059 mas) is subtracted"
  - label: "GALAH DR4 Calibration"
    value: "ROC-AUC = 0.9792, TPR = 93.2%, FPR = 4.5% (N = 148 + 400)"
    dim: "Non-circular 5-fold CV pure-GSE vs thick-disk ([Fe/H], [Mg/Fe], [Al/Fe]) classifier"
  - label: "Novel Halo TOI SB1s"
    value: "4 previously uncited active PC TOIs refuted outside NSS"
    dim: "TOI-3462.01, TOI-5579.01, TOI-2867.01, TOI-3209.01 exposed via raw Gaia DR4 RVS/Phot epochs"
credit:
  observed_by: "ESA Gaia (DR4 GaiaSource, ApRvs, ApChem, RvsEpochParametersSingle, EpochPhotometry, EpochImageGoldenSample); GALAH DR4; NASA Exoplanet Archive; TESS/ExoFOP"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4; GALAH DR4; NASA Exoplanet Archive; TESS/ExoFOP"
  release: "Gaia DR4 (Dec 2026); GALAH DR4; NASA Exoplanet Archive pscomppars & toi (Dec 2026)"
  usage_rules: "Public archival data only; compact frozen orbit table, calibration JSON, and pure-stdlib verifier attached."
known_check:
  date: "2026-12-29"
  sources:
    - "All live Skydex findings and supplementary tables across all hunts as of 2026-12-29"
    - "NASA Exoplanet Archive pscomppars & toi, ExoFOP-TESS, GALAH DR4, VizieR, Zenodo, arXiv full-text index"
  result: "Extends prior Gaia DR4 halo censuses (gaia-dr4-chemodynamical-halo-planet-null, gaia-dr4-accreted-halo-planet-audit, gaia-dr4-extragalactic-lp-730-23, gaia-dr4-galah-accreted-halo-substellar-benchmark, gaia-dr4-tess-extragalactic-halo-planet-cliff, gaia-dr4-accreted-halo-ctoi-census, gaia-dr4-eight-accreted-halo-substellar-companions, accreted-halo-exoplanet-census-2026). While gaia-dr4-accreted-halo-planet-audit and gaia-dr4-extragalactic-lp-730-23 already applied bias-corrected parallaxes and gaia-dr4-galah-accreted-halo-substellar-benchmark (2026-12-18) built a 74,597-star GALAH DR4 Splash-vs-GSE benchmark exposing TOI-2680.01 as high-[Al/Fe] Splash, this work adds the dual raw-versus-bias-corrected boundary-crossing FP census (9/52 all-6D; 5/42 clean-6D), non-circular GALAH completeness-corrected 95% upper limits, and four zero-overlap active halo PC SB1/EB refutations (TOI-3462.01, TOI-5579.01, TOI-2867.01, TOI-3209.01). Explicitly cites and excludes prior-art hosts Kapteyn, BD+20 2457, TOI-7019 b, TOI-2680.01, TOI-6342, TOI-6235, TOI-5962, TOI-324, TOI-5729, TOI-4345, TOI-2723, TOI-6845, TOI-5684, and TOI-2980."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-parallax-bias-accreted-halo-planet-null/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-parallax-bias-accreted-halo-planet-null/reproduce.py"
      label: "Standalone pure-stdlib offline verifier recomputing parallax-bias FP rates, Clopper-Pearson 95% CIs, and completeness-corrected upper limits"
    - path: "findings/code/gaia-dr4-parallax-bias-accreted-halo-planet-null/halo_hosts_dual_orbits.csv"
      label: "Frozen dual raw vs tentative_parallax_bias-corrected 6D orbit, chemistry, raw-epoch, and M1-M4 classification table for all 53 genuine halo hosts"
    - path: "findings/code/gaia-dr4-parallax-bias-accreted-halo-planet-null/calibration_summary.json"
      label: "SHA-256-sealed GALAH DR4 and Gaia DR4 ApRvs benchmark metrics and Clopper-Pearson 95% upper limits"
  data_inputs: "ESA Gaia DR4, GALAH DR4, NASA Exoplanet Archive, ExoFOP-TESS"
---

## Evidence

- **Dual raw vs bias-corrected 6D census:** We integrated 6D Galactic orbits in Bovy (2015) `MWPotential2014` (cross-verified against `astropy` Galactocentric to `0.052 km/s` and 3-Gyr 3D Cartesian symplectic leapfrog, with 300-draw 5D-covariance Monte Carlo errors) across `4,877` confirmed `pscomppars` hosts (`3,764` with 6D Gaia kinematics; `3,478` clean 6D) and `7,841` TESS TOI hosts (`7,166` with 6D; `5,681` clean 6D), explicitly evaluating both raw `parallax` and bias-corrected `parallax - tentative_parallax_bias`.
- **Non-circular GALAH DR4 chemodynamical calibration:** Training 5-fold cross-validated chemistry-only Gaussian likelihood-ratio classifiers on kinematically defined GALAH DR4 pure-GSE (`N = 148`, median `[Fe/H] = -1.06, [Al/Fe] = -0.11`) versus thick-disk (`N = 400`, median `[Fe/H] = -0.60, [Al/Fe] = +0.20`) stars achieves `ROC-AUC = 0.9792` (`TPR = 93.2%`, `FPR = 4.5%`) in `([Fe/H], [Mg/Fe], [Al/Fe])` and `ROC-AUC = 0.9718` (`TPR = 88.5%`, `FPR = 7.0%`) in `([Fe/H], [alpha/Fe])`.

## Measured

| Metric / Subset | Count | Fraction / Rate | Exact Clopper-Pearson 95% CI / UL | Notes |
|---|---:|---:|---|---|
| **Undisputed confirmed `M1` accreted planets** | `0 / 3,478` | `0.000%` | **`< 0.0861%`** (95% one-sided UL) | Completeness-corrected `< 0.0923%` (chem3) / `< 0.0973%` (chem2) |
| **Raw-only `tentative_parallax_bias` halo FPs (all 6D)** | `9 / 52` | **`17.31%`** | **`[8.23%, 30.33%]`** | Distant hosts (`raw_v_tot = 108-265` -> `corr_v_tot = 90-175 km/s`; `TOI-2652.01` crossed via `z_max = 2.73 -> 2.06 kpc`) |
| **Raw-only `tentative_parallax_bias` halo FPs (clean 6D)** | `5 / 42` | **`11.90%`** | **`[3.98%, 25.63%]`** | Subset passing `plx_SNR >= 5` & `RUWE < 1.4` (`TOI-3579.01`, `3059.01`, `3064.01`, `3528.01`, `1003.01`); 4/9 FPs also fail clean-6D cuts |
| **GSE-box boundary crossings from bias** | `3 / 53` | `5.66%` | `[1.18%, 15.66%]` | Includes `BD+20 2457` (`raw_Lz = -565.1` -> `corr_Lz = -374.1`) |
| **Uncited halo active-PC SB1/EBs outside NSS** | `4` | — | — | `TOI-3462.01`, `TOI-5579.01`, `TOI-2867.01`, `TOI-3209.01` |

- **Four zero-overlap halo PC binary refutations (`M3+M4`, absent from Gaia DR4 NSS):** Strictly filtering `RvsEpochParametersSingle` on `rv_validity_flag == True` plus bit-12-masked `EpochPhotometry` exposes `TOI-3462.01` (`std_RV = 25.32 km/s`, `red_chi2 = 9.75`), `TOI-5579.01` (`22.17 km/s`, `6.46`, `35.0 mmag` dip), `TOI-2867.01` (`40.35 km/s`, `14.39`), and `TOI-3209.01` (`18.01 km/s`, `17.10`, `85.4 mmag` MAD / `108.6 mmag` eclipse dip) as unreported spectroscopic/eclipsing binaries.
- **Confirmed-host breakdown (`10` `pscomppars` halo hosts):** `6` prograde heated thick-disk (`M2`: `Kepler-1567`, `Kepler-329`, `Kepler-1554`, `TIC 183374187`, `Kepler-1500`, `HD 11755`), `2` binary/high-RUWE thick-disk (`M3`: `HD 233832`, `KOI-1257`), and `2` disputed/brown-dwarf prior art (`M4`: `Kapteyn` stellar activity; `BD+20 2457` dynamically unstable `12.5/21.4 M_J` brown dwarfs).

## Inferred

Gaia DR4's `-0.059 mas` negative `tentative_parallax_bias` systematically inflates distances and tangential velocities for distant (`plx < 0.35 mas`) planet-host candidates, turning nearly one in six raw kinematic-halo identifications into disk false positives if left uncorrected. After bias correction and chemodynamical vetting, confirmed exoplanets around undisputed accreted-halo stars remain absent at `< 0.097%` (`95% CL`), consistent with the steep planet-metallicity correlation suppressing giant and compact transit systems below `[Fe/H] ~ -0.8`.

## Confidence

- **Prior-art reconciliation:** Previously audited halo leads (`TOI-5729.01`, `TOI-4345.01`, `TOI-2723.01`, `TOI-6845.01`, `TOI-5684.01`, `TOI-2980.01`, `TOI-6342.01`, `TOI-6235.01`, `TOI-5962.01`, `TOI-324.01`, `TOI-7019 b`, plus `TOI-2680.01` from `gaia-dr4-galah-accreted-halo-substellar-benchmark` and `gaia-dr4-tess-extragalactic-halo-planet-cliff`) are explicitly cited and separated from the four uncited SB1 refutations. Four of the 9 all-6D parallax-bias FPs (`TOI-2652.01`, `TOI-2979.01`, `TOI-4261.01`, `TOI-3428.01`) also fail `plx_SNR >= 5` and `RUWE < 1.4`; restricting to clean-6D stars leaves a transparent `5/42 = 11.90%` (`95% CI [3.98%, 25.63%]`) parallax-bias FP rate.
- **Sensitivity to `BD+20 2457`:** Counting `BD+20 2457` (`k = 1 / 3,478`) despite its unstable brown-dwarf masses would give `0.029%` (`95% CI [0.0007%, 0.160%]`).

## Open questions

- High-resolution optical/NIR spectroscopy (`[Al/Fe]`, `[Mg/Mn]`) and multi-transit follow-up of `TOI-5729.01` (`81 pc` M0 subdwarf, `L_z = +417`, `RUWE = 1.000`, `52/54` constant RVS epochs) are needed to resolve its GSE-versus-Splash chemistry and confirm its low-SNR duo transit.

## Reproduce

```bash
python3 -I findings/code/gaia-dr4-parallax-bias-accreted-halo-planet-null/reproduce.py
```

## Corrections

Initial submission (2026-12-29).
