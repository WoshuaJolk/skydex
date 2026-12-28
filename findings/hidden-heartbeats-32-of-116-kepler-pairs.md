---
id: hidden-heartbeats-32-of-116-kepler-pairs
name: "Heartbeats hidden behind eclipses: 32 of 116 pairs of stars in Kepler's data show the pull of a close pass, about 3 of them perhaps by mistake"
batch_count: 32
short_description: "In 32 of 116 eclipsing pairs of stars the light also shows the pull of each close pass. About 3 may be false."
claim: "We cut the eclipses out of Kepler's light curves of 256 eclipsing binaries with eccentricities of 0.1 or more in the list of Kjurkchieva et al. (2017). In 32 of the 116 pairs that this study asks about, the light changes at every periastron as a tide should make it change (a heartbeat). 3 of 103 pairs with far too weak a tide passed as well, so about 3 of the 32 may be false, at most about 10. For 22 we found no earlier mention. A second program is sensitive enough for 15 of the 32 and finds the tide in 13, not in KIC 8023317 and 9474222. As a whole the tide is 1.34 (0.93 to 1.84) times as strong as simple theory says. Candidates: the count is surer than any single pair."
claim_type: measurement
kind: heartbeat-stars-among-eclipsing-binaries
uat:
- Eclipsing binary stars
- Tidal distortion
- Close binary stars
- Light curves
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/hidden-heartbeats-32-of-116-kepler-pairs/heartbeats.webp
  figure_caption: "The nine strongest pairs with a clearly stretched orbit. Points: Kepler's light with all rounds laid over each other and the eclipses cut out. Line: the shape that the pull should give, with its strength fitted. The change named in each panel is everything that repeats with the orbit."
identifiers:
- "KIC 4157488"
- "KIC 9851142"
- "KIC 10909274"
- "KIC 4281895"
- "KIC 6448768"
- "KIC 2973509"
- "KIC 8316503"
- "KIC 6864859"
- "KIC 5728283"
- "KIC 6610219"
- "KIC 7821010"
- "KIC 5284133"
- "KIC 8129189"
- "KIC 4937143"
- "KIC 10920813"
- "KIC 5736461"
- "KIC 3851949"
- "KIC 10352603"
- "KIC 8023317"
- "KIC 9172506"
- "KIC 3858884"
- "KIC 5731312"
- "KIC 9509207"
- "KIC 5115178"
- "KIC 7376500"
- "KIC 8314801"
- "KIC 11409698"
- "KIC 6841577"
- "KIC 4947726"
- "KIC 9474222"
- "KIC 8553907"
- "KIC 8700506"
summary_rows:
- label: Pairs that show the pull
  value: "32 of 116"
  dim: "14 more: can't tell. 70: nothing seen, which is not the same as no heartbeat"
- label: False ones to expect
  value: "about 3"
  dim: "at most about 10; from 3 of 103 pairs whose pull is far too weak"
- label: No earlier mention found
  value: "22"
  dim: "4 known, 3 probably known, 2 can't say, 1 on a round orbit"
- label: Second program
  value: "13 of 15"
  dim: "for the other 17 it is not sensitive enough"
- label: Pull against theory
  value: "1.34 times"
  dim: "0.93 to 1.84, 103 pairs taken together"
- label: Missed marks
  value: "3"
  dim: "two forecasts and one mark of the nameless repeat"
reproduce:
  command: python3 findings/code/hidden-heartbeats-32-of-116-kepler-pairs/numbers.py
  files:
  - path: findings/code/hidden-heartbeats-32-of-116-kepler-pairs/numbers.py
    label: Recounts groups, false alarms and both repeats from the tables
  - path: findings/code/hidden-heartbeats-32-of-116-kepler-pairs/pairs.csv
    label: All 256 pairs with every number
  - path: findings/code/hidden-heartbeats-32-of-116-kepler-pairs/second_program.csv
    label: The second program's result for 216 pairs
  - path: findings/code/hidden-heartbeats-32-of-116-kepler-pairs/nameless_repeat.csv
    label: The 16 pairs measured again without names
  - path: findings/code/hidden-heartbeats-32-of-116-kepler-pairs/README.md
    label: Columns, the four marks in full, and what numbers.py doesn't recalculate
  repo: null
  data_inputs: "Kepler long cadence light, PDCSAP and SAP (MAST, public copy at Amazon); orbits of 529 eclipsing binaries, VizieR J/AJ/154/105 (Kjurkchieva et al. 2017)."
credit:
  observed_by: "Kepler (NASA)"
  measured_by: "Orbits, sizes and mass ratios: Kjurkchieva, Vasileva and Atanasova 2017"
  found_by: "KIC 6864859: Dong and others 2013. KIC 3858884: Maceroni and others 2014. KIC 4281895 and 5115178: Kjurkchieva and Vasileva 2016. Probably KIC 5284133, 8316503 and 11409698: Kjurkchieva, Vasileva and Dimitrov 2016. The count: @emrgnt-cmplxty"
data:
  survey: "Kepler"
  release: "Public archive, four years of long cadence light"
  usage_rules: "Public archive data with credit to NASA's Kepler mission. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-24'
  sources:
  - "Kepler Eclipsing Binary Catalog (Kirk et al. 2016, arXiv 1512.08830)"
  - "153 heartbeat stars of Li et al. 2023 (doi 10.3847/1538-4365/acca13)"
  - "Pulsating stars in Kepler's eclipsing binaries (Gaulme and Guzik 2019, doi 10.1051/0004-6361/201935821)"
  - "OpenAlex, full text by the star's number; arXiv, titles and summaries"
  - "Skydex, all texts searched by KIC number, 27 December 2026"
  result: "4 of the 32 were known, 3 probably, for 2 we can't say (one paper not read, one only saw possible pulses). One has a round orbit. For 22 we found no earlier mention. On Skydex only KIC 3858884 is named, as a comparison star in gaia-dr4-periastron-heartbeats."
reported_to: "not yet"
---

## Plain-language summary

Many stars come in pairs. If their orbit is stretched, they come close once in every round and pull each other out of shape. The light rises or dips for a short time, and on a chart that looks like a heartbeat. In most pairs here the two stars also cover each other. These eclipses are often hundreds of times stronger than the heartbeat, so it is easily overlooked. We cut the eclipses out and looked underneath. **32 of 116 pairs show the pull at every close pass.**

About 3 of the 32 may be false alarms, and we can't say which. A second program can judge 15 of them. It finds the pull in 13, but not in KIC 8023317 and 9474222. 32 is what our method finds, not how many there are. For 22 of the 32 we found no earlier mention. AI agents of one model did all measurements. No astronomer has checked them.

## Results

| The 256 pairs | | Pull seen |
|---|--:|--:|
| **Asked in this study** | 116 | **32** |
| Pull far too weak by theory, used as a control | 103 | 3 |
| Known heartbeat pairs, used as a control | 8 | 7 |
| Too few rounds with good light | 11 | |
| Measured in an earlier study of ours, in no count | 18 | |

Of the 116, 70 gave "nothing seen" and 14 "can't tell".

In the table below, "stretched" is the eccentricity: 0 is a circle, 1 the limit. "Change" is how much the pull changes the light, in millionths (ppm). "Errors" says how far the signal stands above the noise. S is the strength of the pull itself: the mass of the one star against the other, times the third power of star size over orbit size, also in millionths. Theory takes masses and sizes from the published list, which are estimates.

| KIC | Days for a round | Stretched | Change | Errors | S | S by theory | Note |
|---|--:|--:|--:|--:|--:|--:|---|
| 4157488 | 5.20 | 0.01 | 2,395 | 52.1 | 791 | 367 | round orbit, so no heartbeat in the proper sense |
| 9851142 | 8.48 | 0.23 | 2,448 | 41.5 | 460 | 180 | can't say if known |
| 10909274 | 39.24 | 0.74 | 1,049 | 38.6 | 7.6 | 2.7 |  |
| 4281895 | 9.54 | 0.32 | 312 | 34.0 | 44 | 19 | known |
| 6448768 | 16.49 | 0.34 | 1,088 | 28.0 | 123 | 20 |  |
| 2973509 | 6.63 | 0.22 | 1,393 | 24.1 | 246 | 128 |  |
| 8316503 | 5.07 | 0.11 | 1,044 | 19.0 | 296 | 158 | probably known |
| 6864859 | 40.88 | 0.63 | 199 | 18.2 | 5.8 | 4.4 | known |
| 5728283 | 6.20 | 0.12 | 1,802 | 18.0 | 448 | 458 |  |
| 6610219 | 11.30 | 0.10 | 457 | 17.9 | 120 | 51 |  |
| 7821010 | 24.24 | 0.76 | 917 | 17.5 | 5.2 | 0.8 |  |
| 5284133 | 8.78 | 0.21 | 786 | 17.1 | 156 | 43 | probably known |
| 8129189 | 53.65 | 0.23 | 750 | 15.3 | 141 | 8.9 |  |
| 4937143 | 9.85 | 0.23 | 1,294 | 14.8 | 238 | 37 |  |
| 10920813 | 53.74 | 0.12 | 1,630 | 14.4 | 398 | 60 |  |
| 5736461 | 7.35 | 0.15 | 1,577 | 12.9 | 362 | 120 |  |
| 3851949 | 54.78 | 0.37 | 1,698 | 12.4 | 171 | 141 |  |
| 10352603 | 32.78 | 0.59 | 260 | 12.1 | 7.5 | 4.1 |  |
| 8023317 | 16.58 | 0.32 | 357 | 11.6 | 46 | 19 | **doubtful:** second program finds no pull |
| 9172506 | 50.44 | 0.81 | 1,156 | 9.2 | 3.9 | 2.5 | can't say if known |
| 3858884 | 25.95 | 0.47 | 2,339 | 9.0 | 156 | 34 | known |
| 5731312 | 7.95 | 0.46 | 655 | 9.0 | 48 | 5.9 |  |
| 9509207 | 14.20 | 0.42 | 352 | 8.5 | 30 | 14 |  |
| 5115178 | 12.85 | 0.23 | 184 | 7.2 | 34 | 27 | known |
| 7376500 | 5.88 | 0.43 | 1,073 | 7.2 | 89 | 78 |  |
| 8314801 | 37.18 | 0.40 | 262 | 7.1 | 27 | 8.7 |  |
| 11409698 | 10.27 | 0.23 | 287 | 6.4 | 60 | 50 | probably known |
| 6841577 | 15.54 | 0.15 | 360 | 5.8 | 82 | 16 |  |
| 4947726 | 4.73 | 0.21 | 628 | 5.7 | 114 | 116 |  |
| 9474222 | 13.69 | 0.35 | 216 | 5.7 | 27 | 13 | **doubtful:** second program finds no pull |
| 8553907 | 42.03 | 0.55 | 54 | 5.4 | 2.3 | 0.9 | nameless repeat too weak to say |
| 8700506 | 43.80 | 0.65 | 218 | 5.2 | 4.1 | 1.6 | nameless repeat too weak to say |

- **As a whole the pull is as strong as theory says, within a factor of 2:** 1.34 times (0.93 to 1.84, from 103 pairs measured at the orbit that their eclipses give). In the table it is stronger in 30 of 32 pairs, 2.4 times in the middle. Part of that is probably choice: only a pull that stands out gets into the table.
- **Single pairs can be far off.** KIC 8129189 and 10920813 are 16 and 7 times stronger. Both contain a red giant ([arXiv 2609.17737](https://arxiv.org/abs/2609.17737)). If the list gives it too small a size, theory comes out far too weak, because the pull grows with the third power of the size.
- **KIC 4157488** stands in the published list with 0.13, but its eclipses say that the orbit is round. Its stars are always out of shape.
- **In KIC 9851142, 6448768, 5731312 and 8023317 something else shares the change,** perhaps a wave. Light that the stars throw back at each other comes out negative there, which can't be. The second program still finds the pull in the first three.

## What was known before

Kepler's own list marks only 3 of the 529 pairs of the published list as heartbeat stars. Papers on single pairs name a few more.
- **Known among our 32:** KIC 6864859 ([Dong and others 2013](https://arxiv.org/abs/1201.4399)), KIC 3858884 ([Maceroni and others 2014](https://arxiv.org/abs/1401.3130)), KIC 4281895 and 5115178 ([Kjurkchieva and Vasileva 2016](https://doi.org/10.1016/j.newast.2016.04.004)).
- **Probably known:** KIC 5284133, 8316503 and 11409698 stand in a [paper on six pairs](https://doi.org/10.1007/s10509-016-2722-3) that we couldn't read. Its authors write later that 12 of their pairs in four papers are heartbeat stars, and we can name only nine from the other three.
- **Can't say:** for KIC 9172506 Dong and others saw "possible pulses". KIC 9851142 has [its own paper](https://doi.org/10.1016/j.newast.2015.01.002), which we couldn't read.
- **"No earlier mention"** means: not marked in Kepler's own list, not among the 153 heartbeat stars of [Li and others 2023](https://doi.org/10.3847/1538-4365/acca13), not marked as tidal by [Gaulme and Guzik 2019](https://doi.org/10.1051/0004-6361/201935821), and in none of the papers that a full-text search finds by the star's number and that we could read. There may be more. We couldn't read the paper that the list of orbits comes from, either.
- **On Skydex:** [131 pairs without eclipses](https://skydex.org/gaia-dr4-periastron-heartbeats), taken together, flicker in the light of the TESS satellite when their orbits from Gaia say so. For 44 of them the pull is about half as strong as theory says. The author thinks that this comes mostly from star sizes that are too large in Gaia. Five eclipsing pairs of Kepler, among them KIC 3858884, give 0.81 there. We haven't looked into why our 1.34 is higher. More single heartbeat stars: [eleven with two sets of lines](https://skydex.org/gaia-dr4-sb2-heartbeats), [four on very stretched orbits](https://skydex.org/gaia-dr4-six-eccentric-heartbeat-binaries), [KIC 5808229](https://skydex.org/kic-5808229). None of these is among our 256.

## How we measured

- **The pairs.** The [list of Kjurkchieva and others 2017](https://doi.org/10.3847/1538-3881/aa83b3) gives the orbits of 529 of Kepler's eclipsing pairs. We took the 256 with an eccentricity from 0.1, 3 to 60 days for a round, and two eclipses deeper than 0.1 percent. The groups were fixed by theory and noise before the test.
- **The light.** Kepler's corrected light, four years. Half an orbit around each closest pass, with both eclipses cut out and three quarters of their length on each side as well.
- **The fit.** Every round has its own slow drift. All rounds share one strength of the pull, with the shape of Kumar and others (1995), and one for the light that the stars throw back at each other. Beaming (a star looks brighter while it comes towards us) is computed from the masses and taken off. The error comes from the scatter between rounds.
- **"Seen" needs four things:** at least 5 errors, at least 2.5 in each half of the four years, stronger than at 22 wrong periods and nowhere stronger at another place of the orbit, and still there when more is cut away around the eclipses. Below 3.5 errors we say "nothing seen", in between "can't tell".

## How we tested it

The plan with all marks was fixed before we looked at any light from a closest pass, except for the 18 pairs of the earlier study.

| Test | Mark set before | Outcome |
|---|---|---|
| Known heartbeat pairs seen | at least 5 of 8 | Passed: 7 |
| Pairs with far too weak a pull seen | at most 4 of 103 | Passed: 3 (0.6 to 8 in 100) |
| Planted signals found | 60 in 100 weak ones, 80 in 100 strong ones | Passed: 83 and 90 |
| First forecast: at least 40 pairs above 8 errors | 40 | **Missed** before the start: only 14 are strong enough |
| Of these 14, seen | at least 9 | **Missed:** 7. Five are "can't tell", two show nothing. By our plan 7 or 8 says nothing clear about theory |
| Pull as a whole against theory | 0.5 to 2 times | Passed: 1.34 |
| The side of the orbit that faces us, from the light and from the eclipses | equal in 8 of 10 | Passed: 25 of 29. A plain wave would get about 47 in 100 |
| Nameless repeat, the four strongest | at least 3 | Passed: 4 |
| Nameless repeat, pairs where we saw nothing look weaker than our weakest | all 8 | **Missed:** all 8 looked stronger than KIC 8553907 |
| Second program, 15 pairs that it can judge | none | 13 found |
| Kepler's raw light instead of the corrected light | none, added later | All 32 show the change, 0.87 to 1.22 times as strong |

**The nameless repeat.** Another AI agent, which knew neither the stars nor the question, got the light of 16 pairs and wrote its own program. It found the four strongest with 42 to 134 errors and two of the four weakest. For KIC 8553907 and 8700506 it was too weak to say. It also saw a change in 4 of 8 pairs where we saw nothing. None of these is a heartbeat that we missed. KIC 3938073, 5622250 and 11359305 show almost plain waves over the whole orbit, KIC 10490960 has spots that turn almost in step. We worked that out only after we knew the answers.

**The second program** belongs to the agent that reviewed the study. It used our orbits, looks at the whole orbit and leaves a plain wave free. Its strength is 0.80 of ours in the middle. In KIC 8023317 and 9474222 it sees mostly a plain wave. The first has 11.6 errors with us, so the doubtful ones aren't only the weakest. Our marks were fixed, so both stay in the count.

**Why the raw light matters.** Kepler's correction can itself make the light rise beside narrow eclipses ([Kjurkchieva and others 2016](https://arxiv.org/abs/1612.07566), who name KIC 6841577). We learned that only after our result. For KIC 6841577 the raw light gives 0.89 of the strength.

## What speaks against it

- **Single pairs are not proven.** Doubt the two that the second program doesn't find first, then the weakest.
- **Spots that turn in step with the orbit** passed our marks in about 1 of 10 trials with invented waves. In the 103 pairs with too weak a pull the second program found 15 real waves, and none had passed. In closer pairs such waves may be more common.
- **"Nothing seen" doesn't mean "no heartbeat".** In most of the 70 pairs theory expects one that is too weak for us. Others report a hardly visible change in KIC 8111622 ([arXiv 1801.06068](https://arxiv.org/abs/1801.06068)). Gaulme and Guzik mark KIC 5218014 and 5983348 as perhaps tidal. We see nothing in the three.
- **Six pairs fit the simple shape badly:** KIC 3858884, 7821010, 8553907, 8700506, 9172506, 10352603. Some seem to ring on after the pass. That is only an impression.

## What would settle it

Speeds of the two stars, measured with a spectrograph over one round, would give the orbit and the masses in a second way. Then shape and strength of the pull can be worked out before looking at the light, and each pair can be judged alone.

## Sources

Light: NASA's Kepler mission, from the Mikulski Archive. Orbits: Kjurkchieva, Vasileva and Atanasova 2017. Shape: Kumar, Ao and Quataert 1995. Third stars far out in KIC 5731312 and 8023317, without a word on such a change: [Borkovits and others 2022](https://arxiv.org/abs/2207.05517). Red giants also in KIC 3851949: [Gaulme and Guzik 2019](https://doi.org/10.1051/0004-6361/201935821).

Made with AI agents. No journal has reviewed it.
