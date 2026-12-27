# Kepler pulsation clocks and Gaia DR4 orbits: what each file is, and details left out of the page

| file | content |
|---|---|
| `stars.csv` | the 339 orbits (337 stars) of Murphy et al. 2018, with Gaia DR4 position, motion, parallax and Gaia's own parallax correction |
| `gaia_orbits.csv` | the 230 pairs of a Kepler orbit and a Gaia DR4 orbit (227 stars) within 1.5 arcsec; sizes only where the period agrees by the full rule below |
| `visit_fits.csv` | results of two separately written fits (A and B) to the Gaia positions visit by visit, held close to the Kepler orbit (its period, shape and timing) |
| `dr3_parallax.csv` | Gaia DR3 parallax and its published correction (Lindegren et al. 2021) for 115 of the stars |
| `check.py` | recomputes the numbers of the page from these tables (about a minute) |
| `make_figure.py` | draws the figure |

**Columns.** `clock_size_s` is a1 sin i / c in light-seconds from Kepler, the size along our line of sight; the tilt i comes from Gaia. `clock_omega_deg` and `orbit_omega_deg` are the direction of the long axis of the orbit. `pulsators` is 2 when both stars pulsate. `star_mass` is from Berger et al. 2020; 16 orbits have none and get 1.75 Suns. `gaia_correction` is what Gaia's own table (`tentative_parallax_bias`) says should be added, in milliarcseconds. `orbit_size_mas` is the semi-major axis of the wobble; `corr_...` are the correlations between parallax, size and inclination. In `visit_fits.csv`, `ratio` is Gaia size / clock size with the raw parallax, `orbit_gain` the drop in chi-square when the orbit is added, `clock_misfit` the chi-square against the Kepler values. `partner_mass` assumes `star_mass`; values of several Suns and more belong to nearly face-on fits without a usable tilt and mean nothing. Speeds are relative to a circular path around the Galaxy (Sun's motion of Schoenrich et al. 2010; 233 km/s at 8.18 kpc).

The abstract of Murphy et al. 2018 counts 341 binaries; the two orbit tables at VizieR, used here, hold 315 + 24 = 339 rows.

The visit-by-visit positions are in ESA's public epoch astrometry files for DR4. They are not attached, so the two fits themselves cannot be repeated from this folder.

## Periods
| rule | pairs | stars | pairs dealt out at random |
|---|---|---|---|
| within 5% | 181 of 230 | 180 of 227 | 3.8% |
| within 5%, or within 5 times the combined errors | 219 of 230 | 218 of 227 | 15.9% |

- The second rule is loose. Of the 38 pairs that pass only by it, 27 differ by more than 10% and 12 by more than 20%, for example KIC 8560996 (1743 against 4632 +- 1392 days). 28 of the 38 are within 3 times the errors, 10 are not. They count as "not excluded", no more. The parallax offset does not depend on them (next table).
- 11 pairs fail both rules. In two of them (KIC 5857714 and 8264588) Kepler timed two orbits of the same star, and Gaia saw the inner one, which agrees; the failing pair is the outer one. In the other nine stars the periods differ by 6 to 31%, more than 5 times the errors. KIC 4372410 has the same eccentricity in both (0.600 and 0.594) but 1093 against 1429 days. So some of the published period errors are too small; we did not look for the cause.
- The shapes agree as well. For the 89 pairs with periods within 5%, eccentricity above 0.2 and a Gaia error below 0.15, the eccentricities differ by 0.041 in the median (0.176 when dealt out at random), as the errors predict (0.97 times). The long axes point the same way: within 20 degrees in 85% of 82 orbits (25% at random; half turns ignored).
- At positions shifted by one arcminute there is no match at all (not in `check.py`).

## Parallax offset, by method (milliarcseconds, to be added to the raw DR4 parallax)
| method | stars | offset |
|---|---|---|
| table orbits, size error below 15% | 86 | 0.071 +- 0.007 |
| the same, periods within 5% only | 78 | 0.068 +- 0.007 |
| table orbits, size error below 8% | 65 | 0.061 +- 0.006 |
| table orbits, size error below 5% | 33 | 0.055 +- 0.007 |
| table orbits, no error cut | 131 | 0.069 +- 0.007 |
| the same, periods within 5% only | 108 | 0.067 +- 0.007 |
| visit by visit, fit A | 93 | 0.059 +- 0.005 |
| visit by visit, fit B | 91 | 0.065 +- 0.005 |
| separate AI agent, own code, table orbits | 115 | 0.066 +- 0.006 |
| Gaia's own correction, same stars | | 0.054 |

Fit A includes 8 stars and fit B 7 stars that have no orbit in Gaia's tables.

- A fixed addition fits better than a fixed stretch of all parallaxes, by 12 to 17 in log-likelihood for the larger samples. With both free, the addition is 0.071 to 0.089 and the stretch 0.97 to 0.98.
- **Periods below 500 days give 0.10 to 0.12 in all methods, longer ones 0.055 to 0.065.** With the table orbits the difference is 0.05 +- 0.02, about 3 times its error. This split was made after seeing the data. Weak orbits, whose size is easily overestimated, may explain part of it, but the eight short-period stars with size errors below 8% still give 0.09 +- 0.02 (below 5% only three are left, too few to tell). We do not know the reason.
- **Gaia DR3 asks for less.** The separate AI agent raised this. DR3 parallaxes with their published correction are larger than the raw DR4 ones by 0.037 +- 0.004 for its 115 stars, and by 0.045 +- 0.004 for the 62 whose DR3 fit was better (ruwe below 1.4). DR3 ignored the orbits, which disturbs its parallaxes, so this does not decide the matter. But it lies below all our values.
- The light of a partner always shrinks the wobble, so ignoring it can only make the offset too small. If all partners were ordinary stars, the offset of the separate agent would rise from 0.066 to 0.071. For white dwarfs the effect is negligible.
- The sizes scatter by 4 to 5% more than the errors say. This is included in the fits, not explained.
- Heavier partners shine and shrink the wobble, as they must: median ratio 0.98 for 0.6 to 0.8 Suns, 0.85 for 0.8 to 1.1, 0.63 above 1.1.

## Speeds
All stars with one pulsating star, a period of 150 to 1,500 days and a measured distance, with or without a Gaia orbit. Round: eccentricity below 0.25. Stretched: above 0.3. Light partner: below 0.65 Suns if the orbit is seen edge-on, which is the smallest mass the clock allows.

| comparison | stars | medians (km/s) | ratio (95% range) |
|---|---|---|---|
| round against stretched, light partners in both | 102 / 49 | 37.7 / 18.8 | 2.0 (1.3 to 3.2) |
| round with light partner against all stretched | 102 / 85 | 37.7 / 14.0 | 2.7 (2.0 to 3.7) |
| the second row, test fixed before looking | 23 / 27 | 34.6 / 10.7 | 3.2 (2.1 to 5.4) |
| the third row with light partners in both (not planned) | 23 / 13 | 34.6 / 10.0 | 3.5 (1.3 to 5.4) |
| first row without the published fast stars | 100 / 48 | 37.5 / 18.4 | 2.0 (1.3 to 3.2) |
| second row without the published fast stars | 100 / 84 | 37.5 / 13.9 | 2.7 (2.0 to 3.6) |
| round orbits, light against heavier partners | 102 / 17 | 37.7 / 17.8 | 2.1 (1.1 to 2.7) |

- The first row compares like with like. The 36 stretched orbits with heavier partners are slower still (median 11.0 km/s), which raises 2.0 to 2.7.
- The 17 round orbits with heavier partners do not differ clearly from the stretched ones (chance 0.09).
- The published fast stars (Dholakia et al. 2025) are KIC 8500899 and 11754974 (round), 4243984 (stretched, 62 km/s) and 6861400, whose period of 2,382 days keeps it out of all samples.
- The effect was first seen in the stars with a Gaia table orbit; the third row is the rest of the sample, for which the test was written down before looking. Our first program gave 34.8 and 12.5 km/s for it.
- Matched in distance and stellar mass, the first three rows give 2.4, 2.7 and 2.9. The separate AI agent found 36.8 against 13.8 km/s for the second row, and 2.0 to 2.5 when matched.
- With group labels shuffled, a chance below 1% comes up in about 1% of trials, as it should.

## Tests of white dwarf partners that failed
The first was written down before any star was matched with Gaia. The second was suggested by the masses of the stars with a Gaia table orbit, and written down before the masses of the other stars were looked at.
1. Partners of 0.45 to 0.75 Suns should be more common in round orbits (eccentricity below 0.2) than in stretched ones (above 0.3). Found: 38 of 93 against 32 of 92, chance 0.24 (one-sided; a recount with slightly different masses gives 38 of 94 against 31 of 92, chance 0.21).
2. In stars without a Gaia table orbit, partner masses in round orbits should follow the relation between white dwarf mass and period expected after mass transfer (Rappaport et al. 1995). Found: 1 of 5 stars within 0.06 Suns of it. Three of the five turned out to be face-on orbits whose mass had hit the upper limit of our solver, a fault noticed only afterwards. The two that remain cannot decide anything.
