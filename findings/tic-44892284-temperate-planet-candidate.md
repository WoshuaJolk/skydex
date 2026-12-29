---
id: tic-44892284-temperate-planet-candidate
name: "TIC 44892284"
short_description: "Possible planet 1.9 times as wide as Earth, with 1.15 times Earth's sunlight, around a red dwarf 214 light-years away"
claim: "TESS images of the red dwarf TIC 44892284 from 2018 to 2026 show transit-like dips of 0.52 ± 0.08% every 13.7402 days, and one Gaia DR4 reading agrees: an unconfirmed planet candidate of 1.90 ± 0.17 Earth radii that receives about 1.15 times Earth's insolation. Its period is close to the 13.7-day orbit of TESS; the tests for a fault tied to that orbit are given."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Habitable zone
  - M dwarf stars
  - Transit photometry
moving: false
discoverer: "Franco Ranzoni (@francoranzoni-web)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["dss2", "ps1"]
coords:
  ra_deg: 63.406167
  dec_deg: -25.93918
  epoch_mjd: null
identifiers:
  - "TIC 44892284"
  - "Gaia DR3 4895787492195465472"
  - "2MASS J04133746-2556214"
summary_rows:
  - label: Period
    value: "13.74023 ± 0.00005 d"
    dim: "TESS sectors 4, 5, 31, 32, 106, 107 and 109; 13 transits measured"
  - label: Mid-transit
    value: "BJD_TDB 2459881.4099 ± 0.0036"
    dim: "The script's clock. A fit that includes Gaia gives 13.74012 d and 2459881.4058, which puts the transits of 2027 about 25 minutes earlier"
  - label: Depth
    value: "0.52 ± 0.08%"
    dim: "Mean loss of light within 0.75 h of mid-transit; a transit lasts about 1.75 h"
  - label: Radius
    value: "1.90 ± 0.17 Earth radii"
    dim: "Transit fit to our own light curve and Gaia, for a star of 0.235 solar radii; not part of the script"
  - label: Insolation
    value: "About 1.15 times Earth's (good to 10%)"
    dim: "Habitable zone of a 3,260 K star: 0.24 to 0.93 (conservative), 0.22 to 1.49 (optimistic); Kopparapu et al. 2014"
  - label: Signal strength
    value: "6.9 sigma"
    dim: "Thirteen transits together; 6.6 in the blind search"
  - label: False-positive probability
    value: "Not computed"
    dim: "Our judgment: about 8 in 10 that it is a planet"
  - label: Host star
    value: "G = 15.56, K = 11.80, 3,260 K, 0.235 solar radii, 0.205 solar masses, 65.6 pc"
    dim: "Gaia DR3 parallax; TESS Input Catalog v8"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Light change (%)"
    y_ref: 0
    series:
      - label: "Transits, 13 added up (15-minute steps)"
        points: [[-4, -0.05, 0.14], [-3.75, 0.34, 0.15], [-3.5, -0.20, 0.14], [-3.25, 0.02, 0.15], [-3, -0.11, 0.14], [-2.75, -0.15, 0.15], [-2.5, 0.07, 0.14], [-2.25, -0.32, 0.15], [-2, -0.11, 0.14], [-1.75, -0.06, 0.15], [-1.5, 0.15, 0.14], [-1.25, -0.04, 0.15], [-1, 0.12, 0.14], [-0.75, -0.11, 0.16], [-0.5, -0.73, 0.13], [-0.25, -1.09, 0.15], [0, -0.69, 0.14], [0.25, -0.39, 0.15], [0.5, -0.70, 0.14], [0.75, -0.03, 0.15], [1, -0.21, 0.14], [1.25, 0.07, 0.15], [1.5, 0.08, 0.13], [1.75, 0.02, 0.15], [2, 0.01, 0.14], [2.25, -0.00, 0.15], [2.5, 0.34, 0.14], [2.75, -0.01, 0.16], [3, -0.25, 0.14], [3.25, 0.24, 0.15], [3.5, 0.08, 0.14], [3.75, -0.12, 0.15], [4, 0.02, 0.14]]
      - label: "Halfway between transits, 13 added up"
        points: [[-4, -0.17, 0.16], [-3.75, 0.03, 0.16], [-3.5, 0.17, 0.16], [-3.25, -0.01, 0.17], [-3, -0.01, 0.16], [-2.75, -0.01, 0.17], [-2.5, -0.31, 0.16], [-2.25, 0.24, 0.16], [-2, 0.17, 0.16], [-1.75, -0.11, 0.17], [-1.5, -0.17, 0.17], [-1.25, -0.19, 0.16], [-1, -0.17, 0.16], [-0.75, 0.10, 0.16], [-0.5, -0.14, 0.16], [-0.25, 0.29, 0.16], [0, 0.16, 0.16], [0.25, 0.09, 0.16], [0.5, 0.10, 0.16], [0.75, 0.20, 0.16], [1, -0.16, 0.16], [1.25, -0.14, 0.16], [1.5, -0.51, 0.16], [1.75, -0.26, 0.17], [2, -0.04, 0.16], [2.25, 0.20, 0.16], [2.5, -0.05, 0.16], [2.75, -0.18, 0.16], [3, 0.28, 0.16], [3.25, -0.06, 0.16], [3.5, 0.27, 0.16], [3.75, 0.31, 0.16], [4, -0.09, 0.16]]
reproduce:
  command: "python3 findings/code/tic-44892284-temperate-planet-candidate/check_tic44892284.py"
  files:
    - path: findings/code/tic-44892284-temperate-planet-candidate/check_tic44892284.py
      label: Measurement from the raw TESS images, blind search and controls
    - path: findings/code/tic-44892284-temperate-planet-candidate/gaia_looks.csv
      label: The star's 152 Gaia DR4 G-band readings
    - path: findings/code/tic-44892284-temperate-planet-candidate/phase_fold.csv
      label: Points of the graph
    - path: findings/code/tic-44892284-temperate-planet-candidate/results.json
      label: Every number that the script prints
    - path: findings/code/tic-44892284-temperate-planet-candidate/comparison_stars.csv
      label: The same measurement on neighbouring red dwarfs, from the light curves of the first search (not made by the script)
  repo: null
  data_inputs: "TESScut images (13 x 13 pixels) of TIC 44892284, sectors 4, 5, 31, 32 and 106 to 109 (MAST), downloaded by the script"
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Franco Ranzoni, with Claude (Anthropic), from TESS full-frame images and Gaia DR4 epoch photometry"
  found_by: "Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up"
data:
  survey: "TESS; Gaia"
  release: "TESS full-frame images (sectors 4, 5, 31, 32, 106 to 109); light curves of TESS-SPOC, QLP and TARS; Gaia DR4 epoch photometry; Gaia DR3; TESS Input Catalog v8"
  usage_rules: "TESS data are public through the Mikulski Archive for Space Telescopes (MAST). Gaia data are free to use with credit to ESA/Gaia/DPAC. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."
known_check:
  date: "2026-12-29"
  sources: ["NASA Exoplanet Archive", "ExoFOP-TESS", "Gaia DR4 tables of planet candidates, double stars, eclipsing binaries and rotation", "VizieR", "942 planet-hunt deposits on Zenodo, June 2025 to 29 December 2026", "GitHub code search", "Skydex", "web search"]
  result: "No earlier report of this signal or of a planet candidate was found for this star. The only related entry is a rotation period of 8.74 d in Gaia DR4, which a TESS test on Skydex (gaia-dr4-rotation-periods-kepler-tess) does not support. One published search of M dwarfs (Carthy 2026, Zenodo 23339229) has the star on its target list, but its released results cover only stars brighter than T = 13; this one has T = 14.3. Not checked: SIMBAD, whose home site and copies were not reachable; a catalogue that lists SIMBAD names as of February 2023 (Maiz Apellaniz et al. 2023) has none for this star."
reported_to: "not yet"
---

## Plain-language summary

A small red star 214 light-years away seems to dim by about half a percent for under two hours every 13.74 days, as if a planet 1.9 times as wide as Earth passed in front of it. If the planet is real it gets a little more sunlight than Earth. At this size it is more likely wrapped in gas or deep water than rocky, and nothing here says whether anything could live there.

## Introduction

One TESS visit to a star this faint holds only a few noisy transits. We folded up to eight years of TESS images of 55,000 nearby red dwarfs on one clock for each star, and for 12,828 of them averaged our light curve with those of up to three other teams. This is the best signal of that second step that we could not find in any list.

## Methods

The attached script shares no code with that search. In the raw images of eight sectors it measures how far the light falls below a straight line through the hours before and after each moment. It tries every period from 2 to 20 days, also with the readings turned upside down, and compares the transits with the moments halfway between them, with 1,258 other start times and with 152 Gaia DR4 readings.

TESS circles the Earth in about 13.7 days, so a fault that returns every orbit could imitate this period. We therefore repeated the test without the readings less than a day from a break in observing, where stray light is worst, and measured hundreds of neighbouring red dwarfs in the same way.

## Results

The search puts 13.7402 days first at 6.6 sigma, but only just: 9.32 days reaches 6.4. Twelve of the 13 transits show some loss of light; the one of 13 November 2020 shows none. Gaia looked once in the middle of a predicted transit (17 November 2016, 0.91 ± 0.18% faint). Another low reading (18 December 2014, 0.71 ± 0.28%) falls at or just outside the edge of a transit, depending on the clock. Gaia's readings of this star normally scatter by 0.26%.

| Test | Result |
|---|---|
| Halfway between transits, 13 readings | -0.13 ± 0.08% (transits deeper by 5.9 sigma) |
| Strongest of 1,258 other start times | 4.8 sigma |
| Eight transits more than a day from any break in observing | 0.51 ± 0.09% (5.4 sigma), the same depth |
| 260 other red dwarfs on the same detectors, at the same moments | none above 2.4 sigma; 6.7 for this star |
| 315 neighbouring red dwarfs searched for dips at periods of 13.24 to 14.24 d | 1 as strong as this star; 2 to 7 in each of four other one-day ranges |
| Average of four teams' light curves, 14 transits | 7.6 sigma |
| Place of the dimming | within about 2" of the star; the only close neighbour in Gaia's list (22", G = 20.5) would have to lose 70% of its light |
| Shorter periods, down to 0.12 d | no dips |

## Discussion

The raw images alone do not prove the signal. Upside down, the same search finds up to 8.3 sigma, driven by sudden brightenings of up to 88% near breaks in observing in 2018 and 2020, most likely stray light. Without those stretches the upside-down search falls to 6.1 sigma, but five of the 13 transits are lost too, and other periods (4.49 d at 6.6 sigma) then rank higher. In our main light curve those rivals reach at most 5.0 sigma and 13.74 d reaches 6.9, each at its best clock.

Shuffled noise makes a signal as strong as the averaged one in about 7 of a million stars, or 0.09 times among 12,828. That is too optimistic here, because shuffling destroys faults tied to the TESS orbit: signals of this strength are about twice as common at 13.2 to 14.2 days as at 10 to 13 days. We computed no false-positive probability and have no spectra, radial velocities or high-resolution images. "About 8 in 10" is a judgment. A faint bound pair of eclipsing companions is not excluded.

The decisive test is one transit seen by another telescope, for example from eastern Australia on 28 January 2027 at about 13:05 UTC (± 0.4 h) or 16 October 2027 at about 14:35 UTC (± 0.5 h).
