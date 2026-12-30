# Reproduction notes

Run python check.py in this directory to repeat the numerical tests. Run python -B plot.py preview.webp to regenerate the plate. Dependencies are Python 3, NumPy, SciPy, Astropy, Matplotlib and Pillow. No network is needed. Catalog letters identify files. Read Gaia IDs as text. Coordinates are in degrees. Trial frequencies are in cycles per day.

Times are days. Each photometry file gives time, a brightness proxy increasing with light, its uncertainty and a group label. The G files named Gaia use archive TCB days relative to JD 2455197.5. Millimagnitudes are 2500 log10 of flux divided by median flux. Positive Gaia flux and uncertainty were required. For Gaia mmag series the minimum adopted error is half the median error. ZTF files named ztfg and r use median minus magnitude in mmag. DREAMS z and r are sign-reversed, centred difference counts with times in BJD TDB minus 2460856.5 and integer MJD nights. Period comparisons do not imply a common absolute phase.

The plate uses phase (trial frequency times tabulated day) modulo one. Weighted means and formal errors appear over individual measurements. Fits include offsets and the listed harmonics or frequencies. For a given component all other fitted terms are removed. The DREAMS counterpart XP file gives GaiaXPy calibrated mean BP/RP flux density and marginal uncertainty in W m^-2 nm^-1. The plotted range is 370 to 940 nm. Adjacent samples are correlated. These are not line-profile fits.

Selection and noise. This is a targeted reanalysis of a preselected sample. For fixed frequencies under independent Gaussian errors the fractional improvement from adding two coefficients has a Beta(1, residual degrees of freedom / 2) null distribution. The script draws 10,000 variates per test with a fixed seed. At a nominal 1% tail threshold one expects 1% false alarms per prespecified null test under this model. These simulations do not calibrate an all-sky search, aliases or host misidentification. The sample contamination rate is unknown.

The group column contains calendar years for Gaia and ZTF, or nights for DREAMS. One year has only a single Gaia observation and contributes no within-year information. ZTF uses HJD minus 2459000, one object ID per colour, zero catflags, one row per exposure, errors below 0.18 mag plus a 10 mmag floor in quadrature, and clipping beyond the greater of 200 mmag and seven scaled MADs. DREAMS uses a six-scaled-MAD cut. The 61-minute term is one alias choice. The comparison is conditional on the full-series trial frequencies. The script transfers coefficients, allowing an offset in each held-out group. It cannot validate frequency selection. The earlier six-night test is historical context and is not reproduced here. The XP spectrum of the DREAMS counterpart is supplied separately.

## TIC 310631509 (Gaia DR4 1302427052735398784), 2026-12-30

Run python verify1302.py to check this update alone or python check.py for both fields and the update. The calculation starts with extracted photometry. It requires no network access.

### TESS

[TESSCut](https://mast.stsci.edu/tesscut/) at 245.781337527, +24.507477502 deg, 11 by 11 pixels. Camera/CCD by sector: 25 (1/3), 51 (2/1), 52 (1/3), 78 (1/4), 79 (1/3). Times are BTJD minus 3000, i.e. BJD TDB minus 2460000. Keep quality zero, reject bright backgrounds and outliers, fit a sky plane on faint outer pixels and subtract local trends over about 0.1 day. Flux is a weighted mean in electrons/s using a Gaussian fitted to the median core within 1.55 pixels. Weights are inverse local variance. The searches standardize each sector separately and cover 1 cycle/day to 24, 72 or 216 cycles/day. The second search removes the fitted sinusoid at the first peak. A simple circular aperture cross-check recovered the same pair in each combined season. Sector 25 undersamples both cycles.

sector_tests.csv records the original fixed-frequency fits including filter response. Coordinates are zero-based. max_dist is the distance in pixels from the target to the largest amplitude-to-noise ratio in the cutout. Its nearest other TIC entry is 36.58 arcsec away. The 21 arcsec pixels cannot exclude closer blends. SNR uses the median local power within six cycles/day, excluding the central 0.18 cycles/day. It is not a global significance. Estimated semiamplitudes in mmag use a Gaussian flux scale and a boxcar cadence correction.

### Catalogue flags

We compared each trial period with the Gaia DR4 LS and hybrid catalogue results to within 0.1%. The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. These flags apply to Gaia measurements. Neither a different period nor a low scan flag establishes priority.
