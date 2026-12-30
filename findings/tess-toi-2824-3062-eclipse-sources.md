---
id: tess-toi-2824-3062-eclipse-sources
name: TOI-2824.01
batch_count: 2
short_description: "Light lost during two possible planetary transits appears to come from neighboring stars eclipsing each other."
claim: "Eight TESS sectors and resolved Gaia and ZTF photometry favor TIC 128135101 as the main source of the 2.215457 d dips near TOI-2824.01. Eight of nine sectors support the prior association of the 4.865036 d dips near TOI-3062.01 with TIC 463343277."
claim_type: recovery
kind: eclipsing-binary
uat: ["Eclipsing binary stars", "Variable stars"]
status: candidate
moving: false
discoverer: "David Hodge (@davidhodge)"
github: ["davidhodge"]
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 50
  survey: auto
coords:
  ra_deg: 117.6801597
  dec_deg: -28.3216591
identifiers: ["TOI-2824.01", "TIC 128135100", "Gaia DR3 5600624576470646016"]
summary_rows:
  - label: "Western binary near TOI-2824"
    value: "TIC 128135101, 5.5 arcsec away"
  - label: "TESS sectors favoring it"
    value: "8 out of 8"
  - label: "ZTF brightness loss"
    value: "About 10% relative to comparison stars"
credit:
  observed_by: "NASA TESS, Gaia and DPAC, ZTF"
  measured_by: "David Hodge using Skyhunt with OpenAI Codex"
  found_by: "TESS Objects of Interest and known Gaia eclipsing binaries. Santa Cruz Carrión (2026) previously associated the TOI-3062 signal with TIC 463343277. Source checks by David Hodge with OpenAI Codex."
data:
  survey: "TESS, ESA Gaia DR4 epoch photometry and ZTF"
  release: "Public TESS sectors 7–111 as listed, Gaia DR4 G and ZTF g and r"
  usage_rules: "Derived measurements of public survey data. Source references and selection details are attached."
known_check:
  date: "2026-12-30"
  sources:
    - "NASA Exoplanet Archive TOI table, ExoFOP-TESS, SPOC validation reports, TESS Input Catalog, SIMBAD and VizieR"
    - "Gaia DR3 and DR4, AAVSO VSX, ZTF, Skydex, arXiv, OpenAlex and Zenodo"
    - "Santa Cruz Carrión 2026 v5 and associated catalog, DOI 10.5281/zenodo.25446210"
  result: "The TOIs and nearby binaries are known. The prior model left TOI-2824 ambiguous and ranked a different neighbor first. It already identified the same neighbor at TOI-3062. This comparison concerns the origin of the dominant observed dips."
reported_to: "not yet"
reproduce:
  command: "python3 -B findings/code/tess-toi-2824-3062-eclipse-sources/verify.py"
  files:
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/eclipse.csv
      label: The numbers in the chart
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/catalog.csv
      label: "Both fields, identifiers and ephemerides"
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/README.md
      label: "Methods, prior work and observation credits"
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/verify.py
      label: "Recheck relative fading and sector counts"
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/positions.csv
      label: "TESS locations and sensitivity checks in 17 sectors"
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/gaia2824.csv
      label: "TOI-2824 differential G measurements"
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/ztf2824.csv
      label: "TOI-2824 matched ground measurements"
    - path: findings/code/tess-toi-2824-3062-eclipse-sources/gaia3062.csv
      label: "TOI-3062 differential G measurements"
  data_inputs: "Reduced observations and timing models included. Requires Python 3 and NumPy."
viewer_data:
  plot:
    made_from: {"file": "findings/code/tess-toi-2824-3062-eclipse-sources/eclipse.csv", "x": "hours", "y": ["west", "target"]}
    mode: "scatter"
    x_label: "Hours from predicted mid-eclipse"
    y_label: "Fading relative to southern star (mmag)"
    series:
      - label: "Western binary"
        style: points
        points:
          [[-9.688, -19.44], [-9.668, 1.82], [-8.914, -18.36], [-8.47, -2.98], [-7.911, 2.26], [-7.892, 7.07], [-7.641, -6.37], [-5.865, 6.5],
           [-4.686, 13.3], [-4.34, -6.33], [-4.059, 7], [-3.683, 6.37], [-3.085, 4.68], [-2.758, 9.31], [-1.637, 78.07], [-0.14, 109.74],
           [0.139, 105.57], [0.169, 101.27], [0.428, 124.68], [0.879, 110.53], [1.142, 100.84], [1.471, 69.31], [1.636, 73.13], [2.204, -37.75],
           [2.512, 20.26], [2.595, 16.01], [3.086, -7.47], [3.437, 3.77], [4.862, -0.99], [5.158, -5.23], [5.488, 7.59], [5.673, -25.07],
           [5.844, -1.54], [5.864, -8.84], [6.002, 6.01], [6.432, 6.04], [6.934, -1.37], [7.619, -0.37], [7.64, -4.42], [7.665, 1.37],
           [8.516, -6.06], [8.63, 12.32], [9.44, 2.59]]
      - label: "TOI-2824"
        style: points
        points:
          [[-9.688, -31.32], [-9.668, -8.68], [-8.914, 14.44], [-8.47, -2.47], [-7.911, -25.49], [-7.892, -4.93], [-7.641, -2.05], [-5.865, 6.77],
           [-4.686, 24.2], [-4.34, 13.39], [-4.059, -3.16], [-3.683, -7.8], [-3.085, -12.59], [-2.758, -14.57], [-1.637, 5.54], [-0.14, -2.92],
           [0.139, 1.66], [0.169, -19.75], [0.428, 10.21], [0.879, 15.84], [1.142, -5.33], [1.471, -14.88], [1.636, 3.22], [2.204, 3.2],
           [2.512, -1.4], [2.595, -12.09], [3.086, -18.3], [3.437, 24.55], [4.862, -7.78], [5.158, -3.43], [5.488, 5.27], [5.673, 19.11],
           [5.844, -4.07], [5.864, -6.56], [6.002, -5.25], [6.432, -3.47], [6.934, 2], [7.619, -6.76], [7.64, -17.03], [7.665, 18.39],
           [8.516, -1.91], [8.63, 24.55], [9.44, 27.94]]
---

## Plain-language summary

Two stars can be close enough on the sky for TESS to record their light together. In two searches for planets, most of the apparent transit signal may come from a neighboring pair of stars eclipsing each other.

## Introduction

[Santa Cruz Carrión (2026)](https://doi.org/10.5281/zenodo.25446210) left [TOI-2824.01](https://exofop.ipac.caltech.edu/tess/target.php?id=128135100) ambiguous, ranking the southern star TIC 128135105 first among possible contaminating neighbors. A [known eclipsing binary](https://vsx.aavso.org/index.php?view=detail.top&oid=3592144) lies 5.5 arcsec west of the target. For [TOI-3062.01](https://exofop.ipac.caltech.edu/tess/target.php?id=463343283), that study already identified a plausible binary 6.1 arcsec northeast.

## Methods

I fitted repeating eclipse profiles in TESS photometry and measured the position of the missing light separately in each sector. I then tested those times in resolved [Gaia G](https://gea.esac.esa.int/archive/) visits, plus matched [ZTF g and r](https://irsa.ipac.caltech.edu/Missions/ztf.html) exposures for TOI-2824. The plot shows the western star and the target relative to the same southern comparison star, with positive changes indicating fading.

## Results

| Field | Candidate source of dips | Fitted period | Sectors closer to binary |
| --- | --- | --- | --- |
| TOI-2824.01 | TIC 128135101 | 2.215457 d | 8 of 8 |
| TOI-3062.01 | TIC 463343277 | 4.865036 d | 8 of 9 |

Among 122 Gaia visits covering all three stars near TOI-2824, the western binary fades by 107 ± 4 millimagnitudes relative to the southern star, while the target changes by −2 ± 5. In 124 matched ZTF exposures, the western star fades by 111 ± 18 millimagnitudes relative to the mean of the others. Near TOI-3062, seven Gaia pairs sample five predicted eclipses and the northeast neighbor fades relative to the target in all five cycles.

## Discussion

The uncertainties measure sensitivity to leaving out one night at a time. A stricter Gaia quality cut retains only one in-eclipse pair for TOI-2824 and two for TOI-3062, where sector 99 also favors the target. Both objects remain planet candidates in the [NASA archive](https://exoplanetarchive.ipac.caltech.edu/). Resolved primary-eclipse photometry could measure the dilution and test for a smaller transit on either target.
