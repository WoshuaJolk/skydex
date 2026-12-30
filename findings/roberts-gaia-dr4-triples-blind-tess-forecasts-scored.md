---
id: roberts-gaia-dr4-triples-blind-tess-forecasts-scored
name: "Blind TESS forecasts for 81 Gaia DR4 triple-star candidates mostly pass"
short_description: "Roberts' blind TESS Sector 110-111 eclipse-timing forecasts: 83% within 2 sigma, beat a constant period in 97 of 119"
claim: "A. Roberts (doi:10.5281/zenodo.25456074, v3, 21 December 2026) predicted eclipse-timing offsets in TESS Sectors 110 and 111 for 81 eclipsing binaries from third-star orbits measured by Gaia DR4, before those sectors were released. Scoring 119 sector forecasts for 77 systems with the released full-frame images: 83% of measured offsets lie within 2 sigma and 93% within 3 sigma, and the forecast is closer than a constant-period ephemeris in 97 of 119. For the 34 forecasts with a predicted signal of at least 5 sigma it is closer in 31, with r = 0.97 and slope 1.03 between measured and predicted offsets. This supports the light-travel-time reading of the catalogue as a whole, not of any single system."
claim_type: link
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Astrometric binary stars
kind: "independent test of published blind forecasts (hierarchical triple stars, eclipse timing)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic); forecasts by A. Roberts"
discovered_date: "2026-12-28"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Predicted light-time offset (s, Roberts)"
    y_label: "Measured offset in TESS Sector 110 or 111 (s)"
    series:
      - label: "Predicted signal at least 5 sigma (34)"
        points: [[-356, -339], [-756, -802], [-132, -191], [-209, -253], [-215, -206], [-172, -192], [-207, -247], [144, 65], [-34, 41], [159, 118], [198, 118], [145, 64], [76, 83], [326, 418], [316, 369], [-36, 91], [91, 61], [546, 547], [500, 475], [214, 250], [649, 602], [449, 438], [445, 378], [104, 158], [-349, -174], [-336, -192], [342, 588], [327, 484], [236, 254], [202, 172], [448, 322], [432, 377], [-485, -678], [-501, -648]]
      - label: "Predicted signal below 5 sigma (85)"
        points: [[-76, -168], [-72, -93], [96, -102], [118, -47], [77, 158], [16, 144], [37, -464], [61, 34], [81, 33], [644, 1695], [720, 1686], [63, -216], [25, -102], [12, 17], [-361, -184], [-57, -68], [202, 956], [-48, -75], [-171, 60], [-118, -66], [210, 234], [288, 178], [-208, 14], [-89, -104], [-1133, -1014], [-88, -120], [-22, 14], [40, 141], [53, 123], [-61, -117], [-41, -116], [212, 277], [-77, 16], [-75, -43], [300, 267], [-196, -477], [-188, -508], [238, 55], [191, 79], [134, 86], [145, 127], [48, 187], [5, 12], [124, 98], [-186, -142], [-168, -48], [-224, -437], [-229, -493], [-163, 2], [-218, -33], [-418, -750], [-397, -795], [195, 126], [62, 171], [-17, -57], [5, -37], [76, 141], [-29, -53], [-76, -121], [-248, 1671], [-298, 1388], [178, 343], [175, 343], [171, 346], [1233, 1209], [1107, 1109], [-25, -56], [60, 114], [74, 230], [100, 129], [20, 90], [174, 190], [45, 64], [-129, -106], [-112, -215], [173, -102], [199, -130], [-35, 12], [19, -22], [-49, -33], [81, -438], [109, -361], [-16, -30], [38, -1], [-262, -69]]
      - label: "Measured = predicted"
        points: [[-1133, -1133], [1695, 1695]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords: null
identifiers: ["doi:10.5281/zenodo.25456074", "doi:10.5281/zenodo.25784158"]
summary_rows:
  - label: "Scored"
    value: "119 sector forecasts for 77 of 81 systems (TESS Sectors 110 and 111)"
  - label: "Within 2 / 3 sigma"
    value: "83% / 93% (signal at least 5 sigma: 82% / 94%)"
  - label: "Forecast closer than a constant period"
    value: "97 of 119 (signal at least 5 sigma: 31 of 34)"
  - label: "Typical miss"
    value: "69 s with the forecast, 248 s with a constant period (strongest: 54 s and 232 s)"
  - label: "Measured vs predicted"
    value: "r = 0.97, slope 1.03 for the 34 strongest forecasts"
  - label: "Misses of 3 sigma or more"
    value: "TIC 1344089 (right sign, about 1.5 times larger), 53296034, 155891372, 424236800, 363323591"
reproduce:
  command: "cd findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored && python3 fetch.py <inputs> <data> && python3 score.py <inputs> <data> out && python3 calib.py && python3 summary.py"
  files:
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/README.txt
      label: "What each file is and which inputs from doi:10.5281/zenodo.25456074 are needed"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/fetch.py
      label: "Downloads the manifest light curves (SHA-256 checked) and TESScut cutouts for Sectors 110-111"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/score.py
      label: "Times the eclipses, rebuilds the ephemeris and scores each forecast"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/calib.py
      label: "Same-sector check of cutout versus pipeline timing (15 systems)"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/summary.py
      label: "Pass rates and the comparison with a constant period"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/fig.py
      label: "Makes the figure in the note"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/scores_final.csv
      label: "One row per sector forecast"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/fits.csv
      label: "One row per system: past fit and free-amplitude check"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/calibration_same_sector.csv
      label: "Cutout versus pipeline timings"
    - path: findings/code/roberts-gaia-dr4-triples-blind-tess-forecasts-scored/summary.json
      label: "Summary table"
  repo: "https://doi.org/10.5281/zenodo.25784158"
  data_inputs: "Forecasts, light-curve manifest and Gaia DR4 elements from doi:10.5281/zenodo.25456074 (v3 data files, v2 archive); TESS light curves (MAST: QLP, TESS-SPOC, SPOC); TESS full-frame-image cutouts (MAST TESScut)"
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Gaia DPAC (outer orbits); forecasts by A. Roberts; eclipse times and scoring by Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "A. Roberts made the catalogue and the blind forecasts; this entry is the independent score"
data:
  survey: "TESS; Gaia"
  release: "TESS Sectors 110-111 full-frame images; Gaia DR4"
  usage_rules: "Public data"
known_check:
  date: "2026-12-30"
  sources: ["Zenodo record 25456074, versions 3-6", "Skydex repository and pull requests"]
  result: "Roberts' versions 4-6 (to 26 December) do not report a score of the Sector 110-111 forecasts. No other score was found on Skydex or Zenodo."
reported_to: "Zenodo doi:10.5281/zenodo.25784158 (2026-12-30, not peer reviewed)"
---

## Evidence
- The forecast is A times the light-time shape from the Gaia DR4 outer orbit, measured from a linear ephemeris that is not published. We rebuilt that ephemeris from his 516 past light curves (all matching his checksums) with his template-shift timing method. Refitting A freely gives back his amplitudes (median ratio 1.00, 16-84%: 0.98-1.04, same sign in all 77).
- Sectors 110-111 were timed from TESScut cutouts. One past sector timed both from cutouts and from the pipeline light curves, in 15 systems, agrees to a median of 0.0 s with 30 s scatter; that 30 s is added to every error.
- Across all forecasts the median of measured minus predicted is -14 s, so there is no overall bias.
- Four systems (TIC 147095516, 147186543, 303109640, 306256367) had too few usable timings and are not counted either way.

## Caveats
- A catalogue-level result: it does not confirm any single system, and other causes that follow the same curve are not ruled out.
- It uses Roberts' own past light curves and timing method, so it checks his forecasts, not his photometry.
- The 30 s cutout-versus-pipeline term comes from 15 systems; if it varies more between stars, some misses are overstated.
- Roberts may score these forecasts himself in a later version. Sectors 112-121 will test the rest of the same file.
