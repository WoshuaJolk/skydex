---
id: kic-5111964-second-planet-candidate
name: "KIC 5111964, second planet candidate"
short_description: "A second transit signal (10.10 d, about 2.5 Earth radii) of a faint star in front of the cluster NGC 6819."
claim: "Kepler light curves show a second transit signal of KIC 5111964 (TIC 138970204), every 10.1036 days, which makes it a planet candidate of 2.5 ± 0.2 Earth radii. The star's signal at 4.89 days was already listed by the Kepler Bonus Survey. The calculated chance that the new signal is something else than a planet of this star is about 10.5%, so it stays a candidate."
claim_type: candidate detection
kind: exoplanet
uat:
- Exoplanets
- Mini Neptunes
- Transit photometry
moving: false
discoverer: "Nickolas Oberg (@obergnick)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 295.2123127
  dec_deg: 40.2881483
  epoch_mjd: null
identifiers:
- KIC 5111964
- TIC 138970204
- Gaia DR3 2076489114214811776
- 2MASS J19405094+4017173
summary_rows:
- label: period
  value: "10.10360 ± 0.00008 d"
  dim: "new signal"
- label: mid-transit
  value: "BJD_TDB 2455657.704 ± 0.004"
  dim: "new signal"
- label: depth
  value: "716 ± 52 ppm"
  dim: "average of 101 transits"
- label: radius
  value: "2.47 ± 0.19 Earth radii"
  dim: "Rp/Rs = 0.0257 ± 0.0014"
- label: strength
  value: "about 12 sigma"
  dim: "blind search; 5.1 in the upside-down light curve"
- label: false-positive odds
  value: "about 10.5%"
  dim: "TRICERATOPS, corrected on 1 January 2027 (4.9% before); the second signal is not counted in favour"
- label: star
  value: "G = 16.41, about 5,200 K, 0.88 ± 0.05 solar radii, 1,520 pc"
  dim: "TESS Input Catalog, Gaia DR3; RUWE 1.05"
viewer_data:
  plot:
    mode: phase
    x_label: Hours from mid-transit (P = 10.1036 d)
    y_label: Flux change (ppm)
    y_ref: 0
    series:
    - label: Kepler, 14 quarters, half-hour averages
      points:
      - [-6.00, -208, 121]
      - [-5.50, 109, 124]
      - [-5.00, -253, 120]
      - [-4.50, 6, 122]
      - [-4.00, -138, 121]
      - [-3.50, 88, 121]
      - [-3.00, 229, 123]
      - [-2.50, -29, 122]
      - [-2.00, -271, 121]
      - [-1.50, -349, 121]
      - [-1.00, -463, 122]
      - [-0.50, -815, 122]
      - [0.00, -891, 121]
      - [0.50, -810, 122]
      - [1.00, -570, 123]
      - [1.50, -438, 123]
      - [2.00, 177, 125]
      - [2.50, -125, 123]
      - [3.00, 77, 121]
      - [3.50, 113, 124]
      - [4.00, -26, 123]
      - [4.50, 99, 121]
      - [5.00, -4, 121]
      - [5.50, -347, 119]
      - [6.00, 195, 121]
reproduce:
  command: cd findings/code/kic-5111964-second-planet-candidate && python3 analyze.py
  files:
  - path: findings/code/kic-5111964-second-planet-candidate/analyze.py
    label: Measures the dip and repeats the blind search from the light curves
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q01.csv
    label: IRIS light curve, quarter 1
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q02.csv
    label: IRIS light curve, quarter 2
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q03.csv
    label: IRIS light curve, quarter 3
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q04.csv
    label: IRIS light curve, quarter 4
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q05.csv
    label: IRIS light curve, quarter 5
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q07.csv
    label: IRIS light curve, quarter 7
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q08.csv
    label: IRIS light curve, quarter 8
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q09.csv
    label: IRIS light curve, quarter 9
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q11.csv
    label: IRIS light curve, quarter 11
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q12.csv
    label: IRIS light curve, quarter 12
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q13.csv
    label: IRIS light curve, quarter 13
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q15.csv
    label: IRIS light curve, quarter 15
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q16.csv
    label: IRIS light curve, quarter 16
  - path: findings/code/kic-5111964-second-planet-candidate/light_curve_q17.csv
    label: IRIS light curve, quarter 17
  - path: findings/code/kic-5111964-second-planet-candidate/results.json
    label: Output of analyze.py
  - path: findings/code/kic-5111964-second-planet-candidate/folded_light_curve.csv
    label: Folded light curve shown in the graph
  - path: findings/code/kic-5111964-second-planet-candidate/transits.csv
    label: Every measured transit, one by one
  - path: findings/code/kic-5111964-second-planet-candidate/finalfit.py
    label: Transit fit of both signals
  - path: findings/code/kic-5111964-second-planet-candidate/fit_10.10d.txt
    label: Fitted values, new signal
  - path: findings/code/kic-5111964-second-planet-candidate/fit_4.89d.txt
    label: Fitted values, known signal
  - path: findings/code/kic-5111964-second-planet-candidate/depth_per_quarter.csv
    label: Depth of both signals per quarter
  - path: findings/code/kic-5111964-second-planet-candidate/pix.py
    label: Pixel test
  - path: findings/code/kic-5111964-second-planet-candidate/shift.py
    label: Test of the position offset with other stars
  - path: findings/code/kic-5111964-second-planet-candidate/pixel_test_14_quarters.txt
    label: Result of the pixel test
  - path: findings/code/kic-5111964-second-planet-candidate/kclean.py
    label: Cleaning used by the search and the fit
  - path: findings/code/kic-5111964-second-planet-candidate/fullsearch.py
    label: Search of all 2,488 stars
  - path: findings/code/kic-5111964-second-planet-candidate/fastbox.py
    label: Box search on the graphics card
  - path: findings/code/kic-5111964-second-planet-candidate/vet2.py
    label: Tests on the new signal
  - path: findings/code/kic-5111964-second-planet-candidate/timing.py
    label: Test of the transit times per quarter
  - path: findings/code/kic-5111964-second-planet-candidate/trload.py
    label: Loads TRICERATOPS
  - path: findings/code/kic-5111964-second-planet-candidate/fpp_setup.py
    label: False-positive odds, input
  - path: findings/code/kic-5111964-second-planet-candidate/fpp_run.py
    label: False-positive odds, single run
  - path: findings/code/kic-5111964-second-planet-candidate/fpp_conv.py
    label: False-positive odds, many runs
  - path: findings/code/kic-5111964-second-planet-candidate/fpp_sum.py
    label: False-positive odds, sum
  repo: null
  data_inputs: "IRIS light curves of the Kepler superstamp of NGC 6819 (Colman et al. 2022, MAST), quarters 1-5, 7-9, 11-13 and 15-17; Kepler superstamp pixels; Gaia DR3"
credit:
  observed_by: "NASA Kepler mission"
  measured_by: Nickolas Oberg with an AI-assisted search pipeline (Claude Code); light curves by Colman et al. 2022
  found_by: "Nickolas Oberg (10.10 days); Kepler Bonus Survey by A. Betka (4.89 days, candidate BOI-2076489114214811776-1)"
data:
  survey: "Kepler"
  release: "IRIS light curves and Kepler superstamp pixels at MAST; Gaia DR3"
  usage_rules: Public NASA and ESA archive data
known_check:
  date: "2026-12-29"
  sources:
  - Kepler Bonus Survey, all campaigns, also undecided and rejected signals
  - NASA Exoplanet Archive, Kepler candidates (KOI) and automatic Kepler signals (DR25), by period and time
  - Kepler eclipsing binary catalogue, by period and time
  - TESS candidates (TOI and community lists) and K2 candidates
  - Gaia DR4 lists of planet candidates, transits, eclipsing binaries and orbits
  - AAVSO VSX, and variable star lists of ZTF, ASAS-SN, ATLAS and Gaia DR3
  - SkyDex, all reports and pull requests
  - NASA ADS full text, SIMBAD, arXiv, OpenAlex, Zenodo and GitHub
  - Papers on NGC 6819, among them arXiv 2606.24114, and Hubble programme 17402
  - Web search
  result: "The 4.89-day signal is a candidate of the Kepler Bonus Survey. No report of the 10.10-day signal was found."
reported_to: "not yet"
---

## Plain-language summary
KIC 5111964 is a star slightly smaller and cooler than the Sun, about 5,000 light-years away. It lies in the same field as the star cluster NGC 6819 but is not a member. Another survey had already found a possible planet there with a year of 4.9 days. Kepler's images show a second one, about 2.5 times as wide as Earth, that passes in front of the star every 10.1 days. Both are too close to the star, and so too hot, for life as we know it.

## Introduction
Kepler followed the field of NGC 6819 for four years in one large image, a "superstamp". Most stars in it were never official targets, so NASA's planet search skipped them. We searched the light curves of 2,488 of these stars for repeated dips between 0.8 and 30 days. This star's signal at 4.89 days was already listed by the [Kepler Bonus Survey](https://github.com/adambetka2/Kepler-Bonus-Survey). With that signal taken out, the one at 10.10 days remained.

## Methods
We used the IRIS light curves, made by subtracting images from each other (Colman et al. 2022). Slow changes were removed with a running median of 1.5 days; windows of 0.8 to 3 days give nearly the same depth. The script `analyze.py` repeats the measurement with a different cleaning, a line fitted through the light around each point with both signals left out. The size comes from a transit fit with the density of the star as a constraint. The pixel test compares images in and out of transit in all 14 quarters.

After a first look we repaired two tests in the search, which had counted the dips of a second planet against a signal, and which had ignored short events. We also loosened the limits on equal depths, because they rejected a fifth of our simulated planets; this signal passes the strict limits too. In the pixel test we ignored Kepler's cosmic-ray flag, which is set on nearly every image of this field.

## Results
| Quantity | New signal | Known signal |
|---|---|---|
| Period (d) | 10.10360 ± 0.00008 | 4.88685 ± 0.00002 |
| Mid-transit (BJD_TDB) | 2455657.704 ± 0.004 | 2455664.727 ± 0.002 |
| Radius (Earth) | 2.47 ± 0.19 | 2.81 ± 0.19 |
| Duration (h) | 3.3 ± 0.2 | 2.5 ± 0.1 |
| Light received (Earth = 1) | 64 | 168 |
| Temperature, no light reflected | about 790 K | about 1,000 K |

- **Strength.** Without the known signal, 10.10 days is the strongest of all periods, at 12.1 sigma. The next unrelated period reaches 6.5, and the strongest one in the upside-down light curve 5.1.
- **Steadiness.** Odd and even transits are equally deep (695 ± 74 and 739 ± 75 ppm), and so are the first and second half of the mission (667 ± 77 and 760 ± 72 ppm). Without the five strongest transits 654 ppm is left. Half an orbit later nothing is seen (12 ± 51 ppm brighter).
- **Place.** The missing light lies at this star, at 14 sigma. Every other Gaia star within 30 arcsec fits far worse, including the brighter KIC 5111979 at 22 arcsec.
- **No known culprit.** No Kepler candidate or eclipsing binary shares both the period and the time of the dips.
- **False-positive odds.** TRICERATOPS gives about 10.5% that this is not a planet around this star, and about 6% that it is not a planet at all. That does not count in favour that the star has two signals. Until 1 January 2027 this page said 4.9% and 1.7%. The background stars are counted over the full circle around the star (factor pi), and the case "planet of this star with an unrelated faint star nearby" (DTP) is not added as an extra one.

## Discussion
This is a candidate, not a confirmed or validated planet.
- **Position.** The missing light of the new signal is centred 0.5 ± 0.3 arcsec from the star, which can be chance. For the known signal the offset is 0.7 ± 0.2 arcsec in a similar direction, which chance does not explain. Our simple model of the star image may be the cause, but a faint unseen star within about 1 arcsec is not excluded for either signal.
- **Missing observations.** There are no sharp images and no speed measurements. The star is too faint to weigh a planet of this size.
- **Depth.** The depths per quarter scatter slightly more than their errors (chi-squared 22 for 13 degrees of freedom).
- **Background stars.** The Galaxy model normally used for the false-positive odds could not be reached. We extended the Gaia star counts to fainter stars instead.
