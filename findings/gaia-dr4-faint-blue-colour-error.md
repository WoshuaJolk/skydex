---
id: gaia-dr4-faint-blue-colour-error
name: "Faint Blue Stars in Gaia DR4 Are Too Red by 5 to 30 Thousandths of a Magnitude, Depending on Their Colour"
short_description: "Near magnitude 19 the Gaia DR4 colour error of white dwarfs and other blue stars depends on their own colour"
claim: "Gaia DR4 BP-RP of white dwarfs near G 19, relative to G 16-17 and measured against DELVE DR2 colours (9,564 and 977 stars), is too red by 19.3 +- 0.8 mmag on average. The error depends on colour: 5 +- 2 mmag for the hottest (g-r below -0.3) and 30 +- 2 at g-r -0.2 to 0.1. The BP part (9 mmag) is about the same for all and follows the published correction for cooler stars; the difference sits in G-RP. There, other white dwarfs measured with Pan-STARRS repeat it: -3.5 +- 3.3 against 14.9 +- 1.6 mmag, a difference of 18 +- 3.5. Ordinary blue stars of the same colour show 28 +- 3 mmag in BP-RP, so this is not special to white dwarfs. A correction table by magnitude and colour is given."
claim_type: audit
kind: catalogue-test
uat:
  - "White dwarf stars"
  - "Broad band photometry"
  - "Astronomy data analysis"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Gaia DR4 BP-RP"
summary_rows:
  - label: "White dwarfs of 8,000 to 13,000 K"
    value: "30 mmag too red"
    dim: "+- 2; g-r -0.2 to 0.1, G near 19"
  - label: "White dwarfs above about 17,000 K"
    value: "5 mmag too red"
    dim: "+- 2; g-r below -0.3"
  - label: "Other white dwarfs, Pan-STARRS"
    value: "G-RP differs by 18 mmag"
    dim: "+- 3.5; g-r -0.2 to 0.1 against below -0.3"
  - label: "Ordinary blue stars"
    value: "28 mmag too red"
    dim: "+- 3; same colour as the first row"
  - label: "Control: Gaia DR3, same stars"
    value: "0 mmag"
    dim: "+- 1 in BP-RP"
reproduce:
  command: "python3 findings/code/gaia-dr4-faint-blue-colour-error/check.py"
  files:
    - path: findings/code/gaia-dr4-faint-blue-colour-error/white_dwarfs_delve_1.csv
      label: "White dwarfs with DELVE and Gaia colours, first half"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/white_dwarfs_delve_2.csv
      label: "White dwarfs with DELVE and Gaia colours, second half"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/blue_stars_delve.csv
      label: "Ordinary blue stars with DELVE and Gaia colours"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/white_dwarfs_legacy.csv
      label: "Other white dwarfs with Legacy Surveys DR9 north colours"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/correction_table.csv
      label: "Correction table for blue stars by magnitude and colour, with errors"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/white_dwarfs_panstarrs.csv
      label: "Other white dwarfs with Pan-STARRS colours"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/step.csv
      label: "G-RP error in steps of 0.25 mag, two surveys"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/published_correction.csv
      label: "Correction of Xu et al. (2026), table 1, G above 15.9"
    - path: findings/code/gaia-dr4-faint-blue-colour-error/chart.csv
      label: The numbers in the chart
    - path: findings/code/gaia-dr4-faint-blue-colour-error/check.py
      label: "Fits the colours again and recomputes the numbers (numpy, under a minute)"
  data_inputs: "White dwarf list of Gentile Fusillo et al. (2021); DELVE DR2, Legacy Surveys DR9 and Gaia DR3 at Astro Data Lab; Gaia DR4 photometry at the GAVO data centre; Pan-STARRS1 DR1 and its Gaia DR4 photometry at the ESA Gaia archive. Read on 2027-01-01 and 2027-01-02."
credit:
  observed_by: "ESA Gaia, DELVE, Pan-STARRS1 and the DESI Legacy Imaging Surveys"
  measured_by: "Gaia DPAC, DELVE, Pan-STARRS1 and Legacy Surveys photometry. Comparison by the author."
  found_by: "The trend with magnitude in ordinary stars: Xu et al. (2026) and Yang et al. (2026). Its dependence on colour in blue stars: Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Gaia data are open with credit to ESA/Gaia/DPAC. This research used the GAVO data centre and the Astro Data Lab at NSF NOIRLab, with public DELVE DR2, Pan-STARRS1 DR1 and Legacy Surveys DR9 data."
known_check:
  date: "2027-01-02"
  sources:
    - "Xu et al. (2026), arXiv:2612.43667; Yang et al. (2026), arXiv:2612.44251"
    - "Gaia DR4 documentation chapter 5, the DR4 known issues page, and the DR4 papers arXiv:2612.02792, 2612.03817, 2612.05304, 2612.06191 and 2612.18888"
    - "Zenodo, arXiv, DataCite, Crossref, two web searches and the Skydex index"
  result: "The growing redness of faint stars in DR4 is known from stars of 4,500 to 7,500 K. The DR4 validation paper notes that BP and RP brightness differ from the integrated spectra at faint magnitudes. A Zenodo record (25302625) tabulates the DR4 BP/RP flux excess by magnitude and colour, a related quantity; only its description was read. We found no measurement of the colour error for bluer stars. NASA ADS asked for a human check and was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-faint-blue-colour-error/chart.csv", "x": "g_r", "y": ["rp_part", "bp_part"], "line": ["rp_expected", "bp_expected"]}
    mode: "scatter"
    x_label: "DELVE colour g-r (hot stars at left)"
    y_label: "Gaia DR4 colour error, G 19 relative to G 16-17 (mmag)"
    series:
      - label: "G-RP, white dwarfs"
        style: points
        points:
          [[-0.435, -1.8], [-0.346, -4.4], [-0.276, 1.3], [-0.226, 11.7], [-0.173, 16.4], [-0.124, 18.8], [-0.075, 20.3], [-0.026, 18.8],
           [0.044, 21.4], [0.142, 12.8], [0.296, 11.3]]
      - label: "BP-G, white dwarfs"
        style: points
        points:
          [[-0.435, 9.4], [-0.346, 8.8], [-0.276, 11], [-0.226, 11.2], [-0.173, 9.6], [-0.124, 11.1], [-0.075, 6.9], [-0.026, 9.2],
           [0.044, 9.1], [0.142, 7.8], [0.296, 7.2]]
      - label: "G-RP, published correction"
        style: line
        points:
          [[-0.435, 5], [0.296, 5]]
      - label: "BP-G, published correction"
        style: line
        points:
          [[-0.435, 8.6], [0.296, 8.6]]
---

## Plain-language summary
Gaia measures the colour of a star by comparing its light in a blue and a red band. In the newest release, faint stars come out slightly too red. Two teams have measured this for stars like the Sun and cooler, and published a correction. We tested much bluer stars, mainly white dwarfs, against pictures from other telescopes. The hottest white dwarfs are almost right, while those of about 10,000 degrees are off by 3 per cent, twice what the published correction gives. Other blue stars of that colour share the error. The table below corrects for it.

## Methods
- **White dwarfs.** From the list of Gentile Fusillo et al. (2021): probability above 0.9, extinction below 0.15 mag, matched to DELVE DR2 within 1.5 arcsec, all four bands better than 0.05 mag.
- **Measurement.** The Gaia colour is fitted on the DELVE colours g-r, r-i and i-z using stars of G 16-17 only. The result is the median distance from that fit at G 18.75-19.25 minus the same at G 16-17. All values are relative to G 16-17. Errors come from resampling the stars.
- **Order of events.** The average was tested with a rule written before the DELVE colours were opened. The dependence on colour was noticed afterwards. Three further tests were then written down before their data were read: ordinary blue stars, and other white dwarfs with two other surveys. The Pan-STARRS test came last, when the others were known.

## Results

| DELVE g-r | Hydrogen white dwarf, about | BP-RP | BP-G | G-RP | DR3 BP-RP |
|---|---|---|---|---|---|
| -0.5 to -0.3 | above 17,000 K | +5.0 +- 1.9 | +9.0 | -3.5 | -1.1 |
| -0.3 to -0.2 | 13,000 to 17,000 K | +14.9 +- 2.1 | +11.0 | +6.2 | +1.0 |
| -0.2 to 0.1 | 8,000 to 13,000 K | +30.4 +- 1.5 | +9.4 | +19.3 | +1.6 |
| 0.1 to 0.4 | 6,000 to 8,000 K | +21.2 +- 2.9 | +8.1 | +12.0 | +0.7 |
| all | | +19.3 +- 0.8 | +9.6 | +10.2 | +0.1 |
| published correction | 4,500 to 7,500 K, ordinary stars | +13.6 | +8.6 | +5.0 | |

Values are in mmag; positive means too red. Medians of parts need not add up.

**Other white dwarfs.** Stars in none of the other samples, with Pan-STARRS colours (663 and 2,491 faint stars in the first and third row), give -3.5 +- 3.3 and +14.9 +- 1.6 mmag in G-RP. The difference, 18.4 +- 3.5, is 5.2 errors, just over the 5 we had asked for (other resamplings give 4.9 to 5.3). In BP-RP they give +11.5 +- 4.0 and +27.5 +- 2.8. A third set north of declination 33 degrees, with Legacy Surveys colours, gives a G-RP difference of 20.6 +- 4.2. That is 4.9 errors, under the same line.

**Ordinary blue stars.** Distant stars of g-r -0.2 to 0.1, chosen without any DR4 value and with quasars removed, give +28.3 +- 2.6 mmag in BP-RP (433 faint stars).

**Where it starts.** In the third row the G-RP error is near zero down to G 17.75 and reaches 15 mmag (DELVE) or 11 mmag (Pan-STARRS) at G 18-18.25. We looked at this after the tests.

**Correction.** Subtract these values (mmag, from the DELVE white dwarfs) from DR4 BP-RP:

| G | g-r -0.5 to -0.3 | -0.3 to -0.2 | -0.2 to 0.1 | 0.1 to 0.4 |
|---|---|---|---|---|
| 17.0-17.5 | 2 | 3 | 4 | 2 |
| 17.5-18.0 | 2 | 4 | 8 | 6 |
| 18.0-18.5 | 7 | 9 | 24 | 16 |
| 18.5-19.0 | 4 | 11 | 29 | 20 |
| 19.0-19.5 | 6 | 17 | 29 | 21 |

Errors are 1.3 to 3.4 mmag and are in the file, with the two parts. Applied to the Pan-STARRS stars near G 19, which had no part in it, the table leaves +7 +- 4 mmag in the first column and -0.5 +- 2.8 in the third. The published correction for cooler stars leaves -2 +- 4 and +14 +- 3.

**What it does to a white dwarf.** An error of 30 mmag makes a hydrogen white dwarf of 9,000 K look about 270 K cooler and 70 million years older, and one of 12,000 K about 460 K cooler.

## Limits
- The dependence on colour is described here, not explained.
- DR3 is used as a control for BP-RP only. Its BP-G and G-RP each drift by about 22 mmag in opposite directions, which cancels in BP-RP. Between G 18 and 19 DR3 BP-RP is itself about 6 mmag too blue.
- The published correction was measured on stars with BP-RP near 0.7 and redder. Nothing here speaks against it there.
- The correction needs a g-r colour from a ground survey, its colour steps are coarse, and the error changes quickly around g-r -0.25.
- Helium and hydrogen atmospheres were not separated.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic, and Freebuff, which ran the first measurement) under the author's direction; the author takes responsibility for all claims.*
