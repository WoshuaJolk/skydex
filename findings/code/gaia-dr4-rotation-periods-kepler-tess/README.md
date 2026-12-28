# Gaia DR4 rotation periods against Kepler and TESS

`check.py` prints the numbers on the page from the tables here (`uv run --with numpy python check.py`, a few seconds). These come from the whole Gaia table instead: 17,018,280 periods, 65% of them fainter than 16 (`g_unspotted`), and of 7,464,531 Gold rows 3,945,453 (53%) with `num_valid_segments` = 2 and 433,678 (6%) with 5 or more.

| File | What it is |
| :--- | :--- |
| `kepler_stars.csv` | 6,200 stars whose periods in McQuillan et al. 2014 and Santos et al. 2019/2021 agree within 10% and that have a Gaia DR4 period |
| `kepler_light_curves.csv` | 212 stars with a Gaia period under 20 days, drawn at random from three groups, and what Kepler's own light curves show (up to 4 quarters: 3, 5, 9, 14). Waves are given relative to Gaia's `mean_fit_amplitude` |
| `tess_draw1_*.csv`, `tess_draw2_*.csv` | 53,098 random stars, one random TESS light curve each: Gaia period and strongest TESS period |
| `tess_controls.csv` | 78 Kepler and 69 K2 stars with known rotation, same cuts, same test |
| `build_tables.py` | how the tables were made (needs the raw files) |
| `make_figure.py` | draws the figure |

Columns: `class` G, S, B = Gold, Silver, Bronze by the script of Distefano et al. 2026 (Gaia's table has no class column). `num_valid_segments` is Gaia's column. We read it as the number of segments whose period is within 20% of the published one with a false-alarm probability of at most 0.025, plus one if the whole series passes the same test; that gives the exact number in 90% of 109,580 rows (94% of the Gold ones).
`log10_fap_full_series` = last entry of `segments_rotation_period_fap`. `full_series_agrees` = 1 if the last entry of `segments_rotation_period` is within 5% of `best_rotation_period`. `tess_sectors` = number of TESS light curves the survey has for the star. `tess_signal_score` = `signal_score` of that light curve in the TESS table: how surely its period is a real signal and not an instrumental one, from 0 to 1; the TESS team accepts periods above 0.8.
`gaia_wave_mmag` = `mean_fit_amplitude` in thousandths of a magnitude (peak to peak). `list_wave_mmag` = size of the wave in Kepler (`Rper` of McQuillan et al.) or K2 (`Rvar` of Reinhold & Hekker), both close to peak to peak.

## How the TESS stars were drawn
Table 4 of the TESS All-Sky Rotation Survey (Zenodo 19917941) lists the strongest period of each of its 39 million light curves, whether or not the star was accepted as periodic. It comes in 596 blocks of mixed stars.
We read 82 blocks (draw 1: 80 at random, and 0 and 300 from a first look at the file) and later 30 others at random (draw 2), kept light curves with G 14 to 16 and TIC contamination ratio under 0.1, and joined them to Gaia rows with a period of 0.3 to 10 days and `mean_fit_amplitude` (peak to peak) of at least 0.01 mag.
The join uses the Gaia source number; the TESS table gives the DR3 number, so stars whose number changed in DR4 are missing. Stars of draw 1 were removed from draw 2. A star with many sectors is drawn more easily, so stars are weighted by 1 / `tess_sectors`.

Draw 1 blocks: 0 1 6 18 20 33 60 61 66 78 81 85 91 111 114 119 121 123 125 126 137 143 147 149 151 163 171 175 194 202 208 210 217 224 228 230 233 237 239 253 259 278 282 294 298 300 303 304 328 337 352 358 359 360 370 371 372 373 391 394 395 407 411 415 419 450 466 480 491 492 496 513 526 530 536 543 547 562 567 571 573 582
Draw 2 blocks: 10 42 47 56 75 94 130 134 166 183 188 218 235 236 287 297 316 321 325 347 403 446 481 509 522 533 551 563 580 588

## What was planned, what changed
- The 20% rule, the classes, the chance correction and the two agreeing Kepler lists were fixed before any comparison. The false-alarm limit of 1e-10 for Kepler was found on half of the sky and tested once on the other half (`check.py` prints both).
- The dependence on the number of segments was seen in draw 1. Before draw 2 was opened we wrote down that each share should come back within 2.5 of its errors, and that the TESS part would be dropped if fewer than 60% of the K2 rotators were found. All but one did: Gold with 3 segments gave 34%, then 39%, which is 2.7 errors of draw 2. The K2 share is 81%.
- In the pile-ups hardly any period is right, so chance there is taken from the same stars instead of from all stars.
- The shares by Gaia period, by the size of Gaia's wave and by the TESS team's score, and the 10% window for TESS, were added at the end; they were not planned. For shares by period or by wave, chance is taken from the TESS periods of all stars. Exchanging periods only between stars of similar period gives 52% (under 2 d) and 18% (2 to 10 d) for Gold, and 92% and 58% with 5 or more segments. That is too low, because right periods then fit one another: planted shares of 65% and 24% come back as 52% and 18% that way, and as 61% and 24% with all stars.
- With a count of 5 or more and a period of 5 to 10 d the share is about 49% (535 stars).
- Another good sign: a false-alarm probability under 1e-20 for the whole series, when its period is within 5% of the published one (over 95% beyond chance, 1,071 stars).
- The TESS team's score does not accept the TESS period in 52% of the Gold, 73% of the Silver and 69% of the Bronze stars; there at most 5% fit beyond chance. In known rotators it accepts it in 91% (Kepler) and 88% (K2). Where it accepts the period of a random Gold star, a third fit with 2 segments and 91% with 5 or more.
- Kepler stars outside the pile-ups: 90% of the Gaia periods under 5 days and about 30% of those from 10 to 20 days are not the star's.
- The two pile-ups at 31.8 and 46.8 days were noticed only when the figure was drawn. Counting them apart raises the estimate for all 6,200 stars from 78% to 82%.

## Another measurement
A separate AI agent that had not seen our result used draw 1 and also asked for a TESS wave of at least 30% of Gaia's size. It found 33 ± 2% (Gold), 11 ± 1% (Silver) and 16 ± 1% (Bronze) after correcting for what the test misses in Kepler rotators. With its own periods from other TESS light curves (TGLC, 1,196 stars) it found 49 ± 10%, 16 ± 8% and 21 ± 8%.

## Credits
Gaia DR4: ESA Gaia, DPAC (CC BY-NC 3.0 IGO). TESS periods: Boyle, Bouma & Mann 2026, arXiv:2603.05586, doi:10.5281/zenodo.19917941 (CC BY 4.0). Kepler periods: McQuillan, Mazeh & Aigrain 2014, ApJS 211, 24; Santos et al. 2019, ApJS 244, 21; Santos et al. 2021, ApJS 255, 17. K2 periods: Reinhold & Hekker 2020, A&A 635, A43. All lists through VizieR (CDS; Harvard mirror). Kepler light curves: NASA, from the public STScI copy on Amazon.
