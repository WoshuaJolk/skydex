---
id: landolt-standards-sa114-750-sa95-190
name: 'SA 114-750 and SA 95-190: two of Landolt''s standard stars change by 1 to 2% every 3.2 days'
short_description: Two stars used to calibrate brightness are not steady. Each changes by 1 to 2% every 3.2 days
claim: "Two of Landolt's UBVRI standard stars vary with steady periods: SA 114-750 (V 11.9, also UKIRT infrared standard FS 30) every 3.2352 days and SA 95-190 (V 12.6) every 3.2111 days. In Gaia G the full swing is about 22 and 15 mmag (1 mmag = 0.001 mag). TESS shows the same periods, and up to 2025 and 2026 the maxima come when Gaia's data of 2014 to 2020 predict them. Neither the variability nor the periods are new: Maíz Apellániz et al. (2023) flag both stars, Gaia DR4's automatic tables list both periods, and the ATLAS candidate list (Heinze et al. 2018) has 3.233 days as one of three different periods for SA 114-750, marked 'dubious'. Green et al. (2023) already list 3.226 days for SA 95-190 from TESS. We found no text that points out that these variables are standard stars, and no earlier TESS period for SA 114-750."
claim_type: confirmation of variability flagged in catalogues
kind: variable photometric standard stars
uat:
- Flux calibration
- Broadband photometry
- Variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/landolt-standards-sa114-750-sa95-190/figure.webp
  figure_caption: 'Brightness folded on the period, two cycles shown. Left: Gaia G. Middle: TESS, small dots 2-hour means, large dots medians; the line is the curve fitted to Gaia. Right: a comparison star treated the same way.'
coords:
  ra_deg: 340.43621
  dec_deg: 1.21001
  epoch_mjd: null
identifiers:
- SA 114-750
- FS 30
- Gaia DR4 2654543161934285440
- SA 95-190
- TYC 66-990-1
- Gaia DR4 3257495135081851904
summary_rows:
- label: SA 114-750 (FS 30), period
  value: 3.2352 days
  dim: Gaia 2014-2019, TESS 2021, 2022, 2023, 2025
- label: SA 95-190, period
  value: 3.2111 days
  dim: Gaia 2014-2020, TESS 2018 and 2026
- label: Full swing in Gaia G
  value: about 22 and 15 mmag (2.1% and 1.4%)
  dim: 1 mmag = 0.001 mag
- label: Maxima in TESS
  value: within 0.03 of a period of Gaia's prediction
  dim: errors 0.003 to 0.022, all six sectors
- label: Comparison stars in TESS
  value: 0.0 to 0.9 mmag half-amplitude
  dim: the two standards 7 to 14 mmag
reproduce:
  command: 'cd findings/code/landolt-standards-sa114-750-sa95-190/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/landolt-standards-sa114-750-sa95-190/README.md
    label: What each file is, methods, second analysis
  - path: findings/code/landolt-standards-sa114-750-sa95-190/measure.py
    label: Recomputes the quoted numbers
  - path: findings/code/landolt-standards-sa114-750-sa95-190/gaia.csv
    label: Gaia brightness of the two stars and Feige 56
  - path: findings/code/landolt-standards-sa114-750-sa95-190/tess.csv
    label: TESS brightness, 2-hour means, with comparison stars
  - path: findings/code/landolt-standards-sa114-750-sa95-190/neighbours.csv
    label: The same periods in 987 other Gaia stars nearby
  - path: findings/code/landolt-standards-sa114-750-sa95-190/shared.csv
    label: Change shared by the steady stars nearby at each Gaia passage
  - path: findings/code/landolt-standards-sa114-750-sa95-190/standards.csv
    label: Gaia scatter of 943 Landolt stars
  - path: findings/code/landolt-standards-sa114-750-sa95-190/control_stars.csv
    label: Gaia scatter of 11,674 other stars
  - path: findings/code/landolt-standards-sa114-750-sa95-190/make_tables.py
    label: Makes the light-curve tables from the public files
  - path: findings/code/landolt-standards-sa114-750-sa95-190/group_scatter.py
    label: Measures scatter and colour behaviour for the group comparison
  - path: findings/code/landolt-standards-sa114-750-sa95-190/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Gaia DR4 epoch photometry files from ESA and TESSCut cut-outs from MAST. The raw files are not attached.
credit:
  observed_by: ESA Gaia (DPAC); NASA TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'ATLAS candidate list (Heinze et al. 2018; 3.233 days as one of three periods for SA 114-750, marked dubious), Maíz Apellániz et al. (2023; both flagged as variable), Green et al. (2023; TESS period of SA 95-190), Gaia DPAC (DR4 tables; both periods). Recognised as standard stars, and Gaia compared with TESS, by Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: Gaia DR4; TESS
  release: Gaia DR4 epoch photometry and variability tables; TESS full-frame images, sectors 5, 42, 46, 49, 56, 70, 92 and 109
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TESS: NASA, through MAST at STScI; cut-outs with TESSCut (Brasseur et al. 2019). Catalogue look-ups through VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-27'
  sources:
  - ADS full text by star name (SA 114-750, FS 30, SA 95-190, TYC 66-990-1, both Gaia numbers) and by topic; arXiv
  - AAVSO VSX (VizieR copy with data to October 2026; the live site gave errors), Gaia DR3 variability classes, TESS list of Fetherolf et al. (2023), ATLAS variables
  - Skydex (local copy of all entries, and pull requests), GitHub, a local index of Zenodo records
  - Gaia DR4 variability tables; curated Landolt list of Pancino et al. (2022)
  - VizieR journal tables at both positions (26 groups; AJ, ApJS, ApJ, A&A, MNRAS and others, mostly since 2018)
  result: "Both stars are flagged as variable in G, BP and RP by Maíz Apellániz et al. (2023, J/A+A/677/A137), one of them under the name SA 114-750. Gaia DR4 flags both as variable and lists 0.30907 and 0.31141 cycles per day, without a class. The ATLAS candidate list (Heinze et al. 2018, J/AJ/156/241) has both as 'dubious'; its first, raw period is 3.2332 days for SA 114-750 (its other two are 5.78 and 1.18 days); for SA 95-190 it gives 1.35, 395 and 1.99 days, none of them ours. Green et al. (2023, J/MNRAS/522/29), who searched TESS for close binaries, list 3.2257 days for SA 95-190 in their table of all targets, with score 0 (not a candidate). Neither star is in VSX. Gaia DR4 also gives SA 95-190 a poorly constrained orbit of 1,941 ± 386 days (significance 1.1). SIMBAD was offline."
reported_to: not yet
---

## Plain-language summary
Astronomers measure brightness by comparing with standard stars, which should not change. Two on Arlo Landolt's much-used list, SA 114-750 and SA 95-190, brighten and fade by 1 to 2% every 3.2 days, and have kept time since 2014.

## Results
| | SA 114-750 (FS 30) | SA 95-190 |
|---|---|---|
| Period (days) | 3.23522 ± 0.00003 | 3.21115 ± 0.00003 |
| Brightest at (BJD, TDB) | 2458599.33 | 2458599.90 |
| Half-amplitude, Gaia BP (blue) / G (broad) / RP (red) (mmag) | 10 / 11 / 14.5 | 6 / 7 / 8 |
| Half-amplitude, TESS (mmag) | 12 to 14.5 | 7 to 8 |

The ranges cover three separate analyses, one made without knowing the result.

The two are not odd ones out. Of 851 Landolt stars, 68 (8.0 ± 0.9%) scatter in Gaia G by more than 5 mmag beyond the noise usual at their brightness, and BP and RP follow. Among Gaia stars of like brightness and colour in the same fields it is 7.1% (a second analysis: 7.4 and 6.9%). The shares depend on how comparison stars are matched, but in no version are Landolt's standards clearly steadier.

**In use.** SA 114-750 was one of two infrared references at Gemini in 2019 (Fraser et al. 2023, arXiv:2206.04068) and is in a 2026 infrared list (Górski et al., arXiv:2511.02945). The curated list of Pancino et al. (2022) marks neither star as variable.

## Ruled out
| Explanation | Check |
|---|---|
| Chance | the period explains 96% and 92% of the variance in Gaia G; the best of 50 shuffled copies 42% |
| Gaia's scanning rhythm or errors | steady stars nearby, measured in the same passages, share a wave of only 0.1 and 0.4 mmag at these periods; without it the half-amplitudes in G are 11.2 and 6.9 mmag. In 424 and 563 stars tested nearby the periods explain at most 25% and 36% of the variance |
| TESS camera effects | comparison stars in the same sectors: at most 0.9 mmag |
| A neighbour's light | Gaia separates the stars and sees the change in the standards themselves. The four brightest stars within 60 arcsec of SA 114-750 (2.5 to 5.2 magnitudes fainter) do not show the period; SA 95-190 has none brighter than G 20 |

**Why nearly the same period?** Not because of an instrument: Gaia and TESS observe in different patterns, yet agree on each star's period and times of maximum. The stars are 78 degrees apart, in different TESS sectors, and neither follows the other's period (it explains 5% and 16% of the variance in Gaia). We take the likeness as chance.

## Limits
- The cause is open. If a star has two similar maxima per turn, its true cycle is twice as long.
- We have no infrared series, so the swing of FS 30 in J, H and K is unknown.
- A calibration that rests on a single observation of one of these stars can be off by about 1%, at worst 1.6% (SA 114-750 in red light). Landolt's published values, averages of 68 and 44 observations, should suffer less.

## Earlier work
Standards: Landolt (1992, 2009), Hawarden et al. (2001). Variability: ATLAS (Heinze et al. 2018, arXiv:1804.02132), Maíz Apellániz et al. (2023, arXiv:2304.14249), Green et al. (2023, arXiv:2211.06194; SA 95-190 in TESS), Gaia DR4. Variable standards are not new: Landolt (2009) himself noted that T Phe B is the eclipsing binary RW Phe and SA 106-1024 (also UKIRT FS 24) the pulsating star IP Vir, and Smith (1992) suspected SA 103-526. Feige 56, one of Gaia's own flux standards, is also known to vary: Rubin et al. (2022, arXiv:2205.01116) advise against it, and VSX lists 2.5359 days, which TESS confirms.
