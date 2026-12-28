---
id: epic-211387292-planet-candidate
name: "EPIC 211387292"
short_description: "Transit candidate of 2.6 Earth radii (10.61 d, 9.7 sigma) around a star that was never a K2 target."
claim: "K2 Campaigns 5 and 18 pixels show a 427 ppm transit signal of EPIC 211387292 (TIC 437038853) every 10.607 days, which makes it a planet candidate of 2.6 ± 0.2 Earth radii."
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
  ra_deg: 132.829433
  dec_deg: 11.440033
  epoch_mjd: null
identifiers:
  - "EPIC 211387292"
  - "TIC 437038853"
  - "Gaia DR3 598885983442373760"
summary_rows:
  - label: Period
    value: "10.60677 ± 0.00015 d"
    dim: "K2 Campaigns 5 and 18, 11 transits"
  - label: Mid-transit
    value: "BJD_TDB 2457721.1591 ± 0.0078"
    dim: "Reference epoch of the fit"
  - label: Depth
    value: "427 ± 59 ppm"
    dim: "Transits of 4.60 h; (Rp/Rs)², corrected for the light of neighbouring stars"
  - label: Radius
    value: "2.62 ± 0.23 Earth radii"
    dim: "Rp/Rs = 0.0207 ± 0.0014; impact parameter 0.24 ± 0.19"
  - label: Signal strength
    value: "9.7 sigma"
    dim: "Blind search of the new photometry"
  - label: Equilibrium temperature
    value: "980 ± 40 K"
    dim: "Zero albedo, full heat redistribution"
  - label: False-positive probability
    value: "3.3 ± 0.1%"
    dim: "TRICERATOPS, 10 runs; share from nearby stars 2.55%"
  - label: Host star
    value: "G = 14.38, 5745 ± 122 K, 1.16 ± 0.07 solar radii, 970 pc"
    dim: "TESS Input Catalog v8 and Gaia DR3; RUWE 1.00"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaigns 5 and 18, 15-minute averages"
        points: [[-5.89, 200.8, 116.5], [-5.61, 182.0, 154.1], [-5.36, 106.5, 116.5], [-5.12, 52.7, 154.1], [-4.87, -145.9, 125.8], [-4.63, 133.8, 154.1], [-4.38, -33.6, 116.5], [-4.13, 116.3, 154.1], [-3.89, 50.9, 116.5], [-3.61, -29.2, 177.9], [-3.38, -162.2, 109.0], [-3.12, 67.8, 177.9], [-2.89, -2.3, 109.0], [-2.58, 153.6, 137.8], [-2.37, -14.8, 125.8], [-2.06, -353.3, 154.1], [-1.88, -469.6, 125.8], [-1.60, -506.3, 137.8], [-1.39, -483.5, 125.8], [-1.11, -585.0, 137.8], [-0.88, -248.1, 137.8], [-0.60, -570.4, 154.1], [-0.40, -392.4, 137.8], [-0.13, -378.3, 137.8], [0.11, -603.5, 116.5], [0.39, -431.4, 154.1], [0.60, -532.4, 116.5], [0.92, -473.6, 154.1], [1.14, -315.1, 137.8], [1.41, -436.5, 125.8], [1.62, -311.3, 125.8], [1.90, -409.4, 125.8], [2.11, -23.7, 137.8], [2.39, -289.6, 125.8], [2.62, -65.1, 137.8], [2.88, 1.7, 125.8], [3.10, 36.7, 137.8], [3.37, 228.4, 125.8], [3.60, 91.0, 125.8], [3.87, -44.1, 154.1], [4.10, 274.6, 116.5], [4.41, -119.2, 125.8], [4.63, 247.6, 137.8], [4.90, -55.5, 116.5], [5.09, -79.3, 154.1], [5.39, -87.6, 116.5], [5.61, 367.9, 137.8], [5.88, -76.4, 116.5]]
reproduce:
  command: "python findings/code/epic-211387292-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-211387292-planet-candidate/check_signal.py
      label: Photometry from the public pixel files and blind search
    - path: findings/code/epic-211387292-planet-candidate/light_curve.csv
      label: Light curve of the star
    - path: findings/code/epic-211387292-planet-candidate/folded_light_curve.csv
      label: Folded light curve
    - path: findings/code/epic-211387292-planet-candidate/transit_depths.csv
      label: Depth and mid-transit time of each transit
    - path: findings/code/epic-211387292-planet-candidate/triceratops_runs.csv
      label: False-positive probability, 10 runs
  repo: null
  data_inputs: "K2 target pixel files of EPIC 211387399, Campaigns 5 and 18 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "Light curve extracted from K2 pixels and transit fit by Nickolas Oberg with Claude (Anthropic)"
  found_by: "Nickolas Oberg, with Claude (Anthropic)"
data:
  survey: "K2"
  release: "K2 target pixel files, Gaia DR3, TESS Input Catalog v8"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-27"
  sources: ["NASA Exoplanet Archive K2 table (copy of 25 December 2026)", "ADS full-text search (26 December 2026)", "ExoFOP", "tables of more than 50 K2 papers, including Zink et al. 2021", "Gaia DR4 exoplanet candidates", "Marion Survey", "Planet Hunters Talk", "Zenodo", "GitHub", "Skydex"]
  result: "No earlier report of a transit signal or planet candidate was found for this star or for the K2 target EPIC 211387399. SIMBAD lists none either."
reported_to: "not yet"
---

## Plain-language summary

A Sun-like star about 3,200 light-years away, in the direction of the star cluster M67 but not part of it, was caught on images that the Kepler telescope took of a brighter neighbour in 2015 and again in 2018. Both times it dimmed by 0.04% every 10.6 days, as a planet about 2.6 times the size of Earth would make it do.

## Introduction

K2 light curves were made for the selected targets, but their pixel files hold other stars as well. We extracted and searched the light curves of dwarf stars that were not the target of the file, about 2,300 so far. This star lies 15.7" from the target EPIC 211387399.

## Methods

In each campaign the star's variability, the pointing-related noise and the transits were fitted to the pixel fluxes in one Gaussian-process model. A blind search of both campaigns together covered periods from 1 to 34 days with at least three transits. Transit parameters come from an MCMC fit within the same model, with a circular orbit and a stellar-density prior; the stellar values come from the TESS Input Catalog, and the false-positive probability from TRICERATOPS (Giacalone et al. 2021).

## Results

The search of both campaigns together returns 10.607 days at 9.7 sigma; once those transits are removed, the next strongest period reaches 7.4 sigma, close to the median of the scrambled versions (7.1). Campaign 5 alone gives the signal in a blind search (9.2 sigma). Campaign 18, three years later, returns it at the same period and phase with 4.1 sigma, which 0.9% of 1,000 scrambled versions of that campaign do. With a narrower aperture of 9 instead of 13 pixels the joint strength is 8.9 sigma.

| Test | Result |
|---|---|
| Depth, Campaign 5 / Campaign 18 | 461 ± 52 / 313 ± 75 ppm |
| Depth, odd / even transits | 490 ± 57 / 316 ± 64 ppm |
| Scatter of the 11 depths | chi-squared 13.6 for 10 degrees of freedom |
| Light lost on this star, Campaign 5, aperture radius 7.6" / 10.3" / 13.5" | 8.9 ± 1.1 / 9.6 ± 1.1 / 10.7 ± 1.3 electrons per second |
| Light lost on this star, Campaign 18, same apertures | 5.7 ± 1.3 / 5.9 ± 1.6 / 8.5 ± 1.7 electrons per second |
| Light lost at the K2 target, Campaign 5 / Campaign 18 | 4.2 ± 2.1 / 3.0 ± 2.7 electrons per second |
| Strongest signal in 100 scrambled versions of both campaigns | 8.2 sigma |

The K2 target (Tmag = 12.7) shows no significant loss of light at these times. Geller et al. (2015) list the star as a single non-member of M67, with four radial velocities over 680 days that are constant at 57.50 ± 0.24 km/s, which argues against an eclipsing stellar companion.

## Discussion

Ten scrambled versions of all 2,806 light curves in the search give 1.6 signals per version as strong as the one in Campaign 5. Combined with the chance of a return in Campaign 18, about 0.01 chance signals of this kind are expected.

The false-positive probability (3.3 ± 0.1%) lies above the usual 1.5% validation threshold. Most of it (2.5%) is the chance that the signal is a planet around the K2 target.

The transit time is now uncertain by about 1.3 hours, but at 0.4 mmag a new transit needs photometry from space.
