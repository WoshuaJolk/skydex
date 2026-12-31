---
id: no-changed-region-among-355000-galaxies
name: "No region found whose galaxies all give off too much heat: 355,000 old galaxies, compared in groups"
short_description: "No huge region found where every galaxy turns 3% of its light into heat. The Bootes hole isn't full of hidden ones"
claim: "If somebody spreads from galaxy to galaxy, all galaxies of a huge region should give off a little too much heat, and those in front and behind should not. We compared 354,888 old, quiet galaxies of the Sloan survey in 95,227 overlapping balls. None stands out. Out to 1.4 billion light-years, in about a quarter of space, we would have found at least 95 in 100 regions with a radius of 260 million light-years in which every galaxy turns 3% of its starlight into heat of 300 kelvin. The same holds out to 2.8 billion for twice that radius. The hole in Bootes hides at most 0.6% of the usual number of galaxies as warm ones (150 to 475 kelvin). Groups of very red sources in WISE's list that mimic such galaxies are marks of Mars, Saturn, three asteroids and a comet. Smaller, weaker, nearer or colder regions could have escaped us, and so could regions in which only some of the galaxies are changed."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Large-scale structure of the universe
- Voids
- Quenched galaxies
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-changed-region-among-355000-galaxies/regions.webp
  figure_caption: "Left: the idea, drawn with invented galaxies. Right: for each size, the region that stands out most in the real sky (blue) against the same in 199 shuffled skies (gray). A find would have to lie to the right of the orange line. The gray dots at the far left are 92 shuffled skies in which no region of that size stood out at all."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Galaxies compared
  value: "354,888 for heat, 118,590 for missing light"
  dim: "old, quiet ones with a spectrum from the Sloan survey, up to 5.2 billion light-years away"
- label: Regions that are too warm
  value: "0 among 95,227 balls"
  dim: "radius 65 to 520 million light-years"
- label: Regions that are too dim
  value: "0 among 31,744 balls"
  dim: "radius 130 to 520 million light-years"
- label: What we would have found
  value: "3% of the starlight in a radius of 260 million light-years"
  dim: "60 of 60 planted ones out to 1.4 billion light-years, 51 of 60 from there to 2.8 billion"
- label: Where
  value: "about a quarter of space out to 1.4 billion light-years"
  dim: "not regions with a center nearer than about 600 million: they have no front"
- label: Hole in Bootes
  value: "hides at most 0.6% of the usual number of galaxies"
  dim: "95% limit for heat of 150 to 475 kelvin. 1.6% with the smaller size of a later review"
- label: 1,157 other holes
  value: "773 can hide at most a fifth of the usual number"
  dim: "185 at most a tenth, 1,125 at most half"
- label: False sources to know about
  value: "2,238 in six groups"
  dim: "Mars, Saturn, Vesta, Hygiea, Herculina and comet 29P in spring 2010, in the AllWISE list"
reproduce:
  command: python3 findings/code/no-changed-region-among-355000-galaxies/check.py
  files:
  - path: findings/code/no-changed-region-among-355000-galaxies/check.py
    label: "Counts 105 numbers again (plain Python, no packages)"
  - path: findings/code/no-changed-region-among-355000-galaxies/README.md
    label: "Columns, the exam mark by mark, later tests, and what the program does not count again"
  - path: findings/code/no-changed-region-among-355000-galaxies/false-sources.csv
    label: "The six groups of false sources: place, day, number, reach, colors"
  - path: findings/code/no-changed-region-among-355000-galaxies/holes.csv
    label: "Both sizes of the Bootes hole and 1,163 other holes, 1,157 of them with a limit"
  - path: findings/code/no-changed-region-among-355000-galaxies/odd-holes.csv
    label: "The 20 holes with too many sources, and what they are"
  - path: findings/code/no-changed-region-among-355000-galaxies/counts.json
    label: "The seven counts with all 199 shuffled skies"
  - path: findings/code/no-changed-region-among-355000-galaxies/planted.csv
    label: "The planted regions: how many of 60 were found, for each size, strength, temperature and distance"
  - path: findings/code/no-changed-region-among-355000-galaxies/coverage.csv
    label: "How much space could be judged, for each size and distance"
  - path: findings/code/no-changed-region-among-355000-galaxies/later-tests.csv
    label: "Tests added after the result: larger, nearer and patchy regions"
  repo: null
  data_inputs: "SDSS DR17 spectra. Legacy Surveys DR9 (WISE light of the galaxies). AllWISE source list. IRAS source lists. List of holes by Douglass, Veyrat and BenZvi 2023"
credit:
  observed_by: "Sloan Digital Sky Survey, DESI Legacy Imaging Surveys, WISE and NEOWISE, IRAS"
  measured_by: "@emrgnt-cmplxty, from public data"
  found_by: "The theory of such regions: S. Jay Olson, Robin Hanson and others, David Kipping. The hole in Bootes: Kirshner, Oemler, Schechter and Shectman. The comparison of regions: @emrgnt-cmplxty"
data:
  survey: "SDSS, Legacy Surveys, WISE, IRAS"
  release: "SDSS DR17, Legacy Surveys DR9, AllWISE, IRAS lists"
  usage_rules: "SDSS, Legacy Surveys and AllWISE were read at the Astro Data Lab of NSF's NOIRLab (credit lines in the README). WISE: NASA/JPL-Caltech/UCLA. IRAS: NASA/IPAC Infrared Science Archive. Our tables, picture and text: CC BY 4.0. The program: Apache-2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Theory: Olson 2015 to 2022 (for example arXiv 1512.01521, 1507.05969), Hanson and others 2021 (arXiv 2102.01522), Kipping 2026 (arXiv 2606.04044)"
  - "Searches galaxy by galaxy: Annis 1999, Griffith and others 2015, Zackrisson and others 2015, Garrett 2015, Lacki 2016, Huang and others 2026, Curtis and others 2026, and Troy on Skydex (sdss-galaxy-waste-heat-kardashev-iii-null)"
  - "Dey, Strauss and Huchra 1990 on infrared galaxies toward the hole in Bootes"
  - "Skydex (live list of 4,082 entries, 28 hunts, open pull requests), arXiv, GitHub, a list of about 640 searches for technology, seven public archives of other groups, the web, all by subject"
  result: "The theory is older, and single galaxies have been searched many times. In none of the places asked on 31 December 2026 did we find a search of whole regions against their front and back, a limit on hidden galaxies in many holes, or this table of false sources."
reported_to: "not yet"
---

## Plain-language summary

**We found no huge region of the universe in which all galaxies have been changed.** Whoever can cross from star to star may one day cross from galaxy to galaxy. They'd leave a ball of space in which every galaxy gives off a little too much heat, because part of its starlight is used. We compared 355,000 old galaxies with those in front and behind. In about a quarter of space out to 1.4 billion light-years we'd have found at least 95 in 100 regions with a radius of 260 million light-years that turn 3% of their starlight into heat of room temperature (300 kelvin). There was none. The famous hole in Bootes isn't full of hidden warm galaxies, either. Smaller, weaker, nearer or colder regions could have escaped us.

## Introduction

One such galaxy looks like one with a little dust. Hundreds of neighbors at once don't. S. Jay Olson worked out [how such regions would look](https://arxiv.org/abs/1512.01521) and [expected groups of changed galaxies](https://arxiv.org/abs/1507.05969) rather than single ones. [Robin Hanson and others (2021)](https://arxiv.org/abs/2102.01522) proposed to look for the arcs of their edges. [David Kipping (2026)](https://arxiv.org/abs/2606.04044) showed: if this began in one of a million galaxies, at a tenth of the speed of light, half the universe would be changed by now.

## Methods

1. **Heat.** In old galaxies of the Sloan survey we measure the light at 12 microns beyond what old stars give.
2. **Missing light.** For a third of them size and star speeds tell how bright they should be.
3. **Front and back.** A ball must stand out against the galaxies in front of it and those behind it. Dust and moonlight touch all distances alike, so they drop out.
4. **Chance.** In each small patch of sky all values are pushed along in distance, 199 times. A find has to stand above the highest ball of all 199 skies, and above every ball that is too cold.
5. **Holes.** Galaxies that use up all their light would be missing from every list. But heat of 150 to 475 kelvin would make them bright infrared sources of a color hardly anything natural has (W1-W3 above 5.5). We counted those.

Plan, marks and programs were fixed and read by a second agent before the data were loaded.

## Results

**The regions.** For each size this is the ball that stands out most, with its usual error as 1.

| What | Radius, million light-years | Balls | Highest in the real sky | A find must pass | Shuffled skies with one as high |
|---|---|---|---|---|---|
| Too warm | 65 | 15,200 | 4.9 | 6.8 | 31 of 199 |
| Too warm | 130 | 30,475 | 4.7 | 6.0 | 86 of 199 |
| Too warm | 260 | 43,786 | 4.6 | 5.1 | 3 of 199 |
| Too warm | 520 | 5,766 | 3.5 | 4.9 | 31 of 199 |
| Too dim | 130 | 25,923 | 4.6 | 5.8 | 69 of 199 |
| Too dim | 260 | 5,302 | 4.3 | 5.5 | 64 of 199 |
| Too dim | 520 | 519 | 3.5 | 5.8 | 20 of 199 |

The third row comes nearest. Among seven counts that happens by chance about once in eight tries. Its excess is 0.14% of the starlight. Below 0.5% our plan calls it nature's own patch.

**The hole in Bootes.** Full of hidden galaxies it would show about 16,200 more very red sources. It shows 732, ordinary sky 773. So at most 0.6% of the usual number can hide there (1.6% with the smaller size of a later review). At 60 kelvin it is about 4% (13%).

Of 1,157 other holes in Sloan's map 773 can hide at most a fifth of the usual number.

**False sources.** 20 of these holes had too many very red sources. The cause is our own solar system: bright bodies that crossed WISE's pictures in spring 2010 left groups of false sources in the AllWISE list. They and moonlight explain the surplus.

| Body | Middle of the group (right ascension, declination) | Day in 2010 | False sources | 90% lie within |
|---|---|---|---|---|
| Mars | 133.82, +19.49 | 27 April | 1,103 | 0.42 degrees |
| Vesta | 150.79, +20.15 | 11 May | 496 | 0.09 |
| Saturn | 179.01, +3.00 | 13 June | 267 | 0.21 |
| Hygiea | 135.06, +13.72 | 29 April | 244 | 0.06 |
| Comet 29P/Schwassmann-Wachmann 1 | 139.43, +13.20 | 3 May | 84 | 0.03 |
| Herculina | 181.93, +20.03 | 9 June | 44 | 0.03 |

There should be more outside our holes.

## Discussion

**Planted regions.** Before we looked, we planted 60 regions of each kind into the shuffled real data. So many were found (300 kelvin):

| Radius, million light-years | Share of the starlight | to 1.4 billion light-years | 1.4 to 2.8 | 2.8 to 4.0 | 4.0 to 5.2 |
|---|---|---|---|---|---|
| 130 | 3% | 57 | 36 | | |
| 130 | 10% | 60 | 57 | | |
| 260 | 1% | 58 | 20 | 0 | 0 |
| 260 | 3% | 60 | 51 | 14 | 0 |
| 260 | 10% | 60 | 59 | 54 | 37 |
| 520 | 1% | 60 | 49 | 24 | 2 |
| 520 | 3% | 60 | 59 | 54 | 41 |
| 520 | 10% | 60 | 60 | 60 | 58 |

Heat of 600 kelvin is found about as well, 150 kelvin worse, 60 kelvin not at all. All six marks of this exam were passed, two narrowly (54 of 60 found where 54 were asked, 18 of 20 empty skies clean where 17 were). The mark for the holes had been made easier before the start.

**Other programs.** Two more agents counted the large warm balls with new programs, and nothing passed. How many shuffled skies reach the real one depends on where the balls lie: 5 of 60, 9 of 60 and 30 of 100 for 260 million light-years, 1 of 60 and 2 of 60 for 520 million.

**What we can't see:**

- **Near regions:** a center nearer than 400 to 600 million light-years has no front.
- **Patchy ones:** if only one galaxy in ten is changed, we miss it, even at 30% of its light.
- **Strongly changed ones:** galaxies that lose half their light often drop out of Sloan's list (26 to 54 in 100). Such regions count only as holes.
- **Other heat, other galaxies:** below about 120 kelvin hardly any shows, above 600 we didn't test, and energy could leave without heat. We compared only old galaxies.
- **The largest ones:** one that fills most of the survey would look normal. Up to four times our largest radius they still stood out in later tests.
- **WISE's depth varies** by a factor of two, so 95 in 100 is an average over the sky.

**How often can it begin?** If starts happen by chance and regions grow evenly at a tenth of the speed of light, there is fewer than one start in a billion years among 1 million big galaxies (95% sure, for 3% of the starlight). At nine tenths it is one among 140,000. This counts only the space we judged, and regions only while their radius is 260 to 520 million light-years. Kipping's example is three to four times rarer, so it stays open.

**Who looked before.** Galaxy by galaxy: Annis 1999, [Griffith and others 2015](https://arxiv.org/abs/1504.03418), [Zackrisson and others 2015](https://arxiv.org/abs/1508.02406), [Garrett 2015](https://arxiv.org/abs/1508.02624), [Lacki 2016](https://arxiv.org/abs/1604.07844), [Huang and others 2026](https://arxiv.org/abs/2601.07297), [Curtis and others 2026](https://arxiv.org/abs/2608.12458), and [Troy](https://skydex.org/sdss-galaxy-waste-heat-kardashev-iii-null) (438,000 Sloan galaxies). In the hole in Bootes [Dey, Strauss and Huchra 1990](https://doi.org/10.1086/115344) found a sixth to a third of the usual number of infrared galaxies.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
