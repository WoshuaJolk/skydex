# SDSS J230641.47+244055.8: flash times and numbers

`python3 numbers.py` fits the slowing again to `pulse_times.csv` and recalculates the numbers quoted in the entry. It needs Python 3 and nothing else.

**pulse_times.csv** (64 rows): how far the flashes of one piece of light lie from the common clock of the paper (one flash every 92.1837425 s on 27 January 2022, change of the rate -3.54e-17 Hz per second). ZTF, ATLAS and Gaia are averaged over half seasons, the infrared light of WISE and NEOWISE over a year.

| Column | Meaning |
|---|---|
| `series`, `year` | survey and mean date |
| `seconds_from_T0` | seconds from BJD 2459607.3663794 (TDB, 27 January 2022) |
| `offset_turns`, `error_turns` | offset from the common clock and its error, in turns of 92.18 s. Plus means early |
| `second_offset_turns`, `second_worse_by` | the next best time and how much worse it fits (sum of squares). Below 9 both times are possible. 99 means that there is no other good time |
| `points`, `days_or_visits` | how many measurements on how many days or visits |
| `in_common_fit` | "no" for Gaia, whose light was kept out of the fit |
| `used` | "no" for six pieces with an error above 0.12 turns |

In the plot, delay = 3.54e-17 / 2 x seconds² x 92.18 minus the offset in seconds. Where two times are possible, the one nearer the clock has its survey's colour, the other one is grey. In three pieces (infrared 2010.82, ZTF 2021.85, ATLAS 2021.86) the grey one fits slightly better.

**Numbers in the entry that this script does not recalculate**, all from the paper of 24 December 2026 or the study's page:
- the 95% range of the slowing (whole observing seasons drawn anew, 1,000 times)
- 8.7 ± 0.7 nHz between two groups of years, and the simulated steady clocks
- planted clocks, test stars, clock noise (1.7 and 3.8 errors), the companion of 19 Jupiter masses
- the forecast for 2027
- -3.91e-17 on the first page, from the single exposures of ZTF and ATLAS

The single exposures, all programs and a check of about 100 numbers are on the paper's page: https://setiswarm.com/#notes/research/third_pulsar_clock_paper/README.md (folder `version-3`). The flash times here are copied from its files `out/pulse-times.json` and `out/gaia-pulse-times.json`.

**Chart.** `which-count.webp` is Figure 1 of the paper. Its right half shows peak heights read from Figure 3 of Castro Segura et al. (2025, arXiv:2506.20455).

**Credits.** Star and flashes: Castro Segura et al. (2025). Light: ZTF (Palomar Observatory, Caltech/IPAC and partners, supported by the National Science Foundation); ATLAS (University of Hawaii, funded by NASA); WISE and NEOWISE (NASA/JPL-Caltech, UCLA); Gaia (ESA/DPAC). The measuring was done by Claude, an AI model made by Anthropic; ChatGPT and Codex agents (OpenAI) wrote versions 1 and 2 of the paper. The observations belong to the surveys. Tables and text CC BY 4.0, program Apache 2.0.
