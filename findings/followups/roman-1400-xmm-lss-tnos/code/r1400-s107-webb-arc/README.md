# R1400-S107 in archival Webb images

[The Roman catalog by @lbillings-pixel, with Claude](https://skydex.org/roman-1400-xmm-lss-tnos), introduced the candidate and its local identifier. Its eight reported positions in Roman Space Telescope program 1400 span 0.801 day. This follow-up tests whether an earlier moving object in the [MINERVA survey](https://arxiv.org/abs/2507.19706) is the same body.

The evidence favors the association. From the James Webb Space Telescope on 20 January 2026 the source moves 11.81 arcseconds in 10.72 hours. The first Webb and last Roman measurements are 338.223 days apart. That is an **observational arc**. The name is local to the Roman catalog. The measurements have no official designation or orbit status here. The three NIRCam visits share a UTC date, camera and observing program.

## Quick replay

Run from this directory with Python 3.12. The test uses supplied tables and takes no network access. The optional planning script reconstructs the original Roman-only motion search for the three detector groups.

```sh
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python verify.py
python planning.py
```

The verification checks the two forecast files, reproduces the forecast from the eight Roman positions and five search centroids, rematches translated and rotated trajectories against archived local peaks, checks the sky registration and spacecraft vectors, fits the full orbit, and compares a prediction using a single January position with the measured January motion. The checks of fixed-position scores and survey direction counts use saved summaries. The commands below reconstruct them from the images. All commands writing new outputs should use a separate workspace.

## Rebuild from telescope images

```sh
python extract.py scratch
python signed.py scratch
python localnoise.py scratch
python field.py scratch
python figures.py scratch
python positions.py scratch
```

The first command retrieves public MAST level-2 NIRCam short-channel products for [GO 7814, PI Adam Muzzin](https://www.stsci.edu/jwst/science-execution/program-information.html?id=7814). It reads the first 50,760,000 bytes per product, including SCI, ERR and DQ, about 1.83 GB in total. It retains only small image sections, headers and star lists in `scratch/meas`. A restart reuses completed extractions. Archive recalibration can change bytes, so a hash mismatch needs inspection. The program also checks the derived centroids and measurements. The optional last command adds another 1.83 GB of transfer for simultaneous long-channel images and recomputes the sky projections for both channels. Only the short channel enters the orbit.

The four short-channel passbands are F140M, F162M, F182M and F210M. In the second, FILTER is F150W2 and PUPIL is F162M. All other pupils in these 72 products are CLEAR. Each exposure lasts 365.05 s. In visit 1 the second F182M and second F210M images have zero finite pixels among the 32 within 0.10 arcsecond of the predictions. DQ marks all those pixels unusable. Both attempts stay in the tables. The valid images give 10 short-channel measurements on NRCA1, 12 on NRCA3 and 12 on NRCB4.

The images use calibrated detector pixels registered north up and east left. The animation shows visit 2 in chronological order, on a fixed 3.15-arcsecond field. Amber brackets follow the locked position in the header frame. The still image overlays three F140M exposures per visit, mapping time to color in 1.18-arcsecond fields. Its ticks show predictions using the same first-visit fit. The panels have separate centers. Their colors encode chronology. Both displays use sky subtraction, a mild Gaussian smoothing, interpolation to a common angular grid and a common intensity mapping. No synthetic intermediate frames are inserted. Figure generation uses Pillow with DejaVu Sans installed. Output is in `scratch/visual`.

## How the search was selected

1. We considered 221 accepted or known tracks in the Roman table, including 164 search candidates, 50 development candidates and seven controls. An initial geometric search used 16,569 released NIRCam or NIRISS image products of at least 30 s in the ESA JWST archive in the field. We propagated bound families for each short arc, then refined promising overlaps against actual detector polygons. Some search trajectories for other objects included nearby public pass 73 catalog matches within 60 milliarcseconds. None of those matches enters S107. Its eight measurements are exactly those of the parent. The parent already described forced evidence for S107 after a catalog-level holdout miss.
2. A fixed search list is supplied. The narrow pass and subsequent expansion overlap. The expanded selection required mean detector overlap of at least 0.004 and short wavelengths up to 2.2 micrometres. For long groups we used alternating images. Groups under six images used all images. We required at least three search frames and at least 0.35 arcsecond of predicted motion. The resulting 258 target, visit and detector combinations involve 18 targets and 1,046 target-image combinations, or 997 distinct products. The archive delivered 996 combinations from 954 distinct products. The missing 50 failed retrieval. These counts include reuse of 278 early peak catalogs. The retained catalog rows total 1,113,116 peaks before screening.
3. The S107 grid uses the parent's distance bounds and a bound-speed cut, sampling range at 0.04 au and radial velocity at 0.000025 au per day. It fits transverse position and velocity with a 9 mas floor and samples 1,250 trajectories, allowing slope uncertainty. For the three detector groups in visits 1, 2 and 12, respectively, 13, 11 and 11 sampled trajectories cross at least one frame. We search the whole detector at the mean predicted velocity for each group. This is a broad search. The Roman arc alone did not predict the precise Webb position. The nearest sampled location to the first five peaks was about 10.77 arcseconds away.
4. The initial matched-filter threshold for peak catalogs is 4 times the robust image scatter. The sequence search requires at least 4.5, coverage above 0.55 and a magnitude difference below 1.35 from Roman F129 or its available median substitute. Search peaks in different frames are aligned to the first frame with stationary sources. The grouping radius is 0.10 arcsecond in the moving frame. Loose screening also limits velocity error, photometric scatter and residuals. It returns 1,324 possible sequences in the expanded pass, including many coincidences on bright structures. In the first visit S107 had five coincident peaks out of six attempted frames. No repeated stationary counterpart passed the search veto for those five positions.
5. We fit the five initial search centroids with the Roman positions and froze predictions for alternate frames and other visits. The historical tests required at least three peaks above 4.5 in each subset. The radii are 0.06 arcsecond for the six interleaved frames and 0.10 arcsecond for each of the two full visits. The forecast files predate inspection of those images. Local file times and hashes document the sequence of work. They are a lab record without independent timestamp certification. The full survey continued in parallel, later identifying alternating images from both other visits. They are one body and do not count as additional independent discoveries.
6. A stricter **post hoc** whole-field diagnostic discards stationary repeats, requires profile RMS at most 2.5 noise units and usable weight at least 0.65, then applies RMS trajectory error below 0.035 arcsecond, velocity error below 0.04 arcsecond per hour, magnitude scatter below 0.45 and median peak score at least 6. It repeats the motion search for 17 rotated directions, at 20-degree steps, using the same peak catalogs. Among the 220 complete groups, the three robust sequences containing at least five peaks in the actual direction are all S107. There were none that long for the rotated directions. Short coincidences are common. This diagnostic conditions on the original filters, kernels and inspection choices.

To repeat the initial five-peak search from six full detector images, use `python survey.py scratch`. Add `--all` for the historical scan, about 17.2 GB of transfer. Only successful historical requests are repeated. The original preliminary archive-cone selection is supplied as a fixed trial list. The survey replay begins there, with the original kernel velocity recorded separately for reused catalogs. It checks the complete-group counts and reproduces the five positions that generated the test ephemeris.

## What constitutes a detection

A fixed-position score samples the trailed, background-subtracted filter at the forecast pixel. A matched peak allows a local maximum near the forecast. The two statistics answer different questions. In the table, “peak” and “fixed” require a value strictly above 4.5 in units of the whole-image robust scatter. “Control” gives the largest peak count on any translated track. The sums divide the fixed scores by the square root of the number usable. The last two columns cap each score to the interval from −6 to +6 before summing. The clipped control uses shifts with at least as many usable images as the target.

| Group | Attempted | Usable | Positive fixed | Fixed | Peak | Control | Sum | Capped | Capped control |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Visit 1 search | 6 | 5 | 5 | 5 | 5 | 2 | 20.33 | 13.42 | 6.77 |
| Visit 1 interleaved | 6 | 5 | 5 | 5 | 5 | 2 | 16.80 | 13.42 | 6.42 |
| Visit 2 | 12 | 12 | 12 | 11 | 12 | 3 | 25.97 | 19.84 | 7.80 |
| Visit 12 | 12 | 12 | 12 | 2 | 12 | 3 | 12.35 | 12.23 | 5.65 |
| All held out | 30 | 29 | 29 | 18 | 29 | 3 | 31.62 | 26.20 | 5.10 |

Every usable fixed score is positive. The lowest is 1.76. The lowest matched peak is 4.65. The detector kernel convolves an approximate Gaussian with a rate-dependent trail and subtracts a wider kernel. It estimates noise with a median absolute deviation scaled by 1.4826. The native astrometric fit uses the local WCS to trace the exposure, weights the ramp center more strongly, fits a background plane and excludes all nonzero DQ. As checks we vary the PSF width, switch to a point model and allow flagged pixels other than DO_NOT_USE. Local scatter in a 0.35–5.5 arcsecond annulus keeps all 34 peaks above 4.5.

The grid uses 151,404 shifts from that annulus at 0.025-arcsecond spacing. The grids are correlated. Bright stationary sources make the **uncapped sum** a poor test by itself. Twenty-six same-coverage translations exceed or equal the held-out uncapped sum, and the largest reaches 143.06. The cap is a post hoc robustness check. A second check uses identical score quantization and exact WCS reprojection at all shifts on both positive and negative images. The held-out negative images give no peaks on the predicted track and at most four on shifted tracks. A stationary trajectory matches two held-out images and reversed time matches none. These comparisons are empirical diagnostics without a calibrated false-alarm probability.

Relative WCS shifts explain much of the decline in fixed score for visit 12. Applying only the registration of stationary sources relative to the first search image raises the number of held-out fixed scores above 4.5 from 18 to 26 of 29. This secondary diagnostic uses no target centroid for repositioning. Its largest translated count with equal or greater coverage is five.

## Astrometry and orbital model

The native NIRCam pixel coordinates are zero-based. The exposure midpoint is EXPMID in UTC. The SCI extension gives JWST_X, JWST_Y and JWST_Z in barycentric ICRS kilometres. The final fits use those vectors. Search predictions used JPL Horizons −170. Roman uses Horizons −211. Both spacecraft ephemerides came from vector tables with origin 500@0, ICRF FRAME axes, TDB dates and au/day units, interpolated with cubic Hermite splines. Omitting light time shifts positions by about 3.07 arcseconds. Putting both spacecraft at Earth's center raises the joint chi-squared from 37.00 to 193.02.

We use 630 pairs of frames to solve relative translations from stationary sources outside the moving-object corridor. Twenty-nine links to two Gaia DR3 stars fix the common translation, weighting each distinct star equally and propagating its proper motion from 2016.0. The limited absolute tie is a systematic concern. We test individual anchors and the omitted Gaia parallax separately. A supplementary query to the GAVO Gaia DR3 mirror gives parallax corrections below one milliarcsecond. Nominal common errors are 8 mas for Webb and 6 mas for Roman, plus 5 mas per Webb visit and 6 mas per Roman pass/filter. Independent errors add 7 mas to 1.15 times the larger formal Webb centroid uncertainty in quadrature, or 9 mas to the reported Roman error. The two coordinates have separate copies of this covariance.

The fit uses barycentric positions and velocities at TDB MJD 61400 and DE440s gravity from the Sun and eight planetary systems. It iterates light time at each observation. Formal two-body elements use the total model GM and the J2000 ecliptic. The observed chi-squared of 37.00 on 78 degrees of freedom is low under these conservative error assumptions. We do not shrink the errors to force unit reduced chi-squared. The nominal barycentric radius is about 45.47 au. The local 95% range in semimajor axis is about 46.4–48.5 au. Increasing the visit terms to 25 mas broadens that range to about 46.3–60.7 au. The perihelion and semimajor axis depend on the weighting. Two short time windows leave the long-term dynamics uncertain.

An additional check fits the eight Roman positions and one mean position from Webb visit 1, omitting all measured Webb rates. The rate residual is about 0.002 arcsecond per hour. The maximum offset over the 34 January positions is 0.029 arcsecond or smaller. Omitting a complete visit from the fully registered fit predicts its measured centroids within 0.022 arcsecond. These latter checks reuse the relative field alignment.

## Additional checks and future recovery

The following programs write to the current directory. The distinct-object and bootstrap runs take substantially longer than the quick check. The optional dynamics and catalog checks need JPL's DE440s kernel and the stated catalog snapshots. The original catalog files can change as submissions are linked and observations updated.

```sh
mkdir -p checks
cd checks
python ../systematics.py
python ../systematics.py 512
python ../distinct.py --all
curl -fL https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp -o de440s.bsp
python ../integrate.py de440s.bsp
python ../records.py de440s.bsp
python ../projections.py de440s.bsp
curl -fL https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt -o Distant.txt
curl -fL https://minorplanetcenter.net/iau/ITF/itf.txt.gz -o itf.gz
python ../known.py Distant.txt de440s.bsp
python ../lastnight.py Distant.txt de440s.bsp
python ../itf.py itf.gz de440s.bsp
```

The local linear approximation uses 10,000 draws. As a check we also generated 512 synthetic astrometric data sets per covariance model with full common and visit terms, refitting the nonlinear orbit each time. Under baseline assumptions the central 95% interval for the semimajor axis was 46.42–48.58 au. Under the cautious model it was 46.34–51.67 au. These conditional noise experiments cannot rule out shared systematics beyond the model.

The alternate-identity test fits the same 34 Webb positions to each of 221 sets of published Roman positions, trying several starting distances and allowing unbound solutions. S107 had chi-squared 37.00 on 78 degrees of freedom. The next lowest returned value was 1,615.29 on 76 degrees of freedom for S125, on an unbound trajectory. This numerical comparison is limited to the input set and starting points. It does not exclude an unrelated, uncatalogued body.

The nominal orbits in the 27 December 2026 snapshot of MPC Distant.txt gave no near match. All 10,389 elliptical solutions were propagated to the two windows using the actual spacecraft positions. The nearest was 2025 VG39, more than 1,950 arcseconds away. A second check compares S107 with each orbit on its own last reported date, reducing reliance on extrapolation of poor orbits. There were 10,388 dates with day precision. A deliberately broad allowance for intra-day motion flagged one fast object, 2020 TK9. We then compared 697 actual MPC optical measurements for ten relevant objects, including 2020 TK9, 2025 VG39 and 1995 YY3, the object with incomplete date. The smallest separation from the nominal S107 projection was 746 arcseconds. The angular approximation used the geocentre. Site parallax of approximately 0.2 arcsecond for S107 is negligible here.

The MPC Isolated Tracklet File snapshot contains 8,926,785 lines. We excluded 56,025 outside the date or line-type selection and 93,364 with unparseable or out-of-range fields, retaining 8,777,396 measurements. Fourteen measurements in four groups entered a deliberately loose location screen. Their measured rates ranged from 11.36 to 33.66 arcseconds per hour, while S107 projected to 2.56–2.88. Local linearized uncertainties become very approximate over decades. The search is incomplete, especially for spacecraft observations, missing lines and unmapped catalog errors. This is a check for likely confusion, without a claim of historical priority or an exhaustive survey of minor planets.

The weekly projections for 2027–28 are geocentric, at 00:00 UTC, in astrometric ICRS degrees. All major and minor axes and offsets are in arcseconds. Position angle is measured in degrees east of north. The illustrative radius is the maximum of solution shift plus three times the major axis for the listed models. It is a planning aid, without a guarantee of coverage. A spacecraft can see a significantly different position. Use an updated orbit and the actual observatory for any observing plan.

## File guide

| Contents | Files |
|---|---|
| Original Roman measurements, Roman-only velocity and footprint reconstruction | `roman.csv`, `planning.py`, `pointings.csv`, `webb.csv` |
| Search history, products, survey directions and possible sequences | `timeline.csv`, `search.csv`, `objects.csv`, `trials.csv`, `sequences.csv`, `directions.csv`, `survey.py` |
| Five search centroids, forecast files and barycentric vectors | `initial.csv`, `visit1.csv`, `predictions.csv`, `horizons.csv`, `states.csv` |
| Detector measurements and checks | `extract.py`, `archives.csv`, `nircam.csv`, `local_peaks.csv`, `localnoise.py`, `localnoise.csv` |
| Reference-star ties | `gaia.csv`, `parallax.csv`, `pairs.csv`, `stars.csv` |
| Shift and direction controls | `translations.csv`, `rotations.csv`, `forced.csv`, `wrong.csv`, `signed.py`, `signed.csv`, `field.py`, `field_scores.csv`, `field_positions.csv` |
| Plotting and simultaneous-channel positions | `figures.py`, `display.csv`, `positions.py`, `color_archives.csv`, `color_registration.csv`, `color_positions.csv` |
| Joint fit, spacecraft projection and numerical checks | `dynamics.py`, `fit.csv`, `gm.csv`, `planets.csv`, `earth.csv`, `earth_all.csv`, `integrate.py`, `integration.csv`, `experiments.csv` |
| New JWST measurements in ADES-style pipe notation for refitting | `astrometry.psv` |
| Uncertainty tests and illustrative future locations | `systematics.py`, `sensitivity.csv`, `stress.csv`, `bootstrap.csv`, `projections.py`, `projections.csv` |
| Alternate Roman identities | `distinct.py`, `others.csv`, `identifications.csv` |
| Known bodies and unidentified observations | `known.py`, `neighbors.csv`, `lastnight.py`, `lastnight.csv`, `records.py`, `mpc_receipts.csv`, `mpc_obs.csv`, `mpc_check.csv`, `itf.py`, `itf_nearest.csv` |
| Query receipt, setup and offline verification | `literature.csv`, `requirements.txt`, `verify.py` |

Right ascension and declination are degrees. Tangent offsets are east and north in arcseconds unless indicated. Times with “tdb” use MJD TDB. Detector times use MJD UTC. The `fit.csv` residuals are model minus measurement. The score in `nircam.csv` named `snr0` is forced at the locked position. `snr_peak` is the local search peak, while `snr` uses the fitted trail. The approximate native-fit flux is in nJy and is a diagnostic. The PSV contains only the 34 new JWST measurements. It uses JPL DE440s Earth positions and the header spacecraft vectors to give geocentric coordinates in ICRF kilometres, MPC station 274. Its individual error columns cannot encode the shared terms. The file is for refitting and does not include submission metadata.

## Sources and limits

- Roman measurements and target metadata come from the [public Skydex parent code](https://github.com/macrogrants/skydex/tree/a61678b7c98d3e478b2b4d9fc4f09146e7f875f2/findings/code/roman-1400-xmm-lss-tnos). The Git blob IDs for objects and detections are respectively `dedd335c431bc776b588b701e75596756e701a76` and `0e7711c84cd992f8e6f698516d257ec510e727c4`. Reuse of their Roman astrometry is essential to the linkage.
- JWST GO 7814, MINERVA, PI Adam Muzzin, through NASA/ESA/CSA, STScI MAST and the ESA JWST archive. Short and long channel receipts include the MAST URI, calibration version and SHA-256 for each specified byte prefix. The survey digest covers the first 17,280,000 bytes of each full-detector product. Only the SCI extension is needed at that stage.
- Gaia DR3 reference coordinates and proper motions come from ESA's Gaia Archive. The supplementary `gaia.dr3lite` parallax check used [GAVO](https://dc.g-vo.org/tap). Planet and observer positions come from JPL DE440s and Horizons. The [MPC](https://minorplanetcenter.net/) provided Distant.txt, the ITF and OBS80 records via the public get-obs service. Use `python ../records.py --refresh` to fetch fresh observations in a separate workspace. The default checks use the frozen records.
- `literature.csv` records arXiv, OpenAlex, Crossref, Zenodo and Skydex queries on 27 December 2026. Entries distinguish total reported hits from the limited titles checked. [The Webb faint-TNO survey](https://arxiv.org/abs/2609.09044) and [its joint Hubble work](https://arxiv.org/abs/2609.09008) used different 2023 observations under GO 1568, in a field near RA 13h58m. These are prior examples of related science. We found no match to this particular Roman–Webb association among the consulted records. IMCCE SkyBoT returned HTTP 403 and a supplementary JPL Small-Body Database request was unavailable. Neither is counted as a negative search. Other work may use different identifiers and unindexed observations.
- The SHA-256 values for DE440s, Distant.txt and the ITF respectively are `c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2`, `cecdbbbe88531f14b024b433207002a1e7bf74086598a733edab428f4149271c` and `59a594625b7d99d0c06bea74bc04c1d1d63b536bef3cec1fa90402edf03e1692`.

## Paired group omissions

Run `python -B omitgroups.py` to refit the orbit nine times. Each fit omits one of the three Roman visit and filter combinations and one complete NIRCam visit. The pre-existing full fit initializes the optimizer. No excluded position contributes to the refitted objective. Each observation appears in three test folds, so 126 residuals represent 42 distinct observations. The maximum separation is 0.04391 arcsecond and the fitted barycentric distances span 45.458 to 45.519 au. This is an internal sensitivity check on a selected association. It adds no new dates. The offline verification script repeats the fits.

## Additional all-asteroid veto

I also compared the earliest usable Webb detection and the latest Roman detection with the nominal orbits in a 25 December 2026 local copy of [MPCORB.DAT.gz](https://www.minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz). The gzip SHA-256 was `6010d04690f35fce69027c377f265f7c2fef4946584e888edb3420a827c266fb`. The two measured directions, reception times in MJD TDB and barycentric spacecraft positions are in `s107-scan-input.csv`. The scan uses 1,604,101 readable elliptical entries, including the main belt. The closest nominal match across the two dates, 2025 VG39, misses by 1,952.8 and 4,343.2 arcseconds. The individual nearest misses are 375.6 and 268.9 arcseconds. The pairs of distances are angular chord lengths multiplied by arcseconds per radian.

Run these commands here with a C++17 compiler, the gzipped catalogue and JPL's DE440s kernel. New catalogue snapshots will change the result. The source files remain in this directory. The result table retains the closest combined matches and single-epoch neighbors in each chunk, along with any entry closer than 900 arcseconds in the first window.

```sh
mkdir -p scratch
g++ -O3 -std=c++17 -shared -fPIC trajectory.cpp -o scratch/libtrajectory.so
python fullscan.py scratch/MPCORB.DAT.gz scratch/de440s.bsp s107-scan-input.csv scratch/libtrajectory.so scratch/nominal.csv
```

The screening pass advances nominal osculating states with fixed four-day steps, iterative light time and the Sun and eight planetary systems. It is an approximate veto, especially for old, eccentric or poorly observed objects or close planetary approaches. It does not account for full orbit covariances, non-gravitational forces, unpublished sightings or a comprehensive comet catalogue. This calculation supplements the long-arc fit and its separate checks of actual dates and individual observations.
