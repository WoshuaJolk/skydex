---
id: tess-toi-4844-source-and-depth
name: TOI-4844.01
short_description: "A bright neighbor helps explain a surprisingly shallow TESS dip."
claim: "Five TESS sectors favor the position of TIC 143994382 over two cataloged neighbors for the 4.5425-day dips. The Sector 110 aperture appears to collect about 29% of its light from the target, compared with 99.4% in the file header."
claim_type: recovery
kind: exoplanet
uat: ["Exoplanets", "Photometry"]
status: candidate
moving: false
discoverer: "David Hodge (@davidhodge)"
github: ["davidhodge"]
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 125
  survey: auto
coords:
  ra_deg: 119.174735
  dec_deg: -42.963073
identifiers: ["TOI-4844.01", "TIC 143994382", "Gaia DR3 5533824537794181504"]
summary_rows:
  - label: "Dips favoring the target position"
    value: "25 of 25 in the main fit"
  - label: "Sector 110 target share"
    value: "29.0% estimated, 99.4% in the file"
  - label: "Bright neighbor"
    value: "TIC 143848899, 45.7 arcsec west"
credit:
  observed_by: "NASA TESS"
  measured_by: "David Hodge using Skyhunt with OpenAI Codex"
  found_by: "The TESS project identified TOI-4844.01. Santa Cruz Carrión (2026) ranked possible hosts. This contribution checks the source and dilution using two-minute data."
data:
  survey: "TESS SPOC, TESS Input Catalog and Gaia"
  release: "TESS sectors 61, 62, 88, 89 and 110, public light curves, target pixels, validation reports and instrument models. Public Gaia DR4 positions."
  usage_rules: "Derived measurements only. Sources, attributions and selections are included with the analysis."
known_check:
  date: "2026-12-30"
  sources:
    - "NASA Exoplanet Archive TOI table, ExoFOP-TESS, TESS SPOC validation reports, TESS Input Catalog and Gaia DR4"
    - "SIMBAD, arXiv, OpenAlex and Skydex"
    - "Santa Cruz Carrión 2026, v5 and accompanying catalog, DOI 10.5281/zenodo.25446210"
  result: "Known planet candidate. Ground observations already support a dip near the target. A two-sector screening catalog flags the assignment as uncertain and lists TIC 143994379 as its top neighbor. This analysis compares the three positions and checks the Sector 110 light fraction."
reported_to: "not yet"
reproduce:
  command: "python3 -B findings/code/tess-toi-4844-source-and-depth/verify.py"
  files:
    - path: findings/code/tess-toi-4844-source-and-depth/light-share.csv
      label: The numbers in the chart
    - path: findings/code/tess-toi-4844-source-and-depth/README.md
      label: "Method, limitations, credits and links"
    - path: findings/code/tess-toi-4844-source-and-depth/verify.py
      label: "Repeat the primary fits offline"
    - path: findings/code/tess-toi-4844-source-and-depth/sectors.csv
      label: "Header values and fitted depths"
    - path: findings/code/tess-toi-4844-source-and-depth/apertures.csv
      label: "Catalog light entering each aperture"
    - path: findings/code/tess-toi-4844-source-and-depth/profiles.csv
      label: "Shape of each of three possible sources"
    - path: findings/code/tess-toi-4844-source-and-depth/dimming.csv
      label: "Loss of light per pixel and event"
    - path: findings/code/tess-toi-4844-source-and-depth/windows.csv
      label: "Unnormalized light lost during each dip"
    - path: findings/code/tess-toi-4844-source-and-depth/sensitivity.csv
      label: "Dependence on weighting, pointing and response model"
    - path: findings/code/tess-toi-4844-source-and-depth/inputs.csv
      label: "Source products and SHA-256 checksums"
  data_inputs: "Python 3.9 or newer with the standard library. The primary test includes its reduced inputs."
viewer_data:
  plot:
    made_from: {"file": "findings/code/tess-toi-4844-source-and-depth/light-share.csv", "x": "sector", "y": ["file_percent", "field_percent"]}
    mode: "scatter"
    x_label: "TESS sector"
    y_label: "Aperture light from the target (%)"
    series:
      - label: "File header"
        style: points
        points:
          [[61, 45.15], [62, 31.43], [88, 36.02], [89, 34.17], [110, 99.43]]
      - label: "Catalog and camera model"
        style: points
        points:
          [[61, 44.39], [62, 30.45], [88, 35.33], [89, 34.8], [110, 29]]
---

## Plain-language summary

TESS measures several stars together here. Which star dims, and how much of the total light comes from it? The missing light lines up with the listed target. In Sector 110 a bright star to the west appears to supply about two thirds of the steady light. Counting that extra light as part of the target would make its dip look much smaller.

## Introduction

[TOI-4844.01](https://exofop.ipac.caltech.edu/tess/target.php?id=143994382) is a known planet candidate. In 2022, a PEST observation through a small aperture recorded a dip of roughly 1.3%. A subsequent [catalog by Santa Cruz Carrión](https://doi.org/10.5281/zenodo.25446210) placed the candidate in its low-score, uncorroborated group. Its highest-ranked alternative was TIC 143994379, 28.1 arcseconds east of the target. The brighter western star is a separate object.

## Methods

I used a fixed period and epoch from the combined TESS fit through Sector 96. For each usable event I subtracted the observed light during the dip from a prediction based on the surrounding images. I compared the resulting pattern with the TESS response at the three positions. Separately, I projected the light of 65 catalog entries into each sector's aperture using their TESS magnitudes and the camera model. The plot compares this estimated target fraction with the CROWDSAP value in each file.

## Results

- The target position fit best in all five sectors and in all 25 individual events under the main weighting. Each sector still favored the target after removing any one event. Giving every pixel equal weight changed the ranking in some tests of three individual events.
- The estimated fraction of light from the target agreed with the file to within one percentage point in Sectors 61, 62, 88 and 89. In Sector 110 the model gave 29.0% from the target and 65.4% from the western star. The [Sector 110 light curve](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/tess2026304202459-s0110-0000000143994382-0312-s_lc.fits) lists 99.4% from the target.
- TESS validation fits gave depths of 1.14% to 1.26% in the earlier sectors and 0.335% in Sector 110. Dividing the observed aperture loss by the estimated fraction of the target's own light captured gave 17.4 to 20.4 electrons per second across all five sectors, including 19.5 in Sector 110.

## Discussion

The change in the [crowding correction](https://heasarc.gsfc.nasa.gov/docs/tess/UnderstandingCrowdingv2.html) can explain much of the apparent depth change. The 29% estimate depends on the instrument model and catalog. I would check the Sector 110 normalization before using that depth to infer a radius. These data cannot separate very close blends, identify the cause of the dip or confirm a planet.
