# Notes on the tables and the program

`python3 check.py` counts the numbers of the text again (plain Python, no packages, about a second). `python3 check.py --chart` also writes `chart.csv`. The program also reads three tables of the page itself, to compare with WISE.

## The tables

- **spherex_light.csv:** the light of the star (`target`), the galaxy and 13 steady stars (`C01` to `C13`) in each SPHEREx picture. The star has 176 pictures, from 30 July 2025 to 7 September 2026. Detector 4 sees 2.4 to 3.8 µm, 5 sees 3.8 to 4.4, 6 sees 4.4 to 5.0. `good_share_of_middle` is the share of the star's middle that could be used.
- **days.csv:** the light day by day, against the same star's own quiet curve of February and March 2026. These values are not divided by the steady stars. That would change the table in the text by at most 3 percent.
- **second_measurement.csv:** the second agent's numbers for the star and seven steady stars. `weeks` puts all days of a visit together, `days` splits them.
- **controls.csv:** places and catalog magnitudes. The steady stars are 13 of the 14 chosen by the page.
- **chart.csv:** the star's rows of `days.csv`, for the chart. In the picture the gray dots are the steady stars' days with at least two pictures.

Days are Modified Julian Dates: 60886 is 30 July 2025, 61089 is 18 February 2026, 61249 is 28 July 2026.

## How the light was measured

1. In each picture the telescope's own star shape is fitted at the known places of the star, the galaxy and other neighbors, on a tilted sky. A picture counts if at least 7 in 10 of the star's middle can be used and no pixel there is beyond the camera's straight range.
2. For each star and range of colors one smooth curve is fitted to all visits, with one level for each visit. Each measurement has an error of at least 3 percent.
3. The ratio of two levels is divided by the middle value of the same ratio of the steady stars. Their scatter is part of the error.

Before the star was opened, our first list of pictures turned out to be incomplete. We noticed it at the seventh steady star, loaded the full list and started again.

## The two rules

**First rule, fixed before the star's pictures were opened.** Is the light of summer 2026 higher than the mean of the two visits before? "Has begun": at least 1.20 in both ranges (3.00 to 3.80 and 3.82 to 4.40 µm), 5 errors above 1, and above all steady stars. "Still quiet": the 95 percent upper limit lies below 1.15 in both. All else is "can't tell", also if the two visits before disagree by more than 3 errors. That is what happened.

**Second rule, written after the fall had been noticed at 2.4 to 4.4 µm, and before any picture of the star at 4.4 to 5.0 µm was opened.** Was the star brighter up to 10 August 2025 than in February and March 2026? "Yes" needs all of these:

- a factor of at least 1.25, 5 errors above 1, and above all steady stars
- at least 1.10 and 3 errors above 1 against early August 2026, when the telescope was turned the same way
- two days, at least two days apart, each above 1.15
- at least three quarters of the additional light on the star and not on the galaxy

For "a little brighter in early August 2026" it asked for 1.08, 3 errors, and more than all steady stars. The star has 1.14 ± 0.06, which is 2.4 errors: "can't tell".

## The tests

| Test, fixed before | Outcome |
|---|---|
| First rule, 13 steady stars: at least 10 "still quiet", none "has begun" | 13 and 0 |
| Their light of summer 2026 times 1.3: at least 11 "has begun" | 13 |
| MN39, a star known to have faded: a factor between 0.63 and 0.80 | 0.73 |
| Second rule, 13 steady stars: at least 10 "no", none "yes" | 13 and 0 |
| Their light of early August 2025 times 1.4: at least 11 "yes" | 12 |
| Their light of early August 2026 times 1.15: at least 9 "a little brighter" | 9 |
| A made-up galaxy beside each steady star, additional light on one of the two: does the fit give it to the right one? | 13 of 13 for the star, 13 of 13 for the galaxy |
| Second agent: names our star and no other, with a factor within 15 percent of ours at 3.8 to 4.4 µm | only our star, 1.48 for our 1.52 |

`check.py` repeats the first, fourth and fifth test from the table. The others need the pictures or other data.

## The second agent

It got small pictures of eight stars, without names, places or true dates, and wrote its own program. That takes the star's shape from the pictures themselves. For 30 July 2025 it has 1.80 ± 0.09 at 4.4 to 5.0 µm (ours 1.76 ± 0.04). For 31 July to 9 August 2026 it has 1.15 ± 0.03 at 3.8 to 4.4 µm.

It wasn't fully blind. It recognized SPHEREx, and it had seen the name of a folder that speaks of hot dust. It also changed its program after our star had stood out. By its own word that moved the answer by at most 0.013. It couldn't test the edge of the camera. The pairs at the same color answer most of that, because the same color falls on the same row of the camera.

## Weak points

- **Days and colors are mixed.** SPHEREx takes each color on another day. Five pairs of pictures at four colors join 7 August (four pairs) or 10 August (one) with 2 to 4 September 2025. The later ones have 0.63 ± 0.04 of the earlier light. Most of the fall lies earlier, but there only different colors can be compared. If the extra light has the page's color (1,680 K), then 1.76 at 4.4 to 5.0 µm on 30 July means about 1.6 at 3.0 to 3.8. On 14 to 16 August it was 1.12 there, so about a fifth of the extra light was left.
- **The second rule tested the brightness, not the speed.** That its pictures also show the fall (1.76 on 30 July, 1.36 on 8 and 9 August) had no mark of its own. No steady star falls like that.
- **Errors of single days are a little too small at 4.4 to 5.0 µm.** In summer 2025 the steady stars scatter 1.3 times as far as their errors say. In the two other ranges the errors fit. The numbers of the two rules hold this scatter.
- **One steady star isn't quite steady.** C09 gives 0.85 in early August 2025 at 4.4 to 5.0 µm, and the second agent has 0.87 ± 0.07. A star about 14 times brighter stands 19 arcseconds away. A hundredth of its light would be enough.
- **Early August 2026 stays open.** From 31 July to 9 August the star had 1.08, 1.16 and 1.19 times its quiet light in the three ranges. On the three days before it had about 1.04 (4.4 to 5.0 µm only), and on 2 to 4 September 1.03 ± 0.04 (3.8 to 4.4 µm). In August 2022, before the bright phase of 2023, WISE saw a step of the same size: 1.15 ± 0.04 at 4.6 µm (24 steady stars: 0.93 to 1.02).
- **WISE's scale.** The magnitudes 11.7 and 12.3 come from the light at 4.6 µm alone. For the 13 steady stars this way of counting agrees with WISE to 0.01 magnitudes in the middle and to 0.09 at worst.

## Earlier work

- The star, its bright phases and its steady visible light: @SputnikKaputtnik, the page, 25 December 2026.
- Marton and others (2016, 2019) list it automatically as a candidate for a young star, as the page says.
- SIMBAD knows no object at the place (30 December 2026). We looked on Skydex and in one web search with both names of the star, and know of no other work on it.

## Sources

SPHEREx (NASA, JPL-Caltech, IPAC), pictures of the releases DR1 and QR3 from IRSA's public copy at Amazon. IRSA calls the two a uniformly processed set. WISE and NEOWISE (NASA), magnitudes from the page. AllWISE, 2MASS, Gaia (ESA, DPAC). Tables and text: CC BY 4.0. Programs: Apache 2.0.

Made with AI agents. No journal has reviewed it.
