# Reproducing the JWS059 identification

Use Python 3 with NumPy, SciPy, Astropy, jplephem, Matplotlib and Pillow. The reference run used Python 3.12, NumPy 2.5.5, SciPy 1.18.1, Astropy 8.0.3, jplephem 2.23 and Matplotlib 3.11.2. Run the two commands below in the same empty working directory with the path to this folder substituted for CODE.

```sh
python3 CODE/orbit.py
python3 CODE/pixels.py
```

The scripts read CSV files beside the code. They write orbit_results.json, image_results.json and figure.webp in the working directory. They download [DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) and nine FITS cutouts there unless those files are present. The ephemeris checksum is in the code. For offline work, supply de440s.bsp and the Science, Template and Difference FITS files numbered 0, 1 and 2 in date order, for example Science0.fits. The pixel script checks the reference coordinates. The repository contains the numerical results and figure. Differences in Earth orientation tables or library versions can change the final digits.

## Inputs on 29 December 2026

- [Original two-season table](https://github.com/macrogrants/skydex/blob/cef0b55a50086506d7a3adb6fff0fc7e1f6861f5/findings/code/jws059/JWS059_2season_observations.csv) from Wolk, DePue and Farritor. The selected columns in parent.csv include all 15 positions. Keep the integer identifiers as strings. The [parent finding](https://skydex.org/jws059) describes the 11 signed rows and why the faint July 4 source was retained only in the larger table.
- [MPC observations](https://data.minorplanetcenter.net/api/get-obs) via GET with JSON body `{"desigs":["2025 MF442"],"output_format":["ADES_DF"]}`. The 13 X05 positions with their reported uncertainties and observation identifiers are in mpc.csv. Match timestamps uniquely within 0.01 s, then measure separation in the tangent plane. The maximum absolute difference is below 1 ms. Twelve matches are alternate measurements of the same exposures, including the five identical source IDs. Use the MPC position in each shared exposure. The extra MPC exposure is 2025-07-23 01:16:08.887 UTC.
- [MPC orbit](https://data.minorplanetcenter.net/api/get-orb) via GET with JSON body `{"desig":"2025 MF442"}`. The fixed starting state in orbit.py is from the CAR block at MJD 61200 TT. The [16 December circular](https://www.minorplanetcenter.net/mpec/K26/K26Y09.html) lists the packed designation K25Mi2F. A circular date does not establish discovery priority.
- [Fink cone search](https://doc.lsst.fink-broker.org/services/api/conesearch/) on the three July 2026 parent positions at Rubin. Query radius 300″, start at UTC JD minus 0.03 d, window 0.06 d, limit 100 rows. The three queries returned 11, 31 and 21 rows. The 57 rows in the target visits break down as 11, 31 and 15. A separate visit on July 14 (2026071300474) contributed six other alerts. Its coverage at the target is uncertain. We do not count it as a fourth detection or a measured upper limit. Fink's midpoint times are TAI. Verify the UTC times, coordinates, band, visit and source identifiers before fitting.
- [Rubin alert cutouts via Fink](https://doc.lsst.fink-broker.org/services/api/imagesearch/) for diaSourceIds 170644228074373219, 170661891883401791 and 170666260150878260. These are the original data underlying the alert detections. The science and difference images share pixels.

## Orbit checks

Integrate a massless particle under the Sun and the nine planetary-system barycenters including Pluto, using DE440s, the X05 observing site, TDB times and iterated light travel time. Integrate the state derivatives with the trajectory. The epoch difference between TT and TDB at the reference epoch is negligible here. Use a six-parameter Cartesian fit. Angles are J2000 ecliptic for the orbital elements and equatorial for sky positions.

In orbit_results.json, aeiq gives barycentric semimajor axis in au, eccentricity, inclination in degrees and perihelion distance in au at MJD 61200. The default weighting assumes independent 0.2″ errors in each coordinate, as in the comparison fit. The uncertainty estimates are local linear errors conditional on that assumption. RMS is the root mean square two-dimensional offset, in arcseconds. The 15-row parent fit recovers a = 43.43 au and RMS = 0.251″. The 16-position combined fit gives χ² = 21.56 for 26 degrees of freedom. Removing one 2025 UTC date at a time yields a = 43.22–43.53 au. This range is a sensitivity test.

The nominal catalog orbit misses the 2026 positions by 126.7–127.0″. Our equal-weight fit to the 13 MPC rows alone has a formal prediction ellipse with a major semiaxis of about 490″ at the first July epoch. Its projection depends strongly on weighting. Adding all three 2026 points raises minimum χ² by only about 1.0. A 32-day arc alone gives a weak prediction.

Each one-night test fits all 13 MPC rows plus one 2026 position. The other two positions play no role in that fit. The tests share data. The two-night tests instead leave out one July position at a time. The alternative weights add 0.10″ in quadrature to the MPC coordinate uncertainties with their reported covariance, or divide the weight of each MPC observation by the number on that UTC date. All three schemes give a maximum one-night-test miss of 0.60″ or less to the quoted precision.

The local check repeats the one-night fit for each of the 57 alerts using the same unconstrained fit. For each of the other visits record the distance to the nearest returned alert, with no cut on fit quality, brightness or reliability. The 54 alternative anchors are a local comparison conditional on these fields and dates. They do not represent the number of trials in the original search. We did not test dynamical resonance, assign priority or claim a new discovery.

## Image checks

Fit the supplied PSF plus a constant sky to each 30 × 30 pixel cutout at the reported position using its per-pixel variance. The quoted signal-to-noise divides the fitted amplitude by its formal standard error. Pixel correlations, template reuse and selection by the alert system preclude interpreting this as independent detection significance. Repeat after masking the brightest pixel within four pixels of the center. The absolute template ratios are all below 1.5. A separate fit with a free centroid provides a diagnostic in pixels. The figure displays sky-subtracted intensity in units of each pixel's standard error from −2.5 to +3.5, with a common display scale and the center marked.

Observations and alert products come from NSF–DOE Vera C. Rubin Observatory. Fink provided public access to the alerts and images. The original Skydex authors made the two-season linkage. This analysis checks the catalog identity and the consistency of that linkage.
