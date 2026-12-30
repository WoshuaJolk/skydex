# Reproducing the two orbit tests

Run `python3 check.py` from this folder (Python 3.9+, NumPy, SciPy). Use `python3 plot.py` with Matplotlib and Pillow to regenerate the figure. No download or credentials are needed. The attached numbers are the input rows, with the identifiers stored as decimal strings.

## Selection and data

I selected two interesting cases after an exploratory comparison of 23 sources with radial-velocity estimates against the Galactic Centre and 165 entries in the Baumgardt cluster file. The inspection included comparison stars, imperfect identifications and weak spectra. Both time directions produced a cluster passage within 100 pc somewhere in that larger search. These two case studies were selected after inspection. Their sensitivity tests cannot measure a population rate or a probability of ejection.

* astrometry.csv combines ESA Gaia DR4 gaiadr4.gaia_source with gaiadr4.ap_xp by source_id. Positions are degrees, parallax is in mas, proper motions are in mas/yr with the cosine of declination included in pmra. Use the three published correlations and standard errors. The nominal distance is 1/parallax in kpc with no zero-point correction. The alternate distance is distance_gspphot in pc. This is a model comparison using the same survey, not an independent distance measurement.
* spectra.csv contains the LAMOST DR9 low-resolution rows in the ESA Gaia Archive external.lamost_dr9_lrs table, selected by position within 2.16 arcsec and checked for matching gp_id. Query obsid 339603061, 528503087 and 911402107. Inspect z, z_err and snrg. The first two rows for the 48.68-minute star are classified A1. The G7 label for the other star is unreliable at g S/N 1.25. The assumed velocities are cz in km/s and the median for two spectra. No phase correction or gravitational-redshift correction was applied. These are trial velocities. The formal z errors omit template, calibration, pulsation and orbital systematics.
* cluster.csv transcribes NGC_6121 from https://people.smp.uq.edu.au/HolgerBaumgardt/globular/orbits_table.txt (columns 1, 2, 3, 6, 7, 9 through 15, retrieved 2026-12-30). The cluster uses kpc, km/s and mas/yr. The last entry is its proper-motion correlation. The cluster is integrated in the same potential as the star.
* Periods are identifiers from the earlier SkyDex reports. The 48.6844978299 minute period is the extension.csv value at https://skydex.org/gaia-four-block-periods. The 5.907995 minute trial is in https://skydex.org/gaia-periodic-fields. No light curve enters the orbit calculations.

## Orbit experiment

Use a right-handed Galactic frame with x toward the Galactic Centre from the Sun, y along Galactic rotation and z north. Solar position is (-8.122, 0, 0.0208) kpc, velocity (12.9, 245.6, 7.78) km/s. The adopted static axisymmetric model adds a Hernquist bulge (5 billion solar masses, 0.5 kpc), a Miyamoto-Nagai disk (68 billion solar masses, 3 and 0.28 kpc), and a spherical NFW halo (scale mass 600 billion solar masses, scale radius 16 kpc). The gravitational constant is in kpc (km/s)^2 per solar mass. The disk change is a stress test, with all other parameters fixed. No bar, spiral structure, close scattering, cluster self-gravity or central point mass is included. The model cannot resolve nuclear encounters.

Use DOP853 with dense output and local minimization near the smallest sampled separation. Check against a separate fixed-step leapfrog with 0.05 Myr steps and linear closest approach within each drift. Integrate backward 30 Myr for the central passage and 100 Myr for M4. Forward integrations of equal duration check directionality. Switching the distance to GSP-Phot or using each individual spectrum separately holds all other inputs fixed.

For each star, draw 5,000 correlated Gaussian parallax and proper-motion triples with a fixed seed. Draw M4's distance, velocity and correlated proper motion using the table errors. Independently vary the stellar radial velocity with illustrative Gaussian widths 25 and 50 km/s for the two-spectrum case and 30 and 60 km/s for M4. These widths test sensitivity to unknown systemic velocities. They do not describe calibrated errors. Keep the same standard normal draws in each pair. The 10, 50 and 100 pc windows are diagnostic distances, not physical ejection radii. Rare tail counts depend on the seed. Separations near zero in a tuned orbit would not demonstrate a common origin.

Related work and data
- https://arxiv.org/abs/2406.14134
- https://people.smp.uq.edu.au/HolgerBaumgardt/globular/orbits.html
- https://gea.esac.esa.int/archive/
- https://www.lamost.org/dr9/v1.1/doc/lr-data-production-description
