---
id: j0916-3858-radio-brightening
name: "WISEA J091635.69−385820.6"
short_description: "A nearby galaxy that was silent in radio in the 1990s now shines more than 12 times brighter."
claim: "The galaxy WISEA J091635.69-385820.6 was not detected at 1.4 GHz by NVSS in 1993-1996 (1.26 ± 0.45 mJy/beam) and is a 33.0 mJy/beam source at 1.37 GHz in RACS-mid (January 2021), a rise of more than 12 times (3 sigma). It was still rising between April 2019 (21.1 mJy/beam) and April 2022 (33.8 mJy/beam) at 0.89 GHz. We found no earlier report of this brightening."
claim_type: new discovery
status: candidate
kind: radio-brightening-candidate
uat:
  - Radio transient sources
  - Extragalactic radio sources
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 139.14862
  dec_deg: -38.97237
  epoch_mjd: null
identifiers:
  - "WISEA J091635.69-385820.6"
  - "2MASX J09163574-3858202"
  - "VLASS1QLCIR J091635.71-385817.7"
summary_rows:
  - label: "1990s, 1.4 GHz"
    value: "1.26 ± 0.45 mJy/beam"
    dim: "NVSS map, 1993-1996, not detected; ceiling 2.6 mJy/beam (3 sigma)"
  - label: "1997-2003, 0.843 GHz"
    value: "4.3 ± 1.6 mJy/beam"
    dim: "SUMSS map, not detected at 3 sigma"
  - label: "April 2019, 0.8875 GHz"
    value: "21.1 ± 0.3 mJy/beam"
    dim: "RACS-low catalogue, peak; error without calibration"
  - label: "2019, 3 GHz"
    value: "27.4 ± 0.5 mJy"
    dim: "VLASS epoch 1.2 quick look, total; absolute scale uncertain by about 10%"
  - label: "January 2021, 1.3675 GHz"
    value: "33.0 ± 2.0 mJy/beam"
    dim: "RACS-mid catalogue, peak"
  - label: "January 2022, 1.6555 GHz"
    value: "36.8 ± 3.7 mJy/beam"
    dim: "RACS-high catalogue, peak"
  - label: "April 2022, 0.8875 GHz"
    value: "33.8 ± 2.4 mJy/beam"
    dim: "RACS-low second epoch catalogue, peak"
  - label: "Distance"
    value: "about 230 Mpc (z = 0.048)"
    dim: "Photometric redshift from infrared and optical colours; no spectrum yet"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy per beam)"
    y_ref: 0
    series:
      - label: "1990s to 2003, not detected (NVSS, SUMSS map values)"
        points: [[0.843, 4.25, 1.59], [1.4, 1.26, 0.45]]
      - label: "2019 (RACS-low catalogue peak, VLASS total)"
        points: [[0.8875, 21.061, 0.278], [3.0, 27.417, 0.51]]
      - label: "2021 to 2022 (RACS catalogue peaks)"
        points: [[0.8875, 33.76, 2.37], [1.3675, 33.017, 1.989], [1.6555, 36.839, 3.687]]
reproduce:
  command: "python findings/code/j0916-3858-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0916-3858-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, SUMSS, RACS-low and RACS-mid maps
    - path: findings/code/j0916-3858-radio-brightening/map_values.csv
      label: Values measured in the four maps
  repo: null
  data_inputs: "NVSS, SUMSS, RACS-low and RACS-mid HiPS maps (CDS); RACS catalogues (CASDA); VLASS catalogue (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), Molonglo Observatory (SUMSS), CSIRO ASKAP (RACS)"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, SUMSS, RACS, VLASS"
  release: "RACS-low DR1 and second epoch, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-28"
  sources: ["NED (object page and its 5 references)", "SciX/ADS", "OpenAlex full text (10 name forms)", "de Ruiter et al. 2026 (VAST Extragalactic DR1)", "Klare et al. 2026 (arXiv:2608.15711)", "Milliquas v8", "Skydex"]
  result: "NED lists the galaxy only through 2MASS, AllWISE and photometric redshift catalogues, and none of the sources describes a radio brightening. Its present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried that day."
reported_to: "not yet"
---

## Plain-language summary

This galaxy is, on cosmic scales, a neighbour: its light left about 700 million years ago. Radio telescopes saw nothing there in the 1990s, and today it is a clear radio source that kept growing until at least 2022. Something at its centre probably switched on, perhaps a jet of matter launched by its giant black hole.

## Introduction

A few dozen galaxies are known to have turned on in radio within decades. They may show jets just after launch, or the late glow of a star torn apart by a black hole. This one is close enough to be studied in detail, and it does not look like an active galaxy in the infrared.

## Methods

We compared the SUMSS maps (1997-2003) with the RACS-low maps (2019-2020) over the sky south of declination -30°, at nearly the same frequency, and kept sources that rose at least three times and that RACS-mid also shows. The search returned 29 sources, among them Supernova 1987A, which was not given as an input, and [RX J0136.9-3510](https://skydex.org/rx-j0136-3510-radio-brightening). We checked all 29 against RACS catalogues of two epochs. Most of the others were already detected in the old maps, are known radio sources, or have doubtful old maps. For this source we then measured the NVSS map, which has the same band as RACS-mid.

## Results

| Survey | Date | Frequency (GHz) | Brightness (mJy/beam) |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 1.26 ± 0.45 |
| SUMSS | 1997-2003 | 0.843 | 4.3 ± 1.6 |
| RACS-low | April 2019 | 0.8875 | 21.1 ± 0.3 |
| VLASS 1.2 (total) | 2019 | 3.0 | 27.4 ± 0.5 |
| RACS-mid | January 2021 | 1.3675 | 33.0 ± 2.0 |
| RACS-high | January 2022 | 1.6555 | 36.8 ± 3.7 |
| RACS-low, second epoch | April 2022 | 0.8875 | 33.8 ± 2.4 |

The RACS-mid position lies 0.4" from the galaxy's nucleus in Gaia, and the source is point-like in RACS-mid and RACS-high. At the photometric distance the present power is about 2 × 10²³ W/Hz at 1.4 GHz; in the 1990s it was below about 2 × 10²² W/Hz.

## Discussion

The data do not show when the source switched on, only that it happened between the 1990s and 2019. The power is far above that of ordinary radio supernovae, which leaves a new jet or a star torn apart by the black hole as the likelier explanations; these data cannot separate them. The infrared colour (W1-W2 = 0.04) is that of a normal galaxy, not of a bright active nucleus.

Three cautions. The distance is an estimate from colours and needs an optical spectrum. The VLASS quick-look catalogue lists the source as stretched north-south and 2.8" off, probably an image defect at this low declination, since the RACS surveys show a point on the nucleus. The galaxy lies 7° from the plane of the Milky Way, where scintillation is stronger; it could explain part of the change between 2019 and 2022, but not a rise of 12 times.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
