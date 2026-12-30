---
id: j0753-4541-radio-brightening
name: "WISEA J075327.11+454126.0"
short_description: "A distant galaxy with an active nucleus is now about 6 times brighter in radio than in the FIRST survey."
claim: "The galaxy WISEA J075327.11+454126.0 gives 1.68 ± 0.18 mJy/beam at 1.4 GHz in the FIRST survey and is absent from the NVSS catalogue (1993-1996). RACS-mid shows it at 9.9 ± 0.7 mJy at 1.37 GHz in February 2021, a rise of about 6 times and at least 3.6 times (3 sigma). VLASS also shows it at 10.1 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
claim_type: new discovery
status: candidate
kind: radio-brightening-candidate
uat:
  - Radio transient sources
  - Extragalactic radio sources
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 118.3629168
  dec_deg: 45.6906107
  epoch_mjd: null
identifiers:
  - "WISEA J075327.11+454126.0"
  - "SDSS J075327.10+454125.7"
  - "FIRST J075327.1+454125"
  - "VLASS1QLCIR J075327.10+454126.1"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "below 2.7 mJy"
    dim: "Not in the NVSS catalogue; the map gives 1.3 ± 0.5 mJy, limit is 3 sigma above it"
  - label: "FIRST survey (1993-2011), 1.4 GHz"
    value: "1.68 ± 0.18 mJy/beam"
    dim: "FIRST catalogue, peak; error is the local noise. Total is 1.02 mJy; the day was not looked up"
  - label: "2017-2019, 3 GHz"
    value: "10.1 ± 0.3 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "8 February 2021, 1.3675 GHz"
    value: "9.9 ± 0.7 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "z of about 0.8, estimated"
    dim: "From colours (Duncan 2022: 0.79 ± 0.08); no spectrum found"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS map value)"
        points: [[1.4, 1.27, 0.48]]
      - label: "1993-2011 (FIRST peak)"
        points: [[1.4, 1.68, 0.18]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 10.119, 0.263]]
      - label: "2021 to 2022 (RACS-mid and RACS-high totals)"
        points: [[1.3675, 9.89, 0.66], [1.6555, 7.75, 0.85]]
reproduce:
  command: "python findings/code/j0753-4541-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0753-4541-radio-brightening/check_radio.py
      label: Measures the position in the NVSS and RACS-mid maps
    - path: findings/code/j0753-4541-radio-brightening/map_values.csv
      label: Values measured in the two maps
  repo: null
  data_inputs: "NVSS and RACS-mid HiPS maps (CDS); NVSS, FIRST, RACS, VLASS, AllWISE and SDSS DR16 catalogues and the Legacy Surveys photometric redshifts of Duncan 2022 (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, FIRST, VLASS), CSIRO ASKAP (RACS), WISE, SDSS, DESI Legacy Imaging Surveys"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, FIRST, RACS, VLASS, WISE, SDSS, Legacy Surveys"
  release: "RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (4 name forms)", "Milliquas (VizieR VII/294, 15 arcsec)", "Nyland et al. (arXiv:2011.08872), sample table", "Kunert-Bajraszewska et al. (arXiv:2412.07702), sample table", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. NED has two references for the object, but the reference list could not be opened. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. Other published lists of sources that turned on in VLASS were searched by name only through OpenAlex, and their full tables were not read for this object. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

This is a faint and distant galaxy. In an older radio survey it was barely visible. By 2021 it was about 6 times brighter. Its infrared colour is typical of a giant black hole that is swallowing gas at the centre of the galaxy. That black hole may have launched a new jet or had a strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 28 other bright, isolated sources (above 25 mJy, within 1.2°) have a median RACS-mid to NVSS ratio of 1.01, with a scatter of 0.07, and none is above 1.32. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | below 2.7 mJy |
| FIRST | 1993-2011 | 1.4 | 1.68 ± 0.18 mJy/beam (peak) |
| VLASS epoch 1 | 2017-2019 | 3.0 | 10.1 ± 0.3 mJy |
| RACS-mid | 8 February 2021 | 1.3675 | 9.9 ± 0.7 mJy |
| RACS-high | 2021-2022 | 1.6555 | 7.8 ± 0.9 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

The FIRST catalogue gives a total of 1.02 mJy, below its peak, as happens with faint point sources. We compare with the peak, which is the larger value.

The VLASS position lies 0.2" from an AllWISE object (W1 = 15.60, W2 = 14.65) and 0.3" from a galaxy in SDSS (g = 22.2, r = 20.6, i = 19.7, z = 19.1). The Legacy Surveys also fit it with a galaxy profile. Its colours suggest a redshift of 0.79 ± 0.08. Its infrared colour, W1 - W2 = 0.95, is typical of an active nucleus. Gaia has nothing within 5", and the ROSAT catalogue 2RXS has nothing within 1'. The RACS-mid position is 2.5" from the VLASS one, almost all in declination. The other bright sources of the field show the same shift against NVSS, so it comes from the survey.

## Discussion

The brightness is similar at 1.37 and at 3 GHz, which is typical of compact sources. The surveys were taken on different dates, though, and RACS-low does not cover this declination, so the shape of the spectrum is not well known.

Cautions. There is no optical spectrum, so the distance is an estimate from colours. The FIRST survey is sharper than RACS and could miss extended emission, but the NVSS map, which is blurrier than RACS, also shows no source, and VLASS sees a compact one. An active nucleus can vary strongly by itself, so a flare is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
