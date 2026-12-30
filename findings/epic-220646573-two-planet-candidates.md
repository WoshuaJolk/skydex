---
id: epic-220646573-two-planet-candidates
name: "EPIC 220646573"
short_description: "Two transit candidates of 2.0 and 2.8 Earth radii (3.99 and 10.33 d) around an M0 dwarf that was never a K2 target."
claim: "K2 Campaign 8 pixels show two transit signals of EPIC 220646573 (TIC 293393704), every 3.991 and 10.327 days, which makes them planet candidates of 2.0 ± 0.2 and 2.8 ± 0.3 Earth radii."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Mini Neptunes
  - Transit photometry
moving: false
discoverer: "Nickolas Oberg (@obergnick), with Claude (Anthropic)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 12.088504
  dec_deg: 10.097036
  epoch_mjd: null
identifiers:
  - "EPIC 220646573"
  - "TIC 293393704"
  - "Gaia DR3 2582199763592643584"
  - "Gaia DR4 2582199763592643584"
summary_rows:
  - label: Period
    value: "3.99134 ± 0.00074 d; 10.3271 ± 0.0019 d"
    dim: "Signals 01 and 02; K2 Campaign 8"
  - label: Mid-transit
    value: "BJD_TDB 2457429.7459 ± 0.0048; 2457431.7743 ± 0.0035"
    dim: "Signals 01 and 02"
  - label: Depth
    value: "870 ± 130 ppm; 1680 ± 290 ppm"
    dim: "20 transits of 2.0 h; 7 transits of 2.2 h"
  - label: Radius
    value: "2.00 ± 0.18; 2.77 ± 0.28 Earth radii"
    dim: "Rp/Rs = 0.0295 ± 0.0022; 0.0409 ± 0.0035"
  - label: Signal strength
    value: "9.0 sigma; 8.6 sigma"
    dim: "Blind search of the new photometry"
  - label: Equilibrium temperature
    value: "730 ± 30; 530 ± 20 K"
    dim: "Zero albedo, full heat redistribution"
  - label: False-positive probability
    value: "6.0 ± 0.2%; 5.3 ± 0.2%"
    dim: "TRICERATOPS, 10 runs each, no multiplicity correction; share from nearby stars 1.8%; 1.9%"
  - label: Host star
    value: "G = 15.37, 3945 ± 157 K, 0.622 ± 0.019 solar radii, 307 pc"
    dim: "TESS Input Catalog v8 and Gaia DR4; RUWE 0.99, no resolved companion"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "Signal 01 (3.99 d), 15-minute averages"
        points: [[-5.88, 24.5, 209.1], [-5.61, -272.9, 198.4], [-5.37, -268.0, 221.8], [-5.13, 476.5, 198.4], [-4.87, 158.5, 198.4], [-4.61, 27.9, 209.1], [-4.37, -23.6, 221.8], [-4.13, -216.5, 221.8], [-3.87, -92.0, 221.8], [-3.63, -41.0, 209.1], [-3.38, 35.5, 221.8], [-3.14, -118.5, 209.1], [-2.89, -146.0, 221.8], [-2.63, -123.5, 221.8], [-2.37, -62.7, 209.1], [-2.13, -141.4, 209.1], [-1.89, -15.9, 237.1], [-1.64, 34.1, 198.4], [-1.37, -347.4, 198.4], [-1.12, -167.2, 198.4], [-0.86, -676.2, 221.8], [-0.63, -495.7, 198.4], [-0.37, -1132.5, 209.1], [-0.10, -1207.1, 209.1], [0.12, -1204.7, 209.1], [0.38, -826.8, 198.4], [0.61, -1190.3, 209.1], [0.87, -352.2, 198.4], [1.12, -314.2, 198.4], [1.38, 11.7, 221.8], [1.63, -25.9, 198.4], [1.88, 51.0, 209.1], [2.12, -257.3, 198.4], [2.38, -83.0, 209.1], [2.63, -172.3, 209.1], [2.88, -589.3, 209.1], [3.12, -80.2, 198.4], [3.37, -68.8, 209.1], [3.63, 62.5, 221.8], [3.86, -75.3, 198.4], [4.14, 490.4, 209.1], [4.37, -68.1, 198.4], [4.62, -78.7, 209.1], [4.86, -189.9, 198.4], [5.13, -248.0, 209.1], [5.37, 103.1, 209.1], [5.62, 300.0, 209.1], [5.87, 254.3, 198.4]]
      - label: "Signal 02 (10.33 d), half-hour averages"
        points: [[-5.68, 35.8, 256.1], [-5.19, -188.5, 256.1], [-4.66, 349.8, 280.6], [-4.21, -311.3, 256.1], [-3.72, -24.2, 256.1], [-3.22, 369.4, 280.6], [-2.77, -138.2, 280.6], [-2.25, -33.0, 256.1], [-1.74, 121.8, 280.6], [-1.25, 61.5, 280.6], [-0.71, -1490.2, 313.7], [-0.28, -1500.4, 256.1], [0.22, -1884.4, 237.1], [0.74, -1304.8, 237.1], [1.24, 356.5, 237.1], [1.73, -543.5, 237.1], [2.22, -6.6, 237.1], [2.76, 103.6, 237.1], [3.26, 92.0, 256.1], [3.76, -199.0, 237.1], [4.28, -38.7, 256.1], [4.74, 318.9, 237.1], [5.26, 531.8, 221.8], [5.79, 391.2, 237.1]]
reproduce:
  command: "python findings/code/epic-220646573-two-planet-candidates/check_signal.py"
  files:
    - path: findings/code/epic-220646573-two-planet-candidates/check_signal.py
      label: Photometry from the public pixel file and blind search
    - path: findings/code/epic-220646573-two-planet-candidates/light_curve.csv
      label: Light curve of the star
    - path: findings/code/epic-220646573-two-planet-candidates/folded_light_curves.csv
      label: Folded light curves
    - path: findings/code/epic-220646573-two-planet-candidates/transit_depths.csv
      label: Depth and mid-transit time of each transit
    - path: findings/code/epic-220646573-two-planet-candidates/triceratops_runs.csv
      label: False-positive probabilities, 10 runs per signal
  repo: null
  data_inputs: "K2 target pixel file of EPIC 220646506, Campaign 8 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "Light curve extracted from K2 pixels and transit fits by Nickolas Oberg with Claude (Anthropic)"
  found_by: "Nickolas Oberg, with Claude (Anthropic)"
data:
  survey: "K2"
  release: "K2 target pixel files, Gaia DR4, TESS Input Catalog v8"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-30"
  sources: ["NASA Exoplanet Archive", "Extrasolar Planets Encyclopaedia", "ADS full-text search", "VizieR (all exoplanet and eclipsing-binary tables at this position)", "ExoFOP", "tables of more than 50 K2 papers, including Zink et al. 2021", "Gaia DR4", "Planet Hunters Talk", "Zenodo", "GitHub", "Skydex"]
  result: "No earlier report of a transit signal or planet candidate was found for this star or for the K2 target EPIC 220646506. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary

A red dwarf 1,000 light-years away was caught in images that the Kepler telescope took of a neighbouring star. It dims slightly every 4.0 days and a little more every 10.3 days, as two planets with about 2.0 and 2.8 times the width of Earth would make it do.

## Introduction

K2 light curves were made for the selected targets, but their pixel files hold other stars as well. We extracted and searched the light curves of 8,284 dwarfs that were not the target of the file. This star lies 14.9" from the target EPIC 220646506.

## Methods

The star's variability, the pointing-related noise and the transits were fitted to the pixel fluxes in one Gaussian-process model. A blind search covered periods from 1 to 34 days with at least three transits. Both signals were fitted together by MCMC within the same model, with circular orbits and a stellar-density prior; the stellar values come from the TESS Input Catalog, and the false-positive probabilities from TRICERATOPS (Giacalone et al. 2021).

## Results

With both signals removed, the strongest remaining period reaches 4.8 sigma, which is noise. Scrambled versions of the light curves show how often noise does this: 400 versions of this star give no signal of 8 sigma or more, and over the whole search 0.02 pairs with five or more transits each are expected. The other stars searched in this campaign show no common dip at these times.

| Test | Signal 01 (3.99 d) | Signal 02 (10.33 d) |
|---|---|---|
| Depth, first / second half of the campaign | 1010 ± 175 / 1140 ± 167 ppm | 2117 ± 288 / 1562 ± 296 ppm |
| Depth, odd / even transits | 1290 ± 171 / 865 ± 171 ppm | 1759 ± 269 / 1971 ± 322 ppm |
| Scatter of the depths, chi-squared / degrees of freedom | 19.9 / 19 | 4.5 / 6 |
| Light lost on this star | 8.6 ± 0.8 electrons per second | 14.2 ± 1.4 electrons per second |
| Light lost on EPIC 220646506 | 1.3 ± 0.6 electrons per second | 1.4 ± 1.1 electrons per second |

The other star supplies at most about 1% of the light in the aperture.

## Discussion

Neither signal alone would stand out from the chance signals of a search this large (0.5 and 1.4 expected with the same strength and at least five transits); the case rests on finding both on one star. The false-positive probabilities treat each signal separately. With the factor of 25 found for Kepler systems with two candidates (Lissauer et al. 2012) they would be about 0.3% and 0.2%; that factor has not been calibrated for neighbour stars such as this one. The largest single contribution for both signals is a planet around an unresolved companion (4.1% and 3.3%).

Gaia DR4 gives no sign of a companion: a single image in every scan, RUWE 0.99, and no entry in its tables of binaries and eclipsing binaries.

The transit times are now uncertain by about 16 hours.
