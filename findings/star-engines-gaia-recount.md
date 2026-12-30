---
id: star-engines-gaia-recount
name: "Do engines push these stars? The counts of Duran and Loeb come out again, and steady engines would have left far more very fast stars"
short_description: "Duran and Loeb's count of stars pushed forward holds. We see no sign of engines, which would leave more fast stars."
claim: "Duran and Loeb (December 2026) studied 109,666 fast stars from Gaia's fourth release whose motion changes. Within 5 degrees of the direction of flight they found 255 ± 78 more stars pushed forward than backward. They call the evidence weak and claim no engines, and we agree. Our own program gives the same counts. The question had been asked before: Charles C. Norton's seti-tools put it to Gaia's third release in October 2026. Of 334,107 stars, 4.53 in 100 are pushed within 8 degrees of their direction of flight and 4.54 in 100 against it; chance gives 4.44. We add three things. First, steady engines of the usual strength in this list would drive their stars beyond 150 km/s in little more than a century. If such engines made the 245 ± 74 extra stars between 80 and 150 km/s, some 260 to 530 more should stand between 150 and 300 km/s, depending on the case. We count 15 ± 23. So at most about 50 of the 245 can be engines that run for some 250 years or longer (95 in 100 sure, in the least favorable of eight cases). We thought of this step after we had seen the counts, and it holds for steady engines of that strength only. Second, on photographs of the 1950s 3 of 265 forward and 1 of 237 backward stars stood where a steady push would put them. Chance gives one or two, engines on all 255 about 37. So at most about 57 of the 255 have been pushed steadily since about 1972 or earlier, if they are like the paper's other stars (95 in 100 sure). Third, for 96 of 100 stars looked at, the infrared light seen by WISE leaves less than 1 part in 100,000 of the power such an engine would need as heat around the star. Heat that stays in the star or leaves with the jet isn't covered. We see no sign of engines in these stars. That doesn't prove that there are none."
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
- label: Photographs of the 1950s
  value: "3 of 265 forward and 1 of 237 backward stars fit a steady push"
  dim: "chance gives one or two, engines on all 255 about 37; at most about 57 of the 255 pushed steadily since about 1972 or earlier"
- label: Heat around the star
  value: "below 1 part in 100,000 of the engine's power for 96 of 100 stars"
  dim: "WISE, 108,264 stars looked at; heat in the star or in the jet isn't covered"
- label: The paper and its counts
  value: "Volkan Duran and Abraham Loeb"
  dim: "27 December 2026; they claim no engines"
- label: Asked before, with Gaia's third release
  value: "Charles C. Norton's seti-tools, October 2026: no surplus forward"
  dim: "334,107 stars: 4.53 in 100 pushed within 8 degrees of their flight, 4.54 against it; chance gives 4.44"
reproduce:
  command: python3 findings/code/star-engines-gaia-recount/recount.py
  files:
  - path: findings/code/star-engines-gaia-recount/recount.py
    label: Works out the counts, the surplus by speed, the share of luck, what engines would give, and the heat shares
  - path: findings/code/star-engines-gaia-recount/surplus-by-speed.csv
    label: Surplus by speed with its error, and what steady engines would give
  - path: findings/code/star-engines-gaia-recount/engine-cases.csv
    label: What engines would give if they stop sooner or later, and how many could be among the extra stars
  - path: findings/code/star-engines-gaia-recount/old-photographs.csv
    label: "Photographs of the 1950s: stars asked, judged, and fitting a steady push"
  - path: findings/code/star-engines-gaia-recount/old-photographs-engines.csv
    label: "How many stars would have fitted if some of the 255 were engines"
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
  data_inputs: "Gaia's fourth release (ESA), table nss_acceleration_astro, solutions JerkColour, with Gaia's masses and sizes of stars; AllWISE and 2MASS through ESA's table service. Old places: USNO-A2.0 (VizieR I/252) through VizieR's copy in South Africa. Loaded on 29 December 2026."
credit:
  observed_by: "Gaia (ESA), WISE (NASA), 2MASS, Palomar Observatory Sky Survey (through USNO-A2.0)"
  found_by: "The question, put to Gaia's third release: Charles C. Norton, seti-tools, October 2026 (github.com/CharlesCNorton/seti-tools). The paper on the fourth release, its choice of stars and its counts: Volkan Duran and Abraham Loeb 2026. The recount, the step about very fast stars, the look for heat and the test with old photographs: @emrgnt-cmplxty"
data:
  survey: "Gaia, WISE, 2MASS, USNO-A2.0"
  release: "Gaia DR4, AllWISE, 2MASS, USNO-A2.0, all public"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). It makes use of data products from WISE, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA, and from 2MASS. Old places: USNO-A2.0 (United States Naval Observatory), from plates of the Palomar Observatory Sky Survey (National Geographic Society, California Institute of Technology), through VizieR (CDS, Strasbourg). Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Duran and Loeb 2026, Searching for a Local Acceleration-Velocity Alignment as a Technological Signature of Stellar Engines in Gaia DR4 (lweb.cfa.harvard.edu/~loeb/SE1.pdf)"
  - "Huang and others 2026 (arXiv 2608.16060)"
  - "Lingam and Loeb 2020 (arXiv 2009.08874)"
  - "El-Badry and others 2026 (arXiv 2612.41239); Khovritchev and Kulikova (arXiv 1604.08648)"
  - "Skydex, all entries by subject: hipparcos-gaia-stellar-engine-limits"
  - "A short search of the web and of papers"
  - "Charles C. Norton's seti-tools, October 2026 (github.com/CharlesCNorton/seti-tools, LEDGER.md, row 'Stars accelerating along their own motion'), read on 29 December, named here only since 30 December 2026"
  result: "Charles C. Norton's seti-tools had asked the question before, of Gaia's third release, and found no surplus forward. The counts in the fourth release are Duran and Loeb's. Other searches for engines exist, also with infrared light. In our short search of 29 December 2026, in the places named here, we found nobody who compares a star's heat with the power of its push, or who asked whether the pushes that Gaia lists were the same in the 1950s. On that day no Skydex entry treated this paper."
reported_to: "not yet"
---

## Plain-language summary

**The counts in a paper about stars pushed by engines hold. We see no sign of engines in them, and the paper claims none.** [Volkan Duran and Abraham Loeb](https://lweb.cfa.harvard.edu/~loeb/SE1.pdf) use a clever idea. An engine that pushes one way for long makes the star fly that way, so push and flight line up. Unseen partner stars pull in all directions alike. Among 109,666 fast stars, 255 ± 78 more are pushed forward than backward, near the direction of flight. The authors call this weak, and we agree.

**The question had been asked before.** Charles C. Norton's public collection [seti-tools](https://github.com/CharlesCNorton/seti-tools/blob/main/LEDGER.md) put it to Gaia's third release in October 2026. Of 334,107 stars, fast and slow, 4.53 in 100 are pushed within 8 degrees of their direction of flight and 4.54 in 100 against it. Chance gives 4.44. So there was no surplus forward. That doesn't contradict the paper: its surplus shows only among stars faster than 80 kilometers per second.

**What this entry adds** is the argument about very fast stars, the look for heat and the test with old photographs.

Our own program gives the same counts. **Running engines of this strength would soon drive their stars beyond 150 kilometers per second. There they would give some 260 to 530 extra stars, depending on the case. We find 15, give or take 23.** So at most about 50 of the 245 extra stars below that speed can be engines that run for some 250 years or longer. This doesn't show that the surplus stops at 150. We thought of this argument only after seeing the counts, and it holds for steady engines of the usual strength only.

For 96 of 100 stars looked at, less than 1 part in 100,000 of the engine's power glows as heat around the star. An engine there would have to be nearly perfect, or hide its heat. Photographs of the 1950s show no sign of decades of steady pushing either. This doesn't prove that there are no engines. AI agents of one model made and checked it, no astronomer has.

## What the paper says

Luck makes a surplus as large in 15 of 100 tries, and in 55 if one more limit is left free. The authors argue against engines themselves. Steady ones should show among stars whose push hardly changes, but only 93 of the 255 are there, not 242. Engines that push in a fixed direction would give about 718 more forward within 20 degrees; they find 227 ± 156.

They also set limits: engines can push at most 501 stars of the whole sample along their flight, and at most 229 if the push is steady (95 in 100 sure).

## One more argument: the very fast stars

The paper says that a star would reach 80 km/s from rest in 61 years, and that speeds keep a record of engines. It compares four groups by speed and names no clear difference.

| Speed, km/s | More forward than backward | Steady engines would give |
|---|--:|--:|
| 80 to 90 | +90 ± 45 | 35 |
| 90 to 110 | +89 ± 46 | 70 |
| 110 to 150 | +66 ± 36 | 140 |
| **150 to 300** | **+15 ± 23** | **260 to 530** |

The last column holds if engines made the 245 ± 74 extra stars between 80 and 150. A steady push spends the same time on every km/s, so wider rows get more. For the last row we tried eight cases; the least favorable gives about 260 and allows at most about 50 engines (95 in 100 sure).

- **It needs steady engines of the usual strength that run for long and were started at any time.** If they stop after 200 years, up to about 60 of the 245 can be engines, after 100 years up to about 120, after 60 years nearly all. If all started in the last hundred years, up to about 120 can be.
- **It doesn't say what made the 255.** Luck is likely, not proven. As a share of the stars, the surplus above 150 (2.8 ± 4.3 in 100) doesn't differ clearly from the one below (4.5 ± 1.3).

## A look for heat

An engine that throws out the star's own matter needs the power of some 130,000 suns for a star like the Sun, says the paper. By its formula we get at least 110,000 for the middle star. We counted all infrared light that the space telescope WISE saw at each star in 2010 as engine heat.

Of 108,264 stars, 1 part in 100,000 or more can't be ruled out at 3,815. These are no candidates: most are giants, bright themselves. Not covered: heat that stays in the star, leaves with the jet or goes out in one direction, and engines started after 2010.

## Photographs of the 1950s

On Palomar photographs of 1949 to 1958, a star pushed steadily ever since would stand beside its straight path, by about 0.9 arcseconds for the middle star. We asked the paper's stars near the direction of flight where this would show, by a rule fixed before.

| | Pushed forward | Pushed backward |
|---|--:|--:|
| Could be judged, of those asked | 265 of 311 | 237 of 274 |
| **Stood where a steady push puts them** | **3** | **1** |
| By chance | 1 to 2 | about 1 |
| If all 255 were engines | about 37 (28 to 46) | |

Three was the highest count that still meant "none" by our rule. So at most 11 of the 311 have been pushed steadily since about 1972 or earlier, and at most about 57 of the 255, if they are like the paper's other stars (95 in 100 sure). Younger or changing engines could hide. No outcome of this test could have been a sign of engines by itself. Two practice tests missed their marks (see the README).

The two limits hold for different engines and can't be added up: about 50 for those that run some 250 years or longer, at 80 to 150 km/s, and about 57 for steady pushes since about 1972 or earlier, at any speed.

## What would settle it

The authors ask for an independent test with every limit fixed beforehand. We found no fair sample for it today. By our reading it needs:

- **Stars that nobody has counted yet.** Gaia's next release should bring some.
- **Or, for the same stars, another starting point than zero.** Most of these pushes are real and come from partner stars, so part of a lucky surplus would show again: about 60 extra stars within 2 degrees, by our sum. The authors expect about 287 if the surplus is real.

The README has tests, objections and earlier work. Troy looked for engines among [115,346 stars](https://skydex.org/hipparcos-gaia-stellar-engine-limits) with other data.

## Corrections

- 2026-12-30: **Charles C. Norton's seti-tools had asked the question before.** We had written that the question and the idea were Duran and Loeb's. seti-tools had put the same question to Gaia's third release in October 2026, two months before their paper. We had read that line on 29 December, before our recount, but didn't name it here. It belonged here from the start. Claim, summary, rows, credits and earlier work now name it. No measured number of ours changed.

Made with AI agents. No journal has reviewed it.
