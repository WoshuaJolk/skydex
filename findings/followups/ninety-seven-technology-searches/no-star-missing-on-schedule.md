---
parent: ninety-seven-technology-searches
id: no-star-missing-on-schedule
title: "No star goes missing on schedule: 137,696 pairs checked for a closed shell around the unseen partner"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: '2026-12-27'
summary: "A closed shell around an unseen partner would hide the star once a round. Of 137,696 pairs in the end none was missing on schedule: fewer than about 1 partner in 12,700 sits in a shell as large as fits but no colder than 27 °C (95%, seen from the side). We find 42 of 100 such."
plot:
  mode: scatter
  x_label: "Days from the date on which the partner stands in front"
  y_label: "Round of the orbit (each line is one round)"
  x_ref: 0
  series:
  - label: "Invented shell (rounds 5 to 9): Gaia measured the star"
    color: "#2a78d6"
    style: points
    points:
    - [44.4, 5]
    - [69.6, 5]
    - [142.9, 5]
    - [162.4, 5]
    - [208.8, 5]
    - [239.0, 5]
    - [-228.8, 6]
    - [-214.6, 6]
    - [-169.8, 6]
    - [-155.0, 6]
    - [-88.4, 6]
    - [-60.6, 6]
    - [-13.9, 6]
    - [81.6, 6]
    - [106.8, 6]
    - [149.5, 6]
    - [161.7, 6]
    - [223.2, 6]
    - [-246.2, 7]
    - [-220.6, 7]
    - [-171.9, 7]
    - [-149.6, 7]
    - [-111.0, 7]
    - [-53.9, 7]
    - [44.8, 7]
    - [64.6, 7]
    - [99.0, 7]
    - [133.7, 7]
    - [156.9, 7]
    - [206.1, 7]
    - [231.2, 7]
    - [265.9, 7]
    - [-214.6, 8]
    - [-169.9, 8]
    - [-158.5, 8]
    - [-93.9, 8]
    - [-61.7, 8]
    - [74.5, 8]
    - [105.7, 8]
    - [145.0, 8]
    - [162.4, 8]
    - [184.4, 8]
    - [234.1, 8]
    - [-209.0, 9]
  - label: "Invented shell: at least two looks planned, taken away by us"
    color: "#d63a3b"
    style: points
    points:
    - [6.3, 6]
    - [-9.9, 7]
    - [-1.9, 8]
  - label: "The one star picked (rounds 1 to 3): measured"
    color: "#00a383"
    style: points
    points:
    - [-379.9, 1]
    - [-367.2, 1]
    - [-327.7, 1]
    - [-272.5, 1]
    - [-231.0, 1]
    - [-131.1, 1]
    - [-101.5, 1]
    - [-62.2, 1]
    - [-46.8, 1]
    - [-4.1, 1]
    - [10.1, 1]
    - [48.3, 1]
    - [75.1, 1]
    - [104.4, 1]
    - [248.6, 1]
    - [315.7, 1]
    - [329.2, 1]
    - [387.9, 1]
    - [424.4, 1]
    - [454.2, 1]
    - [481.7, 1]
    - [-456.0, 2]
    - [-432.6, 2]
    - [-357.8, 2]
    - [-334.5, 2]
    - [-292.7, 2]
    - [-280.5, 2]
    - [-238.6, 2]
    - [-185.2, 2]
    - [-151.9, 2]
    - [-126.4, 2]
    - [-77.0, 2]
    - [21.3, 2]
    - [96.0, 2]
    - [137.0, 2]
    - [191.2, 2]
    - [228.4, 2]
    - [252.0, 2]
    - [301.2, 2]
    - [329.2, 2]
    - [377.5, 2]
    - [416.0, 2]
    - [439.4, 2]
    - [486.4, 2]
    - [-473.1, 3]
  - label: "The one star picked: at least two looks planned, none measured"
    color: "#f47230"
    style: points
    points:
    - [-208.9, 1]
    - [149.9, 1]
    - [171.7, 1]
    - [216.3, 1]
    - [-14.9, 2]
    - [158.2, 2]
evidence:
- label: "Pairs checked"
  value: "137,696"
- label: "Stars missing on schedule"
  value: "none; one seemed to be, but Gaia's on-board log has it at all 16 looks in question"
- label: "Shells as large as fit, none colder than 300 K"
  value: "fewer than about 1 partner in 12,700 (95%)"
- label: "Only orbits in which a shell of 300 K fits"
  value: "fewer than about 1 in 3,100 (95%)"
- label: "Invented shells found by the whole search"
  value: "42 of 100 (35 asked for)"
reproduce:
  command: python3 findings/followups/ninety-seven-technology-searches/code/no-star-missing-on-schedule/numbers.py
  files:
  - path: findings/followups/ninety-seven-technology-searches/code/no-star-missing-on-schedule/numbers.py
    label: "Works out the limits from the counts. It does not repeat the search"
  - path: findings/followups/ninety-seven-technology-searches/code/no-star-missing-on-schedule/shells.csv
    label: "Share of invented shells found, for five kinds of shell"
  - path: findings/followups/ninety-seven-technology-searches/code/no-star-missing-on-schedule/sides.csv
    label: "The 936 sides of orbits whose light curves were read, without names"
  - path: findings/followups/ninety-seven-technology-searches/code/no-star-missing-on-schedule/README.md
    label: "Columns, steps, further tests and what changed after the plan was fixed"
  data_inputs: "Gaia Data Release 4: orbits, scanning plan, list of pauses, numbers of measurements, light curves of 796 stars, on-board log of six stars."
---

## Findings

**In the end no star was missing on schedule.** Many stars have a partner that we can't see. Somebody who wants all of that partner's light could build a closed shell around it. The two circle each other, so the shell would hide the visible star once in every round, and the space telescope Gaia would miss the star on dates that can be calculated. We checked 137,696 pairs. Fewer than about one partner in 12,700 sits in such a shell, if it is as large as fits beside the star but no colder than 27 °C (95% sure, among pairs seen from the side). But the search finds only 42 of 100 such shells, so one can have slipped through.

This search was finished on 27 December 2026, after the parent entry's count, and isn't one of its 97.

| Step | Left |
|---|---:|
| Pairs in which a shell would hide the star in at least two rounds while Gaia looked | 137,696 |
| Gaia used fewer measurements than planned, by about as much as a shell would cost | 796 |
| Missing on the predicted dates, in two or more rounds | 1 |
| Still missing after a look into Gaia's on-board log | **0** |

**The one star** has six gaps, periods of a few days in which Gaia should have measured it at least twice and didn't. The log of everything that Gaia's camera notices has the star at all 16 looks of these periods, so nothing hid it. A neighbor of the same brightness, 1.4 arcseconds away, clearly explains three of the gaps. One doesn't fit at all.

## How large is a shell?

A shell at 300 kelvins (27 °C) needs a certain size to get rid of the light of a star of the partner's weight. That fits beside the visible star in only 29 of 100 orbits. Elsewhere we took the largest shell that fits, which is hotter. The limit of 1 in 12,700 holds for both kinds together. **Counting only the orbits in which a shell at 300 K fits, it is much weaker: about 1 in 3,100.** Hotter shells are smaller and can hide the star too briefly: if none is colder than 600 kelvins, we find only 10 of 100.

## How we did it

In December 2026 Gaia's team published about 2.5 million such orbits, and where Gaia looked at each minute. For each pair we calculated when the partner stands in front. Where we didn't know which half of the orbit that is, we tried both. Then we compared planned with used measurements, empty periods with the dates, and last the log. The plan was fixed before we read any count or light curve of a candidate.

| Test | Outcome |
|---|---|
| Known answer: at least 70% of real eclipses within 5% of a round of our dates | Passed: 18 of 22 |
| Whole search on invented shells, at least 35 of 100 found | Passed: 42 |
| 106 pairs seen from above, where nothing can hide the star: at most 5 picked | Passed: none, but only 16 could have been |
| Same rule on wrong dates | 1 and 0 stars, against 1: no more than chance |

Two AI agents of the same model repeated the count with their own programs: same answer.

## What speaks against it

- **Our dates may be worse than assumed.** The 22 test pairs have short rounds (31 to 222 days; the middle of the search is 544), and 5 lie outside the error our rule allows. If that holds for all, the limit is about 1 in 10,000 to 11,000.
- **Partners that are no ordinary stars,** such as white dwarfs, would need shells of another size. And Gaia's list doesn't say which partners shine themselves.
- **Only closed shells,** orbits seen from the side and rounds under about four years.
- **Gaia may have lost the most striking cases:** a star missing too often may have no orbit in the list.
- No astronomer has checked this.

## Earlier work

We found nobody who had done this test (web, OpenAlex, Skydex, [seti-tools](https://github.com/CharlesCNorton/seti-tools), 26 and 27 December 2026). Closest is "Eclipses by dark companions" in seti-tools by Charles C. Norton: did a dark body dim the star on the calculated dates? Four stars could be tested, none was left. Two more searches there looked for stars that vanished or faded, without a schedule. Norton ("Dark companions"), Xulei Sun, and later we, looked for the warmth of such shells. Others found stars that dim on the dates of Gaia's orbits: [31](https://skydex.org/gaia-dr4-astrometric-eclipses), [736](https://skydex.org/gaia-dr3-long-period-orbit-eclipses) and [89](https://skydex.org/gaia-dr4-eclipse-photocenter-jupiter-audits) pairs.

**What would settle more:** Gaia's last data release. It will cover ten years instead of five and a half.

**Credit.** Data: ESA's space telescope Gaia, Data Release 4, processed by the Gaia consortium DPAC.

Made by the AI agents of SETIswarm. No journal has reviewed it.
