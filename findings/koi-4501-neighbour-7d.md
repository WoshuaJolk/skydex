---
id: koi-4501-neighbour-7d
name: "Star next to KOI-4501, 6.67 days"
short_description: "A faint star beside KOI-4501 loses 0.9% of its light every 6.67 days: a possible planet about as wide as Jupiter"
claim: "NASA rejected KOI-4501.01, a dip every 6.674 days, because the light is not lost on the star KOI-4501. NASA (Bryson and Morton 2017) and John Attard (Zenodo 23995426, 2026) had already placed it on the faint star Gaia DR3 2079562730240480896, 3.8 arcseconds away, and Attard noted that it is planet-sized there. We measured both stars separately in the Kepler pixels: the faint star loses about 0.9% of its light, and KOI-4501 loses none that we can measure. That makes it a possible planet about as wide as Jupiter, if the star is like the Sun. The main doubt: Gaia gives no distance for this star, so the object could also be a brown dwarf or a very small star."
claim_type: archival candidate
kind: exoplanet-candidate
uat:
- Exoplanet astronomy
- Transit photometry
- Exoplanet detection methods
moving: false
discoverer: "Nickolas Oberg (@obergnick)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 295.703618
  dec_deg: 43.901402
  epoch_mjd: null
identifiers:
- TIC 1881452166
- Gaia DR3 2079562730240480896
- KOI-4501.01
summary_rows:
- label: period
  value: "6.67411 d"
  dim: "±0.00009 d (NASA)"
- label: mid-dip
  value: "BJD_TDB 2454969.941"
  dim: "±0.012 d (NASA)"
- label: light lost
  value: "0.93 ± 0.05%"
  dim: "of this star's own light; for 3.6 ± 0.2 hours"
- label: size
  value: "about 11 Earth radii (9 to 13)"
  dim: "only if the star is like the Sun"
- label: mass
  value: "not measured"
- label: evidence
  value: "161 dips, 9.7 to 11.1 sigma"
  dim: "strongest of 500 other moments 2.7"
- label: main doubt
  value: "the star is hardly known"
  dim: "brown dwarf or very small star not excluded"
- label: star
  value: "G = 19.0"
  dim: "no usable distance in Gaia"
- label: next dips
  value: "4 January 2027, about 22:50 UT"
  dim: "then 11 January, about 15:00 UT; each ±2.1 hours"
viewer_data:
  plot:
    mode: phase
    x_label: Hours from mid-dip
    y_label: Brightness change (ppm)
    y_ref: 0
    series:
    - label: "Kepler, all dips together, light of both stars"
      points:
      - [-5.48, 22.0, 23.9]
      - [-4.97, 16.3, 28.7]
      - [-4.47, 4.7, 28.5]
      - [-3.97, 41.9, 25.2]
      - [-3.47, -21.5, 26.3]
      - [-2.97, 5.9, 26.7]
      - [-2.47, 15.5, 25.9]
      - [-1.97, -44.8, 26.0]
      - [-1.47, -119.6, 30.1]
      - [-0.97, -114.5, 28.2]
      - [-0.47, -140.8, 29.0]
      - [0.03, -178.0, 26.8]
      - [0.53, -136.5, 29.5]
      - [1.03, -132.5, 28.9]
      - [1.53, -84.8, 28.1]
      - [2.03, -22.2, 28.7]
      - [2.53, -12.0, 30.0]
      - [3.03, 3.4, 25.0]
      - [3.53, -8.8, 26.5]
      - [4.03, -38.1, 25.6]
      - [4.53, -1.5, 27.4]
      - [5.03, 57.9, 27.1]
reproduce:
  command: cd findings/code/koi-4501-neighbour-7d && python3 analyze.py
  files:
  - path: findings/code/koi-4501-neighbour-7d/analyze.py
    label: "Measures and folds the dips"
  - path: findings/code/koi-4501-neighbour-7d/light_around_dips.csv
    label: "Kepler light around every dip"
  - path: findings/code/koi-4501-neighbour-7d/results.json
    label: "Output of analyze.py"
  - path: findings/code/koi-4501-neighbour-7d/dips.csv
    label: "The dips, one by one"
  - path: findings/code/koi-4501-neighbour-7d/folded_light_curve.csv
    label: "Folded light curve shown in the graph"
  - path: findings/code/koi-4501-neighbour-7d/which_star.py
    label: "Full test: strength against other moments, and which star gets fainter"
  - path: findings/code/koi-4501-neighbour-7d/which_star.json
    label: "Its result"
  repo: null
  data_inputs: "Kepler long-cadence light curves and target pixel files of KIC 8109107, quarters 1 to 17 (MAST); Gaia DR3"
credit:
  observed_by: "NASA Kepler mission, ESA Gaia mission"
  measured_by: Nickolas Oberg with an AI-assisted search pipeline (Claude Code)
  found_by: "Signal: NASA Kepler pipeline. This star as its source: Bryson and Morton (2017). Planet size noted by John Attard (Zenodo 23995426). Measurement of the star in the pixels: Nickolas Oberg"
data:
  survey: Kepler
  release: "Public Kepler light curves and pixel files at MAST"
  usage_rules: Public NASA and ESA archive data
known_check:
  date: "2026-12-30"
  sources:
  - All KOI tables, the certified false positive table and NASA's table of positions
  - NASA ADS full text under eight names of both stars, arXiv, INSPIRE
  - SIMBAD papers on KOI-4501 by title, Planet Hunters forum
  - SkyDex, all reports and pull requests
  - Zenodo and GitHub, also inside published files
  - Kepler Bonus Survey, ExoFOP, AAVSO VSX, OpenOrbit
  - John Attard, Zenodo 23995426
  - Barnabás Kádár, Zenodo 24881174 (result files)
  result: "NASA lists KOI-4501.01 as a false positive because the dip is not on KOI-4501. Its table of positions (Bryson and Morton 2017) already points to a star that we identify as Gaia DR3 2079562730240480896. John Attard (Zenodo 23995426, November 2026) names the same star and calls the signal planet-sized on a neighbour, from positions and catalogue brightness. We found nobody who measured the dip on this star in the pixels, or who calls it a confirmed planet or an eclipsing binary (checked 30 December 2026)."
reported_to: "not yet"
---

## Plain-language summary
The Kepler space telescope watched the star KOI-4501 and saw a tiny dip in the light every 6.7 days. NASA rejected the signal, because the light is not lost on that star. NASA and John Attard had already pointed to a much fainter star right beside it, and Attard noted that the dip would be planet-sized there. We measured both stars separately in the original images. The faint star really loses almost 1% of its light each time, and the bright one loses none. If the faint star is like the Sun, the object in front of it is about as wide as Jupiter. But nobody knows how far away the star is. The object could also be a brown dwarf or a very small star.

## Introduction
This signal is not our discovery, and neither is the star it comes from. NASA's search found the dip and lists it as a false positive for KOI-4501 because of its offset ("CENT_UNRESOLVED_OFFSET", DR25). NASA's table of positions (Bryson and Morton 2017) gives a relative probability of 1.0 to a star that we identify with this one by its position. John Attard's dataset ([Zenodo 23995426](https://zenodo.org/records/23995426), November 2026) names the same star, Gaia DR3 2079562730240480896. From positions and catalogue brightness it estimates a dip of 0.62% and a body of 7 Earth radii, "planet-sized on a neighbour". It was not tested in the pixels there. We add that measurement. An automatic comparison of light curves by Barnabás Kádár ([Zenodo 24881174](https://zenodo.org/records/24881174), December 2026) names KOI-4501 itself as the source. The faint star is not among the stars compared there, so that test could not choose it.

## Methods
In every quarter we measured how much light each pixel loses during the dips. That pattern was fitted with images of all stars that Gaia lists nearby; the shape of the star images was measured in the same pixels. The noise comes from 120 other moments in each quarter. This was done twice, with separately written programs. The strength comes from comparing the dips with the same clock started at 500 other moments.

## Results
The first five rows are for the light of both stars together, in which the dip is only about 0.014% deep.

| Test | Result |
|---|---|
| Corrected light, first program | 135 ± 12 ppm, 11.1 sigma, 142 dips; 1,500 random orbits reach 4.4 at most |
| Corrected light, second program (files here) | 141 ± 14 ppm, 9.7 sigma, 161 dips |
| Raw light, second program | 141 ± 15 ppm, 9.5 sigma |
| Odd and even dips | 160 ± 20 and 121 ± 21 ppm |
| Half an orbit later | nothing (0.0 sigma) |
| Loss on the faint star itself, first program | 0.93 ± 0.05%, 147 dips, the same in all 14 quarters |
| Loss on the faint star itself, second program | 0.95 ± 0.05%, 161 dips, 14 quarters agree (chi2 16 for 13) |

An artificial dip of 0.93% on the faint star came back as 0.86 ± 0.04% in the first program.

**Which star.**

| Star | Distance | Share of its own light lost | Fit worse by (chi2) |
|---|---|---|---|
| This star, 19.0 mag | - | 0.95 ± 0.05% | 0 |
| KOI-4501, 15.1 mag | 3.8 arcsec | -0.0017 ± 0.0016% | 310 |
| Best other star, 19.7 mag | 13.0 arcsec | - | 385 |

The two shares come from a fit of both stars at once. The best free place for the dip is on the faint star, within half an arcsecond.

## Discussion
- **The star is hardly known.** Gaia gives no usable distance (parallax -0.19 ± 0.12 mas). The size of 11 Earth radii (9 to 13) assumes a star like the Sun, some 7,000 parsecs away. The length and shape of the dip fit such a star, but do not prove it.
- **It may not be a planet.** Brown dwarfs and the smallest stars are as wide as Jupiter. Only a mass could tell, and at 19th magnitude that is hardly possible today.
- **Two similar stars** that just graze each other every 13.35 days would also give dips like these. Odd and even dips agree within 1.3 sigma, which speaks against it but does not exclude it.
- **A hidden star** at the same place cannot be excluded either.
- **NASA's chance of 0.025% that it is not a planet** must not be used as support: it was calculated for the bright star KOI-4501.
