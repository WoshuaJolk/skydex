---
id: ordinary-novae-cloud-weight-vlass
name: "What an ordinary nova throws off: a few Earths of gas, at most about 13 for the middle one of 93, from radio light and from silence"
short_description: "Weighing 93 novae together, 86 of them silent in radio waves. Clouds above 100 Earths are rare."
claim: "The gas clouds of 93 ordinary novae since 2008, weighed together from 173 radio measurements at 3 GHz (VLASS), have a middle weight of at most about 13 Earths. The best value is 5 Earths (1.6 hundred-thousandths of the Sun's mass, 90% range 2 to 13) if the weights spread by up to a factor of 4, and 2 Earths (at most 7) if they may spread by up to a factor of 10, which fits better. At most about 8 in 100 clouds weigh more than 100 Earths. In 86 of the 93 novae nothing was seen, and that is part of the measurement. The lower side depends on the assumed curve. All weights hold for smooth gas at 15,000 degrees; clumpy gas makes them about three times smaller. The 17 novae that could be weighed one by one come out 2.9 times heavier (1.1 to 8.3), but 5 of 12 ways to count do not show that difference."
claim_type: archival survey
kind: nova-ejecta-mass
uat:
- Classical novae
- Ejecta
- Radio continuum emission
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/ordinary-novae-cloud-weight-vlass/clouds.webp
  figure_caption: "Blue: how the clouds of the 93 novae spread, with the 90% range of the fit. Dashed: a wider curve, which fits better. Orange: 17 novae weighed one by one. Open circle: V612 Scuti, if it is 26,000 light-years away."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Middle of 93 ordinary novae
  value: "5 Earths of gas (2 to 13)"
  dim: "1.6 hundred-thousandths of the Sun's mass. Curve as planned: spread up to a factor 4"
- label: The same with a wider curve
  value: "2 Earths, at most 7"
  dim: "spread up to a factor 10. It fits about ten times better"
- label: Clouds above 100 Earths
  value: "at most about 8 in 100"
  dim: "best values 1.5 and 3 in 100"
- label: 17 novae weighed one by one
  value: "14 Earths in the middle (11 to 25)"
  dim: "2.9 times heavier (1.1 to 8.3). Not shown in 5 of 12 ways to count"
- label: It rests on
  value: "173 values, 7 novae with a source, 86 without"
  dim: "VLASS, 3 GHz, half a year to 8 years after the eruption"
- label: Takes for granted
  value: "smooth hydrogen at 15,000 degrees, one bell curve for all"
  dim: "gas in clumps: about three times less"
- label: Tests with a known answer
  value: "3 passed, one of them only at the second attempt"
reproduce:
  command: python3 findings/code/ordinary-novae-cloud-weight-vlass/recount.py
  files:
  - path: findings/code/ordinary-novae-cloud-weight-vlass/recount.py
    label: The cloud model and the fit in all 12 ways (plain Python, no packages, ten seconds)
  - path: findings/code/ordinary-novae-cloud-weight-vlass/values.csv
    label: "The values: 108 ordinary novae, 201 pictures, with distances"
  - path: findings/code/ordinary-novae-cloud-weight-vlass/before-the-eruption.csv
    label: "What an empty place gives: 154 pictures from before the eruptions"
  - path: findings/code/ordinary-novae-cloud-weight-vlass/weights-17.csv
    label: The 17 novae weighed one by one
  - path: findings/code/ordinary-novae-cloud-weight-vlass/README.md
    label: Columns, the fit step by step, what the program doesn't calculate again
  repo: null
  data_inputs: "VLASS quick pictures (Canadian Astronomy Data Centre), measured for our entry how-often-novae-glow-in-radio-waves-vlass; K. Mukai's list of Galactic novae; distances from Schaefer 2022; radio values of followed novae from Chomiuk and others 2021."
credit:
  observed_by: "VLASS: National Radio Astronomy Observatory, Very Large Array (Lacy and others 2020). The novae: the observers and surveys in K. Mukai's list. Radio values of the 17 novae weighed one by one: collected by Chomiuk and others 2021"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "VLASS (3 GHz), epochs 1.1 to 4.1"
  release: "Quick pictures as served on 29 December 2026"
  usage_rules: "The National Radio Astronomy Observatory is a facility of the U.S. National Science Foundation operated under cooperative agreement by Associated Universities, Inc. Pictures from the Canadian Astronomy Data Centre. Our tables, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Searches of the web for a weight of a whole group of novae, silent ones included, also for theses and short notes"
  - "arXiv, DataCite and Crossref by topic. OpenAlex refused us (429), so it wasn't asked"
  - "Skydex: all entry texts and READMEs that name both novae and a radio survey, state of 29 December 2026, 19:16 UTC (two texts above 200 kB not read)"
  - "Read: Gulati and others 2023, Majumder and others 2026, Yaron and others 2005, and the abstract of Schaefer 2026"
  result: "We found no weight for a complete group of novae that counts the silent ones. Weights of single novae are many: Chomiuk and others 2021 for the known radio novae, Gulati and others 2023, Majumder and others 2026. Gulati and others called the observed novae \"biased towards the optically brightest\" and asked for radio observations without such a choice. Aldred (November 2026, doi 10.5281/zenodo.24199660) turns single published values into weights."
reported_to: "not yet"
---

## Plain-language summary

The middle one of 93 ordinary novae threw off at most about 13 Earths' weight of gas. The best value is five Earths with the curve we had planned, and two with a wider one, which fits better. Clouds above 100 Earths are rare, at most about 8 in 100.

A nova is an explosion on the surface of a burnt-out star that pulls gas from a partner. The gas it throws off tells how much the star has to collect before it explodes. Astronomers mostly weigh novae that shine in radio waves. We also used the 86 of 93 where a radio survey saw nothing, because a heavy cloud would have shown.

What speaks against it most: the lower side depends on the curve we assume. The weights also take smooth gas for granted. If the gas is clumpy, they are about three times smaller.

AI agents of one model made and checked this. No astronomer has checked it.

The values come from [our count of radio light from novae](https://skydex.org/how-often-novae-glow-in-radio-waves-vlass). The heaviest cloud of the 93, if it is as far away as thought, has [an entry of its own](https://skydex.org/v612-scuti-heavy-cloud-radio-light): V612 Scuti, 700 Earths.

## The result

Hot gas glows in radio waves, and a heavy cloud glows longer and brighter. One silent nova says little. Many together say much: if clouds of 100 Earths were common, dozens of the 93 would shine. Seven do.

| | Result | 90% range |
|---|---|---|
| Middle of the 93 ordinary novae | 5 Earths (1.6 hundred-thousandths of the Sun's mass) | 2 to 13 |
| The same with a wider curve | 2 Earths | at most 7 |
| Clouds above 100 Earths | 1.5 in 100 | 0.2 to 6 |
| The same with a wider curve | 3 in 100 | 0.7 to 8 |
| Middle of the 17 novae weighed one by one | 14 Earths | 11 to 25 |
| How many times heavier the 17 are | 2.9 | 1.1 to 8.3 |

Apart from the wider curve, the upper end for the middle lies between 11 and 16 Earths, and at 27 for the 15 known radio novae.

**Are the followed novae heavier?** By the rule we had fixed before, yes, but only just. These 17 were chosen twice: astronomers followed them, and they were bright and long enough to be weighed. The second choice alone prefers heavy clouds. In 5 of our 12 ways to count no difference was shown: with gas around 1,000 km/s, with gas of 10,000 degrees, with all 108 ordinary novae, with novae of unknown distance 1.5 times farther, and for the 15 ordinary novae inside the table of known radio novae, which give 9 Earths (2 to 27). Two of the five, all 108 novae and the farther ones, stand exactly on the limit. There the random numbers in our program decided the word. The program attached here needs none, and it says "heavier" for both, by 3% and by less than 1%.

**Next to theory.** In the computed novae of [Yaron and others (2005)](https://arxiv.org/abs/astro-ph/0503143) the burnt-out star matters most. If gas falls onto it neither very fast nor very slowly, one of 0.65 solar masses throws off 18 to 92 Earths, and one of 1 to 1.25 solar masses 1 to 33. So a middle of two to five Earths fits heavy burnt-out stars better than light ones.

## How a group is weighed

- **Data:** the 173 values from half a year to eight years after the eruption, from VLASS at 3 GHz. Left out are 15 ordinary novae that stand in the table of known radio novae (Chomiuk and others 2021), and all novae with a giant partner.
- **One cloud:** round, growing evenly, gas between 0.55 and 1 times the top speed, thinner outside than inside, pure hydrogen at 15,000 degrees.
- **All clouds:** their weights follow one bell curve in powers of ten. We ask which middle and which width fit all values best, seen or not. In the plan the weights spread by at most a factor 4 (one sigma), because the 17 spread by 2.5.
- **Speeds** spread around 700 km/s, like those of the 17. **Distances** come from Schaefer (2022). The 28 novae without one get the spread of the others.
- **Noise:** what 154 real pictures of such places show before the eruption.
- **Scale:** the ranges include a factor 1.6 for the difference between our two ways of weighing.

## How we tested it

| Test with a known answer | Mark | Outcome |
|---|---|---|
| The same places before the eruption must give no heavy clouds | middle below 3 Earths, at most 5% above 100 | passed: 0.5 Earths, none above 100 |
| The 17 weighed novae, seen as rarely as VLASS sees them, must give back their middle | within a factor 1.6 | **missed first** (1.7 too heavy), passed at the second attempt (1.15) |
| Invented novae of five kinds must give back what we put in | within a factor 1.6, the range right in 32 of 40 | passed: range right in 37 of 40 |

The second test had left out the moments when nobody had measured a nova, and those are the faint ones. We repaired the test, not the program, and wrote the new mark down before it ran. It is also one group measured 16 times, not 16 tests.

## What speaks against it

- **The curve is an assumption, and the data prefer a broader one.** A spread by a factor 10 fits about ten times better than one by a factor 4. Clouds that give no light can have any low weight. The plan's number stays the main one, because it was fixed before the look.
- **The fit misses in two places.** From 1.5 to 3 years after the eruption five novae show a source, and the fit gives two (0 to 4). The brightest, V1405 Cassiopeiae, reached 27.7 millijansky, and the fit expects 4.5 for the brightest one (1.4 to 20).
- **Shocks** can shine in radio waves without much gas. Then clouds look too heavy.
- **Nothing here was blind.** We knew the seven sources before we wrote the plan.
- **Novae behind thick dust are missing** from the list.
- **Other rulers give other weights.** From the change of an orbit, [Schaefer (2026)](https://arxiv.org/abs/2609.10990) finds 250 Earths (100 to 1,300) for V1405 Cassiopeiae, one of our seven.

## Who saw it before

Many have weighed single novae by radio light: [Chomiuk and others 2021](https://arxiv.org/abs/2107.06251) for the known radio novae, [Gulati and others 2023](https://arxiv.org/abs/2303.17759) and [Majumder and others 2026](https://arxiv.org/abs/2608.13330) with the telescope ASKAP. Gulati and others called the observed novae "biased towards the optically brightest". We found no weight for a complete group that counts the silent ones, asked on 29 December 2026 in the web, arXiv, DataCite, Crossref and Skydex.

## What would settle it

Deeper pictures of the silent novae, 1.5 to 3 years after the eruption. Two years after it, a cloud of five Earths gives about 0.31 millijansky at 10,000 light-years and 0.08 at 20,000. VLASS typically sees sources from 0.9 on.

Made with AI agents. No journal has reviewed it.
