# TESS photometry in the field of GRB 230309A

The claim is a **candidate optical association** with a known long gamma-ray burst. The evidence is the timing, location, stellar image profile and persistence of a real change in TESS flux. A prompt flash, a unique host, a redshift, a kilonova and priority for the optical identification all remain unestablished.

## Reproduce the measurements

From the repository root run

```
python3 -B findings/code/grb-230309a-tess-optical/replay.py
```

The default run is offline. It checks local receipts, fits the position, calibrates the rate, measures the decline and repeats the temporal controls. It recomputes the statistic at the selected pixel from the attached images and **audits saved summaries** for the full spatial and cross-sector searches. The following optional switches retrieve public inputs and rerun those larger measurements. They require internet access and can be run separately.

| Switch | Work performed | Approximate transfer |
|---|---|---|
| `--calibration` | Read the trigger FITS header, four mission response grids and the original IPN map. Compare the data with the reduced files. | A few MB |
| `--sector` | Retrieve the 17 × 17 TESS series, check all six projections and stacked pixels, repeat 1,200 artificial source fits. | 63 MB uncompressed |
| `--central` | Retrieve one 33 × 33 tile, rerun the central field comparison and later spatial tests. | 237 MB uncompressed |
| `--grid` | Repeat the field comparison in all 12 tiles, one at a time. Includes `--central`. | 2.84 GB uncompressed |
| `--ffi` | Rebuild the initial search and check every available central 33 × 33 overlap between S3 and TESScut. | 69 MB |
| `--all-ffi` | Repeat the detector searches in all four initial fields, including the target. | 312 MB |
| `--visits` | Repeat background checks in sectors 61 and 63. | About 75 MB uncompressed |
| `--repeat` | Repeat the one-position search in all 44 sectors. | About 700 MB uncompressed |
| `--render` | Regenerate the light curve, field, and six blink frames from attached data. Writes the images locally. | Offline |
| `--legacy` | Rebuild the static DR10 field from public grz FITS planes and run `--render`. | 5 MB |

We tested with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3 and Astropy 7.2.4. Network runs also use requests. Rendering uses Pillow 13 and Matplotlib 3.10.8. One BLAS thread is sufficient. Some public servers time out or throttle downloads. The retrieval code uses bounded requests and rejects changed scientific payloads. A newly packaged TESScut file can carry different creation metadata, so the verified digest is the little-endian float32 FLUX array in time, row, column order. FITS and JSON timestamps have been kept separately. The figure files can differ slightly across rendering libraries.

## How the source was selected

1. We assembled 95 IPN notices and checked telescope coverage. `notices.csv` records that input list and `geometry.csv` records candidate intersections, including other triggers. The initial four fields were 230309A, 241022A, 241104A and 251023A. The 241022A download was incomplete during the first screen. After later downloads, 99 full-frame strips were available across the four fields. `ffi.csv` records which went into the first screen, sources, byte ranges with exclusive upper endpoints, and hashes. `regions.csv` holds the tested regions as inclusive horizontal spans in zero-based detector coordinates.
2. We used the exposure containing the trigger, the mean of frames 0 to 2, and the mean of 1 to 6. We required at least two thirds of each window, a local maximum scoring at least seven on the screening statistic, and a 7 × 7 profile correlation of at least 0.7. The search fits image offsets and background terms to suppress static stars. Its local noise estimate combines a shot and read floor, frame scale and temporal scatter. `screen.py` specifies the thresholds, earlier or fallback references and shifted tests. The score serves for selection only.
3. For GRB 230309A, the initial 15 exposures were offsets −11, −9, −7, −5 through +6. Of 6,652 usable pixel centers in the mask, (800, 1660) was the sole passing trigger-frame peak. Its score was 11.22 and profile correlation 0.934. A second peak in the three-frame mean at (921, 1585) peaked at +2. The later 25-frame reduction yielded a trigger score of 16.98. It includes the original exposures.
4. `search.csv` and `peaks.csv` keep the selection and expanded results. `extra-field-tests.csv` and `extra-field-peaks.csv` provide a supplementary split-reference check. The 241104A field also produced a candidate and is being assessed separately. We also tried other archival transient searches before focusing on this field, then screened larger IPN regions after selecting this candidate. This collection of tests gives no experiment-wide false-alarm probability. The 44-sector and 12-tile checks were designed after selection.

## Independent clocks and sky localization

[Waratkar et al., GCN 33464](https://gcn.nasa.gov/circulars/33464) measured an AstroSat CZTI peak at 12:32:21.5 UTC with T90 about 25 s. [Kozyrev et al., GCN 33484](https://gcn.nasa.gov/circulars/33484) reported an initial 712 square arcminute triangulation region. [Ridnaia et al., GCN 33511](https://gcn.nasa.gov/circulars/33511) gave 12:32:18.667 UTC at Konus-Wind and gamma emission roughly −6.1 to +62.8 s about that trigger. These definitions use different passbands and measures of duration.

We removed the FITS BARYCORR or table TIMECORR in TDB before comparing the clocks. JPL Horizons geocentric vectors and the fitted direction give an expected wavefront arrival at TESS around 12:32:18.743 UTC. The first TESS frame spans −21.10 to +178.88 s relative to that arrival. Its midpoint sets the page epoch. The elapsed 199.98 s includes 100 integrations of 1.98 s. Onboard rejection of a high and a low sample per ten leaves 158.4 s effective integration.

The public [IPN map](https://www.ioffe.ru/LEA/GRBs/GRB230309_T45138/IPN/) has HEALPix NSIDE 2048, RING ordering. The 90% highest-density pixels cover 286.21 square arcminutes. At the fitted position the probability mass in pixels at least as dense is 0.3312, including the selected pixel. This is a localization rank. It does not give the chance that this optical source is related to the burst. The supplied `ipn.csv` retains map pixels above 10⁻¹⁴. `observation.json` and `detector-wcs.txt` preserve the timing, calibration, crop, and World Coordinate System information.

## Image profiles, astrometry and nearby objects

A joint fit uses the trigger and the mean of the next four frames with separate groups of five preceding frames. We model a position shared across the two changes in light, with separate amplitudes and background planes. `frames.csv` contains raw calibrated 33 × 33 pixel values for k = −20 through +10. The model bilinearly interpolates four public STScI pixel response function (PRF) grids, each normalized separately at each subpixel phase. Each `prf-*.csv` is a 117 × 117 grid. The 13 field stars, their measured 5 × 5 images and Gaia neighborhood are in `stars.csv`, `star-pixels.csv` and `gaia.csv`.

We selected the 13 reference stars using Gaussian profile quality, crowding, Gaia flags, signal level, and clipping in position and zeropoint. The replay holds membership fixed. We propagated catalog proper motions to the event epoch where available. A fit with a nearby-star template gives mean detector residuals of (−0.0159, +0.0135) pixel. The largest change in astrometry from dropping any one reference star is 0.059″. The Gaia color transformation follows [Stassun et al.](https://arxiv.org/abs/1905.10694) with BP−RP limited to −0.2 to 3.5 and missing colors set to 1. The median empirical TESS zeropoint is 20.501 mag with a robust scatter of 0.020 mag.

The fitted point is at **88.723652°, −62.547899° ICRS**. For 1,200 injections we added Poisson realizations of a like-brightness source at the same phase to real, shifted frames of comparable background and resampled the astrometric reference stars. The 90th and 95th percentiles of radial error were 1.12″ and 1.29″. These use the fitted response for injection and recovery. Twenty-four joint fits varying profile, fit radius, sky order and choice of reference shift the solution by up to 1.17″. We suggest a 4″ working radius to allow for modeling errors. It has no formal coverage guarantee. See `centroids.csv`, `gaussian-tie.csv`, `injections.csv` and `fixed-positions.csv`.

- The nearest Gaia DR3 source, 4758160964616230272, lies 7.89″ away. Forcing its propagated position increases the weighted residual sum by 271. The nearest CatWISE entry lies 7.79″ away. These offsets disfavor a flare on that cataloged star but unresolved stars remain possible.
- Legacy Surveys DR10 brick 0886m625 has point-source fits 14307 and 14260 at 1.69″ and 2.84″. Their approximate r magnitudes are 21.59 and 23.56. The corresponding increases in weighted residual sum are 6.68 and 18.17. No such difference should be interpreted as a calibrated likelihood ratio here.
- In 10,852 overlapping apertures of radius 4″ on a 1″ grid at distances from 12″ to 60″, 79.3% contain at least one Legacy entry and 43.9% at least two. A chance superposition is quite ordinary in this field.
- DELVE-MC DR3 lists two multiepoch objects within 4″. Object 0886m625.10871 at 2.85″ is flagged variable. Object 0886m625.10960 at 1.69″ lacks that flag. The closest record, 0886m625.120449 at 1.00″, has one 2014 r-band measurement of 24.71 ± 0.46 and cannot establish an underlying source. Different reductions may use the same DECam exposures. Consult `delve.csv`, `delve-photometry.csv`, `legacy.csv` and `other-catalogs.csv`.
- Five fitted positions through +10 h, using disjoint references, show no resolved drift. The detector x and y slopes are +0.02 ± 0.40 and +0.06 ± 0.33 arcsec/h with formal fit uncertainties. This disfavors a fast moving interloper. The fits are in `motion.csv`, `motion-pixels.csv` and `time-positions.csv`. The sixth, later stack produced an unstable centroid and is excluded.

## Timeline and supporting tests

All quoted rates are **differences in electrons per second**. `operators.csv` stores the projection coefficients on the central 17 × 17 stamp. `sector-1.csv` through `sector-3.csv` are time-ordered pieces of the same 10,837-frame light curve. They include the quality bits and retain invalid rows for index accounting. `rates.csv` gives the binned measurements. `covariance.csv` preserves their covariance.

The first two 200 s frames give 95.25 ± 2.75 and 54.55 ± 2.65 with the mission PRF plus a plane on 7 × 7 pixels. The first rate corresponds to T = 15.55 ± 0.03 statistically, without correction for dust, source color or lost sub-exposures. The alternate first rates are 95.09 with a quadratic sky, 94.11 with a static template and its gradients, and 90.35 with a 2.25-pixel aperture. The aperture sky annulus runs from 3.5 to 5.25 pixels. The response normalization and Gaussian alternatives are checked offline. The static field for the registered projection uses low-background frames more than three hours from the burst and is reconstructed by `--sector`.

For the late-image test, we fixed the Gaussian position and widths from the trigger measurement and trained two declines on frames +1 through +6. We wrote down the test before examining the later light curve and images at +10 and beyond. Automated control summaries had already used sector data. The test thus checks persistence at a selected position. The late rates have distinct photon times and references. All come from the same instrument, band and detector region.

| Exposure indices | Reference | Gaussian rate | Aperture rate | Early power-law prediction | Early exponential prediction | Gaussian shifts at least as high |
|---|---|---|---|---|---|---|
| +10 to +45 | −48 to −13 | 6.04 ± 0.45 | 7.08 ± 1.21 | 3.95 | 0.31 | 0 / 9,231 |
| +46 to +180 | −183 to −49 | 3.11 ± 0.28 | 2.52 ± 0.54 | 1.24 | <0.001 | 0 / 8,022 |
| +181 to +487 | −486 to −184 | 1.09 ± 0.34 | −0.51 ± 0.94 | 0.49 | <0.001 | 604 / 5,135 |

Here ± indicates 1.4826 times the median absolute deviation over eligible shifted windows. Predictions refer to the Gaussian projection. Both early models **underpredict** the two detections. The third window is inconclusive given its empirical tails and aperture disagreement. `training.csv`, `predictions.csv` and `stack-pixels.csv` preserve the numerical checks.

We also tested 580 control positions at least four pixels from the source, using separate reference windows for the later stacks. The template-fit rate in the +46 to +180 stack is below 26 control rates, or below three controls after accounting for each location’s own temporal scatter. Background structure matters. A further aperture variant gives 498 higher temporal shifts out of 7,954 for that stack. See `field-stacks.csv` and `spatial.csv`. The first 12 hours of sector 63 yield inconsistent signs across methods. Sector 61 before the burst also shows sizable offsets. No extension to either neighboring sector is claimed. The corresponding diagnostics and retrieval records are `visits.csv` and `230309A_visit*.json`.

### Retrospective decline fits

Temporal covariance for the binned PRF rates comes from 7,929 complete shifted windows. We retain the shared-reference correlations, shrink the off-diagonal terms by 10% and add estimated source shot variance. The alternative covariance uses only shifts with background within 30% of the event value. Neither captures all calibration uncertainty or possible residual instrumental structure.

The 13 post-trigger bins through frame +180 exclude frame zero. Integrating over exposures gives F proportional to t to the power −0.720 ± 0.033 statistically, with χ² = 15.76 on 11 degrees of freedom. The slope magnitude spans 0.630 to 0.720 across four estimators and two covariance choices. A pure exponential fits poorly (145.11 on 11), as does the fixed two-exponential decay shape from [Davenport et al. 2014](https://arxiv.org/abs/1411.3723) (76.55 on 11). Flexible models improve the fit. A free pair of exponentials gives 9.17 on 9 and a smooth broken power law gives 5.57 on 9. The templates cannot exclude a complex stellar flare or establish a physical break. See `model-tests.csv`.

**Timing ambiguity.** In an idealized noiseless model using TESS's high and low rejection on every block of ten, an optical signal starting only after the reported gamma interval and a bright contemporaneous plateau followed by a weaker tail can both fit the first two frame means exactly. The respective fractions of retained first-frame light during the reported gamma interval are zero and 0.664. These examples do not define bounds. Actual rejection is per detector pixel, depends on noise and can discard short flashes. Neither history is a fit to sub-exposure data. `examples.csv` and `short-samples.csv` carry the two constructions.

## Spatial and temporal comparisons

The separate test in `field.py` asks if **both** the first exposure and the next four stand out. It follows selection and should not be read as a preselection statistic. A fixed, pixel-integrated Gaussian has widths 0.55 and 0.53 pixel on 7 × 7 samples. We remove the mean and normalize to unit response. A plane is orthogonal to that symmetric weight. For each pixel we approximate variance by max(rate, 0)/158.4 + 0.54. This variance is only a scale for ranking changes.

For each candidate start, compute the trigger difference from odd-numbered preceding frames and the mean of frames +1 through +4 relative to the even-numbered ones. Then interchange the two five-frame reference sets. Divide each change by its propagated noise scale. **Q is the minimum of the two trigger ratios and twice each of the two later ratios.** The negative comparison reverses the sign before taking the minimum. All 15 frames must have zero quality flags, acceptable pixels and an elapsed span of 2,800 ± 1 s.

Twelve adjacent 25 × 25 interiors give a 100 × 75 pixel comparison field. Each has 10,579 eligible time sequences. We excluded 38,612 starts within eight pixels of the signal from −15 through +180 frames. The remaining 79,303,888 pixel starts have maximum Q = 18.943 and maximum sign-reversed Q = 16.505. The selected trigger has Q = 29.143. **None of these scores is a number of Gaussian standard deviations.** Apertures and comparison times overlap, bright variables remain, and the field only samples part of the error strip. No reciprocal-count probability is justified.

For Q at least 5, an additional shape check requires correlations of at least 0.7 initially and 0.4 later, two later frames at least 1.5 noise units above baseline, and an initial rise exceeding the subsequent mean for both reference assignments. Forty-two positive and 56 negative control starts pass, with maxima 15.261 and 15.752. Many are multiple samples of a single change. `tiles.csv`, `controls.csv` and `extremes.csv` record the tile geometry, comparisons, selected extremes and guard.

### Additional seasons

`recurrence.py` tests the nearest WCS pixel at the same sky position in 44 sectors returned by TESScut. The 19 sectors with 200 s cadence have 225,345 eligible starts outside the same temporal guard, including sector 62. The highest comparison Q is 4.714. In a sensitivity check we added the measured five-frame rate pattern with a Gaussian response at the corresponding subpixel phase. All 1,919 injections cleared Q = 5. These additions do not include new shot noise or simulate cosmic-ray clipping. They establish sensitivity to bright smooth repetitions and cannot exclude a rare, short or much weaker flare.

The slower sectors dilute fast events. We also recorded all 44,052 windows at 600 s and 11,034 at 1,800 s with variance scaled by 200 divided by cadence. The profile check retains the original 200 s noise floor. Among 96 slower starts with Q at least 5, none passes the profile check. The sector 29 maximum of 64.19 is spurious. Thirty-five of 49 pixels, **including the center**, are zero throughout that sequence. The two remaining illuminated rows vary with background, so this sector contributes no reliable coverage of the source. Sector 1 has a Q of 6.00 with a large off-center residual. Their respective minimum initial profile correlations are 0.196 and 0.057. `recurrence.csv` and `failed-repeats.csv` retain both failures. Do not add the cross-sector and local-grid totals. Sector 62 appears in both.

## Independent observations and priority

AstroSat, Konus-Wind, Swift BAT and BepiColombo establish the burst independently of TESS. We did not find an independent optical observation that verifies the changing source. The two TESS download routes agree pixel for pixel in their 25 overlapping central crops, which verifies extraction of the same exposures. The pre-existing DECam image establishes the crowded field only. A Swift master-table search returned no useful pointed XRT or UVOT exposure for this position. Catalog nondetections cannot be used as simultaneous flux limits.

Checks on 27 December 2026 included the [Skydex index](https://skydex.org/llms.txt), the three GCN reports above, arXiv, OpenAlex, Zenodo, ExoFOP, NED, VizieR, the Legacy Surveys, Gaia, IRSA and NOIRLab Data Lab. `literature.csv` records literal terms, coverage, failures, response hashes and public URLs. We found no earlier optical identification for GRB 230309A in these searches. Previous work establishes the method, including [Roxburgh et al.](https://arxiv.org/abs/2307.11294), [TESS prompt optical observations](https://arxiv.org/abs/2308.05148), [TESSELLATE](https://arxiv.org/abs/2502.16905), [broadband spectral modeling](https://arxiv.org/abs/2507.06285), [AT 2020afjz](https://arxiv.org/abs/2608.17242) and a [Skydex report on GRB 251002A](https://skydex.org/grb-251002a-tess-prompt-optical-flash). We found no literal 230309 in the extracted text of these five arXiv PDFs. Searches of text can miss machine-readable tables or another designation.

SIMBAD, TNS and the moving-object query were unavailable. Later OpenAlex searches were limited. The Skydex checker could not access several Gaia tables. Separate direct Gaia queries supplied the field catalog. The nearest TIC object is TIC 734355480 at about 7.94″, corresponding to the Gaia neighbor above. No variable-star catalog search can rule out uncataloged flares in this crowded region. Coverage of ZTF at this declination is limited. We do not assert priority. The most valuable independent test would be an exposure of this position near 2023 March 9, 12:32 UTC, especially a sequence with a second optical passband.

## Figures and acknowledgments

The six 302″ frames are north up and east left. Positive TESS residuals appear warm and deficits blue against a **static earlier sky** from [Legacy Surveys / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We projected and color mapped the grz planes, subtracted the TESS median of −12 to −3, and corrected pointing and sky using pixels outside a four-pixel radius. All overlays share one stretch. The frames show k = 0, 1, 2, 3–4, 5–9 and finally −2 to −1. The TESS pixel scale is about 21″. The sharp background does not increase that resolution. The accompanying chart displays TESS residuals alone. Its first diamond sits at the midpoint of an exposure spanning time zero, so its full horizontal extent cannot be displayed on the logarithmic axis. The dashed curve uses only later data. The optional [localization figure](../../assets/grb-230309a-tess-optical/localization.webp) places the candidate within the IPN map and shows the working search radius.

We acknowledge NASA's TESS mission, the Science Processing Operations Center, MAST, STScI TESScut and the public STScI response grids. Funding for TESS is provided by NASA's Science Mission Directorate. We used JPL Horizons, Gaia data processed by DPAC, the IPN and Ioffe GRB archives, NOIRLab Astro Data Lab, DELVE, DECam, IRSA, WISE and VizieR. The Legacy Surveys team’s requested acknowledgment is in `legacy-credit.txt`. Original public product URLs and hashes are in `sources.csv`, `ffi.csv`, `tiles.csv`, `recurrence.csv`, `literature.csv` and `observation.json`. The numerical reductions are by Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
