# Files for the common change of dusty white dwarfs, and for the recount of falls and rises

`python3 recount.py` works out the numbers of the entry again in about half a minute. It needs plain Python 3 and nothing else. First comes the average of the 38 stars, then the count. The chances by lot are exact, not drawn. The invented fades are drawn 200 times, so they differ by a few in 100 from the numbers in the entry, which rest on 400 tries.

- `ten_years.csv`: the 38 stars of the average. `change_percent` is the change of all light at 3.4 µm in ten years, as a share of the star's average light, from a straight line through its visits since the end of 2013, after the common drift of the ordinary stars beside it was taken out. `error_percent` holds the star's own restlessness, `own_scatter_percent`, by which its visits scatter more than their errors allow. `sharp` means that the light of a single exposure is, in the middle, at least six times its error. `gas` and `close_neighbor` are as in `stars.csv`.
- `visits.csv`: the light of each star at each visit of WISE at 3.4 µm, in millijansky. A visit has at least 6 good exposures; a gap of more than 30 days begins a new one. `error_a_mJy` comes from the errors of the exposures, `error_b_mJy` from their scatter. The columns `corrected_...` have NASA's correction for the slow drift of the camera in them. Rules for a good exposure are those of the paper: within 5 arcseconds of the star, no artifact flag at 3.4 µm, no moonlight, more than 5 degrees from the South Atlantic Anomaly, `qi_fact` above 0.5 and `qual_frame` above 5.
- `stars.csv`: the 52 stars. Places and motions are Gaia's, for 2016. `gas` and `close_neighbor` are from table 1 of the paper; 0420+520 isn't in that table, so both are empty, and in the average it counts as a star without gas and without a close neighbor. `largest_change_in_errors` is ours, `the_same_in_the_paper` is from the same table. `magnitude` is the middle of all single exposures at 3.4 µm.
- `invented_stars.py`: two trials with invented stars, needs numpy and scipy. Results below.

The program doesn't work out again: the tests on ordinary stars and the ten-year changes of the single stars, the way from the single exposures to the visits, and the counts by gas and by close neighbor.

## The average of 38 stars: rules and tests

Plan and program were fixed on 29 December 2026 at 08:21 UTC. The tests ran at 08:26, and the changes were opened once, at 08:35.

- Only exposures from the end of 2013 on, and only stars brighter than magnitude 16.0, dusty and ordinary ones. At least 8 visits.
- For each dusty star up to 25 ordinary stars within 12 arcminutes and one magnitude, without close neighbors, at least 8 of them. For each visit the middle of their light, each as a share of its own, is taken out.
- A star's weight in the average is 1 / (its error squared + the real difference between stars squared). The difference, about 10%, is the value that fits the 38 stars best. The error of the average is the larger of two: from this fit (1.87%) and from drawing whole stars by lot (1.86%).
- Words fixed before: beyond three errors "these disks fade, all in all" or "they got brighter", two to three errors "a hint, no more", else "no common change seen".

| Test | Mark | Result |
|---|---|---|
| 4,000 groups of ordinary stars, one for each dusty star: beyond two errors | at most 8 of 100 | 4.3 |
| Planted fade of 6% found (5.6% would show in 80 of 100) | at least 80 of 100, middle within 1% | 87; middle -5.8% |
| Fainter half against brighter half of the ordinary stars | within 1% | 0.0 ± 0.1% |
| Redder half against bluer half | within 1% | 0.0 ± 0.1% |

The last two are repeats and no tests, because these same stars had set the cut at magnitude 16. A planted 5% was found in 69 of 100 cases.

## The first try, which failed

It joined the pictures of 2010 and 2011 with the later ones and used all magnitudes. It had 1,110 ordinary stars and planted a fade of 5%.

| Test | Mark | Result |
|---|---|---|
| Groups of ordinary stars beyond two errors | at most 8 of 100 | **missed:** 8.2 |
| Fainter against brighter stars | within 1% | **missed:** 3.5 ± 0.2% |
| Redder against bluer stars | within 1% | passed: 0.6 ± 0.1% |
| Planted fade of 5% found | at least 80 of 100 | passed: 93 |

So it ended there. The program had read the light of the dusty stars only with directions hidden by lot, to learn how sharply a fade could be seen.

Apparent change of ordinary stars in ten years:

| Magnitude at 3.4 µm | Stars | All visits | Without 2010 and 2011 |
|---|--:|--:|--:|
| 13.0 to 13.5 | 29 | -1.4 ± 0.2% | -2.3 ± 0.2% |
| 13.5 to 14.0 | 49 | -1.3 ± 0.2% | -2.6 ± 0.2% |
| 14.0 to 14.5 | 105 | -1.2 ± 0.1% | -2.5 ± 0.2% |
| 14.5 to 15.0 | 172 | -0.8 ± 0.2% | -2.4 ± 0.2% |
| 15.0 to 15.5 | 212 | -0.1 ± 0.2% | -2.4 ± 0.3% |
| 15.5 to 16.0 | 253 | +1.8 ± 0.3% | -1.7 ± 0.3% |
| 16.0 to 16.5 | 218 | +8.3 ± 0.4% | +0.4 ± 0.5% |
| 16.5 to 17.0 | 43 | +19.8 ± 1.3% | +3.7 ± 1.4% |

In the last three rows the last column rests on 251, 193 and 36 stars. Groups of fewer than 15 stars are left out.

How much the fainter stars of a field rise against its brighter ones in ten years:

| Magnitude of the fainter star | All visits | Without 2010 and 2011 |
|---|--:|--:|
| brighter than 14.5 | 0.0 ± 0.2% | -0.2 ± 0.2% |
| 14.5 to 15.0 | +1.0 ± 0.3% | +0.3 ± 0.4% |
| 15.0 to 15.5 | +1.5 ± 0.3% | +0.5 ± 0.4% |
| 15.5 to 16.0 | +2.4 ± 0.4% | -0.1 ± 0.5% |
| 16.0 to 16.5 | +7.8 ± 0.4% | +2.3 ± 0.5% |
| 16.5 and fainter | +15.9 ± 1.0% | +6.1 ± 1.6% |

NASA's guide gives two reasons why faint stars come out slightly too bright in the later lists. A star near the limit is listed only when it happens to look bright. And the software behind the early list treated brighter neighbors wrongly. We repaired one thing at a time. Early exposures thrown away that the later list would have lost: the 3.5% becomes 2.4 to 3.3. Early exposures from lists that search for the star anew each time, as the later one does: 2.3 ± 0.2. So we know only part of the cause.

## Trial 1: stars that only wander, without a direction

`python3 invented_stars.py wander`. 51 invented stars, 1,500 sets for each line. "As far" is the share of sets whose skew lies at least as far from zero as the paper's -0.38. The last column is how much the skew moves if one star is left out; in the paper it is 0.31. In the six lines from 0.26 to 0.36 chance reaches the paper's skew in 22 to 33 of 100 sets.

| Share restless | Usual change | Error of a visit | Memory, in visits | Pairs beyond 3 errors | As far, of 100 | Moves by |
|--:|--:|--:|--:|--:|--:|--:|
| 35 of 100 | 15% | 5% | 1 | 1635 | 3 | 0.17 |
| 35 of 100 | 15% | 5% | 4 | 1435 | 23 | 0.30 |
| 35 of 100 | 20% | 5% | 10 | 1498 | 33 | 0.36 |
| 35 of 100 | 20% | 5% | lasting | 1211 | 45 | 0.49 |
| 60 of 100 | 12% | 5% | 1 | 2239 | 1 | 0.13 |
| 60 of 100 | 12% | 5% | 4 | 1933 | 15 | 0.23 |
| 60 of 100 | 12% | 5% | 10 | 1494 | 31 | 0.34 |
| 100 of 100 | 10% | 5% | 2 | 2932 | 2 | 0.13 |
| 100 of 100 | 10% | 5% | 4 | 2630 | 9 | 0.18 |
| 100 of 100 | 10% | 5% | 10 | 1994 | 24 | 0.26 |
| 35 of 100 | 15% | 7% | 1 | 1194 | 6 | 0.20 |
| 35 of 100 | 15% | 7% | 4 | 1030 | 29 | 0.37 |
| 35 of 100 | 20% | 7% | 10 | 1084 | 39 | 0.44 |
| 35 of 100 | 20% | 7% | lasting | 850 | 51 | 0.61 |
| 60 of 100 | 12% | 7% | 1 | 1563 | 3 | 0.16 |
| 60 of 100 | 12% | 7% | 4 | 1314 | 22 | 0.29 |
| 60 of 100 | 12% | 7% | 10 | 989 | 38 | 0.44 |
| 100 of 100 | 10% | 7% | 2 | 1950 | 6 | 0.17 |
| 100 of 100 | 10% | 7% | 4 | 1717 | 16 | 0.23 |
| 100 of 100 | 10% | 7% | 10 | 1247 | 33 | 0.35 |

## Trial 2: all stars fade alike

`python3 invented_stars.py fade`. How many of 100 sets show the fade if each star counts once, for three tests: number of falling stars, ranks, weighted mean slope. The mark is a false alarm in at most about 1 of 100. 23 visits run from 2010 to 2024, 21 visits from 2014 to 2024. A shift of WISE's own scale between 2010 and 2014 isn't in here. For faint stars there is one, see the first try above.

| Visits | Stars | Share restless | No fade | 5% in ten years | 8% in ten years |
|--:|--:|--:|--:|--:|--:|
| 23 | 51 | 35 of 100 | 0, 1, 1 | 92, 87, 94 | 100, 99, 100 |
| 23 | 51 | 60 of 100 | 0, 1, 1 | 83, 82, 87 | 99, 99, 100 |
| 23 | 41 | 35 of 100 | 0, 1, 1 | 82, 77, 90 | 99, 96, 100 |
| 23 | 41 | 60 of 100 | 0, 1, 1 | 69, 69, 80 | 97, 96, 99 |
| 21 | 51 | 35 of 100 | 0, 1, 1 | 72, 70, 76 | 98, 95, 98 |
| 21 | 51 | 60 of 100 | 0, 1, 2 | 59, 61, 64 | 95, 93, 95 |
| 21 | 41 | 35 of 100 | 0, 1, 1 | 59, 58, 67 | 93, 88, 94 |
| 21 | 41 | 60 of 100 | 0, 1, 1 | 46, 48, 52 | 86, 84, 89 |

Credit: WISE and NEOWISE, projects of the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA; single exposures from NASA's Infrared Science Archive. Stars, falls, rises and table 1: Noor, Farihi and Kenyon 2026 (arXiv 2609.34868v2). Places: Gaia, by way of Gentile Fusillo and others 2021. Our tables: CC BY 4.0.
