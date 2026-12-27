# Files

`python3 numbers.py` recalculates the shares of planted mergers, both limits, the counts of the search and of the 49 candidates, and the pairs with calm clocks. It needs no packages. It starts from the tables and doesn't read any light curve.

**Not recalculated here:** the counts themselves, the clocks of the single pairs, the check with light before 2017 and after 2023, and the fits with a third star.

- `counts.csv`: three groups of pairs. "Quick look" counts the pairs that the first, coarse step flagged. The passes of the third group and of the growing orbits are there, too.
- `planted.csv`: practice pairs whose times we moved as if a merger were coming. Practice pairs are those whose number divided by 1,000 leaves 7. They are left out of the search and of all counts.
- `candidates.csv`: the 49 published pairs that lose at least 5 millionths of their period a year in one of the papers. `pair` is the number in OGLE-BLG-ECL. The first ten rows are the ones chosen beforehand. `growth_days_per_year2` is how much the shrinking itself grows. `growth_by_V1309_way` and `growth_by_theory` say how much it should. **`years_left_...` are no forecasts.** The first stretches today's change in a straight line, the second is V1309 Scorpii's formula. Both count from March 2013. `extra_scatter_orbits`: how much the clock wanders. A clock is calm up to 0.01. `why`: what decided.
- `growing_pairs.csv`: the control, 50 published pairs whose orbits grow, with the sign turned.

**The rule of the search in full**
1. Quick look: the time is straightened with V1309 Scorpii's law, period = constant times exp(15.29 days / (time - end)), for 100 to 400 trial years. Flagged: the fold is at least 1.03 times better than for a steady orbit and for all slow changes.
2. Full look: the clock is read season by season. Pass: the law fits with at most 0.03 orbits of extra scatter, beats even shrinking by at least 25 in chi-square, and the year is not too late.
3. Odd and even nights: each half passes, and the merger years agree within 10% of the years left.
4. Three more checks for a name: no neighbor within 5 arcseconds shows the same change, every season has the shape of a pair, and a third star would have to weigh at least 3 Suns to explain the change as well. No pair came that far.
5. Mirror: the same for orbits that grow.

**The rule for the 49 in full.** "Yes": it shrinks by at least 5 millionths of its period a year, the growth of the shrinking is at least 5 errors, and lies within a factor of 3.2 of theory's formula. "Not on the way": it shrinks too slowly, or the growth lies more than 3 errors below V1309's way or above 3.2 times theory. Everything else and fewer than 10 seasons: "can't tell".

**The third stars.** For 299145 the misfit is 1.4 with a third star, 31 with the formula from theory and 36 with V1309's way. It uses five more free numbers than the formula. The misfit looks that small partly because the error bars were widened until a simple bent curve fitted. For 161150 it is 4 against 140 for the formula. Both comparisons were made after the result.

**What went wrong.** In the candidates' run one program stopped with a calculation error at the fifth pair. We repaired it and changed no rule. Two steps with the second program had been left out and were added. Four of the 39 pairs outside the ten had been looked at too early. They are judged by the same rule, and none is a "yes".

**The picture** shows 900 measurements of one ordinary pair from OGLE's list. The merger in it is invented.

Data: OGLE Collection of Variable Stars (Soszyński and others 2026, arXiv 2611.25024). Names and published rates of the candidates: Pietrukowicz and others 2017, Hong and others 2022 and 2024. V1309 Scorpii's light: Tylenda and others 2011. Our tables and text: CC BY 4.0. Program: Apache 2.0.
