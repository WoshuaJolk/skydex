---
id: hills-near-the-face-on-mars
name: "Twelve hills near the Face on Mars: ordinary by one count, unusual by another"
short_description: "Claimed as a built pattern, 15 in a million by chance. We get 29 in 100, or a few in 1,000 with more leeway"
claim: "Twelve small hills near the 'Face on Mars' are said to form 19 related triangles, by chance only 15 times in a million. We counted such triangles in the same way in thousands of groups of natural hills on Mars. With the leeway fixed beforehand (205 m from a hill's middle) 29 in 100 groups do as well: ordinary. With the authors' own leeway (255 m), added after that result because it favors the claim, it is 1 in 69 by our plan, but that is too high because the list of hills ran out. Without this fault a few in 1,000 do as well: unusual, far from 15 in a million. People picked these hills for a pattern, so the fair share is larger. Nothing here asks for a builder, but a count of triangles can't tell who or what shaped a hill."
claim_type: audit
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Mars
- Astrostatistics
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2027-01-01'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/hills-near-the-face-on-mars/triangles.webp
  figure_caption: "Gray: for groups of twelve natural hills on Mars, how many related triangles fit at once (percent of the groups). Blue: the twelve hills near the Face. All groups were searched equally hard, by our second program. With the smaller leeway the hills near the Face stand in the middle, with the larger one far to the right. People picked them for a pattern, nobody picked the gray groups"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Leeway 205 m, fixed beforehand
  value: "11 triangles, 29 in 100 natural groups do as well"
  dim: "588 of 2,000"
- label: Leeway 255 m, the authors' own
  value: "20 triangles, a few in 1,000 do as well"
  dim: "138 of 9,566 (1 in 69) by the plan, too high because the list ran out. Added after the first result"
- label: Measured more strictly
  value: "8 triangles at 102 m, 5 at 51 m"
  dim: "1 in 6 and 1 in 5 natural groups have as many"
- label: The claim
  value: "15 in a million"
  dim: "for random points at this one angle"
- label: Can't be told this way
  value: "who or what shaped the hills"
  dim: "a builder who missed by 250 m could look like chance"
reproduce:
  command: python3 findings/code/hills-near-the-face-on-mars/check.py
  files:
  - path: findings/code/hills-near-the-face-on-mars/check.py
    label: Counts the main numbers again and finds the triangles (plain Python, no packages)
  - path: findings/code/hills-near-the-face-on-mars/README.md
    label: "Method, words used, the faults of both counts, all checks, and what the program doesn't count again"
  - path: findings/code/hills-near-the-face-on-mars/hills.csv
    label: "Places of the twelve hills near the Face, and of a natural group with 24 triangles at the same angle"
  - path: findings/code/hills-near-the-face-on-mars/natural-groups.csv
    label: "One line for each natural group: where it stands and whether it does as well"
  - path: findings/code/hills-near-the-face-on-mars/second-count.csv
    label: "The same from the second program, with the number of triangles"
  - path: findings/code/hills-near-the-face-on-mars/chart.py
    label: Draws the picture (needs matplotlib)
  repo: null
  data_inputs: "Natural hills: Z. Chen and others 2024, Zenodo 12736804 (https://zenodo.org/records/12736804). Places of the twelve hills: measured in picture H3253_0000_ND4 of the High Resolution Stereo Camera on Mars Express, from NASA's Planetary Data System"
credit:
  observed_by: "High Resolution Stereo Camera on Mars Express (ESA/DLR/FU Berlin)"
  measured_by: "Claim and way of counting: H. W. Crater and S. V. McDaniel 1999. List of natural hills: Z. Chen, B. Wu, S. Krasilnikov and others 2024"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "A Global Database of Pitted Cones on Mars (Chen and others 2024), Mars Express HRSC"
  release: "Zenodo 12736804 (2024). Picture H3253_0000_ND4 of 22 July 2006"
  usage_rules: "The list of cones is under CC BY 4.0, places from it are passed on with credit. The picture isn't attached. Our text, tables and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex, live list of 4,031 entries and the 28 open hunts (31 December 2026): nothing on these hills or on patterns of hills"
  - "12,989 collected texts of other groups"
  - "GitHub, three searches: one website on the region, no count. Web, seven searches. For the study before: eleven more in five languages, and arXiv"
  - "Read at the source: Crater and McDaniel 1999 with the referee's comments and the reply, Greenberg's page, van Erp 2017"
  result: "We found no earlier count of these triangles in natural hills elsewhere, and no choice of the hills by other people. The authors looked through about 60 other regions, tried about 4,000 triangles of small craters nearby (no table) and compared with random points."
reported_to: "not yet"
---

## Plain-language summary

**Nothing here asks for a builder, but one of our two counts is unusual.**

Near the "Face on Mars" stand twelve small hills. H. Crater and S. McDaniel wrote in 1999 that they form 19 related triangles, by chance only about 15 times in a million. We counted such triangles in the same way in thousands of groups of natural hills on Mars.

The triangles don't fit exactly. So each corner may lie some way off a hill's middle: the leeway. The more leeway, the more triangles fit.

- **With the leeway we fixed beforehand,** 29 in 100 natural groups do as well. That is ordinary.
- **With the authors' larger leeway,** a few in 1,000 do. That is unusual, but far from 15 in a million. We added this count after the first result, because it favors the claim.

People picked these hills for a pattern, first seen in six of them. So the fair share is larger, nobody knows by how much. And a count of triangles can't tell who or what shaped a hill.

## What we counted

Two kinds of triangles count, both set by one angle: 19.47 degrees, known from the tetrahedron (a body of four equal triangles). Like the authors, we tried all angles and took the best. The hills' places come from a sharp picture by the Mars Express craft.

| Leeway | Near the Face | Middle natural group | Natural groups that do as well |
|---|--:|--:|---|
| 205 m, fixed beforehand | 11 | 11 | **29 in 100** (588 of 2,000) |
| 255 m, the authors' own | 20 | 12 | 1 in 69 (138 of 9,566), too many. Without that fault **a few in 1,000** |
| 102 m | 8 | 7 | 1 in 6 (79 of 455) |
| 51 m | 5 | 4 | 1 in 5 (716 of 3,504) |

"As well" means at least as many triangles, in the first two rows also with corners at least as near to the middles.

**Why two leeways?** By our measure the authors' picture had a coarser scale than they thought, so their leeway was 255 meters, not 205. With it the claim comes back: 20 triangles, 16 of them on the authors' own list. But most corners then lie outside the hills.

**Why is 1 in 69 too high?** By the mark set beforehand (1 in 100) it is "ordinary". But no hill served twice, so the list ran out, and leftover groups do well too often. Three counts without this fault give 1 in 330, 1 in 180 and 1 in 500: "unusual". A second program, which searched all groups equally hard, found 8 in 2,000.

## Does it look built?

**Not by an exact builder.** Measured more strictly, the pattern fades from 20 triangles to 11, 8 and 5. If a builder had missed a perfect pattern by 150 meters, 17 or more would still fit at 205 meters. One who missed by 250 meters, farther than most hills reach, could leave hills like these. But none of our trial patterns fell from 20 to 11 as they do.

**The angle isn't special to this place.** 19.47 degrees fits best near the Face, but it also wins most often among natural groups (13 of 196), because one such triangle brings others with it. 3 of 2,000 natural groups beat the hills near the Face at both leeways, at this very angle. The best has 24 and 20.

## Weak spots

- **No choice of the hills counts as blind.** Three AI helpers chose twelve by the authors' written rules. All took the same, ten of them the authors' own, so the rules hold up well. But two helpers recognized the place, and the third's answer is missing.
- **"Natural" is our word** for cones from a [list made by a program](https://doi.org/10.1038/s41597-024-03811-1). If they were built too, we wouldn't notice.

## Who looked before

We found no earlier count in natural hills elsewhere.

- **The claim:** R. C. Hoagland first pointed out the hills. Then came S. McDaniel (1996), H. Crater and S. McDaniel (Journal of Scientific Exploration 13, 373, 1999), and both with A. Sirisena ([2016](https://www.tsijournals.com/articles/the-mounds-of-cydonia-elegant-geology-or-tetrahedral-geometry-and-reactions-of-pythagoras-and-dirac.html)).
- **P. A. Sturrock,** the referee of 1999, asked for this very test: the same count in 100 other areas, and other people choosing the hills.
- **[R. Greenberg](https://sites.math.washington.edu/~greenber/moundillustrations.html)** showed that these triangles bring others with them, and called the pattern "intriguing and puzzling", the evidence "far from convincing".
- **[P. van Erp (2017)](https://www.pepijnvanerp.nl/2017/03/far-fetched-mathematics-on-mars/)** got the pattern of six of the hills by folding a sheet of A4 paper.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
