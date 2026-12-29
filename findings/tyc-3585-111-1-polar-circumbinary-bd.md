---
id: tyc-3585-111-1-polar-circumbinary-bd
name: TYC 3585-111-1 c
short_description: Polar 24.4 M_J circumbinary brown dwarf on a 711-day orbit driving
  Kozai-Lidov eccentricity in a 29-day K+M binary
claim: 'TYC 3585-111-1 (Gaia DR4 2181043839564089216, TIC 290089496) at 132.4 pc hosts
  a 24.4 (+/- 1.7) M_J (95% CI: 21.1-27.7 M_J) circumbinary brown dwarf on a closed
  711.3 (+/- 5.5) d, e = 0.13 (+0.08/-0.06) orbit inclined by i_mut = 69.0 (+3.8/-4.2)
  deg (65.1 +/- 3.2 deg for the opposite outer node) to an eccentric (e = 0.681) 29.241
  d K1.5V+M3V inner binary (0.82 + 0.34 Msun). Joint fitting of 84 clean Gaia DR4
  Golden Sample transits (743 CCDs) and 30 single-lined Gaia DR4 epoch radial velocities
  favors the outer companion by 2 Delta ln L = +250.0 (Delta BIC = +216.9, LOTO min
  +243.9, rms = 34.0 uas). The epoch velocities lock the inner binary at 32 sigma
  (K1 = 21.9 km/s) and veto any luminous 0.70 Msun photocenter-diluting outer star
  (K2 = 9.0 km/s, Delta chi2_RV = +651).'
claim_type: new discovery
status: candidate
kind: brown-dwarf-candidate
uat:
- Brown dwarfs
- Astrometry
- Astrometric binary stars
- Spectroscopic binary stars
- Trinary stars
moving: false
discoverer: '@pmcao, Ayan Mitra'
discovered_date: '2026-12-25'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: findings/assets/tyc-3585-111-1-polar-circumbinary-bd/discovery_figure.webp
  figure_caption: 'TYC 3585-111-1 joint 2-orbit fit: (a) outer-orbit along-scan signal
    across 84 Gaia DR4 transits after subtracting the 29.24 d inner binary and 5-parameter
    motion; (b) phase-folded Gaia DR4 epoch RVs on the inner orbit (32 sigma) with
    inset showing outer RV residuals against the ruled-out 0.70 Msun diluter; (c)
    outer period likelihood profile ruling out 365.25 d and 730.5 d; (d) posterior
    mass and mutual inclination.'
coords:
  ra_deg: 307.172749
  dec_deg: 51.202909
  epoch_mjd: 57936.375
identifiers:
- TYC 3585-111-1
- TIC 290089496
- 2MASS J20284141+5112105
- UCAC4 707-074503
- Gaia DR4 2181043839564089216
- Gaia DR3 2181043839564089216
summary_rows:
- label: Outer companion mass
  value: '24.4 ± 1.7 M_J (95% CI: 21.1–27.7 M_J)'
  dim: M1 = 0.82 ± 0.08 Msun propagated; 100% in 13–80 M_J
- label: Outer orbit
  value: P2 = 711.3 ± 5.5 d, e2 = 0.13 (+0.08/−0.06), i2 = 54.1°
  dim: a2 = 1.65 AU; rules out 730.5 d alias by 2ΔlnL = 14.1
- label: Inner binary
  value: P1 = 29.241 d, e1 = 0.681 ± 0.021, M2 = 0.337 Msun
  dim: 32σ Gaia DR4 RV lock (K1 = 21.9 km/s, 0 SB2)
- label: 3D mutual inclination
  value: '69.0° (+3.8°/−4.2°) [opp. Ω2: 65.1° ± 3.2°]'
  dim: Polar Kozai-Lidov regime; t_ZLK / t_GR = 0.0093
- label: Detection & stability
  value: 2ΔlnL = +250.0, ΔBIC = +216.9, LOTO min +243.9
  dim: rms = 34.0 µas; 100% Mardling-Aarseth stable (a2/a1 = 8.45)
- label: Diluter veto
  value: 0.70 Msun K5V diluter ruled out (Δχ²_RV = +651)
  dim: M_G = 6.01, M_K = 4.01 match single K1.5V to <0.06 mag
viewer_data:
  plot:
    mode: phase
    title: 'TYC 3585-111-1: 30 Gaia DR4 RVs on the 29.241 d inner binary'
    x_label: Inner orbital phase
    y_label: Radial velocity − γ − RV_outer (km/s)
    series:
    - label: Gaia DR4 epoch RVs
      type: points
      points:
      - - 0.0397
        - -30.07
        - 2.23
      - - 0.0969
        - -15.98
        - 1.21
      - - 0.148
        - -7.66
        - 1.31
      - - 0.1642
        - -9.5
        - 1.15
      - - 0.1902
        - -3.79
        - 1.04
      - - 0.2821
        - -0.55
        - 1.42
      - - 0.2846
        - -3.07
        - 1.31
      - - 0.2913
        - 1.31
        - 1.15
      - - 0.3534
        - 0.14
        - 1.17
      - - 0.3559
        - 1.17
        - 1.32
      - - 0.4412
        - 4.04
        - 1.12
      - - 0.4499
        - 5.67
        - 1.55
      - - 0.4612
        - 4.44
        - 1.28
      - - 0.4676
        - 5.17
        - 1.09
      - - 0.4701
        - 5.39
        - 1.55
      - - 0.507
        - 3.37
        - 1.38
      - - 0.5468
        - 6.01
        - 1.01
      - - 0.6072
        - 10.65
        - 1.7
      - - 0.6452
        - 8.46
        - 1.19
      - - 0.6878
        - 6.3
        - 1.46
      - - 0.7718
        - 9.27
        - 1.18
      - - 0.8606
        - 9.78
        - 1.71
      - - 0.8632
        - 9.51
        - 1.21
      - - 0.869
        - 10.17
        - 1.45
      - - 0.8808
        - 10.76
        - 1.2
      - - 0.8833
        - 11.74
        - 2.05
      - - 0.9075
        - 7.96
        - 1.9
      - - 0.9101
        - 6.8
        - 1.81
      - - 0.9258
        - 5.27
        - 1.64
      - - 0.9757
        - -9.84
        - 1.47
    - label: Best-fit inner orbit
      type: line
      points:
      - - 0.0
        - -29.18
      - - 0.0167
        - -33.71
      - - 0.0333
        - -30.22
      - - 0.05
        - -25.27
      - - 0.0667
        - -20.97
      - - 0.0833
        - -17.51
      - - 0.1
        - -14.71
      - - 0.1167
        - -12.41
      - - 0.1333
        - -10.48
      - - 0.15
        - -8.84
      - - 0.1667
        - -7.41
      - - 0.1833
        - -6.16
      - - 0.2
        - -5.05
      - - 0.2167
        - -4.05
      - - 0.2333
        - -3.14
      - - 0.25
        - -2.31
      - - 0.2667
        - -1.55
      - - 0.2833
        - -0.85
      - - 0.3
        - -0.19
      - - 0.3167
        - 0.42
      - - 0.3333
        - 0.99
      - - 0.35
        - 1.54
      - - 0.3667
        - 2.05
      - - 0.3833
        - 2.54
      - - 0.4
        - 3.0
      - - 0.4167
        - 3.45
      - - 0.4333
        - 3.87
      - - 0.45
        - 4.28
      - - 0.4667
        - 4.67
      - - 0.4833
        - 5.05
      - - 0.5
        - 5.41
      - - 0.5167
        - 5.77
      - - 0.5333
        - 6.11
      - - 0.55
        - 6.43
      - - 0.5667
        - 6.75
      - - 0.5833
        - 7.06
      - - 0.6
        - 7.36
      - - 0.6167
        - 7.65
      - - 0.6333
        - 7.93
      - - 0.65
        - 8.2
      - - 0.6667
        - 8.46
      - - 0.6833
        - 8.71
      - - 0.7
        - 8.94
      - - 0.7167
        - 9.16
      - - 0.7333
        - 9.37
      - - 0.75
        - 9.56
      - - 0.7667
        - 9.72
      - - 0.7833
        - 9.85
      - - 0.8
        - 9.94
      - - 0.8167
        - 9.99
      - - 0.8333
        - 9.96
      - - 0.85
        - 9.85
      - - 0.8667
        - 9.6
      - - 0.8833
        - 9.15
      - - 0.9
        - 8.4
      - - 0.9167
        - 7.17
      - - 0.9333
        - 5.09
      - - 0.95
        - 1.5
      - - 0.9667
        - -4.94
      - - 0.9833
        - -16.02
      - - 1.0
        - -29.18
reproduce:
  files:
  - findings/code/tyc-3585-111-1-polar-circumbinary-bd/verify.py
  - findings/code/tyc-3585-111-1-polar-circumbinary-bd/mcmc_summary.json
reported_to: "Zenodo https://doi.org/10.5281/zenodo.25638336; Valency Hub 1.0.0 https://hub.valency.io/works/W_jchn9axr & https://hub.valency.io/works/W_qkyuqsjy"
---

## Summary

`TYC 3585-111-1` (`Gaia DR4 2181043839564089216`, `G = 11.621`, `BP - RP = 1.140`, `d = 132.4 pc`) is a K1.5V star (`Teff = 4954 +/- 125 K`, `M1 = 0.82 +/- 0.08 Msun` from TIC v8.2 and Gaia DR4) listed in `gaiadr4.nss_multiple_orbits` (`OrbitalAlternativeMultiple`, `flags = 0`, `significance = 26.1`). A joint fit to all 84 clean Gaia DR4 Golden Sample astrometric transits (743 CCDs, spanning 5.17 yr) and 30 clean single-lined Gaia DR4 epoch radial velocities confirms a stable, polar, `24.4 +/- 1.7 M_J` circumbinary brown dwarf actively driving von Zeipel-Lidov-Kozai (ZLK) oscillations in an eccentric `29.24 d` inner binary.

## Joint Epoch Astrometry and Radial Velocity Fit

Fitting both Keplerian orbits simultaneously (48-walker Goodman-Weare MCMC, 91,200 post-burn draws, acceptance 0.295) yields closed, high-precision parameters for both tiers:

- **Inner binary:** `P1 = 29.2410 +/- 0.0046 d`, `e1 = 0.681 +/- 0.021`, `i1 = 48.2 +/- 1.7 deg`, `M2 = 0.337 +/- 0.025 Msun` (M3V), `a1 = 0.195 +/- 0.006 AU`, locked independently by the 30 Gaia RVs at `32 sigma` (`K1 = 21.9 km/s`, `Delta chi2_RV = +1020`, zero SB2 flags).
- **Outer brown dwarf:** `P2 = 711.3 +/- 5.5 d` (`95% CI: 700.4-722.3 d`), `e2 = 0.134 (+0.079/-0.065)`, `i2 = 54.1 +/- 3.0 deg`, `a2 = 1.648 +/- 0.049 AU`, and `M3 = 24.4 +/- 1.7 M_J` (`95% CI: 21.1-27.7 M_J`, propagating `M1` uncertainty; `100%` within `13-80 M_J`).
- **3D architecture and dynamics:** The inner ascending node is broken by RVs (`2 Delta ln L = +117.9`). The outer node prefers `i_mut = 69.0 (+3.8/-4.2) deg` over the opposite outer node (`i_mut = 65.1 +/- 3.2 deg`) by `2 Delta ln L = +6.1`. Both branches place the outer brown dwarf solidly in the polar Kozai-Lidov regime, with `t_ZLK = 2,278 yr` versus `t_GR = 244,167 yr` (`t_ZLK / t_GR = 0.0093 +/- 0.0012`) and `100%` Mardling-Aarseth stability (`a2/a1 = 8.45` versus critical `4.24`).

## Adversarial Checks and Caveats

- **Significance and chromaticity:** Adding the outer orbit improves the joint fit by `2 Delta ln L = +250.0` (`Delta BIC = +216.9`), unchanged without `colour_factor_al` (`+250.2`, `M3 = 24.4 M_J`). Leave-one-transit-out jackknife across all 84 transits gives minimum `2 Delta ln L = +243.9`. Astrometric residuals reach `34.0 uas` and adjacent-CCD correlation drops from `0.868` (5-parameter) to `0.015`. Including the 3 `outlier_status = 8` RVs leaves `P2 = 710.9 d` and `M3 = 24.4 M_J` unchanged.
- **Anti-alias check:** The joint profile rules out the `365.25 d` annual alias and rejects the `730.5 d` two-year mark by `2 Delta ln L = -14.1` (`P(P2 < 725 d) = 99.1%`). Our joint fit refines the DR4 catalog outer orbit (`698.5 d`, `e = 0.30`) to `711.3 d`, `e = 0.13` (`2 Delta ln L = +6.7` improvement).
- **Photocenter dilution veto:** Any `0.08-0.50 Msun` M dwarf at `711 d` produces `a0 = 0.8-2.3 mas` (3-9x too large). A luminous `0.70 Msun` K5V star (`l_G = 0.55`) that cancels `a0` down to `0.26 mas` predicts `K2 = 9.0 km/s` and `Delta M_G = -0.48 mag`, ruled out by Gaia RVs (`K2 = -0.47 +/- 0.39 km/s`, `Delta chi2_RV = +651`) and by the single-star CMD (`M_G = 6.01`, `M_K = 4.01`, `J - K = 0.54`).
- **Environment and novelty:** The nearest Gaia neighbor (`3.29 arcsec`, `G = 17.99`, `plx = 0.58 mas`) is a faint background star (`Delta G = 6.37`). `ipd_frac_multi_peak = 0`, `blended_transits = 0`, and `phot_g_scanangle_sig24 = 1.49`. Searches of SkyDex and OpenAlex across all six catalog identifiers return zero prior claims; VSX lists only low-amplitude rotational modulation (`ROT`, `0.03 mag`).
- **Extended kinematic, CCD, and N-body verification:** A continuous free-light MCMC (`l_out >= 0`, `l_in = 0.015`, zero CMD prior) yields `P(M3 < 80 M_J) = 100%`, `M3 < 51.0 M_J` (95%), and `l_out < 2.1%` (95%). Direct fitting of all 699 `NssEpochFlags` CCDs gives `Delta chi2 = +2,557.7` (`red_chi2 = 0.95`, `rms = 82.3 uas/CCD`). The omitted `-61.86 +/- 1.81 km/s` (`outlier_status = 8`) RV lands at inner phase `0.0129`, matching our blind periastron prediction (`-60.69 km/s`) to `-0.65 sigma`. `REBOUND` v5.2.5 direct 3-body integrations across 11 draws (up to 10 kyr) confirm 11/11 stability (`|da1/a1| <= 3.3e-4`) with active ZLK cycles (`e1 = 0.58-0.79`, `i_mut = 31-91 deg`). Gaia DR4 `ApXp`/`ApRvs` corroborate `M1 = 0.799-0.843 Msun` (`A_G = 0.175`, dereddened `M_G0 = 5.84`), and ExoFOP-TESS, LAMOST, APOGEE, GALAH, RAVE, and 60 arcsec PS1/DSS2/2MASS cutouts show zero blends or prior spectra.

## Published Papers (Valency Hub)
TYC 3585-111-1 c is featured in two published Valency Hub `1.0.0` papers (both 0 weaknesses / 3 strengths, Mitra & Cao): (1) [*Coplanar and Strongly Misaligned Circumbinary Brown Dwarfs Resolved in Three Dimensions with Gaia DR4 Epoch Astrometry and Radial Velocities*](https://hub.valency.io/works/W_qkyuqsjy) ([Zenodo 25660388](https://doi.org/10.5281/zenodo.25660388)), and (2) [*Direct 3D Evidence for von Zeipel–Lidov–Kozai Excitation, Kozai–Tidal Friction, and Dark-Remnant Triples Across 929 Gaia DR4 Hierarchical Systems*](https://hub.valency.io/works/W_jchn9axr) ([Zenodo 25660628](https://doi.org/10.5281/zenodo.25660628)).
