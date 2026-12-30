---
id: j0411-0141-radio-brightening
name: "WISEA J041116.24-014148.2"
short_description: "A star-forming galaxy that was a faint radio source in the 1990s is now about 6 times brighter."
claim: "The star-forming galaxy WISEA J041116.24-014148.2 (z = 0.0975) was a faint source of 2.3 ± 0.4 mJy at 1.4 GHz in NVSS (1993-1996) and is a point source of 14.1 ± 0.9 mJy/beam at 1.37 GHz in RACS-mid (January 2021), a rise of about 6 times and at least 3.8 times (3 sigma). We found no earlier report of this brightening."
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
  ra_deg: 62.81765
  dec_deg: -1.69676
  epoch_mjd: null
identifiers:
  - "WISEA J041116.24-014148.2"
  - "6dF J0411162-014149"
  - "NVSS J041116-014203"
  - "VLASS1QLCIR J041116.23-014148.3"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "2.3 ± 0.4 mJy"
    dim: "NVSS catalogue, faint detection"
  - label: "2017-2018, 3 GHz"
    value: "25.9 ± 0.3 mJy"
    dim: "VLASS epoch 1.1 quick look, total; absolute scale uncertain by about 10%"
  - label: "2019-2020, 0.8875 GHz"
    value: "10.9 ± 0.7 mJy/beam"
    dim: "RACS-low map value; resampled maps read 5-20% below the catalogue, which could not be reached"
  - label: "20 January 2021, 1.3675 GHz"
    value: "14.1 ± 0.9 mJy/beam"
    dim: "RACS-mid catalogue, peak; total 14.3 ± 0.9 mJy"
  - label: "Distance"
    value: "about 460 Mpc (z = 0.0975)"
    dim: "Spectroscopic redshift from the 6dF Galaxy Survey"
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
        points: [[3.0, 25.904, 0.285]]
      - label: "2019 to 2021 (RACS-low map value, RACS-mid catalogue peak)"
        points: [[0.8875, 10.86, 0.66], [1.3675, 14.06, 0.87]]
reproduce:
  command: "python findings/code/j0411-0141-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j0411-0141-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j0411-0141-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS catalogue (HEASARC); RACS-mid, VLASS and 6dFGS-NVSS catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS), 6dF Galaxy Survey"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS, 6dFGS"
  release: "RACS-low DR1, RACS-mid, VLASS epoch 1 quick look, 6dFGS DR3"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object page and list of its 3 references)", "Mauch & Sadler 2007 (catalogue entry)", "Transient Name Server (10 arcsec)", "OpenAlex full text (3 name forms)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (arXiv:2410.06210)", "Zhang et al. (arXiv:2208.08308)", "Somalwar et al. (VLASS tidal disruption events)", "Skydex"]
  result: "None of these reports a radio brightening of this galaxy. The three NED references are two redshift catalogues and the 6dFGS-NVSS radio catalogue of 2007, which lists it at 2.3 mJy and classes it as star-forming. Its present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried, and Klare et al. (arXiv:2608.15711) could not be read in full. Larger VLASS transient samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

The light of this galaxy left it about 1.3 billion years ago. In the 1990s it was a faint radio source, as galaxies that form many stars usually are. By 2021 it had become about 6 times brighter. Something new seems to shine at its centre, perhaps a jet of matter launched by its giant black hole.

## Introduction

A few dozen galaxies are known to have brightened strongly in radio within decades. They may show jets just after launch, or the late glow of a star torn apart by a black hole. This one stands out because its state before the change is on record: a study of 2007 classed it as an ordinary star-forming galaxy from its optical spectrum.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources, among them [RX J0136.9-3510](https://skydex.org/rx-j0136-3510-radio-brightening), [WISEA J091635.69-385820.6](https://skydex.org/j0916-3858-radio-brightening), [WISEA J180918.78+125245.2](https://skydex.org/j1809-1252-radio-brightening) and seven brightenings already published by other teams, none of which was given as an input. Around this galaxy, other bright sources within 3° have a median RACS-mid to NVSS ratio of 1.02, with a scatter of 8%, so the rise does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Brightness |
|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | 2.3 ± 0.4 mJy |
| VLASS 1.1 | 2017-2018 | 3.0 | 25.9 ± 0.3 mJy |
| RACS-low (map value) | 2019-2020 | 0.8875 | 10.9 ± 0.7 mJy/beam |
| RACS-mid | 20 January 2021 | 1.3675 | 14.1 ± 0.9 mJy/beam |

The VLASS position lies 0.2" from the galaxy in AllWISE, and VLASS measures a size below 1", or about 2 kpc. RACS-mid also shows a point source. At the spectroscopic distance the present power is about 3.7 × 10²³ W/Hz at 1.4 GHz, against about 6 × 10²² W/Hz in the 1990s.

## Discussion

The 1990s emission can come from star formation, which does not change in a few decades. The extra 12 mJy therefore points to a new, compact source, already present in 2017-2018. The likelier explanations are a new jet or a star torn apart by the black hole; these data cannot separate them.

The source is brighter at 3 GHz than at 1.37 GHz, as young or active compact sources often are. The two measurements are about three years apart, so part of that difference may be fading.

Three cautions. The NVSS catalogue position is 15" from the galaxy, which is within what is expected for so faint a source, so the match is likely but not certain; if the old source were another object, the rise would be larger. The NVSS value itself is only 6 times its error. We could not consult every database on the date of this entry (see the prior-work check above).

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
