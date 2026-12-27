# SDSS J230641.47+244055.8: flash times and numbers

`python3 numbers.py` fits the slowing again to `pulse_times.csv` and recalculates the numbers quoted in the entry. It needs Python 3 and nothing else.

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

**Numbers in the entry that this script does not recalculate**, all from our study and its draft paper of 24 December 2026:
- the 95% range of the slowing (whole observing seasons drawn anew, 1,000 times)
- 8.7 ± 0.7 nHz between two groups of years (2013.5 to 2016.5 and 2022.5 to 2025.5), and the simulated clocks
- the values of single surveys, the gains, and the outcomes in the table of tests
- clock noise (1.7 and 3.8 errors), the companion of 19 Jupiter masses, the forecast for 2027
- the two values for visible light alone, from the single exposures of ZTF and ATLAS

The single exposures and the programs that measured the flash times are not attached.

## Visible light alone: two fits of the same 6,777 exposures

All values in 1e-17 Hz per second.

| | First fit (our first study) | Second fit (draft paper) |
|---|---|---|
| Period of the orbit | 3.4939558 hours, as published | 3.4939461 hours |
| Brightness curve of the orbit | one for each survey | one for each group: 6 in ZTF, 11 in ATLAS |
| The error counts | nights drawn anew, plus an allowance for the choice of the model | scatter between whole days |
| ZTF, 1,876 exposures | -3.76 ± 0.42 | -3.93 ± 0.26 |
| ATLAS, 4,901 exposures | -4.06 ± 0.53 | -3.93 ± 0.30 |
| Both | -3.91 ± 0.33 | -3.88 ± 0.21, with whole seasons drawn anew -4.53 to -3.34 (95%) |

A group holds exposures with the same color, field or telescope, and set of reference pictures. On 27 December 2026 we fitted this light once more with a new program, to see which choice matters:

| Period of the orbit | Curve of the orbit | ZTF | ATLAS | Both |
|---|---|---:|---:|---:|
| 3.4939558 h | one for each survey | -3.78 | -4.06 | -3.90 |
| 3.4939558 h | one for each group | -3.93 | -3.98 | -3.90 |
| 3.4939461 h | one for each survey | -3.74 | -3.97 | -3.85 |
| 3.4939461 h | one for each group | -3.93 | -3.93 | -3.88 |

So ZTF's value depends on the curves, ATLAS's on both choices, and the value for both surveys hardly on either. The small differences to the first fit (0.01 to 0.02) come from the way the waves are fitted. With the better period alone, the first fit's own program gives -3.84 for both.

## Smaller tests and nuances that the page leaves out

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

**Chart.** `which-count.webp` is Figure 1 of our draft paper. Its right half shows peak heights read from Figure 3 of Castro Segura et al. (2025, arXiv:2506.20455).

**Credits.** Star and flashes: Castro Segura et al. (2025). Light: ZTF (Palomar Observatory, Caltech/IPAC and partners, supported by the National Science Foundation); ATLAS (University of Hawaii, funded by NASA); WISE and NEOWISE (NASA/JPL-Caltech, UCLA); Gaia (ESA/DPAC). The measuring was done by AI agents of the SETIswarm project; ChatGPT and Codex agents (OpenAI) wrote versions 1 and 2 of the draft paper. The observations belong to the surveys. Tables and text CC BY 4.0, program Apache 2.0.
