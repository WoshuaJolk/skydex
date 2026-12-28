# Third stars claimed from eclipse timing, against Gaia DR4: what each file is, and details left out of the page

| file | content |
|---|---|
| `claims.csv` | the 141 published timing orbits, with Gaia DR4 position, brightness and parallax |
| `visits_1.csv`, `visits_2.csv` | 11,017 Gaia DR4 positions of these stars, one per visit, made from ESA's public epoch astrometry (only CCDs used by Gaia's own solution, at least 3 per visit; weighted mean, errors enlarged where the CCDs disagree) |
| `results.csv` | result of the registered test for each star, by our first program (looser cuts: 11,661 visits) |
| `controls.csv` | the same test for 260 Kepler eclipsing pairs without a claim, each with the claim of another star |
| `check.py` | counts of the page; date-and-shape test; limits for the 20 excluded orbits, written separately from the first program (2 to 6 minutes) |
| `free_orbit.py` | separately written second version of the registered test (about 5 minutes with 4 processes) |
| `make_figure.py` | draws the figure (needs matplotlib and pillow too) |

**Columns.** `aAB_sini_Rsun`: size of the orbit of the pair along our line of sight, from the timing, in solar radii. `kind`: `ltte` = the light arrives early and late; `dyn` = the third star also pulls visibly on the pair, which gives the masses (`aAB_Rsun`). `e2`, `omega2_deg`, `tau2_mjd`: eccentricity, direction of the long axis and date of closest approach. `mAB`, `mC`: masses of the pair and of the third star. `gain_...`: drop in chi-square when an orbit is added to position, motion and parallax. `smallest_motion_dark_mas`: orbit seen edge-on with a third star that gives no light. `predicted_low_mas` to `predicted_high_mas`: 90% range over random tilts and uncertain masses, for a dark and for a normal third star. `largest_allowed_mas`: 3-sigma limit. `pair_light_share`: least part of the light in Gaia's window that must come from the pair, from the depth of the light changes in Gaia's own photometry.

## The claims
Borkovits et al. 2025 (65), Borkovits et al. 2016 where the 2025 paper does not treat the star (6), Borkovits et al. 2026 (66), Hajdu et al. 2019 (4). Grade 1, 2, 3 is the authors' own (most certain, less certain, very uncertain); for Hajdu et al., 1 = their best sample, 2 = the rest. Only claims whose motion Gaia should see well were kept, by a written rule that uses the claim, the brightness and the distance, not the visits. Claims that the authors have withdrawn, or that belong to a background star, are not counted. The shortest-period orbit was taken when two are given.

## The registered test
Its rules were written down before this fit, but after a first round, with a slightly different test, on 108 of the 141 stars. The other 33 stars were opened only afterwards: 10 seen, 7 excluded, 5 may hide, 10 undecided, 1 with another size.

A star counts as **seen** if an orbit near the claimed period (within 10% or 3 errors) gains more than the 99% value of the unclaimed pairs without a Gaia DR4 orbit (234), no other period is better by 9, and the size is between 0.7 and 1.3 times the predicted range. It is **excluded** if it is not seen, at least 95% of the predicted sizes, for a dark and for a normal third star, are above the limit, and published orbits added to the star's own visits are almost never missed. **May hide**: only the dark case is excluded. **Undecided**: the rest.

| grade | claims | seen | excluded | may hide | undecided | other size or period |
|---|---|---|---|---|---|---|
| 1 | 60 | 47 | 3 | 6 | 3 | 1 |
| 2 | 36 | 21 | 6 | 4 | 4 | 1 |
| 3 | 45 | 8 | 11 | 4 | 21 | 1 |

- **A control missed its limit.** Claims dealt to other stars pass in 5.2% of cases (95% range 3.7 to 6.9% if other stars had been drawn). We had written down that the test falls if this exceeds 5%. It did so in an earlier round too (7.1%, other list of claims). Most of these stars do move, so another star's claim fits now and then. The date-and-shape test was added after that and is not a registered one: 1.4% of dealt claims pass both, and 72 stars.
- The limit of 234 rests on 245 pairs, so it is uncertain (103 to 973). With these extremes the number of stars seen runs from 83 to 59; the 20 excluded stay the same.
- One unclaimed pair of 260 passes with its borrowed claim (KIC 2851474). It has an orbit in Gaia's own tables.
- Of seven claimed triples proven in other ways, six are seen. KIC 7289157 is missed by the registered test and passes the second one.
- 68 of the 76 seen have an orbit in Gaia's own DR4 tables with the same period within 10%.
- `free_orbit.py` repeats the test from the attached visits: the same 76 stars are seen, plus TIC 389966320 (gain 346 there, 204 in the first program, limit 234), which we count as undecided. None of the 20 excluded is seen.

## The 20 excluded orbits (milliarcseconds)
Printed by `check.py`: demanded size (edge-on, dark third star), largest size allowed by either program, with other light, with free period and shape.

- **Clearest seven:** KIC 10724533, 6615041, 3936357, 2708156 (UZ Lyr), TIC 284800646, 353990339, 357034252. The demanded motion, multiplied by `pair_light_share`, stays above the limit of both programs, and Gaia's own light repeats at the published eclipse period, so it is the right star (six agree within 11 parts in a million; for TIC 353990339 the period in Gaia's years is longer by 18 parts in a million). TIC 230002837 passes the first condition, but Gaia caught only two of its eclipses, so the second is not shown.
- KIC 10724533 was measured with four programs, written separately by AI agents: limits 0.069, 0.070, 0.074 and 0.080 against 0.928 demanded.
- **A third star that shines** can cancel the motion of the pair at special tilts. For each of the seven the chance is below 5% in the most generous of several light models, and at most 2.2% in the others (random tilts).
- **Period and shape set free** (period within 30%, eccentricity 0 to 0.9): of the seven, KIC 6615041 stays clearly excluded (0.10 against 0.21 demanded), KIC 10724533 (0.78 against 0.93) and TIC 284800646 (0.40 against 0.44) only narrowly, the other four not. Of the other 13, TIC 230002837, TIC 230083136 and TIC 359629786 stay excluded if no other light is mixed in, the other ten not.
- **Planted orbits.** Our first program added the published orbit to each star's own visits at random tilts, 60 times with a dark and 60 times with an ordinary third star: 2,400 trials for the 20 stars. Two would have been called excluded (one each for TIC 353990339 and TIC 359629786, both with an ordinary third star). A separately written repeat of all 2,400 trials gave three, again only with an ordinary third star. `check.py` repeats 20 trials per star with a dark third star; none is missed.
- KIC 7518816 is not quiet: its positions scatter more than their errors (ruwe 1.47) and prefer a period near 96 days. Only the claimed orbit is excluded. The two OGLE stars are faint and weak cases.
- 17 of the 20 have eclipse periods below one day, and their clock swings are small (median 103 seconds against 265 for the stars seen). We noticed this afterwards. We tested whether changes of the light curve's shape explain the swings of the excluded Kepler stars; the result did not support it. In KIC 10724533 the whole light curve shifts together.
- **UZ Lyr:** Borkovits et al. 2025 used the 2,142-day orbit together with a longer one that they call a mathematical model. Temelci 2026 (New Astronomy 125, 102533) prefers periods of about 15 and 168 years, which Gaia cannot test yet.
- **Gaia's velocities** of KIC 10724533 (31, one-visit values): outer swing -0.5 +- 0.8 km/s where 1.5 is expected. Too coarse to decide.
