---
id: vela-glider
name: "The Vela Glider (candidate optical arc near SPICY 1992)"
short_description: "A faint wing of light in Vela persists after a survey model is subtracted."
claim: "A candidate optical arc overlaps SPICY 1992 in projection. Across a 25-arcsecond strip, the DECaPS2 i residual retains 29.8% of the original median contrast. The physical origin and any earlier recognition remain open."
claim_type: measurement
kind: candidate optical nebulosity
uat: ["Nebulae", "Interstellar medium", "Young stellar objects"]
moving: false
discoverer: "Tomi Blanchard (@Tomiblanchard)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: findings/assets/vela-glider/decaps2.webp
  cutout_label: "DECaPS2 i · north up, east left"
  cutouts:
    - src: findings/assets/vela-glider/decaps2.webp
      label: "DECaPS2 i"
    - src: findings/assets/vela-glider/decaps2-resid.webp
      label: "DECaPS2 i residual · separately stretched"
    - src: findings/assets/vela-glider/v.webp
      label: "ESO VPHAS+ DR4 i · separately stretched"
  fov_arcsec: 52
  scale_label: '10 arcsec'
  crosshair: true
coords:
  ra_deg: 133.932050
  dec_deg: -44.312997
identifiers: []
summary_rows:
  - label: "Measurement strip"
    value: "25 × 4 arcsec"
  - label: "SPICY 1992"
    value: "5.33 arcsec from midpoint"
  - label: "Residual contrast"
    value: "29.8% of original"
viewer_data:
  plot:
    mode: scatter
    x_label: "Offset west of midpoint (arcsec)"
    y_label: "DECaPS2 i contrast (native pixel units)"
    series:
      - label: "Image"
        points: [[-10, 0.01298072305507958], [-5, 0.021101415622979403], [0, 0.020832225418416783], [5, 0.016510984278284013], [10, 0.01400228391867131]]
      - label: "Residual"
        points: [[-10, 0.0017502201662864536], [-5, 0.007607990119140595], [0, 0.006305767773937987], [5, 0.005962584014923777], [10, 0.004823968454729766]]
reproduce:
  command: "python3 findings/code/vela-glider/analyze.py"
  files:
    - path: findings/code/vela-glider/analyze.py
      label: "Fetch six public survey layers, compare strips and render cutouts"
    - path: findings/code/vela-glider/measurements.csv
      label: "Native pixel contrasts, five segments east to west, field and star checks"
  data_inputs: "Run in a clean directory with Python 3.12, numpy, astropy, requests, scipy and Pillow. The script queries the Legacy Surveys viewer and CDS HiPS2FITS. FITS files are cached locally."
credit:
  observed_by: "DECaPS2/DOE/FNAL/DECam/CTIO/NOIRLab/NSF/AURA (Blanco 4 m), VPHAS+ (J. Drew and team, ESO VST/OmegaCAM), DSS2 (STScI, UK Schmidt Telescope)."
  measured_by: "OpenAI Codex performed the image analysis and checks at Tomi Blanchard’s request."
  found_by: "Tomi Blanchard (@Tomiblanchard) initiated the search. Codex selected this feature during an AI-assisted inspection of archival fields."
data:
  survey: "DECaPS2, VPHAS+, DSS2"
  release: "DECaPS2 i image, model and residual via Legacy Surveys viewer. ESO VPHAS+ DR4 i and DSS2 red and NIR via CDS HiPS2FITS."
  usage_rules: "Public survey data. Cutouts cropped, smoothed and stretched for display. ESO VPHAS+ credit ESO/VPHAS+ team, CC BY 4.0. DSS2 used for measurements only. Original survey terms apply to source data."
known_check:
  date: "2026-12-27"
  sources: ["SIMBAD snapshot (October 2026)", "VizieR and IPAC SPICY", "NASA/IPAC NED", "Dobashi 2011", "Magakian 2003", "HASH V/163", "PlanetaryNebulae.net", "OpenAlex", "Zenodo", "ExoFOP", "arXiv (partial)", "Skydex"]
  result: "Known sources include SPICY 1992 (2MASS J08554417-4418455), SPICY 1993 and DOBASHI 5412. NED returns WISEA J085544.18-441845.4, the AllWISE counterpart listed for SPICY 1992. NED physical type and redshift are blank. No explicit prior identification of this arc found in the material checked. OpenAlex and Zenodo text searches used coordinate fragments and source IDs with SPICY positive controls. Inspected ExoFOP TIC 30244230 and 30244235. ExoFOP coordinate input failed, some arXiv queries hit rate limits and live SIMBAD was unavailable. Used the SIMBAD snapshot and Gaia DR3 via VizieR. A retry of the live Gaia DR3 check returned no source within 15 arcsec of the midpoint. These checks cannot exclude prior recognition under other names or in figures."
reported_to: "not yet"
---

## Plain-language summary

A faint wing of light appears beside a bright spot in several pictures of Vela. We call it the Vela Glider informally and invite checks of whether the shape traces dust, blended stars or something else.

## Introduction

A visual search of [young-star candidate fields](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=II/360) led to this feature in [DECaPS2](https://arxiv.org/abs/2206.11909). [Kuhn et al.](https://arxiv.org/abs/2011.12961) catalogued the infrared source SPICY 1992 on the eastern half of the feature, 5.33″ from our measurement midpoint. The [Dobashi atlas](https://doi.org/10.1093/pasj/63.sp1.S1) also records a nearby dark cloud, DOBASHI 5412.

## Methods

After inspecting DECaPS2 and DSS2 red, we placed a 25″ × 4″ east–west strip across the bright portion and subtracted the average of two flanking medians 8″ north and south from its median. We fixed the strip before checking the DECaPS2 model residual and DSS2 near-infrared plate. We repeated the test on a grid spaced 30″ by 22″, excluding the target and any placement with missing pixels.

## Results

All five consecutive 5″ segments show positive contrast in every image below. The residual retains 29.8% of the original strip contrast, while the peak near Gaia DR3 5331600709943048576 retains 4.7% in a separate point-source check added after inspection.

| Image | Strip contrast | Control MAD | Controls at least as bright in contrast |
|---|---:|---:|---:|
| DECaPS2 i | 0.01753 | 0.00115 | 0/62 |
| DECaPS2 i residual | 0.00523 | 0.00034 | 0/62 |
| VPHAS+ i | 0.986 | 0.284 | 7/161 |
| DSS2 red | 406.25 | 56.125 | 2/164 |
| DSS2 near-infrared | 192.75 | 51.25 | 2/164 |

Units differ by layer. Median absolute deviation (MAD) describes local variation. Visual selection precludes a false-alarm probability from these ranks.

## Discussion

The survey model reproduces much of the structure, and residuals can include imperfect stellar fits or background structure. The [NED match](https://ned.ipac.caltech.edu/byname?objname=WISEA%20J085544.18-441845.4) corresponds to the known infrared source. Neither physical association with SPICY 1992 nor a distinct new nebula is established. A useful next test would fit stellar profiles in independent higher-resolution exposures and examine whether diffuse light remains between resolved sources.

## Corrections

2026-12-27 — Updated the author display name to Tomi Blanchard. The analysis credits still describe the AI assistance. The measurements and interpretation are unchanged.
