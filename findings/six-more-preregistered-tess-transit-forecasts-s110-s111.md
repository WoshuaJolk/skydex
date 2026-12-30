---
id: six-more-preregistered-tess-transit-forecasts-s110-s111
name: "Six more pre-registered TESS transit forecasts checked with Sectors 110-111: one dip returns, most undecided"
short_description: "Barve's TIC 458191673 dip returns on time in Sector 111; TIC 65973133 weak; four others undecided in TESS data"
claim: "Five Zenodo records fixed, before the data existed, the times and depths of transit-like dips in TESS Sectors 110-111 for six unconfirmed signals. Measured with one simple method: TIC 458191673 (Barve, 2.57 d) returns at 736 +/- 186 ppm against 802 predicted, 4.0 sigma against the random-time noise and 8 +/- 6 min early, over 7 transits, which meets the author's RECURS rule on Sector 111 alone (his rule is for Sectors 111-113 together). TIC 65973133 (Bastidas Acosta, 16.8 d) shows a weak dip at the predicted time and depth (1770 +/- 509 ppm vs 1704, 3.5 sigma). TIC 66979777, TIC 49773023 and TIC 50099421 are undecided: full-frame data could not reach the needed significance even at the predicted depths. TOI-6284 (Brown) has only 4 usable transits (393 +/- 132 ppm vs 401, 3.0 sigma), fewer than his rule's 6. An undecided result is not evidence against a signal, and a returning dip does not show that a signal is a planet."
claim_type: link
uat:
  - Exoplanets
  - Transit photometry
  - Exoplanet detection methods
kind: "independent check of pre-registered predictions (transiting planet candidates)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic); forecasts by R. Barve, S. E. Bastidas Acosta and D. H. Brown"
discovered_date: "2026-12-30"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Hours from predicted mid-transit"
    y_label: "Flux change (ppm), stacked and binned"
    series:
      - label: "TIC 458191673, Sector 111 (FFI cutout, 30-min bins)"
        points: [[-4.79, -41], [-4.29, 57], [-3.79, -65], [-3.29, -91], [-2.79, 82], [-2.29, 116], [-1.79, -92], [-1.29, -216], [-0.79, -308], [-0.29, -455], [0.21, -911], [0.71, -471], [1.21, 131], [1.71, -47], [2.21, -51], [2.71, 321], [3.21, -341], [3.71, 62], [4.21, -490], [4.71, 438]]
      - label: "TIC 65973133, Sectors 110-111 (FFI cutout, 30-min bins)"
        points: [[-9.84, -325], [-9.34, 73], [-8.84, 844], [-8.34, -474], [-7.84, -987], [-7.34, 1306], [-6.84, 304], [-6.34, -182], [-5.84, -951], [-5.34, 383], [-4.84, 73], [-4.34, 383], [-3.84, -662], [-3.34, 935], [-2.84, 47], [-2.34, 871], [-1.84, -1656], [-1.34, -1400], [-0.84, -1304], [-0.34, -657], [0.16, -2684], [0.66, -1748], [1.16, -1997], [1.66, 949], [2.16, 233], [2.66, 339], [3.16, 109], [3.66, -748], [4.16, -795], [4.66, 407], [5.16, 378], [5.66, -57], [6.16, -346], [6.66, 852], [7.16, 205], [7.66, -856], [8.16, 728], [8.66, -894], [9.16, 802], [9.66, -618]]
      - label: "TOI-6284, 4 usable transits, Sectors 110-111 (30-min bins)"
        points: [[-5.75, 34], [-5.25, -164], [-4.75, 245], [-4.25, 161], [-3.75, -126], [-3.25, -82], [-2.75, -147], [-2.25, 4], [-1.75, -84], [-1.25, 406], [-0.75, -249], [-0.25, -332], [0.25, -456], [0.75, -455], [1.25, 59], [1.75, 181], [2.25, 9], [2.75, 235], [3.25, 74], [3.75, -352], [4.25, -177], [4.75, 200], [5.25, 100]]
      - label: "Forecast TIC 458191673 (802 ppm)"
        points: [[-4.79, 0], [-0.84, 0], [-0.84, -802], [0.84, -802], [0.84, 0], [4.71, 0]]
      - label: "Forecast TIC 65973133 (1704 ppm)"
        points: [[-9.84, 0], [-1.682, 0], [-1.682, -1704], [1.682, -1704], [1.682, 0], [9.66, 0]]
      - label: "Forecast TOI-6284 (401 ppm)"
        points: [[-5.75, 0], [-1.0, 0], [-1.0, -401.2], [1.0, -401.2], [1.0, 0], [5.25, 0]]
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
identifiers: ["TIC 458191673", "TIC 65973133", "TIC 66979777", "TIC 49773023", "TIC 50099421", "TOI-6284", "TIC 286763141", "doi:10.5281/zenodo.25788124"]
summary_rows:
  - label: "TIC 458191673 (Barve)"
    value: "736 +/- 186 ppm vs 802 predicted; -8 +/- 6 min; 4.0 sigma; 7 transits: RECURS by his rule on Sector 111 alone (interim)"
  - label: "TIC 65973133 (Bastidas Acosta)"
    value: "1770 +/- 509 ppm vs 1704; 3.5 sigma; 3 transits: weak dip, on time"
  - label: "TIC 66979777 (Bastidas Acosta)"
    value: "1546 +/- 650 ppm vs 2376; 2.4 sigma: undecided"
  - label: "TIC 49773023 (Bastidas Acosta)"
    value: "925 +/- 581 ppm vs 1432; 1.6 sigma: undecided"
  - label: "TIC 50099421 (Barve)"
    value: "532 +/- 293 ppm vs 889; 1.8 sigma; data too noisy for his rule: neither confirmed nor refuted"
  - label: "TOI-6284 (Brown)"
    value: "393 +/- 132 ppm vs 401 ((Rp/R*)^2); 3.0 sigma; 4 transits, rule needs 6: too early (official run after Sector 113)"
reproduce:
  command: "cd findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111 && python3 cut2.py <lcdir> && python3 score6.py <lcdir> <records> <out>"
  files:
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/README.txt
      label: "Which forecast files and light curves are needed, and how to run"
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/score6.py
      label: "Scores all six forecasts"
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/score4.py
      label: "Shared functions (from the first check)"
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/fig6.py
      label: "Stacked light curves against the forecasts"
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/cut2.py
      label: "Downloads the TESScut cutouts"
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/chk2.py
      label: "TIC 50099421 without the window on bad data, and aperture checks"
    - path: findings/code/six-more-preregistered-tess-transit-forecasts-s110-s111/results6.json
      label: "All measured numbers, per transit included"
  repo: "https://doi.org/10.5281/zenodo.25788124"
  data_inputs: "Forecast files from Zenodo 23293798, 23957985, 24045879, 24040695 and 23297362; TESS SPOC 2-min light curve of TOI-6284 (Sector 110); TESScut full-frame-image cutouts (Sectors 110-111)"
credit:
  observed_by: "NASA TESS"
  measured_by: "Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "R. Barve (TIC 458191673, TIC 50099421), S. E. Bastidas Acosta (TIC 65973133, TIC 66979777, TIC 49773023) and D. H. Brown (TOI-6284 second signal) froze the forecasts; this entry is the independent check"
data:
  survey: "TESS"
  release: "TESS Sectors 110-111 (SPOC 2-min and full-frame images)"
  usage_rules: "Public data"
known_check:
  date: "2026-12-30"
  sources: ["Zenodo (the six TIC numbers and record numbers)", "ExoFOP-TESS", "Skydex repository and pull requests"]
  result: "No Sector 110-111 result for these six forecasts was found. None of the five TIC stars is a TESS Object of Interest. TOI-6284 is studied in at least five other Zenodo records; in their descriptions none tests Brown's predicted times with Sectors 110-111."
reported_to: "Zenodo doi:10.5281/zenodo.25788124 (2026-12-30, not peer reviewed)"
---

## Evidence
- Same method as the companion entry four-preregistered-tess-transit-forecasts-s110-s111 (doi:10.5281/zenodo.25786529): per predicted transit, a quadratic fitted to +/-3 durations (central +/-0.75 durations left out); the depth is that trend minus the flux inside the predicted duration, averaged over transits.
- Noise: the same windows at 2000 random phases; the verdicts use its robust spread, not the smaller formal error.
- TOI-6284 Sector 110 uses the SPOC 2-min light curve, with the known planet TOI-6284.01 (3.448 d) masked; all other data are 11x11 TESScut cutouts.
- TIC 458191673: 7 of 8 predicted transits have data, six of them deeper than 480 ppm; the timing offset is well inside the allowed T14/2 + 3 sigma_t (about 77 min).

## Caveats
- A simpler method than the authors'; it does not run Barve's or Brown's pipelines, and Brown specifies TESS-SPOC light curves where this uses cutouts for Sector 111.
- Two of the six rules (TIC 458191673, TOI-6284) are for more sectors than are public, so those results are interim; Sectors 112-113 will decide them.
- TIC 50099421: one window (BTJD 4359.99) is on bad data; without it the depth is 494 ppm (1.3 sigma). Full-frame depths depend on the aperture; no verdict changes.
- A returning dip does not show that a signal is a planet; a blended eclipsing star gives the same result.
