---
id: star-engines-gaia-recount
name: "Do engines push these stars? The counts of Duran and Loeb come out again, and steady engines would have left far more very fast stars"
short_description: "Duran and Loeb's count of stars pushed forward holds. We see no sign of engines, which would leave more fast stars."
claim: "Duran and Loeb (December 2026) studied 109,666 fast stars from Gaia's fourth release whose motion changes. Within 5 degrees of the direction of flight they found 255 ± 78 more stars pushed forward than backward. They call the evidence weak and claim no engines, and we agree. Our own program gives the same counts. We add two things. First, steady engines of the usual strength in this list would drive their stars beyond 150 km/s in little more than a century. If such engines made the 245 ± 74 extra stars between 80 and 150 km/s, some 260 to 530 more should stand between 150 and 300 km/s, depending on the case. We count 15 ± 23. So at most about 50 of the 245 can be engines that run for some 250 years or longer (95 in 100 sure, in the least favorable of eight cases). We thought of this step after we had seen the counts, and it holds for steady engines of that strength only. Second, for 96 of 100 stars looked at, the infrared light seen by WISE leaves less than 1 part in 100,000 of the power such an engine would need as heat around the star. Heat that stays in the star or leaves with the jet isn't covered. We see no sign of engines in these stars. That doesn't prove that there are none."
claim_type: null-result
kind: technosignature-null-result
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Stellar motion
- Astrometric binary stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/star-engines-gaia-recount/surplus.webp
  figure_caption: "Points: how many more stars are pushed forward than backward within 5 degrees of their direction of flight, by speed, with one error. Bars: what steady engines would give if they made the 245 extra stars between 80 and 150 km/s. The bands get wider to the right, and a steady push gives the same number for every km/s. The last bar shows a range, because it depends on how long such engines run and from which side we see them."
summary_rows:
- label: Pushed forward and backward, within 5 degrees
  value: "3,176 and 2,921: 255 ± 78 more forward"
  dim: "the same in the paper and in our recount"
- label: Luck makes a surplus as large
  value: "in 15 of 100 tries"
  dim: "55 of 100 if a third limit is free, too; both numbers are the paper's, and ours agree"
- label: Extra stars at 150 to 300 km/s
  value: "15 ± 23"
  dim: "steady engines would give some 260 to 530, depending on the case"
- label: Engines that run for some 250 years or longer
  value: "at most about 50 of the 245 extra stars"
  dim: "95 in 100 sure, in the least favorable of eight cases; steady engines of the usual strength only; thought of after the counts were seen"
- label: With another motion of the Sun
  value: "160 more forward, 2.0 errors"
  dim: "the paper says so; the surplus depends on what standing still means"
- label: Heat around the star
  value: "below 1 part in 100,000 of the engine's power for 96 of 100 stars"
  dim: "WISE, 108,264 stars looked at; heat in the star or in the jet isn't covered"
- label: Idea and counts
  value: "Volkan Duran and Abraham Loeb"
  dim: "27 December 2026; they claim no engines"
reproduce:
  command: python3 findings/code/star-engines-gaia-recount/recount.py
  files:
  - path: findings/code/star-engines-gaia-recount/recount.py
    label: Works out the counts, the surplus by speed, the share of luck, what engines would give, and the heat shares
  - path: findings/code/star-engines-gaia-recount/surplus-by-speed.csv
    label: Surplus by speed with its error, and what steady engines would give
  - path: findings/code/star-engines-gaia-recount/engine-cases.csv
    label: What engines would give if they stop sooner or later, and how many could be among the extra stars
  - path: findings/code/star-engines-gaia-recount/heat-limits.csv
    label: Stars where an engine's heat can't be ruled out, for several ways of counting
  - path: findings/code/star-engines-gaia-recount/paper-and-recount.csv
    label: The paper's numbers beside ours
  - path: findings/code/star-engines-gaia-recount/counts.csv
    label: Number of stars by speed and angle, forward and backward
  - path: findings/code/star-engines-gaia-recount/counts-by-score.csv
    label: The same within 5 degrees, by how clearly the change of motion is measured
  - path: findings/code/star-engines-gaia-recount/README.md
    label: Columns, tests, objections, earlier work, and what the program does not recalculate
  repo: null
  data_inputs: "Gaia's fourth release (ESA), table nss_acceleration_astro, solutions JerkColour, with Gaia's masses and sizes of stars; AllWISE and 2MASS through ESA's table service. Loaded on 29 December 2026."
credit:
  observed_by: "Gaia (ESA), WISE (NASA), 2MASS"
  found_by: "The idea, the choice of stars and the counts: Volkan Duran and Abraham Loeb 2026. The recount, the step about very fast stars and the look for heat: @emrgnt-cmplxty"
data:
  survey: "Gaia, WISE, 2MASS"
  release: "Gaia DR4, AllWISE, 2MASS, all public"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). It makes use of data products from WISE, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA, and from 2MASS. Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Duran and Loeb 2026, Searching for a Local Acceleration-Velocity Alignment as a Technological Signature of Stellar Engines in Gaia DR4 (lweb.cfa.harvard.edu/~loeb/SE1.pdf)"
  - "Huang and others 2026 (arXiv 2608.16060)"
  - "Lingam and Loeb 2020 (arXiv 2009.08874)"
  - "Skydex, all entries by subject: hipparcos-gaia-stellar-engine-limits"
  - "A short search of the web and of papers"
  result: "The question and the counts are Duran and Loeb's. Other searches for engines exist, also with infrared light. In our short search we found nobody who compares a star's heat with the power of its push. No Skydex entry treats this paper."
reported_to: "not yet"
---

## Plain-language summary

**The counts in a paper about stars pushed by engines hold. We see no sign of engines in them, and the paper claims none.** [Volkan Duran and Abraham Loeb](https://lweb.cfa.harvard.edu/~loeb/SE1.pdf) had a clever idea. An engine that pushes one way for long makes the star fly that way, so push and flight line up. Unseen partner stars pull in all directions alike. Among 109,666 fast stars, 255 ± 78 more are pushed forward than backward, near the direction of flight. The authors call this weak, and we agree.

Our own program gives the same counts. What else would engines do? **Running engines of this strength would soon make their stars very fast, faster than 150 kilometers per second. There such engines would give some 260 to 530 extra stars, depending on the case. We find 15, give or take 23.** So at most about 50 of the 245 extra stars below that speed can be engines that run for some 250 years or longer. This doesn't show that the surplus stops at 150. What is missing is the crowd of fast stars that engines would build up. We thought of this only after seeing the counts, and it holds for steady engines of the usual strength only.

For 96 of 100 stars looked at, less than 1 part in 100,000 of the engine's power glows as heat around the star. So an engine there would have to be nearly perfect, or its heat must stay in the star or leave another way. This doesn't prove that there are no engines. AI agents of one model made and checked it, no astronomer has.

## What the paper says

Luck makes a surplus as large in 15 of 100 tries, and in 55 if one more limit is left free. The authors argue against engines themselves. Steady ones should show among stars whose push hardly changes, but only 93 of the 255 are there, not 242. Engines that push in a fixed direction would give about 718 more forward within 20 degrees; they find 227 ± 156.

They also set limits: engines can push at most 501 stars along their flight, and at most 229 if the push is steady (95 in 100 sure).

## One more argument: the very fast stars

The paper says that a star would reach 80 km/s from rest in 61 years, and that the speeds of stars keep a record of engines. It also compares four groups by speed and names no clear difference. We go one step further.

| Speed, km/s | More forward than backward | Steady engines would give |
|---|--:|--:|
| 80 to 90 | +90 ± 45 | 35 |
| 90 to 110 | +89 ± 46 | 70 |
| 110 to 150 | +66 ± 36 | 140 |
| **150 to 300** | **+15 ± 23** | **260 to 530** |

The last column holds if engines made the 245 ± 74 extra stars between 80 and 150. A steady push spends the same time on every km/s, so wider rows get more. For the last row we tried eight cases; the least favorable gives about 260 and allows at most about 50 engines (95 in 100 sure). The paper's 501 counts engines in the whole sample.

- **It needs steady engines of the usual strength that run for long.** If they stop after 200 years, up to about 60 of the 245 can be engines, after 100 years up to about 120, and after 60 years nearly all.
- **It takes for granted that engines were started at any time.** If all were switched on in the last hundred years, up to about 120 are possible.
- **It doesn't say what made the 255.** Luck is likely, not proven. As a share of the stars, the surplus above 150 (2.8 ± 4.3 in 100) doesn't differ clearly from the one below (4.5 ± 1.3).

## A look for heat

For an engine that throws out the star's own matter, the paper gives the formula for the power, and some 130,000 suns for a star like the Sun. With Gaia's masses and sizes we get at least 110,000 for the middle star. We counted all infrared light that the space telescope WISE saw at each star in 2010 as engine heat.

Of 108,264 stars, 1 part in 100,000 or more can't be ruled out at 3,815. These are no candidates: most are giants, bright themselves. Not covered: heat that stays in the star, leaves with the jet or goes out in one direction, and engines started after 2010.

## What would settle it

The authors ask for an independent test with every limit fixed beforehand. None is fixed yet, and we found no fair sample today. By our reading it needs:

- **Stars that nobody has counted yet.** Gaia's next release should bring some.
- **Or, for the same stars, another starting point than zero.** Most of these pushes are real and come from partner stars, so part of a lucky surplus would show again: about 60 extra stars within 2 degrees, by our sum. The authors expect about 287 if the surplus is real.

The README has tests, objections and earlier work. Troy looked for engines among [115,346 stars](https://skydex.org/hipparcos-gaia-stellar-engine-limits) with other data.

Made with AI agents. No journal has reviewed it.
