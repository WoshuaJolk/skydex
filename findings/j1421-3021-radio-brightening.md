---
id: j1421-3021-radio-brightening
name: "2MASX J14212311+3021588"
short_description: "The centre of a nearby active galaxy is about 5 times brighter in radio than in the 1990s."
claim: "The active galaxy 2MASX J14212311+3021588 (z = 0.0670) gave 3.15 mJy at 1.4 GHz in FIRST (April 1993) and 2.3 ± 0.4 mJy in NVSS (1993-1996), and gives 14.8 ± 1.1 mJy at 1.37 GHz in RACS-mid (December 2020), a rise of about 5 times. A point source of 27.7 mJy at 3 GHz was already present in VLASS in 2017-2018. We found no earlier report of this brightening."
claim_type: new discovery
status: candidate
kind: radio-brightening-candidate
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Active galactic nuclei
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 215.3461941
  dec_deg: 30.3663437
  epoch_mjd: null
identifiers:
  - "2MASX J14212311+3021588"
  - "WISEA J142123.08+302158.8"
  - "FIRST J142123.0+302159"
  - "NVSS J142122+302201"
  - "VLASS1QLCIR J142123.11+302159.0"
  - "ILTJ142123.11+302159.5"
summary_rows:
  - label: "April 1993, 1.4 GHz"
    value: "3.15 mJy"
    dim: "FIRST catalogue, total; peak 2.53 ± 0.14 mJy/beam"
  - label: "1993-1996, 1.4 GHz"
    value: "2.3 ± 0.4 mJy"
    dim: "NVSS catalogue"
  - label: "2017-2018, 3 GHz"
    value: "27.7 ± 0.3 mJy"
    dim: "VLASS epoch 1.1 quick look, total; absolute scale uncertain by about 10%"
  - label: "2019-2020, 0.8875 GHz"
    value: "5.0 ± 0.2 mJy/beam"
    dim: "RACS-low map value; error is the local noise only"
  - label: "31 December 2020, 1.3675 GHz"
    value: "14.8 ± 1.1 mJy"
    dim: "RACS-mid catalogue, total"
  - label: "Distance"
    value: "about 312 Mpc (z = 0.0670)"
    dim: "Luminosity distance; spectroscopic redshift from SDSS"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS)"
        points: [[1.4, 2.3, 0.4]]
      - label: "2017-2018 (VLASS total)"
        points: [[3.0, 27.738, 0.25]]
      - label: "2019 to 2022 (RACS-low map value, RACS-mid and RACS-high totals)"
        points: [[0.8875, 5.02, 0.18], [1.3675, 14.8, 1.1], [1.6555, 17.7, 1.8]]
reproduce:
  command: "python findings/code/j1421-3021-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j1421-3021-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j1421-3021-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS and FIRST catalogues (HEASARC); RACS-mid, RACS-high, VLASS and LoTSS DR2 catalogues (VizieR); SDSS DR18 (SkyServer); NEOWISE (IRSA)"
credit:
  observed_by: "NRAO VLA (NVSS, FIRST, VLASS), CSIRO ASKAP (RACS), LOFAR (LoTSS), SDSS, NEOWISE"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, FIRST, RACS, VLASS, LoTSS, SDSS, NEOWISE"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look, LoTSS DR2, SDSS DR18"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record and list of 16 references)", "Transient Name Server (15 arcsec)", "OpenAlex full text (13 name forms)", "Zhang et al. (arXiv:2208.08308)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (ApJ 987, 170)", "Radio properties of narrow-line and broad-line Seyfert 1 galaxies (arXiv:2608.13303)", "Web search", "Skydex"]
  result: "None of these reports a radio brightening of this galaxy. The NED references were checked by title only; the latest, from 2018, is a catalogue of faint local radio AGN based on earlier data. The present radio emission is in the VLASS, RACS and LoTSS catalogues. SIMBAD could not be queried, and later VLASS epochs could not be read. Larger VLASS samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

The light of this galaxy left it about 900 million years ago. The giant black hole at its centre was already known to be active, but it was a faint radio source in the 1990s. It is now about 5 times brighter. The new light comes from a point at the centre and may be a young jet of matter launched by the black hole.

## Introduction

A few dozen galaxies are known to have brightened strongly in radio within decades. They may show jets just after launch, or the late glow of a star torn apart by a black hole. This one is fairly near, has a good optical spectrum, and also shows faint, spread-out radio emission that looks older than the new source.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, several of them already published by other teams. Around this galaxy, 57 other bright sources have a median RACS-mid to NVSS ratio of 0.99, with a scatter of 0.07, and none is above 1.16. The rise therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Brightness |
|---|---|---|---|
| FIRST, total | April 1993 | 1.4 | 3.15 mJy |
| NVSS | 1993-1996 | 1.4 | 2.3 ± 0.4 mJy |
| LoTSS DR2, total | 2014-2020 | 0.144 | 10.5 ± 0.7 mJy |
| VLASS 1.1 | 2017-2018 | 3.0 | 27.7 ± 0.3 mJy |
| RACS-low (map value) | 2019-2020 | 0.8875 | 5.0 ± 0.2 mJy/beam |
| RACS-mid, total | 31 December 2020 | 1.3675 | 14.8 ± 1.1 mJy |
| RACS-high, total | 2021-2022 | 1.6555 | 17.7 ± 1.8 mJy |

Where the exact day is not known, the survey range is given. Errors for VLASS, LoTSS and RACS-low do not include the uncertainty of the absolute scale.

The rise near 1.4 GHz is 4.7 times against FIRST and 6.4 times against NVSS. VLASS shows a point source 0.4" from the galaxy centre in SDSS. At this distance the power at 1.4 GHz went from about 3 × 10²² to 1.6 × 10²³ W/Hz.

**The galaxy.** SDSS took its spectrum in June 2007 and classes it as a galaxy with broad lines. Its emission-line ratios are those of an active nucleus. SDSS estimates a stellar mass of 10¹¹ Suns and very little star formation, about 0.05 Suns per year.

**An older source around the new one.** At 0.144 GHz LoTSS shows emission about 5" across, or 7 kpc. Its brightness and the FIRST value of 1993 fit a normal, slowly falling radio spectrum (slope -0.53). With so little star formation, that emission probably comes from earlier activity of the nucleus.

**Other wavelengths.** The NEOWISE exposures at 3.4 μm from 2014 to 2024 show no evident flare. The 2RXS catalogue has no X-ray source at this position, and TNS lists no transient.

## Discussion

The new source is much brighter at high frequency. At 0.89 GHz the measured 5 mJy is close to the 4 mJy expected from the old emission alone, while at 3 GHz the new source gives more than 90% of the light. Such a spectrum is typical of very compact sources, whose own matter or surrounding gas absorbs the low frequencies. Together with the older emission, the simplest picture is an active nucleus that has launched a new jet. A star torn apart by the black hole, or a small jet pointed at us that varies, remain possible.

Cautions. The recent values were taken at different dates between 2017 and 2022, so part of the spectral shape may be change over time. We do not know when the source switched on, only that it happened between 1996 and 2018. We could not read the later VLASS epochs, which would show whether it is still rising. A high-resolution radio image would show whether there is a young jet.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
