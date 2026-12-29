# Checking the velocity drop in UCAC4 170-189946

Run `python3 check.py` offline with NumPy, pandas and SciPy. The script refits three candidate orbits, checks the values in fits.csv and chart.csv, repeats the pulse tests from the extracted fluxes and runs a calcium-line diagnostic. The optional `--write` switch regenerates the orbit and chart tables. Results describe these data and the stated models. No calibrated probability of a false orbit follows from them.

## Velocity measurements

Gaia DR4 sources 5919612377352627328 (UCAC4) and 4321078399383548800 (HD 231134) were retrieved on 29 December 2026. The [original entry](https://skydex.org/gaia-dr4-extreme-eccentric-orbits) identifies the systems. For UCAC4 there are 32 transit rows, 29 numerical velocities and 19 visits with rv_used in EPOCH_FLAGS_NSS. There are 16 valid velocities of which 13 were used. The other three form the comparison sample. The archive does not establish why each was left out. They come from the same instrument and processing and are not a blind validation sample.

- [obs_time_rv](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_parameters_single.html) already includes the light travel time correction. Subtract 2739.375 d to convert the published offset from JD 2455197.5 to JD 2457936.875 (J2017.5, TCB). Do not add obs_time_bary_corr again. This reproduces the archive objective 15.05949 for the printed elements.
- Both negative velocities in the fit have rv_validity_flag false and rv_invalid_reason 512 (bit 9, outlier probability). Four positive velocities in the fit are also flagged. Both negatives have outlier_status 0, a different time-series indicator. The [binary pipeline](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_spectroSB1/ssec_cu4nss_spectroSB1_cleaning.html) has its own filtering. [NSS flag](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html) 4194304 marks the orbit as outside the usual eccentricity versus period envelope. That is a description of its extremity. See also [ESA on short-period overfitting](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_spectroSB1/ssec_cu4nss_spectroSB1_quality_ver.html).
- I fitted six Keplerian parameters to the 19 observations using quoted velocity errors, with no extra jitter. For each integer cycle count between the two negative velocities I optimized their fractional phases and eccentricity, solving the linear velocity coefficients by weighted least squares. The compared values of 32, 36 and 152 cycles were selected during exploratory work. The counts label local fits, not an exhaustive set of alternatives. Predictions use fixed best fits. The scores ignore parameter uncertainty and correlations between visits.
- The 3.94 and 3.50 d fits score 0.16 and 12.97 in χ² on the extra visits. Omitting the first of these leaves about 0.15 and 0.62. After refitting all 22, the corresponding totals are 15.21 and 23.47. A constant fitted only to the 13 valid velocities in the original orbit gives 156.25 km/s and scores 0.73 on the three extra visits, but it cannot explain the two negative velocities. The first comparison visit, transit 65844199141069169, has expected signal to noise 1.58 and an outlier probability field of 0.52. Its estimated uncertainty is 12.67 km/s.
- A 0.829 d mathematical fit gives χ² 14.76 on 19 velocities. An edge-on orbit at the fitted eccentricity and the FLAME primary mass has a closest separation of just 0.16 solar radii, inside the estimated 1.34 solar radii of the primary. I retain it as an example of a formal fit with a serious physical problem. For the catalog solution the corresponding separation is 2.68 solar radii. Light from other components, inclination, spin and dynamical tides matter. A circular, synchronous Roche formula or a linear tide alone cannot establish that this system must overflow or vary by a specific amount. See [Sepinsky et al.](https://arxiv.org/abs/astro-ph/0612508).
- For HD 231134 I fixed period, eccentricity, time and angle of periastron to the astrometric orbit, then fitted a velocity offset and signed amplitude to all 22 valid measurements. The quoted error conditions on those elements. The scale of 7.27 km/s from the photocenter orbit assumes the companion contributes negligible light. The measured amplitude is 7.03 ± 0.21 km/s. Gaia’s separate [line integral solution](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_two_body_orbit.html) reports 6.92 ± 0.28 km/s and already incorporates preliminary astrometry.

## Spectral check

flux.csv and flux_error.csv are the normalized Gaia RVS spectra and errors pivoted by transit ID with wavelength in nm. I fitted the three calcium features in a stack of the 13 valid visits in the fit and scanned the template from −1200 through +1200 km/s in steps of 5. I projected out a linear continuum for each fit. The peaks for the two negative visits fall at −185 and −80 km/s. Other peaks at −775 and −5 km/s are competitive. For the most discriminating extra visit the scores at 121 and 164 km/s are 2.63 and 2.44. These are template projections, not detection significances. The next transit, 1.78 hours after the second negative measurement, has no published velocity and little evidence for a unique peak.

The simulation injects the fitted line shape at the expected velocity into 500 independent noise draws and 500 draws with correlation 0.4 between adjacent samples per tested visit. It tests recovery under a matched template, not Gaia’s quality filters. Resampling, real line shapes, contamination and selection can all affect the scan. The same spectra underlie the published velocities.

## Brightness tests

- light.csv contains all 72 Gaia G visits. I compare flux to the median without phase selection. The two relevant photometric measurements precede their spectra by about 56 seconds. The fractional offsets are −0.032% and +0.136%.
- [MAST TESScut](https://mast.stsci.edu/tesscut/) returned seven sectors. I required quality zero, finite central pixels and at least half the typical number of contributing cadences per 30-minute bin. Each field fit uses the [STScI response models](https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/) interpolated across the detector, Gaia sources brighter than G = 16 within 5.7 pixels, a shared position offset and a sky plane. A brighter neighbor is 42″ away. Sector 13 is close to a detector edge. Omitting it leaves the largest observed response unchanged.
- samples.csv contains time in days from J2017.5 TCB, relative target flux and residuals. nuisance.csv has five components from pixels beyond 5.75 pixels in matching row order. Project out these and a constant and slope in each continuous segment, applying the same projection to each pulse template. At 192 phases in each sector, fit a train of Gaussian pulses of two hours full width at half maximum. The largest absolute fitted amplitude is a descriptive statistic, not a confidence bound. Results also appear in tests.csv for one and four hours, 13 trial periods within three quoted period errors, and the 3.50 d alternative. Use pulse.py to repeat the variants.
- To allow for position errors, apply the fixed extraction weights to synthetic pixel responses at the fitted center and at ±0.1 pixel along each axis. geometry.csv records the resulting gains and the fitted fluxes and offsets. For each position add a 2% pulse train at 24 phases halfway between search steps. Integrate the injected signal over 30 minutes and use the higher fitted amplitude of the two nearest phases. The 840 trials share the same images. The nuisance basis and field model are fixed. Dilution by unresolved light and other pulse shapes are not controlled by this test.

## Optional archive reconstruction

In a fresh directory with the scripts, install Astropy in addition to the offline dependencies. Request CSV from [Gaia TAP](https://gea.esac.esa.int/tap-server/tap) with the following queries, saving them in order as nss.csv, field.csv, rvs.csv and xp.csv.

```sql
SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN (5919612377352627328,4321078399383548800)

SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,bp_rp,pmra,pmdec,radial_velocity FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',265.539043,-56.025933,0.060))

SELECT * FROM gaiadr4.rvs_two_body_orbit WHERE source_id IN (5919612377352627328,4321078399383548800)

SELECT * FROM gaiadr4.ap_xp WHERE source_id=5919612377352627328
```

Use the ESA [DataLink service](https://gea.esac.esa.int/data-server/data) with RELEASE=Gaia DR4, DATA_STRUCTURE=DATAMODEL_STANDARD, FORMAT=csv, USE_ZIP_ALWAYS=true, ID equal to the listed source and RETRIEVAL_TYPE as given here.

| File | ID | RETRIEVAL_TYPE |
|---|---|---|
| rv.zip | 5919612377352627328 | EPOCH_PARAMETERS_RVS_SINGLE |
| hd.zip | 4321078399383548800 | EPOCH_PARAMETERS_RVS_SINGLE |
| flags.zip | 5919612377352627328 | EPOCH_FLAGS_NSS |
| g.zip | 5919612377352627328 | EPOCH_PHOTOMETRY |
| sp.zip | 5919612377352627328 | EPOCH_SPECTRUM_RVS |

For sectors 12, 13, 39, 66, 93, 103 and 104, request `https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=265.539043&dec=-56.025933&sector=12&x=15&y=15` with the sector number substituted. Save as s12.zip etc. Run in this order. Only cal.py needs further network access.

```sh
python3 extract.py
python3 cut.py
python3 cal.py
python3 tess.py
python3 pulse.py
python3 check.py --write
```

Raw images, ZIPs, calibration files and intermediate arrays are excluded from the submission.
