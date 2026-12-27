# Timing orbits of OGLE delta Scuti stars toward the Galactic bulge

`python check.py` recounts the numbers of the page from the tables and repeats the Gaia test (numpy, scipy, astropy; about a minute).
`python timing.py OGLE-BLG-DSCT-03829` finds the delay in the attached light curves of the lead star. With another star of the tables it fetches the light curves from OGLE (please only a few at a time).

## Files
| File | Content |
| --- | --- |
| `stars.csv` | the 591 stars with delay periods below 1,000 days |
| `stars_long.csv` | 177 more at 1,000 to 2,000 days, NOT part of the claim: roughly three in ten may be wrong |
| `search_peaks.csv` | strongest signal and rule quantities, real light curve and controls, for every case that comes near the rule |
| `searched.csv` | all 9,901 stars searched: points used, error of a delay in seconds |
| `planted.csv` | 600 artificial orbits put into real light curves |
| `planted_walks.csv` | artificial wandering clocks (random walks) and what the search made of them; columns as in `search_peaks.csv`, `Zfree` and `nfree`: gain and number of free delays before any orbit |
| `gaia_visits_1.csv`, `gaia_visits_2.csv` | Gaia DR4 G magnitudes per visit for 466 of the 591 stars (star = last five digits of the OGLE name; magnitudes and errors in units of 0.0001; time = BJD in TDB minus 2,457,000) |
| `search.py` | the search with its controls and rule (also needs finufft) |
| `timing.py` | a second, separately written program: search, OGLE-III, V, other pulsations, stretched orbit |
| `check.py`, `make_figure.py` | recount, figure (also needs matplotlib) |
| `lightcurves/` | OGLE-IV I and V and OGLE-III I of the lead star |

## Columns of the star tables
`delay_period_d`, `delay_s`: period and half the full swing of the delay, for a round orbit. `cos_s`, `sin_s`: delay = cos_s cos(2 pi t/P) + sin_s sin(2 pi t/P), t = BJD(TDB) - 2,457,000. `strength`: drop of chi-square; `next_strength`: best unrelated period; `strength_in_size`: the same for a change of the size of the pulsation. `year_alias_*`: best one-year alias outside the main peak. `near_year`, `near_half_year`: within 1/2800 per day of one year or half a year.
`ogle3_*`, `v_*`, `overtone_*`: the delay in OGLE-III, in V and of the first overtone, at the period and phase found in OGLE-IV I (for OGLE-III the period may move by up to 3 sigma): part in step, part a quarter turn away, error (seconds). `gaia_ratio`, `gaia_quarter`: the same in Gaia, as a share of the OGLE delay.
`fit_*`: orbit used for the Gaia test: pulsation frequency (per day) and drift, period, size (light-seconds, a sin i), h = e sin w and k = e cos w as in `orbit_delay` of timing.py, mean anomaly at t = 0. Where the eccentricity was not usable the orbit is round. For weak stars (strength below about 100) the shape means little.

In `search_peaks.csv`: `kind` real, second (after a longer wave was removed), shuffled1 to 3, or size; `P` best period; `Z` its strength; `Znext` the next best; `Zother` strength in the other channel (size instead of delay); `s1`, `s2`, `ang`: sizes of the delay in the two halves of the data and the angle between them (degrees); `dv1`, `dv2`: distance of each half from the whole (sigma); `Zleft`, `nleft`: what free delays in each third of a season still gain, and their number.

## How the search works
Stars: OGLE-IV I band, 16,840 delta Scuti stars toward the bulge, of which 9,901 have at least 150 points. Brightness = level of each season + pulsation with harmonics + up to eight other pulsations + steady and quadratic drift of the clock + a sine-shaped delay with a trial period of 20 to 4,400 days.

A star passes if (1) the best period is below 2,000 days, its strength at least 40 and at least twice the next; (2) the size of the pulsation shows at most a fifth of that strength at the same period; (3) both halves of the data agree; (4) the orbit explains the delays: what free delays in each third of a season still gain is at most 2 per freedom plus 15% of the strength. Conditions 1 to 3 were written after a rough first trial on 160 of the stars and before the search. Condition 4 was added after 50 of these 160 were run again, where cut-up strong orbits passed the shuffled test, and before any result of the other stars was looked at.

768 stars pass; 32 more passed only after a longer wave had been removed. We dropped these 32: only 6 of the 17 that OGLE-III can test repeat. The cut at 1,000 days was made after we saw that longer candidates repeat less often in OGLE-III (42 of 53) and in the overtone.

## Controls
- **Shuffled seasons.** Whole seasons moved to other years, three draws for each star. In the 9,101 stars without a candidate 23, 27 and 29 cases pass below 1,000 days (3, 3, 7 below 480 days). Of these 79 passes, 68 have a strength below 100, as do 275 of the 591 stars. Stars with a candidate are left out, because pieces of a real orbit pass too.
- **Size instead of delay.** 8 cases below 1,000 days in stars without a candidate.
- **Planted orbits.** No wrong period in 600. Above 8 sigma 251 of 253 are found, with 1.01 of the planted size. Near two years the one-year alias of a period lies inside the same peak: 1 of 40 planted orbits of 593 to 965 days came back nearer to the alias.
- **Planted random walks** of the clock: 45 of 375 clearly visible ones pass: none below 480 days, 7 at 480 to 1,000 days, the rest longer. In 855 real stars the delays vary, but not as one orbit.
- **Published orbits.** For 36 OGLE RR Lyrae stars of Hajdu et al. (2021) with short periods, 32 periods come back within 10%; for 14 fitted in full the sizes agree (ratio 1.00, scatter 0.03).
- **Separate programs.** One, by a separate AI agent, found the same period in 77 of 78 random candidates below 1,000 days, without being given it. `timing.py` did so in all 70 random ones it was run on; in two of them it gives a strength below 40 (33 and 26).

## Checks not used in the search
| Data | below 1,000 days | 1,000 to 2,000 days |
| --- | --- | --- |
| OGLE-III, stars where 5 sigma or more is expected | 129 of 130 repeat | 42 of 53 |
| OGLE-III, all together | 0.98 ± 0.01 of the size (428 stars) | 0.90 ± 0.03 (122) |
| V band of OGLE-IV, all together | 0.93 ± 0.01 (421) | 0.91 ± 0.02 (113) |
| First overtone, same delay in seconds | 54 of 54; 0.98 ± 0.03 | 25 of 28; 0.74 ± 0.10 |
| Gaia DR4, all together | 0.96 ± 0.03 (466) | 0.81 ± 0.06 (151) |

With random phases 15% of the 130 stars would repeat in OGLE-III if the period were held fixed; the test lets the period move by up to 3 sigma, and then about 27% would (separate code). The one failure is OGLE-BLG-DSCT-05341 (181 s, in OGLE-III 77 ± 26 s).
Gaia: 466 of the 591. The others have no Gaia DR4 star within 0.5 arcsec, fewer than 12 clean visits or too large an error, or lie in parts of the sky that we keep closed for another study.
The Gaia test was written down before any Gaia light curve of these stars was opened. Its reason: 123 of the 591 periods lie near one year, and OGLE-III has the same yearly gaps as OGLE-IV. It was to pass if these stars gave 0.8 to 1.2 of the delay; they give 0.97 ± 0.06 (101 stars). Errors of the averages come from drawing the stars again; formal ones are about half as large.

## Not understood, not claimed
- Sizes in V are 7% smaller than in I. Taking the strongest signals makes sizes slightly too large, but that does not explain all of it. Sizes may be off by about 5%.
- Gaia shows 0.07 ± 0.03 of the delay a quarter turn late.
- Masses of the partners as a group. They hang on the assumed mass of the pulsating stars, and a test on Kepler stars that we fixed in advance failed.
- How common such orbits are.
- Lead star: 709 to 710 days, 492 to 499 light-seconds, eccentricity 0.24 to 0.25, mass function 0.254 to 0.264 Suns in four separate fits. A round orbit gives 464 s. Above that, OGLE-IV leaves more scatter than the errors (chi-square 173 for 78 groups of nights).
- OGLE-BLG-DSCT-01045 (in `stars_long.csv`, 1,175 to 1,180 days) is the only one of our stars in Gaia DR4's table of two-body orbits: 1,157 ± 64 days.

## Data
OGLE Collection of Variable Stars: Pietrukowicz et al. 2020 (arXiv:2103.10436), Soszynski et al. 2021 (arXiv:2111.03072); OGLE-IV: Udalski et al. 2015 (Acta Astron. 65, 1); OGLE-III: Udalski et al. 2008 (Acta Astron. 58, 69). Gaia DR4: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO).
