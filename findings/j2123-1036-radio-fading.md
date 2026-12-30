---
id: j2123-1036-radio-fading
name: "RBS 1742"
short_description: "A nearby galaxy listed as a blazar was bright in radio in the 1990s and has since faded about 47 times."
claim: "The radio source in the galaxy RBS 1742 (BZB J2123-1036, z = 0.0227) faded from 99.9 ± 0.5 mJy/beam at 1.4 GHz in NVSS (1993-1996) to 2.1 ± 0.5 mJy/beam at 1.37 GHz in RACS-mid (2020-2022), measured at the same 45 arcsec resolution: about 47 times, and at least 26 times at 3 sigma. Catalogued X-ray fluxes also fell, by roughly 7 times between ROSAT (1990-1991) and Swift (December 2015). The galaxy is catalogued as a BL Lac object, but at its catalogued redshift, flagged as reliable, it is about 5 magnitudes fainter than a normal BL Lac host. We found no earlier report of this fading."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - BL Lacertae objects
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 320.7802083
  dec_deg: -10.6136111
  epoch_mjd: null
identifiers:
  - "RBS 1742"
  - "BZB J2123-1036"
  - "WISEA J212307.25-103648.9"
  - "6dFGS gJ212307.3-103649"
  - "PMN J2123-1036"
  - "2SXPS J212307.2-103648"
summary_rows:
  - label: "1990, 4.85 GHz"
    value: "170 ± 14 mJy"
    dim: "PMN catalogue"
  - label: "1993-1996, 1.4 GHz"
    value: "99.9 ± 0.5 mJy/beam"
    dim: "NVSS map, peak; catalogue total 119.1 ± 3.6 mJy"
  - label: "2017-2019, 3 GHz"
    value: "1.4 ± 0.2 mJy"
    dim: "VLASS epoch 1 quick look catalogue"
  - label: "2019-2020, 0.8875 GHz"
    value: "3.1 ± 0.6 mJy/beam"
    dim: "RACS-low map blurred to 45 arcsec"
  - label: "2020-2022, 1.3675 GHz"
    value: "2.1 ± 0.5 mJy/beam"
    dim: "RACS-mid map blurred to 45 arcsec, the NVSS resolution"
  - label: "X-rays, 1990-1991 and 2015"
    value: "1.0e-11 and 1.6e-12 erg/cm²/s"
    dim: "ROSAT 0.1-2.4 keV and Swift 0.3-10 keV, corrected for absorption"
  - label: "Distance"
    value: "about 99 Mpc (z = 0.0227)"
    dim: "6dF Galaxy Survey, quality 4 (reliable), absorption-line spectrum"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy)"
    y_ref: 0
    series:
      - label: "1990 (PMN)"
        points: [[4.85, 170, 14]]
      - label: "1993-1996 (NVSS map)"
        points: [[1.4, 99.92, 0.51]]
      - label: "2017-2022 (RACS-low, RACS-mid, VLASS)"
        points: [[0.8875, 3.12, 0.58], [1.3675, 2.13, 0.53], [3.0, 1.41, 0.25]]
reproduce:
  command: "python findings/code/j2123-1036-radio-fading/check_radio.py"
  files:
    - path: findings/code/j2123-1036-radio-fading/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j2123-1036-radio-fading/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS, PMN, CRATES, VLASS, 2SXPS, 2RXS, 6dFGS and VCS5 catalogues (NED, HEASARC, VizieR)"
credit:
  observed_by: "Parkes (PMN), NRAO VLA (NVSS, CRATES, VLASS), VLBA (VCS5), CSIRO ASKAP (RACS), ROSAT, Swift, UK Schmidt (6dFGS)"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Fading: Nikolaj Gregorcic Möller, using Claude (Anthropic). The source and its BL Lac classification: earlier catalogues"
data:
  survey: "PMN, NVSS, CRATES, VCS5, VLASS, RACS, ROSAT, Swift, 6dFGS"
  release: "RACS-low DR1, RACS-mid, VLASS epoch 1 quick look, 2SXPS, 2RXS, 6dFGS DR3"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record, photometry and list of 22 references)", "Transient Name Server (15 arcsec)", "OpenAlex full text (14 name forms)", "Costamante 2020 (arXiv:1911.05027)", "Mahony et al. 2010 catalogue", "Healey et al. 2007 (CRATES)", "Kovalev et al. 2007 (VCS5)", "Web search", "Skydex"]
  result: "None of these reports radio fading of this object. It appears in blazar catalogues and in lists of candidates for very-high-energy observations, which use its old fluxes. We checked the entries in Costamante 2020, a 2012 CTA conference paper, Mahony et al. 2010, CRATES and VCS5; the other NED references, mostly catalogues, were checked by title or not at all. SIMBAD could not be queried. Papers in preparation that compare NVSS with RACS or VLASS may include it."
reported_to: "not yet"
---

## Plain-language summary

This nearby galaxy is listed as a blazar, a black hole with a jet aimed at us. In the 1990s it was bright in radio and in X-rays. Its radio source has now almost vanished. The galaxy is also too small for a normal blazar, so the old signal may have been a single violent event, such as a black hole tearing a star apart.

## Introduction

The ROSAT Bright Survey and the Roma-BZCAT list this source as a BL Lac object. BL Lac objects vary, so a change alone would not be surprising. Here the change is very large. A few galaxies are known to have lost a luminous radio source within decades, such as [FIRST J153350.8+272729](https://arxiv.org/abs/2102.05795), explained as a star torn apart by a black hole.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps (2020-2022), at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept isolated sources above 8 mJy in NVSS that are now below a quarter of that, removed those near planets, and required a point-like shape in NVSS. We then collected older and newer measurements from public catalogues.

Around this galaxy, 49 other sources above 20 mJy have a median RACS-mid to NVSS ratio of 1.03, with a scatter of 0.08, and none is below 0.86. The change therefore does not come from calibration.

## Results

| Data | Date | Frequency (GHz) | Brightness |
|---|---|---|---|
| PMN | 1990 | 4.85 | 170 ± 14 mJy |
| NVSS map | 1993-1996 | 1.4 | 99.9 ± 0.5 mJy/beam |
| CRATES (VLA) | before 2007 | 8.4 | 80 mJy |
| VCS5 (VLBA) | July 2005 | 2.3 and 8.6 | not detected, limit about 60 mJy |
| VLASS | 2017-2019 | 3 | 1.4 ± 0.2 mJy |
| RACS-low, at 45" | 2019-2020 | 0.8875 | 3.1 ± 0.6 mJy/beam |
| RACS-mid, at 45" | 2020-2022 | 1.3675 | 2.1 ± 0.5 mJy/beam |

Dates are survey ranges. Map errors are the local noise. In the sharp RACS-mid map the peak is 1.8 ± 0.2 mJy/beam.

**X-rays.** Mahony et al. (2010) give 1.0 × 10⁻¹¹ erg/cm²/s (0.1-2.4 keV) for the ROSAT survey of 1990-1991. The Swift catalogue 2SXPS gives 1.6 × 10⁻¹² (0.3-10 keV), from two observations on 20 and 23 December 2015. Both are corrected for absorption. For a photon index of 2, this is a drop of about 7 times. The factor depends on the assumed spectrum.

**The galaxy.** The 6dF Galaxy Survey gives z = 0.0227 with its reliable quality flag, and Mahony et al. class the spectrum as showing absorption lines only. Some blazar catalogues give no redshift. At this distance, 99 Mpc, the red magnitudes listed by the 6dF catalogues (16.4 to 17.1) give an absolute R magnitude of about -18 to -18.6. BL Lac hosts are normally giant elliptical galaxies, with [absolute R magnitudes near -23.5](https://doi.org/10.1051/0004-6361/201834526). The WISE colour W1 - W2 is about 0, as for starlight.

The NVSS power is about 1.2 × 10²³ W/Hz at 1.4 GHz, and the RACS-mid power is about 2.5 × 10²¹ W/Hz.

## Discussion

Three old radio measurements from two telescopes show a bright source, and three modern surveys from two telescopes show a faint one. An error in one map cannot explain this.

Two readings are possible. The first is a real blazar whose jet faded or switched off. The second is that the source of the 1990s was not a normal blazar but a passing event, such as a star torn apart by a black hole. The small host, the starlight-like spectrum and colours, and the fading in both radio and X-rays favour looking into this. There is a possible parallel in the same X-ray survey: [RBS 1032](https://arxiv.org/abs/2209.09643), also in a dwarf galaxy, has been proposed as such an event.

Cautions. We did not measure the redshift ourselves, and an unrelated blazar behind the galaxy cannot be excluded without a high-resolution image. The date of the 8.4 GHz measurement is not known to us, so we cannot say when the fading began. The VLBA non-detection may mean fading, or a source too extended for that instrument. The galaxy was still an X-ray source in 2015, so its nucleus may still be active. An optical spectrum, new X-ray data and a deep radio image would help to decide.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.

## Corrections

- 2026-12-29: Added evidence against the passing-event reading. RBS 1032, given above as a parallel, was [supersoft in X-rays](https://doi.org/10.1088/2041-8205/792/2/L29). RBS 1742 was not: its hardness ratio (HR1) in the ROSAT 2RXS catalogue is 0.08 ± 0.06. This, and the X-rays still seen in 2015, are easier to explain with a jet. The measurements and the claim do not change.
