# UDS-25A · a moving point source in MINERVA

UDS-25A is a local identifier. Neither a formal designation nor an official orbit exists in these files. The candidate comes from two visits in JWST GO 7814 (MINERVA, PI Adam Muzzin). The 24 short-channel images are publicly available from MAST. The 24 uncalibrated products record those same exposures. We have no confirmation at another telescope or on a third date.

## Quick replay

Run `python3 -B verify.py` with Python 3.12, pandas, SciPy, NumPy and Astropy. It checks the search counts, holdout tables, raw drift scores and control ranks, fits a zero-radial-speed solution, repeats five optimizations across the distance grid and computes profile limits. Individual tick labels are rounded. Orbit parameters are diagnostic. Do not use any row as a precise ephemeris.

## How the source was selected

The wider search covered 147 detector visits with completed fine rankings. Earlier work using Roman objects motivated the field choice. We searched the full detector in each visit, without input target coordinates. We projected trial motions for bound objects at 29–350 au, at 0.17–3.30 arcsec per hour, onto a grid. We repeated the search with reversed rates. There were four sets of three dithers per detector. We subtracted fixed sky structure in each set, warped images to a common grid, then ranked and refined trails. The thresholds in pipeline.py require a combined score of 8.5, at least eight hits, at least nine usable frames and f3 of at least two.

The table search.csv contains 185 passing forward peaks and 234 reverse ones after de-duplication. Diffraction structure, stars and galaxies can fool the search. Both detectors containing UDS-25A had exactly one forward solution and no reverse one. See blind.csv. The blind scores 14.51 and 15.08 are ranking variables. The 12 images of each detector were all used in that search.

The first detector A2 gave a track with predicted coverage in a second visit on B3. The forecast in future.csv came before inspecting B3. We evaluated eleven fixed tracks over all 12 B3 frames, using the same maximization at each translated position. In the original aperture test, 50 of 106,310 control locations scored at least as high. After seeing stationary contaminants, we used the blind search's background removal as a second diagnostic. Its best score 10.14 exceeded all 106,351 usable comparisons. Reversed and stationary paths scored 2.16 and 0.02 at the target. Nearby grid locations correlate. Neither result supplies a survey-wide probability. The winning trial distance 41.72 au is a grid label, not a distance determination. See scope.md and holdout*.csv.

## Detector-level test

Before retrieving the uncalibrated files we fixed a direction test using positions and rates from fits to the calibrated images. See pre.txt. Each SHALLOW4 integration has six averaged groups. We formed (G5 − G3) − (G2 − G0), with numbering from zero. The two interval centers are separated by three times 53.684 seconds. This contrast cancels any constant count rate in a pixel. The measurements share the photons used to select the source and the calibration pipeline can use nonuniform weights.

We retained calibrated DQ=0 pixels, subtracted column and row medians, divided by a robust noise scale and clipped at six units. For each image we projected the predicted shift into detector coordinates and applied a normalized difference of two Gaussian kernels. We repeated the test with a perpendicular kernel and at 0.065″ grid offsets out to ±4.225″ per axis excluding the central 0.5″. We sum and divide by the square root of the usable frame count, requiring at least 90% coverage. Row zero of each scores file is the target. This is a relative score, with ties and correlations possible. The cutouts in figures.py use smoothed calibrated intensities for the blink and smoothed, normalized raw differences for the stack.

## Astrometry and distance

The two position and velocity estimates in phasefit.csv come from fitting all exposures per visit using native detector PSFs and relative field-star shifts anchored to Gaia. Positions are ICRS degrees, rates east and north in arcsec per hour, times in MJD. The two sw tables and ramp.csv list fitted path coordinates, not 24 individual astrometric observations. The independent per-frame fits in centroid-strict.csv use the search seed and field ties. The maximum centroid offset is 29.2 mas. These fits reuse the same pixels. The ledger includes simultaneous long-wave images for context. Only the short channel contributes to the raw-motion test. moving-main.csv reports model-dependent photometry in nJy. F300M and F460M provide no compelling detection. No composition follows from the broad colors.

The supplied visit covariance includes floors of 5 mas in position and 3 mas per hour in rate. trial.py uses the actual JWST barycentric trajectory from JPL Horizons interpolated with velocities, plus the Sun and eight planetary systems from DE440s, and iterates light time. The reference state uses MJD 60881.7 TDB, equatorial au and au per day. The range grid steps by 0.5 au, with radial speeds from −0.004 to +0.004 au per day. Keep bound solutions only. A profile increase of 3.842 gives 27.5–51 au. A looser covariance with 12 mas and 8 mas per hour floors and 1.4 times the reported errors gives 23–62.5 au at zero radial speed. This is a sensitivity test, not a calibrated confidence interval. The profile can extend inside Neptune's orbit.

## Optional archive rebuild

Work in a clean copy of this directory with requests, Pillow, Matplotlib, PyArrow and a C++ compiler in addition to the replay dependencies. MAST may reprocess the data. Restore or review the original product versions if the hashes change. The two core visits require a few GB of network traffic. The scripts for the blind search and the holdout read only the science extensions of the calibrated images. The raw test also uses the data quality masks. The optional rebuild uses the supplied field registration, calibrated PSF widths and fitted path as inputs.

```
python3 getcal.py
python3 raw.py
python3 ramp.py
python3 figures.py
c++ -std=c++17 -O3 -fPIC -shared pursue.cpp -o pursue.so
python3 pipeline.py jw07814002005-a2 jw07814002009-b3
python3 holdA.py
python3 holdDiffA.py
python3 trial.py
```

These commands rerun just the two detector searches. Reprocessing the entire wider search, re-solving field ties, and repeating all earlier literature and catalog checks are outside this replay.

## Identity and prior work

The nominal MPCORB screen used the first and last image times and the spacecraft observer. It propagated 1,604,127 elliptic orbits from the December 29 archive. The nearest two-epoch RMS was 536.7 arcsec. The nearest rows are in mpc.csv. Fetch MPCORB.DAT.gz from the Minor Planet Center and de440s.bsp from JPL. Install jplephem, compile engine.cpp as above to engine.so, then run `python3 fullscan.py MPCORB.DAT.gz de440s.bsp webtwo.csv engine.so repeat.csv`. Catalog updates change results. The input MPCORB SHA-256 is 97617ddcdbe342f560455222ef79e6be95d72acd2af8636c873cd00dab175e43.

Prior checks included the JPL Small-Body Database, comets, other Skydex tracks, and a public MPC Isolated Tracklet File snapshot. The ITF search parsed 8,777,396 positions and screened 10,577 potential tracklet associations with a joint fit. Its strongest formal fit, K95 /10P20X, consists of two identical coordinates only 98 seconds apart in August 2018 at roughly R=19. The brightness mismatch with the very faint Webb source and the lack of measured motion leave this unconvincing. tracklets.csv lists the 40 best fits. GCT0087 is inconsistent with the required orbital plane. Searches of available HST imaging did not supply a third epoch. The file literature.csv records the earlier title screen. Nominal propagation can miss uncertain or unpublished orbits. No priority claim or MPC submission is implied.

## Reviewing geographic proximity flags in the Skydex checker

The December 29 snapshot of the repository (b61c8ec3) returns 21 nearby articles inside the two-degree moving-object cone. cone.csv contains their representative sky positions and epochs. Four are stationary galaxy or supernova entries. One concerns T dwarfs with no epoch on the card. Among the other 16, a withdrawn card repeats the reference position of R1400-S059 and several positions represent whole lists.

Run `python diag.py` in this directory for a coarse trajectory check. It interpolates the state and fit score from standard-grid.csv and samples ranges of 17–64 au in steps of 0.2 au and radial speeds of −0.004 to 0.004 au/day in steps of 0.0002. Retain speeds below escape and fit penalties within 25 of the minimum as a broad screening choice. This gives 6,433 sampled states. Propagate in a barycentric point-mass approximation with 48 steps and an approximate light-time correction. Compare the coordinates on each dated moving card using Earth or an approximate L2 position at 1.01 times Earth's barycentric position. The smallest sampled separation exceeds 1,880″. The test addresses the dated reference coordinates only.

For two large Roman lists we also retained 245 rows from [objects.csv](https://github.com/macrogrants/skydex/blob/b61c8ec3/findings/code/roman-1400-xmm-lss-tnos/objects.csv), including the weaker and known entries, and the first astrometric record for each of 20 objects from [astrometry.csv](https://github.com/macrogrants/skydex/blob/b61c8ec3/findings/code/sfjc-roman-xmm-lss-tnos/astrometry.csv). The latter supplies deduplicated observer samples. Interpolate the Roman observer path, calculate directions at 17 epochs over the roughly five-day span and interpolate directions to each record. The closest sampled separation is about 580″ for R1400-S005. The two lists can overlap. These comparisons are finite, approximate screens. They cannot exclude all allowed orbits, poorly determined objects, other members of multi-object catalogs or unpublished matches.
