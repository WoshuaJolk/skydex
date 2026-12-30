# GCT0495 • testing a proposed 2004–2024 observation arc

The object and its CFHT observations come from G. Cerati's [GCT survey](https://skydex.org/gct-archive-407-tnos). The proposed association is provisional. This is a targeted reconstruction for GCT0495. A full rerun of the parent survey is outside its scope.

## Reproduce

Use Python 3.11 or newer. Run in this directory. With NumPy and pandas installed, run `python3 -B replay.py` to recalculate the control ranks and verify the supplied tables. Run `python3 -B figures.py` with Matplotlib, Pillow and DejaVu Sans to render both images. The display CSVs hold one 121-by-121 row block per instrument, DECam first and Pan-STARRS1 second. They are resampled display pixels in local robust background units, unsuitable for astrometry.

For an independent orbit reconstruction, also install SciPy, Astropy, jplephem and pyerfa. Place JPL [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in this directory. The SHA-256 used here is c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. On Linux run

```sh
g++ -O3 -shared -fPIC engine.cpp -o engine.so
python3 -B refit.py
python3 -B local.py
```

The first script fits the trajectories from the published positions, input catalog elements, ITF coordinates and measured DECam centroids. It checks the maximum residual and reduced chi-square for 24 orbit fits. The second uses positions derived by choosing the nearest qualifying local peak to the CFHT-only prediction. All table angles are degrees except offsets, axes and positional uncertainties in arcseconds. Times are UTC MJD unless a TDB column is identified. Predictions in prospective.csv are for T09.

To retrieve the images, install requests and run `python3 -B retrieve.py` from this directory. It requests the four NOIRLab CCDs and six STScI sky stacks, checks SHA-256 digests, remeasures the compensated-filter grids and centroids and checks the peak search. Allow several hundred MB of network traffic. Timeouts, changing archive products or new FITS serializations may require inspection. The offline checks need no images or network access.

## Inputs and sample selection

* [CFHT positions by G. Cerati](https://github.com/macrogrants/skydex/blob/aca1b177d10744a6272f65b76309369495b4e37b/findings/code/gct-archive-407-tnos/GCT0495.psv). The attached GCT0495.txt preserves all 22 measurements and the original credits. The catalog row is from the same survey. GCT0495 has no designation in that row.
* [MPC isolated tracklet file](https://minorplanetcenter.net/iau/ITF/itf.txt.gz), SHA-256 e2eb9775f3bd141de88a5509a6fb031735c83ccd1bb90e6834d5ed38f30d7d2b. This file changes. The original 80-column records are preserved in raw.csv. T09 is Subaru. No Subaru pixels enter this analysis.
* The wider exploratory search recovered 3,631 positions for 161 targets from public tables and retained 145 orbit fits. A two-nearest-neighbor space and time screen with a two-day grid screened about 8.78 million parseable isolated measurements before observer-specific propagation. Coverage and record parsing were incomplete. This object had all its catalogued positions, a coherent two-point extension and two testable intermediate dates. This is a post-selection study.
* The nearest orbit in an approximate screen of 9,817 entries from the [MPC distant-object list](https://minorplanetcenter.net/iau/MPCORB/Distant.txt) lay about 2,602 arcseconds away at the first T09 epoch. See neighbors.csv. This screen cannot exclude a different designation, pending submission, private linkage or prior work.
* trial.csv identifies every planned DECam exposure and the joint prediction. signal.csv includes NOIRLab file URLs and hashes. DECam programs 2018B-0122 and 2020A-0415 used 150 s VR integrations. Image positions are based on archive WCS. No local Gaia recalibration was applied to DECam. The two Pan-STARRS1 bands are stacked sky references at each position. ps1.txt lists the STScI URLs and checksums. Filenames have target dates for cross-reference, not PS1 observation dates. See [Pan-STARRS1 archive](https://outerspace.stsci.edu/display/PANSTARRS) and [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/).

## Measurements and limits

Predict topocentric directions using a massless barycentric test particle under the Sun and eight planetary systems, DE440s positions, two-day integration steps, iterated light time and MPC observatory locations. Retain the quoted 0.15 arcsecond CFHT uncertainty and add a 0.10 arcsecond common floor within each site and UTC date. Try 0.15, 0.30 and 0.60 arcseconds per axis for DECam and Subaru. Match rows to their physical epochs, with no duplicated measurements. Formal covariance is conditional on this force and noise model. The low reduced chi-square of 0.053 at the middle weights argues against interpreting nominal error ellipses as calibrated coverage.

For each image take the difference of two Gaussian smoothings at one and three seeing sigmas. Compare the predicted position with an 81-point square grid at four arcsecond intervals, excluding the center from the 80 controls. Each row of grid.csv and refgrid.csv follows signal.csv and refmeasure.csv respectively. Column zero is the target, followed by controls in the order generated by sample.py. Subtract the control median and divide by 1.4826 times the median absolute deviation. Clip each response to ±4, average first by date and then between dates, and standardize again against the shifted tracks. The rank is a local diagnostic. Controls may overlap sources and the dates were selected, so its value is neither a detection significance nor a survey-wide probability.

Fit robust elliptical Gaussians to 21-pixel windows centered near the joint predictions, allowing five pixels of centroid motion in each coordinate. The CFHT-only predictions differ by 1.46 and 1.74 arcseconds and give negative fixed-position scores on both dates. A secondary test searches four arcseconds around each CFHT-only position for an interior 5-by-5 pixel local maximum above three robust background units. This radius and threshold were tried after inspection. There was one qualifying peak per image. The unrestricted maximum in the October disk falls on its boundary toward a bright neighbor, as reported in peaks.csv. The local test therefore matters. local.csv records the same peak search for all 80 displaced tracks, with grid 40 at the target. Only one control has a peak in all four images and it misses by up to 4.16 arcseconds.

Two frames taken minutes apart on each date cannot demonstrate intra-night motion on their own. The fixed-sky comparison uses different passbands and depths. It reduces the likelihood of a persistent source without ruling out a faint background blend. The reverse fit excludes T09 positions from the normal equations but retains image selection based on those positions. An independently selected later epoch would be a stronger test.
