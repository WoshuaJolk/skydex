---
id: j2321-0342-radio-brightening
name: "WISEA J232119.76-034241.8"
short_description: "A probable quasar brightened about 8 times in radio since the 1990s; most of the rise had happened by 2011."
claim: "The object WISEA J232119.76-034241.8, a probable quasar, was a faint source of 2.1 ± 0.4 mJy at 1.4 GHz in NVSS (1993-1996). FIRST shows 15.3 mJy at the same frequency in April 2011, and RACS-mid gives 17.8 ± 1.2 mJy at 1.37 GHz in December 2020: a rise of about 8 times, at least 4.3 times (3 sigma). VLASS shows 28.6 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 350.3324037
  dec_deg: -3.7116053
  epoch_mjd: null
identifiers:
  - "WISEA J232119.76-034241.8"
  - "NVSS J232119-034245"
  - "FIRST J232119.7-034241"
  - "VLASS1QLCIR J232119.78-034241.5"
  - "Gaia DR3 2634412371044969984"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "2.1 ± 0.4 mJy"
    dim: "NVSS catalogue, faint detection"
  - label: "16 April 2011, 1.4 GHz"
    value: "15.3 ± 0.8 mJy"
    dim: "FIRST catalogue, total; error is the 5% uncertainty of the scale"
  - label: "2017-2019, 3 GHz"
    value: "28.6 ± 0.2 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "29 April 2019, 0.8875 GHz"
    value: "10.6 ± 1.4 mJy"
    dim: "RACS-low catalogue, total"
  - label: "28 December 2020, 1.3675 GHz"
    value: "17.8 ± 1.2 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "unknown"
    dim: "No redshift found; star-like in Pan-STARRS (r = 19.0), no motion in Gaia, quasar-like in WISE"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS)"
        points: [[1.4, 2.1, 0.4]]
      - label: "2011 (FIRST total)"
        points: [[1.4, 15.26, 0.76]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 28.56, 0.245]]
      - label: "2019 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 10.598, 1.378], [1.3675, 17.8, 1.2], [1.6555, 21.4, 2.2]]
reproduce:
  command: "python findings/code/j2321-0342-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j2321-0342-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j2321-0342-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS and FIRST catalogues (HEASARC); RACS, VLASS and Pan-STARRS catalogues (VizieR); Gaia DR3 (ESA archive); AllWISE (IRSA)"
credit:
  observed_by: "NRAO VLA (NVSS, FIRST, VLASS), CSIRO ASKAP (RACS), Pan-STARRS, ESA Gaia, WISE"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, FIRST, RACS, VLASS, Pan-STARRS, Gaia, WISE"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (6 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Nyland et al. (arXiv:2011.08872)", "Deller & Middelberg (arXiv:1310.8191)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. NED counts three references for the object, but its reference list could not be opened. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. Later VLASS epochs, the full list of 3 GHz variables between the first two VLASS epochs (arXiv:2508.00976) and the full tables of Klare et al. (arXiv:2608.15711) could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

In the 1990s this object was a faint radio source. By 2011 it was about 7 times brighter, and by 2020 about 8 times. In visible light it looks like a star, but it does not move and its infrared colour is that of a quasar: a very distant galaxy whose central black hole is feeding. The black hole may have launched a new jet or had a long, strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 53 other bright sources have a median RACS-mid to NVSS ratio of 1.00, with a scatter of 0.07, and none is above 1.36. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 2.1 ± 0.4 mJy |
| FIRST | April 2011 (mean date) | 1.4 | 15.3 ± 0.8 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 28.6 ± 0.2 mJy |
| RACS-low | 29 April 2019 | 0.8875 | 10.6 ± 1.4 mJy |
| RACS-mid | 28 December 2020 | 1.3675 | 17.8 ± 1.2 mJy |
| RACS-high | 2021-2022 | 1.6555 | 21.4 ± 2.2 mJy |

Where the exact day is not known, the survey range is given. The FIRST error is the 5% uncertainty of its scale. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

A Pan-STARRS and Gaia object lies 0.3" from the VLASS position (g = 19.4, r = 19.0, i = 18.9, z = 18.8). It looks like a point. Gaia finds no parallax (-0.34 ± 0.31 mas) and no proper motion (0.27 ± 0.34 and -0.26 ± 0.30 mas per year). Its WISE colour, W1 - W2 = 1.09, is typical of quasars.

## Discussion

FIRST places most of the rise before April 2011, so the source has stayed bright for at least a decade. A single short flare does not fit this easily. The brightness also grows steadily with frequency, from 10.6 mJy at 0.89 GHz to 28.6 mJy at 3 GHz, although not on one date. This is typical of very compact sources, whose own matter or surrounding gas absorbs the low frequencies, as in young jets.

Cautions. There is no optical spectrum, so its distance is not known and its nature as a quasar is not confirmed. The NVSS value is about 5 times its error. NVSS blurs more than FIRST, so NVSS cannot have missed part of the emission that FIRST saw. Compact jets often vary, and a long flare of an already active nucleus is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
