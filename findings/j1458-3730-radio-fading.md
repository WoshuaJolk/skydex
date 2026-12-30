---
id: j1458-3730-radio-fading
name: "WISEA J145824.34-373010.8"
short_description: "A dwarf galaxy that was bright in radio in the 1990s has faded about 80 times and is now almost invisible."
claim: "The radio source in the dwarf galaxy WISEA J145824.34-373010.8 (z = 0.0247) faded from 70 mJy/beam at 1.4 GHz in NVSS (1993-1996) to 0.85 ± 0.17 mJy/beam at 1.37 GHz in the RACS-mid map (2020-2022), about 80 times, and at least 50 times at 3 sigma. A second pair of telescopes near 0.9 GHz shows it independently: 20 mJy/beam in SUMSS (1997-2003) and 1.6 ± 0.35 mJy/beam in RACS-low (2019-2020), at least 6 times. We found no earlier report of this fading."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Dwarf galaxies
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 224.6014352
  dec_deg: -37.5030118
  epoch_mjd: null
identifiers:
  - "WISEA J145824.34-373010.8"
  - "NVSS J145824-373010"
  - "SUMSS J145824-373018"
  - "6dFJ1458243-373012"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "69.6 ± 0.5 mJy/beam"
    dim: "NVSS map, peak; catalogue total 77.8 ± 2.4 mJy"
  - label: "1997-2003, 0.843 GHz"
    value: "19.1 ± 1.5 mJy"
    dim: "SUMSS catalogue; map peak 20.4 ± 1.7 mJy/beam"
  - label: "2019-2020, 0.8875 GHz"
    value: "1.6 ± 0.35 mJy/beam"
    dim: "RACS-low map; not in the RACS-low catalogue"
  - label: "2020-2022, 1.3675 GHz"
    value: "0.85 ± 0.17 mJy/beam"
    dim: "RACS-mid map; not in the RACS-mid catalogue"
  - label: "Other modern catalogues"
    value: "no source"
    dim: "Nothing within 12 arcsec in the RACS-high or VLASS epoch 1 catalogues"
  - label: "Distance"
    value: "about 108 Mpc (z = 0.0247)"
    dim: "Spectroscopic redshift, 6dF Galaxy Survey"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy per beam)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS map)"
        points: [[1.4, 69.63, 0.53]]
      - label: "1997-2003 (SUMSS map)"
        points: [[0.843, 20.35, 1.71]]
      - label: "2019-2022 (RACS-low and RACS-mid maps)"
        points: [[0.8875, 1.58, 0.35], [1.3675, 0.85, 0.17]]
reproduce:
  command: "python findings/code/j1458-3730-radio-fading/check_radio.py"
  files:
    - path: findings/code/j1458-3730-radio-fading/check_radio.py
      label: Measures the position in the NVSS, SUMSS, RACS-low and RACS-mid maps
    - path: findings/code/j1458-3730-radio-fading/map_values.csv
      label: Values measured in the four maps
  repo: null
  data_inputs: "NVSS, SUMSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS and SUMSS catalogues (HEASARC); RACS and VLASS catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), Molonglo telescope (SUMSS), CSIRO ASKAP (RACS)"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, SUMSS, RACS, VLASS"
  release: "SUMSS 2.1, RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record and its 2 references)", "Transient Name Server (10 arcsec)", "OpenAlex full text (8 name forms)", "Bannister et al. 2011 (arXiv:1011.0003), SUMSS variables and transients", "Sacchi et al. 2024 (arXiv:2406.01707)", "Web search", "Skydex"]
  result: "None of these reports radio fading of this galaxy. NED lists two references, a redshift survey and Sacchi et al. 2024, who list the galaxy as an X-ray active nucleus and do not discuss its radio emission. SIMBAD could not be queried. Papers in preparation that compare NVSS or SUMSS with RACS may include it."
reported_to: "not yet"
---

## Plain-language summary

In the 1990s this small galaxy was a bright radio source, and two telescopes recorded it. Today it is about 80 times fainter. Something violent may have happened at its centre, such as a star torn apart by a black hole, and we may be seeing the end of the glow.

## Introduction

Very few nearby galaxies are known to have lost almost all their radio emission within decades. Two examples are [FIRST J141918.9+394036](https://arxiv.org/abs/1808.08964), explained as the late glow of a gamma-ray burst that did not point at us, and [FIRST J153350.8+272729](https://arxiv.org/abs/2102.05795), explained as a star torn apart by a black hole. New cases help to measure how often such events happen.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps (2020-2022), at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept isolated sources above 8 mJy in NVSS that are now below a quarter of that, removed those near planets, and required a point-like shape in NVSS. The list recovers FIRST J141918.9+394036, which was not given as an input.

Around this galaxy, 40 other sources have a median RACS-mid to NVSS ratio of 1.05, with a scatter of 0.11, and none of them faded below 0.8. The change therefore does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Brightness (mJy/beam) |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 69.6 ± 0.5 |
| SUMSS | 1997-2003 | 0.843 | 20.4 ± 1.7 |
| RACS-low | 2019-2020 | 0.8875 | 1.6 ± 0.35 |
| RACS-mid | 2020-2022 | 1.3675 | 0.85 ± 0.17 |

RACS-mid also has a faint catalogued source 22" to the southeast (RACS-MID J145825.6-373028, 1.0 ± 0.2 mJy/beam), which the 45" beam of NVSS could not have separated. With RACS-mid blurred to 45", the galaxy and this neighbour together give 2.0 ± 0.7 mJy/beam, about 34 times below NVSS. The factor of about 80 is for the galaxy alone.

Dates are survey ranges; we did not retrieve the exact day of each observation. Errors are the local noise of each map.

The NVSS position is about 1" from the galaxy in AllWISE. At 108 Mpc the NVSS power is about 1.1 × 10²³ W/Hz at 1.4 GHz, and the RACS-mid power is about 1.2 × 10²¹ W/Hz. In the same NVSS and RACS-mid maps, FIRST J141918.9+394036 was more than seven times less powerful in the 1990s.

If NVSS and SUMSS had seen the source at the same brightness, its spectrum would rise with frequency with an index of about +2.8. That is steeper than a simple self-absorbed source can produce (+2.5), so the source probably changed between the two surveys.

Sacchi et al. (2024) found an X-ray source 3" from the galaxy in the first eROSITA survey (December 2019 to June 2020). They give a luminosity of 6.5 × 10⁴¹ erg/s, a stellar mass of about 2 × 10⁹ solar masses, and flag the X-ray position as not matching the centre. The second ROSAT catalogue (1990-1991) has no source within 1.2'.

## Discussion

The fading is seen by two independent pairs of telescopes, so an error in one old map cannot explain it. Its cause is open. A star torn apart by a black hole, the late glow of a gamma-ray burst, and a jet that switched off are all possible. A small jet pointed at us, which can vary strongly, is also possible, and the present X-ray emission shows that the galaxy may still have an active nucleus. The X-ray emission and the old radio emission need not have the same origin.

Two cautions. The present radio detections are weak (about 5 sigma each) and may come from ordinary star formation in the galaxy. The date of the peak is unknown, since the source may have been brighter before NVSS. An optical spectrum, a deep radio image and a search of older radio archives would help to separate the explanations.

## Corrections

- **2026-12-29:** Added the faint RACS-mid source 22" from the galaxy, and the drop measured at the NVSS resolution with both sources included (about 34 times). The first version did not mention this neighbour. The measured values and the conclusion are unchanged.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
