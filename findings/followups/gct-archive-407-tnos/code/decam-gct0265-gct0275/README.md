# DECam tests of possible observation arc extensions

This directory includes the offline replay and its input tables. For the full reconstruction and any additional files named below, use the [complete code and data at the archived commit](https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/gct-archive-407-tnos/code/decam-gct0265-gct0275/). Run reconstruction commands in that directory.

Gioele Cerati's [GCT archive](https://skydex.org/gct-archive-407-tnos) and [survey](https://arxiv.org/abs/2611.14330) identify GCT0265 and GCT0275. Its catalog spans are 1,466 and 1,493 days. We use seven DECam positions per object from [Federico M. Giorgi’s S5](https://doi.org/10.5281/zenodo.25157200), identifiers NSC0186 and NSC0238. For GCT0275 the seven cover part of the 12-date GCT series. Do not count those releases as independent observations. The [resonance study](https://skydex.org/gct-neptune-resonances) already discusses both objects.

## How we chose the exposures

We first compared 887 distant-object orbit states with 8,779,036 valid positions from the public [MPC Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/itf.txt.gz), including searches on known links for comparison. The V00 label C1M26QP on 19 January 2026 and the Sloan 705 labels 08bde3 and 12286a in 2005 and 2006 warranted checking. We used positive right ascensions for the Sloan records. The original lines and converted coordinates are in itf.csv and subset.csv. The nearest alternatives in our 9,817-orbit [MPC Distant](https://minorplanetcenter.net/iau/MPCORB/Distant.txt) screen were over 5,700 and 350 arcseconds away at the checked dates. This is an incomplete alias test. The ITF SHA-256 was bba88f0523667e5ec592c57733483941ee6c9a035e48a12a5384be7e929e4ad6 and Distant was 782e785b41e3d1e226164ef1f673300c9ea9d6883b9dca2a652972db6aa4c691.

The search used the joint S5 and ITF trajectories. We queried the NOIRLab Astro Data Archive for released DECam calibrated images of at least 30 seconds over the predicted paths from 2019 through December 2026. The metadata were incomplete. For these two objects, 16 candidate fields passed our footprint check, including both exposures on one previously measured date. Two files could not be retrieved, on 4 May 2024 for GCT0265 and 3 November 2023 for GCT0275. The archive dates use exposure midpoints in UTC. exposures.csv lists the frozen input positions in degrees and predicted major one-coordinate uncertainties in arcseconds. Our test concerns the two selected trajectories and those 16 fields. It cannot measure the purity of all ITF matches.

## Image checks

For each available image we measured the sky position predicted from the joint orbit before searching for a centroid. We took the difference of two Gaussian smoothings with the narrower standard deviation equal to the header FWHM divided by 2.355 and the other three times as wide. We subtracted the median of 80 nearby positions and divided by 1.4826 times their median absolute deviation. The controls form a nine by nine grid with four arcsecond spacing excluding the central position. The largest 2021 score uses this empirical scale. No statistic here is a Gaussian detection significance. Bright stars, detector problems and correlated backgrounds can give extreme results.

For centroid estimates we fit an axis-aligned Gaussian plus constant in a 21 pixel box with soft L1 loss. Widths may range from half to twice the header value. Local linear world-coordinate transformations come from the calibrated image headers. We have not tied these reductions to an independent star catalog. Reference-image fit columns are diagnostics of the background and have no astrometric interpretation. The displayed cutouts have north up, east left, 0.22 arcsecond sampling and 1.15 pixel smoothing in the original detector coordinates. We normalize separately using the median and scaled median absolute deviation.

Pan-STARRS1 griz stacked images provide same-sky references. Where available we also checked Legacy Surveys DR9 and DR10 grz cutouts. The references share pixels across repeated measurements and the Legacy releases can overlap. We quote relative responses only. The public comparison sources and hashes are in sources.txt. For 23 October 2023 the Legacy g and r layers were empty. The z layer shows a strong source at the second pointing. We excluded that entire night. The October 2022 visit has a weaker signal and possible background light. The September 2022 images have negative responses. No late date was selected by a blind threshold.

## Orbit fits and limitations

The S5 fit uses the supplied uncertainties and a 0.10 arcsecond floor shared within a DECam night. ITF weights are 0.18 arcseconds for individual V00 positions with 0.18 shared and 0.30 for Sloan with 0.25 shared. Our new DECam centroids receive 0.20 arcseconds per coordinate with a 0.10 shared floor. We also ran 0.10 and 0.40 per coordinate. The two 2024 positions are separated by just 133 seconds and the 2023 sequence spans about 12 minutes. The short baselines give little leverage on motion within a night.

The maximum residual is a two-coordinate angular separation. The quoted comparison uses model S5 and model add both bands, withholding the ITF positions in both fits. Model add both and ITF is the conditional joint fit. Model with ITF excludes our new centroids. Single-exposure fits, the 2024-only comparison, predicted uncertainties and individual signed residuals are included. Formal errors assume the model and weights. Changing the orbit inputs changes those uncertainties, so an improvement in raw residual alone does not establish the association. We used these data to choose the objects and fits. Neither an approved orbit nor an MPC submission is implied. We do not establish priority.

## Reproduction

Run replay.py for an offline verification from measurements.csv, controls.csv, orbit-tests.csv and residuals.csv. It needs Python 3.12, NumPy and pandas. To reproduce the panels from the three pairs of displayed image arrays, run panels.py with Matplotlib and Pillow.

For a full rebuild in a scratch copy add requests, Astropy, pyerfa, SciPy and jplephem. Place [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in the code directory. The kernel SHA-256 is c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. Then run the following commands from that directory.

    g++ -O3 -std=c++17 -fPIC -shared engine.cpp -o engine.so
    python rebuild.py
    python sample.py
    python predict.py
    python panels.py
    python replay.py

The first Python command fetches the selected DECam detectors and reference fields with checksum validation. Network timeouts require retries. The table of predictions is frozen to allow repeating the image measurements. The refit recomputes angular residuals against the fitted centroids. The original survey and archive selections are outside the offline replay.

Data from the Víctor M. Blanco telescope at Cerro Tololo via NSF NOIRLab, [Pan-STARRS1](https://outerspace.stsci.edu/display/PANSTARRS) via STScI, the [DESI Legacy Imaging Surveys](https://www.legacysurvey.org/acknowledgment/), the Minor Planet Center and the cited authors.
