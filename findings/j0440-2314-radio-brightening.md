---
id: j0440-2314-radio-brightening
name: "WISEA J044025.30+231414.0"
short_description: "A faint galaxy that radio telescopes did not detect in the 1990s now shines clearly, at least 4 times brighter."
claim: "The faint galaxy WISEA J044025.30+231414.0 is absent from the NVSS catalogue at 1.4 GHz (1993-1996), with a 3 sigma limit of 2.7 mJy in the map, and gives 14.5 ± 0.9 mJy at 1.37 GHz in RACS-mid (January 2021), a rise of at least 4 times. VLASS also shows it at 6.9 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 70.1053420
  dec_deg: 23.2372330
  epoch_mjd: null
identifiers:
  - "WISEA J044025.30+231414.0"
  - "RACS-MID J044025.3+231413"
  - "VLASS1QLCIR J044025.28+231414.2"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "below 2.7 mJy"
    dim: "Not in the NVSS catalogue; the map gives 1.3 ± 0.5 mJy, limit is 3 sigma"
  - label: "2017-2019, 3 GHz"
    value: "6.9 ± 0.2 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "2 May 2020, 0.8875 GHz"
    value: "9.7 ± 1.7 mJy"
    dim: "RACS-low catalogue, total"
  - label: "1 January 2021, 1.3675 GHz"
    value: "14.5 ± 0.9 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "unknown"
    dim: "No redshift found; a faint infrared galaxy, not seen by Gaia or Pan-STARRS"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS)"
        points: [[1.4, 1.33, 0.47]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 6.885, 0.249]]
      - label: "2019 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 9.676, 1.681], [1.3675, 14.45, 0.94], [1.6555, 12.1, 1.3]]
reproduce:
  command: "python findings/code/j0440-2314-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0440-2314-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j0440-2314-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS catalogue (HEASARC); RACS and VLASS catalogues (VizieR); AllWISE (IRSA); UKIDSS DR9, Gaia DR3 and Pan-STARRS DR1 (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), WISE, UKIDSS"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, WISE"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (4 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Nyland et al. (arXiv:2011.08872)", "Deller & Middelberg (arXiv:1310.8191)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. NED has one reference for the object, but the reference list could not be opened. The radio survey of the Taurus-Auriga clouds by Dzib et al. (ApJ 801, 91) has no source within 3 arcmin. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. Later VLASS epochs, the full list of 3 GHz variables between the first two VLASS epochs (arXiv:2508.00976) and the full tables of Klare et al. (arXiv:2608.15711) could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

This faint galaxy did not show up in the radio maps of the 1990s. By 2021 it shone clearly, at least 4 times brighter than the old limit. The likeliest cause is a giant black hole at its centre, which may have launched a new jet or had a strong flare. Nobody seems to have measured how far away the galaxy is.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 43 other bright sources have a median RACS-mid to NVSS ratio of 1.01, with a scatter of 0.05, and none is above 1.57. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | below 2.7 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 6.9 ± 0.2 mJy |
| RACS-low | 2 May 2020 | 0.8875 | 9.7 ± 1.7 mJy |
| RACS-mid | 1 January 2021 | 1.3675 | 14.5 ± 0.9 mJy |
| RACS-high | 2021-2022 | 1.6555 | 12.1 ± 1.3 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

The VLASS position lies 0.2" from a faint infrared source in UKIDSS (K = 17.4), which UKIDSS classes as a galaxy with a probability of 0.90. AllWISE sees it at W1 = 15.8 and W2 = 15.9. Its colour, W1 - W2 = -0.1, shows no sign of a bright active nucleus. Gaia has nothing within 5" and Pan-STARRS nothing within 4".

## Discussion

The emission is brightest near 1.4 GHz and weaker at 0.89 and 3 GHz. This may be the shape of a compact young jet, but the surveys were taken on different dates. VLASS came first, in 2017-2019, so the source may also have kept rising until 2021. RACS-mid and RACS-high agree within their errors.

Cautions. The distance is unknown, so we cannot say how powerful the source is. The field lies towards the Taurus clouds of our own Galaxy, 15° from the Galactic plane. A star there could also flare in radio. The galaxy classification and the lack of a Gaia star speak against that, but do not exclude it. The RACS-low position is 8" north of the others and that source looks blurred, so its value is less certain. A strong flare of an old jet is as possible as a new jet. An infrared or optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
