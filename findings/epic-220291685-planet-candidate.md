---
id: epic-220291685-planet-candidate
name: "EPIC 220291685"
short_description: "Sub-Neptune transit candidate (4.71 d, 11 sigma) around a faint mid-M dwarf that was never a K2 target."
claim: "K2 Campaign 8 pixels show a 8280 ppm transit signal of EPIC 220291685 (TIC 257569075) every 4.705 days, which makes it a planet candidate of 2.9 ± 0.3 Earth radii."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Mini Neptunes
  - Transit photometry
moving: false
discoverer: "Nickolas Oberg (@obergnick), with Claude (Anthropic)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 11.476285
  dec_deg: 2.458687
  epoch_mjd: null
identifiers:
  - "EPIC 220291685"
  - "TIC 257569075"
  - "Gaia DR3 2549977132231773184"
summary_rows:
  - label: Period
    value: "4.70539 ± 0.00029 d"
    dim: "K2 Campaign 8, 17 transits"
  - label: Mid-transit
    value: "BJD_TDB 2457431.7750 ± 0.0015"
    dim: "Reference epoch of the fit"
  - label: Depth
    value: "8280 ± 1600 ppm"
    dim: "Transits of 1.16 h; corrected for the light of the neighbours in the aperture"
  - label: Radius
    value: "2.91 ± 0.32 Earth radii"
    dim: "Rp/Rs = 0.0910 ± 0.0088; impact parameter 0.69 (+0.09/-0.13)"
  - label: Signal strength
    value: "11.5 sigma"
    dim: "Blind search of the new photometry"
  - label: Equilibrium temperature
    value: "460 ± 20 K"
    dim: "Zero albedo, full heat redistribution"
  - label: False-positive probability
    value: "8.1 ± 0.5%"
    dim: "TRICERATOPS without EPIC 220291474, 10 runs (with it: 67%); share from nearby stars 0.87%"
  - label: Host star
    value: "G = 17.35, 3320 ± 157 K, 0.294 ± 0.012 solar radii, 209 pc"
    dim: "TESS Input Catalog v8 and Gaia DR3; RUWE 1.08"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaign 8, 15-minute averages"
        points: [[-5.87, -636.9, 750.7], [-5.62, 1170.8, 851.2], [-5.38, 1586.1, 750.7], [-5.14, -799.2, 919.4], [-4.90, 34.2, 796.3], [-4.63, 289.7, 750.7], [-4.37, 359.8, 851.2], [-4.11, 536.2, 750.7], [-3.86, 635.8, 851.2], [-3.62, 131.4, 796.3], [-3.36, -2159.4, 919.4], [-3.13, 504.1, 796.3], [-2.88, 1156.2, 851.2], [-2.65, 613.2, 796.3], [-2.38, -33.9, 750.7], [-2.13, 1888.0, 796.3], [-1.86, -720.5, 796.3], [-1.62, 865.7, 796.3], [-1.37, 900.0, 796.3], [-1.13, -2657.2, 796.3], [-0.88, 75.6, 750.7], [-0.64, -1005.3, 796.3], [-0.39, -4831.0, 750.7], [-0.14, -6808.5, 796.3], [0.10, -7166.6, 851.2], [0.37, -5065.9, 712.2], [0.64, -761.6, 750.7], [0.90, -797.7, 851.2], [1.16, -349.5, 851.2], [1.39, -618.1, 851.2], [1.62, 614.0, 851.2], [1.85, -758.9, 919.4], [2.12, -41.2, 750.7], [2.34, -2900.7, 919.4], [2.61, -678.5, 750.7], [2.88, -479.0, 712.2], [3.14, -797.1, 796.3], [3.38, -678.6, 796.3], [3.64, -1007.7, 851.2], [3.89, -825.6, 796.3], [4.12, 1357.9, 796.3], [4.36, -1418.5, 796.3], [4.61, 207.0, 796.3], [4.85, 1018.9, 796.3], [5.12, -2050.5, 750.7], [5.38, -1195.6, 750.7], [5.64, 567.8, 796.3], [5.90, -289.6, 796.3]]
reproduce:
  command: "python findings/code/epic-220291685-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-220291685-planet-candidate/check_signal.py
      label: Photometry from the public pixel file and blind search
    - path: findings/code/epic-220291685-planet-candidate/light_share.py
      label: Share of the star in the aperture light
    - path: findings/code/epic-220291685-planet-candidate/light_curve.csv
      label: Light curve of the star
    - path: findings/code/epic-220291685-planet-candidate/folded_light_curve.csv
      label: Folded light curve
    - path: findings/code/epic-220291685-planet-candidate/transit_depths.csv
      label: Depth and mid-transit time of each transit
    - path: findings/code/epic-220291685-planet-candidate/triceratops_runs.csv
      label: False-positive probability, 10 runs
  repo: null
  data_inputs: "K2 target pixel file of EPIC 220291474, Campaign 8 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "Light curve extracted from K2 pixels and transit fit by Nickolas Oberg with Claude (Anthropic)"
  found_by: "Nickolas Oberg, with Claude (Anthropic)"
data:
  survey: "K2"
  release: "K2 target pixel files, Gaia DR3, TESS Input Catalog v8"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-29"
  sources: ["NASA Exoplanet Archive", "Extrasolar Planets Encyclopaedia", "ADS full-text search", "VizieR", "ExoFOP", "tables of more than 50 K2 papers, including Zink et al. 2021", "Gaia DR4 exoplanet candidates", "Marion Survey", "Planet Hunters Talk", "Zenodo", "GitHub", "Skydex"]
  result: "No earlier report of a transit signal or planet candidate was found for this star or for the K2 target EPIC 220291474 or EPIC 220291406. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary

A small red dwarf 680 light-years away was caught in images that the Kepler telescope took of brighter stars. It dims by 0.8% every 4.7 days, as a planet slightly smaller than Neptune would make it do.

## Introduction

K2 light curves were made for the selected targets, but their pixel files hold other stars as well. We extracted and searched the light curves of 3,101 red dwarfs of G = 15 to 17.8 that were not the target of the file. This star lies 15.5" from the target EPIC 220291474 (G = 14.4) and 20.8" from the target EPIC 220291406 (G = 12.9).

## Methods

The star's variability, the pointing-related noise and the transits were fitted to the pixel fluxes in one Gaussian-process model. A blind search covered periods from 1 to 34 days with at least three transits. Transit parameters come from an MCMC fit within the same model, with a circular orbit and a stellar-density prior; the stellar values come from the TESS Input Catalog, and the false-positive probability from TRICERATOPS (Giacalone et al. 2021). The aperture holds some light of the two targets; a fit to the median image gives this star 0.85 ± 0.07 of it, and depth and radius are corrected for that. TRICERATOPS gives 9.1% for the lower limit of that share.

## Results

The search returns 4.705 days at 11.5 sigma from 17 transits; once those are removed, the next strongest period reaches 5.4 sigma, which is noise. None of 172 other stars searched in the same campaign shows a comparable signal at these times.

| Test | Result |
|---|---|
| Depth in the aperture (uncorrected), first / second half of the campaign | 4681 ± 597 / 4999 ± 602 ppm |
| Depth in the aperture (uncorrected), odd / even transits | 4576 ± 563 / 5185 ± 645 ppm |
| Scatter of the 17 depths | chi-squared 24.0 for 16 degrees of freedom |
| Light lost on this star, aperture radius 7.6" / 10.3" | 7.2 ± 0.6 / 7.7 ± 0.7 electrons per second |
| Light lost at EPIC 220291474 / EPIC 220291406 | -7.2 ± 8.5 / -3.1 ± 2.0 electrons per second |
| Map of the lost light, compared with the image of this star / the wing of the targets | chi-squared 4 / 42 for 14 degrees of freedom |
| Equally strong signals in 98 scrambled versions of the whole search | 0 |

The two targets supply about 15% of the light in the aperture. To cause the dips either of them would have to lose more than 500 electrons per second at its own position, which is excluded.

## Discussion

The false-positive probability (8.1 ± 0.5%) applies to this star, with EPIC 220291406 as a possible source. With EPIC 220291474 included as well TRICERATOPS gives 67% (before the correction of the depth), because it does not use the pixel test that excludes that star. The largest single contribution is that of a planet around an unresolved companion (3.4%); a pair of nearly equal M dwarfs that eclipse each other every 9.41 days contributes about 3%. A spectrum would show double lines in that case.

The transit time is now uncertain by about six hours.
