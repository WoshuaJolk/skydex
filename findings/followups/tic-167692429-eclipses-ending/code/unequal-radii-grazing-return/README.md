# TIC 167692429 • radius ratio and short-term eclipse geometry

The reference epoch is BJD 2458310.0. Tables below use **barycentric MJD on the TDB scale**, i.e. BJD minus 2400000.5, except that the two periastron elements tau1 and tau2 retain the source convention BJD minus 2400000. The calendar strings in forecast.csv use the barycentric numbers, rounded to minutes. They are not site-specific UT times.

## Reproduce

Python 3.12 with NumPy, SciPy, Numba, REBOUND 5, Matplotlib and Astropy. The numerical runs used NumPy 2.5.5, SciPy 1.18.1, Numba 0.68.1 and REBOUND 5.2.5. Run `python run.py` from this directory to recompute fits, checks and figure without network access. The default command reads grazing.csv as supplied. Use `--saved` for a faster check of the supplied orbital elements and separate profile grid.

For individual steps, in a checkout of Skydex with Josh Ludan's [parent tables](https://github.com/macrogrants/skydex/tree/main/findings/code/tic-167692429-eclipses-ending), run

```sh
p=../../../../code/tic-167692429-eclipses-ending
python analyse.py --parent "$p" --output results
python crosscheck.py qlp.csv > results/crosscheck.csv
python figure.py --tables results --output results/figure.webp
```

The orbit fits take several minutes on one CPU. To skip optimization and evaluate the supplied solutions, add `--saved` to the first command. The aperture fits still run. The second command is the independent, more flexible grid comparison. These commands need no internet access.

To re-extract the 10-minute SAP samples from MAST or redo the 200-second secondary-eclipse check, run

```sh
python aperture.py "$p" results
python grazing.py --solutions results --output results
```

Both commands use public [MIT Quick-Look Pipeline high-level products](https://doi.org/10.17909/t9-r086-e880) from TESS full-frame images. The scripts contain exact product URLs and file hashes. They can instead use local files named qlp36.fits, qlp37.fits, etc. with `--local DIR`. The QLP and SPOC reductions use the same telescope. Treat them as checks of processing choices.

## Central eclipses

[Borkovits et al. 2020, Table 4](https://arxiv.org/abs/2002.06902) list two stellar-evolution solutions. Their central absolute radii give 1.822/1.800 and 1.847/1.854 for k = R_B/R_A. These ratios of published numbers are not a posterior distribution for k. [Borkovits 2022, Fig. 5](https://arxiv.org/abs/2201.01243) identified central eclipses in 2020–21. Here A is behind at main eclipse and B behind at secondary eclipse. A smaller B can spend over an hour completely hidden at the secondary while the main eclipse is annular.

Use the last four consecutive sectors of that season (36–39), the same-sector midpoint from tess_eclipses.csv, |time difference| < 0.4 d, finite SAP_FLUX and QUALITY = 0. Require 100 samples. coverage.csv includes the three failed windows. qlp.csv has the 1,485 retained samples in 13 eclipses. SAP_FLUX is the aperture product before the QLP spline detrending.

* **radii.csv** gives a separate fit to every event. Use a straight baseline and free eclipse amplitude, midpoint, projected impact b, projected speed and k. Distances are in units of R_A + R_B. To approximate the curvature near each conjunction we use d² = b² + [w sin(gt)/g]² with g = 0.033 or 0.021 per hour at the main or secondary eclipse. The surface intensity is 1 − u(1 − μ) − 0.2(1 − μ)², 0 ≤ u ≤ 0.8 and μ is the direction cosine. Integrate by annuli and three subintervals per exposure. Both smaller and larger B are tried. Reoptimize all other parameters with k held at 1 within 10⁻⁷.
* **crosscheck.csv** independently uses constant-speed projected chords, vertically integrated strips split at the common chord, and five Gauss nodes per exposure. Fit a baseline, duration, midpoint, b, amplitude and all nonnegative quadratic limb laws monotone in μ per event. Nonnegative combinations of 1, μ² and 2μ−μ² have precisely that property. This allows even unphysical source amplitudes so the equal-size model has considerable freedom. For each trial ratio, pooled RMS in parts per thousand is 1000 × sqrt(sum(sse)/sum(n)). The 43-point grid includes 0.95 through 1.05 in steps of 0.01. Minima refer to sampled points, without a claim that the continuous global optimum is known.
* Stellar disks are assumed spherical. Results are conditional on the model class, baselines and reduction. Neither fit constrains the evolutionary state of either star.

## Dynamical refits

Use 158 times and 9,815 twenty-minute SPOC bins for 154 of the events in tess_eclipses.csv and tess_light_curve.csv. The four events without a SPOC profile still contribute a midpoint. The QLP samples are not fitted here. Use the orbital elements of Table 4 as approximate starting values and regularizers. The rounded central parameters alone do not phase-connect the record with this implementation. Start the instantaneous inner period 0.004 d longer to recover the correct cycle and leave it unpenalized in both fitting stages. This is not an attempt to reproduce the authors' original chain.

* Integrate three point masses using IAS15 in Jacobi initial coordinates. Positive z points away. Use individual apparent sky positions x − v_x z/c to first order. The derivative retains the dominant internal acceleration correction. Solve for a stationary sky distance near the measured midpoint, check the sign of z and compute separation and transverse velocity. During optimization one Newton step suffices once times are close. Recompute to convergence for all reported events and check IAS15 precision. No tides, rotation, relativistic forces or additional companions are included.
* Convert the SPOC magnitude bins to flux losses. Center the shape model on the supplied event midpoint, using the predicted minimum distance and speed. Within each eclipse use the local projected harmonic arc at the Newtonian central acceleration, integrated over each 20-minute bin. The two stars have independent linear limb coefficients and a shared fixed quadratic term v. Sector-wide offsets in dilution are accommodated by a regularized multiplicative correction on losses. A test sector receives no fitted correction.
* Fit times first, then jointly minimize a sum of weighted squares for timings, fluxes, sector corrections and parameter offsets. solve.py gives exact centers, widths and bounds. The typical weights are 0.5 min for timing, 4 × (0.0006 + 0.004 × published depth in mag) for a flux bin and 4% for a sector scale. These are working weights allowing for correlated bins. Neither the scores nor the scatter across experiments are formal likelihoods or confidence limits. The source orbits partly used the earliest TESS data, so these regularizers are not independent evidence.
* **solutions.csv** lists days, degrees, mass ratios, inner mass in solar units, radii in units of the initial inner semimajor axis, limb coefficients and effective source fractions. The nominal width for q1 is 0.10. The two `-q` controls use the respective narrower table widths. The SB2 control centers q1 on the ratio of the two Gaia DR4 velocity amplitudes from the parent gaia_dr4_values.csv with width 0.03. The nominal and pre runs start from the two different orbital solutions but impose no stellar track relation. Other runs vary v, integration width of the bins, light-time convention, dilution tolerance, regularization and relative timing/shape weights. Seven refits each remove a different block of six consecutive observed sectors.
* **holdout.csv** compares the fit through sector 95 to all nine sector 96–98 main eclipses. The phase offsets are computed from the observed minus predicted event times when testing each withheld light curve. Listed magnitude depths compare the model peak with the published bell-fit depth, different estimators. The later observations were already public, making this a retrospective test. ATLAS c and TESS passbands also differ.
* **forecast.csv** covers 46 primary conjunctions following the last measured event. The parent ephemeris identifies cycle numbers only. The nominal three-body calculation predicts each conjunction independently. The signed geometric margin is 1 − d/(R_A + R_B). A positive margin indicates overlap. Small uncertainties in the effective stellar edges could readily change the sign of a predicted near-miss.

## A sensitivity check at the relevant brightness scale

The ten sectors with grazing or missing *secondary* eclipses give a more demanding check than the much stronger main eclipses. These windows are absent from the fit. The weakness of the secondaries was already known from the parent, so this check was not blind.

* secondary.csv compares model peaks with the parent's weaker, time-averaged measurements in tess_second_eclipse_2025.csv. The two estimators differ, particularly for shallow, narrow eclipses.
* grazing.py instead evaluates the model at actual QLP times in sectors 87–90 and 93–98. Use the fit through sector 95, 200 s integrations, QUALITY = 0, finite SAP_FLUX and DET_FLUX, both above 0.8. Use a one-hour core centered at each modeled secondary conjunction and the two flanks 2–5 h away. Require at least 12 core samples and 36 on each side. Divide core fluxes by a baseline through the two median flank fluxes at median times, average, then convert to millimagnitudes.
* grazing.csv gives the 24 qualifying windows. The first ten return mean dimming of 0.916 mmag vs predicted 1.226, with 0.391 mmag mean absolute error. The other 14 give a mean of −0.169 vs predicted zero. offsets.csv applies the same measurement to nearby empty windows at shifts of ±10 to ±48 h in 2 h increments. These overlap and are correlated. Their 95th percentiles in grazing.csv illustrate the local noise floor, not independent significance estimates. Use the SAP values for the reported means.
* Redo numerical checks and summaries with `python verify.py --parent "$p"` from this directory. To evaluate newly generated tables, use `--tables results` after all commands above. Direct IAS15 integration at each of the 29,445 SPOC sub-bin times differs from the local arc approximation by 3.3 parts per million RMS in binned flux, 41 ppm maximum. The same stellar light-time convention is used in both.
* The near-threshold secondary residuals and the held-out main-eclipse errors are appreciable compared with the predicted August 2026 signals. The model supplies an archival test. No matching August 2026 observation is claimed.

## Inputs from the parent

The four tables used directly have the following SHA-256 digests in their original byte representation. Git line-ending conversion can change the digest.

| File | SHA-256 |
|---|---|
| tess_eclipses.csv | f326d26a5637b8f01fc423fd4dbbde432290de5a4f9a81f1b4d86bb6e16f3862 |
| tess_light_curve.csv | 8b8af6bdf5678c8a656c4805fadd3a36c688a90e3b400b4fe4c6fc203be05eff |
| atlas_images.csv | 5d9dd2fa4c73d21fc0c807cce384e2e873f9334f804d34a6363fb418723bd244 |
| tess_second_eclipse_2025.csv | 5f5a9edf162aec02f618ed476f2cf6f5160bf9e20f6a65733ba788f8b7299a95 |

OpenAI Codex implemented and ran the analysis, including a separate implementation of the limb-law comparison, and drafted the accompanying text.
