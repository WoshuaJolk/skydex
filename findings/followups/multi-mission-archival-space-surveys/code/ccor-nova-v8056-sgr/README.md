# Nova V8056 Sgr and the two Decembers in NOAA's coronagraphs

Run `uv run --with numpy python analyse.py` here: it prints the measured numbers of the page (a few seconds; the area and the expected number are explained below, the inner edge was read from the daily maps) and writes `numbers.json`, `daily.csv` and `comparison_daily.csv`. `make_figure.py` then draws the figure.

| File | What it holds |
|---|---|
| fluxes.csv | First reduction: light of the nova and of up to 40 Gaia stars within 2.5 degrees on every day (aperture of 3.5 pixels = 70 arcsec minus a ring) |
| daily.csv | Magnitudes of the nova from it, December 2026, one row per camera and day |
| comparison_daily.csv | The same for the comparison stars |
| second_reduction.csv | Magnitudes of the nova from a separate reduction (below) |
| changed_sources.csv | The five sources that changed by more than 1 magnitude and were brighter than 10, and three Mira stars that miss the cut, in both reductions |
| planted_constant.csv | 1,017 artificial stars put into the single pictures of one December: detected or not, counted as changed or not |
| planted_novae.csv | 2,853 artificial novae that rise in a day and fade, put into the finished daily maps: days in view, days found |
| cutouts.csv | The three pictures of the figure (109 x 109 pixels of 20 arcsec, ecliptic longitude grows with the column, latitude with the row) |
| numbers.json | The numbers of the page |
| expected.py | Rough estimate of how many novae to expect |
| from_maps_nova.py, from_maps_decembers.py | For reference: the measurements on the daily maps, which are too large to attach |

## Pictures
CCOR-1 on GOES-19 and CCOR-2 on SOLAR-1 (SWFO-L1), level 1A science pictures, up to 96 a day, from https://archive.data.noaa.gov/satellite-spaceweather. Used: CCOR-1, 1 to 31 December 2025 and 1 to 26 December 2026; CCOR-2, 1 to 26 December 2026. On 22 December 2026 CCOR-1 pointed elsewhere for part of the day; that day is left out for CCOR-1. NOAA calls the data provisional.

## Two reductions
Both were made by AI agents from the same public pictures, separately and with separate code.
1. All pictures. The Sun's light is removed with the median of the 48 pictures nearest in time and a small median filter; star positions are refitted on catalogue stars; one median map per day with 20 arcsec pixels.
2. Every second picture, with its own code for the position fit, the background, the star profile and the scale, and 21.6 arcsec pixels.

## Magnitudes
The zero point of each day comes from isolated Gaia stars (V 7.0 to 9.6). The cameras see roughly 470 to 755 nm (CCOR-2) and 480 to 730 nm (CCOR-1). The numbers are for an object of colour BP-RP = 0; for a star, V = number + 0.21 (BP-RP). The nova's colour at that time is not known, and its H-alpha line lies inside the band, so its V magnitude is probably fainter, by some tenths or more. Quick checks on single pictures, with other star lists, gave 8.4 to 8.7 on the same days; we take the scale to be good to about 0.15. The error given for a day is the scatter of the comparison stars.

Trend of the nova, 15 to 25 December: fading by 0.012 +- 0.004 (first) and 0.016 +- 0.006 (second reduction) mag a day. The same fit to 33 constant stars scatters by 0.005. With 26 December, when only CCOR-2 saw the nova, near the edge of its field, the two trends are 0.018 and 0.016. We call this a hint, because the nova crossed the whole field in these days.

## The comparison of the two Decembers
Counted: point sources brighter than 10 in at least one December that differ by more than 1 mag. The area is 374 square degrees (second reduction), seen in both Decembers, up to 5.2 degrees south and 4.9 degrees north of the ecliptic. The northern limit was set after we had seen false changes at the edge of the CCOR-1 field, so it was not fixed in advance. One constant star of magnitude 9.9 (Gaia, RA 245.950, Dec -16.747) would also pass in the first reduction; we left it out by hand. It reads 9.7 to 9.8 in CCOR-1 on 26 to 30 November 2025, 13.6 on 1 December 2025 and 9.6 to 9.7 in CCOR-2 on 1 to 4 December 2026. On 1 December 2025, its only day of that month in the field, single CCOR-1 pictures show it at 01 and 04 UT, hidden in the dark strip along the upper edge (about ten rows of pixels) at 07 and 10 UT, and outside the picture from 13 UT. Beside very bright stars (within about 1.5 arcmin) the forced magnitudes of faint stars are not reliable; those places were checked by adding up all the light there, and a nova there could be missed.

The planted constant stars were present in one December only and count as recovered when the change exceeds 1 mag. They went through the camera's shadows like real stars. The planted novae went into finished maps and do not.

## The search of the daily maps, and other known novae
Every daily map was also compared with the other days of the same camera, for sources that appeared on two days or more; `planted_novae.csv` tests this search. A place is in view for at most 12 days in CCOR-1 and 14 in CCOR-2. The places that it gave were also measured in the other December, where that was in view: apart from catalogued variable stars and false marks beside Antares, only V8056 Sgr had changed by more than 1 mag.

Seven other objects of 2024 to 2026 in Bill Gray's list of novae lie in the area. Measured at their places on the daily maps after their eruption (median of the days in view, 3 sigma limits), V8055 Sgr was fainter than 11.3 (CCOR-1) and 12.1 (CCOR-2) in December 2026, and the others were fainter than 12. These measurements are not attached.

## How many novae to expect
`expected.py` gives 0.09 for the two Decembers (novae of 2006 to 2025 from Bill Gray's list, erupting again on random days, seen above magnitude 10 on two days or more). A second estimate with the measured recovery down to magnitude 11.5 and a larger field gives 0.17 to 0.20.
