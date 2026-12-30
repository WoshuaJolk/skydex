# Roman WFI13-048223

@Hickorychips independently identified the repeating dimming in public Roman data during the December 29, 2026 UTC search and measured its timing and image location. The claim concerns this signal near the catalog position. A unique stellar host, orbital period and membership in the Large Magellanic Cloud remain open.

## Reproduce the measurements

Run from the repository root with Python 3.11 or later, NumPy and SciPy. No network, credentials, GPU or raw archive files are needed.

```sh
python3 findings/code/roman-lmc-052138-694423-recurrent-dips/check.py
```

The script prints JSON. The default runs 384 block refits. Add `--draws 0` for a quick fit or `--chart new.csv` to regenerate the 66 plotted bins. Compare `main`, `listed_only`, `pointing` and `images`. Small optimizer and resampling differences across versions are possible.

## Which star and which measurements

Positions use ICRS. The reference is (80.409551403°, −69.739812329°), label 48223 in `r0101802001001001001_0001_wfi13_f146_cat.parquet`. It is label 29242 in `r0101801003001001001_0001_wfi13_f146_cat.parquet`. Labels belong to an individual catalog.

[SCOPE](https://github.com/scope-ml/roman/blob/c9f41496ab9ffd3c723a700ddf5c0b1fbfa64eee/eyelabels/m_eye_labels.csv#L8778) previously marked Roman-J052138.53-694422.3 as a possible eclipsing binary, with an alternative 40.092 h spacing. This is a different source about 1.60″ northeast, labels 30242 and 21779 in those catalogs. A second light profile only 0.26″ from the central profile is a separate concern. Neither profile need represent a single star. The nearest entry found in the [Cao et al. tables](https://github.com/WoshuaJolk/skydex/blob/f4fa37c0e9cd0410f915f411aa009e3388e38688/findings/code/roman-lmc-short-period-variable-candidates/periodic_uncl.csv) is RLMCV 13-014057 at 9.44″.

| Sample | Visit in November 2026 | Catalogs tested / retained |
|---|---|---:|
| Q | [PID 1006](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/photometric-and-astrometric-performance-datasets), 9–10, eight filters | 488 / 477 |
| E | [PID 1018](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/high-cadence-time-series-datasets), 17, F146 | 216 / 214 |
| L | PID 1018, 29–30, F146 | 573 / 573 |
| X | Additional public PID 1018 exposures from 29–30, F146 | 69 / 69 |

Q includes the 488 catalogs in the registered local footprint from the [744-visit list](https://roman-docs.stsci.edu/files/278176851/278176854/1/1796739026232/visits_Q.csv). L uses 573 of the 579 late IDs on the [recommended list](https://roman-docs.stsci.edu/files/278176851/278176858/1/1796739026355/visits_M.csv). The analysis did not use late suffixes 1061, 1076, 1085, 1091, 1105 or 2059. X is outside that list. Removing X gives 9.85062 h and 1.72%. Other dates, including an October 12 F158 series with only partial predicted coverage, do not enter this estimate.

## From catalogs to brightness

- `light.csv` identifies every input by archive product and ETag. It includes matched catalog fluxes in their original units and measured percentage losses relative to stars local to each frame. Positive values indicate dimming. Empty fields mean unavailable. Columns prefixed with `near_` are for the SCOPE source.
- `stars.csv` lists the target, SCOPE source and 192 comparison positions chosen by proximity, brightness, isolation and late detections. The first catalog above defines their coordinates. A robust local shift and affine fit transfers these positions to each frame. Both test sources are excluded from registration and comparison medians. Matches require separation below 0.075″, second detection farther than 0.18″, unique assignment and positive flux in both channels.
- For each visit and filter, three passes alternate between stellar median log fluxes and frame offsets from up to 189 comparably bright controls. X shares the L reference. The two loss columns use PSF and aperture flux, with a zero point per frame and channel. The two channels use the same photons. Their mean enters the fit once. Control-star median absolute deviations set the per-frame scales, bounded to 0.85–7 percentage points.
- In `flags`, 1 marks eight missing matches and 512 marks five profile-versus-aperture disagreements beyond the larger of four percentage points or six robust scatter units. The main fit uses zero flags. Retaining the disagreements gives 1.68%. Other registration, edge, scatter and outlier checks are in `remeasure.py`.

Times use the midpoint of the catalog UTC start and end. BMJD TDB is BJD TDB minus 2400000.5. Convert UTC to TDB and add the geometric light time from projecting Roman's barycentric position toward the reference position. Interpolate [JPL Horizons vectors](https://ssd.jpl.nasa.gov/horizons/) with cubic Hermite splines from hourly ICRF states for target −211, center 500@0, in km and km/s, 2026-09-14 through 2026-12-10 TDB.

## Timing, sensitivity and selection

A scan of many stars and trial timings selected this source. The refit starts near the saved 9.848143 h clock. It allows a local spacing change of ±0.016 h, fits an exposure-averaged trapezoid with a 66.41 s integration and shares one fractional depth across visits and filters. Nuisance terms include visit/filter offsets, linear slopes per visit, Q detector offsets and two harmonics of the selected frequency. The fit downweights residuals beyond four scatter units. Sign flips of fitted residuals in 15, 30 and 54 minute blocks quantify conditional uncertainty. The refits keep the final weights and cycle assignment.

Six minima have samples inside the half-depth interval. The November 9 leading edge also contains eight points on the wing of a seventh prediction whose center predates the observations. The November 17 visit starts during a dip and gives weak evidence when analyzed alone. Separate minima, timing variants, odd/even and half-phase tests are in the output. The even-minus-odd difference is −0.04 ± 0.25 percentage points. Two similar eclipses per orbit remain possible.

`chart.csv` groups all accepted measurements into 0.15 h bins around the fitted minima. Each x value is the weighted mean time from minimum. Brightness is minus the measured loss after subtracting the fitted baseline. The model column is the mean predicted brightness change at the same times. Error bars use frame weights and inflate for excess within-bin scatter. They omit covariance between bins. No missing data are filled.

The timing was selected using the same visits. These tests do not estimate a survey-wide false-positive rate. The 50 intervals between the November 9 evening and November 30 morning minima are a working cycle count. Aliases, correlated noise, changing waveform and unknown blending can cause additional uncertainty.

## Commissioning checks

[STScI](https://roman-docs.stsci.edu/roman-news-hub/known-issues/known-issues-for-wfi-exposure-level-data-products) documents pointing-related false jumps and changing flat fields. Q had pointing offsets during the first reads. The November 17 and 29–30 series straddle a WFI dryout. Local normalization suppresses common changes but cannot eliminate source-dependent effects. A timing refit on E and L alone gives 9.8510 h and 1.68%.

`guide.csv` uses corresponding L2 header values. E and L also include estimated detector positions in pixels and a guide-window clearance estimate. X includes only approximate clearance. All frames use roman_0104.pmap. Of 1,333 accepted measurements, 177 have zero reported major-axis jitter and six lack a GUIDESTAR estimate. Restricting to engineering status OK, GUIDESTAR measurements with both axes positive and major axis ≤15 mas gives 975 measurements and a 1.74% loss. This is a sensitivity cut. In L the fitted loss stays at 1.64 ± 0.23% after adding guide-star indicators, jitter, detector position and subpixel terms. The corresponding E estimate is 1.24 ± 1.39%. Errors for these fixed-timing checks take the larger of a residual-scatter estimate and block estimates across multiple offsets and widths.

## Direct image checks

`images.csv` contains three sets of eight F146 image pairs. The core and surrounding comparison times were chosen using catalog timings and subpixel proximity before measuring the pixels. The comparison images are 0.92–4.22 h from the trial center. The first and last sets have comparison data on only one side. `lag_h` refers to the original 9.852354 h pairing trial. The target x and y are zero-based detector pixels. Add the fixed offsets in `field.csv` for the other apertures.

- The `ap_` columns are measured 1.75-pixel-radius sums on calibrated SCI, with fractional edges and a local median sky from 3.75–5.5 pixels. Nonzero DQ pixels invalidate an aperture and are excluded from the sky. `alt_` repeats the measurement on SCI plus DUMO, an alternative ramp estimate that can include real jumps. The target has zero DQ flags within 2.5 pixels on all 48 frames.
- Each in/out flux ratio is divided by the median ratio from the control stars, then converted to a percentage loss. Errors are the sample standard deviation of the pair losses divided by the square root of their count. Of 123 similarly bright field stars, 100 have at least 20 usable pairs. Each control uses the others for calibration. These stars share the selected windows and the test is conditional on them.
- The direct target loss is 1.74 ± 0.27%, or 1.86 ± 0.26% using SCI plus DUMO. Restricting to the 23 pairs with identical guide stars gives 1.76 ± 0.28%. SCOPE aperture losses by event are −2.54%, −0.80% and +6.20%. The nearby binary candidate fades during the third event. The target fades in all three sets, including a mean 1.80 ± 0.38% in the first two.
- The close aperture overlaps the target and is not a deblending measurement. For a conditional separation test, the two light profiles were positioned on comparison images at offsets (−1, −7) and (+103, +231) mas east and north relative to the reference. Empirical field-star profiles and a tilted sky were fitted inside 3.6 pixels. After projecting out the sky, `g11, g12, g22` give the symmetric weighted profile overlap matrix and `b1, b2` the data projections. The replay solves for each profile amplitude and compares the mean paired loss to the mean comparison flux. It uses the measured projections, without rebuilding the empirical profiles. Residual unresolved structure and profile errors limit attribution.

## Access the original data

Archive filenames are exact. Append the product name to the appropriate public MAST path for L4 catalogs or L2 images. Each catalog has an associated L2 file with `_cat.parquet` replaced by `_cal.asdf`.

- [PID 1006 catalogs](https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1006/L4/r0100601001001006044_0001_wfi14_f184_cat.parquet) use `https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1006/L4/`.
- [PID 1018 catalogs](https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1018/L4/r0101802001001001001_0001_wfi13_f146_cat.parquet) use `https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1018/L4/`.
- [PID 1018 images](https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1018/L2/r0101802001001003086_0001_wfi13_f146_cal.asdf) use `https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1018/L2/`. Individual catalogs and images can be tens to hundreds of megabytes. Check ETags in case of reprocessing.

With PyArrow installed and original files in a local directory, `python3 remeasure.py DIRECTORY --spot` from this code folder checks the available catalogs, including times, registered matches and target fluxes. Omit `--spot` to recalibrate all 1,346. The function `image_flux(sci, dq, xy)` measures the image apertures from numeric L2 arrays. No bulk download is automatic.

The cutout displays one observed F146 comparison image, `r0101802001001003086_0001_wfi13_f146_cal.asdf`, centered at detector pixel (3111, 2393). It shows 95 × 95 native pixels with detector y increasing upward. A fixed asinh stretch uses lower and upper levels 1.55 and 130 with scale 2.8. Nearest-neighbor display preserves sampling. The field image retains detector artifacts and is for orientation. Quantitative apertures use the DQ masks.

## Observations and credit

NASA’s Nancy Grace Roman Space Telescope acquired these observations in WFI commissioning programs 1006 and 1018. NASA’s Science Mission Directorate supports Roman. The data come from the Mikulski Archive for Space Telescopes at STScI, operated by the Association of Universities for Research in Astronomy under NASA contract NAS5-26555 for Roman. See the [Roman acknowledgment guidance](https://roman-docs.stsci.edu/roman-acknowledgements-and-citation-guidelines), [MAST data policy](https://archive.stsci.edu/publishing/data-use) and [Roman User Documentation](https://roman-docs.stsci.edu/). The original data and published classifications retain their own provenance.
