---
id: epic-224884865-eclipsing-triple
name: "EPIC 224884865"
short_description: "A giant star's unseen companion looks like two ordinary stars that eclipse each other"
claim: "The unseen companion of the giant star EPIC 224884865 (Gaia DR4 4116647606856739840, 1,136-day orbit) is probably a pair of ordinary stars that eclipse each other every 1.17276 days. The eclipses come from within 0.3 arcsec of the star, the pair's estimated mass matches the Gaia orbit, and the eclipses arrive later by about 3 minutes over 65 days."
claim_type: new discovery
status: candidate
kind: hierarchical-triple-star
topic: stars-transients
uat:
  - Multiple stars
  - Eclipsing binary stars
  - Eclipsing binary minima timing method
moving: false
discoverer: "cenobyte (@cenobyte)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 263.194315
  dec_deg: -23.478222
  epoch_mjd: null
identifiers:
  - "EPIC 224884865"
  - "Gaia DR4 4116647606856739840"
  - "TIC 231104753"
  - "2MASS J17324663-2328415"
summary_rows:
  - label: Eclipses
    value: "Every 1.17276 days"
    dim: "2.1% and 1.3% deep in K2"
  - label: Light lost at
    value: "0.07 to 0.24 arcsec from the star"
    dim: "The nearest star bright enough to matter is 6.6 arcsec away"
  - label: Pair mass from the eclipses
    value: "2.3 to 2.6 Suns"
    dim: "For a giant of absolute magnitude G = 0 to 0.8"
  - label: Pair mass from the Gaia orbit
    value: "2.0 to 3.3 Suns"
    dim: "For a giant of 1.0 to 1.5 Suns"
  - label: Clock drift
    value: "0.052 +/- 0.009 minutes per day"
    dim: "Eight fake steady clocks: -0.008 to +0.005"
viewer_data:
  plot:
    made_from: {"file": "findings/code/epic-224884865-eclipsing-triple/clock_chart.csv", "x": "day", "y": ["measured"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Days since 2016 September 24"
    y_label: "Eclipse delay (minutes)"
    series:
      - label: "Measured in K2"
        style: points
        points:
          [[3.9, -1.85, 0.8], [11.64, -2.42, 0.54], [19.4, -1.6, 0.66], [30.44, 0.41, 0.53], [38.37, -0.21, 0.51], [46.33, 0.39, 0.61], [54.31, 0.56, 0.55], [62.29, 1.29, 0.62],
           [69.31, 1.18, 0.84]]
      - label: "Expected from the Gaia orbit (size fitted)"
        style: line
        points:
          [[3.9, -2.25], [11.64, -1.76], [30.44, -0.6], [46.33, 0.32], [54.31, 0.77], [62.29, 1.2], [69.31, 1.57]]
reproduce:
  command: "python3 findings/code/epic-224884865-eclipsing-triple/analyze.py"
  files:
    - path: findings/code/epic-224884865-eclipsing-triple/clock_chart.csv
      label: The numbers in the chart
    - path: findings/code/epic-224884865-eclipsing-triple/summary.json
      label: Clock fits
    - path: findings/code/epic-224884865-eclipsing-triple/clock.csv
      label: Eclipse delays and orbit model
    - path: findings/code/epic-224884865-eclipsing-triple/clock_tests.csv
      label: Clock tests with real and fake eclipses
    - path: findings/code/epic-224884865-eclipsing-triple/location.csv
      label: Where the light is lost
    - path: findings/code/epic-224884865-eclipsing-triple/weights.csv
      label: Pair mass from the eclipses and from Gaia
    - path: findings/code/epic-224884865-eclipsing-triple/folded.csv
      label: Folded K2 light curve
    - path: findings/code/epic-224884865-eclipsing-triple/analyze.py
      label: Downloads the data and runs every test
    - path: findings/code/epic-224884865-eclipsing-triple/tools.py
      label: Download helpers
    - path: findings/code/epic-224884865-eclipsing-triple/gaia_stars.csv
      label: Gaia stars in the K2 image
    - path: findings/code/epic-224884865-eclipsing-triple/dwarf_table.csv
      label: Published dwarf masses, brightnesses and radii
  data_inputs: "K2 target pixel files (campaign 11) and TESS full-frame image cutouts (MAST)"
credit:
  observed_by: "NASA Kepler/K2 and TESS, ESA Gaia"
  measured_by: "cenobyte, with Claude (AI)"
  found_by: "cenobyte, with Claude (AI)"
data:
  survey: "K2, TESS, Gaia"
  release: "K2 campaign 11, TESS sectors 91 and 92, Gaia DR3 and DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources: ["VSX (VizieR, includes OGLE eclipsing binaries)", "Gaia DR3 and DR4 eclipsing binaries", "NASA Exoplanet Archive", "ExoFOP", "OpenAlex", "Zenodo", "Skydex"]
  result: "No earlier report of a triple system was found when searching by the star's names. Two Skydex entries list the Gaia orbit as a dark-companion candidate, and a third lists the eclipses. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary

Gaia saw a giant star wobble, pulled by something it could not see. That something appears to be two ordinary stars. They circle each other in just over a day, and each one hides the other in turn.

## Introduction

Gaia DR4 gives this star a 1,136-day orbit around an unseen mass. It is listed among [dark-companion candidates](https://skydex.org/ouranos-gaia-dr4-dark-companions), a list that warns of triple stars. We [found eclipses](https://skydex.org/k2-tess-13-eclipsing-binaries) in its light but could not say whether they were its own.

## Methods

We removed the pointing drift from every K2 pixel and fitted the lost light with the 37 brightest Gaia stars nearby. We then timed the eclipses in K2 (2016) and TESS (2025). As a check, we added fake eclipses with a steady clock to the same data.

## Results

- **Place.** The light is lost at the giant's position. No neighbor fits, including the G = 16.5 star 6.6" away.
- **Mass.** Two normal stars of about 1.3 and 1.0 Suns reproduce the eclipses. Their total, 2.3 Suns, is what the Gaia orbit needs if the giant has 1.0 to 1.5 Suns.
- **Clock.** The eclipses arrive steadily later in K2, as if the pair were moving away from us. The Gaia orbit improves the timing fit from chi-squared 38.9 to 7.1 for 11 points. The fake clocks show no drift. The drift would be far larger with 1.172313 days, the other period left open in our earlier entry.

## Discussion

- The pair's orbit from the timing is 1.9 +/- 0.3 AU; the masses predict 0.9 to 1.3 AU, about two sigma less.
- Gaia alone does not say whether the eclipses should come late or early, so only the size of the drift is tested.
- The giant's mass is assumed, and the pair's masses assume normal stars.
- K2 covers only 6% of the long orbit, and TESS timing is weak.

If this is right, no black hole or neutron star is needed. Two tests would settle it: spectra showing the giant's 1,136-day motion, and eclipse times spread over the next three years.
