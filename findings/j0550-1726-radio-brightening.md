---
id: j0550-1726-radio-brightening
name: "VLASS1QLCIR J055039.42-172643.0"
short_description: "A star-like, probably very distant object that was almost silent in radio in the 1990s is now about 10 times brighter."
claim: "The radio source VLASS1QLCIR J055039.42-172643.0 is not in the NVSS catalogue; the NVSS map (1993-1996, 1.4 GHz) shows at most 1.9 ± 0.5 mJy there. RACS-mid gives 18.7 ± 1.2 mJy at 1.37 GHz in January 2021, a rise of about 10 times and at least 4.5 times (3 sigma). VLASS shows 19.1 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 87.6642568
  dec_deg: -17.4453897
  epoch_mjd: null
identifiers:
  - "VLASS1QLCIR J055039.42-172643.0"
  - "Gaia DR3 2967795811398258304"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "1.9 ± 0.5 mJy"
    dim: "Highest NVSS map value within 15 arcsec; not in the NVSS catalogue"
  - label: "2017-2019, 3 GHz"
    value: "19.1 ± 0.2 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "26 April 2019, 0.8875 GHz"
    value: "18.4 ± 2.0 mJy"
    dim: "RACS-low catalogue, total"
  - label: "24 January 2021, 1.3675 GHz"
    value: "18.7 ± 1.2 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "unknown"
    dim: "No redshift found; star-like in Pan-STARRS (r = 19.4), no motion in Gaia"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS map)"
        points: [[1.4, 1.85, 0.49]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 19.058, 0.244]]
      - label: "2019 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 18.398, 1.998], [1.3675, 18.7, 1.2], [1.6555, 13.6, 1.4]]
reproduce:
  command: "python findings/code/j0550-1726-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0550-1726-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j0550-1726-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); RACS, VLASS and Pan-STARRS catalogues (VizieR); Gaia DR3 (ESA archive)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), Pan-STARRS, ESA Gaia"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, Pan-STARRS, Gaia"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look, Pan-STARRS DR1, Gaia DR3"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (objects within 22 arcsec)", "Transient Name Server (15 arcsec)", "OpenAlex full text (6 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Nyland et al. (arXiv:2011.08872)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this source. NED has no radio source or redshift at this position. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried, and later VLASS epochs and the full tables of Klare et al. (arXiv:2608.15711) could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

In the 1990s this object was almost silent in radio. By 2019 it was about 10 times brighter. In visible light it looks like a faint star, but it does not move and its radio emission is strong, so it is probably a quasar: a very distant galaxy whose central black hole is feeding. The black hole may have launched a new jet or had a strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 58 other bright sources have a median RACS-mid to NVSS ratio of 1.01, with a scatter of 0.07, and none is above 1.38. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS (map peak) | 1993-1996 | 1.4 | 1.9 ± 0.5 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 19.1 ± 0.2 mJy |
| RACS-low | 26 April 2019 | 0.8875 | 18.4 ± 2.0 mJy |
| RACS-mid | 24 January 2021 | 1.3675 | 18.7 ± 1.2 mJy |
| RACS-high | 2021-2022 | 1.6555 | 13.6 ± 1.4 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

A Pan-STARRS and Gaia object lies 0.4" from the VLASS position (g = 20.3, r = 19.4, i = 19.4, z = 19.4). It looks like a point. Gaia finds no parallax (0.08 ± 0.31 mas) and no proper motion (0.05 ± 0.32 and -0.11 ± 0.30 mas per year). This is what a quasar would show, although a faint, distant star could show it too.

## Discussion

The brightness is nearly the same at 0.89, 1.37 and 3 GHz. A flat spectrum like this usually comes from a compact jet close to a black hole. RACS-high reads lower than RACS-mid, by 2.8 times the combined error, and was probably taken later. The source may have begun to fade, but this is only a hint.

Cautions. There is no optical spectrum, so its nature as a quasar and its distance are not confirmed. The NVSS value is less than 4 times its error, so it may be only noise; if so, the rise would be larger. Compact jets often vary, and a strong flare is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
