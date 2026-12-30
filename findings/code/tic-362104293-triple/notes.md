# TIC 362104293 • Discovery #18 • technical notes

Saurabh Prakash, Independent Researcher • GitHub @lightninGod100 • 2026-12-30 • v1.0

The candidate claim concerns a possible common dynamical origin for timing variations, depth changes and Gaia curvature in a known eclipsing binary. The 16.9-year interpretation is provisional. All numbers below condition on the supplied reductions, noise model and sampled solutions.

## Observations and coordinate conventions

Of 35 TESS sectors searched, 34 supplied 23 primary and 27 secondary minima. Quality-zero normalized PDCSAP, preferentially 120 s SPOC, was fit with cadence-integrated generalized Gaussian profiles, median shapes per eclipse type and quadratic baselines. Require two-sided coverage, depth above six times its error and timing uncertainty below 0.004 d. Keep the most precise event of each type per cycle. Halfcycle encodes twice the integer cycle plus a secondary indicator. The second eclipse falls near phase 0.331. BTJD means BJD on TDB minus 2457000. The original oc_min column is a search reference. Use linear_oc_min for the comparison here.

The 67 Gaia DR4 transits use median along-scan (AL) positions over at least three AGIS-accepted CCDs, formal uncertainty scaled by the square root of the CCD count and extra fitted noise. Epochs include the barycentric and TCB to TDB conversion. Integrate out two position and two proper-motion coefficients and parallax under flat priors. The photocentre orbit in AU enters the parallax column. At the best refined draw the parallax is 10.496 mas, AL residual standard deviation 0.0513 mas and AL χ² 70.02. Gaia spans only about 1,882 days. Extrapolation beyond that arc depends on the model.

The frame points north, east and away from the observer. Jacobi elements refer to the reference eclipse. REBOUND WHFast advances Newtonian trajectories with P_in/32 steps and an eleventh-order corrector. Solve projected minima and add the inner barycentre light delay. The inner eccentricity uses a free e sin ω and an approximate edge-on phase constraint for e cos ω. The actual minima come from integration. Relativistic and tidal precession, spots, additional companions and timing-depth covariance are omitted. A hierarchy cut and approximate eclipse visibility cut provide no guarantee of long-term stability.

## Joint scores at the highest retained posterior draws

|Run|Outer days|ln L timing|ln L AL|ln L depth|Joint ln L|Joint ln posterior|
|---|---:|---:|---:|---:|---:|---:|
|Refined Mode 0, lower start|6169.76|20.04|145.12|343.85|509.01|490.32|
|Refined Mode 0, higher start|6158.84|20.25|144.77|343.78|508.80|490.58|
|Original Mode 0|6291.02|20.05|143.93|343.47|507.45|489.26|
|Original Mode 1, mirror|4987.64|−130.30|135.53|337.64|342.88|324.58|
|Original Mode 2|1766.34|−132.77|115.65|283.01|265.88|245.00|
|Original Mode 3|1604.31|−120.76|58.09|329.43|266.76|249.54|
|Unlinked linear timing control|fixed sky and depth|−128.27|144.77|343.78|360.28|341.44|

The exploratory chains for Modes 1, 2 and 3 got stuck and failed to fit the 50 observed eclipses (timing RMS 6.7–8.5 min versus 0.40 min for the refined long orbit), so none represents an optimized alternative. Mode 3 also leaves 0.19 mas of Gaia residual scatter versus 0.051 mas for the refined orbit.

Natural logs use the sampler's additive constants. Joint ln L sums the three nuisance-marginalized terms including determinant and noise normalizations. The timing covariance includes independent jitter plus a Gaussian shift shared within each sector. The posterior adds explicit parameter priors. These include −2 ln P_out for a log-uniform 700–12000 d period and uniform periastron time over one orbit, sine inclination factors, dwarf mass priors, noise penalties and a broad Gaussian light prior with scale 0.16 about the mass-to-fourth estimate. The inner flux ratio uses the same fourth-power approximation. There is no SED fit. Flat nuisance priors and omitted constants preclude using these scores as absolute evidence. No row is a marginalized mode probability or a guaranteed likelihood maximum. Indeed the lower-start draw has slightly higher likelihood and lower posterior.

The control holds the best refined AL, depth and corresponding prior terms fixed, disconnects timing and profiles a common linear period with separate zero points by generalized least squares. In minutes from BTJD 1706.955 use −1.320920 + 41705.934185 × cycle + 13807.910847 × secondary. Optimize the two timing noise scales with the original penalties (7.778 min independent and zero shared at the boundary), assigning zero log penalty to the three fitted clock coefficients. Its conditional posterior score depends on this convention. It tests the timing link only. No search for the best independent sky and depth model was made. Linear timing RMS is 7.888 min versus 0.402 min for the refined MAP before any sector corrections. The latter is much larger than the inferred extra white noise alone. Original Mode 1 needs 7.76 min white jitter. Modes 2 and 3 require 9.56 and 6.68 min. The original 1650 d estimate came from a periodic timing scan. Its two dynamical starts moved to different periods.

## Sampling and reliability

Four exploratory ensembles ran 8000 steps each. Only the prograde long-period region was refined. From unique original Mode 0 draws with log posterior above 484, separate low and high period halves seeded two disjoint clouds of 48 walkers (starting medians about 6008 and 6262 days). Independent seeds and small perturbations were used. Each refinement ran 10000 steps, saving every fifth step. Drop floor(N_saved/3) from each before pooling. No posterior threshold was applied to the refinements. The 128064 retained rows include correlated and repeated states.

|Quantity|Lower start median|Higher start median|Pooled median [16th, 84th]|
|---|---:|---:|---:|
|Outer period (d)|6190|6182|6186 [5922, 6375]|
|Third mass (solar)|0.353|0.353|0.353 [0.326, 0.382]|
|Mutual inclination (deg)|10.67|10.58|10.62 [9.60, 11.66]|

All 22 median differences are below 0.1σ when σ is the quadrature sum of the two within-ensemble standard deviations. The largest is 0.087 for the outer node, or 0.123 in units of a single pooled standard deviation. This is descriptive agreement within one selected region. These widths are posterior scatter, not errors on the estimated medians. See agreement.csv for both definitions. Pooled e_out is 0.311 [0.292, 0.325], e_in 0.356 [0.346, 0.366], P_in 28.962286 d, beta_G 0.0136 [0.0039, 0.0304]. The median independent, sector and depth jitters are 0.106 min (6.4 seconds), 0.109 min and 0.000221 in fractional flux.

Both results have **converged: false**. Outer orbital elements and masses have walker split R-hat around 1.03–1.07. Inner inclination reaches 1.125 and 1.130, epoch_min and secondary_min about 1.12. The strict rule requires every value below 1.05 and more than 50 autocorrelation times. Roughly 6670 retained steps give only about 16–19 times for inner inclination. The refinements also fail the strict cross-ensemble R-hat < 1.05 gate, with 7 of 23 quantities above 1.05 and a maximum of 1.11 (computed as split R-hat on per-step ensemble means; treating every walker as a chain gives 7 of 23 above 1.05 with a maximum of 1.13). Interacting walkers weaken the interpretation of these diagnostics. Failing even the per-ensemble gate suffices to withhold a convergence claim. All original runs also failed. The longer-period tail favors very low third light. The mass and light priors, including the 1.25 solar upper limit on A, warrant sensitivity checks.

## Depth and apsidal checks

The original 8.49σ statistic is reproducible from sectors.csv. In 34 sectors with 120 s cadence, fit relative depths normalized by type and combined within sector, with a 0.02 relative floor in quadrature and errors inflated by at least the square root of reduced χ² when above unity. The fitted change is +0.1632 ± 0.0192 (8.485σ). The individual eclipse table is a separate reduction of overlapping photometry. It cannot independently reproduce the exact sector statistic.

Regressing eclipses.csv depths on time by type using measured errors plus MAP depth jitter and the same residual inflation gives +0.762 ± 0.068 and +0.158 ± 0.026 percentage points over their respective spans (11.27σ primary and 6.10σ secondary). Against decreasing MAP projected separation the unconstrained slopes are 0.235 and 0.0715 fractional flux per solar radius. This fit reuses the depths. Its formal precision cannot independently validate precession.

For each type the dynamical likelihood integrates a flat depth intercept and positive half-normal slope of scale 0.15 against decreasing projected separation in solar radii. Forecasts use the conditional mean slope, 0.234 and 0.0712. This local approximation assumes stable dilution and ignores limb darkening and contact geometry. In 16 sectors with both types the primary-to-secondary depth ratio rises by 0.195 ± 0.029 (equal-weight linear fit with residual scatter). A common multiplicative dilution would cancel in that ratio. Changing apertures, asymmetric profiles and different contamination between visits remain possible.

The two linear timing residuals correlate at −0.688 in those sectors. Apsidal motion can generate opposing shifts and change eclipse depths in an eccentric binary. Their pair means span −6.97 to +5.49 min, inconsistent with a simple exactly opposite shift alone. Events occur on different dates. This diagnostic cannot exclude a more flexible apsidal model with independent long-term acceleration. Compare matched-aperture depths, durations and multi-season spectroscopy before assigning a unique cause.

## Withheld Gaia velocities

No RVS velocity informed the fit. Match the 31 visits to their Gaia barycentric time corrections in nanoseconds, add to JD 2455197.5 plus obs_time_rv in TCB days and convert to TDB. Propagate the refined MAP with IAS15. Use receding velocities, a separate unweighted mean offset per hypothesis and no amplitude fit in the main comparison. Ignore sub-visit light-time shifts in the velocity evaluation. A contributes most of the estimated light. The tertiary fraction alone does not determine the A/B ratio or the spectral weights.

|Prediction|RMS (km/s)|
|---|---:|
|A including outer motion|2.17|
|A relative to AB only|2.24|
|AB barycentre only|13.76|
|B|44.32|
|C|14.61|
|Constant|13.79|

A gives r = 0.997 and offset −6.89 km/s, but χ² is 199.6 for 31 visits with one offset. The predicted A span is 53.12 km/s. A diagnostic regression freeing the inner and outer velocity scales gives 0.880 and 0.731. Blended lines, template bias or inaccurate masses could suppress the measured swing. The velocities support the inner clock. Their small improvement from adding the outer drift provides limited leverage on the tertiary.

## Prior work screened on 2026-12-30

- Local Skydex revision dbd5dd8f9 had no exact TIC or Gaia identifier match. [ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=362104293) lists CTOI 362104293.01 from 2022-07-22. [TESS EB catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/258/16&TIC=362104293) gives 28.9620253 d. The cached 21 arcsec VizieR VSX cone was empty.
- The archived [Gaia](https://gea.esac.esa.int/archive/) DR4 nss_multiple_orbits row for 1634694931163847552 already reports OrbitalAlternativeJerk with 28.95092 ± 0.00710 d and no second period. Catalogue curvature precedes this analysis.
- [Zenodo](https://zenodo.org/search?q=362104293%20OR%201634694931163847552) returned zero records for the two identifiers queried with OR. Exact identifier searches and text checks of the northern TESS surveys by [Mitnyan et al. (2024)](https://arxiv.org/abs/2402.01486) and [Borkovits et al. (2026), including Rappaport](https://arxiv.org/abs/2604.04004) found no matching identifier in the extracted papers. No earlier joint interpretation was located in this screen. Alternative aliases, ADS, machine-readable supplements, SIMBAD and unindexed or newer records remain incompletely covered. No priority claim is made.

## Reproduction

Use Python 3.12 with rebound==4.4.10 emcee==3.1.6 numpy==2.0.2 scipy pandas astropy==6.1.7 Pillow matplotlib PyYAML. Keep the REBOUND pin because rebound>=5 removed ri_whfast. Run python verify_362104293.py offline. Full archives also check the complete saved arrays. The compact version uses archived diagnostics and common draws. The verifier does not repeat the fit or catalogue queries. Optional MCMC resampling with `fit_triple.py` requires `starts.npy` from the Zenodo archive. The `short2` and `short3` columns in `forecast.csv` come from stuck exploratory chains; do not use them to plan observations.
