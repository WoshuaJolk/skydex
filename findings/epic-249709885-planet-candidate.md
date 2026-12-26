---
id: epic-249709885-planet-candidate
name: "EPIC 249709885"
short_description: "Transit candidate of 1.9 Earth radii (3.13 d, 17 sigma) around a star that was never a K2 target."
claim: "K2 Campaign 15 pixels show a 379 ppm transit signal of EPIC 249709885 (TIC 287535385) every 3.128 days, which makes it a planet candidate of 1.9 ± 0.1 Earth radii."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Super Earths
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
  ra_deg: 236.35108
  dec_deg: -19.100437
  epoch_mjd: null
identifiers:
  - "EPIC 249709885"
  - "TIC 287535385"
  - "Gaia DR3 6260018776429369856"
summary_rows:
  - label: Period
    value: "3.1275 ± 0.0003 d"
    dim: "K2 Campaign 15, 27 transits"
  - label: Mid-transit
    value: "BJD_TDB 2458033.5520 ± 0.0024"
    dim: "Reference epoch of the fit"
  - label: Depth
    value: "379 ± 34 ppm"
    dim: "Transits of 2.25 h; (Rp/Rs)², corrected for the light of neighbouring stars"
  - label: Radius
    value: "1.87 ± 0.14 Earth radii"
    dim: "Rp/Rs = 0.0195 ± 0.0008; impact parameter 0.38 (+0.15/-0.21)"
  - label: Signal strength
    value: "16.9 sigma"
    dim: "Blind search of the new photometry"
  - label: Equilibrium temperature
    value: "1170 ± 40 K"
    dim: "Zero albedo, full heat redistribution"
  - label: False-positive probability
    value: "8.3 ± 0.6%"
    dim: "TRICERATOPS, 10 runs; share from nearby stars 1.02%"
  - label: Host star
    value: "G = 13.46, 5251 ± 121 K, 0.88 ± 0.05 solar radii, 364 pc"
    dim: "TESS Input Catalog v8 and Gaia DR3; RUWE 1.03"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaign 15, 15-minute averages"
        points: [[-5.88, 62.5, 42.6], [-5.62, -47.7, 44.1], [-5.36, -22.7, 44.1], [-5.11, 35.1, 49.8], [-4.87, 23.3, 45.8], [-4.62, 18.4, 44.1], [-4.37, 50.3, 45.8], [-4.14, -65.5, 47.7], [-3.86, 33.3, 44.1], [-3.64, 17.4, 52.2], [-3.37, -49.7, 42.6], [-3.12, 3.8, 45.8], [-2.87, 78.3, 42.6], [-2.62, 19.8, 49.8], [-2.37, -93.3, 45.8], [-2.13, 97.4, 47.7], [-1.88, -41.5, 42.6], [-1.62, -63.6, 44.1], [-1.37, -66.1, 44.1], [-1.12, -105.9, 45.8], [-0.86, -241.8, 47.7], [-0.63, -381.7, 45.8], [-0.37, -388.9, 44.1], [-0.11, -446.5, 45.8], [0.12, -417.6, 45.8], [0.39, -393.2, 49.8], [0.62, -380.4, 44.1], [0.88, -257.8, 45.8], [1.13, -132.3, 44.1], [1.36, -24.1, 47.7], [1.61, 63.0, 44.1], [1.88, -68.4, 42.6], [2.14, -42.2, 44.1], [2.39, -85.2, 45.8], [2.63, -27.4, 45.8], [2.87, -84.1, 44.1], [3.11, 72.2, 45.8], [3.36, -34.1, 47.7], [3.62, 53.7, 45.8], [3.88, 57.1, 42.6], [4.14, 27.0, 47.7], [4.39, 8.5, 47.7], [4.62, 107.3, 45.8], [4.88, -11.5, 47.7], [5.11, 2.7, 44.1], [5.36, 0.2, 47.7], [5.63, -42.2, 42.6], [5.88, -26.2, 44.1]]
reproduce:
  command: "python findings/code/epic-249709885-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-249709885-planet-candidate/check_signal.py
      label: Photometry from the public pixel file and blind search
    - path: findings/code/epic-249709885-planet-candidate/light_curve.csv
      label: Light curve of the star
    - path: findings/code/epic-249709885-planet-candidate/folded_light_curve.csv
      label: Folded light curve
    - path: findings/code/epic-249709885-planet-candidate/transit_depths.csv
      label: Depth and mid-transit time of each transit
    - path: findings/code/epic-249709885-planet-candidate/triceratops_runs.csv
      label: False-positive probability, 10 runs
  repo: null
  data_inputs: "K2 target pixel file of EPIC 249709395, Campaign 15 (MAST)"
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
  result: "No earlier report of a transit signal or planet candidate was found for this star or for the K2 target EPIC 249709395. SIMBAD was not searched."
reported_to: "not yet"
---

## Plain-language summary

A star slightly smaller and cooler than the Sun, 1,200 light-years away, was caught on images that the Kepler telescope took of a much brighter neighbour. It dims by 0.04% every 3.1 days, as a planet about twice the size of Earth would make it do.

## Introduction

K2 light curves were made for the selected targets, but their pixel files hold other stars as well. We extracted and searched the light curves of dwarf stars that were not the target of the file, about 2,200 so far. This star lies 25.3" from the target EPIC 249709395.

## Methods

The star's variability, the pointing-related noise and the transits were fitted to the pixel fluxes in one Gaussian-process model. A blind search covered periods from 1 to 34 days with at least three transits. Transit parameters come from an MCMC fit within the same model, with a circular orbit and a stellar-density prior; the stellar values come from the TESS Input Catalog, and the false-positive probability from TRICERATOPS (Giacalone et al. 2021).

## Results

The search returns 3.127 days at 16.9 sigma; once those transits are removed, the next strongest period reaches 4.8 sigma, which is noise. The 12 strongest single dips of the light curve all fall on the predicted times.

| Test | Result |
|---|---|
| Depth, first / second half of the campaign | 453 ± 34 / 445 ± 39 ppm |
| Depth, odd / even transits | 447 ± 38 / 452 ± 35 ppm |
| Scatter of the 27 depths | chi-squared 18.6 for 26 degrees of freedom |
| Light lost on this star, aperture radius 5.2" / 7.6" / 10.3" / 13.5" | 20 ± 1 / 23 ± 1 / 24 ± 1 / 23 ± 1 electrons per second |
| Light lost at the K2 target | 3 ± 3 electrons per second |
| Strongest signal in 200 scrambled light curves | 8.9 sigma |

The bright K2 target (Kp = 8.6) loses no light at these times, and the smallest aperture around this star already holds 85% of the lost light, so the dip belongs to this star.

## Discussion

The false-positive probability (8.3 ± 0.6%) lies above the usual 1.5% validation threshold. Most of it (6.8%) is the chance that the planet orbits an unresolved companion star, which a high-resolution image would test. TRICERATOPS assigns another 1.0% to an eclipsing binary on a star of Tmag 17.7, 15" away; the narrow aperture, which holds almost none of its light, argues against that.

TESS has not observed the star. The transit time is now uncertain by about nine hours, and at 0.4 mmag a new transit needs space-based photometry.
