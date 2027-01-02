---
id: tic-328034754-disappearing-eclipses
name: TIC 328034754
short_description: Detached eclipsing binary and candidate triple whose eclipses are predicted to fade out in 2027
claim: TIC 328034754 is a rapidly precessing detached eclipsing binary and candidate compact hierarchical triple; the ATLAS-constrained
  fit predicts that its current eclipses fall below about 2% depth in 2027.2–2027.6.
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Multiple stars
- Light curves
moving: false
discoverer: Sean League (@nadventr2), Bill Yeung
discovered_date: '2026-11-10'
viewer: data-plot
images:
  cutout: null
  cutout_label: Public survey cutout centered on TIC 328034754
  fov_arcsec: 120
  survey: auto
  blink_surveys:
  - dss2
  - ps1
coords:
  ra_deg: 331.381375
  dec_deg: 55.568
  epoch_mjd: null
identifiers:
- TIC 328034754
- Gaia DR3 2197919242798692736
- Gaia DR4 2197919242798692736
- 2MASS J22053152+5534047
summary_rows:
- label: Predicted eclipse fading
  value: 2027.2–2027.6
  dim: Below about 2% depth; provisional model-dependent range
- label: Predicted complete cessation
  value: 2027.4–2027.8
  dim: Folded inclination below 81.0 degrees
- label: Mean orbital period
  value: 9.710924 d
  dim: 'Family A: 9.710199 d; Family B: 9.711649 d'
- label: Nodal precession period
  value: 9.9–10.3 yr
  dim: ATLAS-constrained refit; best fit 9.94 yr
- label: Next predicted eclipse window
  value: around 2032.0
- label: Authors
  value: Sean League and Bill Yeung
reproduce:
  command: null
  files:
  - path: findings/code/tic-328034754-disappearing-eclipses/paper_part1_pages1-10.pdf
    label: 'Full manuscript, part 1 of 2: pages 1–10'
  - path: findings/code/tic-328034754-disappearing-eclipses/paper_part2_pages11-23.pdf
    label: 'Full manuscript, part 2 of 2: pages 11–23'
  - path: findings/code/tic-328034754-disappearing-eclipses/manuscript/tic328034754_paper.tex
    label: Manuscript LaTeX source (corresponding author contact only)
  - path: findings/code/tic-328034754-disappearing-eclipses/manuscript/tic328034754_paper.bib
    label: Manuscript bibliography
  - path: findings/code/tic-328034754-disappearing-eclipses/manuscript/tic328034754_paper.bbl
    label: Compiled manuscript bibliography
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/precession_model_fits.csv
    label: 'Table: precession model fits'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/predicted_eclipse_turnoff_2027.csv
    label: 'Table: predicted eclipse turnoff 2027'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/predicted_eclipses_2027.csv
    label: 'Table: predicted eclipses 2027'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/table_1_atlas.csv
    label: 'Table: table 1 atlas'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/table_2_daschplates.csv
    label: 'Table: table 2 daschplates'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/table_3_measured.csv
    label: 'Table: table 3 measured'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/table_4_timings.csv
    label: 'Table: table 4 timings'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/table_5_benchmarks.csv
    label: 'Table: table 5 benchmarks'
  - path: findings/code/tic-328034754-disappearing-eclipses/tables/README.md
    label: Table captions and notes
  - path: findings/code/tic-328034754-disappearing-eclipses/data/timing/tess_eclipse_times_two_methods.csv
    label: timing/tess_eclipse_times_two_methods.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/timing/README_tess_eclipse_times.txt
    label: timing/README_tess_eclipse_times.txt
  - path: findings/code/tic-328034754-disappearing-eclipses/data/timing/wise_event_timing_fits.csv
    label: timing/wise_event_timing_fits.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/derived_parameters.json
    label: derived_parameters.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/atlas_refit/fit_variants_revised.json
    label: model/atlas_refit/fit_variants_revised.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/params_table.json
    label: model/params_table.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/ztf_fit.json
    label: model/ztf_fit.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/s1617_limits.json
    label: model/s1617_limits.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/third_body_constraints.json
    label: model/third_body_constraints.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/mist_isochrone_fit.json
    label: model/mist_isochrone_fit.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/model/gaia_dr4_astrometry.json
    label: model/gaia_dr4_astrometry.json
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/atlas_depth_tables.csv
    label: lightcurves/atlas_depth_tables.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/asassn_v3_season_eclipse_depths.csv
    label: lightcurves/asassn_v3_season_eclipse_depths.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/asassn_v3_season_eclipse_depths_quality0.csv
    label: lightcurves/asassn_v3_season_eclipse_depths_quality0.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/gaia_dr4_epochphot_annotated.csv
    label: lightcurves/gaia_dr4_epochphot_annotated.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/dasch_mc17737_aperture_photometry.csv
    label: lightcurves/dasch_mc17737_aperture_photometry.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/spectra/gaia_dr4_target_epoch_rv.csv
    label: spectra/gaia_dr4_target_epoch_rv.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/wise_neowise_analysis.csv
    label: lightcurves/wise_neowise_analysis.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/asassn_v3_tic328034754.csv
    label: lightcurves/asassn_v3_tic328034754.csv
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/ztf_part1.csv
    label: lightcurves/ztf.csv, part 1 of 2
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/ztf_part2.csv
    label: lightcurves/ztf.csv, part 2 of 2
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/atlas_clean_primary_part1.csv
    label: lightcurves/atlas_clean_primary.csv, part 1 of 2
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/atlas_clean_primary_part2.csv
    label: lightcurves/atlas_clean_primary.csv, part 2 of 2
  - path: findings/code/tic-328034754-disappearing-eclipses/atlas_annual_depths.csv
    label: ATLAS combined annual eclipse depths from manuscript Table 1
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/dasch_apass_target_part1.csv
    label: Harvard DASCH DR7 APASS-calibrated photometry, part 1 of 2
  - path: findings/code/tic-328034754-disappearing-eclipses/data/lightcurves/dasch_apass_target_part2.csv
    label: Harvard DASCH DR7 APASS-calibrated photometry, part 2 of 2
  repo: null
  data_inputs: 'Public archives: TESS full-frame images via MAST TESScut (sectors 16, 17, 56, 57, 76, 83, 84); ZTF via IRSA;
    ATLAS forced photometry; ASAS-SN Sky Patrol V3 star 37451385; WISE/NEOWISE via IRSA; Gaia DR3/DR4 source 2197919242798692736;
    Harvard DASCH DR7. Bulk TESS photometry and some full light curves are not attached because of Skydex file-size limits.'
credit:
  observed_by: Public TESS, ZTF, ATLAS, ASAS-SN, WISE/NEOWISE, Gaia, DASCH, and VLASS observations
  measured_by: Sean League and Bill Yeung (manuscript authors)
  found_by: Sean League (TESS detection; earliest research note dated 2026-11-10)
data:
  survey: TESS, ZTF, ATLAS, ASAS-SN, WISE/NEOWISE, Gaia, DASCH, VLASS
  release: Archival observations from 1887 to 2026, including Gaia DR4 and DASCH DR7
  usage_rules: Public archival data; credit the surveys as listed in the manuscript acknowledgments.
known_check:
  date: '2027-01-02'
  sources:
  - 'Skydex GitHub code search and pull request search: no matches for TIC 328034754 or Gaia 2197919242798692736'
  - 'SIMBAD: Skydex checker found the brighter neighboring star TYC 3973-963-1 (TIC 328034764), 14.2 arcsec away, classified
    as a star'
  - 'ExoFOP-TESS: TIC 328034754 is cataloged; no TOIs or CTOIs'
  - 'arXiv and Zenodo: no records matching TIC 328034754 or 2197919242798692736; Skydex OpenAlex/arXiv check also found no
    indexed works'
  - 'ALeRCE: ZTF18abcxmsh (stellar, 3 detections) and ZTF19acelhcu (transient/variable, 31 detections) at 0.3 arcsec; ZTF25aabwzjz
    (transient/variable, 1 detection) at 2.5 arcsec'
  - 'NED: WISEA J220531.50+553404.6 at 0.3 arcsec, listed as extragalactic'
  - 'NASA Exoplanet Archive: no confirmed exoplanets within 30 arcsec'
  - 'AAVSO VSX and live Gaia queries: unavailable during this check'
  result: No prior Skydex entry or matching indexed publication was found. The field is cataloged and has ZTF variability
    alerts. The manuscript localizes the eclipses to TIC 328034754, distinct from the brighter neighbor TIC 328034764.
reported_to: not yet
viewer_data:
  plot:
    made_from:
      file: findings/code/tic-328034754-disappearing-eclipses/atlas_annual_depths.csv
      x: year
      y:
      - depth_percent
    mode: scatter
    x_label: Year
    y_label: Depth (%)
    highlight_x:
    - 2027.2
    - 2027.6
    series:
    - label: ATLAS combined eclipse depth
      style: points
      points:
      - - 2016
        - 18.5
      - - 2017
        - 0.7
      - - 2018
        - 2.1
      - - 2019
        - -1.2
      - - 2020
        - 0.6
      - - 2021
        - 1.8
      - - 2022
        - 7.5
      - - 2023
        - 22.8
      - - 2024
        - 19.4
      - - 2025
        - 23.2
      - - 2026
        - 10.5
---

## Plain-language summary
Two stars in TIC 328034754 pass in front of each other every 9.7 days, but their eclipses disappeared and then returned, which suggests that a third object is tilting their orbit. Observations in early 2027 can test the prediction that the eclipses will fade out again this year.

## Introduction
This preprint presents a multi-epoch analysis of TIC 328034754 (G = 13.10), a detached eclipsing binary 14.29 arcsec from the brighter star TIC 328034764. The system was detected in TESS data during the survey around V345 Lac; TESS difference-image centroiding and resolved ZTF and WISE/NEOWISE photometry identify TIC 328034754 as the eclipsing host.

## Authors
- Sean League (Independent Researcher, Tustin, CA, USA), ORCID [0009-0003-2868-8943](https://orcid.org/0009-0003-2868-8943)
- Bill Yeung (Independent Researcher)

The discovery date above is the date of Sean League's earliest research note on the blended signal, then recorded under the neighboring star TIC 328034764.

## Abstract
**TIC 328034754: A Rapidly Precessing Detached Eclipsing Binary and Candidate Compact Hierarchical Triple System**

We present a comprehensive multi-epoch photometric, eclipse-timing, and astrometric analysis of TIC 328034754 (Gaia DR3/DR4 2197919242798692736; G=13.10, d=2.07±0.04 kpc), a detached, near-twin A-type eclipsing binary with a mean orbital period of mean P_in = 9.710924 d located 14.29″ from the brighter visual double TIC 328034764 (TYC 3973-963-1). Difference-image centroiding of TESS full-frame images across Sectors 56, 57, 76, 83, and 84, combined with resolved Zwicky Transient Facility (ZTF) and WISE/NEOWISE photometry, uniquely identifies TIC 328034754 as the eclipsing host. Combining archival observations from 1887 to 2026 reveals dramatic, non-monotonic orbital evolution: achromatic mid-infrared eclipses occurred in WISE/NEOWISE in 2010 and 2013, and unblended ATLAS difference-image forced photometry still shows a deep Family A eclipse (21.4%, SNR 34.8) on 2016 August 21. ATLAS then finds the eclipses absent by 2017 July, and they remained absent across 2017–2021 in ATLAS, Gaia DR4 (100 valid G epochs; P_none=0.002), WISE/NEOWISE, TESS Sectors 16–17 (i ≤ 82.3°), ZTF (1,492 flag-zero measurements, with the lone 2021 August 23 dip verified as a vertical bad-column artifact), and ASAS-SN. They reappeared by late 2022 with rapidly varying inclinations (i = 86.20°–89.21°), reached a peak ATLAS window-averaged depth of 23.2% (0.287 mag) in 2025, and had already shallowed to 10.5% (0.120 mag) in 2026. Harvard DASCH DR7 plates (1887–1989) show a stable century-long baseline, and the flagged August 1921 plate MC-17737 is ruled out as an eclipse by matched pixel photometry. Across 26 TESS minima, the two eclipse families require distinct linear ephemerides (P_A = 9.710199 d, P_B = 9.711649 d), reflecting a rapid apsidal/eccentricity-vector drift of Δ(e cos ω) = +0.0188 ± 0.003 in 2.08 yr (∼ 100× faster than classical plus general-relativistic apsidal motion), accompanied by 21.6 min rms eclipse-timing variations and an extreme +85.4 ± 10.1 min excursion at Family B cycle 80. MIST isochrone modeling yields model-dependent inner masses M_1 = 2.31 (+0.10, -0.09) M_☉ and M_2 = 2.24 (+0.12, -0.16) M_☉ (a_in = 31.70 (+0.56, -0.51) R_☉, age 400–560 Myr, Roche-lobe filling ≈ 21%). Because an isolated binary cannot change inclination by >6° on a decadal timescale, we interpret TIC 328034754 as a compact hierarchical triple undergoing quadrupole nodal precession (P_nod ≈ 11–25 yr before ATLAS; an ATLAS-constrained refit gives P_nod ≈ 9.9–10.3 yr and predicts that the current eclipses fade out in 2027.2–2027.6, although the blended ASAS-SN photometry does not show the 2026 decline and the refit does not reproduce the 2010 WISE eclipse) driven by an unseen third body with outer period P_out ≈ 58–140 d (66–134 d baseline; 46–217 d permissive) and mass m_3 ≈ 0.11–1.6 M_☉ (0.5–1.5 M_☉ favored by dynamical eclipse-timing scatter). Eclipse-depth third-light limits (ℓ_3 ≤ 10%) cap a main-sequence tertiary at m_3 ≤ 1.6 M_☉, while Gaia DR4 astrometry (RUWE = 1.044) excludes stellar-mass black holes and yields a tentative, unconfirmed ∼ 2–3σ photocenter wobble at P = 99.5 ± 0.6 d (a_0 = 0.074 ± 0.016 mas). Viable physical natures for the third body include a G/F-type or K/M-type main-sequence star, a massive CO/ONe white dwarf (0.75–1.4 M_☉), or less probably a neutron star. Because no ground-based spectra or usable radial velocities exist (all 42 Gaia DR4 epoch radial velocities are flagged invalid), ground-based medium-resolution radial-velocity monitoring (K_1 ≈ K_2 ≈ 82 km s^-1; outer systemic reflex K_12 ≈ 4–21 sin i_out km s^-1) is essential to confirm whether three bodies are genuinely present and to determine accurate, model-free masses, spectral types, and orbital periods.

## Methods
The analysis combines TESS, ZTF, ATLAS, ASAS-SN, WISE/NEOWISE, Gaia, DASCH, and VLASS observations spanning 1887–2026. Eclipse depths and 26 TESS mid-eclipse times constrain the inclination history and two separate eclipse-family ephemerides. The ATLAS-constrained nodal-precession fit uses 20 measurements: nine inclinations and eleven ATLAS depths.

## Results
The eclipses were absent from 2017 July through 2021 and reappeared by late 2022. The ATLAS window-averaged depth reached 23.2% in 2025 and declined to 10.5% in 2026. The preferred nodal precession period is 9.94 yr, with an adopted range of 9.9–10.3 yr.

## Predicted 2027 turn-off and call for observers
The ATLAS-constrained refit predicts that the current eclipses **fall below about 2% depth (folded inclination below 82°) in 2027.2–2027.6** and **cease completely (folded inclination below 81.0°) in 2027.4–2027.8**. The nominal fit gives 2027.22 and 2027.37, respectively. Without the 2026 ATLAS points, these move to 2027.63 and 2027.80. These ranges describe the spread among model variants, not a formal confidence interval. This prediction is provisional because blended ASAS-SN photometry does not show the 2026 decline and the refit does not reproduce the 2010 WISE eclipse. If the 2026 ATLAS shallowing is not confirmed, the later end of the range is more appropriate. Relaxed variants without the seven 2025 ZTF points allow the eclipses to have vanished as early as 2026. The next eclipse window is predicted to open around 2032.0.

We invite observers to obtain resolved photometry immediately and throughout 2027. A single resolved eclipse light curve, or a clean non-detection over ±3 hours around a predicted minimum, tests the current inclination.

| Eclipse family | Cycle | BJD (TDB) | Predicted mid-eclipse (UTC) |
|---|---:|---:|---|
| A | 163 | 2461408.899 | 2027 January 3, 09:34 |
| B | 163 | 2461413.599 | 2027 January 8, 02:22 |
| A | 164 | 2461418.609 | 2027 January 13, 02:37 |
| B | 164 | 2461423.311 | 2027 January 17, 19:27 |

These linear-ephemeris times carry ±1–2 hours uncertainty from eclipse-timing variations and ephemeris drift. Use small-aperture or PSF photometry to exclude the brighter neighbor TIC 328034764. Timing 10–20 minima to ±2–5 minutes over 3–7 months would resolve the dynamical timing variations. Ground-based medium-resolution radial-velocity monitoring is essential to confirm the candidate third body. The corresponding author, Sean League, can be reached at the contact address on the manuscript.

## Discussion
The authors interpret the changes as nodal precession driven by an unseen third body, which remains unconfirmed. Gaia DR4 astrometry gives only a tentative, unconfirmed photocenter wobble, and no usable radial velocities exist. The decisive checks are resolved photometry through 2027 to determine whether the eclipses disappear as predicted, together with radial-velocity monitoring.

## Manuscript, figures, and data
Complete 23-page manuscript (compressed for Skydex; consecutive parts): [Pages 1–10](https://github.com/dexes-org/skydex/blob/main/findings/code/tic-328034754-disappearing-eclipses/paper_part1_pages1-10.pdf) · [Pages 11–23](https://github.com/dexes-org/skydex/blob/main/findings/code/tic-328034754-disappearing-eclipses/paper_part2_pages11-23.pdf).

The [LaTeX source](https://github.com/dexes-org/skydex/blob/main/findings/code/tic-328034754-disappearing-eclipses/manuscript/tic328034754_paper.tex), all manuscript tables, eclipse timings and O−C residuals, model fits, predictions, and supporting photometry are listed in the attached files and available in [the entry's files](https://github.com/dexes-org/skydex/tree/main/findings/code/tic-328034754-disappearing-eclipses).

Catalog references: [TIC 328034754 on ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=328034754) · [Gaia source in SIMBAD](https://simbad.cds.unistra.fr/simbad/sim-id?Ident=Gaia+DR3+2197919242798692736).

![Figure 1. ATLAS difference-image forced photometry of TIC 328034754, 2015–2026.](assets/tic-328034754-disappearing-eclipses/figure_1.webp)

![Figure 2. Harvard DASCH DR7 photometry of TIC 328034754 (APASS calibration), 1887–1989.](assets/tic-328034754-disappearing-eclipses/figure_2.webp)

![Figure 3. DASCH DR7 plate cutouts centered on TIC 328034754: MC-17737 (1921 August 12) compared with three later mc plates on which DASCH measured the star as normal.](assets/tic-328034754-disappearing-eclipses/figure_3.webp)

![Figure 4. Fifteen-year eclipse activity and folded inclination history of TIC 328034754 from 2010 to 2026.](assets/tic-328034754-disappearing-eclipses/figure_4.webp)

![Figure 5. ATLAS-constrained nodal precession refit for TIC 328034754.](assets/tic-328034754-disappearing-eclipses/figure_5.webp)

![Figure 6. Combined dynamical, photometric, and astrometric constraints on the candidate third body in the (P_out, m_3) plane.](assets/tic-328034754-disappearing-eclipses/figure_6.webp)

![Figure 7. Schematic architecture of the candidate compact hierarchical triple TIC 328034754.](assets/tic-328034754-disappearing-eclipses/figure_7.webp)
