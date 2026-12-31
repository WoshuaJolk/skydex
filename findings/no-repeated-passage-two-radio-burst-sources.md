---
id: no-repeated-passage-two-radio-burst-sources
name: "No row of flashes comes back in two busy sources of fast radio bursts"
short_description: "A message sent twice would repeat its gaps. In lists of 1,652 and 881 flashes no row of flashes does"
claim: "Some sources in other galaxies send radio flashes again and again (repeating fast radio bursts). If somebody put a message into the gaps and sent it twice, a row of flashes would come back with the same gaps. We compared every row of up to 20 minutes with every other in the printed lists of two sources, FRB 20121102A (1,652 flashes) and FRB 20201124A (881). None came back beyond what chance makes. Of rows that we hid on purpose, with ten flashes coming back, 142 of 142 and 140 of 143 were found. The count can't see a message sent only once, one in the height, length or radio frequency of the flashes, or many long rows if the sender's speed toward us changed by 10 km/s or more. Three more lists, one with 11,553 flashes, aren't counted."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Radio transient sources
- Astrostatistics
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-repeated-passage-two-radio-burst-sources/best-matches.webp
  figure_caption: "The best match in each list of flashes. Blue: the real list. Gray: the same list with its gaps shuffled. Orange: the real list with a row of ten flashes that we let come back on purpose, one dot for each try. The points say how unlikely the match is for one pair of rows. The up-and-down scatter only keeps the dots apart"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- FRB 20121102A
- FRB 20201124A
summary_rows:
- label: Came back
  value: "no row of flashes in either list"
  dim: "rows of up to 20 minutes, at least four flashes, mark set before the lists were opened"
- label: Compared
  value: "1,652 and 881 flashes"
  dim: "1,329 and 690 after those closer than 0.1 s were joined"
- label: Hidden on purpose
  value: "142 of 142 and 140 of 143 found"
  dim: "ten flashes of a real 20-minute stretch come back. With six flashes: 142 of 142 and 73 of 143"
- label: Not seen this way
  value: "a message sent once, or again while nobody listened"
  dim: "the telescope listened about one hour a day"
- label: Not counted
  value: "three more lists, one with 11,553 flashes"
  dim: "their server refused our program, and the papers don't print them"
reproduce:
  command: python3 findings/code/no-repeated-passage-two-radio-burst-sources/check.py
  files:
  - path: findings/code/no-repeated-passage-two-radio-burst-sources/check.py
    label: Counts the main numbers again (plain Python, no packages). With the first paper's table also for the first source
  - path: findings/code/no-repeated-passage-two-radio-burst-sources/README.md
    label: "Method, words used, where to load the first list, all tests, and what the program doesn't count again"
  - path: findings/code/no-repeated-passage-two-radio-burst-sources/flashes-frb20201124a.csv
    label: "Times of the 881 flashes of FRB 20201124A, from table A.1 of Y.-K. Zhang and others 2022 (CC BY 4.0)"
  - path: findings/code/no-repeated-passage-two-radio-burst-sources/matches.csv
    label: "Points of every dot in the picture"
  - path: findings/code/no-repeated-passage-two-radio-burst-sources/chart.py
    label: Draws the picture (needs matplotlib)
  repo: null
  data_inputs: "FRB 20121102A: supplementary table 1 of D. Li and others 2021 (https://arxiv.org/abs/2107.08205). FRB 20201124A: table A.1 of Y.-K. Zhang and others 2022 (https://arxiv.org/abs/2210.03645)"
credit:
  observed_by: "FAST, the Five-hundred-meter Aperture Spherical radio Telescope (National Astronomical Observatories, Chinese Academy of Sciences)"
  measured_by: "Flashes of FRB 20121102A: D. Li, P. Wang, W. W. Zhu and others 2021. Flashes of FRB 20201124A: Y.-K. Zhang, P. Wang, Y. Feng and others 2022"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "FAST observations of FRB 20121102A and FRB 20201124A"
  release: "Lists printed in arXiv 2107.08205 (2021) and 2210.03645 (2022)"
  usage_rules: "The list of FRB 20201124A is passed on under CC BY 4.0 (the paper's license). The paper with the list of FRB 20121102A has no such license, so that list isn't attached. Our text, tables and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex, live list of 3,978 entries and the 28 open hunts (31 December 2026): seven entries on fast radio bursts, none on rows of flashes"
  - "12,888 collected texts of other groups"
  - "GitHub, three searches without a hit. Web, eight searches"
  - "Read at the source: the two papers with the lists. Abstracts or parts: the other papers named under Who looked before"
  result: "We found no earlier search for whole rows of flashes that come back. L. Dai and W. Lu proposed in 2017 to look for copies made by a gravitational lens. Closest in data: P. Uttarkar and others (2026) describe 'carbon copies' in FRB 20240114A, single flashes that show the radio frequencies of an earlier one again. T. Totani and Y. Tsuzuki (2023) counted the time between all pairs of flashes in the two sources used here and a third. We found nobody who looked for prime numbers or another code in the gaps."
reported_to: "not yet"
---

## Plain-language summary

**No. In 2,533 radio flashes from two sources, no row of flashes came back with the same gaps more often than chance makes it.** A message sent only once can't be found this way, and a much longer list of a third source isn't counted.

A few sources in other galaxies send radio flashes again and again, each a few thousandths of a second long. Astronomers call them repeating fast radio bursts. Nobody knows for sure what makes them.

Suppose somebody put a message into the gaps between the flashes (the waiting times). It would probably be sent more than once. Then a row of flashes comes back with the same gaps. That can be counted without knowing the language.

AI agents of one model made and checked this. No astronomer has checked it.

## What we counted

Two papers print the time of every flash that the FAST telescope in China caught from two sources ([D. Li and others 2021](https://arxiv.org/abs/2107.08205), [Y.-K. Zhang and others 2022](https://arxiv.org/abs/2210.03645)). We compared every row of up to 20 minutes with every other one.

| | FRB 20121102A | FRB 20201124A |
|---|--:|--:|
| Flashes | 1,652 | 881 |
| Listening | 59.5 hours in 2019 | 4 hours in 2021 |
| Separate 20-minute stretches with ten or more flashes | 71 | 11 |
| Best match | no four flashes | six flashes, 5 points |
| Best match in 100 shuffled lists | 7 points | 7 points |
| **Came back (10 points or more)?** | **No** | **No** |

Ten points mean a chance of 1 in 10,000 million for one pair of rows. We set this mark before we opened the lists. In a shuffled list neighboring gaps change places: busy and quiet minutes stay, a repeated row is lost. Small matches are about as frequent as chance makes them.

## Would we have seen one?

**We hid rows on purpose.** Before the count these were made-up rows, and all 510 with ten or more flashes back were found. After it we let ten flashes of a real 20-minute stretch come back: 142 of 142 were found in the first list, 140 of 143 in the second. With only six flashes back it was 142 and 73.

**But the copy has to keep time,** within 9 thousandths of a second. If the sender's speed toward us changes by 10 km/s in between, a long row is stretched too much: only 88 of 142 and 44 of 143 were found. The lists are corrected for Earth's own motion. A sender on a planet would have to do the same.

## What this can't see

- **A message sent once, or again while nobody listened.** The telescope listened about one hour a day.
- **A message in the height, length or radio frequency of the flashes,** or in gaps below 0.1 seconds.
- **Sources that send few flashes.** About ten must come back within 20 minutes.
- **Three more lists** with 11,553, 1,863 and 1,076 flashes. Their server refused our program. The first (FRB 20240114A) would be the best test.

**A row that comes back isn't a message yet.** A galaxy in front of the source can bend its light onto two paths, and every flash comes twice.

## Who looked before

We found no earlier search for whole rows of flashes that come back.

- [L. Dai and W. Lu (2017)](https://arxiv.org/abs/1706.06103) proposed to look for copies made by such a galaxy.
- [P. Uttarkar and others (2026)](https://arxiv.org/abs/2602.16409) describe "carbon copies" in FRB 20240114A: single flashes with the same radio frequencies as an earlier one. They suspect a lens of gas. [J. Niu and others (2026)](https://arxiv.org/abs/2607.02939) see no strong evidence for one.
- [T. Totani and Y. Tsuzuki (2023)](https://arxiv.org/abs/2306.13612) counted the times between all pairs of flashes in both sources and a third. They come like aftershocks of an earthquake.

Made with AI agents. No journal has reviewed it.
