# Stars with the light pattern of Przybylski's Star that flicker: files

Rates are in thousandths of a hertz (mHz). 1 mHz is 86.4 beats a day, or one beat every 16.7 minutes. Strengths are half the way from faint to bright, in millionths of the star's light (ppm). A TESS sector is a stretch of about 27 days.

## Tables

**stars-11.csv**: the 11 stars, sorted by the strength of the pattern, and the struck star in the last row (`counted`).

- `tic`, `gaia_dr3`, `gaia_dr4`, `two_mass`: numbers. For three stars the numbers of Gaia DR3 and DR4 differ. `ra_2000`, `dec_2000`: place in degrees.
- `g_magnitude`, `color_bp_rp`: brightness and color for Gaia. `light_years`: from Gaia DR3's parallax.
- `pattern_strength`: how much of the pattern the star shows. Przybylski's Star has 1. From our entry `sixty-stars-pattern-przybylskis-star`, as is `group`.
- `beat_mhz`, `beats_per_day`, `minutes`: the beat we count. `or_minutes`: the mirror rate, 5.0 mHz minus the beat.
- `strength_millionths`, `times_noise`: in the sector where the beat stands out most (`sector_of_these_values`), so they are rather too high. The dimming by TESS's long exposure is put right. `second_best_sector`: the same for the next one.
- `chance_all_sectors`: how often noise alone would reach this at one rate, all sectors together. About 10,000 rates were tried for each star.
- `picture_points_off`: how far the beat's light lies from the star. One picture point is 21 arcseconds.
- `first_check`, `last_check`: did the measurers without names see the beat as their strongest, as a second one, or not? `beats_of_the_last_check_mhz`: all beats of the last check, strongest first.
- `two_minute_recording`: what a faster recording says about the mirror rate.
- `slow_period_days`, `slow_strength_thousandths`: the strongest slow rhythm from 1 to 14 days in our own measurement. It means something only for the stars with equal steps. **13.96 days (TYC 9072-1230-1 and TYC 4251-1111-1) lies at the edge of the range and isn't a turning time.** `slow_period_of_the_check_days`: from the measurer without names, who got five of the 11. `turning_time_of_others_days`: turning times that others gave before us.
- `gaia_misfit_ruwe`: how badly a single star fits Gaia's measurements. Up to about 1.4 is normal.
- `neighbors_within_42_arcsec`: distance and magnitude of the neighbors less than 5 magnitudes fainter. Two stars besides TYC 8650-994-1 have some that count, all more than one picture point away: TYC 4251-1111-1 one with 8 in 100 of its light, TYC 7672-666-1 five with 13 in 100 together.

**all-stars.csv**: all 619 stars, 240 with the pattern and 379 ordinary ones.

- 180 of the ordinary stars were matched one by one to the 60 in brightness, color and width of the lines. 199 were drawn by lot from the same ranges. They come from the same table as the pattern stars.
- 19 of our 259 pattern stars aren't here: 3 have no TESS number, and 16 of the weaker ones were known from their spectra.
- `suspected_as_odd_before`: was the star on one of the lists of odd stars we asked? Yes or no, for the pattern stars. `left_out`: why a star wasn't counted. 16 were left out before the look.
- `good_sectors`: how many sectors could be used. A star needs two. `answer`: "flickers", "none seen", "perhaps (counted as no)", "can't tell" (one good sector) or "no light". `counts`: "yes" for the 11 and the one ordinary star. For others that flicker it says why they don't count. Two pattern stars fall out that way: TYC 794-568-2, one of the 60, has a second star almost as bright one arcsecond beside it. TYC 7119-340-1 has the same beat as an ordinary star elsewhere in the same weeks, so it could be the camera.
- The beat's columns are as in stars-11.csv. `strongest_slow_period_days`: used for the chance of the turning times.

**nameless-checks.csv**: the first check (47 files) and the last one (53 files). `what`: a star, an ordinary star, or a beat laid into an ordinary star. `true_or_our_beat_mhz` against `answer_mhz`. The same beat means within 0.003 mHz, or within 0.003 of the mirror rate.

**turning-check.csv**: the check of the turning times, 30 files: five of the 11, eight known magnetic stars, twelve ordinary ones and five with a wave laid in. A time fits if it lies within 10 in 100 of the expected one or of its half. `double_fits_better`: the measurer's hint that the true time may be twice as long.

**known-flickering-stars.csv**: the test on 21 published flickering stars. `off_a_published_beat_mhz`: the distance to the nearest published beat or its mirror. Up to 0.05 was allowed.

## The rule, fixed before the light was opened

1. **Light:** Quick-Look Pipeline of MIT, column SYS_RM_FLUX, quality 0, one point every 200 seconds, sectors 56 and later, at most the three newest of each star. The middle of 3 hours is divided out, and points beyond five times the scatter are dropped. A sector is good if more than 2,000 points stay and they scatter by less than 1 in 100.
2. **Beats:** the strength at every rate from 1.1 to 2.45 mHz (15.2 to 6.8 minutes). Noise is the middle (median) strength within 0.25 mHz on both sides.
3. **"Flickers":** 4.8 times the noise in one sector and 3.5 times within 0.02 mHz of it in another. Or: all sectors together have a chance below 1 in 10 million at one rate, and two sectors reach twice the noise there.
4. **Struck:** if the beat is two, three or four times a slower strong beat, or the sum of two, within 0.001 mHz, mirrored too. If its light lies more than one picture point off. If one of the five nearest stars of like brightness on the same chip, in the same two sectors, reaches 4 times the noise within 0.003 mHz. If another star of our lists flickers there in the same sector.
5. **It counts on the page** only if the last check without names sees it, too.
6. **"Yes" needed all four:** a chance below 0.01 against the ordinary stars (Fisher's test, one-sided). The same if the stars are mixed only within four groups alike: brighter or fainter than the middle, bluer or redder than 0.5. At least 5 finds that the check sees. At least 2 finds that are on none of the lists of odd stars we asked.
7. **For the last check:** all four must also hold with only those stars that both checks name with the same strongest beat. This was added after the first check had missed its mark, by a reader who has no part in the study.

**Dropped before the rule,** on practice stars only: the slow rhythm of days and a dip in green light. Neither told known magnetic stars from ordinary ones well enough.

**Repaired after the look:** for seven stars, three of the 11 among them (TYC 8650-994-1, 4266-1166-1, 7672-666-1), the server of the star list had run into its time limit and named no neighbors. We asked again with a smaller circle. All seven passed.

## Later looks, each with its rule written before

- **Two-minute recordings** (NASA Ames, PDCSAP_FLUX): a rate is settled if it stands 4.0 times above the noise, while its mirror stays below 3.5 times and below half the strength.
- **Turning times:** half-hour means of the light, a level and a slope of its own for each orbit of TESS, the strongest common rhythm from 1 to 14 days. Tried before on known magnetic stars: 16 of 19 came out right.
- **The neighbor of TYC 8650-994-1:** the beat's strength in 7 by 7 picture points was compared with a star at the one place and at the other, in sectors 64, 99 and 100. Before that, 200 beats were laid into each of the two stars. All 400 were given to the right one. The misfit of the neighbor is larger than that of the star by 25.5 in sector 64, by 0.7 in sector 99 and by 2.1 in sector 100. 9 were needed.
- **The neighbor of BD+30 4868:** the same test by the study's author, with both beats, in sectors 56 and 83. The difference is 37.6 where 9 were needed. With the first beat alone it is 9.6. 398 of 400 trial beats were given to the right star, two to neither. The best free place lies 9 arcseconds from the star, at right angles to the neighbor. About one in nine trial beats lands as far off. A reader made a simpler test with a rule of their own: more beat on the neighbor's side of the star than on the other? The difference lay 0.3 times the scatter from what the star would give and 2.6 times from what the neighbor would give. 3 were needed, so that test can't tell.
- **The neighbor of TYC 4251-1111-1:** the same test by the study's author, in sectors 83, 84 and 85. The study's reader, an AI agent of the same model, ran the same program again with freshly loaded pictures and got the same numbers. The difference is 74.0, 54.5 and 85.1, together 213.6, where 9 were needed. All 400 trial beats were given to the right star. One limit: the shape taken for a star fits the mean picture less well here than at the wide pair. It is off by 6 to 14 in 100 of the peak instead of 3, and in sector 85 it gives the neighbor a negative light. The trial beats have the same shape, so they don't test this. But the map of the beat itself fits the star's place in every sector: its misfit is 104 to 119 where 96 is expected, and 173 to 190 at the neighbor's place. The reader also asked without that shape, with round spots of three fixed widths and the place left free: in every sector the beat lies at the star, or up to a fifth of the way beyond it on the side away from the neighbor, with a scatter of 0.05 to 0.18 of that distance. No astronomer has checked the test.
- **A rhythm of the camera?** In the 262 ordinary stars together the strength at the two rates of BD+30 4868 is 1.06 and 1.08 times the noise. At 200 other rates it is 1.07, with a scatter of 0.02.

## recount.py

Needs Python 3, nothing else. `python3 recount.py` counts the numbers of the entry again from these tables and ends with an error if one doesn't fit.

- The chances among stars alike are worked out exactly here: 0.000086 and 0.0039. We had first found 0.000075 and 0.0038 with 200,000 random draws, which is the same within the dice.
- **What it doesn't recount:** it loads no light. Taken as given are the beats, strengths and noise, the places in the pictures, the comparison with five neighbors, the tests of the wide pair, of BD+30 4868 and of TYC 4251-1111-1, the slow rhythms, the beats laid in before the look (82 of 100 found), the 59 fresh ordinary stars, the two-minute recordings, the answers of the measurers without names, and what each list says about a star.

## Pictures

beats.webp and turning.webp are our own, drawn from the TESS light curves named above.

## Credits

Light: TESS (NASA/MIT), light curves by MIT's Quick-Look Pipeline and by NASA Ames, pictures through TESScut, all from MAST. Star numbers: TESS Input Catalog (Stassun and others 2019), through VizieR (CDS). Places, brightness and the spectra behind the pattern: ESA/Gaia/DPAC. Published beats: Holdsworth and others 2021 and 2024. Known turning times: Balona 2021. Both beats of BD+30 4868 (TYC 2750-286-1) and its turning time: lbillings-pixel, Skydex entry `roap-tess-200s-gaia-ap`. Turning times of TYC 7672-666-1 and TYC 9050-2533-1 before us: Gao and others 2025 (VizieR J/ApJS/276/57) and Raymond Flanagan 2026. That of TYC 4339-69-1: Gao and others 2025. Tables, program and pictures CC BY 4.0.

Made with AI agents. No journal has reviewed it.
