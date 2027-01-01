---
id: no-large-region-without-supernovae
name: "No large region of space found in which stars don't explode: 4,863 supernovae against the galaxies around them"
short_description: "No ball of space 130 or 200 million light-years in radius lacks its supernovae, in up to a third of the sky"
claim: "A very old civilization might keep its stars from exploding. From afar we'd see normal galaxies without supernovae. We compared 4,863 supernovae of one survey with the starlight of the galaxies around them, in 2,246 overlapping balls of space where at least 30 supernovae were due. None lacks them: the lowest share seen is 60% of what was due (52% between the points of our grid), and a ball without any explosion would show less than 20%. With a radius of 130 million light-years this holds for centers 150 to 550 million light-years away, for all supernovae and for massive stars alone. With 200 million it holds from 590 million to 1.1 billion, for all supernovae only. It covers 35% of the sky (17% in the farther part). Smaller regions, and regions in which a quarter of the explosions go on, could have escaped. Toward Ophiuchus we can't tell for massive stars alone."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Supernovae
- Large-scale structure of the universe
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2027-01-01'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-large-region-without-supernovae/supernovae.webp
  figure_caption: "Each blue dot is one ball of space in the real sky: how many supernovae its galaxies let expect, and how many were seen. Shown are all balls with at least 15 due. They overlap. The orange dots are balls emptied in invented skies, 200 in each chart."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Supernovae compared
  value: "4,863"
  dim: "Bright Transient Survey of the Zwicky Transient Facility, list of 27 December 2026"
- label: Balls that lack supernovae
  value: "0 among 2,246"
  dim: "three counts, with at least 30 supernovae due in each ball"
- label: Lowest share seen
  value: "60% of what was due"
  dim: "65% in the farther part. Emptied balls show less than 20%"
- label: Nearer part
  value: "radius 130 million light-years, centers 150 to 550 million light-years away"
  dim: "35% of the sky. All supernovae, and massive stars alone"
- label: Farther part
  value: "radius 200 million light-years, centers 590 to 1,110 million light-years away"
  dim: "17% of the sky. 86 in 100 of the supernovae there are exploding white dwarfs"
- label: What we would have found
  value: "173 to 192 of 200 emptied balls"
  dim: "24 to 99 of 200 if a quarter of the explosions go on"
- label: Open place
  value: "Ophiuchus, for massive stars alone"
  dim: "the survey sees little there at any distance"
reproduce:
  command: python3 findings/code/no-large-region-without-supernovae/check.py
  files:
  - path: findings/code/no-large-region-without-supernovae/check.py
    label: "Counts 105 numbers again (plain Python, no packages)"
  - path: findings/code/no-large-region-without-supernovae/README.md
    label: "Columns, the changes before the count, later tests, and what the program does not count again"
  - path: findings/code/no-large-region-without-supernovae/balls-near-all.csv
    label: "Nearer part, all supernovae: every ball with what was due and seen"
  - path: findings/code/no-large-region-without-supernovae/balls-near-cc.csv
    label: "Nearer part, massive stars only"
  - path: findings/code/no-large-region-without-supernovae/balls-far-all.csv
    label: "Farther part, all supernovae"
  - path: findings/code/no-large-region-without-supernovae/planted.csv
    label: "Emptied balls: how many were found, for each distance, share of explosions left, and size"
  - path: findings/code/no-large-region-without-supernovae/emptied-near-all.csv
    label: "200 emptied balls in invented skies, nearer part"
  - path: findings/code/no-large-region-without-supernovae/emptied-near-cc.csv
    label: "The same for massive stars only"
  - path: findings/code/no-large-region-without-supernovae/emptied-far-all.csv
    label: "The same for the farther part"
  - path: findings/code/no-large-region-without-supernovae/supernovae.csv
    label: "The supernovae: name, place, type, redshift, and the distance we used"
  repo: null
  data_inputs: "Zwicky Transient Facility, Bright Transient Survey (27 December 2026). 2MASS extended sources. HECATE list of galaxies. SDSS DR17"
credit:
  observed_by: "Zwicky Transient Facility, 2MASS, Sloan Digital Sky Survey"
  measured_by: "@emrgnt-cmplxty, from public data"
  found_by: "The idea that a civilization might stop supernovae: Milan Ćirković and Branislav Vukotić. The search galaxy by galaxy: Charles C. Norton (seti-tools). The count by regions: @emrgnt-cmplxty"
data:
  survey: "ZTF Bright Transient Survey, 2MASS, HECATE, SDSS"
  release: "BTS list of 27 December 2026; 2MASS XSC; HECATE 2021; SDSS DR17"
  usage_rules: "ZTF Bright Transient Survey: Fremling and others 2020, Perley and others 2020. 2MASS: University of Massachusetts, IPAC/Caltech, NASA, NSF. HECATE: Kovlakas and others 2021. SDSS: credit line in the README. Our tables, picture and text: CC BY 4.0. The program: Apache-2.0."
known_check:
  date: '2027-01-01'
  sources:
  - "Ćirković and Vukotić 2016 (arXiv 1611.06096), Criswell 1985, Scoggins and Kipping 2022 (arXiv 2210.02338), Norton's seti-tools (entry 'Galaxies that suppress supernovae'), and Troy on Skydex (star-lifting-sibling-limits)"
  - "Supernovae against galaxies: Mannucci and others 2008, Tsaprazi and others 2021, Aubert and others 2025, Wang and others 2025, Lordet and others 2026. Fewer explosions on thin walls as new physics: Yin and others 2026"
  - "Skydex (live list of 4,154 entries, 28 hunts, open pull requests), arXiv, the web, seven public archives of other groups, a list of about 640 searches for technology"
  result: "The idea is Ćirković and Vukotić's, Norton has searched single galaxies for it, and others have compared supernovae with galaxies. In none of the places asked on 31 December 2026 and 1 January 2027 did we find a count by regions."
reported_to: "not yet"
---

## Plain-language summary

**We found no large region of space in which stars don't explode.** A supernova, an exploding star, can destroy the ozone layer of a planet near it. A very old civilization might prevent that. Then we'd see a region of normal galaxies without supernovae. We compared 4,863 supernovae with the starlight of the galaxies around them, in balls of space 130 and 200 million light-years in radius. Wherever at least 30 were due, about half or more were seen. That holds for up to a third of the sky. Smaller regions could have escaped us.

## Introduction

Milan Ćirković and Branislav Vukotić named [three ways to protect a planet from supernovae](https://arxiv.org/abs/1611.06096). The hardest is to stop the explosion at the star, for example by taking mass off it in time. Massive stars live only some millions of years, so the lack would show soon. Unlike our search for [warm regions](https://skydex.org/no-changed-region-among-355000-galaxies), this needs no guess how energy is used.

Taking mass off helps with massive stars. But about half of the supernovae in the nearer part, and 86 in 100 in the farther part, are exploding white dwarfs (type Ia). So we counted all supernovae, and massive stars alone.

## Methods

1. **Supernovae:** one telescope, one survey of the northern sky, all with a type and a redshift, which gives the distance.
2. **Supernovae due:** four fifths by the galaxies' starlight in the ball, one fifth by its plain volume. A smooth curve over distance and a smooth map over the sky, both fitted to the supernovae themselves, take up what dust, weather and moonlight hide.
3. **Mark:** a ball has to be emptier than the emptiest ball in 199 of 200 invented skies. These hold chance, nature's ups and downs and the errors of distance.
4. The southern side of the Milky Way served for practice. Plan, marks and program were fixed and read by a second agent before the northern side was opened. Each count was done once.

Two things changed before that. Our first method found only 2 to 8 in 10 emptied balls and was replaced. An early draft asked for 80 in 100, the plan for 60. The result passes both.

## Results

| Count | Centers, million light-years away | Balls | Supernovae due in a middle one | Lowest share seen |
|---|---|---|---|---|
| All supernovae, radius 130 | 150 to 260 | 106 | 102 | 68% |
| | 260 to 390 | 234 | 93 | 66% |
| | 390 to 550 | 472 | 62 | 60% |
| Massive stars only, radius 130 | 150 to 260 | 91 | 76 | 81% |
| | 260 to 390 | 197 | 63 | 72% |
| | 390 to 550 | 218 | 44 | 62% |
| All supernovae, radius 200 | 590 to 750 | 210 | 85 | 71% |
| | 750 to 950 | 356 | 65 | 65% |
| | 950 to 1,110 | 362 | 48 | 71% |

No ball passes the mark. Our score says how unlikely so few are; each step of 2.3 means ten times less likely. The marks were 10.2, 10.0 and 8.4, and the emptiest balls reach 3.7, 3.9 and 3.8. At random places between our grid points, two of 3,497 nearer balls lie below 60%, the lowest at 52%. In both parts supernovae follow the galaxies.

## Discussion

**Emptied balls.** In 200 invented skies for each of the nine rows we took all supernovae out of one ball and counted anew. Such a hole lowers its own number due by 14 to 28%. Still we found 173 to 192. With a tenth of the explosions left it was 112 to 180, with a quarter 24 to 99, with half at most 10.

**Other sizes,** tried after the result (found of 60, in the farther part of 30):

| Radius of the emptied region, million light-years | Nearer part, all | Nearer part, massive stars only | Farther part, all |
|---|---|---|---|
| 80 | 1 | 0 | |
| 100 | 6 | 5 | 0 |
| 110 | 29 | 18 | |
| 130 | 57 | 53 | 1 |
| 160 | 60 | 60 | 14 |
| 200 to 330 | 60 | 51 to 60 | 30 |
| 420 | 53 | 19 | 30 |
| 520 | 37 | 8 | 30 |

**How much space.** One such region at a random place on our side of the survey would have shown in 74 to 90 of 100 cases in the nearer part and in 42 to 59 in the farther one. If only massive stars don't explode, it's 34 to 85 in the nearer part, and we can't tell farther out.

**What we can't see:** regions smaller than about 130 million light-years in radius, or with a center nearer than 150 million. Space without galaxies, where nothing is due. The sky behind the Milky Way and in the far south.

**One open place.** Toward Ophiuchus, close to the Milky Way's dust, the answer leans on our map. Without it, two other agents got 20 supernovae where 52 were due, and 19 where 51 were. For massive stars it was 5 of 34 and 4 of 25, nearly as few as in an emptied ball. But the survey sees little there at any distance. Within 12 degrees its list has 14 supernovae 330 to 550 million light-years away, around this place, and 25 behind it, out to 1.2 billion. Circles elsewhere, just as far south, usually have 37 and 82. So we blame the view, not a gap. For massive stars alone it stays open: there our count finds only 2 to 17 of 100 emptied balls.

**Who looked before.** Charles Norton's [seti-tools](https://github.com/CharlesCNorton/seti-tools) asked this of 1,770 single galaxies near us: two lack supernovae, both full of dust. [Troy](https://skydex.org/star-lifting-sibling-limits) looked for near stars that lose mass this way and found none. Supernovae follow the galaxies ([Tsaprazi and others 2021](https://arxiv.org/abs/2109.02651)). Galaxies in empty regions have more explosions of massive stars ([Wang and others 2025](https://arxiv.org/abs/2511.15401)), those in clusters more of type Ia ([Mannucci and others 2008](https://arxiv.org/abs/0710.1094), [Lordet and others 2026](https://arxiv.org/abs/2604.12714)). [Yin and others 2026](https://arxiv.org/abs/2611.41433) looked for fewer explosions on thin moving walls, as new physics: nothing significant.

**Next step.** The Rubin Observatory should find many times more supernovae, perhaps enough for regions of half the radius.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
