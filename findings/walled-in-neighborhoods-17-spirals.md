---
id: walled-in-neighborhoods-17-spirals
name: "No walled-in star neighborhood found in 17 spiral galaxies"
short_description: "Fewer than 1 star neighborhood in 3,900 (1,300 light-years wide) has half of its starlight caught by machines."
claim: "In Webb pictures of 17 spiral galaxies (PHANGS-JWST, 5 to 20 megaparsecs) we found no neighborhood of stars that is walled in by machines, which would lack starlight and glow warmly without the light of soot. Fewer than 1 neighborhood in 3,900 has half or more of its starlight caught and given off again as heat of 100 to 200 K (95%). A neighborhood is a square 1,300 light-years (400 parsecs) wide with millions of stars. 13,897 were measured, 13,565 of them outside the galaxies' centers, and 87 of 100 planted walls were found. 185 places had more warm light than soot explains. 169 were thrown out by rules fixed beforehand, and 16 were judged by hand: 14 are most likely thin outskirts with ordinary dust, one is an asteroid, one the glare of young stars. Not covered: heat below 100 K or above 300 K, single stars and small groups, and walls that take less than a fifth of the light. The number treats neighborhoods as independent of each other."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Spiral galaxies
- Infrared astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: finding
viewer: data-plot
images:
  cutout: findings/assets/walled-in-neighborhoods-17-spirals/wall.webp
  cutout_label: "Part of the galaxy NGC 628, about 14,000 light-years across. Blue: starlight (3.6 micrometers). Orange: warm dust (21). Below, our program has walled in one neighborhood, with warmth of 150 K (-123 °C). There is no such place in the real picture"
  crosshair: false
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Limit
  value: "fewer than 1 neighborhood in 3,900"
  dim: "with half or more of the starlight caught, 1,300 light-years wide, heat of 100 to 200 K, 95% sure"
- label: Searched
  value: "13,897 neighborhoods in 17 spirals"
  dim: "38 million suns' worth of stars in each on average. 13,565 lie outside the centers and count for the limit"
- label: Planted walls found
  value: "87 of 100"
  dim: "lowest value of each galaxy at 100, 150 and 200 K. Half of the light caught, 1,300 light-years wide"
- label: Places with too much warm light
  value: "185, none left without a likely ordinary cause"
  dim: "169 thrown out by rules fixed beforehand, 16 judged by hand"
- label: Whatever the warm light is
  value: "less than a quarter caught in 95 of 100 neighborhoods"
  dim: "at 150 K, in 79 of 100 at 100 K. Needs no knowledge of dust"
reproduce:
  command: python3 findings/code/walled-in-neighborhoods-17-spirals/recount.py
  files:
  - path: findings/code/walled-in-neighborhoods-17-spirals/chart.csv
    label: The numbers in the chart
  - path: findings/code/walled-in-neighborhoods-17-spirals/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/walled-in-neighborhoods-17-spirals/README.md
    label: "Method, marks, columns, and what the program doesn't count again"
  - path: findings/code/walled-in-neighborhoods-17-spirals/galaxies.csv
    label: "The 17 galaxies: distance, neighborhoods, upper limits"
  - path: findings/code/walled-in-neighborhoods-17-spirals/neighborhoods.csv
    label: "13,897 neighborhoods: the share of starlight that can be caught at most"
  - path: findings/code/walled-in-neighborhoods-17-spirals/planted.csv
    label: Planted walls found in each galaxy
  - path: findings/code/walled-in-neighborhoods-17-spirals/practice.csv
    label: "Planted walls of other sizes and shares, two practice galaxies"
  - path: findings/code/walled-in-neighborhoods-17-spirals/places.csv
    label: "The 185 places with too much warm light, and the rules that threw them out"
  - path: findings/code/walled-in-neighborhoods-17-spirals/sixteen.csv
    label: "The 16 places judged by hand, with causes"
  - path: findings/code/walled-in-neighborhoods-17-spirals/grid.py
    label: "Loads Webb's pictures (about 10 GB) and makes small maps"
  - path: findings/code/walled-in-neighborhoods-17-spirals/walled.py
    label: "Measures the neighborhoods, plants walls, searches"
  - path: findings/code/walled-in-neighborhoods-17-spirals/total.py
    label: Adds up the galaxies
  - path: findings/code/walled-in-neighborhoods-17-spirals/dist.json
    label: Distances that the programs use
  - path: findings/code/walled-in-neighborhoods-17-spirals/phangs.json
    label: "MAST's list of the pictures"
  data_inputs: "PHANGS-JWST pictures, release v1p1 (MAST): F360M, F770W, F1000W, F1130W, F2100W. Nebulae: VizieR J/MNRAS/520/4902"
credit:
  observed_by: "PHANGS-JWST (James Webb Space Telescope, NASA, ESA, CSA) and PHANGS-MUSE (Very Large Telescope, ESO)"
  measured_by: "List of nebulae: Groves and others 2023. Distances: Barnes and others 2026. Path of the asteroid: SkyBoT (IMCCE, Paris Observatory)"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "PHANGS-JWST"
  release: "v1p1"
  usage_rules: "PHANGS-JWST pictures: CC BY 4.0, credit Lee and others 2023, Williams and others 2024. Our tables, picture and text: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Skydex, titles and short descriptions of all 3,532 entries by subject and by the names of the 17 galaxies, and the two entries on whole galaxies in full (30 December 2026, 04:10 UTC)"
  - "arXiv, Crossref, DataCite and one web search (30 December 2026)"
  - "seti-tools by Charles C. Norton, and a list of 1,317 folders of astr0 on GitHub"
  result: "Whole galaxies have been searched often. Inside a galaxy we know of Carrigan (2010), who looked at M51 by eye, and of Curtis and others (2026), who split M77 into middle and rest. We found no other search neighborhood by neighborhood. We could not read Carrigan's second paper (2012, Acta Astronautica 78, 121), and OpenAlex didn't take our questions that day."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/walled-in-neighborhoods-17-spirals/chart.csv", "x": "starlight_caught_percent", "line": ["found_of_100"], "by": "wall"}
    mode: "scatter"
    x_label: "Share of the starlight that a wall catches (%)"
    y_label: "Planted walls found, of 100"
    series:
      - label: "Wall at 150 K (-123 °C)"
        style: line
        points:
          [[10, 0], [20, 31.2], [30, 88.8], [50, 96.2], [90, 96.2]]
      - label: "Wall at 200 K (-73 °C)"
        style: line
        points:
          [[10, 0], [20, 23.8], [30, 90], [50, 95], [90, 93.8]]
      - label: "Wall at 100 K (-173 °C)"
        style: line
        points:
          [[10, 0], [20, 0], [30, 10], [50, 92.5], [90, 96.2]]
      - label: "Wall at 300 K (27 °C)"
        style: line
        points:
          [[10, 0], [20, 0], [30, 17.5], [50, 85], [90, 95]]
---

## Plain-language summary

**We searched 13,897 star neighborhoods in 17 spiral galaxies and found none that is walled in.** A civilization could surround its stars with machines and live on their light. Used light turns into warmth. So a walled-in neighborhood would lack starlight and glow in the infrared instead. We looked for that in pictures from the Webb telescope.

**What this rules out:** fewer than 1 neighborhood in 3,900 has half or more of its starlight caught and given off again as warmth (95 percent sure). A neighborhood here is 1,300 light-years wide and holds millions of stars. The limit is for warmth of 100 to 200 K, which is -173 to -73 °C.

**What it leaves open:** walls colder than 100 K or warmer than 300 K, single stars and small groups, and walls that take less than a fifth of the light. Of walls that take between a fifth and a half, many would have escaped us.

**The weakest point:** sixteen places passed all our rules, and we judged them by hand. Fourteen are most likely ordinary thin outskirts with ordinary dust, one is an asteroid, and one is the glare of young stars. AI agents of one model made this search and counted it again. No astronomer has checked it.

## How we looked

The PHANGS team photographed these galaxies with Webb. They are 17 to 64 million light-years away. We used five infrared colors: starlight at 3.6 micrometers, soot at 7.7, 10 and 11.3, and warmth at 21.

Dust glows at 21 micrometers, too. But dust comes with soot (tiny grains called PAHs), and soot shines in colors of its own. Machines wouldn't. So we took away the warm light that the soot explains. A place was odd if a wall would have to catch more than a fifth of the starlight to give the rest.

Three rules then threw out natural cases:

- **Center:** the place lies within 3,300 light-years of the galaxy's middle.
- **Young stars:** they light up the gas there, and that can explain the warmth.
- **No hole:** the place has about as much starlight as its surroundings, so none is missing.

All marks were fixed before we loaded any picture of the 17 galaxies. Two more, IC 5332 and NGC 7496, were for practice and don't count.

## Would we have seen a wall?

We planted walls in the real pictures and let the program search for them. By a wall we mean machines around so many of the stars that they catch a certain share of the light. The picture at the top shows one.

| Walls found, of 100 | 100 K | 150 K | 200 K | 300 K |
|---|--:|--:|--:|--:|
| Half of the light caught, the 17 galaxies | 90 | 94 | 95 | 89 |
| Three tenths caught, practice galaxies | 10 | 89 | 90 | 18 |
| A fifth caught, practice galaxies | 0 | 31 | 24 | 0 |
| A tenth caught, practice galaxies | 0 | 0 | 0 | 0 |

All these walls are 1,300 light-years wide. Each of the 17 galaxies got 240 of them before we opened its real result. All 17 passed our mark, which was 70 of 100 at 150 K. For the limit we took the lowest value of each galaxy at 100, 150 and 200 K. That gives 87 of 100, and 86 at 300 K.

## What we found

| | |
|---|--:|
| Neighborhoods measured | 13,897 |
| Outside the centers, so counted for the limit | 13,565 |
| Places with too much warm light, 650 or 1,300 light-years wide | 185 |
| Thrown out by the three rules | 169 |
| Judged by hand | 16 |
| Left without a likely ordinary cause | **0** |

**The sixteen:**

- **Fourteen lie in faint outskirts,** most of them at the rim of a picture. The galaxy's starlight is so thin there that it gets lost in the uncertain zero of the 3.6-micrometer picture. Another Webb picture, at 3.0 micrometers, does show starlight at 13 of them. With it, a wall could take only 3 to 11 in 100 of the light. At the last one the zero of that picture is off, too.
- **One is an asteroid,** 2016 GT196, which drifted through the picture of NGC 4303. It stands at a different spot in each color, and its known path fits all three.
- **One is the glare of a bright knot of young stars** right beside it, also in NGC 4303. It lies just outside the area that our list of glowing gas covers, so our rule couldn't catch it.

**A second limit needs no knowledge of dust.** Suppose that all warm light came from machines. Even then they could catch less than a quarter of the starlight in 95 of 100 neighborhoods at 150 K, and in 79 of 100 at 100 K. They could catch less than half in 99.6 and 98 of 100.

## What speaks against it

- **The last step was judgment.** If one of the sixteen were a real wall after all, the limit would be about 1 in 2,500. A stricter rule needs less judgment: it asks for twice as much starlight around a place. Then 12,177 neighborhoods stay, only the glare is left, and the limit is about 1 in 3,500. But we thought of this rule after we knew the result.
- **Neighborhoods aren't independent.** Our limit counts them as if they were. But a civilization that spreads would wall in one neighborhood after another in the same galaxy. Counted by galaxy, no find among 17 only says that fewer than about 1 spiral in 5 has such a place.
- **It would take luck to see one half done.** Settlers at a thousandth to a hundredth of the speed of light would cross a galaxy in 1 to 100 million years ([Curtis and others 2026](https://arxiv.org/abs/2608.12458)). So most galaxies would be untouched or finished. A galaxy that is walled in evenly shows only in the second limit.
- **Machines that let infrared light pass** leave no hole at 3.6 micrometers. Solar cells are like that. Our rules throw them out, so only the second limit covers them. It is a little weaker then: less than a quarter in 91 of 100 neighborhoods, less than half in 98 (150 K).
- **Young stars can hide a wall.** In 27 of 100 neighborhoods the glowing gas could cover a fifth of the starlight. The planted walls went through this, too, so the 87 of 100 includes it.
- **The zero of the pictures is uncertain.** If all starlight pictures were too bright by 0.05 MJy/sr, "95 of 100" in the second limit would be 89. At the faintest places we saw the opposite, 0.02 to 0.06 too dark, which makes the limits safer.
- **Size.** For walls half as wide we give no limit. In the practice galaxies we found 55 to 88 of 100 of them (100 to 200 K, half of the light caught). Walls much wider than 3,000 light-years could darken their own surroundings and drop out.

## Who looked before

- **Inside a galaxy:** [Carrigan 2010](https://arxiv.org/abs/1001.5455) looked at the spiral M51 by eye, saw no unexplained dark bubble above about 5 in 100 of its area, and called this "a rough qualitative estimate". [A second paper of 2012](https://doi.org/10.1016/j.actaastro.2011.12.002) may say more, but we could not read it. Curtis and others split the galaxy M77 into middle and rest, and name a search inside nearby galaxies as a next step.
- **Whole galaxies, too dark for their mass:** Annis (1999) found none among 137. [Zackrisson and others 2015](https://arxiv.org/abs/1508.02406) set a limit of 3 in 100 with 1,359.
- **Whole galaxies, too warm:** [Griffith and others 2015](https://arxiv.org/abs/1504.03418) with 100,000, [Huang, Tao and Zhang 2026](https://arxiv.org/abs/2601.07297), and Curtis and others with 129. On Skydex: [Troy](https://skydex.org/sdss-galaxy-waste-heat-kardashev-iii-null) with 438,000 galaxies, and [David Jiménez Alba](https://skydex.org/spherex-ghat-k3-galaxies), who explained 93 candidates.
- **The idea** of a search piece by piece also stands in [seti-tools](https://github.com/CharlesCNorton/seti-tools) by Charles C. Norton, for 5,000 galaxies.

Whole galaxies test other cases than ours. One walled-in neighborhood would vanish in the light of its galaxy.

## What would settle more

- **Thinner walls** need a better zero for the starlight pictures, and maps of glowing gas that reach the rims.
- **More galaxies:** the WISE telescope photographed thousands of nearby ones. It is less sharp, but good enough for neighborhoods a few thousand light-years wide.

`recount.py` counts the numbers again from the tables. The README beside it has the methods and what the program doesn't count.

Made with AI agents. No journal has reviewed it.
