# A conditional distance for the likely match to JPB25

Marielle R. Eduardo and collaborators discovered and reported the candidate. Wentao Li, Samir Mohammad and Mithil Salunkhe remeasured the images, with AI assistance from GPT-6.3 Astra (OpenAI).

**Result to check.** If the three detections below form a single orbit, the best curvature distance is 45.02 au. Under the assumptions below its formal uncertainty is 0.17 au. Identification with JPB25 and a physical link among the detections are separate issues. The short arc constrains distance much better than orbital energy. The observations are those of the original survey.

## Running the calculations

Use Python 3.11 or newer with NumPy, SciPy and pandas. The default command reads small numerical tables supplied here. It needs no network, ephemeris downloads, browser or local configuration.

```sh
cd findings/code/jpb25-webb-three-visit-distance
python3 -B replay.py
```

Expected results include one selected triple, A–C predictions at B missing by 0.0053″ at 45.0174 au and 0.3211″ at 54.7 au for zero radial velocity, and a separate 24 January fixed-position signal-to-noise of −2.19. The replay checks the acquisition and translated fields, refits the 18 integrations, scans the distance locus, propagates the errors, compares the orbital limits and recomputes the 24 January control counts. The table checks allow numerical rounding. Fitting faint sources can change the last few digits with different libraries.

For the images add Matplotlib and Pillow with WebP support. The plotting script renders both figures from the supplied tables into a directory of your choice.

```sh
python3 -B render.py myplots
```

To compare with the public products add Astropy and requests. The three optional steps below use the same cache. Combined downloads are about 1.75 GB. A different working directory for the cache is fine. Omit `--download` when reading local copies of the products.

```sh
python3 -B archive.py cache --step fields --download
python3 -B archive.py cache --step catalogs --download
python3 -B archive.py cache --step pixels --download
```

The first step checks the two displayed frames from four calibrated images. The second re-extracts peaks from 14 images, reconstructs the cuts and checks the field registrations. The third checks the six sets of three integration times, registration against saved fiducials, WCS maps and the numerical pixel samples. The archive check takes the candidate seeds and fiducial lists in `exposures.json` as inputs. It does not rerun the survey discovery pipeline. The variant centroids and auxiliary January search statistics are supplied as derived inputs. The optional code audits the primary measurements.

## Observations and provenance

[Eduardo et al., The Luminosity Function of Ultra-Faint Trans-Neptunian Objects Detected by JWST](https://arxiv.org/abs/2609.09044), Table 1, sections V.2–V.3, equations 14–15 and Appendices B–C, is the discovery reference. We used the public v1 text. Table 1 and Appendix B describe one appearance in survey epoch 2 and two in epoch 3. We label these A, B and C in chronological order. A, B and C are visit labels here, distinct from the survey sample labels. The 24 January epoch is treated separately.

| Visit | MJD TDB | ICRS RA (deg) | ICRS Dec (deg) | NIRCam epoch, tile, detector | S/N here | Table 1 S/N |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| A | 59973.50634746 | 209.33028311 | −10.92949377 | 2, 11, B1 | 7.28 | 8.6 |
| B | 59979.13101373 | 209.32639545 | −10.92747127 | 3, 6, B2 | 12.38 | 12.2 |
| C | 59979.59499241 | 209.32555493 | −10.92711968 | 3, 11, B1 | 8.97 | 8.7 |

Rounded offsets from MJD 59974 are −0.494, +5.131 and +5.595 days. The page coordinates refer to visit B with the date in UTC. Coordinates follow the first A exposure’s astrometric frame. Extra digits preserve the relative astrometry and do not describe absolute accuracy. F150W2 was used throughout the fit.

The discovery team’s [auxiliary dataset](https://doi.org/10.11570/26.0008) is described in Appendix C. Its DataCite metadata matched the title. We could not retrieve the position table. A direct comparison, with frame offsets accounted for, has priority over our indirect identification. We do not know the team’s exact treatment of B. We draw no conclusion about a software error, a change to their population estimates or a new dynamical classification.

This work uses observations made with the NASA/ESA/CSA James Webb Space Telescope, associated with program 1568, PI David Trilling. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-03127. [MAST dataset](https://doi.org/10.17909/ekq3-rz42). [STScI data acknowledgments](https://archive.stsci.edu/publishing/mission-acknowledgements). The posted images and tables are derived products.

- `products.csv` gives the 20 primary public MAST URLs, release and acquisition dates, file names, byte counts and SHA-256 hashes. For `_cal.fits` we used bytes 0 through 17,279,999 including the primary header and SCI array. An incomplete-file warning from Astropy is normal for this prefix. For `_rateints.fits` the hash is of the entire file. Reprocessing can change a product while retaining its name. If hashes change, compare the header versions in `exposures.json` and repeat the measurements before interpreting discrepancies.
- `webb.csv` contains a short extract from [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/). Request vector table 2, target −170, center 500@0, geometric ICRF equatorial states in au and au/day, every 12 hours from MJD 59966.5 through 59981.5 TDB. The source was JWST_merged with DE441. Positions and velocities enter a cubic Hermite interpolant.
- `planets.csv` gives the Sun and system barycenters 1 through 8 relative to 0 at JD 2459974.5 TDB, ICRF, au, au/day, with gravitational parameters in au³/day². Positions and velocities use [DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) and 149597870.7 km/au. Kernel SHA-256 is `c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2`.
- `aperture.csv` is the F150W2, CLEAR radius and encircled-energy subset of [STScI CRDS](https://jwst-crds.stsci.edu/) file `jwst_nircam_apcorr_0005.fits`, SHA-256 `46ac272bae479cd4a736a9e063e6a5f91c54663f9977e607f1c116f53ba1435c`. This supplies an approximate circular point-spread function. It cannot represent every subpixel and field-dependent feature.

## Identification and controls

We selected candidate visits from the three times. The search covered B1, B2 and B3 for A, B2 and B4 for B, and B1 and B3 for C. It covers a subset of the survey. We removed row and column backgrounds in calibrated images and identified local peaks in a difference of Gaussians at 0.89 and 4 pixels. The minimum peak score was 2.95. After registering the two dithers, we paired peaks within 0.85 arcsec/hour times the interval plus 0.025″. The sum of scores divided by √2 had to exceed 5.25, the two widths had to exceed 0.5 pixels and the flux estimates had to agree within 12 nJy.

`within.csv` reports the dither shifts. The three `pairs*.csv` files retain pairs farther than 0.06″ from the nearest other-visit pair. X and Y are RA and Dec relative to 209.35°, −10.9°, scaled by 3540 and 3600 per degree respectively. Their velocities use the same scales per hour. After correcting this approximate RA scale and selecting 4–35 nJy, `selection.py` considers B–C separations of 0.2–9″. It solves the linearized reflex-motion relation for distance using all three visits. Constraints include 36–450 au, a transverse residual below 0.75″ extrapolated to A, an approximate bound-speed cut with a 0.012″/h allowance, and within-visit rate discrepancies below 0.39″/h. `triples.csv` records the nominal survivor. The initial 44.725 au is an acquisition estimate only.

One solution survives at nominal cuts, two at 1.2 times the two residual tolerances and 50 at twice the tolerances. Reversing Webb’s reflex motion gives zero at the nominal cuts. Shifting the entire A catalog by 2–8″ gives at least one solution in 221 of 256 trials. Of these, 28 trials have a rank equal to or better than the nominal match. Rank is the sum of squared differences from the published three S/N values, plus 20 times the squared positional residual in arcseconds and 35 times the mean squared velocity residual in (arcsec/hour)². All 28 reuse the same B and C pair. None also matched the published upper-distance inclination within 2° and minimum eccentricity within 0.04. Those are retrospective comparison widths. `shifts.csv` is a diagnostic of accidental matches with the actual B and C fields retained. The trials overlap, can move real sources, and do not yield a formal false-association probability.

## Pixel measurement and curvature

We registered the six calibrated images to the first A exposure using robust affine fits to field sources. The secondary images retained 37–251 ties with one-axis scatter 3.4–8.3 mas and estimated local intercept errors of 0.5–2.6 mas. `offsets.csv` lists the fits in arcseconds. A working floor of 3.8 mas per visit per axis allows additional local error. The true covariance across pointings and shared reference stars is unknown.

`exposures.json` lists the calibration, zero-based crop origin, fiducials, integration offsets, local astrometric map and starting track for each integration. The starts were obtained by fitting the preliminary three positions with zero radial speed. The nonlinear fit then permits separate corrections of ±22 mas in each position and ±0.18″/h in each rate per visit. All are interior. This is a local measurement after selection. B was used in selection.

`pixels0.csv` through `pixels5.csv` follow exposure order in that JSON. Each row gives integration number k, crop x and y, row-subtracted signal and assigned standard error in approximate nJy/pixel. The conversion is PHOTMJSR × PIXAR_SR × 10¹⁵ applied to DN/s. We reject nonzero data-quality flags, estimate row levels outside 10 pixels of the seed, and take the larger of ERR and 0.78 times the robust local scatter. The six B integrations include the full trial locus. Other samples extend to 9 pixels. Aperture scaling and detector response limit absolute photometry.

`photometry.py` fits a constant flux for each visit with a separate background plane per integration within 6 pixels. It differentiates encircled energy with respect to squared radius and joins an exponential core. The profile is trailed with the slope-estimation weights of a uniformly spaced detector ramp. `integrations.csv` gives the single-integration estimates. `visits.csv` gives positions, rate components ve and vn in arcsec/hour, errors, signal-to-noise S and fitted offsets. `covariance.json` gives the formal position and rate covariance in east, north, east-rate, north-rate order. Correlated pixels and imperfections in the point-spread function are omitted.

For a geometric check, linearly interpolating A and C to the time of B leaves an east and north residual of (+1.698, −0.614)″ in a tangent plane. The corresponding Webb displacement, corrected for changing line-of-sight projection, gives 45.007 au in a constant-depth approximation.

`geometry.py` instead propagates a barycentric state about MJD 59974 TDB with acceleration and its time derivative due to the Sun and planets, iterating light travel time. This short Taylor expansion is for these six days only. At fixed barycentric radius and radial velocity it solves for two position and two velocity components to pass through A and C. Minimizing the squared angular miss at B gives 45.0174 au. `intervals.py` perturbs each position by its Cholesky error components and propagates the finite-difference derivatives. Gaussian, independent registration floors of 3.8, 10 and 30 mas give respective formal uncertainties of 0.168, 0.355 and 1.020 au. None includes uncertainty about the association itself.

`grid.csv` scans 161 radial speeds per distance from −0.004 to +0.004 au/day, retaining the escape-speed ratio for a bound-orbit filter. `variants.csv` varies the registration (affine, nearest-source median or full median), the profile scale and aperture (0.85 and 5 pixels, or 1.15 and 7 pixels), or the quality mask (reject only bits 0 and 1). Combined with three assumed radial speeds these reductions yield 44.958–45.041 au. Eccentricity can vary from 0.026 to 0.98. A precise orbit class cannot be inferred.

`locus.csv` gives forced photometry in B at zero radial speed. Trial centers and trail rates follow the A–C solution at each radius. The background calibration is fixed across the scan. Combined S/N is 12.06 at 45.0174 au with dither values 7.91 and 9.11. Among 125 points evenly spaced in inverse distance over 54.7–279.4 au the maximum is 1.56. The samples are highly correlated. B participated in target selection and in the estimate of the optimum distance. No independent detection significance follows from this scan.

## Evidence for and against the association

At 54.7 and 279.4 au the A–C pair gives inclinations 3.349° and 164.518°, minimum eccentricities 0.051 and 0.080, and minimum semimajor axes 57.65 and 258.60 au. Table 1 gives 3.3° and 164.4°, 0.05 and 0.08, and 57.6 and 258.4 au. The endpoint calculation fixes the velocity along the nominal pointing at zero, as an approximation to the paper’s convention. Moving A and C by a few milliarcseconds and the trial radii within rounding precision can reproduce all the rounded values. This consistency check fits to published numbers. The quantities share the same geometry and are not independent constraints. A–B gives 155.66° and 0.608 at the upper endpoint, and B–C would be unbound there.

We also tested motion within each visit. In `motion.py` every template sees the same background-subtracted pixels. We refit a nonnegative flux and a free center within ±0.05″ per coordinate from nine starts. A positive sign follows the nominal motion, zero is stationary and a negative sign reverses the displacements and trails about the visit midpoint. Relative to forward motion, the stationary fit changes χ² by −0.24 at A, +58.18 at B and +18.97 at C. A slightly prefers the reversed template by 2.90. The reversed solutions for B and C reach the center bounds. The full values in `motion.csv` support motion at B and C but cannot distinguish the predicted slow motion at A from a stationary source. These comparisons depend on the assumed profile and pixel errors.

There is real tension in the short-exposure rates. `rates.csv` shows A’s measured north component of −0.120 ± 0.039″/h versus −0.001″/h predicted. Its difference corresponds to 24 mas across 12 minutes. A combined position and rate fit gives χ² 19.34 on 7 degrees of freedom. A hypothetical additional rate error of 0.025″/h gives 12.71 on 7, with little effect on the distance. This tests sensitivity and does not establish that the errors were underestimated. Using only A and C positions and rates gives a much less constrained optimum near 60 au with χ² 13.78 on 3. `sensitivity.py` and `profiles.csv` use linearized least squares at each distance with the supplied covariance. Our rate model is a separate diagnostic. We do not reproduce the discovery team’s likelihood.

## Separate check on 24 January 2023

The discovery paper already reported a missing first epoch. We excluded this date throughout the preceding work. In GO 1568 epoch 1 tile 6, detector B2, both F150W2 exposures of `jw01568001006_02101` covered the extrapolation. At the fixed zero-radial-speed prediction the sum of matched-filter numerators divided by the square root of the summed weights was −2.19 (`jan-fixed.csv`). This is a failed prediction at the central position.

An exploratory uncertainty search shifted both exposures together over 869 positions at 0.012″ spacing. It covered three propagated standard deviations, a bound-speed allowance and a 0.015″ margin. After subtracting the later two epochs as a background estimate, the largest signal was about 10.4 nJy, offset (+0.068, −0.024)″ east and north. A stationary template also returned 9.2 nJy there. Among 9,208 valid translated searches, 40 had at least this large a positive maximum and 33 had an equally extreme negative minimum. The control maps share sky and detector structure. The excess does not uniquely select the predicted motion.

`jan-check.csv` and `jan-control-*.csv` record the forward (+1), stationary (0) and reversed (−1) tests. Row zero in each control table is the target. Other rows give sky translations in arcseconds, the maximum and minimum background-subtracted amplitudes in approximate nJy and a validity flag requiring over 95% grid coverage. The replay verifies these summaries from the derived extrema. A further check in simultaneous long-wave images gave inconclusive results. The middle source lacked a complete exposure pair there, and the other two yielded weak measurements after static-sky subtraction. We use no color constraint. It does not reconstruct a fourth visit or use the nearby peak as confirmation.

## Additional checks on the background

An exploratory four-visit fit including the displaced 24 January peak was used only for these cross-checks. It did not supply the main distance or its errors. In the same field at A’s location, using the other two survey epochs as a background estimate gives 12.38 nJy excess in F150W2 with local scatter 1.80 nJy. This argues against a persistent star there, while leaving a transient or a mistaken link possible.

`aux-exposures.csv` gives the individual estimates from the calibrated images listed in `aux-products.csv`. `auxiliary.csv` gives the average on-target flux, average at the same sky position in the other epochs and their difference, in nJy, for visits 0–2 (A–C) and 3 (the displaced January position). Average the two target dithers and subtract the mean over those dithers at the two other epochs at the same pointing. Incomplete pairs have no joint score. Each local scatter estimate uses 1.4826 times the median absolute deviation over displaced templates within a ±0.65″ box excluding the central 0.21″. These overlapping tests reuse positions estimated from the data. The reported scores are not blind detection significances. The derived auxiliary records are included for inspection and do not enter the replay.

## Reading the figures

`sky1.csv` and `sky2.csv` are the filtered, registered 4 February fields, one per visit at 0.03″ per sample. Each averages the two calibrated dithers on the same fixed sky grid. A Gaussian of width 0.86 samples minus a broader 5-sample Gaussian suppresses background structure. Both frames use the same nonlinear intensity stretch and false color. The display is rotated so motion is toward the right. The gold marks indicate measured positions. The distance figure shows the zero-radial-speed photometry in `locus.csv`. The horizontal axis is linear in inverse distance.
