# Testing the eclipse period of Gaia DR4 1157310724961055104

TIC 443715016 · 2MASS J15103037+0625134 · AV3_151030.36+062513.1 · 29 December 2026

## Reproduce the measurements

Use Python 3.12, NumPy 2.5, pandas 3.1, SciPy 1.18, Astropy 8 and Matplotlib 3.11. Run in a scratch directory with the path to this code directory in CODE. The scripts read the supplied tables from beside the scripts, need no network access and write results.json, ground.json and figure.webp in the current directory.

```sh
python3 "$CODE/check.py"
python3 "$CODE/ground.py"
python3 "$CODE/figure.py"
```

The 25.62656-day test period and BJD TDB 2459714.9889 reference time came from a preliminary Gaia and TESS eclipse fit before inspection of ASAS-SN. The earlier fit included a possible secondary in flagged data. Here the timing calculation checks which periods remain possible **without** relying on that event or a detailed eclipse profile. The extra decimals fix the prediction for replication. No formal period uncertainty is implied. The ASAS-SN measurement windows were selected to sample the central parts of the TESS events. This is an archival analysis without preregistration.

## TESS and Gaia

- **Time system.** All reduced times are BJD TDB minus 2457000. Use the times delivered by TESScut. Convert Gaia times from TCB with Astropy. The archive time origin is JD 2455197.5. For velocities and positions apply the supplied barycentric corrections first.
- **Aperture.** TESScut returned 3,399 cadences. Keep the 2,524 with finite times, finite images and a nonzero corner pixel. Fit a spatial plane to a fixed faint-pixel mask, clipping residuals. Use 3 × 3 apertures centered at zero-based (column,row) (9,8) for the target and (6,11), (4,8), (6,6) for controls a, b, c. The core column sums two central pixels in column 9. Fluxes have no dilution correction. The main comparison uses 1,558 quality-zero cadences. A gap above 0.011 d breaks a run. Flag 2048 means predicted Earth or Moon stray light in the camera field ([TESS product guide](https://archive.stsci.edu/files/live/sites/mast/files/home/missions-and-data/active-missions/tess/_documents/EXP-TESS-ARC-ICD-TM-0014-Rev-F.pdf#page=56)).
- **Short period.** Convert Gaia's variability frequency to 4.38917257 d. Local error propagation gives 0.00011514 d and cannot account for aliases. Use the catalog reference time and primary phase. Three of six predicted centers in the sector have quality-zero coverage. The observed 5.79166-day run spans more than a full cycle throughout ±5 formal errors, with no interval longer than 10.001 minutes. Normalize by the run median. Inject periodic Gaussians over 21 evenly spaced periods covering this range and 720 phases each. Average over five sub-exposure times. Require a five-sample mean drop over 1.5% within 0.025 d of the injected center. All trials recover both the 3% deep, 1.75-hour FWHM template and, in separate trials, a 30% deep, 30-minute template. The deepest actual five-sample drop is 0.75%. These are recovery tests on extracted flux and do not give a completeness limit for other profiles or evolving eclipses.
- **Deep event.** Fit a symmetric generalized Gaussian and a linear local baseline, varying the aperture, baseline extent and inclusion of flag 2048. All eight fitted centers lie within 0.0001 d of BTJD 2714.9889. The six exposures within ±0.02 d are unflagged. Their mean drop is 34.5% against a line fitted to unflagged points 0.18–0.32 d away, all on the later side. Including flag 2048 for a two-sided baseline gives 34.7%. The fitted peak is deeper than this window average. Only the deep event enters the primary timing analysis.
- **Location.** Difference images use measurements with quality 0 or 2048 and subtract a per-pixel time trend using both sides. Compare loss centroids in 3, 5 and 7 pixel square boxes with the proper-motion-propagated Gaia position in the cutout WCS. Using outer baseline limits of 0.32 and 0.46 d gives offsets of 0.06–0.12 pixel for the deep event. These are sensitivity checks with shared data. A G = 20.95 neighbor is 9.7 arcsec away. The nearest other source brighter than G = 20 is 33.6 arcsec away. A TESS pixel spans about 21 arcsec. An unresolved blend remains possible.
- **Timing intervals.** Fix the TESS center and try all integer cycle counts giving periods of 1–1300 days for the same recurring primary. Require the three faint Gaia times to be within 0.07 d of their respective centers. Each time difference D and count n gives an interval (D ± 0.07)/n. The two closely spaced Gaia points must share a cycle. Intersect the ranges, then remove intervals that place a bright Gaia measurement or an unflagged TESS point outside the known event (±0.14 d) within 0.02 d of a predicted center. Of 166 initial cycle-count pairs, only 52 and 83 cycles back from TESS survive, giving 25.62568–25.62695 d. Shifting the center by −0.005, 0 or +0.005 d, the faint tolerance to 0.05, 0.08 or 0.10 d, and the bright exclusion to 0.01 or 0.03 d yields the same counts in 18 combinations. These bounds describe timing compatibility. They have no confidence level. Alternating eclipses, timing changes or unrelated events violate the model.
- **Orbit comparison.** Use the exact Gaia Orbital mask (614 CCDs, 74 visits), averaging along-scan coordinates and scan geometry per visit with inverse-variance weights. Fit five astrometric terms plus four free circular orbit terms. Fit a constant and two quadratures to the ten valid velocities. At 4.38917, 25.6265 and 25.67517 d the position χ² values are 128.6, 64.0 and 59.5. Velocity χ² values are 20.1, 11.6 and 10.7. These descriptive fits permit independent phases and assume independent formal errors. They cannot assign the light and velocity signals to particular stars. Using the preliminary eclipse geometry (e = 0.428, ω = 120.5°) gives K = 36.2 ± 4.5 km/s. Omitting the most negative velocity gives 13.45 ± 9.74 km/s. Allowing a phase shift favors −0.151 cycles. This geometry is a sensitivity test only. No invalid velocities enter the analysis.

## ASAS-SN checks

Sky Patrol V3 returned 11,152 measurements of star 14818607. Normalize each star’s flux by its median within camera, field and band before selecting quality zero. Retain the 7,550 target measurements with zero flags, including flux measurements marked as nondetections. The ground table includes time, camera, frame number, band, detection indicator, relative flux, scaled flux error, reference count and reference median. Reference stars are the three nearest other Gaia sources with G < 15 in the field. Match by camera and frame number. At least two controls are available on each primary frame.

Use the same ±0.035-day window at both predicted primary times. Compute one median per cycle, then the median over cycles. Do not weight dense nights more heavily. For the possible secondary, use ±0.075 d around T − 16.584 d, matching the longer dip observed in flagged TESS data. Reference-corrected ratios divide each measurement by the matched reference median before aggregation. Bandpasses, dilution and background subtraction differ between surveys. Compare timing across instruments without equating eclipse depths.

For a sampling check, shift the 25.62656-day prediction over 2,048 evenly spaced phases. Exclude centers within 0.22 d of either candidate dip and require at least seven cycles with at least two reference stars per exposure. The primary ratio is 0.523 versus a minimum of 0.932 among 1,148 shifts. The secondary gives 0.948 versus a minimum of 0.955 among 1,973 shifts. The secondary is a much closer comparison. The shifts share samples and the windows were chosen from the observed profiles. These comparisons do not yield independent trials or a calibrated significance.

## Archive inputs

The small tables are included. To repeat the optional extraction, use the original archive filenames below, run `python3 reduce.py` and `python3 ground.py --reduce` in their directory, then put the regenerated tables beside the analysis scripts in a separate copy. Releases can change.

1. [MAST TESScut 17 × 17 pixels](https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=227.62651&dec=6.42028&sector=51&x=17&y=17) as s51.zip, Sector 51, camera 1, CCD 2. [Sector search](https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=227.62651&dec=6.42028).
2. [ESA Gaia Archive](https://gea.esac.esa.int/archive/) queries for eb.csv, nss.csv and allfield.csv respectively.

```sql
SELECT * FROM gaiadr4.vari_eclipsing_binary WHERE source_id=1157310724961055104

SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=1157310724961055104

SELECT source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',227.62651,6.42028,0.06))
```

3. Gaia DataLink ZIP files used by reduce.py

- [EPOCH_PHOTOMETRY.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=1157310724961055104&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)
- [EPOCH_ASTROMETRY.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=1157310724961055104&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)
- [EPOCH_PARAMETERS_RVS_SINGLE.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&ID=1157310724961055104&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)
- [EPOCH_FLAGS_NSS.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_FLAGS_NSS&ID=1157310724961055104&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)

4. [ASAS-SN Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/docs/api.html), default reduced photometry, release 85548276addd484b, serve_id 59a069d24cd114b7, retrieved 29 December 2026. Preserve headers when downloading. Live updates may add measurements. The table supplied here freezes the analyzed relative fluxes.

- [asas_live.csv](https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%201157310724961055104/lc?format=csv) for Gaia DR4 1157310724961055104
- [ref_1157316600476378368.csv](https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%201157316600476378368/lc?format=csv) for Gaia DR4 1157316600476378368
- [ref_1157310621881837056.csv](https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%201157310621881837056/lc?format=csv) for Gaia DR4 1157310621881837056
- [ref_1157316531756901376.csv](https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%201157316531756901376/lc?format=csv) for Gaia DR4 1157316531756901376

Data from NASA’s TESS mission via MAST and ESA’s Gaia mission via the Gaia Data Processing and Analysis Consortium, funded through the Gaia Multilateral Agreement. ASAS-SN Sky Patrol V3 credit goes to Shappee et al. (in preparation), [Kochanek et al. (2017)](https://doi.org/10.1088/1538-3873/aa80d9) and [Shappee et al. (2014)](https://doi.org/10.1088/0004-637X/788/1/48). ASAS-SN acknowledges the Gordon and Betty Moore Foundation (GBMF5490 and GBMF10501), Alfred P. Sloan Foundation (G-2021-14192 and G-2026-79678) and US National Science Foundation (AST-2407205).
