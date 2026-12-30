---
id: d31-subaru-2008
discoverer: James Mifflin (@JM12344321)
moving: true
name: D31, a candidate moon of Uranus
short_description: Three possible matches in 2010 and 2024 put D31 on a 906-day orbit around Uranus.
claim: A retrograde orbit around Uranus with a period of 905.81 days fits nine D31 positions over six nights at 0.193″
  radial RMS. The link depends on three later matches.
claim_type: link
status: candidate
kind: Uranian satellite candidate
uat:
- Astrometry
- Orbit determination
- Small Solar System bodies
- Uranian satellites
discovered_date: '2026-12-16'
coords:
  ra_deg: 352.16306619074
  dec_deg: -4.23122572502
  epoch_mjd: 54710.44447356599
identifiers:
- D31
viewer: data-plot
summary_rows:
- label: Arc
  value: 2008–2024
- label: Positions
  value: 9 on 6 nights
- label: Period
  value: 905.81 days
- label: Radial RMS
  value: 0.193″
reproduce:
  data_inputs: Subaru o08317, CFHT 10BD94 and Subaru o24280. Use arc.csv for the current fit. The earlier positions.csv
    uses the same 2008 exposures.
  files:
  - path: findings/code/d31-subaru-2008/arc.csv
    label: Nine positions, fit weights and signed residuals in arcseconds
  - path: findings/code/d31-subaru-2008/arc_frames.csv
    label: 305 source frames and stack assignments
  - path: findings/code/d31-subaru-2008/Find_Orb_input_review_only.psv
    label: Nine-position input for orbit fitting
  - path: findings/code/d31-subaru-2008/Find_Orb_settings.json
    label: Find_Orb starting vectors and settings
  - path: findings/code/d31-subaru-2008/Find_Orb_output.json
    label: Native nine-position Find_Orb result
  - path: findings/code/d31-subaru-2008/Find_Orb_runs.csv
    label: Find_Orb solutions by starting state, weighting and rejection
  - path: findings/code/d31-subaru-2008/uorb_solutions.csv
    label: Local uorb fits with and without individual seasons
  - path: findings/code/d31-subaru-2008/omitted_observations.csv
    label: Prediction errors for observations excluded from each fit
  - path: findings/code/d31-subaru-2008/examples_2008_only.csv
    label: Satellite and flyby examples using the new 2008 measurements
  - path: findings/code/d31-subaru-2008/energy_trials.csv
    label: Nine-position bound and escape trials
  - path: findings/code/d31-subaru-2008/CFHT_controls.csv
    label: CFHT target and 410 comparison fields with selected refits
  - path: findings/code/d31-subaru-2008/CFHT_search.csv
    label: CFHT peak and central scores by exposure subset and search radius
  - path: findings/code/d31-subaru-2008/December_mask.csv
    label: December scores before and after masking foreground stars
  - path: findings/code/d31-subaru-2008/other_nights.csv
    label: 41 other nights tested at predicted positions
  - path: findings/code/d31-subaru-2008/README.md
    label: Stack times, orbit initialization, file columns and controls
  - path: findings/code/d31-subaru-2008/verify_arc.py
    label: Check the published arc and control counts with Python 3
  - path: findings/code/d31-subaru-2008/positions.csv
    label: Original 2008 analysis · D31 positions derived from three nightly fits
  - path: findings/code/d31-subaru-2008/covariance.csv
    label: Original 2008 analysis · 12 by 12 covariance matrix, east and north in square arcseconds
  - path: findings/code/d31-subaru-2008/frames.csv
    label: Original 2008 analysis · 196 Subaru exposures, archive links, detectors and model predictions
  - path: findings/code/d31-subaru-2008/nightly.csv
    label: Original 2008 analysis · Nightly motion and artificial-source checks
  - path: findings/code/d31-subaru-2008/stacks.csv
    label: Original 2008 analysis · Motion and reversed-motion contrasts
  - path: findings/code/d31-subaru-2008/splits.csv
    label: Original 2008 analysis · Alternating exposures, both directions and both signs
  - path: findings/code/d31-subaru-2008/held-date.csv
    label: Original 2008 analysis · September 2 test using September 1 and 29
  - path: findings/code/d31-subaru-2008/orbits.csv
    label: Original 2008 analysis · Five example trajectories using the 2008 data alone
  - path: findings/code/d31-subaru-2008/residuals.csv
    label: Original 2008 analysis · Signed offsets per trajectory and position
  - path: findings/code/d31-subaru-2008/moons.csv
    label: Original 2008 analysis · Comparison with 29 nominal satellite paths
  - path: findings/code/d31-subaru-2008/maps.csv
    label: Original 2008 analysis · Measured Subaru response grids
  - path: findings/code/d31-subaru-2008/controls.json
    label: Original 2008 analysis · Control results, D101 comparison, weighting and omission tests
  - path: findings/code/d31-subaru-2008/check.py
    label: Original 2008 analysis · Recalculate residuals, separations and split tests
  command: python3 findings/code/d31-subaru-2008/verify_arc.py
credit:
  observed_by: D. Jewitt and R. Stevenson (Subaru, 2008), CFHT QSO Team (PI C. Veillet, 2010), D. Tholen and S. Sheppard
    (Subaru, 2024).
  measured_by: James Mifflin (AI-assisted archival search, astrometry and orbit fitting).
  found_by: James Mifflin (D31 search and linkage).
data:
  survey: Subaru Suprime-Cam, CFHT MegaCam and Subaru Hyper Suprime-Cam
  release: Archival exposures from 2008, 2010 and 2024
  usage_rules: Based on Subaru Telescope observations retrieved from STARS, operated by Subaru and ADC at NAOJ. The
    CADC Suprime-Cam Legacy Archive processed the data in cooperation with Subaru and ADC/NAOJ (Gwyn 2020). The CFHT
    data were obtained through CADC. The 2024 Subaru data come from program o24280. Only derived measurements and
    observation identifiers are included in this update.
known_check:
  date: '2026-12-20'
  sources:
  - Skydex
  - 29 archived satellite ephemerides
  - Nominal distant-object orbit screen
  - MPC isolated tracklets in the local comparison
  result: D31 is distinct from D101. The September 2008 motion did not match the 29 satellite paths or the main screen
    of 9,537 distant-object orbits. The nearest of 600 isolated-tracklet positions was about 285 arcsec away.
reported_to: I asked the Minor Planet Center about D31 in the earlier u24108b comparison. D101 is the match to u24108b.
images:
  cutouts:
  - src: findings/assets/d31-subaru-2008/preview-stamp.webp
    label: D31 in the Subaru images of 1 September 2008
    crosshair: false
  figure: findings/assets/d31-subaru-2008/two-tracks.webp
  figure_caption: Subaru · D101 above, D31 below · September 1, 2 and 29 UT
viewer_data:
  plot:
    made_from: {"file": "findings/code/d31-subaru-2008/arc.csv", "x": "FO_OC_east_arcsec", "y": ["FO_OC_north_arcsec"], "by": "season"}
    mode: "scatter"
    x_label: "East residual (arcsec)"
    y_label: "North residual (arcsec)"
    series:
      - label: "2008 Subaru"
        style: points
        points:
          [[-0.258, -0.012], [-0.0539, -0.0654], [-0.214, -0.028], [-0.109, -0.115], [0.182, 0.087], [0.282, -0.05]]
      - label: "2010 CFHT"
        style: points
        points:
          [[0.172, 0.048]]
      - label: "2024 Subaru"
        style: points
        points:
          [[-0.046, 0.116], [-0.005, -0.139]]
---

## Plain-language summary

D31 may be a moon of Uranus. I found three possible matches in later images that put it on a 905.81-day orbit, moving in the opposite direction to the planet’s regular moons.

## Introduction

D31 and [D101](https://skydex.org/uranus-subaru-2008-2024) appear on different detectors in the same Subaru images. D101 is u24108b. For D31, the September 2008 measurements alone fit a flyby and a satellite orbit equally well.

## Methods

I split each 2008 night into early and late exposures and measured D31’s position and motion separately in each half. I combined the six positions with two December 2024 Subaru matches and used that orbit to search 60 CFHT images from September 2010.

The strongest CFHT peak lay 1.63″ from the prediction among 1,863 trial positions. Both halves of the night showed it. Of 410 comparison searches, one matched its strength, agreement between halves and orbit fit after shifting the comparison into the search area.

## Results

| Dates (UT) | Camera | Exposures | Positions |
| --- | --- | ---: | ---: |
| 2008 Sep 1, 2, 29 | Subaru Suprime-Cam | 196 | 6 |
| 2010 Sep 8 | CFHT MegaCam | 60 | 1 |
| 2024 Dec 2, 3 | Subaru Hyper Suprime-Cam | 49 | 2 |

Starting near the fitted orbit, Find_Orb and my local run of Gioele Cerati’s uorb.py both give **0.193″ radial RMS** over 5,937 days. I used 0.20″ per coordinate. The best of nine trials at or above escape speed gave 66.58″ RMS on the same positions.

## Discussion

The key question is whether all three later peaks belong to D31. Keeping either December night predicts the other within 0.28″, but leaving out both gives errors of 5.23″ and 5.45″. None of 41 other nights gave a clear detection at the predicted position.

An observation from another season at the predicted position and rate would test the link. The plot shows observed minus computed offsets for all nine positions.

![D31, Stephano and Trinculo on Subaru CCD 2 in September 2008](findings/assets/d31-subaru-2008/same-ccd.webp)

## Corrections

2026-12-29 — Replaced the three shared nightly fits with six measurements from separate stacks of the same 2008 images. Added the 2010 and 2024 matches, the nine-position orbit and the prediction tests.
