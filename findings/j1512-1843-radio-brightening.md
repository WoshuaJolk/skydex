---
id: j1512-1843-radio-brightening
name: "WISEA J151235.48-184354.4"
short_description: "A probable quasar, too faint for the radio maps of the 1990s, is now at least 3.8 times brighter than their limit."
claim: "The object WISEA J151235.48-184354.4, a probable quasar with X-ray emission nearby, is absent from the NVSS catalogue at 1.4 GHz (1993-1996), with a 3 sigma limit of 3.1 mJy in the map, and gives 14.4 ± 0.9 mJy at 1.37 GHz in RACS-mid (June 2022), a rise of at least 3.8 times. VLASS also shows it at 24.0 mJy at 3 GHz in 2017-2019. We found no earlier report of this brightening."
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
  ra_deg: 228.1478387
  dec_deg: -18.7317384
  epoch_mjd: null
identifiers:
  - "WISEA J151235.48-184354.4"
  - "RACS-MID J151235.4-184354"
  - "VLASS1QLCIR J151235.47-184353.8"
  - "Gaia DR3 6257252233371154432"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "below 3.1 mJy"
    dim: "Not in the NVSS catalogue; the map gives 1.6 ± 0.5 mJy, limit is 3 sigma"
  - label: "2017-2019, 3 GHz"
    value: "24.0 ± 0.3 mJy"
    dim: "VLASS epoch 1 quick look, total; absolute scale uncertain by about 10%"
  - label: "26 March 2020, 0.8875 GHz"
    value: "5.8 ± 1.0 mJy"
    dim: "RACS-low catalogue, total"
  - label: "11 June 2022, 1.3675 GHz"
    value: "14.4 ± 0.9 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "unknown"
    dim: "No spectroscopic redshift found; Gaia classes it as a quasar and estimates z = 0.72, which is uncertain"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS map value)"
        points: [[1.4, 1.61, 0.49]]
      - label: "2017-2019 (VLASS total)"
        points: [[3.0, 23.979, 0.307]]
      - label: "2020 to 2022 (RACS-low, RACS-mid and RACS-high totals)"
        points: [[0.8875, 5.792, 0.993], [1.3675, 14.43, 0.91], [1.6555, 13.7, 1.5]]
reproduce:
  command: "python findings/code/j1512-1843-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j1512-1843-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j1512-1843-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS, RACS, VLASS, Pan-STARRS, Gaia DR3, AllWISE and 2RXS catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), Pan-STARRS, ESA Gaia, WISE, ROSAT"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, Pan-STARRS, Gaia, WISE, ROSAT"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (15 arcsec)", "OpenAlex full text (6 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Nyland et al. (arXiv:2011.08872)", "Deller & Middelberg (arXiv:1310.8191)", "Milliquas (VizieR VII/294, 4 arcsec)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this object. It is not in the Milliquas list of quasars. NED counts two references for the object, but its reference list could not be opened. The present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried. Later VLASS epochs, the full list of 3 GHz variables between the first two VLASS epochs (arXiv:2508.00976) and the full tables of Klare et al. (arXiv:2608.15711) could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

This object was too faint for the radio maps of the 1990s. Now it shines clearly, at least 3.8 times brighter than their limit. In visible light it looks like a star, but it does not move and its infrared colour is that of a quasar: a very distant galaxy whose central black hole is feeding. The black hole may have launched a new jet or had a long, strong flare.

## Introduction

A few dozen galaxies and quasars are known to have brightened strongly in radio within decades. They may show jets just after launch, a flare of an older jet, or the late glow of a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this source, 61 other bright sources (above 20 mJy, within 1.5° in each coordinate) have a median RACS-mid to NVSS ratio of 0.99, with a scatter of 0.06, and none is above 1.16. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Total brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | below 3.1 mJy |
| VLASS epoch 1 | 2017-2019 | 3.0 | 24.0 ± 0.3 mJy |
| RACS-low | 26 March 2020 | 0.8875 | 5.8 ± 1.0 mJy |
| RACS-mid | 11 June 2022 | 1.3675 | 14.4 ± 0.9 mJy |
| RACS-high | 2021-2022 | 1.6555 | 13.7 ± 1.5 mJy |

Where the exact day is not known, the survey range is given. The VLASS error does not include the uncertainty of the absolute scale, about 10%.

A Pan-STARRS and Gaia object lies 0.4" from the VLASS position (g = 18.3, r = 17.8, i = 17.5, z = 17.2). It looks like a point. Gaia finds no clear parallax (0.30 ± 0.11 mas) and no proper motion (-0.11 ± 0.15 and 0.09 ± 0.11 mas per year), and its classifier gives a probability of 1.00 that it is a quasar. Its WISE colour, W1 - W2 = 0.90, is typical of quasars. The ROSAT catalogue 2RXS has an X-ray source 20" away (2RXS J151235.5-184414), which is probably the same object, since ROSAT positions are not precise.

## Discussion

The brightness is 5.8 mJy at 0.89 GHz and 24.0 mJy at 3 GHz, although not on one date. This is typical of very compact sources, whose own matter or surrounding gas absorbs the low frequencies, as in young jets. Since the surveys are from different years, part of the difference may be real change with time.

Cautions. There is no optical spectrum, so its distance is not known and its nature as a quasar is not confirmed. Gaia estimates a redshift of 0.72 from its low-resolution spectra, but such values are often wrong. The parallax is 2.7 times its error, which is not enough to call it a nearby star, and the infrared colour speaks against one. Compact jets often vary, and a flare of an already active nucleus is as possible as a new jet. An optical spectrum and new radio observations at several frequencies on one date would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
