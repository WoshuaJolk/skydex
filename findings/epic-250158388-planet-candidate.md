---
id: epic-250158388-planet-candidate
name: "EPIC 250158388"
short_description: "Sub-Neptune transit candidate (4.83 d, 35 sigma) around a K dwarf that was never a K2 target."
claim: "K2 Campaign 15 pixels show a 1381 ppm transit signal of EPIC 250158388 (TIC 297440980) every 4.831 days, which makes it a planet candidate of 3.4 ± 0.2 Earth radii."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Mini Neptunes
  - Transit photometry
moving: false
discoverer: "Nickolas Oberg (@obergnick), with Claude (Anthropic)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 233.602369
  dec_deg: -13.488393
  epoch_mjd: null
identifiers:
  - "EPIC 250158388"
  - "TIC 297440980"
  - "Gaia DR3 6266317363148650112"
summary_rows:
  - label: Period
    value: "4.83059 ± 0.00013 d"
    dim: "K2 Campaign 15, 17 transits"
  - label: Mid-transit
    value: "BJD_TDB 2458035.5106 ± 0.0007"
    dim: "Reference epoch of the fit"
  - label: Depth
    value: "1381 ± 73 ppm"
    dim: "Transits of 2.05 h"
  - label: Radius
    value: "3.41 ± 0.22 Earth radii"
    dim: "Rp/Rs = 0.0372 ± 0.0010; impact parameter 0.71 ± 0.05"
  - label: Signal strength
    value: "35.2 sigma"
    dim: "Blind search of the new photometry"
  - label: Equilibrium temperature
    value: "960 ± 40 K"
    dim: "Zero albedo, full heat redistribution"
  - label: False-positive probability
    value: "1.8 ± 1.4%"
    dim: "TRICERATOPS, 10 runs; share from nearby stars below 0.01%"
  - label: Host star
    value: "G = 13.03, 5005 ± 124 K, 0.84 ± 0.05 solar radii, 247 pc"
    dim: "TESS Input Catalog v8 and Gaia DR3; RUWE 0.98"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaign 15, 15-minute averages"
        points: [[-5.89, 62.5, 49.7], [-5.67, 55.6, 60.9], [-5.38, 15.8, 49.7], [-5.12, -8.0, 52.7], [-4.88, -6.7, 56.4], [-4.63, -6.1, 52.7], [-4.38, -39.5, 49.7], [-4.12, 46.3, 52.7], [-3.89, 54.0, 52.7], [-3.62, -71.4, 47.2], [-3.37, 54.7, 56.4], [-3.13, 21.9, 49.7], [-2.87, -76.8, 49.7], [-2.64, 111.6, 52.7], [-2.37, -72.9, 47.2], [-2.13, -43.2, 56.4], [-1.85, 9.3, 47.2], [-1.62, 76.0, 66.7], [-1.37, 19.6, 47.2], [-1.10, -106.3, 56.4], [-0.87, -719.1, 47.2], [-0.63, -1255.2, 60.9], [-0.39, -1284.8, 52.7], [-0.09, -1418.8, 52.7], [0.14, -1416.0, 52.7], [0.41, -1392.8, 52.7], [0.63, -1229.9, 56.4], [0.87, -736.0, 52.7], [1.14, -65.4, 56.4], [1.37, -10.8, 52.7], [1.64, 9.0, 52.7], [1.89, -50.0, 52.7], [2.11, 21.5, 52.7], [2.37, 91.9, 56.4], [2.61, 42.8, 49.7], [2.88, -111.2, 49.7], [3.12, -45.1, 49.7], [3.39, 20.7, 47.2], [3.62, -61.3, 52.7], [3.87, -35.1, 52.7], [4.11, 47.0, 52.7], [4.36, 45.2, 52.7], [4.62, 54.9, 52.7], [4.87, -100.9, 49.7], [5.12, -47.5, 47.2], [5.37, -18.8, 52.7], [5.60, -16.8, 52.7], [5.88, 93.0, 56.4]]
reproduce:
  command: "python findings/code/epic-250158388-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-250158388-planet-candidate/check_signal.py
      label: Photometry from the public pixel file and blind search
    - path: findings/code/epic-250158388-planet-candidate/light_curve.csv
      label: Light curve of the star
    - path: findings/code/epic-250158388-planet-candidate/folded_light_curve.csv
      label: Folded light curve
    - path: findings/code/epic-250158388-planet-candidate/transit_depths.csv
      label: Depth and mid-transit time of each transit
    - path: findings/code/epic-250158388-planet-candidate/triceratops_runs.csv
      label: False-positive probability, 10 runs
  repo: null
  data_inputs: "K2 target pixel file of EPIC 250158018, Campaign 15 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "Light curve extracted from K2 pixels and transit fit by Nickolas Oberg with Claude (Anthropic)"
  found_by: "Nickolas Oberg, with Claude (Anthropic)"
data:
  survey: "K2"
  release: "K2 target pixel files, Gaia DR3, TESS Input Catalog v8"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-26"
  sources: ["NASA Exoplanet Archive K2 table (copy of 25 December 2026)", "ADS full-text search", "ExoFOP", "tables of more than 50 K2 papers, including Zink et al. 2021", "Gaia DR4 exoplanet candidates", "Marion Survey", "Planet Hunters Talk", "Zenodo", "GitHub", "Skydex"]
  result: "No earlier report of a transit signal or planet candidate was found for this star or for the K2 target EPIC 250158018. SIMBAD was not searched."
reported_to: "not yet"
---

## Plain-language summary

A star somewhat smaller and cooler than the Sun, 800 light-years away, was caught at the edge of images that the Kepler telescope took of a fainter neighbour. It dims by 0.14% every 4.8 days, as a planet slightly smaller than Neptune would make it do.

## Introduction

K2 light curves were made for the selected targets, but their pixel files hold other stars as well. We extracted and searched the light curves of dwarf stars that were not the target of the file, about 2,200 so far. This star lies 20.7" from the target EPIC 250158018.

## Methods

The star's variability, the pointing-related noise and the transits were fitted to the pixel fluxes in one Gaussian-process model. A blind search covered periods from 1 to 34 days with at least three transits. Transit parameters come from an MCMC fit within the same model, with a circular orbit and a stellar-density prior; the stellar values come from the TESS Input Catalog, and the false-positive probability from TRICERATOPS (Giacalone et al. 2021).

## Results

The search returns 4.831 days at 35.2 sigma; once those transits are removed, the next strongest period reaches 5.1 sigma, which is noise. The 12 strongest single dips of the light curve all fall on the predicted times. The star itself varies by about 4% as it rotates once every 11 days (Gaia DR3 also lists it as a rotational variable), a period unrelated to the signal.

| Test | Result |
|---|---|
| Depth, first / second half of the campaign | 1385 ± 55 / 1431 ± 59 ppm |
| Depth, odd / even transits | 1375 ± 60 / 1433 ± 55 ppm |
| Scatter of the 17 depths | chi-squared 18.8 for 16 degrees of freedom |
| Light lost on this star, aperture radius 7.6" / 10.3" / 13.5" | 89 ± 3 / 93 ± 3 / 95 ± 3 electrons per second |
| Light lost at the K2 target | 0.4 ± 0.6 electrons per second |
| Strongest signal in 200 scrambled light curves | 16.5 sigma |

The lost light does not grow with the aperture and is absent at the K2 target, so the dip belongs to this star. The nearest star in Gaia DR3 lies 14" away and is seven magnitudes fainter, too faint to cause it.

TESS observed the star in Sector 91 (2025). Our photometry of the full-frame images gives 2.3, 3.0 and 3.3 sigma at the predicted time in three apertures, where 4.1 to 4.5 is expected. Other orbital phases reach the same strength in two of the three apertures, so TESS neither confirms nor excludes the signal.

## Discussion

The false-positive probability (1.8 ± 1.4%) lies close to the usual 1.5% validation limit, and its scatter between runs straddles that limit. Nearly all of it (1.8%) is the chance that the planet orbits an unresolved companion star, which a high-resolution image would test.

The transit time is now uncertain by about two hours. At 1.4 mmag and G = 13.0, a single transit is within reach of a ground-based telescope.
