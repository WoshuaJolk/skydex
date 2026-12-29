# Files for the recount of falls and rises around white dwarfs

`python3 recount.py` works out the numbers of the entry again in about half a minute. It needs plain Python 3 and nothing else. The chances by lot are exact, not drawn. The invented fades are drawn 200 times, so they differ by a few in 100 from the numbers in the entry, which rest on 400 tries.

- `visits.csv`: the light of each star at each visit of WISE at 3.4 µm, in millijansky. A visit has at least 6 good exposures; a gap of more than 30 days begins a new one. `error_a_mJy` comes from the errors of the exposures, `error_b_mJy` from their scatter. The columns `corrected_...` have NASA's correction for the slow drift of the camera in them. Rules for a good exposure are those of the paper: within 5 arcseconds of the star, no artifact flag at 3.4 µm, no moonlight, more than 5 degrees from the South Atlantic Anomaly, `qi_fact` above 0.5 and `qual_frame` above 5.
- `stars.csv`: the 52 stars. Places and motions are Gaia's, for 2016. `gas` and `close_neighbor` are from table 1 of the paper; 0420+520 isn't in that table. `largest_change_in_errors` is ours, `the_same_in_the_paper` is from the same table.
- `invented_stars.py`: two trials with invented stars, needs numpy and scipy. Results below.

The program doesn't work out again: the way from the single exposures to the visits, two of the six readings of the error (errors of the exposures and larger of both, each with the drift taken out), and the counts by gas and by close neighbor.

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

`python3 invented_stars.py fade`. How many of 100 sets show the fade if each star counts once, for three tests: number of falling stars, ranks, weighted mean slope. The mark is a false alarm in at most about 1 of 100. 23 visits run from 2010 to 2024, 21 visits from 2014 to 2024. A shift of WISE's own scale between 2010 and 2014 isn't in here.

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
