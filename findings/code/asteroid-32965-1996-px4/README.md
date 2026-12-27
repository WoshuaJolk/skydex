# Files for asteroid-32965-1996-px4

Start with `measure.py`: it recomputes the numbers on the page from the attached tables in a few seconds.
`uv run --with numpy,pandas python measure.py`; `uv run --with numpy,pandas python turning_test.py` (one to three minutes); then `uv run --with numpy,pandas,matplotlib,pillow python make_figure.py`.

- `brightness.csv`: every brightness used, 2012 to 2026. One line per survey, band and night (Gaia: per passage; our ZTF photometry: per exposure). `phase_deg`: angle Sun-asteroid-observer, negative after opposition. `view_lon`, `view_lat`: ecliptic direction to the asteroid in degrees, midway between the one seen from the Sun and the one seen from the observer (this fixes from which side it is seen and lit). Station codes are those of the Minor Planet Center.
- `ztf_images.csv`: the 29 ZTF images we measured, and which were used.
- `decam.csv`: our DECam magnitudes of 15 April 2015 and 15 April 2023, calibrated on 69 to 88 Pan-STARRS stars in the same chip (`comparison_scatter`: scatter of one star). The error of the difference, 0.02 mag, is the noise, the error of the zero point, and 0.01 mag a night that we assume for flat field and colour.
- `decam_shape.csv`: DECam images of 17 and 27 February 2019: share of the light (within 2.6 arcsec) that falls inside 1.05 arcsec, for the asteroid and for stars in the same chip. The asteroid is as compact as a star in both.
- `trail_stars.csv`: the 40 clean stars trailed by computer in the same way as the asteroid; all 40 were used for the width.
- `trail_profile.csv`: light across the trail on 23 May 2019, for the asteroid and for the 22 brighter of these stars (median, and the middle 68%).
- `station_controls.csv`: 2019 minus 2023, 2019 minus 2015 and 2024 minus 2020 for other asteroids at the same stations (and this one, 32965).
- `gaia_controls.csv`: Gaia, later minus earlier brightness of 5,223 other asteroids.
- `stamps.csv`: the two small pictures of the figure (KiDS i band, units of the sky noise, 0.2 arcsec pixels).
- `stars_nearby.csv`: 1,024 single exposures (seasons in directions A and B) with the nearest object in the Pan-STARRS mean catalogue, its magnitude (red light), and the share of light that all catalogued objects inside `circle_arcsec` would add if all their light were counted. The surveys that subtract a picture of the fixed stars (ATLAS, the ZTF alerts, most of Pan-STARRS w) lose most of this light, so the shares are upper limits for them.
- `star_test.csv`: the season comparison with all exposures, and without those where the share is over 5%. Here every night counts the same; in `same_view.csv` nights are weighted by their errors, so the values differ by up to 0.05 mag.
- `same_view.csv`, `seasons.csv`, `star_test.csv`, `numbers.json`: output of `measure.py`. `turning_test.csv`: output of `turning_test.py`.
- `periods.csv`: best turning times in three separate analyses (A, B, C). Misfits can be compared inside one analysis only.
- `measure_ztf_images.py`, `measure_trail.py`: how the images were measured (need the images).
- `make_figure.py`: draws the figure. For the top panel only, each survey is shifted by a constant to ZTF red light.

## Two measurements

The comparison was done twice, separately. The first used ZTF alerts for 2023 and gave 2019 minus 2023 = -0.45 mag in ZTF (21 pairs of night and filter from 16 nights of 2019, scatter between pairs 0.10). The second measured the images of both years in the same way and gave -0.49 (r) and -0.51 (g). Gaia gave -0.50 to -0.52. Gaia's five passages of 2019 fall on three visits (February, June and August).

A third measurement, from the raw files with separate code and a separate orbit, gave the same values within 0.02 mag for every row of the table, also with other phase curves (G = 0 and 0.25).

ATLAS and Pan-STARRS consist of several telescopes of the same kind; the nights of 2019 and 2023 do not always come from the same one.

The trail width was also measured twice: 0.69 arcsec against 0.68 +- 0.01 for stars, and by another definition of width 0.84 against 0.86 (error about 0.02).

`measure.py` finds the width directly at half height (0.71 against 0.70 arcsec); 0.69 and 0.68 come from a fitted curve (`measure_trail.py`). They are for the first 20 of the 35 pixels of the trail, the end away from the galaxy. The whole trail gives 0.68 for the asteroid and 0.68 +- 0.01 for the stars. Farther out, more than 0.75 arcsec from the middle of the trail, lies 17% of the asteroid's light and 16% of the stars', while the extra light of 2019 is 35%. Dust closer than about 0.13 arcsec (140 km) would not show.

## Drift of the surveys

Ground stations (`station_controls.csv`): 2 to 24 other asteroids per station and pair of years, seen from the same direction (within 6 degrees) and at the same phase angle (within 4). The median 2019 minus 2023 is +0.13 mag at D29 and +0.10 at G96, and less than 0.05 at 703, ATLAS and Pan-STARRS. The two larger drifts have the opposite sign to the brightening of this asteroid. The median 2024 minus 2020 is between -0.06 and +0.01 mag at ATLAS, Pan-STARRS and G96; 703 and D29 have only 2 and 3 asteroids there and tell nothing. These drifts are not included in the errors. Only the medians mean something: single asteroids changed by up to about -0.6 and +0.7 mag, because most turn in hours and were caught on few nights. Many of them come from our list of asteroids with a possible change in Gaia, so they are not a random sample.

Gaia (`gaia_controls.csv`): 5,223 asteroids with little scatter inside a visit (below 0.1 mag), seen from the same or the exactly opposite direction (within 10 degrees) at about the two dates of this asteroid (January 2015, within 150 days, and early 2019, within 250 days). Median change +0.01 mag, scatter 0.06.

ZTF: no asteroid control here. The images of 2019 and 2023 were each calibrated on Pan-STARRS stars in the same image, so a drift of the survey does not enter. The comparison of 2024 with 2020 uses the magnitudes of the ZTF alerts.

## The published period

`gaiadr4.sso_source` gives this asteroid a period of 129.29 h, residuals of 0.098 mag and `phot_inversion_flags` = 72. By Table 1 of Cellino et al. (2026) that is bit 3 (residuals above 0.05 mag) and bit 6 (axis ratio b/a below 0.30). `measure.py` computes the brightness swing that the published axes (1, 0.165, 0.146) and pole would give in each ZTF season, for light from straight behind the observer: 0.2 to 1.7 mag.

## About the turning times

`turning_test.py` uses only `brightness.csv`: a body turning about one fixed axis, every direction of the axis, every period from 55 days to 33 years. Below 400 days the best misfit is 721, against 787 for a body that does not turn and 207 for the best period (1,943 days). Shorter periods, 2 to 55 days, were searched in analysis A.

`periods.csv` holds three earlier analyses with other models and other error estimates. A steady spin about one axis was fitted in all three, from 2 days in A, from 60 days in B and from 45 days in C. Tumbling was fitted only in B, with a random search that was not complete, for bodies whose longer period is above 60 days. Its two periods were tied together as in the free motion of a solid body, but only approximately: the two moments of inertia across the body axis were replaced by their mean, so it is not the exact motion of a body with three different axes.

With the two periods left independent, which such a body cannot do, even two periods near 58 days followed the data (misfit 64 in 83 averages of 20 days, against 74 for the best turn about one axis and 30 for the best pair of periods). So the sparse seasons alone say little about two periods. When whole seasons were left out of the fit, the predictions missed them by up to 0.38 mag in `turning_test.csv` and by up to 0.57 mag in analysis A. None of the periods should be used as a measurement.
