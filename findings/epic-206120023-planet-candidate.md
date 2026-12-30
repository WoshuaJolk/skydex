---
id: epic-206120023-planet-candidate
name: "EPIC 206120023"
short_description: "Sub-Neptune transit candidate (16.86 d, 15 sigma) around an M dwarf next to K2-116; never a K2 target."
claim: "K2 Campaign 3 pixels show a 2520 ppm transit signal of EPIC 206120023 (TIC 39936433) every 16.862 days, which makes it a planet candidate of 3.1 ± 0.2 Earth radii."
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
  ra_deg: 336.151744
  dec_deg: -11.575814
  epoch_mjd: null
identifiers:
  - "EPIC 206120023"
  - "TIC 39936433"
  - "Gaia DR3 2602406725726800768"
summary_rows:
  - label: Period
    value: "16.8621 ± 0.0021 d"
    dim: "K2 Campaign 3, 4 transits"
  - label: Mid-transit
    value: "BJD_TDB 2457009.8569 ± 0.0024"
    dim: "Reference epoch of the fit"
  - label: Depth
    value: "2520 ± 300 ppm"
    dim: "Transits of 3.03 h; corrected for the light of K2-116 in the aperture"
  - label: Radius
    value: "3.10 ± 0.25 Earth radii"
    dim: "Rp/Rs = 0.0502 ± 0.0030; impact parameter 0.39 (+0.14/-0.19)"
  - label: Signal strength
    value: "15.2 sigma"
    dim: "Blind search of the new photometry"
  - label: Equilibrium temperature
    value: "400 ± 20 K"
    dim: "Zero albedo, full heat redistribution"
  - label: False-positive probability
    value: "1.3 ± 0.3%"
    dim: "TRICERATOPS without K2-116, 10 runs (with K2-116: 99%); share from nearby stars 0.01%"
  - label: Host star
    value: "G = 15.26, 3650 ± 157 K, 0.568 ± 0.019 solar radii, 215 pc"
    dim: "TESS Input Catalog v8 and Gaia DR3; RUWE 1.08"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaign 3, 30-minute averages"
        points: [[-5.75, 9.2, 220.9], [-5.26, 64.4, 220.9], [-4.71, -49.8, 255.0], [-4.28, 73.2, 220.9], [-3.84, -369.6, 255.0], [-3.30, -276.7, 220.9], [-2.81, -361.6, 220.9], [-2.31, -160.4, 220.9], [-1.76, -80.3, 197.5], [-1.21, -1245.5, 220.9], [-0.72, -2408.8, 220.9], [-0.23, -2013.5, 220.9], [0.26, -1601.6, 220.9], [0.75, -1889.5, 220.9], [1.24, -1435.6, 220.9], [1.73, 62.9, 220.9], [2.20, 91.2, 255.0], [2.71, 339.0, 220.9], [3.20, -135.7, 220.9], [3.72, -385.6, 255.0], [4.18, -87.4, 220.9], [4.67, 241.8, 220.9], [5.19, -66.7, 255.0], [5.69, -261.2, 220.9]]
reproduce:
  command: "python findings/code/epic-206120023-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-206120023-planet-candidate/check_signal.py
      label: Photometry from the public pixel file and blind search
    - path: findings/code/epic-206120023-planet-candidate/light_share.py
      label: Share of the star in the aperture light
    - path: findings/code/epic-206120023-planet-candidate/light_curve.csv
      label: Light curve of the star
    - path: findings/code/epic-206120023-planet-candidate/folded_light_curve.csv
      label: Folded light curve
    - path: findings/code/epic-206120023-planet-candidate/transit_depths.csv
      label: Depth and mid-transit time of each transit
    - path: findings/code/epic-206120023-planet-candidate/triceratops_runs.csv
      label: False-positive probability, 10 runs
  repo: null
  data_inputs: "K2 target pixel file of EPIC 206119924, Campaign 3 (MAST)"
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
  result: "No earlier report of a transit signal or planet candidate was found for this star or for the K2 target EPIC 206119924 (K2-116). SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary

A red dwarf 700 light-years away was caught in images that the Kepler telescope took of a brighter star. It dims by 0.25% every 16.9 days, as a planet slightly smaller than Neptune would make it do.

## Introduction

K2 light curves were made for the selected targets, but their pixel files hold other stars as well. We extracted and searched the light curves of 3,101 red dwarfs of G = 15 to 17.8 that were not the target of the file. This star lies 12.9" from K2-116 (EPIC 206119924), a brighter star with a known planet of 4.66 days, and is not bound to it: its parallax is 4.54 mas, against 20.06 mas.

## Methods

The star's variability, the pointing-related noise and the transits were fitted to the pixel fluxes in one Gaussian-process model. A blind search covered periods from 1 to 34 days with at least three transits. Transit parameters come from an MCMC fit within the same model, with a circular orbit and a stellar-density prior; the stellar values come from the TESS Input Catalog, and the false-positive probability from TRICERATOPS (Giacalone et al. 2021). The aperture holds light of K2-116; a fit of both stars to the median image gives this star 0.69 ± 0.06 of it, and depth and radius are corrected for that. TRICERATOPS was given the depth for a share of 0.675; the lower limit of 0.615 gives the same result.

## Results

The search returns 16.86 days at 15.2 sigma from four transits; once those are removed, the next strongest period reaches 5.0 sigma, which is noise. None of 186 other stars searched in the same campaign shows a comparable signal at these times.

| Test | Result |
|---|---|
| Depth in the aperture (uncorrected), first / second half of the campaign | 1907 ± 188 / 2090 ± 190 ppm |
| Depth in the aperture (uncorrected), odd / even transits | 2271 ± 189 / 1724 ± 189 ppm |
| Scatter of the 4 depths | chi-squared 5.7 for 3 degrees of freedom |
| Light lost on this star, aperture radius 7.6" | 22.4 ± 1.5 electrons per second |
| Light lost at K2-116 | 3.1 ± 5.3 electrons per second |
| Map of the lost light, compared with the image of this star / the wing of K2-116 | chi-squared 37 / 112 for 13 degrees of freedom |
| Equally strong signals in 98 scrambled versions of the whole search | 6 (0.06 per search) |

K2-116 is 90 times brighter and supplies about 30% of the light in the aperture. To cause the dips it would have to lose more than 5,000 electrons per second at its own position, which is excluded. The AAVSO Variable Star Index gives K2-116 a period of 16.665 days, close to that of the transits, but its brightness at the four transits differs by up to 2.7%, so they do not follow its variability.

## Discussion

The false-positive probability (1.3 ± 0.3%) applies to this star alone. With K2-116 among the possible sources TRICERATOPS gives 99% (before the correction of the depth), because it does not use the pixel test that excludes that star. Most of the remainder is the chance that the planet orbits an unresolved companion star.

The period rests on four transits in one campaign. The transit time is now uncertain by about 13 hours.
