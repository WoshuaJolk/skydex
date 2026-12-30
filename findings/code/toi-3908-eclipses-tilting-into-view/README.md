# TOI-3908: eclipses that tilt into view

`python3 verify.py` recomputes the main numbers of the entry from the tables here (Python alone, a second). `python3 check_all.py` recomputes all of them, with the fits of the dips and of the geometry (numpy, scipy).

## Tables
- `stars.csv`: name, position, and the period, time and expected length of the dips in the TESS list of candidates. Times are BJD(TDB) - 2457000.
- `cutouts.csv`: addresses of the six TESS image cutouts (MAST, TESScut, 11 x 11 pixels). `brightness.csv`: light in the 3 x 3 measured pixels. `dip_positions.csv`: offset between the star and the lost light, in pixels of 21 arcsec.
- `dips_toi3908.csv`: TESS light around each dip, in parts per million of the light before and after it. `dips.csv`: depth, length and time by sector. `halfway.csv`: light lost halfway between the dips, by cycle.
- `atlas_toi3908.csv`: ATLAS light within 4 pixels (7 arcsec) of the star over that of field stars in the same image. Of 4,404 images it holds those within 3.2 hours of a dip and 300 others drawn at random, without images that are cloudy or brighter than 1.2 times the saturation level in the header. Up to there the light is steady to about 1 percent.
- `gaia_photometry.csv`, `velocities.csv`, `gaia_orbits.csv`: Gaia DR4 (epoch photometry, epoch velocities, nss_two_body_orbit). `neighbours.csv`: Gaia DR3 within 63 arcsec.

## How the numbers come about
- TESS depth: a trapezoid, blurred by the exposure time (30, 10 or 3.3 minutes), fitted to all dips of a sector. Errors are statistical.
- Timing for ATLAS and Gaia: a straight line through the six TESS dip times (1.468079 days). The period of the candidate list is 2 seconds too long, which adds up to 0.4 hours by 2025.
- ATLAS depth: orange filter only; one level per telescope and year; dip length as in TESS that year, after 2024 as in 2024. The error comes from drawing whole nights at random. In 42 percent of the orange images the star's peak is at or above the saturation level; without them the three depths (2016-21, 2022-23, 2024-26) are 0.2, 1.8 and 4.6 percent. The growth does not hang on bright images or on one telescope: with images below 0.9 of the saturation level they are 0.4 +- 0.4, 1.3 +- 0.3 and 5.2 +- 0.8 percent; Haleakala alone gives 0.5, 2.4 and 4.4, Mauna Loa alone 0.4, 1.4 and 4.8. The same fit to six field stars gives -1.2 to +1.2 percent, with errors of 0.3 to 0.8 percent.
- Companion: from Gaia's velocities and inclination with 0.95 solar masses for the bright star (TESS input catalogue). Its share of the light follows from the light centre moving less than the star.
- Model: two equal, limb-darkened stars of together 1.18 solar masses on a circular orbit of 2.936 days. Free: radius, share of the light, tilt, yearly change of the tilt. Masses of 1.11 and 1.25 change the radius to 0.56 and 0.58 and nothing else.
- Largest tilt rate: the average pull of a third star of 0.95 solar masses on Gaia's 248-day orbit, for all angles between the two orbits. A full turn of the pair's orbit takes 150 years or more, so the rate may drift by a few hundredths of a degree a year each year; over the ten years after the deepest dips that moves the end by one or two years.

## Limits
- The two stars of the pair have not been seen separately. That they take turns follows from their size (0.57 solar radii each; 0.71, too large, for a period of 1.468 days) and from the missing second eclipse halfway between the dips (-0.01 +- 0.02 percent in 2024): with 1.468 days the second star would have to be almost dark. Every second dip is deeper in 2024 (three times the error in sector 76, five times in sector 77, from 15 dips) but not in 2022 (0.03 +- 0.02 percent, 23 dips); spots on one of the stars could do that.
- ATLAS saw 105 images in the dips on 42 nights; the depth of 2023 rests on 3 nights.
- ZTF (one field in g, magnitude 12.5, close to saturation) gives 1.2 +- 0.5 percent for 2022 to 2025 and ASAS-SN (g) 1.1 +- 0.6 for 2024 to 2026, at the times from TESS. arXiv:2610.42009 finds the dips 2.6 times shallower in g than in z, so about 1.5 to 2.5 percent would be expected: neither a detection nor a contradiction. These light curves are not included here.
- The dip times do not show whose dips they are. Counting light travel alone, a steady clock (chi-square 4 for 4) fits as well as the companion's orbit (5), and the bright star's orbit fits badly (33, or 11 if 1 minute instead of 0.5 is added to the errors). The pull of the third star, which can shift the dips by about 4 minutes, is not included.
- That a pair in a triple star causes the dips was suspected in the public TESS follow-up notes on ExoFOP (August 2022, with a drift in four velocities and dips of 0.57, 1.16 and 1.49 percent in g, r and z on 10 April 2022) and in arXiv:2610.42009. Neither mentions that the dips grow.
- The star's own light varies by about 0.7 percent (Gaia G).
