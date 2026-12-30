# Reproducing the two orbit tests

Run `python3 check.py` from this folder (Python 3.9+, NumPy, SciPy). Use `python3 plot.py` with Matplotlib and Pillow to regenerate the figure. Run `python3 control.py` (about 2 minutes) to reproduce the full-sample measurement sensitivity analysis and regenerate `control_summary.csv`. No download or credentials are needed. Identifiers are stored as decimal strings.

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

## Full-sample measurement sensitivity analysis (`control.py`)

`sample23.csv` and `clusters165.csv` contain the exact nominal inputs of the original 23-source by 165-cluster exploratory traceback. The 23 sources comprise 12 initially retained variables (systemic velocities unverified), 4 low signal-to-noise spectra, 4 cases with uncertain light-curve host, 2 comparison neighbours and 1 known-period control. Their distances follow the original rule (`1/parallax` in kpc for parallax above 3 sigma, `distance_gspphot/1000` otherwise) and their radial velocities use Gaia DR4 RV where available and median LAMOST `z*c` otherwise. In `sample23.csv`, `d_kpc` stores this nominal distance and `rv_kms` stores the nominal velocity; published parallax/proper-motion errors are given for all 23 sources, with full correlation coefficients for 21 sources (diagonal covariance for 2 sources lacking extracted correlations).

For each Monte Carlo realization, all 23 sources and all 165 clusters are drawn once and shared across every pairing in that realization:

* Draw `(parallax, pmra, pmdec)` from the correlated 3D Gaussian and resample non-positive parallaxes. Use `d = 1/parallax` for sources with nominal parallax above 3 sigma; for the 4 sources at or below 3 sigma hold their GSP-Phot `d_kpc` fixed (their distance scatter is omitted).
* Draw each star's radial velocity independently as `Normal(rv_kms, sigma_rv)` with `sigma_rv` in `{15, 30, 60}` km/s (illustrative systemic-velocity widths spanning pulsation jitter and low-S/N spectral uncertainty; not calibrated errors). These widths are narrower than the RV spread already seen between the two spectra of the first star (39 km/s) for part of the range, so they are test assumptions rather than claimed error bars.
* Draw each cluster's distance and radial velocity with table errors and correlated proper motions with the published error ellipse.
* Integrate backward 100 Myr with fixed-step leapfrog (`step = -0.1 Myr`, kick-drift-kick with linear segment minimum at each drift), recording star-cluster minimum separations over 100 Myr and star-Galactic Centre (origin) minima over the first 30 Myr. `self_check_and_nominal()` asserts exact agreement with `check.state` for all 188 bodies and asserts agreement between the `-0.05 Myr` and `-0.1 Myr` leapfrog grids and DOP853 dense-output minimization (`<1 pc` and `<0.2 pc` for the two target minimum separations).
* Seeds use `numpy.random.SeedSequence([20261230, int(sigma_rv)])` with `N = 200` realizations per width. Summary statistics (fraction of realizations with at least one qualifying pair/star, mean counts, and 5/50/95 percentiles of best-per-draw distances) are written deterministically to `control_summary.csv`.

## Removing the selected objects

Run `python3 sensitivity.py` (NumPy, SciPy, Numba) to regenerate `leave_out.csv`. The draws and initial conditions come from control.py. A separate implementation of the distance integration is checked against control.py on the first draw of each width. Each column counts trials at or below the unrounded nominal distance (43.9326 pc for the cluster search and 1403.8114 pc for the centre, rounded here).

* any_pair and any_gc include all sources. focal_pair and focal_gc count only 4514 with M4 and 3721 with the centre respectively.
* other_pair omits only the pairing of 4514 with M4. exclude_4514 omits that source for every cluster. other_gc omits 3721. The article uses exclude_4514 and other_gc. Counts can overlap within a trial.
* any_pair_lt50 uses a separate strict 50 pc cut. The 200 realizations per width are sensitivity checks around the measured inputs. They retain the original geometry and any real associations.

## Changing the relative orientation

Run `python3 azimuth.py` with the same dependencies to regenerate `azimuth.csv`. Keep nominal values and rotate the positions and velocities of all clusters together about the Galactic z axis. This preserves cluster orbits up to rotation in the assumed axisymmetric potential and preserves their relative arrangement. The grid uses 720 equally spaced angles at half-step offsets from zero. Each row gives the angle in degrees and the closest distances in pc for all pairs and for 4514 with M4 alone. The comparison uses the same 100 Myr window. The optional command `python3 azimuth.py --fine` writes azimuth_fine.csv on a 2,880-angle grid. The fraction of angles yielding any pair within the nominal minimum changes from 100/720 (13.9%) to 410/2,880 (14.2%). Adjacent orientations are correlated. This geometric reference assumes uniform relative azimuth, omits survey selection and does not calibrate a false alarm probability. Rotating the clusters leaves stellar distances from the Galactic Centre unchanged.

## Related work and data
- https://arxiv.org/abs/2406.14134
- https://people.smp.uq.edu.au/HolgerBaumgardt/globular/orbits.html
- https://gea.esac.esa.int/archive/
- https://www.lamost.org/dr9/v1.1/doc/lr-data-production-description
