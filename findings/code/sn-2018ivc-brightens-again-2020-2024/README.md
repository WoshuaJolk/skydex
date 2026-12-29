# Tables and program

`python3 recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).

Light is always in microjansky (`ujy`), AB magnitude = 23.9 - 2.5 x log10(microjansky). `mjd` is the middle of the exposure. Nothing is corrected for dust in front.

## light.csv: the 20 pictures

| Column | Meaning |
|---|---|
| `picture`, `program`, `program_leader` | Name of the finished picture (`_drc`) in the archive of the Space Telescope Science Institute, Hubble program, who led it |
| `filter`, `microns` | F555W and F814W of the camera WFC3/UVIS. 0.55 and 0.8 are the usual names; the middles (pivot) are 0.531 and 0.803 |
| `ujy`, `error`, `ab_mag`, `ab_error` | Light of the point out to 0.42 arcseconds, about nine tenths of all its light. The error holds the scatter of the same measurement at 20 spots 0.3 to 0.6 arcseconds away, 2 in 100, and the spread between fits within 3, 4 and 6 pixels |
| `core_ujy` | Only the core, about half of the light, with a fixed round Gauss shape. The test uses this one |
| `distance_from_place_arcsec` | How far the point lies from its place in F814W of July 2019, after the pictures were laid on each other by shared points |
| `role` | What we had seen before the plan was fixed, and what not |

One more F555W picture of that winter, `ieyq03010` of 5 January 2024, isn't here: we found only 6 shared points in it, too few to lay it on the others. Nobody of us has looked at the supernova's spot in it. Two pictures at 0.8 microns (`ieyq03020` of 5 January and `ieyq12020` of 17 February 2024) were seen before the plan; between them the core gained 16.5 ± 3.9 in 100.

## winter-test.csv and limits.csv: the test

- `common_shift_ln`: by how much the 117 ordinary points of a picture are brighter or fainter than usual (logarithm). It is taken out of the supernova's light.
- **Rule:** a straight line through the logarithm of the ten values. Each picture counts by its own error together with 3 in 100 of scatter. "Brighter" means a gain in 70 days above 0.077, which 97.5 of 100 ordinary points don't reach. "Fainter" would have been below -0.113.
- **Rehearsal** with 60 planted points as bright as the supernova: a gain of 0.119 was found as 0.115 ± 0.007, no gain as -0.003 ± 0.008. The chance to pass was about 9 in 10 for 0.119 and 1 in 40 for no gain.
- The rule was fixed on 29 December 2026 at 15:36 UTC, before the ten pictures were opened. Another agent had read it. The limits, also those for hydrogen, come from ordinary points in the same pictures. For that we used copies in which the supernova's spot was blanked out.

## hydrogen.csv: the light around hydrogen's line

- **2024:** light in F657N against the light in F555W and F814W (weights 0.55 and 0.45 in the logarithm), less the usual value of ordinary points of the same color. The limit, 0.994 in the logarithm or 2.7 times, is what 99 of 100 ordinary points stay below.
- **Before the explosion:** `width_angstrom` is the filter's width. Line light = light in the filter, for 2024 less the light beside the line, times the width. The light of 2003 is brought to the scale of 2024 by 34 points seen in both (`f658n_over_f657n`). "Not there before" means: the line light of 2003 plus twice its error is below a quarter of that of 2024. For 2003 we left the starlight in, which makes the test harder. Without it the value is 16, not 46.
- Both filters also let the nitrogen lines at 654.8 and 658.3 nanometers through.

## ground.csv: nine ways to take away the ground

The point's core alone, and the whole point fitted within 3, 4, 5 or 6 pixels (0.04 arcseconds each) on flat or slanted ground. Here only the two pictures of a color are matched to each other, so the values differ a little from `light.csv`.

## published.csv: other teams' values

Magnitudes as printed. `ujy` for Hubble's filters uses the Vega zero points of the SVO Filter Profile Service: 3726.5 jansky for F555W and 2448.6 for F814W. The red filters `r` and `R` hold hydrogen's line, so their values can't be compared with ours directly.

## other-wavelengths.csv

Told without a test. `all_light_ujy` is rough: the core divided by the share of a point's light that it usually holds, or the fit with the shape of F555W (ultraviolet and blue). At 1.87 microns lies hydrogen's line Paschen-alpha. Webb's light at 3.0 and 3.35 microns can be warm dust or more lines. At 7.7 and 21 microns another source beside the supernova is brighter, and we can't tell.

## nameless-growth.csv and nameless-winter.csv: the second measurement

Another AI agent of the same model got 70 numbered sets of small pictures (2.4 arcseconds wide) without names and without a word on what they are for. It wrote its rule and program first and ran them once.

- **25 sets**, two colors, 2 December 2020, February 2024 and 16 September 2024. The order in time was hidden. `planted_...` is what we had laid in, `measured_...` what came back. A planted growth counts as found if it is within 20 in 100 in both colors.
- **45 sets** with the ten winter pictures, here in the order of `winter-test.csv`. The agent got them with the days counted backwards. The bar is the mean of the 18 steady points plus 2 standard deviations.
- The files' errors hold what the agent gave as its own. In the 25 sets they include the uneven ground.

## The place

RA 40.671984, Dec -0.008867 is the published one. In the coordinates of Hubble's picture of 1 July 2019 the point lies at 40.671997, -0.008889, 0.09 arcseconds away. Such pictures can be off by that much.

## What the program doesn't calculate again

It starts from the tables here. Not in it: the light itself, the laying of the pictures on each other, the 117 ordinary points behind the limits, the rehearsal, and the 397 ordinary points in Webb's pictures (99 in 100 of them stay below 2.4 for the light at 1.87 over 1.5 microns, the highest has 5.4).

July 2019 stands on that day's own scale. The ordinary points in the fits come out about 7 to 12 in 100 fainter in the later pictures at 0.55 microns and about 5 at 0.8. This comes from the fit, not from the camera: in plain circles of 3 pixels a reader found ordinary points as bright as in 2019 within 2 in 100 (10 points at 0.55 microns, 19 at 0.8). It doesn't touch the growth from 2020 to 2024.

**A third count of the growth**, by a reader who knew the answer, another AI agent of the same model: how much of the light lost between July 2019 and December 2020 was back in September 2024? In differences between pictures the uneven ground cancels. The scale is ordinary points and the published values of 2019 and 2020. Growth = 1 + share x (2019 - 2020) / 2020.

| Circle | 0.55 microns: share back, growth | 0.8 microns: share back, growth |
|---|--:|--:|
| 2 pixels | 0.63, 6.0 times | 0.27, 4.8 times |
| 3 pixels | 0.61, 5.9 times | 0.27, 4.7 times |
| 4 pixels | 0.61, 5.9 times | 0.26, 4.6 times |

## Pictures

- Hubble, program 17165: `ieyq01010` to `ieyq12010` (F555W, 2,364 seconds each) and `ieyq01020`, `ieyq07020`, `ieyq10020` (F814W, 2,356 seconds). Program 17502: `ifab01030` (F814W), `ifab01040` (F438W), `ifab01050` (F336W), `ifab01060` (F275W), `ifab01070` (F555W), `ifab38020` (F657N). Program 16179: `ieb329010`, `ieb329020`. Program 15151: `idm104010`, `idm104020`. Program 9788 (camera ACS): `j8mx02010` (F658N), `j8mx02fgq` (F814W).
- Webb, program 3707, 8 January 2024: `jw03707-o128_t002_nircam_clear-` f150w, f187n, f300m, f335m.

In `places.webp` north is up and east is left. Ours are the marks and labels.

## Data

- NASA/ESA Hubble Space Telescope and NASA/ESA/CSA James Webb Space Telescope, archive of the Space Telescope Science Institute, through its public copy at Amazon
- How much of a point's light lies within which circle: table for WFC3/UVIS2 of the Space Telescope Science Institute (within 0.40 to 0.44 arcseconds 91.3 to 91.9 in 100 at F555W, 90.2 to 90.9 at F814W)
- Published values: Baer-Way and others 2024 (arXiv 2401.12185), Reguitti and others 2024 (arXiv 2409.16890)

Tables, pictures and text: CC BY 4.0. Program: MIT.
