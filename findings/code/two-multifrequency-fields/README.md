# Reproduction notes

Run python check.py in this directory to repeat the numerical tests. Run python -B plot.py preview.webp to regenerate the plate. Dependencies are Python 3, NumPy, SciPy, Astropy, Matplotlib and Pillow. No network is needed. Catalog letters identify files. Read Gaia IDs as text. Coordinates are in degrees. Trial frequencies are in cycles per day.

Times are days. Each photometry file gives time, a brightness proxy increasing with light, its uncertainty and a group label. The G files named Gaia use archive TCB days relative to JD 2455197.5. Millimagnitudes are 2500 log10 of flux divided by median flux. Positive Gaia flux and uncertainty were required. For Gaia mmag series the minimum adopted error is half the median error. ZTF files named ztfg and r use median minus magnitude in mmag. DREAMS z and r are sign-reversed, centred difference counts with times in BJD TDB minus 2460856.5 and integer MJD nights. Period comparisons do not imply a common absolute phase.

The plate uses phase (trial frequency times tabulated day) modulo one. Weighted means and formal errors appear over individual measurements. Fits include offsets and the listed harmonics or frequencies. For a given component all other fitted terms are removed. XP files give GaiaXPy calibrated mean BP/RP flux density and marginal uncertainty in W m^-2 nm^-1. The plotted range is 370 to 940 nm. Adjacent samples are correlated. These are not line-profile fits.

Selection and noise. This is a targeted reanalysis of a preselected sample. For fixed frequencies under independent Gaussian errors the fractional improvement from adding two coefficients has a Beta(1, residual degrees of freedom / 2) null distribution. The script draws 10,000 variates per test with a fixed seed. At a nominal 1% tail threshold one expects 1% false alarms per prespecified null test under this model. These simulations do not calibrate an all-sky search, aliases or host misidentification. The sample contamination rate is unknown.

The group column contains calendar years for Gaia and ZTF, or nights for DREAMS. One year has only a single Gaia observation and contributes no within-year information. ZTF uses HJD minus 2459000, one object ID per colour, zero catflags, one row per exposure, errors below 0.18 mag plus a 10 mmag floor in quadrature, and clipping beyond the greater of 200 mmag and seven scaled MADs. DREAMS uses a six-scaled-MAD cut. The 61-minute term is one alias choice. The comparison is conditional on the full-series trial frequencies. The script transfers coefficients, allowing an offset in each held-out group. It cannot validate frequency selection. The earlier six-night test is historical context and is not reproduced here. The XP spectra are supplied separately.

## TIC 310631509 (Gaia DR4 1302427052735398784), 2026-12-30

Run python verify1302.py to check this update alone or python check.py for both fields and the update. Run python plot1302.py timing.webp to render the comparison. The calculation starts with extracted photometry, seasonal phase estimates and synthetic band fluxes. It does not download survey images or model atmospheres.

### TESS

[TESSCut](https://mast.stsci.edu/tesscut/) at 245.781337527, +24.507477502 deg, 11 by 11 pixels. Camera/CCD by sector: 25 (1/3), 51 (2/1), 52 (1/3), 78 (1/4), 79 (1/3). Times are BTJD minus 3000, i.e. BJD TDB minus 2460000. Keep quality zero, reject bright backgrounds and outliers, fit a sky plane on faint outer pixels and subtract local trends over about 0.1 day. Flux is a weighted mean in electrons/s using a Gaussian fitted to the median core within 1.55 pixels. Weights are inverse local variance. The searches standardize each sector separately and cover 1 cycle/day to 24, 72 or 216 cycles/day. The second search removes the fitted sinusoid at the first peak. A simple circular aperture cross-check recovered the same pair in each combined season. Sector 25 undersamples both cycles.

sector_tests.csv records the original fixed-frequency fits including filter response. Coordinates are zero-based. max_dist is the distance in pixels from the target to the largest amplitude-to-noise ratio in the cutout. Its nearest other TIC entry is 36.58 arcsec away. The 21 arcsec pixels cannot exclude closer blends. SNR uses the median local power within six cycles/day, excluding the central 0.18 cycles/day. It is not a global significance. Estimated semiamplitudes in mmag use a Gaussian flux scale and a boxcar cadence correction.

### Timing and astrometry

The frequencies are 69.000049 and 63.888646 cycles/day in that order (mode 1 and 2). delays.csv uses BJD TDB minus 2460000 in days, phase offsets relative to 0.8 and 1 cycle converted to seconds, and formal errors in seconds. Convert Gaia TCB to TDB and approximate ZTF HJD as UTC with the heliocentric to barycentric correction. Fit both sinusoids plus a constant per season. Resample residual signs in 0.25-day TESS and 2-day ground/Gaia blocks. Omit phase errors over 0.12 cycles. Average each year's offsets with inverse variance weights and compare 2024 minus 2022. The change depends on the reference frequencies. See [Murphy et al. 2014](https://arxiv.org/abs/1404.5649).

al.csv averages Gaia DR4 EPOCH_ASTROMETRY along-scan measurements per visit with at least four accepted CCDs. Columns are JD (TCB), scan angle (degrees), parallax and colour factors, along-scan position and formal error (mas), CCD count. The six nuisance terms account for position, proper motion, parallax and colour. A simple acceleration already reduces the position score from 150 to 120. The dates span only five years.

trial_orbits.csv records exploratory multi-start least-squares fits to a Keplerian light travel delay and the projected motion of the primary, assuming negligible optical light from the companion. We refit separate slopes per frequency and phase offsets per band and frequency. Added error floors are 12 seconds and 0.075 mas. P is years, mean anomaly at JD 2460000, argument and node are radians, inclination is degrees, and masses are solar. fixedM=0 lets the mass vary. ref includes all surveys, noTess omits TESS. The script re-evaluates the ref solutions, not a blind orbit search. At 2.352 kpc with a 1.16 solar mass primary the example gives 0.18 solar masses. At 2.71 kpc with a 1.6 solar mass primary a separate fit gives 0.24. The mass is conditional on the model. Some higher-mass trials hit the 80-year or 0.97 eccentricity limits. Neither the orbit nor a white dwarf identification is secure.

### UV tests

GALEX GR6 coadd 6371443603749733260 includes both FUV visits. Use the coadd once. visits.csv lists the individual GALEX observations, offsets in arcseconds, exposure in seconds, AB magnitudes and 7.5 arcsec aperture counts with sky estimated at 18 to 36 arcsec. SDSS-V DR20, SDSS ID 60345974, MJD 60108, FIRSTCARTON mwm_cb_gaiagalex_boss already used these surveys for target selection.

photometry.csv combines GALEX, PS1 grizy, 2MASS JHKs, WISE W1/W2 and seven Gaia XP windows (390–430, 455–495, 515–560, 610–650, 700–740, 780–845, 880–930 nm). VizieR II/349, II/246, II/328. Errors include systematic floors. XP windows may be correlated. The scores are relative diagnostics.

The two grid files give synthetic flux densities in Jy at 2352 pc for a one-solar-radius primary and a companion at its cooling-model radius. We used [Castelli–Kurucz](https://ssb.stsci.edu/trds/grid/ck04models/), [SVO response curves](https://svo2.cab.inta-csic.es/theory/fps/) and [Montréal synthetic photometry](https://www.astro.umontreal.ca/~bergeron/CoolingModels/), with CCM89 extinction E(B−V)=0.0505 and R_V=3.1. DA and DB denote hydrogen and helium grids. We interpolated the companion's small optical contribution between synthetic bands. The plotted example allows the primary radius to scale within a mass range of 0.65–2.1 solar masses. The fitted hydrogen example has a 55,000 K companion. A featureless hot component also fits. The unrestricted comparison with and without FUV illustrates why this band matters. These fits cannot establish a common origin for the extra UV and timing shifts.

### TIC 310631509 / shared timing and UV tests

Run check.py for all checks or companion.py for this extension. Run plot_clocks.py to write clocks.webp. These scripts reuse delays.csv and al.csv. The figure shows the shared ref fit after projecting out linear shifts in each frequency and a constant per mode and passband. The two panels share one joint fit. The separate prediction test uses sinusoidal timing curves.

For each mode scan 1.5 to 18 years at 0.005-year spacing. Fit a sine and cosine, a linear term for each mode and a zero point per mode and instrument band. Transfer the sine and cosine unchanged and refit only slopes and zero points. Scores are weighted sums of squared residuals with 12 s and 0.075 mas added in quadrature. Shared cadence, phase unwrapping and the initial choice of pulse frequencies limit independence. The ZTF-only transfer changes the other surveys' score from 27.52 to 29.52.

uv_offsets.csv gives east and north differences in arcsec between GALEX FUV and predicted Gaia positions. AIS_15_sg77 visits 3 and 5 are from 2006 and 2007. Propagate [Gaia DR3](https://dc.g-vo.org/tap) field stars with G < 20 and measured proper motion from 2016.0 to 2006.52 and 2007.54. Use the DR4 target position and motion separately. Match the merged source within 1.6 arcsec with the next reference beyond 6 arcsec. Require FUV 14 to 20.8, FUV error <0.35 mag, NUV error <0.12 mag, no FUV artifact and field radius <0.57 deg. Exclude the target from the median correction. With only the four references inside 1600 arcsec in each field the offsets become 0.33 and 0.24 arcsec. These offsets are not binary separations.

orbit_examples.csv and model_flux.csv let readers score four specific examples without redownloading model grids. Distances d are kpc. The adopted parallax in mas is 1/d + bias. The ref and raw cases change both distance and assumed primary mass. P is in years, mean anomaly at BJD 2460000, w and node are radians, inclination is in degrees. M1 and M2 are the pulsator and timing companion masses in solar units. T1 and T2 are primary and UV-source temperatures in K, g1 and g2 are log surface gravities in cgs, MH is primary metallicity in dex and R1 and R2 are radii in solar units. uv_mass refers to the UV source. In the shared rows this equals M2.

We scaled CK04 primary spectra to the fitted radius and interpolated surface gravity using the assumed mass. At E(B-V)=0.0505, for each [Althaus et al. 2013](https://evolgroup.fcaglp.unlp.edu.ar/public/oldpage/TRACKS/tracks_heliumcore.html) track we selected a photometric example before fitting a Keplerian orbit (3 to 80 years, eccentricity up to 0.97). The shared ref and raw examples use 01868.trk and 02390.trk. We interpolated Montreal DA surface fluxes in log temperature at log g=7 and scaled by track radius squared. The grid stops at 7, above both examples' gravities. These approximate colours do not determine atmospheric composition or establish an evolutionary path. We did not weight by time spent on each track.

For a companion mass fraction k and optical flux fraction beta (mean of five XP windows starting at 455 through 780 nm), the shared photocentre coefficient is k-beta. In the separate example a dark timing companion moves the primary and a hot source at the same distance contributes steady light with only linear sky motion. Its dilution gives k*(1-beta). Its spectrum uses the Montreal DB grid. This tests whether the observations distinguish the sources, without modelling a physical triple. The script recomputes each score from component fluxes in Jy, transit positions and timing data at the supplied parameters. Small numerical differences reflect rounding. The sum excludes radial velocities and carries no model complexity penalty. Correlated flux errors, approximate atmosphere models and different model freedoms preclude interpreting score differences as probabilities.

### Additional measurement notes

In each season we removed the strongest signal and searched the remaining light curve.

At 20.87 and 22.54 minutes, the peaks shifted by +225 ± 31 and +236 ± 26 seconds, respectively, from 2022 to 2024. Independent ZTF measurements give shifts of 266 ± 37 and 241 ± 24 seconds, respectively.

GALEX measured far-ultraviolet magnitudes of 18.97 ± 0.12 in 2006 and 18.82 ± 0.17 in 2007. A single star fitted to the full data predicts 20.13 in one model grid. Adding a hot white dwarf gives 18.90. The advantage nearly disappears if we omit the far-ultraviolet band. [SDSS had already selected this target](https://sdss.org/dr20/mwm/programs/cb) using Gaia and GALEX.

We fitted the peak times of each pulse separately across Gaia, ZTF and TESS. The 20.87-minute pulse drifted back and forth by about 153 seconds over a fitted cycle of 6.59 years. The 22.54-minute pulse gave 149 seconds and 6.71 years. These are half the full swings.

The dark line shows one orbit fitted to both sets of times and 174 Gaia positions. We removed a separate timing offset for each passband and a steady drift for each pulse.

We then used the timing curve from one pulse to predict the other. The error score fell from 247 to 19 in one direction and from 351 to 24 in reverse. A curve fitted to ZTF alone did not improve predictions for the other surveys.

After calibration against nearby stars, the GALEX positions lie 0.17 and 0.11 arcseconds from the target. The fitted separation at those dates is about a thousandth of an arcsecond. GALEX cannot tell the stars apart.

We tried two distances and primary masses. In each example a hot helium-core white dwarf could supply about 80% of the far-UV light and account for the timing shifts.

Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

For Gaia DR4 1302427052735398784 we added a 22.54-minute term to a 20.87-minute fit. For DREAMS 56071821 we added 57.93 minutes to a fit with 50.68 and 61.08 minutes. We fixed frequencies selected from the full series, removed a weighted offset from each year or night, and fitted the sine and cosine coefficients using the other groups.

For the Gaia source the second term reduced summed prediction error by 15.5% in G, 14.5% in ZTF g and 5.4% in ZTF r. Omitting the noisiest Gaia visit leaves the rounded gain unchanged. The 20.87-minute term falls at 69.000049 cycles per day. Its proximity to an integer daily frequency led us to test both cycles with TESS.

As a star moves around a companion, its light travels a changing distance to Earth. This could shift both pulses together. Gaia positions alone do not determine the orbit. Changes in the pulsations may also affect the timing.

The proposed orbit poses a puzzle. Stable mass transfer can leave a [low-mass helium white dwarf in an orbit lasting days to weeks](https://doi.org/10.1088/0004-637X/699/1/40). Our examples span years. One way to test the link is to see whether lines from the hot source move in the opposite direction to the pulsating star as the timing curve predicts.

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV gives catalogue periods in minutes. Blanks denote missing or unqueried values.
