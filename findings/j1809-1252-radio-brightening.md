---
id: j1809-1252-radio-brightening
name: "WISEA J180918.78+125245.2"
short_description: "A galaxy that radio telescopes could not see in the 1990s is now a clear radio source, more than 7 times brighter."
claim: "The galaxy WISEA J180918.78+125245.2 was not detected at 1.4 GHz by NVSS in 1993-1996 (brightest pixel at the position 0.55 mJy/beam, noise 0.46 mJy/beam) and is a 15.2 ± 0.9 mJy/beam source at 1.37 GHz in RACS-mid (November 2021), a rise of more than 7 times (3 sigma). VLASS and RACS-low had already detected it in April 2019, nine days apart. We found no earlier report of this brightening."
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
  ra_deg: 272.328286
  dec_deg: 12.879391
  epoch_mjd: null
identifiers:
  - "WISEA J180918.78+125245.2"
  - "VLASS1QLCIR J180918.80+125245.3"
  - "RACS-MID J180918.8+125246"
summary_rows:
  - label: "1993-1996, 1.4 GHz"
    value: "0.55 mJy/beam, not detected"
    dim: "NVSS map, brightest pixel at the position; noise 0.46, ceiling 1.9 mJy/beam (3 sigma)"
  - label: "15 April 2019, 3 GHz"
    value: "12.9 ± 0.2 mJy"
    dim: "VLASS epoch 1.2 quick look, total; absolute scale uncertain by about 10%"
  - label: "24 April 2019, 0.8875 GHz"
    value: "8.0 ± 0.3 mJy/beam"
    dim: "RACS-low catalogue, peak; total 8.7 ± 0.6 mJy"
  - label: "7 November 2021, 1.3675 GHz"
    value: "15.2 ± 0.9 mJy/beam"
    dim: "RACS-mid catalogue, peak; total 17.6 ± 1.4 mJy"
  - label: "RACS-high, 1.6555 GHz"
    value: "14.5 ± 1.5 mJy/beam"
    dim: "RACS-high catalogue, peak; total 15.2 ± 1.6 mJy"
  - label: "Distance"
    value: "about 550 Mpc (z = 0.114)"
    dim: "Photometric redshift from infrared and optical colours; no spectrum yet"
viewer_data:
  plot:
    mode: scatter
    x_label: "Frequency (GHz)"
    y_label: "Radio brightness (mJy per beam)"
    y_ref: 0
    series:
      - label: "1993-1996, not detected (NVSS map value)"
        points: [[1.4, 0.55, 0.46]]
      - label: "April 2019 (RACS-low peak, VLASS total)"
        points: [[0.8875, 8.029, 0.326], [3.0, 12.926, 0.223]]
      - label: "Later RACS catalogue peaks (RACS-mid, RACS-high)"
        points: [[1.3675, 15.24, 0.94], [1.6555, 14.5, 1.5]]
reproduce:
  command: "python findings/code/j1809-1252-radio-brightening/check_radio.py"
  files:
    - path: findings/code/j1809-1252-radio-brightening/check_radio.py
      label: Measures the position in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j1809-1252-radio-brightening/map_values.csv
      label: Values measured in the three maps
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); RACS and VLASS catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, VLASS), CSIRO ASKAP (RACS)"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, RACS, VLASS"
  release: "RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look"
  usage_rules: "Public survey data."
known_check:
  date: "2026-12-29"
  sources: ["NED (object record)", "Transient Name Server (10 arcsec)", "OpenAlex full text (3 name forms)", "Kunert-Bajraszewska et al. (arXiv:2412.07702)", "Chen et al. (arXiv:2410.06210)", "Zhang et al. (arXiv:2208.08308)", "Somalwar et al. (VLASS tidal disruption events)", "Skydex"]
  result: "None of these reports a radio brightening of this galaxy. NED counts 6 references for it, which we did not read. Its present radio emission is in the VLASS and RACS catalogues. SIMBAD could not be queried, and Klare et al. (arXiv:2608.15711) could not be read in full. Larger VLASS transient samples that are not yet published may include it."
reported_to: "not yet"
---

## Plain-language summary

The light of this galaxy left it about 1.5 billion years ago. Radio telescopes saw nothing there in the 1990s, and by 2019 it was a clear radio source. Something at its centre may have switched on, perhaps a jet of matter launched by its giant black hole.

## Introduction

A few dozen galaxies are known to have turned on in radio within decades. They may show jets just after launch, or the late glow of a star torn apart by a black hole. Each new case helps to measure how often this happens.

## Methods

We compared the NVSS maps (1993-1996) with the RACS-mid maps, at nearly the same frequency, between declinations -40° and +49°. RACS-mid was blurred to the NVSS resolution and scaled to agree with NVSS in each area. We kept sources that rose at least 3.4 times and are now brighter than 9 mJy, and checked them again in the sharp RACS maps. The short list has 33 sources. It includes [RX J0136.9-3510](https://skydex.org/rx-j0136-3510-radio-brightening), [WISEA J091635.69-385820.6](https://skydex.org/j0916-3858-radio-brightening) and seven brightenings already published by other teams, none of which was given as an input. Around this galaxy, 77 other sources have an average RACS-mid to NVSS ratio of 0.99, with a scatter of 6%, so the rise does not come from calibration.

## Results

| Survey | Date | Frequency (GHz) | Peak (mJy/beam) | Total (mJy) |
|---|---|---|---|---|
| NVSS | 1993-1996 | 1.4 | below 1.9 | not detected |
| VLASS 1.2 | 15 April 2019 | 3.0 | 12.3 ± 0.1 | 12.9 ± 0.2 |
| RACS-low | 24 April 2019 | 0.8875 | 8.0 ± 0.3 | 8.7 ± 0.6 |
| RACS-mid | 7 November 2021 | 1.3675 | 15.2 ± 0.9 | 17.6 ± 1.4 |
| RACS-high | date not retrieved | 1.6555 | 14.5 ± 1.5 | 15.2 ± 1.6 |

The VLASS position lies 0.3" from the galaxy in AllWISE, and VLASS measures a size below 1", or about 2 kpc. At the photometric distance the present power is about 5 × 10²³ W/Hz at 1.4 GHz; in the 1990s it was below about 7 × 10²² W/Hz.

The two observations of April 2019 are nine days apart and give a spectrum that rises with frequency (spectral index +0.33 ± 0.07). That is usual in compact, young or active sources, and unusual in old, extended ones.

## Discussion

The data do not show when the source switched on, only that it happened between the 1990s and April 2019. The April 2019 spectrum predicts about 10 mJy at 1.37 GHz, less than the 17.6 mJy that RACS-mid measured in 2021. The source may have kept growing, but a curved spectrum could also explain the difference. The likelier explanations are a new jet or a star torn apart by the black hole; these data cannot separate them.

Three cautions. The distance is an estimate from colours and needs an optical spectrum. The RACS-mid catalogue marks the source as slightly resolved, while VLASS and RACS-high show it as compact. We could not consult every database on the date of this entry (see the prior-work check above).

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
