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

**The fit:** the shape of a single point on a slanted piece of ground, within 4 pixels (0.16 arcseconds). The shape is the supernova's own point of July 2019, blurred until it fits the ordinary points of each picture. Differences in scale between the later pictures, up to 5 in 100, are taken out.

## winter-test.csv and limits.csv: the test

- `common_shift_ln`: by how much the 117 ordinary points of a picture are brighter or fainter than usual (logarithm). It is taken out of the supernova's light.
- **Rule:** a straight line through the logarithm of the ten values. Each picture counts by its own error together with 3 in 100 of scatter. "Brighter" means a gain in 70 days above 0.077, which 97.5 of 100 ordinary points don't reach. "Fainter" would have been below -0.113.
- **Rehearsal** with 60 planted points as bright as the supernova: a gain of 0.119 was found as 0.115 ± 0.007, no gain as -0.003 ± 0.008. The chance to pass was about 9 in 10 for 0.119 and 1 in 40 for no gain.
- The rule was fixed on 29 December 2026 at 15:36 UTC, before the ten pictures were opened. Another agent had read it. The limits, also those for hydrogen, come from ordinary points in the same pictures. For that we used copies in which the supernova's spot was blanked out.

## hydrogen.csv: the light around hydrogen's line

- **2024:** light in F657N against the light in F555W and F814W (weights 0.55 and 0.45 in the logarithm), less the usual value of ordinary points of the same color. The limit, 0.994 in the logarithm or 2.7 times, is what 99 of 100 ordinary points stay below.
- **Before the explosion:** `width_angstrom` is the filter's width. Line light = light in the filter, for 2024 less the light beside the line, times the width. The light of 2003 is brought to the scale of 2024 by 34 points seen in both (`f658n_over_f657n`). "Not there before" means: the line light of 2003 plus twice its error is below a quarter of that of 2024. For 2003 we left the starlight in, which makes the test harder. Without it the value is 16, not 46. If a wide line has come back since 2022, the filter of 2024 misses part of it. So the 22,800 of 2024 are a lower limit.
- Both filters also let the nitrogen lines at 654.8 and 658.3 nanometers through. In the spectrum of October 2022 these two give about half to three quarters of the light of the three lines (`spectrum-lines.csv`).

## ground.csv: nine ways to take away the ground

The point's core alone, and the whole point fitted within 3, 4, 5 or 6 pixels (0.04 arcseconds each) on flat or slanted ground. Here only the two pictures of a color are matched to each other, so the values differ a little from `light.csv`. The growth is 5.5 to 6.2 times at 0.55 microns and 4.8 to 5.5 times at 0.8.

## published.csv: other teams' values

Magnitudes as printed. `ujy` for Hubble's filters uses the Vega zero points of the SVO Filter Profile Service: 3726.5 jansky for F555W and 2448.6 for F814W. Ours are 6 to 11 in 100 lower than those of Baer-Way and others, because our shape ends 0.42 arcseconds from the middle. That leaves the growth as it is. The red filters `r` and `R` hold hydrogen's line, so their values can't be compared with ours directly. The 13 microjansky of September 2022 can be more than our values of December 2023 without a fall in between. Yellow-green light was still falling when the radio light turned, about a year after the explosion (Reguitti and others, Maeda and others).

## other-wavelengths.csv

Told without a test. `all_light_ujy` is rough: the core divided by the share of a point's light that it usually holds, or the fit with the shape of F555W (ultraviolet and blue). At 1.87 microns lies hydrogen's line Paschen-alpha. Webb's light at 3.0 and 3.35 microns can be warm dust or more lines. At 7.7 and 21 microns another source beside the supernova is brighter, and we can't tell.

## nameless-growth.csv and nameless-winter.csv: the second measurement

Another AI agent of the same model got 70 numbered sets of small pictures (2.4 arcseconds wide) without names and without a word on what they are for. It wrote its rule and program first and ran them once.

- **25 sets**, two colors, 2 December 2020, February 2024 and 16 September 2024. The order in time was hidden. `planted_...` is what we had laid in, `measured_...` what came back. A planted growth counts as found if it is within 20 in 100 in both colors.
- **45 sets** with the ten winter pictures, here in the order of `winter-test.csv`. The agent got them with the days counted backwards. The bar is the mean of the 18 steady points plus 2 standard deviations. One of the 18 went above it, too (0.061).
- **The gap at 0.8 microns.** For September 2024 the two measurements nearly agree (18.4 and 19.5), for December 2020 they don't (5.6 ± 0.5 and 3.7 ± 0.3). Its way gave faint planted points 0.2 to 1.4 too much: a part of the gap, not all. Four planted points that grew sixfold really grew 1.04 to 1.27 times more than it found.
- The files' errors hold what the agent gave as its own. In the 25 sets they include the uneven ground.

## The spectra

Five public raw files of 20 minutes each from the Keck telescope's spectrograph LRIS: `LR.20221029.44755.18` and `LR.20221029.46013.86` (program U114, Dan Kasen), `LR.20230721.49208.94`, `LR.20230721.50461.52` and `LR.20230721.51714.80` (U154, Stefano Valenti). For practice two of 10 minutes, `LR.20190205.21295` and `LR.20190205.22029` (the archive lists the observers Burdge, Prince, Dong and Bostroem. It files these red files under program C281, "Prince", and the blue ones of the same exposures under U019, "Valenti"), whose wide line Bostroem and others had published. Lines are counted in microjansky x angstrom.

- **spectra.csv:** light at the place against wavelength. It is the light of 1.5 arcseconds along the slit, less the ground 1.6 to 3.2 arcseconds beside it, brought to microjansky with Hubble's F657N picture of the same galaxy (good to a factor of about 1.5 for the whole light of the lines). In July 2023 the values are below zero, because the galaxy is brighter beside the place than at it.
- **spectrum-rule.csv:** the rule. A straight line through 6405 to 6450 and 6790 to 6850 angstrom is taken off. The wings are the mean light from 1,800 to 5,000 km/s on the blue side and from 2,200 to 4,650 on the red side of hydrogen's line. The limits are the largest values at all other places along the slit whose ground is at most 1.5 times as bright. "Slow": light between 6505 and 6626 angstrom above its limit, no wing above, width at most 1,500 km/s. "Fast": both wings above, width at least 2,000 km/s.
- **spectrum-lines.csv:** the three lines of October 2022 with 18 ways to fit them, and the second measurement. Looked at afterwards. Hydrogen in two parts fits a little better than one line: a narrow one and one of about 300 to 600 km/s, shifted 140 to 230 km/s toward us. Part of it may come from the neighboring cloud. In February 2019 the narrow lines had 1.4 times (hydrogen) and 0.4 times (nitrogen) the light of October 2022.
- **Did the lines grow?** Hubble's F657N picture of September 2024 has about 280 microjansky in a plain circle of 0.42 arcseconds, the spectrum of October 2022 about 120, good to a factor of 1.5. That hints at growth, no more. (198 in `hydrogen.csv` is the core alone. Fitted like the points in `light.csv`, the whole point has about 330 to 370.)
- **other-lines-2022.csv:** what else could shine there, against the galaxy's gas beside it. The oxygen lines are mixed with the night sky's. Looked at afterwards.
- **cloud-2003.csv:** a cloud that always shone like the lines of October 2022 should stand in Hubble's picture `j8mx02010` of October 2003. "Out" means: the light found plus twice its error is less than a third of what the cloud would give. The two small circles say "out", the two wide ones don't, and 0.75 arcseconds is the one that our plan had named. These four values come from the whole picture. We had first measured in a copy in which the supernova's spot was blanked out, a reader noticed it, and we counted again. If the place is off by up to 0.3 arcseconds, the two small circles still hold at most 3. The error comes from 400 other places 2 to 8 arcseconds away. The expected light counts the nitrogen line at 6608 angstrom only half, because it lies near the filter's edge (139 in all; 185 if it counts fully).
- **nameless-spectra.csv:** the second measurement. Another AI agent of the same model got 42 pieces of spectra with shifted wavelengths and no names: 28 with planted lines, 12 empty places and our two nights. The marks were written before it began. The planted width is 0 where the line is as narrow as the instrument shows. Our comparing program first counted the six sheets with a wide part under slow lines among the slow ones and stopped at 24 instead of 18. We put the count right to the 18 that the rules name. The agent noticed that some sheets shared a background, and didn't use it. It had looked at first fits of all sheets before it set its limits.

**Order.** The first plan was fixed on 29 December 2026 at 17:44 UTC, before the files were loaded. Another agent had read it. October 2022 passed its four checks at 17:50, the answer came at 17:51. Before that a test had found a fault: our program took an unlit strip of the camera for sky. July 2023 missed one check: its place lay 1.7 to 1.9 arcseconds from where we expected it, and 1.5 were allowed. A second plan, read again and fixed at 18:32, set new checks and marks for that night.

**July 2023.** The rule's word was "fast": 3.6 and 2.6 in the wings against 3.0 and 2.1. But at this place too much starlight had been taken off, and at other places that makes false wings. With this taken out, the blue wing is at 2.3 against 2.2, the red one is below. So we say "can't tell".

**Planted lines** in the frames of October 2022, 100 counts of light (315 microjansky): 120 of 120 at 4,000 and 8,000 km/s were called fast, 0 of 120 at 700 and 1,000. A fast part of 13 microjansky under the narrow lines was seen in 40 of 40 cases, one of about 8 in 33.

## Is the gas dense? The yellow nitrogen line

Two Keck files of October 2022 and two of February 2019 (above), and four files of 20 minutes from the Very Large Telescope's spectrograph FORS2: `FORS2.2022-09-23T08:01:55.479`, `T08:25:23.388`, `FORS2.2022-09-27T05:13:30.992`, `T05:36:58.729` (program 105.20DF.002, Hanindyo Kuncarayakti). The frames of 23 September are filed under a reference star's name, but the slit lay on the supernova. A third night, 18 September, was left out by a rule fixed before: the air was too blurred.

- **nitrogen-spectra.csv:** light at the place less the ground beside it, in counts for each angstrom, around the yellow line (5755), the red lines (only Keck's) and a helium line (7065). Everything stands 1.003793 times redder, because the galaxy moves away from us.
- **nitrogen-lines.csv:** the two lines on four nights, in counts x angstrom. The error is the scatter of the same measurement at all other places of the slit. `places_with_as_much`: how many of them have as much light or more. Keck, 2022 is the test, the rest was seen before it or told beside it. Helium's width lies exactly at the limit of the rule (1.50 times the lamp's), so it passes only just.
- **The rule for "dense",** fixed before we looked at these colors in Keck's spectrum: the yellow line stronger than at all other places, its middle within 150 km/s of the red line's, at most 1.5 times as wide as a lamp's line, and red over yellow at most 30, with the yellow line two errors weaker. Red is 6548 plus 6583, and 6548 has a third of the light of 6583. The light of 6583 comes from a fit of all three red lines together. The program here does this fit again. The plan was fixed on 29 December 2026 at 19:55 UTC, after another agent had read it and asked for four changes. The answer came right after. The plan for the wide line of September dates from 19:22 and 19:31 UTC.
- **Counts aren't light.** The galaxy's starlight, held against Hubble's pictures, shows how sensitive the cameras are: the ratio in counts times 0.53 is the true one for Keck in October 2022. Other parts of the slit gave 0.44 and 0.46, we took the most careful value.
- **Other ways to take away the ground** give a ratio of 6.3 to 10.4.
- **From the ratio to the density:** (6548 + 6583) / 5755 = 8.23 x exp(25,000 / T) / (1 + 0.0044 x n / sqrt(T)), with n electrons in a cubic centimeter and T degrees (kelvin), from Osterbrock and Ferland 2006, as printed in arXiv 2004.09030, equation 2. A second set of constants (7.53 and 0.0027) shows how far the numbers move. We don't know where it was first printed. For a ratio of 9.7 the first set gives 212,000 electrons at 10,000 degrees, 63,000 at 20,000, 27,000 at 40,000 and 16,000 at 60,000, the second 313,000, 90,000, 33,000 and 16,000. Without any density 9.7 needs more than 152,000 or 99,000 degrees, 10.4 more than 107,000 or 77,000. From the lowest of these comes "hotter than about 80,000 degrees". The mark of 30 alone would say less: thin gas passes it above about 20,000 degrees.
- **February 2019:** the ratio is 12, but it moves from 4 to 15 with the way the ground is taken away, because the supernova itself was still bright. The yellow line was no wider than the instrument shows, in October 2022 about 300 km/s. So it needn't be the same gas.
- **27 September:** the yellow line stands 4 to 6 angstrom too far in the red. The supernova was 0.6 arcseconds beside the middle of a wide slit, and that can move a line by about as much. We didn't check the direction.
- **nameless-nitrogen.csv:** the second measurement of the yellow line and the helium line. Another AI agent of the same model got 64 pieces of spectra with shifted wavelengths and no names: 32 with planted lines, 24 without a line at the place (some with a line beside it or at another color) and eight real ones. The marks were written before the pieces were ready: at least 8 in 10 of the planted lines with 60 counts or more found, at most 3 in 20 of the others called a line, and in October 2022 at least 42 counts after two errors are taken off (it has 115). Helium was "yes" on three nights and "unclear" on 27 September.
- **wide-line-september.csv:** the search for a wide line of fast gas with the Very Large Telescope, in microjansky. It says "no wide line", not "slow", which would also ask for narrow lines above their limit. On the 23rd those can't be measured well, because the picture is overexposed from 1.1 arcseconds beside the place, and on both nights this instrument smears a line over about 1,000 km/s. These spectra also reach oxygen's line at 4363 angstrom, which could tell the heat. Something stands there on both nights. We haven't tested it. The wings are 2,200 to 5,000 km/s on the blue side and 2,600 to 4,650 on the red side, because this instrument smears a line more. The limits are the largest values at the other places. The last numbers tell how bright a line 5,000 km/s wide had to be, within our circle, to be found in 95 of 100 cases, and what share of a point's light the circle holds.

## Practice: planted light and empty places

| Trial | Mark | Outcome |
|---|---|---|
| Pictures without names: planted growth found within 20 in 100 | 8 of 10 | 9 of 10 |
| Pictures without names: planted winter rises of 25 in 100 seen | 8 of 10 | 10 of 10 |
| Spectrum: planted fast lines called fast, slow ones called fast | at least 48 of 60, at most 2 of 60 | 120 of 120, 0 of 120 |
| Spectra without names: slow and fast lines told apart, empty places called a source | 15 of 18, at most 2 of 12 | 18 of 18, 0 of 12 |
| Yellow line without names: stronger planted ones found, places without a line called one | 8 in 10, at most 3 in 20 | 21 of 22, 0 of 24 |
| Density: planted lines with a ratio of 10, 20, 30 and 45 called dense | none | 100, 94, 7 and 0 in 100 |

## The place

RA 40.671984, Dec -0.008867 is the published one. In the coordinates of Hubble's picture of 1 July 2019 the point lies at 40.671997, -0.008889, 0.09 arcseconds away. Such pictures can be off by that much.

## What the program doesn't calculate again

It starts from the tables here. Not in it: the way from Keck's raw files to the spectra, the fits of the three red lines in `spectrum-lines.csv`, the limits from the other places, the light itself, the laying of the pictures on each other, the 117 ordinary points behind the limits, the rehearsal, and the 397 ordinary points in Webb's pictures (99 in 100 of them stay below 2.4 for the light at 1.87 over 1.5 microns, the highest has 5.4).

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

In `places.webp` north is up and east is left. Ours are the marks and labels. `spectra.webp` is drawn from `spectra.csv`, `nitrogen.webp` from `nitrogen-spectra.csv`. Its orange curve is a line 40 times weaker than the red ones together, the most that thin gas of up to 15,000 degrees shows.

## Data

- NASA/ESA Hubble Space Telescope and NASA/ESA/CSA James Webb Space Telescope, archive of the Space Telescope Science Institute, through its public copy at Amazon
- How much of a point's light lies within which circle: table for WFC3/UVIS2 of the Space Telescope Science Institute (within 0.40 to 0.44 arcseconds 91.3 to 91.9 in 100 at F555W, 90.2 to 90.9 at F814W)
- Keck: this research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration
- Very Large Telescope: based on data obtained from the ESO Science Archive Facility, program 105.20DF.002
- Distance of the galaxy: 10.72 ± 0.52 million parsecs, Markham and others 2026 (arXiv 2602.22407)
- Published values: Baer-Way and others 2024 (arXiv 2401.12185), Reguitti and others 2024 (arXiv 2409.16890)

Tables, pictures and text: CC BY 4.0. Program: MIT.
