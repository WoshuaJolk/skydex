---
id: gaia-dr4-vari-yso-compact-sb1sb1-triple
name: 'Gaia DR4 76414340143916672: Sole Compact SB1+SB1 Spectroscopic Triple in the 218,341-Star Gaia DR4 VariYso Catalog'
short_description: 'Sole SB1+SB1 spectroscopic triple (P1=10.27 d, P2=158.05 d, P2/P1=15.39) in Gaia DR4 VariYso, verified on 40 RVS epochs.'
claim: 'Cross-matching all 218,341 Gaia DR4 VariYso stars against all 16,441 NssMultipleOrbits solutions yields exactly one double-period spectroscopic triple (SB1SB1): Gaia DR4 76414340143916672 (G = 11.705, d = 480.5 +/- 4.1 pc). Direct evaluation on all 40 valid raw Gaia DR4 RvsEpochParametersSingle velocities confirms both the circularized inner orbit (P1 = 10.26966 +/- 0.00062 d, e1 = 0.0052, K1 = 43.14 km/s) and the ultra-compact eccentric outer orbit (P2 = 158.05 +/- 0.65 d, e2 = 0.2104, K2 = 13.30 km/s, P2/P1 = 15.39) at RMS = 2.102 km/s (chi2/nu = 1.24, versus 6.629 km/s for the inner orbit alone), while 71 raw EpochPhotometry epochs confirm rapid asynchronous rotation at P_rot = 2.4036 d.'
claim_type: discovery
status: published
kind: spectroscopic-triple
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/gaia-dr4-vari-yso-compact-sb1sb1-triple/figure.webp
  figure_caption: 'Direct raw Gaia DR4 verification of Gaia DR4 76414340143916672. Left: 40 RVS1 epochs minus outer orbit phase-folded at P1 = 10.2697 d. Center: residuals minus inner orbit phase-folded at P2 = 158.05 d (RMS drops from 6.63 to 2.10 km/s). Right: 71 Gaia DR4 G-band epochs folded at the asynchronous rotation period P_rot = 2.4036 d.'
coords:
  ra_deg: 35.934415
  dec_deg: 16.157656
identifiers:
- 'Gaia DR4 76414340143916672'
summary_rows:
- label: 'Inner binary orbit'
  value: 'P1 = 10.26966 +/- 0.00062 d, e1 = 0.0052, K1 = 43.14 km/s'
  dim: 'f(m1) = 0.0854 M_sun; circularized'
- label: 'Outer triple orbit'
  value: 'P2 = 158.05 +/- 0.65 d, e2 = 0.2104, K2 = 13.30 km/s'
  dim: 'Period ratio P2/P1 = 15.39; f(m2) = 0.0360 M_sun'
- label: 'Raw DR4 RVS1 verification'
  value: '40/40 valid epochs, RMS = 2.102 km/s (chi2/nu = 1.24)'
  dim: 'vs. 6.629 km/s inner-only; 0 emission-line flags, 0 SB2 flags'
- label: 'Photometric rotation'
  value: 'P_rot = 2.4036 d (LS power = 0.415, 71 G epochs, ptp = 0.052 mag)'
  dim: 'Asynchronous with P1 = 10.27 d (unlike synchronized RS CVn binaries); d = 480.5 +/- 4.1 pc, RUWE = 1.40'
uat:
- Spectroscopic binary stars
- Trinary stars
- Young stellar objects
- Time domain astronomy
---

## Summary

Joining the entire 218,341-source Gaia DR4 `VariYso` young-stellar-object catalog to all 16,441 multi-orbit solutions in `NssMultipleOrbits` produces 66 overlaps (`46` `OrbitalAlternativeAcceleration`, `18` `OrbitalAlternativeJerk`, `1` `OrbitalAlternativeMultiple` [`Gaia DR4 163233981593016064`, `P1 = 39.51 d`, `P2 = 2,517.6 d`], and **exactly one double-period spectroscopic triple (`SB1SB1`)**: **`Gaia DR4 76414340143916672`** at `RA = 35.934415 deg, Dec = +16.157656 deg`, `G = 11.705`, `BP - RP = 1.153`, `plx = 2.081 +/- 0.018 mas`, `d = 480.5 +/- 4.1 pc`, `RUWE = 1.40`).

## Raw Gaia DR4 `RVS1` and `EpochPhotometry` Verification

- **Two-orbit Keplerian velocity verification (`40/40` valid epochs):** Evaluating the published DR4 `SB1SB1` parameters directly on the 40 raw `RvsEpochParametersSingle` velocities (`RV = -58.96` to `+29.57 km/s`, `0` emission-line flags, `0` SB2 flags) yields a joint residual **`RMS = 2.102 km/s` (`chi2/nu = 1.24`)**, compared to **`6.629 km/s`** for the inner `10.27 d` orbit alone — directly confirming the `K2 = 13.30 km/s` outer perturbation.
- **Dynamical compactness (`P2/P1 = 15.39`):** A period ratio of `15.39` with outer eccentricity `e2 = 0.2104` places this system near the compact dynamical-stability frontier for hierarchical triples and makes it a prime benchmark for Kozai-Lidov and tidal-circularization evolution.
- **Asynchronous rapid rotation (`P_rot = 2.4036 d`):** The 71 raw DR4 `EpochPhotometry` measurements exhibit quasi-periodic symmetric modulation (`ptp = 0.052 mag`, `slope_gvs_g_rp = 1.351`) with a sharp Lomb-Scargle period at `2.4036 d` (`LS power = 0.415`), matching the `VariYso` timescale (`2.4030 d`). Because `P_rot = 2.40 d` is strongly asynchronous with `P1 = 10.27 d`, this disfavors a tidally locked evolved RS CVn binary and points to a rapidly rotating magnetically active young / post-T-Tauri star (testable via ground-based Li I 6708 A spectroscopy and mid-IR SED follow-up).

## Reproducibility

All 40 raw Gaia DR4 `RvsEpochParametersSingle` epochs, evaluated inner/outer Keplerian components, and residuals are archived in `findings/code/gaia-dr4-vari-yso-compact-sb1sb1-triple/rvs1_40epochs.csv`.
