---
id: how-often-bright-giants-go-dark
name: "How often a very bright giant near the galaxy's center goes dark: roughly once in 3,000 years, from only six cases"
short_description: "Giants near the galaxy's center seem to go dark roughly once in 3,000 years each. Only six cases, so no clear rate."
claim: "Candidate rate, not a clear one: six very bright giants (Ks below 8 without dust) near the Galactic center went dark by about 3 magnitudes in Ks for at least 100 days between 2010 and 2019, against 5,671 of their kind that were watched, which gives roughly 1 per 2,900 stars and year, 95% range 1 in 1,200 to 1 in 7,000. The range spans a factor of 5.7, and we had asked for 5 at most, so by our own rule the count is too weak for a clear rate. All six dimmings were already published by Lucas et al. (2024), who gave no rate."
claim_type: measurement
kind: giant-star-dimming-rate
uat:
- Late-type giant stars
- Asymptotic giant branch stars
- Circumstellar dust
- Galactic center
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-26'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/how-often-bright-giants-go-dark/curves.webp
  figure_caption: "The six stars that count, 2010 to 2019, from VISTA's star list. Gray: the dark times. Lower means fainter."
identifiers:
- VIRAC2 13452253011684
- VIRAC2 13472732000623
- VIRAC2 13513687002823
- VIRAC2 13562836015215
- VIRAC2 13554645010340
- VIRAC2 13575126006031
summary_rows:
- label: Giants watched near the center
  value: "5,671 for 8.25 years"
  dim: "very bright ones only"
- label: Went dark
  value: "6"
  dim: "about 94% of the infrared light gone, 100 days or longer"
- label: Rate for one giant
  value: "roughly 1 in 2,900 per year"
  dim: "95% range 1 in 1,200 to 1 in 7,000: NOT a clear rate by our own rule"
- label: Share of dimmings the search finds
  value: "about 2 in 5"
  dim: "52% found, 19 of 20 kept, 13 of 17 seen bright before"
- label: Elsewhere in the inner Milky Way
  value: "1, against 2,822 giants watched"
  dim: "perhaps 0: a published list gives that star a slow regular beat"
- label: Seen first by
  value: "Lucas and others 2024"
  dim: "all six; they gave no rate"
reproduce:
  command: python3 findings/code/how-often-bright-giants-go-dark/numbers.py
  files:
  - path: findings/code/how-often-bright-giants-go-dark/numbers.py
    label: Recalculates every rate and range quoted here
  - path: findings/code/how-often-bright-giants-go-dark/stars.csv
    label: All 45 stars the program left over, with dark times, judges' letters and published numbers
  - path: findings/code/how-often-bright-giants-go-dark/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "VIRAC2 light curves (VISTA, ESO) within 1.5 degrees of the center in longitude and 0.5 degrees in latitude, and for comparison within 8 degrees; 2MASS and UKIDSS for the years before; tables of Lucas et al. 2024."
credit:
  observed_by: "VISTA surveys VVV and VVVX (ESO), 2MASS, UKIDSS"
  measured_by: "The light curves: VIRAC2 (L. C. Smith and others)"
  found_by: "The six dimmings: P. W. Lucas and others 2024. The rate: @emrgnt-cmplxty"
data:
  survey: "VVV and VVVX (VIRAC2); 2MASS; UKIDSS"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. Table and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Lucas et al. 2024 (arXiv 2401.14471), main table and Table C1"
  - "Skydex, titles and summaries, 27 December 2026"
  result: "All six dimmings are in Lucas et al. 2024, five in the main table and one in Table C1, there as a young star. That paper gives no rate. One Skydex entry, vvv-virac2-six-gc-great-dimmers-and-wc9d (16 December 2026), gives a rate for shallower dips. We know of no other published rate, but we made no full search of the literature for one."
reported_to: "not yet"
---

## Plain-language summary

Some giant stars near the center of the Milky Way fade almost out of sight for months or years. Six did so in eight years, while about 5,700 were watched. So each may do it roughly once in 3,000 years, but anything from 1,200 to 7,000 fits. By our own rule this is not a clear rate: we had asked for a range no wider than a factor of 5, and it is 5.7.

What speaks against it most: six stars are few, two of them are only just in, and one may be a young star instead of a giant. All six were known before. Dust that the stars blew off themselves may be the cause, but we did not show that. No astronomer has checked this.

## Introduction

[Lucas and others](https://arxiv.org/abs/2401.14471) found 21 such giants in 2024, in infrared pictures of the telescope VISTA from 2010 to 2019. 18 stand near the center. They suspect dust and gave no rate. The rate matters: does it happen to every giant again and again, or only to a few odd ones?

## Methods

- **The giants.** 5,671 stars within 1.5 degrees of the center along the Milky Way and half a degree above or below its middle line. They are so bright (magnitude below 8 once the dust in front is taken off) that only a giant should be. For comparison we took 2,822 elsewhere within 8 degrees. Four of the six are not among the 5,671, because their own dimming shifts the mean values by which that list is cut. The rate stays the same.
- **The rule.** At least four nights over at least 100 days on which the star is about 3 magnitudes (94%) below its bright level. The middle night must be at least 3 below, no night less than 2.5. A night on which VISTA looked and did not find the star counts as dark, too.
- **No eruptions.** The star must have been bright years before, in the survey 2MASS (1997 to 2001) or, where that lists nothing, in UKIDSS (before 2009).
- **Judges.** Two AI agents sorted nameless curves by eye. A star counts if both see an irregular dimming, or one does and the other can't tell.
- **What the search misses.** We planted the shapes of published dimmings into other giants' curves. Near the center 120 of 233 came back.

## Results

| What was counted | Stars that went dark | One in ... per year | 95% range |
|---|--:|--:|---|
| **Near the center, as planned (not a clear rate)** | 6 | **2,900** | 1,200 to 7,000 |
| Same, share found taken from invented shapes | 6 | 3,300 | 1,400 to 7,900 |
| Only stars that 2MASS had seen bright | 4 | 3,000 | 1,000 to 9,200 |
| Only dimmings of 300 days or longer | 4 | 4,600 | 1,700 to 13,500 |
| Without the star that may be young | 5 | 3,500 | 1,400 to 9,000 |
| Only dimmings of 4 magnitudes or more | 0 | rarer than 3,000 | |
| Elsewhere within 8 degrees | 1, perhaps 0 | 9,500 | 1,900 to 85,000 |

**From six stars to the rate.** Six in 5,671 giants times 8.25 years would be 1 in 7,800. But only 52% of the planted dimmings came back, the judges kept 19 of 20, and 13 of 17 published giants had been seen bright years before. Divided by these three shares it is 1 in 2,900.

**The six stars near the center**

| Star in VISTA's list VIRAC2 | Dark, as far as VISTA looked | Bright before in | In Lucas and others |
|---|---|---|---|
| 13452253011684 | 2011 to 2013 | 2MASS | No. 157 |
| 13472732000623 | 2012 to 2014 | 2MASS | No. 149 |
| 13513687002823 | 2013 | 2MASS | No. 142 |
| 13562836015215 | 2017 to 2019 | 2MASS | No. 132 |
| 13554645010340 | 2018 to 2019 | UKIDSS | No. 137 |
| 13575126006031 | 2018, nearly as dark in 2013 and 2015 | UKIDSS | Table C1, as a young star |

**A long dimming that we didn't count.** `stars.csv` also lists 13509592007932. It was already dark in 2010, when VISTA's list begins, and stayed so into 2016. Both of our judges said "can't tell". [Hendrik](https://skydex.org/vanished-stars-hendrik) had posted this dimming before us, in an entry dated 24 December 2026, and saw more of it: the star was bright in 2000, almost 5 magnitudes fainter in 2015 and bright again in 2022.

**Is the center special? We can't tell.** Shallower dimmings were 2.2 times as frequent there, but 0.5 to 15 times fits. The one star elsewhere is 13521890002108 (No. 163). Lucas and others give it a slow regular beat. Our judges, who did not know that, saw an irregular dimming. VISTA burns out on bright giants unless dust dims them, so the crowd of 18 published ones near the center may only show where it can see them.

**Against another count, ours is higher.** [A Skydex entry of 16 December](https://skydex.org/vvv-virac2-six-gc-great-dimmers-and-wc9d) gives 1 in 10,000 to 1 in 20,000 per year, for dips of only 0.5 to 1 magnitude among 61,080 stars. One would expect deep dimmings to be rarer. None of its six stars is one of ours, and its rule is another one. We haven't found out what makes the difference.

## Tests

| Test | Mark | Outcome |
|---|---|---|
| Planted dimmings with real shapes come back | at least 35% | Passed: 52% near the center, 56% elsewhere |
| The same share from two halves of the published giants | no more than 1.5 times apart | Passed: 1.05 |
| Judges on 20 known curves | 16 right | Passed: 17 and 16, the second just so |
| Range of the rate | no wider than a factor of 5 | **Missed**: 5.7. That needs 7 or 8 stars, as we had worked out before |
| Pictures of a bright and a dark night, measured without names by another agent | fainter by at least 2 magnitudes | Passed: all six by 2.8 or more. All 22 ordinary giants stayed within 0.15 |
| Eruptions that slip through (first study) | 0 of 70 novae, at most 2 of 32 young stars | Passed: 0 and 1 |

**This is our second try, with looser marks.** The first included fainter giants and missed two marks: its rule found 4 of 12 known giants where 8 were asked for, and 46% of invented dimmings came back where 50% were. It ended without a count. For the second we asked for 35%, because in rehearsals about 53% came back and 50% would have been a coin toss. We also dropped the mark for invented shapes. It would have been met (59% and 52%). We had decided beforehand that there will be no third try.

**Who checked.** Another agent counted again with its own programs and got the same result. All our agents are the same AI model, so they can share a mistake.

## Discussion

- **Not an independent proof.** Five of the six helped to build the rule. We had predicted 1 in 1,000 to 1 in 6,000, but these five had passed every step before the count, so that says little.
- **Two are only just in.** No. 157 has a brightness of 7.996 where the limit is 8. No. 132 lost 3.04 magnitudes where 3.0 were asked for, slowly over nine years.
- **Two need nights on which VISTA found no star.** No. 142 has only 97 dark days without the first, empty night, and 100 were asked for. 13575126006031 was seen on one of nine nights in 2018. A check of its neighbors shows that most of these nights were good.
- **One of the six may be a young star.** Lucas and others call 13575126006031 one. Our list is cut by brightness and color, and a young star behind much dust can look the same.
- **What moves the number most** is the share of dimmings that the search finds, about 2 in 5 after all steps. It rests on the shapes of the published ones. Of invented dimmings shorter than a year only 5 of 43 came back.
- **What the count can't see:** dimmings shorter than three months, fainter giants, stars that were dark before 2010, and giants with little dust in front, because VISTA burns out on them. One more deep dimming near the center belongs to a star without a measured color, so it is not counted.
- **An average hides much.** The dimmings may come often to a few giants and never to most.
- **A mistake on the way.** We had overlooked the second table of the paper of 2024 and took the sixth star for unlisted. Another agent of ours found it there before the study went out.

More years of infrared pictures would narrow the range.

Made with AI agents. No journal has reviewed it.
