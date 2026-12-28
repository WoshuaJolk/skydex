---
id: gaia-dr4-rotation-periods-kepler-tess
name: "Most Gaia DR4 rotation periods we checked do not fit Kepler or TESS; Gold ones with 5 or more agreeing segments mostly fit TESS"
short_description: "Beyond chance, TESS fits 38% of 19,638 random Gaia DR4 Gold rotation periods: 10% with 2 segments, 82% with 5 or more"
claim: "For 53,098 random stars in Gaia DR4's table of rotation periods (G 14 to 16, period 0.3 to 10 days, wave of at least 0.01 mag, within about 500 parsecs, isolated), TESS fits 38% of the Gold, 14% of the Silver and 15% of the Bronze periods beyond chance, counting half and double periods as fits. Within Gold the share rises from 10% with 2 agreeing segments to 82% with 5 or more (Gaia's count includes the whole light curve when that agrees). It also depends on the size of Gaia's wave (Gold: 7% at 0.010 to 0.015 mag, 85% above 0.05 mag) and on the period: with 5 or more it is about 95% below 2 days and 65% from 2 to 10 days. The same test fits 98 ± 2% of known Kepler rotators and 81 ± 11% of known K2 rotators. Of 6,200 stars with a clear Kepler period, nearly all Bronze, an estimated 78 to 82% have a Gaia period that is not the star's; 48% of the 6,200 sit in two pile-ups at 31.8 and 46.8 days."
claim_type: archival audit
kind: test of catalogue rotation periods
uat:
- Stellar rotation
- Variable stars
- Period search
- Light curves
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-rotation-periods-kepler-tess/figure.webp
  figure_caption: 'Left: each dot is a star; equal periods lie on the middle line. Orange: Gaia periods under 20 days with a false-alarm probability below 1e-10 for the whole light curve; about 7% of these are not the star''s. Right: share of periods that fit TESS, chance matches removed; the lines show 1-sigma errors.'
coords: null
identifiers:
- Gaia DR4 vari_rotation_modulation best_rotation_period
summary_rows:
- label: Random stars, periods that fit TESS beyond chance
  value: Gold 38%, Silver 14%, Bronze 15%
  dim: G 14 to 16, Gaia period 0.3 to 10 days
- label: Gold with 5 or more agreeing segments
  value: 82 ± 1%
  dim: with 2 segments 10 ± 1%
- label: Known rotators, same test
  value: Kepler 98 ± 2%, K2 81 ± 11%
  dim: 78 and 69 stars
- label: 6,200 stars with a clear Kepler period
  value: 78 to 82% have another period in Gaia
  dim: nearly all Bronze; half and double periods count as right
reproduce:
  command: 'cd findings/code/gaia-dr4-rotation-periods-kepler-tess/ && uv run --with numpy python check.py'
  files:
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/README.md
    label: What each file is, how stars were drawn, what was planned
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/check.py
    label: Prints the numbers on this page
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/kepler_stars.csv
    label: 6,200 stars with Gaia and Kepler periods
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/kepler_light_curves.csv
    label: What Kepler's light curves of 212 stars show
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw1_1.csv
    label: Random stars, draw 1, part 1
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw1_2.csv
    label: Random stars, draw 1, part 2
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw1_3.csv
    label: Random stars, draw 1, part 3
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw1_4.csv
    label: Random stars, draw 1, part 4
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw1_5.csv
    label: Random stars, draw 1, part 5
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw2_1.csv
    label: Random stars, draw 2, part 1
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_draw2_2.csv
    label: Random stars, draw 2, part 2
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/tess_controls.csv
    label: Stars with known rotation, same test
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/build_tables.py
    label: How the tables were made (needs the raw data)
  - path: findings/code/gaia-dr4-rotation-periods-kepler-tess/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Gaia DR4 vari_rotation_modulation; TESS All-Sky Rotation Survey table 4 (Zenodo 19917941); Kepler and K2 period lists from VizieR; Kepler light curves from the public STScI copy on Amazon.
credit:
  observed_by: ESA Gaia (DPAC); NASA Kepler, K2 and TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The Gaia periods and classes are by Distefano et al. 2026 (arXiv:2612.02744), who published raw agreement with other lists, described pile-ups caused by the scanning, and noted many discrepant periods among Kepler stars. dxtrainc (https://github.com/dxtrainc/behavioral-seti, 7 December 2026) published raw agreement with TESS and Kepler periods, and a list of period pile-ups by sky latitude that includes the two near 31.8 and 46.8 days, before us.'
data:
  survey: Gaia DR4; Kepler; K2; TESS
  release: Gaia DR4 vari_rotation_modulation; TESS All-Sky Rotation Survey (TESS sectors 1 to 96)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TESS periods: Boyle, Bouma & Mann 2026, arXiv:2603.05586 (CC BY 4.0). Kepler periods: McQuillan et al. 2014, Santos et al. 2019 and 2021. K2 periods: Reinhold & Hekker 2020. Lists through VizieR (CDS). Kepler and TESS are NASA missions.'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex entries (copy of 26 December) and pull requests to 28 December, 20:00 UTC
  - ADS (also full text), arXiv, VizieR, web search, GitHub repositories and code, local copies of 21 public result archives
  - Our index of December 2026 Zenodo records on astronomy (complete to 15:00 UTC on 26 December)
  result: 'Distefano et al. 2026 give raw agreement of 69, 56 and 50% (Gold, Silver, Bronze) for stars that are also in other period lists, and say it is not the share of correct periods. Davenport 2026 (arXiv:2612.31764) masked false periods by sky latitude and segment count before using the table. dxtrainc 2026 gives raw agreement of 39% for Gold with TESS and 31.5% for 1,955 Kepler stars (within 10%, same period only). Breton et al. 2025 (arXiv:2507.20909) checked DR3 periods with K2. We found no share with chance matches removed, no test on random stars, and no test by number of segments.'
reported_to: not yet
---

## Plain-language summary
Spots on a turning star make it brighten and fade, which shows how fast it spins. Gaia's latest release lists such periods for 17 million stars. We compared some with the space telescopes Kepler and TESS. Beyond matches by pure chance, most did not fit. In Gaia's best class, two columns of the list help to pick out the ones that do: how many stretches of the light curve agree, and how large the wave is.

## Introduction
Of the classes Gold, Silver and Bronze, Gaia's documentation (section 15.16.5) calls Gold the "highest-quality subset", agreeing with other surveys in about 70% of shared stars. Distefano et al. (2026), who made the list, warn that such agreement is not the share of correct periods. dxtrainc (7 December 2026) published raw agreement with TESS and Kepler and a list of pile-ups. We remove chance matches, draw stars at random instead of from lists of periodic stars, and test which Gaia columns pick out periods that fit.

## Methods
As in Distefano et al., a period fits if it is within 20% of the reference, its half or its double. Chance is the same test with periods exchanged between stars. From TESS we took the strongest period in one random light curve per star (Boyle et al. 2026), accepted by that team or not. These stars have G 14 to 16, no bright neighbours, Gaia periods of 0.3 to 10 days, waves of at least 0.01 mag and distances within about 500 parsecs. For Kepler we used stars on which two published lists agree.

## Results

| Random stars | Number | Fit TESS | By chance | Beyond chance |
| :--- | :--- | :--- | :--- | :--- |
| Gold (two or more stretches agree) | 19,638 | 57% | 31% | 38% |
| Silver (one stretch) | 13,062 | 44% | 35% | 14% |
| Bronze (whole light curve only) | 20,398 | 42% | 32% | 15% |
| Gold, 2 segments | 7,218 | 38% | 31% | 10% |
| Gold, 3 | 6,438 | 57% | 33% | 35% |
| Gold, 4 | 2,849 | 73% | 30% | 60% |
| Gold, 5 or more | 3,133 | 88% | 31% | 82% |

"Segments" is Gaia's `num_valid_segments`: by our reading, how many stretches gave the published period, plus one if the whole light curve did. 53% of all Gold rows have 2, and there the whole light curve gave another period; only 6% have 5 or more. Errors from the number of stars alone are about 1%. The 20% rule matters more: with 10%, the classes give 32, 12 and 13%, and Gold with 5 or more segments 76%. A second draw agreed, except for 3 segments (39%, not 34%).

The size of Gaia's wave (`mean_fit_amplitude`) matters as much, and explains part of the rise with segments (median 0.014 mag with 2, 0.041 with 5 or more). Beyond chance (errors up to 5%):

| Gaia's wave (mag) | Gold | Gold, 2 segments | Gold, 5 or more | Silver and Bronze |
| :--- | :--- | :--- | :--- | :--- |
| 0.010 to 0.015 | 7% | 3% | 32% | 0% |
| 0.015 to 0.025 | 26% | 8% | 63% | 11% |
| 0.025 to 0.05 | 68% | 31% | 90% | 44% |
| above 0.05 | 85% | 49% | 96% | 63% |

The period matters too: about 65% of Gold fit below 2 days and 24% from 2 to 10 (95 and 65% with 5 or more segments).

Of the 6,200 Kepler stars, 2,992 have a Gaia period in two pile-ups at 31.8 and 46.8 days, where fits are no more common than by chance. Outside them, an estimated 66% of the periods are not the star's.

| Ruled out | Test |
| :--- | :--- |
| TESS misses most real periods | It fits 77 of 78 known Kepler rotators and 65 of 69 from K2. Their waves are stronger than the random stars' (median 0.035 against 0.016 mag), but 31 of 33 under 0.02 mag fit |
| Kepler's lists are wrong | In 60 random misfits under 20 days, Kepler's strongest wave is never at Gaia's period; in 40 stars that fit it always is |

## Discussion
**Kepler and TESS do not give the true period of every star either.** For Kepler stars with periods up to 40 days, Boyle et al. found that 20% of their accepted TESS periods fit neither the Kepler period nor its half or double; our known rotators have periods under 10 days and waves of at least 0.01 mag. If TESS misses as many periods as in the K2 stars, the TESS shares rise by about a quarter.

A misfit does not prove a single Gaia period wrong: in about half of the Gold and 70% of the other stars, the TESS team's score does not accept the TESS period as real. Where it does, 71, 50 and 42% of Gold, Silver and Bronze fit beyond chance.

**Not tested with TESS:** anything outside the limits in Methods; most of the list is fainter than G 16. The Kepler stars are one field, nearly all Bronze.
