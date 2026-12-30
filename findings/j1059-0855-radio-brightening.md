---
id: j1059-0855-radio-brightening
name: "WISEA J105938.29-085538.4"
short_description: "A distant galaxy that was barely visible in radio in the 1990s is now about 6 times brighter."
claim: "The galaxy WISEA J105938.29-085538.4 has near it a faint source of 2.6 ± 0.4 mJy at 1.4 GHz in NVSS (1993-1996) and gives 15.2 ± 1.0 mJy at 1.37 GHz in RACS-mid (January 2021), a rise of about 6 times and at least 3.2 times (3 sigma). VLASS also shows it at 18.3 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 164.9096526
  dec_deg: -8.9272146
  epoch_mjd: null
identifiers:
  - "WISEA J105938.29-085538.4"
  - "NVSS J105938-085552"
  - "VLASS1QLCIR J105938.31-085537.9"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "2.6 ± 0.4 mJy"
    dim: "NVSS catalogue, faint detection"
  - label: "2017-2019, 3 GHz"
    value: "18.3 ± 0.2 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "2 May 2020, 0.8875 GHz"
    value: "8.8 ± 1.3 mJy"
    dim: "RACS-low catalogue, total"
  - label: "17 January 2021, 1.3675 GHz"
    value: "15.2 ± 1.0 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "z of about 0.8, uncertain"
    dim: "Estimated from colours (Duncan 2022: 0.79 ± 0.06, flagged as less reliable); no spectrum found"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS)"
        points: [[1.4, 2.6, 0.4]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 18.289, 0.249]]
      - label: "2020 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 8.816, 1.274], [1.3675, 15.2, 0.96], [1.6555, 14.6, 1.5]]
reproduce:
  command: "python findings/code/j1059-0855-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j1059-0855-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j1059-0855-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS, RACS, VLASS, AllWISE and Pan-STARRS DR1 catalogues and the Legacy Surveys photometric redshifts of Duncan 2022 (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), WISE, Pan-STARRS, DESI Legacy Imaging Surveys"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, WISE, Pan-STARRS, Legacy Surveys"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (4 name forms)", "Milliquas (VizieR VII/294, 15 arcsec)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. NED has one reference for the object, but the reference list could not be opened. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. The published lists of sources that turned on in VLASS were searched by name only through OpenAlex, and their full tables were not read for this object. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

This is a faint and distant galaxy. In the 1990s it was barely visible to radio telescopes. By 2021 it was about 6 times brighter. The most likely cause is the giant black hole at its centre, which may have launched a new jet or had a strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 72 other bright sources (above 20 mJy, within 1.5° in each coordinate) have a median RACS-mid to NVSS ratio of 1.01, with a scatter of 0.05, and none is above 1.23. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 2.6 ± 0.4 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 18.3 ± 0.2 mJy |
| RACS-low | 2 May 2020 | 0.8875 | 8.8 ± 1.3 mJy |
| RACS-mid | 17 January 2021 | 1.3675 | 15.2 ± 1.0 mJy |
| RACS-high | 2021-2022 | 1.6555 | 14.6 ± 1.5 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

The VLASS position lies 0.6" from an AllWISE object (W1 = 15.28, W2 = 14.88) and 0.4" from a Pan-STARRS object with i = 20.6 and z = 19.8 (Kron magnitudes). The object is extended: it is 0.7 magnitudes brighter in the Kron than in the point-source magnitude, and the Legacy Surveys fit it with a galaxy profile. Its colours suggest a redshift of 0.79 ± 0.06, but the catalogue flags this value as less reliable. Its infrared colour, W1 - W2 = 0.40, does not by itself show an active nucleus. Gaia has nothing within 5", and the ROSAT catalogue 2RXS has nothing within 1'.

## Discussion

The emission is weaker at 0.89 GHz than at 1.37 GHz. This is typical of very compact sources, whose own matter or surrounding gas absorbs the low frequencies, as in young jets. The surveys were taken on different dates, though, so part of the difference may be real change with time.

Cautions. There is no optical spectrum, so the distance is uncertain and we cannot say with confidence how powerful the source is. The NVSS catalogue position is 15" from the galaxy, which is not unusual for so faint a source. If the old source were another object, the rise would be larger. An active nucleus can vary strongly by itself, so a flare is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
