---
id: tess-variability-catalogue-wrong-stars
name: 'One in five of the 2.4- to 7.2-hour rhythms in a TESS variable star catalogue belongs to a neighbouring star'
short_description: One in five of the 2.4- to 7.2-hour rhythms in a TESS star catalogue belongs to a star nearby on the sky
claim: 'Of 3,900 signals with periods of 0.1 to 0.3 days tested in the TESS variability catalogue of Fetherolf et al. (2023), 773 (19.8 ± 0.7%) are the rhythm of another star 2 to 126 arcsec away in Gaia DR4 light curves; 0.2 are expected by chance. Periods from the VSX catalogue alone give the same share for the whole catalogue (995 of 4,889, 20.4%). At 0.3 to 1 day it is 3%, and below 0.1 and from 1 to 5 days under 1%.'
claim_type: archival audit
kind: variable star catalogue audit
uat:
- Variable stars
- Astronomy databases
- Light curves
- Eclipsing binary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/tess-variability-catalogue-wrong-stars/figure.webp
  figure_caption: 'Left: share of listed rhythms found on a neighbour. Right: listed time of maximum against that of the neighbour in Gaia.'
coords: null
identifiers:
- TESS-SVC
- TESS Stellar Variability Catalog
summary_rows:
- label: Listed periods of 0.1 to 0.3 days
  value: 773 of 3,900 on a neighbour (19.8%)
  dim: 0.2 expected by chance
- label: Same, from VSX periods alone
  value: 995 of 4,889 (20.4%)
  dim: whole catalogue; about 5 by chance
- label: Listed stars cooler than 6,500 K, 300 to 3,000 ppm
  value: 359 of 551 (65%)
  dim: same periods
- label: List
  value: 1,380 signals up to 5 days, each with the neighbour's Gaia number
  dim: about 4 by chance
reproduce:
  command: 'cd findings/code/tess-variability-catalogue-wrong-stars/ && uv run --with numpy,pandas python check.py'
  files:
  - path: findings/code/tess-variability-catalogue-wrong-stars/README.md
    label: Files, columns, rules and weak points
  - path: findings/code/tess-variability-catalogue-wrong-stars/wrong_star_signals.csv
    label: The list, 1,380 signals and the star each belongs to
  - path: findings/code/tess-variability-catalogue-wrong-stars/short_signals.csv
    label: All 4,889 signals of 0.1 to 0.3 days, with verdicts
  - path: findings/code/tess-variability-catalogue-wrong-stars/check.py
    label: The numbers on this page, from the tables
  - path: findings/code/tess-variability-catalogue-wrong-stars/counts.csv
    label: Signals tested and found, with borrowed periods
  - path: findings/code/tess-variability-catalogue-wrong-stars/counts_fine.csv
    label: The same in finer steps, for the figure
  - path: findings/code/tess-variability-catalogue-wrong-stars/gaia_test.py
    label: The Gaia test, on three examples
  - path: findings/code/tess-variability-catalogue-wrong-stars/examples.csv
    label: Gaia light curves of the examples
  - path: findings/code/tess-variability-catalogue-wrong-stars/vsx_check.py
    label: The VSX check, from the raw public tables
  - path: findings/code/tess-variability-catalogue-wrong-stars/listed_star_check.csv
    label: Gaia's view of the listed star itself, 323 cases
  - path: findings/code/tess-variability-catalogue-wrong-stars/pixel_check.csv
    label: 58 random cases in the TESS pixels
  - path: findings/code/tess-variability-catalogue-wrong-stars/sky_check.csv
    label: The subtracted sky level in 20 light curve files
  - path: findings/code/tess-variability-catalogue-wrong-stars/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public TESS-SVC v1.0 tables (MAST), Gaia DR4 epoch photometry (ESA), the VSX table (AAVSO), TESS image cut-outs and SPOC light curves (MAST). Only the light curves of three examples are attached.
credit:
  observed_by: NASA TESS; ESA Gaia; the observers and surveys collected in VSX
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents, for the share and the list. That neighbours contaminate TESS light curves is well known, and Skarka & Henzl (2024) had already found 9 such false entries in this catalogue. The case of HD 168578 was found by Anton Wilhelm Doos (Skydex entry toi-4451-b). Most of the neighbours are variables found by others (1,251 of 1,375 are in VSX).'
data:
  survey: TESS, Gaia DR4, VSX
  release: TESS-SVC v1.0 (sectors 1 to 26); Gaia DR4 epoch photometry; VSX of 2026-11-16
  usage_rules: 'Public data. TESS is funded by NASA''s Science Mission Directorate; data via MAST at STScI. TESS-SVC: Fetherolf et al. 2023, doi:10.17909/f8pz-vj63. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). VSX: International Variable Star Index, operated at AAVSO, Cambridge, Massachusetts, USA (Watson et al. 2006). Hipparcos catalogue via VizieR.'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex entries, follow-ups and pull requests
  - ADS (full text and the papers that cite Fetherolf et al. 2023), arXiv, VizieR, GitHub, local copies of 22 public result archives, a local index of Zenodo records
  - 'Read for this question: Fetherolf et al. 2023 (arXiv:2208.11721), Skarka et al. 2022 (arXiv:2207.12922), Skarka & Henzl 2024 (arXiv:2406.12578), Higgins & Bell 2023 (arXiv:2204.06020), Pedersen & Bell 2023 (arXiv:2304.05706), Ramsay et al. 2022 (arXiv:2202.06888), Olmschenk et al. 2024 (arXiv:2402.12369), Boyle et al. 2026 (arXiv:2603.05586), Kliapets et al. 2026 (arXiv:2604.12758)'
  result: 'Skarka & Henzl (2024) report 9 such false entries among the 1,141 stars they share with this catalogue. We found no measurement of the share for the whole catalogue and no list. For TESS eclipsing binaries, the Skydex entry vultur-eb-catalogue-purity measures how often the eclipses of other catalogues come from a neighbour. The public gaia-tess-eb-atlas (Dominic Oddo) compares 4,526 TESS eclipsing binaries with Gaia DR4 light curves, calls 487 (11%) off target, and plans the same test of neighbours. We did not search in depth for earlier reports of the upside-down signals and do not call them new.'
reported_to: not yet
---

## Plain-language summary
TESS has large pixels, so a variable star can leave its rhythm in the light curve of a brighter star nearby. We checked a catalogue of 84,046 stars that vary in TESS data. Of its rhythms between 2.4 and 7.2 hours, one in five belongs to another star, up to two arcminutes away on the sky. Over all periods it is about 2 in 100.

## Introduction
Fetherolf et al. (2023) list 94,933 periodic signals. They left out stars with much stray light from known neighbours (contamination ratio above 0.2); for 37% of the signals the tables give no ratio. Neighbours still slip in: Skarka & Henzl (2024) compared periods with known variables within 100 arcsec, found 9 cases among 1,141 stars of this catalogue and warned that such cases are far more common than thought. Higgins & Bell (2023) wrote a program that finds the true source in the pixels; with it, Pedersen & Bell (2023) traced the signals of three supergiants to neighbours. Coughlin et al. (2014) used matching periods to find contamination in Kepler data. For TESS eclipsing binaries, the public gaia-tess-eb-atlas of Dominic Oddo finds from Gaia DR4 light curves that the eclipses of 487 of 4,526 (11%) are probably on another star. Our test case was HD 168578, whose 0.189-day rhythm Anton Wilhelm Doos had traced to a contact binary (two stars so close that they touch) 7 arcsec away (Skydex entry toi-4451-b). We add the share for this catalogue and a list of 1,380 signals with the star each belongs to.

## Methods
For 75,250 signals (79%; the rest lies in sky we keep closed for another test) we searched the Gaia DR4 light curves of all stars within 126 arcsec for the listed period. It must be the neighbour's own strongest rhythm, or a simple fraction of it, and the neighbour must be bright enough to cause the signal (we allowed up to 1.5 times its light, because TESS and Gaia see different colours; 131 of the 1,380 need more than all of it). Periods borrowed from other listed stars give the chance rate. The second check used only periods from the VSX catalogue.

## Results

| Listed period | Tested | On a neighbour | By chance | Share |
|---|---|---|---|---|
| Under 0.1 d | 4,275 | 39 | 0 | 0.9% |
| 0.1 to 0.3 d | 3,900 | 773 | 0.2 | 19.8 ± 0.7% |
| 0.3 to 1 d | 15,091 | 459 | 0.4 | 3.0 ± 0.1% |
| 1 to 2 d | 11,199 | 66 | 0.4 | 0.6% |
| 2 to 5 d | 18,417 | 43 | 3 | 0.2% |
| Over 5 d | 22,368 | 22 | 15 | no clear excess |

- **0.1 to 0.3 d:** VSX alone gives the same share, 995 of all 4,889 signals (20.4%), of which Gaia puts about 1% on the listed star. Gaia confirms 900 of its 3,900 on the listed star and leaves 2,227 open, most too weak for it.
- **Worst group:** listed stars cooler than 6,500 K with amplitudes of 300 to 3,000 parts per million at these periods: 359 of 551 (65%).
- **The neighbours:** four in five of the 773 are known eclipsing pairs, listed at half their orbital period.
- **Upside down:** 331 of the 1,337 cases up to 2 d are brightest when the neighbour is faintest. The likely cause is the sky level that the TESS pipeline measures near the star and subtracts: in 10 of the 12 such files we opened (8 clearly) it kept time with the neighbour, against 2 of 8 (1 clearly) for other cases.

| Ruled out | Test |
|---|---|
| Chance | Borrowed periods give 0.2 matches instead of 773 |
| Two stars with similar periods | In 768 of the 773 the maxima agree, or are exactly opposite, to 0.1 cycle; chance would give 4 in 10 |
| The listed star varies too (where testable) | TESS pixels, 58 random cases: nearer the neighbour in all 56 clear ones (median 3 arcsec from it, 46 from the listed star). Gaia: absent from the listed star in all 159 cases where it would show at 10 sigma or more; in 164 more at 5 to 10 sigma, hints are no more common than at other periods |

## Limits
- Up to 2 d the shares are lower limits: we looked only to 126 arcsec, and irregular neighbours are missed.
- A row of the list means that a neighbour has the listed rhythm and roughly enough light to cause it, not that the listed star is quiet: Gaia tests that firmly in only 159 of the 1,380 rows. About 4 rows are chance matches, most at 2 to 5 d.
- The limits of the worst group were chosen after a first look. In the sky not used for that, VSX gives 88 of 133 (66%). Its share for the whole group falls from 64% to 43% if periods must agree to 0.0007 per day instead of about 0.0045.
- A first run on a second TESS list (Gao et al. 2025) also found rhythms of neighbours, but was checked less carefully and is not reported here. We did not check published work that uses these periods.
