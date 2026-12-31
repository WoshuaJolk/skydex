# SDSS J230641.47+244055.8: flash times and numbers

`python3 numbers.py` recalculates the main numbers of the entry from the five tables beside it. It needs Python 3 and nothing else.

**pulse_times.csv** (64 rows): how far the flashes of one piece of light lie from our common clock (one flash every 92.1837425 s on 27 January 2022, change of the rate -3.54e-17 Hz per second). ZTF, ATLAS and Gaia are averaged over half seasons, the infrared light of WISE and NEOWISE over a year.

| Column | Meaning |
|---|---|
| `series`, `year` | survey and mean date |
| `seconds_from_T0` | seconds from BJD 2459607.3663794 (TDB, 27 January 2022) |
| `offset_turns`, `error_turns` | offset from the common clock and its error, in turns of 92.18 s. Plus means early |
| `second_offset_turns`, `second_worse_by` | the next best time and how much worse it fits (sum of squares). Below 9 both times are possible. 99 means that there is no other good time |
| `points`, `days_or_visits` | how many measurements on how many days or visits |
| `in_common_fit` | "no" for Gaia, whose light was kept out of the fit |
| `used` | "no" for six pieces with an error above 0.12 turns |

In the plot, delay = 3.54e-17 / 2 x seconds² x 92.18 minus the offset in seconds. Where two times are possible, the one nearer the clock has its survey's color, the other one is gray. In three pieces (infrared 2010.82, ZTF 2021.85, ATLAS 2021.86) the gray one fits slightly better.

**rates.csv** (10 rows, the picture): the rate in blocks of two years, in nHz (billionths of a hertz) beside 10.8479 mHz, with its error. No flash is counted from one block to the next. The errors come from simulated stars, once at the block's own rate and once on the slowing clock, and the larger one stands here. The last block (2026) is short: 8 of 100 simulated stars end at a wrong rate, so the rule for the cuts below would leave it out. The three rows without Gaia's light end in 2020, because there is no such light later.

**rate_cuts.csv** (24 rows): a straight line through the rates for twelve ways to cut the years, with and without Gaia. `change_1e-17_Hz_per_s` is its slope, `misfit_line` and `misfit_steady` are the chi-squares of the line and of a steady rate, `rates_used` is the number of blocks. Blocks whose light allows a second rate are left out; that is judged with simulated stars at the block's own rate.

**side_waves.csv** (12 rows): gain of each wave at so many times the clock plus so many orbits, in all light, with the clock held fixed. Chance: 99 of 100 places between the whole orbits stay below 22, and 99 of 100 sums of three below 52.

**nameless_test.csv** (8 rows): what was planted in each nameless light curve, what the reader answered, and the reader's numbers. The reader didn't see the second column. The seven made-up curves have the star's dates and errors and its leftover scatter, with the sign of every night thrown by lot.

**Numbers in the entry that this script does not recalculate**, all from our study and its draft paper (version 3 of 24 December, version 5 of 31 December 2026):
- the 95% range of the slowing (whole observing seasons drawn anew, 1,000 times)
- 8.7 ± 0.7 nHz between two groups of years (2013.5 to 2016.5 and 2022.5 to 2025.5), and the simulated clocks
- the values of single surveys, the gains, and the outcomes in the table of tests
- clock noise (1.7 and 3.8 errors), the companion of 19 Jupiter masses, the forecast for 2027
- the two values for visible light alone, from the single exposures of ZTF and ATLAS
- the errors of the blocks, the last three columns of the table of cuts, the lead over a steady clock, and what each survey shows alone
- Gaia's single peak (293 against at most 102), and 6.6 errors between the two sides
- the practice with J1912-4410

The single exposures and the programs that measured the flash times are not attached.

## How the clock was fitted

- **The flash** is a sum of sine waves at φ, 2φ, φ+ψ, 2φ+2ψ and 2φ+ψ, where φ is the phase of the clock and ψ that of the orbit (3.4939461 hours). For infrared light φ and 2φ are enough. Each survey and each infrared color has its own heights and phases.
- **Taken off:** the mean of each group of exposures (same filter and instrument, same infrared visit, or same pass of Gaia), and slow waves of the orbit in ZTF and ATLAS (two in the common fit, three in the blocks).
- **Left out:** flagged exposures of ZTF; 347 of 5,248 exposures of ATLAS (errors, shallow, outliers); 9 and 76 of 317 infrared exposures (poor pictures, star too faint); one pass of Gaia with too few points.

## The error of the blocks

The errors come from 900 draws of whole nights, with the years cut at random each time and everything else repeated: 0.54 with all light and 1.24 without Gaia (half of the range that holds the middle 68 of 100), rounded up. A block is left out if more than 5 of 100 simulated stars at the block's own rate end at a wrong one. That mark is a choice, and without Gaia it matters, as the first and fourth bullets show.

- **Every block kept.** Then the errors are 0.6 and 2.5. In this one comparison the errors of the single rates still come from stars on the slowing clock.
- **The old rule,** used here until 31 December 2026, simulated its stars on our own slowing clock. It gave 2.69 to 3.74 (mean 3.23), and 2.49 to 3.78 (mean 3.24) without Gaia.
- **Two other AI agents,** with their own programs, without that rule and with a narrower search, found 3.3 ± 0.5 with all light, and 3.4 ± 1.0 and 3.5 ± 0.8 without Gaia.
- **Another AI agent,** who had no part in the paper, wrote one more program for this correction. With the new rule its twelve cuts give 3.2 in the mean, and 2.9 without Gaia. Its redrawn nights give ± 0.5, and ± 1.2 to 1.3 without Gaia. Of 900 draws with all light 14 show no slowing; without Gaia it is 15 or 44 of 600, depending on how the leftover scatter is treated. If every block stays, but an unclear one gets a large error, the outcome is 3.2 ± 0.5, and 3.1 ± 1.1 without Gaia. With this star's scatter, simulated steady stars come back within 0.2 of zero on average, and stars that slow by 3.54 at 3.45. So the new rule doesn't make a slowing.
- **Against a steady clock** that program finds the same leads, 155 and 81 without Gaia (300 simulated steady stars reach 14 and 16). In 40 random cuts without Gaia the lead lies between 21 and 111. One of 800 steady stars reaches 25.

## Visible light alone: two fits of the same 6,777 exposures

All values in 1e-17 Hz per second.

| | First fit (our first study) | Second fit (draft paper) |
|---|---|---|
| Period of the orbit | 3.4939558 hours, as published | 3.4939461 hours |
| Brightness curve of the orbit | one for each survey | one for each group: 6 in ZTF, 11 in ATLAS |
| The error counts | nights drawn anew, plus an allowance for the choice of the model | scatter between whole days |
| ZTF, 1,876 exposures | -3.76 ± 0.42 | -3.93 ± 0.26 |
| ATLAS, 4,901 exposures | -4.06 ± 0.53 | -3.93 ± 0.30 |
| Both | -3.90 ± 0.33 | -3.88 ± 0.21, with whole seasons drawn anew -4.53 to -3.34 (95%) |

A group holds exposures with the same color, field or telescope, and set of reference pictures. On 27 December 2026 we fitted this light once more with a new program, to see which choice matters:

| Period of the orbit | Curve of the orbit | ZTF | ATLAS | Both |
|---|---|---:|---:|---:|
| 3.4939558 h | one for each survey | -3.78 | -4.06 | -3.90 |
| 3.4939558 h | one for each group | -3.93 | -3.98 | -3.90 |
| 3.4939461 h | one for each survey | -3.74 | -3.97 | -3.85 |
| 3.4939461 h | one for each group | -3.93 | -3.93 | -3.88 |

So ZTF's value depends on the curves, ATLAS's on both choices, and the value for both surveys hardly on either. The small differences to the first fit (at most 0.02) come from the way the waves are fitted. With the better period alone, the first fit's own program gives -3.84 for both.

## Tests that the page leaves out

| Test | Mark | Outcome |
|---|---|---|
| Known star AO Piscium, which speeds up, second plan | 0.7 to 1.3 times the rise in its published periods | Passed, 0.95 times. The 7.51e-17 is our own straight line through those periods, not a published number |
| Blind second measurement, with a fit added after the main run | none | 3.94e-17 ± 0.22e-17 |
| Blind repeat of the infrared test: five nameless stars, four of them invented | the helpers' own | Passed: all five named correctly |
| Other counts of flashes a day, 1,000 simulated stars on each | our lead by chance in at most 1 of 1,000, in Gaia's light 1 of 100 | Passed: none, in ZTF, ATLAS and Gaia, each alone |
| Gaia: slowing against steady | as large a lead in fewer than 1 in 100 simulated steady stars | Passed: 168 against 11, none of 1,000. Added later: a steady clock that may choose its rate from Gaia's light is behind by only 23, which 1 to 3 of 10,000 reach |
| 1,000 simulated steady clocks | slowing as large as ours in at most 1 | Passed: none |
| 900 planted clocks as strong as this one | right count in 95 of 100, real scatter 0.8 to 1.25 times the stated error | Passed: 899 right, scatter 1.01 and 1.03 times. A first run missed (91 of 100) through a fault in our planting program |
| Early against late years, each by itself (added last) | none | 8.7 nHz. Simulated slowing stars show 9.2 ± 0.7, steady ones 0.0 ± 0.5. Of 1,000 steady ones 6 reach 8.7, all by a wrong peak |
| Was the late rate lower, even if the clock wanders? (added late) | none | By at least 9 errors since 2014, 12 with Gaia. Since 2011 by 7.5, but only 2.6 if a flash was perhaps miscounted in the empty years |
| Does a neighbor star flash instead? | no other star within 40 arcseconds above chance | Passed for all nine |
| Simulating the nights of the discovery paper | must look like its published figure | **Missed**, so we conclude nothing. A version changed afterwards leans against us: a figure like theirs comes out in 8 of 100 cases if our count is right, in 37 if theirs is |
| Side waves of J1912-4410, practice on simulated stars | 80 of 100 right, none on the wrong side | **Missed**: 24, and 18 for the mirror image. None on the wrong side |

**The nameless test of the side waves.** Its marks were fixed before the light curves were made: at least 6 of the 7 made-up ones right, none on the wrong side, and the one without side waves not called one-sided. "One-sided" means a difference of at least 3 errors. Whoever set the marks had seen the star's side waves before; the reader hadn't. In AR Scorpii, where the answer is known, the same program finds the side waves on the faster side in Gaia's light, by 3.2 errors.

**What came late or was changed.** The blocks and the side waves were added when the slowing was known. The infrared test was our group's third on these pictures. Two earlier ones ended at AR Scorpii with "cannot tell". One mark of its first plan was replaced before the run and would have failed (64 of 100 instead of 90). The Gaia test was added when all other results were known. The tests with wandering and with steady stars were changed after a first output (see below).

**Why AR Scorpii failed at first.** We had quoted only one of its two published values, and our model left out its second clock. We found that afterwards, so it stays a miss.

## Nuances that the page leaves out

- **Other light, same fit.** With Gaia's light added, the slowing stays -3.54e-17 and its 95% range narrows to -3.83e-17 to -3.40e-17. We keep the wider one, because it was fixed before Gaia's light was opened. Visible light and Gaia without infrared light give -3.63e-17.
- **Infrared light alone.** Its best value is -2.11e-17 in NASA's list of brightnesses, which leaves out faint moments at 4.6 µm. Measured by us on the pictures it is -3.49e-17, but whole visits drawn anew allow -4.0e-17 to -1.7e-17. At 4.6 µm alone the flash is only a hint. In these pictures ten neighbor stars came out 0.22 mag fainter than in the catalog. We had asked for 0.05, so this is stated as an offset.
- **Time stamps of the infrared pictures.** NASA's documents contradict each other about the sign of a shift of 0.57 s. Both signs give -3.54e-17.
- **The ATLAS light mixed at random among its times**, 1,000 times: never as high as in the real order.
- **Light since 2025, forecast from earlier light** (in hindsight): the steady clock does worse by a gain of 77 (95% range 41 to 114).
- **The star's own motion across the sky** could imitate a slowing, but one 3,000 times too small.
- **Is the slowing even?** The flash times need no bend. The single exposures prefer a slight one: an orbit of 30 years around an unseen companion fits better by 14.4, or by 9.4 with our own infrared measurement. Of 300 simulated evenly slowing stars 0 and 2 show as much, of 100 mildly wandering ones 42. In Gaia's light this orbit is behind by 2, which decides nothing. The clock of the orbit itself cannot decide it either (2.5 errors with both surveys, 1.0 and 1.4 in each alone).
- **The test for wandering.** Its first version took only the best time of each piece of light. After seeing that output we let it count second possible times, too, each with its weight.
- **The steady stars.** Tried were G117-B15A, SDSS J1252-0234, WDJ1832+0856 and ZTF J1901+1458. A fifth, PG 1351+489, turned out not to be steady. WDJ1832+0856 and ZTF J1901+1458 first had the same waves in all colors and failed. Then every color got its own. For J2306+2440 this changes nothing (-3.93e-17 ± 0.22e-17). Only ZTF J1901+1458 passed completely, with Gaia's light added.
- **The planted clocks** found a second fault, in a program that reads ZTF's raw rows: it took the middle of 74 long exposures wrongly. The light used here has the right times.
- **The infrared test.** The AI agent who proposed it knew an earlier claim of ours that the clock is seen in these pictures. We were told only that it "is claimed to be seen".

**Pictures.** `rate-in-blocks.webp` is drawn from `rates.csv`. `which-count.webp`, which the page showed before, is a figure of version 3 of our draft paper: how much worse other counts of flashes a day fit. Its right half shows peak heights read from Figure 3 of Castro Segura et al. (2025, arXiv:2506.20455).

**Credits.** Star and flashes: Castro Segura et al. (2025). Light: ZTF (Palomar Observatory, Caltech/IPAC and partners, supported by the National Science Foundation); ATLAS (University of Hawaii, funded by NASA); WISE and NEOWISE (NASA/JPL-Caltech, UCLA); Gaia (ESA/DPAC). The measuring was done with AI agents. The observations belong to the surveys. Tables and text CC BY 4.0, program Apache 2.0.
