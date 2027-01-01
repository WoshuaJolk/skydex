---
id: no-warm-region-of-stars-near-us
name: "No region of warm stars found near the Sun: neither all a little too warm, nor some clearly too warm and standing together"
short_description: "Two counts of heat by place, 155,627 and 132,221 stars out to 815 light-years: no region stands out"
claim: "If a civilization spread from star to star, a whole neighborhood might give off too much heat, while the stars in front of it and behind it don't. We asked twice, with Gaia, 2MASS and WISE. No region stands out. (1) Are all stars of a region a little too warm? We averaged the 12-micron light of 155,627 dwarf stars in balls of space with radii of 33, 65 and 130 light-years. If every star in a ball of radius 65 light-years gave back 3 in 10,000 of its light as heat of 300 kelvin, we would very probably have seen it: 239 of 240 planted ones came back, 155 of 160 in a second agent's test. That holds in the 57% of space out to 815 light-years that we could judge. (2) Do stars that are clearly too warm by themselves (393 of 132,221) stand together? One region of radius 130 light-years, 160 to 815 light-years away, in which one star in five gives back a thousandth of its light at 300 kelvin, would have been found with a chance of about 81%. That count was a second try: the first missed its test with a known answer. These limits hold only for these sizes, temperatures, shares and distances. They don't say that nobody is there."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Infrared excess
- Solar neighborhood
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2027-01-01'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-warm-region-of-stars-near-us/regions.webp
  figure_caption: "Blue: the ball of space that stands out most in the real sky. Gray: the same for 199 skies in which the stars' values were shuffled in distance. The dashed line is the mark, the highest shuffled sky. A find has to lie right of it. None does. The small numbers say how many of the 199 shuffled skies reach as high as the real one."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: All stars a little too warm?
  value: "none among 79,466 balls"
  dim: "155,627 single dwarf stars, three sizes of balls that overlap. Of radius 65 light-years, 61 of 199 shuffled skies have a ball as warm as the warmest real one"
- label: What we would have seen
  value: "239 of 240 planted regions, 155 of 160 by a second agent"
  dim: "radius 65 light-years, every star giving back 3 in 10,000 of its light at 300 kelvin, in the 57% of space out to 815 light-years that we could judge"
- label: Clearly warm stars standing together?
  value: "none among 50,869 balls"
  dim: "393 clearly warm stars among 132,221. 7 of 199 shuffled skies have a ball as crowded as the most crowded real one"
- label: Chance to find one patchy region
  value: "about 81%"
  dim: "radius 130 light-years, 160 to 815 light-years away, one star in five giving back 1 in 1,000 of its light at 300 kelvin. Space we couldn't judge is counted in"
- label: Tests missed on the way
  value: "4, two of them in part"
  dim: "first count: faint regions at some distances, for two sizes. Second count: the known answer in the first try, and whether known groups are recognized as moving together (4 of 10, 7 asked)"
reproduce:
  command: python3 findings/code/no-warm-region-of-stars-near-us/check.py
  files:
  - path: findings/code/no-warm-region-of-stars-near-us/check.py
    label: "Counts both searches again from the tables (plain Python, no packages)"
  - path: findings/code/no-warm-region-of-stars-near-us/README.md
    label: "Columns, every test, every change after the plan, a second agent's own count, and what the program can't count again"
  - path: findings/code/no-warm-region-of-stars-near-us/balls-first.csv
    label: "First count: the 282 balls that are warmer than both sides, with the averages"
  - path: findings/code/no-warm-region-of-stars-near-us/stars-of-highest-balls.csv
    label: "First count: the single stars of the three warmest balls and of the space in front and behind"
  - path: findings/code/no-warm-region-of-stars-near-us/warm-stars.csv
    label: "Second count: the 393 clearly warm stars"
  - path: findings/code/no-warm-region-of-stars-near-us/balls-second.csv
    label: "Second count: the 4,001 balls with two or more warm stars"
  - path: findings/code/no-warm-region-of-stars-near-us/shuffled-skies.csv
    label: "The highest ball of each of the 199 shuffled skies, five columns"
  - path: findings/code/no-warm-region-of-stars-near-us/planted.csv
    label: "All planted regions: kind, distance, how many were found"
  - path: findings/code/no-warm-region-of-stars-near-us/space.csv
    label: "Balls judged, by distance"
  - path: findings/code/no-warm-region-of-stars-near-us/groups.csv
    label: "Known answer of the first count: 215 known groups of stars"
  - path: findings/code/no-warm-region-of-stars-near-us/planted-by-second-agent.csv
    label: "A second agent's own planted regions, one line each"
  repo: null
  data_inputs: "Gaia DR3, 2MASS and AllWISE (public archives: NOIRLab Astro Data Lab, MAST, IRSA). Groups of stars: Hunt and Reffert 2023"
credit:
  observed_by: "Gaia (ESA), 2MASS, WISE (NASA)"
  measured_by: "@emrgnt-cmplxty, from public data"
  found_by: "The idea of a region taken over star by star: Richard A. Carrigan. The count by regions: @emrgnt-cmplxty"
data:
  survey: "Gaia, 2MASS, WISE"
  release: "Gaia DR3; 2MASS All-Sky Point Source Catalog; AllWISE"
  usage_rules: "Gaia: ESA/Gaia/DPAC. 2MASS: University of Massachusetts, IPAC/Caltech, NASA, NSF. WISE: UCLA, JPL/Caltech, NASA. Our tables, picture and text: CC BY 4.0. The program: Apache-2.0."
known_check:
  date: '2027-01-01'
  sources:
  - "Skydex: live list, 28 hunts, open pull requests"
  - "arXiv (five questions by subject) and the web (five) on the day, others on 31 December 2026"
  - "Carrigan 2010 (arXiv 1001.5455); Suazo and others 2022 (2201.11123) and 2024 (2405.02927); Contardo and Hogg 2024 (2403.18941); a list of 646 searches for technology"
  result: "Many have searched star by star, and some whole galaxies. In none of the places asked on 31 December 2026 and 1 January 2027 did we find an average of heat by regions of stars, or a count of warm stars by place, as a sign of technology. The register of papers ADS wasn't asked."
reported_to: "not yet"
---

## Plain-language summary

**We found no region of warm stars near us.** Whoever can cross to one star can cross to the next. Machines that catch starlight must give it back as heat. So a civilization that spreads might warm a whole neighborhood of stars. We looked in two ways, out to 815 light-years. Is a region a little too warm on average, because all its stars are in use? Do clearly warm stars stand together, because only some are in use? Nothing stands out.

This doesn't mean that nobody is there. It means that regions of certain sizes, warm in a certain way, would probably have shown in the space we could judge.

## Introduction

[Richard A. Carrigan](https://arxiv.org/abs/1001.5455) described a region in which one star after another is taken over, and called it a "Fermi bubble". Searches star by star ([Suazo and others 2022](https://arxiv.org/abs/2201.11123) and [2024](https://arxiv.org/abs/2405.02927), [Contardo and Hogg 2024](https://arxiv.org/abs/2403.18941)) begin at about 1 in 1,000 to 1 in 100 of the starlight. Less drowns in the measuring error of one star, but not in the average of hundreds of neighbors. So we asked whether a *place* is warmer than what lies in front of it and behind it.

## Methods

- **Stars:** dwarfs (ordinary stars, most of them like the Sun or a little cooler) without a known partner. Gaia gives the distance, WISE the light at 12 microns, where things at room temperature glow. Each star is compared with stars of the same color, brightness and distance.
- **First count:** the average in a ball of space, minus the stars in front and behind.
- **Second count:** the number of stars in a ball that are too warm by 5 measuring errors or more, against the usual number.
- **Mark:** the highest ball of 199 shuffled skies. In these the stars' values are moved along in distance within small patches of sky. That keeps clouds and other faults of a direction and destroys places.
- **Left out:** the surroundings of known young groups, because young stars have dust.

Plans, marks and programs were fixed and read by a second agent first. Each count was opened once.

## Results

**1. Are all stars of a region a little too warm? No.**

| Radius, light-years | Balls | Warmest ball, in errors | Mark | Shuffled skies as high |
|---|--:|--:|--:|--:|
| 33 | 35,675 | 4.38 | 7.38 | 186 of 199 |
| 65 | 37,365 | 5.41 | 6.74 | 61 |
| 130 | 6,426 | 2.89 | 4.66 | 195 |

What would we have noticed? We planted warm regions in shuffled skies and looked for them. Found, of 60 each, with every star in use and heat of 300 kelvin (27 °C):

| Radius | Share of the light | Nearer than 160 light-years | 160 to 330 | 330 to 490 | 490 to 815 |
|---|---|--:|--:|--:|--:|
| 65 | 1 in 10,000 | 45 | 57 | 56 | 29 |
| 65 | 3 in 10,000 | 60 | 60 | 59 | 60 |
| 130 | 1 in 10,000 | – | 53 | 58 | 57 |

This holds where a ball could be judged: for radius 65 in **57%** of the space. For the Sun, 3 in 10,000 is 1.1 x 10^23 watts, six billion times what humanity uses.

**2. Do clearly warm stars stand together? No.** 393 of 132,221 stars are clearly too warm.

| Radius, light-years | Balls | Most crowded ball | Usual there | Shuffled skies as high |
|---|--:|---|--:|--:|
| 65 | 44,064 | 6 warm stars of 163 | 0.4 | 64 of 199 |
| 130 | 6,805 | 15 warm stars of 1,511 | 2.4 | 7 |

Both are the same crowd. Fifteen instead of 2.4 sounds like much, but among thousands of balls one is always the most crowded.

One region of radius 130 light-years would have been found with a chance of about **81%**, if three things hold: it lies 160 to 815 light-years away, one star in five is in use, and each of these gives back a thousandth of its light at 300 kelvin. We could judge 84% of that space, and there we found 60, 59 and 58 of 60 planted regions. (A second agent dropped 200 such regions anywhere in this space and found 183.) For radius 65, nearer than 490 light-years and three thousandths of the light, the chance is 65%.

**What it doesn't mean**

- **Few stars in use:** the first count is nearly blind if only one star in five is in use, the second misses many if it is fewer than about one in ten.
- **Other temperatures:** in the second count only 43 to 88 of 100 are found at 150 kelvin, none at 120.
- **Space not judged:** the region around the Sun, the surroundings of young groups and, in the second count, the band of the Milky Way.
- **Red dwarfs:** most are too faint at 12 microns. Nearer than 330 light-years only 7% of the known stars are in the second list.
- **Old, abandoned regions:** stars drift apart by 65 to 130 light-years in a million years.

## Discussion

**Tests missed or narrowly passed**

| Test | Outcome |
|---|---|
| First count, radius 65, 1 in 10,000: find 54 of 60 | **missed** nearest (45) and farthest (29): "can't tell" there |
| First count, radius 130, 1 in 20,000: find 54 of 60 | **missed** from 160 to 330 light-years (51) |
| First count: 87 groups of young, dusty stars come out warm | **narrow:** 5.1 errors, 5 asked |
| Second count: newborn stars come out as a crowd | **missed** in the first try: 17 warm stars, 9.8 usual, three times as many asked. Passed on a list of brighter stars, but that test could hardly fail |
| Second count: known groups are recognized as moving together | **missed:** 4 of 10, 7 asked. It would have mattered only if a ball had stood out |

**The second count is a second and last try.** The first missed its known answer, so its count was never run. Afterwards a fault came to light: a crowd of warm stars raised its own mark, and the planted regions hadn't shown it. It was repaired before the sky was opened. For grown-up stars only planted regions show that this count works.

**The same fault in the first count?** There, too, a real region raises its own mark, and the planted ones hadn't been tested that way. A second agent did so after the count, with programs written anew. They found 155 of 160 (radius 65, 3 in 10,000). So the fault does little harm, but "about 95 in 100" is safer than 239 of 240.

**Weakest point.** The warmest ball of radius 65 depends on where the grid of balls lies. On the second agent's five grids it reached 5.3 to 6.6 errors, and for the highest only 5 of 199 shuffled skies were as high. That ball lies 738 light-years away in the band of the Milky Way, where clouds and crowding disturb most. It stays below the mark.

**Earlier work.** Many have searched star by star, on Skydex [Ricardo Pinho](https://skydex.org/dyson-100pc-gaia-allwise-2026) and [Troy](https://skydex.org/wise-swarm-excess-limits-206k-nearby-stars). In none of the places asked on 31 December 2026 and 1 January 2027 did we find an average of heat by regions of stars, or a count of warm stars by place, as a sign of technology.

**What would settle it:** for the red dwarfs, a more sensitive picture of the whole sky at about 10 microns. With these three lists we are done.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
