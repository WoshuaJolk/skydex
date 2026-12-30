---
id: j0238-1549-radio-brightening
name: "WISEA J023810.17+154931.0"
short_description: "A faint, distant object that was barely visible in radio in the 1990s is now about 5 times brighter."
claim: "The object WISEA J023810.17+154931.0 has near it a faint source of 2.9 ± 0.5 mJy at 1.4 GHz in NVSS (1993-1996) and gives 15.5 ± 1.0 mJy at 1.37 GHz in RACS-mid (January 2021), a rise of about 5 times and at least 2.8 times (3 sigma). VLASS also shows it at 28.8 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 39.5424103
  dec_deg: 15.8252903
  epoch_mjd: null
identifiers:
  - "WISEA J023810.17+154931.0"
  - "NVSS J023810+154946"
  - "VLASS1QLCIR J023810.19+154931.1"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "2.9 ± 0.5 mJy"
    dim: "NVSS catalogue, faint detection"
  - label: "2017-2019, 3 GHz"
    value: "28.8 ± 0.2 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "20 June 2020, 0.8875 GHz"
    value: "9.6 ± 1.3 mJy"
    dim: "RACS-low catalogue, total"
  - label: "2 January 2021, 1.3675 GHz"
    value: "15.5 ± 1.0 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "unknown"
    dim: "No redshift found; a faint object with r = 20.9, too faint for Gaia"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS)"
        points: [[1.4, 2.9, 0.5]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 28.774, 0.224]]
      - label: "2019 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 9.564, 1.281], [1.3675, 15.45, 0.98], [1.6555, 11.8, 1.3]]
reproduce:
  command: "python findings/code/j0238-1549-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0238-1549-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j0238-1549-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS catalogue (HEASARC); RACS and VLASS catalogues (VizieR); AllWISE (IRSA); Pan-STARRS DR1 (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), WISE, Pan-STARRS"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, WISE"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (6 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Nyland et al. (arXiv:2011.08872)", "Deller & Middelberg (arXiv:1310.8191)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. NED has one reference for the object, but the reference list could not be opened. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. Later VLASS epochs, the full list of 3 GHz variables between the first two VLASS epochs (arXiv:2508.00976) and the full tables of Klare et al. (arXiv:2608.15711) could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

This object is so faint that nobody seems to have measured how far away it is. In the 1990s it was barely visible to radio telescopes. By 2021 it was about 5 times brighter. Its infrared colour is typical of a giant black hole that is swallowing gas at the centre of a distant galaxy. That black hole may have launched a new jet or had a strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 47 other bright sources have a median RACS-mid to NVSS ratio of 1.00, with a scatter of 0.05, and none is above 1.22. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 2.9 ± 0.5 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 28.8 ± 0.2 mJy |
| RACS-low | 20 June 2020 | 0.8875 | 9.6 ± 1.3 mJy |
| RACS-mid | 2 January 2021 | 1.3675 | 15.5 ± 1.0 mJy |
| RACS-high | 2021-2022 | 1.6555 | 11.8 ± 1.3 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

The VLASS position lies 0.2" from an AllWISE object (W1 = 14.48, W2 = 13.55), which Pan-STARRS sees at r = 20.9. Its colour, W1 - W2 = 0.93, is typical of an active nucleus. Gaia has nothing within 5". Pan-STARRS lists a second faint detection 0.9" away, which may be part of the same object.

## Discussion

The emission is weaker at 0.89 GHz than at 1.37 GHz, and VLASS was much brighter still at 3 GHz. This is typical of very compact sources, whose own matter or surrounding gas absorbs the low frequencies, as in young jets. The surveys were taken on different dates, though, so part of the difference may be real change with time. RACS-high, the last of the RACS surveys, reads somewhat lower than RACS-mid, by about 2 times the combined error.

Cautions. The distance is unknown, so we cannot say how powerful the source is. The NVSS catalogue position is 19" from the object, about 1.6 times what is expected for so faint a source. If the old source were another object, the rise would be larger. An active nucleus can vary strongly by itself, so a flare is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
