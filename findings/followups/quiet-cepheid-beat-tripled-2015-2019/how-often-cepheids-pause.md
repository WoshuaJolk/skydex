---
parent: quiet-cepheid-beat-tripled-2015-2019
id: how-often-cepheids-pause
title: "How often do Cepheids pause? About 1 in 1,000 overtone Cepheids is nearly silent at any one time"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "Of some 3,200 overtone Cepheids in the Magellanic Clouds about 1 in 1,000 is nearly silent at any one time, give or take a factor of two. The rule fixed beforehand gave 1 in 620 to 1 in 770. It had a hole, repaired after the count. This page's star isn't among those counted."
images:
  figure: findings/followups/quiet-cepheid-beat-tripled-2015-2019/assets/how-often-cepheids-pause/figure.webp
  figure_caption: "The 14 stars our repaired rule calls asleep in some year, the last one wrongly. A point is the height of the beat in one year, compared with the star's own strong years: OGLE blue, Gaia orange, ATLAS green. Open points are too rough to count. In shaded years the beat has at most a third of its full height, errors included"
evidence:
  - label: "Rule fixed before the count"
    value: "asleep in 29 of 18,067 good star-years (OGLE 2001 to 2009), 25 of 16,841 (OGLE, nearly all 2010 to 2015), 15 of 11,554 (Gaia 2014 to 2019): 1 in 623, 1 in 674, 1 in 770"
  - label: "Rule repaired after the count"
    value: "19 of 18,002, 12 of 16,777, 13 of 11,419: 1 in 947, 1 in 1,398, 1 in 878. Joined, only to see the width: 1 in 1,050 (95% range 610 to 2,440)"
  - label: "Planted sleeps"
    value: "297 and 298 of 300 found (OGLE, Gaia), beats cut to 5 to 20 percent. None of 1,200 full and half beats called asleep"
  - label: "Ground-tone Cepheids"
    value: "first rule 1 false sleeper among 491, the most allowed. Repaired rule none of 482 in 5,264 good years"
  - label: "Still asleep"
    value: "OGLE-LMC-CEP-3588 since 2015, in every year ATLAS watched it, 2022 to 2026. OGLE-SMC-CEP-3043 since 2014, ATLAS's five years taken together"
  - label: "Can't tell"
    value: "whether long sleepers wake again: one long fall and one long wake, each one per 31,000 star-years (5,500 to 1.2 million)"
reproduce:
  command: python3 findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/check.py
  data_inputs: "The attached tables are enough (plain Python 3, no packages). They were made from public light curves of OGLE and Gaia"
  files:
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/check.py
      label: "Counts the numbers again by both rules"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/README.md
      label: "The rule, other settings, and what the program doesn't count again"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/sleepers.csv
      label: "The sleepers year by year"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/stars.csv
      label: "3,245 overtone and 500 ground-tone Cepheids"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/years-ogle-2001-2009.csv
      label: "Height of the beat, star by star and year by year: OGLE, 2001 to 2009"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/years-ogle-2010-2019.csv
      label: "The same: OGLE, 2010 to 2019"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/years-gaia.csv
      label: "The same: Gaia, 2014 to 2019"
    - path: findings/followups/quiet-cepheid-beat-tripled-2015-2019/code/how-often-cepheids-pause/years-control.csv
      label: "The same: ground-tone Cepheids"
---

**About 1 in 1,000 is nearly silent at any one time, give or take a factor of two.**

This page's star was too quiet to see from 2001 to 2008 and beats strongly today. How common are such pauses? Cepheids are stars that swell and shrink like a clock. We measured the beat of some 3,200 in the Magellanic Clouds, two small neighbor galaxies, year by year: with OGLE, a telescope in Chile, and Gaia, a space telescope. All beat in the overtone, like a guitar string that swings in two halves. So does this page's star. A star is **asleep** in a year in which its beat has at most a third of its usual height, errors included.

| Years asleep, of all good years | OGLE, 2001 to 2009 | OGLE, 2010 to 2015 | Gaia, 2014 to 2019 |
|---|---|---|---|
| **Rule fixed before the count** | 29 of 18,067 | 25 of 16,841 | 15 of 11,554 |
| share (95% range) | 1 in 623 (340 to 1,850) | 1 in 674 (380 to 1,700) | 1 in 770 (400 to 2,300) |
| **Rule repaired after the count** | 19 of 18,002 | 12 of 16,777 | 13 of 11,419 |
| share (95% range) | 1 in 947 (450 to 4,500) | 1 in 1,398 (770 to 4,200) | 1 in 878 (450 to 2,900) |

*The middle column holds 72 good years from 2016 to 2019, too. For the ranges we drew whole stars again and again. All years joined, only to see the width: 1 in 1,050 (610 to 2,440). We had seen OGLE's years before. Only Gaia's are new, and even there we knew three of the sleepers.*

**Why two rules?** A star's usual height came from its second strongest year, even if that year was badly measured. Then an even, low beat can look like a long sleep. The repaired rule takes well measured years only. Of 20 stars 14 are left. The repair came after the count and against our plan. Whoever wants only what was fixed before should use the upper rows.

| The 14 stars | What they do |
|---|---|
| OGLE-LMC-CEP-1119, 1189, 1546, 4477, OGLE-SMC-CEP-2994, 4237 | rest for one or two years and return (1189: one to three, it has no light in 2008 and 2009). 1119 and 4237 do it more than once, 1189 perhaps. In 2019, our last year, 4237 is asleep again; for 1189 one stray point decides |
| OGLE-LMC-CEP-3588 | grew from 0.06 to 0.22 magnitudes (about 6 to 20 percent of its light) between 2010 and 2013, nearly silent by 2016, still asleep in every year from 2022 to 2026 (ATLAS: 0.010 ± 0.004). We have no good light from 2019 to 2021 |
| OGLE-SMC-CEP-3043, OGLE-LMC-CEP-2716 | sank for years and fell asleep in 2014. In 2016 both lay just above our line. The first is still asleep, by ATLAS's years 2022 to 2026 together. The second shows a hint of a return in 2026 |
| OGLE-SMC-CEP-2046, OGLE-LMC-CEP-1451 | asleep when our data begin in 2001, then woke slowly |
| OGLE-LMC-CEP-4713 | asleep in 2016 and 2017, then stays at about a third |
| OGLE-LMC-CEP-3354 | asleep in 2005 and 2006, awake in its next good year, 2019 |
| OGLE-SMC-CEP-4685 | **not asleep.** Gaia caught mostly the faint half of its beat, and our program threw out the one bright visit |

| Test | Outcome |
|---|---|
| 300 sleeps planted for each telescope, 90 percent needed | 297 and 298 found |
| 600 full and 600 half beats, at most one of each may be called asleep | none |
| 500 ground-tone Cepheids, at most one sleeper | **just passed:** one, a false one. Repaired rule: none |
| 8 beats planted into ATLAS's pictures, 8 in 10 needed | **just passed:** 7. One steady star to compare instead of the planned ten |

No test noticed the hole. We did, because OGLE's years held three times as many sleepers as we had expected.

**What can fool this number**
- **Missing sleepers.** OGLE lists a star only if it beat while OGLE was watching. This page's star isn't on that list, so it isn't counted. For long sleeps our share is a lower limit.
- **The line.** At most half of the usual height gives 1 in 550, at most a quarter 1 in 2,430.
- **Few stars.** OGLE-SMC-CEP-2046 alone brings 10 of the 44 years. Without it: 1 in 1,360.
- **Stray points.** We measured all 44 sleeping years again without striking out a single visit. In two of them the beat then stands above our line: OGLE-SMC-CEP-4685's, and OGLE-LMC-CEP-1189's of 2019. Without these two Gaia gives 1 in 1,040 instead of 1 in 878.
- **Two tones.** Two steady, nearly equal beats can cancel each other for years. Of the 13 real sleepers that fits only OGLE-SMC-CEP-3043 well.

**Not shown:** whether long sleepers wake again. We saw one long fall and one long wake. The steady giants that look like Cepheids, perhaps 21 to 30 percent of such giants in the Large Cloud ([Narloch and others 2019](https://arxiv.org/abs/1908.00447)), are far too many for pauses like these.

**Who saw it before.** Seven of the 14 were known to change. Süveges and Anderson drew the pause of OGLE-LMC-CEP-1119 in [2017](https://arxiv.org/abs/1703.10334) (figure D.3). OGLE's astronomers wrote in [2016](https://arxiv.org/abs/1601.02020) that OGLE-SMC-CEP-3043 had stopped, and showed OGLE-LMC-CEP-1546 as a beat that swells and fades. OGLE-LMC-CEP-1189 is marked in [Poleski's list](https://arxiv.org/abs/0901.0884) of 2008. Smolec and others describe OGLE-LMC-CEP-4477 ([2022](https://arxiv.org/abs/2212.06732)). Haden Wasserbaech followed [OGLE-SMC-CEP-2046](https://skydex.org/ogle-smc-cep-2046) through two falls, and a table there shows OGLE-LMC-CEP-2716 growing. That one and 1451 are also in [our entry on Leavitt's Cepheids](https://skydex.org/leavitt-cepheids-a-century-later). Paweł Pietrukowicz came nearest to our question: of Harvard's old Cepheids none of [378 in the Large Cloud](https://arxiv.org/abs/astro-ph/0108407) had stopped (2001), and one of [558 in the Small Cloud](https://arxiv.org/abs/astro-ph/0206046) "may have" (2002). That one beats today. A count of pauses we found neither in these papers nor on Skydex (1 January 2027).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
