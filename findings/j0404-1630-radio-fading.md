---
id: j0404-1630-radio-fading
name: "2MFGC 03334"
short_description: "A spiral galaxy that had an unusual bright radio source at its centre in the 1990s has faded at least nine times."
claim: "The radio source in the edge-on spiral galaxy 2MFGC 03334 (IRAS F04023-1638, z = 0.0288) faded from 26.9 ± 0.6 mJy/beam at 1.4 GHz in NVSS (1993-1996) to 1.6 ± 0.4 mJy/beam at 1.37 GHz in RACS-mid (2020-2022), measured at the same 45 arcsec resolution: about 17 times, and at least 9 times at 3 sigma. Drake et al. (2003) detected it as a compact source with the ATCA in 1996-1998. What remains agrees with the radio emission expected from star formation in the galaxy. We found no earlier report of this fading."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Spiral galaxies
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 90
  survey: auto
coords:
  ra_deg: 61.1691085
  dec_deg: -16.5039319
  epoch_mjd: null
identifiers:
  - "2MFGC 03334"
  - "IRAS F04023-1638"
  - "WISEA J040440.58-163014.1"
  - "NVSS J040440-163013"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "26.9 ± 0.6 mJy/beam"
    dim: "NVSS map, peak; catalogue total 28.6 ± 1.0 mJy"
  - label: "1996-1998, 4.8 GHz"
    value: "5.3 mJy"
    dim: "ATCA, compact (under 0.7 kpc); Drake et al. 2003"
  - label: "2019-2020, 0.8875 GHz"
    value: "1.5 ± 0.4 mJy/beam"
    dim: "RACS-low map blurred to 45 arcsec"
  - label: "2020-2022, 1.3675 GHz"
    value: "1.6 ± 0.4 mJy/beam"
    dim: "RACS-mid map blurred to 45 arcsec, the NVSS resolution"
  - label: "Expected from star formation"
    value: "1.6 to 2.2 mJy"
    dim: "At 1.4 GHz, from the IRAS infrared brightness"
  - label: "Distance"
    value: "about 126 Mpc (z = 0.0288)"
    dim: "Redshift from NED"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy per 45 arcsec beam)"
    y_ref: 0
    series:
      - label: "1993-1996 (NVSS map)"
        points: [[1.4, 26.87, 0.60]]
      - label: "2019-2022 (RACS-low and RACS-mid maps)"
        points: [[0.8875, 1.52, 0.44], [1.3675, 1.61, 0.39]]
reproduce:
  command: "python findings/code/j0404-1630-radio-fading/check_radio.py"
  files:
    - path: findings/code/j0404-1630-radio-fading/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j0404-1630-radio-fading/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS catalogue (HEASARC); RACS, VLASS and IRAS Faint Source catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ATCA (Drake et al. 2003), CSIRO ASKAP (RACS), IRAS"
  measured_by: "Survey catalogues; Drake et al. 2003 (ATCA); map values and comparison by Claude (Anthropic)"
  found_by: "Fading: Nikolaj Gregorcic Möller, using Claude (Anthropic). Radio excess and steep spectrum: Drake et al. 2003"
data:
  survey: "NVSS, RACS, VLASS, IRAS"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look, IRAS Faint Source Catalog 2.0"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record and list of 8 references)", "Transient Name Server (15 arcsec)", "OpenAlex full text (8 name forms)", "Drake et al. 2003 (astro-ph/0306573)", "Drake et al. 2004 (AJ 128, 969)", "Web search", "Skydex"]
  result: "None of these reports radio fading of this galaxy. Drake et al. 2003 found its radio excess and steep spectrum and did not explain the spectrum. The object is not in their 2004 radio follow-up. The other NED references were checked by title only. SIMBAD could not be queried. Papers in preparation that compare NVSS with RACS may include it."
reported_to: "not yet"
---

## Plain-language summary

In the 1990s this spiral galaxy had a small, strong radio source at its centre. Astronomers noticed that its signal was odd and could not explain why. Today the strong source is gone, and what is left is about what the galaxy's own newborn stars should produce.

## Introduction

[Drake et al. (2003)](https://doi.org/10.1086/378714) listed this galaxy, as F04023-1638, among infrared galaxies that emit more radio than their star formation explains. They also noted that its radio spectrum falls unusually fast with frequency, and wrote that the cause was not clear. We came to it from another direction, in a search for radio sources that have disappeared since the 1990s.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps (2020-2022), at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept isolated sources above 8 mJy in NVSS that are now below a quarter of that, removed those near planets, and required a point-like shape in NVSS.

Around this galaxy, 29 other sources have a median RACS-mid to NVSS ratio of 1.03, with a scatter of 0.09, and none is below 0.64. The change therefore does not come from calibration.

## Results

| Data | Date | Frequency (GHz) | Brightness |
|---|---|---|---|
| NVSS map | 1993-1996 | 1.4 | 26.9 ± 0.6 mJy/beam |
| ATCA, Drake et al. | 1996-1998 | 4.8 | 5.3 mJy |
| ATCA, Drake et al. | 1996-1998 | 8.6 | 0.7 mJy |
| RACS-low, at 45" | 2019-2020 | 0.8875 | 1.5 ± 0.4 mJy/beam |
| RACS-mid, at 45" | 2020-2022 | 1.3675 | 1.6 ± 0.4 mJy/beam |

NVSS and the blurred RACS maps have the same 45" resolution, so faint emission spread over the galaxy is counted in both. In the sharp RACS-mid map the peak is 1.0 ± 0.2 mJy/beam, and the source is extended.

Dates are survey ranges, and the ATCA dates are those of the whole programme. Map errors are the local noise.

The NVSS source is less than 1" from the galaxy in AllWISE. We found no source at this position in the VLASS (30" radius) or RACS-high (45" radius) catalogues, so the compact source is also absent from later surveys at higher resolution.

**What remains looks like ordinary star formation.** The IRAS Faint Source Catalog gives 0.30 Jy at 60 μm and an upper limit of 0.68 Jy at 100 μm. With the usual relation between infrared and radio emission in galaxies ([Yun et al. 2001](https://doi.org/10.1086/323145)), and assuming that the 100 μm value is at least as large as the one at 60 μm, the galaxy should give 1.6 to 2.2 mJy at 1.4 GHz. RACS-mid shows 1.6 ± 0.4. In NVSS it was more than ten times above this.

At 126 Mpc the NVSS power is about 5 × 10²² W/Hz at 1.4 GHz.

## Discussion

The bright source was seen in the 1990s by two telescopes, the VLA and the ATCA, so it was not an error in one map. If the galaxy's own emission is all that remains, the source itself may have faded by much more than 17 times.

The cause is open. A star torn apart by a black hole, a jet that switched off, a small jet pointed at us that varies, and a very luminous supernova near the centre are all possible.

Fading may also explain part of the steep spectrum. The slope between 1.4 and 4.8 GHz compares observations made up to about five years apart, and a source that was fading would look steeper than it was. This does not explain the slope between 4.8 and 8.6 GHz, which comes from the same ATCA programme. That slope is uncertain, however: the 0.7 mJy at 8.6 GHz is below the typical 3-sigma limit of about 1.7 mJy/beam that the authors give.

Cautions. There are only two epochs near 1.4 GHz, so we do not know when the source peaked or how fast it faded. The PMN survey lists 83 ± 11 mJy at 4.85 GHz here in 1990, but its wide beam mixes several neighbouring sources, so we do not use it. A deep high-resolution radio image and an optical spectrum of the centre would help to separate the explanations.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
