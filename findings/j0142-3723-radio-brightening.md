---
id: j0142-3723-radio-brightening
name: "WISEA J014239.47-372336.4"
short_description: "A faint, distant object that was barely visible in radio in the 1990s is now about 6 times brighter."
claim: "The object WISEA J014239.47-372336.4 was a faint source of 2.4 ± 0.5 mJy at 1.4 GHz in NVSS (1993-1996) and gives 14.5 ± 0.9 mJy at 1.37 GHz in RACS-mid (January 2021), a rise of about 6 times and at least 3 times (3 sigma). VLASS also shows it at 16.8 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 25.6644840
  dec_deg: -37.3934714
  epoch_mjd: null
identifiers:
  - "WISEA J014239.47-372336.4"
  - "NVSS J014238-372334"
  - "VLASS1QLCIR J014239.46-372336.0"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "2.4 ± 0.5 mJy"
    dim: "NVSS catalogue, faint detection"
  - label: "2017-2019, 3 GHz"
    value: "16.8 ± 0.3 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "27 March 2020, 0.8875 GHz"
    value: "9.7 ± 1.2 mJy"
    dim: "RACS-low catalogue, total"
  - label: "7 January 2021, 1.3675 GHz"
    value: "14.5 ± 0.9 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "unknown"
    dim: "No redshift found; a faint infrared object, too faint for Gaia"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS)"
        points: [[1.4, 2.4, 0.5]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 16.844, 0.256]]
      - label: "2019 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 9.732, 1.245], [1.3675, 14.5, 0.9], [1.6555, 14.8, 1.6]]
reproduce:
  command: "python findings/code/j0142-3723-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0142-3723-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j0142-3723-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS catalogue (HEASARC); RACS and VLASS catalogues (VizieR); AllWISE (IRSA)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), WISE"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, WISE"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (6 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Nyland et al. (arXiv:2011.08872)", "Deller & Middelberg (arXiv:1310.8191)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. NED has one reference for the object and two for the NVSS source, but the reference lists could not be opened. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. Later VLASS epochs, the full list of 3 GHz variables between the first two VLASS epochs (arXiv:2508.00976) and the full tables of Klare et al. (arXiv:2608.15711) could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

This object is so faint that nobody seems to have measured how far away it is. In the 1990s it was barely visible to radio telescopes. By 2021 it was about 6 times brighter. The likeliest cause is a giant black hole at the centre of a distant galaxy, which may have launched a new jet or had a strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 42 other bright sources have a median RACS-mid to NVSS ratio of 1.00, with a scatter of 0.04, and none is above 1.20. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 2.4 ± 0.5 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 16.8 ± 0.3 mJy |
| RACS-low | 27 March 2020 | 0.8875 | 9.7 ± 1.2 mJy |
| RACS-mid | 7 January 2021 | 1.3675 | 14.5 ± 0.9 mJy |
| RACS-high | 2021-2022 | 1.6555 | 14.8 ± 1.6 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

The VLASS position lies 0.5" from a faint AllWISE object (W1 = 16.4, W2 = 16.0). Its colour, W1 - W2 = 0.43, does not settle whether it is an active nucleus. Gaia has nothing within 5".

## Discussion

The emission is weaker at 0.89 GHz than at higher frequencies. This is typical of very compact sources, whose own matter or surrounding gas absorbs the low frequencies, as in young jets. RACS-mid and RACS-high agree with each other, and VLASS, taken in 2017-2019, was slightly brighter at 3 GHz. There is no sign of fading in these data.

Cautions. The distance is unknown, so we cannot say how powerful the source is. The NVSS value is about 5 times its error, and its position is 10" from the object, about 1.5 times what is expected for so faint a source. If the old source were another object, the rise would be larger. A strong flare of an already active nucleus is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
