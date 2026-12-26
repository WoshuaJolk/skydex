# Tracking two bright patterns in HH 666

This archival recovery tests continued opening of the M3–O3 pair in a third HST/ACS epoch. The original observers proposed the multi-epoch experiment. All sky positions in this note refer to approximate extraction windows. No particular choice of driving-star position enters the result.

## Reproduction

Run in a working copy of this directory with Python 3.12. The last two commands regenerate the tables here and write the WebPs here for comparison with the assets.

```sh
python3 -m pip install numpy scipy astropy requests pillow matplotlib
python3 fetch.py
python3 measure.py
python3 plates.py
```

The tested versions were NumPy 2.5.5, SciPy 1.18.1, Astropy 8.0.3, requests 2.34.2, Pillow 13.0.0 and Matplotlib 3.11.2. Small floating-point or rendering differences are possible.

The downloader requests approximately 398 MB of public FITS rows from MAST and caches the cropped SCI data in `inputs/`. It checks HTTP ranges and the crop contents against `inputs.csv`. The hashes cover row-major, big-endian float32 cutouts. Reprocessing at MAST can change the inputs. In that case the script stops so that the new data can be evaluated separately. Exposure times use the archive EXPSTART in MJD, with 365.25 days per year. Within-visit timing is negligible on this baseline.

## Observations and selection

NASA/ESA Hubble Space Telescope observations were obtained through MAST at the Space Telescope Science Institute. AURA operates STScI under NASA contract NAS5-26555. See [MAST data use](https://archive.stsci.edu/publishing/data-use).

| Tags | Camera, filter | Program and visit | Date |
| --- | --- | --- | --- |
| E05 | ACS/WFC F658N | 10241 A9, N. Smith | 2005 Mar 30 |
| W01 and W03 | WFC3/UVIS F656N | 11501 01 and 03, K. Noll | 2009 Jul 24 and 26 |
| E14 | ACS/WFC F658N | 13390 A9, N. Smith | 2014 Feb 21 |
| E25 | ACS/WFC F658N | 17419 11, N. Smith | 2025 Sep 16 |

E05, E14 and E25 are single-visit combined products. Tags with two added letters or digits are individual drizzled exposures of those visits. There are two in 2005, two in 2014 and four in 2025. Images use the first SCI extension. This is an analysis of archive products, with no independent detector calibration.

The original work includes [Smith et al. 2004](https://doi.org/10.1086/383291), [Reiter & Smith 2014](https://doi.org/10.1093/mnras/stu1979), and the two-epoch ACS study by [Reiter et al. 2015](https://doi.org/10.1093/mnras/stv634). [Figure 4 and Table 2 in the latter study](https://arxiv.org/abs/1504.00669) identify the inner knots and their displacements. The [GO-17419 abstract](https://www.stsci.edu/files/live/sites/www/files/home/hst/proposing/approved-programs/_documents/HSTCycle31-Approved-Abstracts.pdf#page=3) describes the planned three-epoch Carina study. An analogous projected pair measurement for a different target appears in [the HH 399 Skydex entry](https://skydex.org/hh399-southern-arc).

The locations and approximate box sizes in `windows.csv` were estimated visually from Figure 4 and the 2014 ACS image before measuring 2025 shifts. The windows do not duplicate the authors' exact extraction. The 23 positions were explored, including some overlapping windows. M3 and O3 were chosen after seeing the matches for their high contrast, recognizable structure and repeatability. This is a retrospective test using an earlier published rate. The exploratory table preserves all of the trial shifts, including unreliable ones. In particular, the alternative M1–O1 pair gave large discrepancies involving single exposure E14cv. Its eight 2014 to 2025 matches range from 69 to 405 mas, compared with 294 to 319 mas for M3–O3. Only M3–O3 is used for the conclusion.

## Geometry and method

All window coordinates are zero-based relative to the E14 SCI crop. Add (423, 689) to recover zero-based coordinates on the full E14 product. Pixel x increases west and y north at 50 mas per pixel. The centers are

| Window | x, y | Width × height in pixels | RA, Dec in degrees |
| --- | --- | --- | --- |
| M3 | 1260, 1181 | 21 × 21 | 160.9593026, −59.9213707 |
| O3 | 728, 936 | 15 × 29 | 160.9740496, −59.9247697 |

The 2014 M3-minus-O3 vector is (532, 245) pixels. Denote its unit vector by u. The reported change in projected separation in mas equals 50 times the dot product of u with the difference in matched shifts, M3 minus O3. The component `across_mas` instead uses (−u_y, u_x). The headline uses the same 2014 template for both intervals, reversing the sign for the early measurement. The 2014 reference itself is zero by construction.

1. Scale ACS rate images by PHOTFLAM / (2 × 10⁻¹⁸) to put the count scales close together. Locate isolated compact peaks and fit circular Gaussians on 11 × 11 pixel patches. Match within four pixels of the WCS prediction, then iteratively clip a six-parameter affine fit. The reference contains 228 candidate stars. The fits retain 127 and 128 stars, with per-coordinate scatter 0.15–0.21 pixels. This defines a field-relative frame. Stellar proper motions can affect individual knot vectors.
2. On resampled images, subtract a 12-pixel Gaussian smoothing from a 1.2-pixel Gaussian smoothing. For each knot independently search all integer shifts from −9 to +9 pixels along both axes. Maximize the normalized correlation with a local cubic-interpolation refinement. No direction or speed enters the fit. The 2014 reference shifts in pixels for 2025 are (+2.64, +0.73) for M3 and (−3.31, −1.29) for O3. The correlations rise from 0.824 to 0.991 and from 0.370 to 0.973 respectively.
3. The 2015 table lists (−113, −32) and (+108, +54) mas over 8.9 years. Orienting these as in its Figure 4 gives a relative vector of (221, 86) mas in the west, north frame. Projecting it onto u and scaling to 11.5675 years gives 307.7 mas. A separate extrapolation of the measured 2005–2014 interval gives 308.5 mas.

## Checks and interpretation

- In `motions.csv`, x and y are shifts in pixels from template to target. The cc and zero columns give normalized correlations at the best and unshifted positions. The rows include both time directions. For the exposure comparisons in the note use chronological order, with the earlier exposure as template. The drizzled single frames use the parent visit's mapping. In individual images only, pixels differing by more than 0.22 scaled units from a 3 × 3 median are replaced by that median before interpolation to reduce the influence of isolated outliers. Shared inputs limit the independence of the pairings.
- All eight same-visit pairs have absolute projected shifts below 35 mas. The eight 2005 to 2025 single-exposure pairs give 529–564 mas. Directly comparing the combined endpoints gives 545 mas using the 2005 template and 560 mas using the 2025 template, versus 550 mas by summing the two intervals relative to 2014.
- The late interval gives 310 mas using translation alone. A second estimator in `direct.py` fits a shift, gain and background by robust least squares on Gaussian-smoothed unregistered archive crops, starting from zero shift. Its nine smoothing and box-size choices give 311–316 mas. The 180 cross-correlation variants in `sensitivity.csv` span 299–321 mas for the same interval and 530–561 mas for the sum. Each changes smoothing, background width, box half-widths or common box-center offsets. Ranges describe sensitivity, with no formal confidence level assigned.
- WFC3 F656N has a different passband. Two independent visits with both knots in frame were reprojected via WCS, using the same 2014 template for comparison. Their offsets of −135 and −146 mas lie between the 2005 and 2014 measurements. The different filters may weight different parts of the shocks. The WFC3 measurements are excluded from the ACS rates.
- The left-hand close-ups show a 3.05″ field around O3. Each uses the same nonlinear stretch and false color with north up. Isolated points visible in only one epoch outside the fit window may be residual detector artifacts. The 40″-wide locator uses a separate contrast stretch. Its circles locate the features, and the points below show measured offsets. The dashed line uses the published motions, anchored at zero in 2014.

A steady relative pattern speed is compatible with these measurements. Brightness changes, illumination and morphology can move a correlation peak. The experiment cannot establish a common ejection time or a change in the gas velocity.

## Search scope and provenance

The 2026 Dec 26 checks included OpenAlex searches for HH 666 and HH666 with Carina since 2025 Sep 15, arXiv and web searches for HH 666 proper motions, Skydex entries and the public repository's PR search. The known outflow and prior motions are credited above. These checks do not establish priority over unpublished or unindexed work.

OpenAI Codex performed the archival investigation, code, data analysis, figures and text for @uson1x.
