---
id: tic-122332462-single-transit
name: "TIC 122332462"
batch_count: null
short_description: "One 4-hour, 0.5% dip from a nearby red dwarf, possibly a planet about 3.5 times Earth's size"
claim: "TESS recorded a single 0.5% dip lasting about 4 hours on the red dwarf TIC 122332462 at BTJD 3763.743; it is on the target star in the pixel data and is consistent with a transit by a planet of about 3.4 to 3.9 Earth radii, but only one event has been seen, so this is a candidate; it passed later noise tests that some false signals also pass."
claim_type: new discovery
status: candidate
kind: single-transit-exoplanet-candidate
uat:
  - Exoplanets
  - Transits
  - M dwarf stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-27"
viewer: data-plot
viewer_data:
  plot:
    mode: timeseries
    x_label: "Hours from BTJD 3763.743"
    y_label: "Brightness (%)"
    y_ref: 100
    series:
      - label: "TESS sector 90, half-hour medians"
        color: "#1d4ed8"
        style: points
        points:
        - [-12.65, 99.988, 0.06]
        - [-12.15, 99.937, 0.106]
        - [-11.65, 99.958, 0.064]
        - [-11.15, 99.9, 0.138]
        - [-10.65, 100.004, 0.059]
        - [-10.15, 99.878, 0.088]
        - [-9.65, 99.914, 0.069]
        - [-9.15, 100.07, 0.098]
        - [-8.65, 100.002, 0.102]
        - [-8.15, 99.885, 0.095]
        - [-7.65, 100.015, 0.051]
        - [-7.15, 99.924, 0.082]
        - [-6.65, 100.003, 0.091]
        - [-6.15, 99.963, 0.073]
        - [-5.65, 99.845, 0.1]
        - [-5.15, 99.965, 0.072]
        - [-4.65, 99.909, 0.083]
        - [-4.15, 99.947, 0.05]
        - [-3.65, 100.084, 0.098]
        - [-3.15, 100.003, 0.118]
        - [-2.65, 100.0, 0.083]
        - [-2.15, 99.703, 0.069]
        - [-1.65, 99.553, 0.089]
        - [-1.15, 99.492, 0.051]
        - [-0.65, 99.44, 0.084]
        - [-0.15, 99.568, 0.097]
        - [0.35, 99.485, 0.035]
        - [0.85, 99.39, 0.053]
        - [1.35, 99.393, 0.101]
        - [1.85, 99.836, 0.086]
        - [2.35, 99.817, 0.058]
        - [2.85, 99.868, 0.103]
        - [3.35, 99.991, 0.071]
        - [3.85, 99.99, 0.071]
        - [4.35, 100.06, 0.036]
        - [4.85, 99.955, 0.118]
        - [5.35, 99.931, 0.097]
        - [5.85, 100.012, 0.052]
        - [6.35, 100.026, 0.094]
        - [6.85, 100.033, 0.076]
        - [7.35, 100.083, 0.074]
        - [7.85, 100.029, 0.085]
        - [8.35, 100.056, 0.079]
        - [8.85, 100.023, 0.089]
        - [9.35, 100.095, 0.081]
        - [9.85, 99.878, 0.099]
        - [10.35, 100.052, 0.116]
        - [10.85, 100.139, 0.1]
        - [11.35, 99.935, 0.116]
        - [11.85, 99.961, 0.101]
        - [12.35, 100.014, 0.092]
        - [12.85, 99.832, 0.107]
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 133.45236
  dec_deg: -57.69347
  epoch_mjd: null
identifiers:
  - "TIC 122332462"
  - "Gaia DR4 5304326087074929536"
summary_rows:
  - label: "Noise tests"
    value: "Passed"
    dim: "also passed by 7 of 11 confirmed planets (one dip each) and by 3 of 11 false signals"
  - label: "Mid-time"
    value: "BTJD 3763.743 +- 0.006"
  - label: "Depth"
    value: "0.53 +- 0.05%"
    dim: "0.48% in a separate reduction from the raw pixels"
  - label: "Duration"
    value: "4.2 +- 0.4 h"
  - label: "Radius if a planet"
    value: "3.4 to 3.9 Earth radii"
    dim: "for a star of 0.47 solar radii"
  - label: "Period"
    value: "unknown, above about 46 d"
    dim: "shorter periods would have shown a second dip"
reproduce:
  command: null
  files:
    - path: findings/code/tic-122332462-single-transit/light_curve.csv
      label: "TESS light curve around the event, measured from the raw pixels"
  repo: null
  data_inputs: "TESS sector 90 full-frame images; Gaia DR4"
credit:
  observed_by: "NASA TESS mission"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "TESS"
  release: "Sector 90"
  usage_rules: "Public data from MAST"
known_check:
  date: "2026-12-27"
  sources:
    - "TOI and community TOI lists"
    - "ExoFOP-TESS"
    - "ADS/SciX full text by TIC and Gaia names"
    - "Gaia DR4"
    - "Skydex"
  result: "No earlier report found. SIMBAD (28 December 2026, within 60 arcsec, allowing for star motion) lists the star only as a high proper-motion star, with one paper, a Gaia catalogue. SDSS DR20 has no spectrum of it."
reported_to: "not yet"
---

## Plain-language summary
A nearby red dwarf dimmed by half a percent for about four hours and then went back to normal. A planet somewhat smaller than Neptune crossing the star would look like this, but it has been seen only once.

## Introduction
Planets with long orbits around small stars are hard to find because they cross so rarely. This star is about 55 parsecs away.

## Methods
I found the dip in a search of TESS light curves, then rebuilt the light curve from the raw pixels with my own aperture and background. As a control I measured the same box at 477 other times, and I checked where on the detector the missing light came from.

## Results
The dip is 0.48% deep at 10.8 sigma in the rebuilt light curve; the deepest of the 477 control boxes is 0.165%. The missing light is centred 0.23 +- 0.06 pixel (about 5 arcsec) from the star, the dip gets shallower as the aperture grows, and the background does not change. Gaia DR4 lists the star with RUWE 1.07, so there is no sign of a close companion.

### Noise tests, added 27 December 2026
These tests were run after the page went up, and the dip passes them. First, I checked whether the telescope itself caused the dip. In the same sector, 0.19% of 1,561 other red dwarfs showed a jump up or down at that moment, against a typical 0.45%, so the moment was quiet.

Then I measured the dip again from the raw pixels with one script, and ran the same script on single transits of confirmed planets and on false signals. The false signals are brightenings found by turning each light curve upside down, since a planet cannot make a star brighter. The table counts events of at least 8 sigma.

| Group | Events | Pass all checks |
|---|---|---|
| Confirmed planets, one transit each | 11 | 7 |
| Upside-down brightenings | 11 | 3 |
| This dip | 1 | passes |

Here the dip is 0.50% deep at 10.3 sigma and lies 0.24 pixel from the star. Its two halves match and the background is steady. The same single-dip search also flagged the known planet TOI-1231 b from one transit.

## Discussion
Because 3 of 11 false signals pass too, these tests rule out common errors but do not show that this is a planet. Some of the false signals may be stellar flares, which cannot cause a dip. The dip's shape does not separate a planet from a grazing stellar companion (chi-squared 473 for a flat-bottomed shape, 477 for a V). Gaia DR4 shows a G = 19.1 star 2.5 arcsec away, but it gives too little light to cause the dip even if it vanished. A G = 18.1 star about 7 arcsec away would have to fade by roughly half and is not fully excluded. No second event was seen in about 160 days of data. A second dip at the same depth, or radial velocities ruling out a stellar companion, would be the deciding test.
