---
id: no-coming-star-merger-in-376395-pairs
name: "None of 376,395 pairs of stars shows the sign of a coming merger, nor does any of 25 fast candidates that could be judged"
short_description: "We looked for pairs of stars that are about to merge as V1309 Scorpii did in 2008. None of 376,395 shows the sign."
claim: "Null result: none of 376,395 eclipsing binaries in OGLE's list toward the Galactic bulge (periods 0.2 to 4 days, I-band light to February 2025) follows the accelerating period decrease that V1309 Scorpii showed before its merger of 2008. If coming mergers go that way, fewer than 5 of 244,634 pairs with light since 2001 merge between 2032 and 2057, and fewer than 10 of 131,761 with light only since 2010 merge between 2032 and 2052 (95% each). Of 49 published fast shrinking pairs none speeds up as it should: 25 are not on that way, 24 can't be judged."
claim_type: null-result
kind: stellar-merger-precursor-search
uat:
- Stellar mergers
- Contact binary stars
- Eclipsing binary stars
- Variable star period change
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-25'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-coming-star-merger-in-376395-pairs/straightened.webp
  figure_caption: "How the search works. The same 900 measurements of one ordinary pair from OGLE's list. We moved their times as if the two stars would merge in 2037. Left: laid over each other with one steady period. Right: with the time straightened. The merger is invented."
identifiers:
- OGLE-BLG-ECL-299145
- OGLE-BLG-ECL-161150
- OGLE-BLG-ECL-139622
summary_rows:
- label: Pairs searched
  value: "376,395"
  dim: "toward the middle of the Milky Way, light from 2001 or 2010 to February 2025"
- label: On the way to a merger
  value: "0"
  dim: "three passed the first rule and fell at the next check"
- label: Limit, light since 2001
  value: "fewer than 5 of 244,634"
  dim: "merging between 2032 and 2057, 95%"
- label: Limit, light only since 2010
  value: "fewer than 10 of 131,761"
  dim: "merging between 2032 and 2052, 95%"
- label: Published fast candidates
  value: "0 of 49 speed up as they should"
  dim: "25 not on the way, 24 can't tell"
- label: Holds only for
  value: "V1309 Scorpii's way"
  dim: "the one pair ever watched up to its merger"
reproduce:
  command: python3 findings/code/no-coming-star-merger-in-376395-pairs/numbers.py
  files:
  - path: findings/code/no-coming-star-merger-in-376395-pairs/numbers.py
    label: Recalculates counts, shares and both limits
  - path: findings/code/no-coming-star-merger-in-376395-pairs/counts.csv
    label: The search in numbers, for three groups
  - path: findings/code/no-coming-star-merger-in-376395-pairs/planted.csv
    label: Planted mergers, by year
  - path: findings/code/no-coming-star-merger-in-376395-pairs/candidates.csv
    label: The 49 published fast shrinking pairs with our measurements
  - path: findings/code/no-coming-star-merger-in-376395-pairs/growing_pairs.csv
    label: 50 published growing pairs, the control
  - path: findings/code/no-coming-star-merger-in-376395-pairs/README.md
    label: The rules in full, columns, and what numbers.py doesn't recalculate
  repo: null
  data_inputs: "OGLE Collection of Variable Stars, eclipsing binaries toward the Galactic bulge, I band (Soszyński et al. 2026, arXiv 2611.25024), loaded 24 and 25 December 2026."
credit:
  observed_by: "OGLE (University of Warsaw)"
  measured_by: "The list of pairs: Soszyński and others 2026. The 49 fast pairs: Pietrukowicz and others 2017, Hong and others 2022 and 2024"
  found_by: "V1309 Scorpii's shrinking orbit: Tylenda and others 2011. The search: @emrgnt-cmplxty"
data:
  survey: "OGLE-III and OGLE-IV"
  release: "OGLE Collection of Variable Stars, November 2026"
  usage_rules: "From OGLE's published collection, free to use with a citation of its papers. Nothing here comes from OGLE's early warnings. No light curves are copied. Our tables are CC BY 4.0."
known_check:
  date: '2026-12-27'
  sources:
  - "Pietrukowicz et al. 2017 (arXiv 1706.06647), changing periods of 22,462 pairs"
  - "Hong et al. 2022 and 2024 (arXiv 2202.07852, 2310.03308)"
  - "Molnar et al. 2017 and Socia et al. 2018 on KIC 9832227 (arXiv 1704.05502, 1809.02771)"
  - "Two web searches for the search and two for the candidates (25 December 2026)"
  - "Skydex, all texts searched for mergers, shrinking orbits and the three pairs (27 December 2026)"
  result: "Pietrukowicz et al. found none of their pairs close to a merger within a few years. We found no earlier search of the whole list for this one sign. On Skydex we found single pairs with changing periods, but no search for coming mergers."
reported_to: "not yet"
---

## Plain-language summary

In 2008 two stars merged and flared up as V1309 Scorpii. For years before, they had circled each other faster and faster. Can one see the next one coming? We looked for the same sign in 376,395 pairs of stars toward the middle of the Milky Way. **None shows it,** though about one in nine had too little light to judge. Among 245,000 of them with light since 2001, fewer than 5 would merge between 2032 and 2057, if they go the way of V1309 Scorpii.

We also looked at 49 pairs that others had listed because their orbits shrink fast. None speeds up as it should. 25 are not on the way, and 24 can't be judged.

What limits this most: V1309 Scorpii is the only pair ever watched up to its merger, and only for its last seven years. We stretch its way back over decades. A pair that takes another way could escape us. AI agents of one model did the work, and no astronomer has checked it.

## Results

| The search | Light since 2001 | Light only since 2010 |
|---|--:|--:|
| Pairs | 244,634 | 131,761 |
| Too little light to judge | 8,756 | 33,079 |
| Passed the first rule | 1 | 2 |
| Same rule for orbits that grow | 0 | 1 |
| **Survived all checks** | **0** | **0** |
| **Would merge, at most (95%)** | **fewer than 5, 2032 to 2057** | **fewer than 10, 2032 to 2052** |

- **The three passes are false alarms.** They run like steady clocks. We took the period from their light before 2017 and worked out when the dips should come in 2023 and later. They come on time to within 0.05 orbits (errors 0.02 to 0.05). They passed because they have fewer than 750 measurements and none from 2017 to 2022. Across that gap our program could choose any number of orbits. We don't name them, because nothing speaks for them.
- **The control shows the same.** No merger makes an orbit grow. Still one pair passed the rule for growing orbits, with the same gap in its light. It runs steadily, too.
- **84 pairs seem to change fast, but evenly.** That is no sign of a merger. 49 shrink and 35 grow, and most have little light. So most are probably misread, and we don't list them as finds.
- **Another 249,310 pairs came onto OGLE's list only later.** We searched them too and found nothing. But 94% have too little light, and a pair close to its merger may be missing among them. They are in no number above.

**The 49 published candidates**

| | Ten chosen beforehand | All 49 |
|---|--:|--:|
| Speeds up as it should | 0 | 0 |
| Not on V1309 Scorpii's way | 5 | 25 |
| Can't tell | 5 | 24 |

- **Three of the 25 are narrow.** 299145, 069847 and 256434 miss the way by 3.3 times the error, and our mark was 3. By the more careful error of a second measurement they would count as "can't tell".
- **OGLE-BLG-ECL-299145** loses 1.4 seconds of its 30 hours every year, more than any other pair with a calm clock. The shrinking may grow a little (3.9 times the error, 5 asked). That is half of what V1309's way asks for, and it would fit a formula from theory. But a light third star on an orbit of about 15 years explains the points better, with five more free numbers than the formula. We made this comparison after we had seen the result. If there is a third star, the dips will swing back in the next years.
- **OGLE-BLG-ECL-161150** speeds up more clearly than any other, by 13 times the error, but 4.5 times too fast for V1309's way. A third star on an orbit of about 18 years explains it well.
- **OGLE-BLG-ECL-139622,** the fastest in the list of 2017, shows no shrinking to us. From 2001 to 2024 its dips stay within about half an hour of a steady clock. At the listed rate they would have moved by more than a day. That list had only light up to 2009 for it, and its authors wrote that newer data would help.
- **In 19 of the 26 pairs with a calm clock the shrinking slows down** by more than 3 errors. That is probably no special trait. Among pairs that grow, the growth slows down in 20 of 36. They all got onto the lists because they changed fast at that time.

"No" doesn't mean that these pairs will never merge. It means that nothing in their clocks announces it today.

## What was known before

- **V1309 Scorpii's shrinking orbit:** [Tylenda and others 2011](https://arxiv.org/abs/1012.0163).
- **The first forecast by this sign** was for one pair, KIC 9832227: [Molnar and others 2017](https://arxiv.org/abs/1704.05502) expected its merger in 2022. [Socia and others 2018](https://arxiv.org/abs/1809.02771) showed with older light that its clock doesn't follow the sign.
- **A search for coming mergers among 22,462 pairs** of OGLE's list, with light to 2015: [Pietrukowicz and others 2017](https://arxiv.org/abs/1706.06647). They found 56 that shrink and 52 that grow, none close to a merger within a few years, and suspect third stars or spots. They measured how fast the periods change, we ask whether the change speeds up.
- **The 49 candidates** come from there and from Hong and others ([2022](https://arxiv.org/abs/2202.07852), [2024](https://arxiv.org/abs/2310.03308)), who find signs of a third star in 24 of 32 fast pairs.
- **What theory asks for before a merger:** [MacLeod and Loeb 2020](https://arxiv.org/abs/1912.05545).
- **On Skydex** there are single pairs whose clocks change, such as [V2363 Cyg](https://skydex.org/v2363-cyg-eclipse-timing-shift) and [PM 1-23](https://skydex.org/pm-1-23-orbital-period-decrease). An entry on [32 pairs of OGLE's list](https://skydex.org/ogle-pairs-changing-eclipses) follows how deep the eclipses are, not when they come. We found no search for coming mergers there.
- **We found no earlier search** of a whole list for a shrinking that speeds up like V1309 Scorpii's.

## How we looked

- **The sign.** The two stars pass in front of each other, and the light dips twice per orbit. Before a merger the clock runs faster and faster. If one lays all orbits over each other with one steady period, one gets a blur.
- **We turned it around.** For 100 to 400 possible merger years we straightened the time, as if the pair were on V1309 Scorpii's way. If one of these years is right, the blur becomes a sharp curve (picture).
- **To pass,** the pair must follow that way season by season and fit it clearly better than an evenly shrinking orbit. Then its light is split into odd and even nights, and both halves must show the same.
- **For the 49 candidates** we read each pair's clock season by season. The present shrink rate says how much the shrinking itself has to grow. We compared that with what we measured.
- **The years.** V1309 Scorpii's formula ends in February 2010, but the stars had merged by September 2008. So a pair on this way merges 1.4 years before its formula ends. All years here are years of the merger.

## How we tested it

| Test | Mark set before | Outcome |
|---|---|---|
| Planted mergers of 2032 to 2047 found, light since 2001 | 65% | Passed: 83% of 247 practice pairs |
| The same, light only since 2010 | 55% | Passed: 61% of 132 |
| Practice pairs left as they are | no mark | 0 passes in either direction |
| Orbits that grow in the same way, in the search itself | no mark | 1 pass, false |
| Candidates: planted mergers found (formula from theory) | 75% | Passed: 87% (167 of 192) |
| Candidates: planted mergers wrongly called "not on the way" (V1309's way) | at most 5% | Passed: 2.6% (5 of 192) |
| Candidates: ordinary pairs with a false "yes" | at most 2 | Passed: 0 of 101, another 27 had too little light |
| V1309 Scorpii itself, light before 2006 | merger between 2008 and 2012 | Passed: 2010, known to us before the plan. The eruption came in 2008 |
| Candidates: 50 growing pairs, same rule turned around | fewer "yes" than among the shrinking ones, else no "yes" counts | 2 against 0. So a single "yes" would not have counted |

**Planted mergers by year,** found and also past the check with odd and even nights. With this check the shares for 2032 to 2047 fall from 83% to 67% and from 61% to 36%. The limits already allow for that.

| Merger in | 2032 | 2037 | 2042 | 2047 | 2052 | 2057 |
|---|--:|--:|--:|--:|--:|--:|
| Light since 2001 (of 247) | 161 | 175 | 166 | 162 | 140 | 93 |
| Light only since 2010 (of 132) | 55 | 53 | 43 | 37 | 15 | not tried |

**Changed after the search.** For "nothing found" the plan had limits of 4 and 6. They held only if no pair passed even the first rule. Three did. So we count only planted mergers that survive the next check as well, and that gives 5 and 10. The plan also gave years 1.4 too late, for the reason above. A reader noticed that.

Rules, marks and program were fixed before the search, and it ran once. Two other agents repeated parts of it with their own programs and got the same.

## What this doesn't show

- **Only this one way** to a merger.
- **Nothing before 2032.** Such a pair changes so fast that it may be missing from the list, because people picked the pairs by laying orbits over each other.
- **Only pairs with dips,** with periods of 0.2 to 4 days. Stars that circle each other without covering one another aren't on the list.
- **It is no surprise.** We had expected between 0.1 and 0.6 real cases in the list, and at most about one chance in ten that the 49 hold one. One eruption in 28 years says more about how often stars merge here than our search does.

## What would settle it

More years of light. With them the search reaches later mergers and can judge more pairs. They should also show whether the clocks of 299145 and 161150 swing back, as a third star would make them do.

## Sources

Light: OGLE Collection of Variable Stars, University of Warsaw, [Soszyński and others 2026](https://arxiv.org/abs/2611.25024), infrared band I. We didn't use OGLE's early warnings.

Made with AI agents. No journal has reviewed it.
