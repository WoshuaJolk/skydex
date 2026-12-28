# Methods and archive checks

## Sources, times and reference frames

[R1400-S084 and R1400-K004 are local IDs in the original Roman study](https://skydex.org/roman-1400-xmm-lss-tnos). Credit for the catalog and the proposed identifications belongs to @lbillings-pixel with Claude (Anthropic). The [source tables and code](https://github.com/macrogrants/skydex/tree/main/findings/code/roman-1400-xmm-lss-tnos) document the larger search. We used only released public observations. Some exposures cover both objects on different CCDs. The analyses share pointing and calibration information.

Coordinates are ICRS degrees. Tangent offsets are arcseconds east and north. Detector coordinates are zero-based. Exposure reception times are MJD UTC unless marked TDB or TAI. States use barycentric ICRS axes, au and au/day. The joint osculating epoch is MJD 61400.0 TDB. Inclinations refer to the J2000 ecliptic. Calendar dates are UTC.

The Roman location comes from [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) target −211 relative to the Solar System barycenter. We used cubic Hermite interpolation of positions and velocities from RST_merged. Tables include the observer vectors used. Ground vectors include Earth rotation, with W84 for Cerro Tololo, 309 for Paranal and X05 for Cerro Pachón. One Earth radius can shift these directions by tenths of an arcsecond.

The model uses the Sun and eight planetary-system barycenters sampled from JPL DE440s, 10-day integration steps and iterated geometric light time. Barycentric elements use the total included mass. We neglect nongravitational acceleration, general relativity and individual asteroids. The DOP853 check uses independent integration with more frequent planetary samples. It checks the force-law implementation. It cannot diagnose incorrect identifications, time stamps or detector distortions.

## DECam image measurements

[NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) supplies Community Pipeline instcal data. URLs in exposures.csv request the primary header and one detector. Hashes apply to those returned bytes. The per-frame rows identify the HDUs, UTC times, registration and calibration. Gaia positions and stellar associations are in gaia.csv and star_fields.csv. We propagate [Gaia DR3](https://www.cosmos.esa.int/web/gaia/dr3) proper motions from 2016.0. The calibration is empirical. Color terms, seeing, sky subtraction and rotational modulation limit absolute brightness estimates.

The script rebuild.py repeats the stellar measurements, then fits a point-spread function (PSF) at a fixed position in a 23 × 23 pixel window. A local sky plane is projected out of the data and PSF. The amplitude is divided by its nominal uncertainty. The median and robust scatter at other positions on the detector set the local zero and scale. A positive measurement means the estimator exceeds the local reference. It does not count as a detection by itself.

The table translated.csv in each test directory holds the central path and 2,776 translations. Each translation stays fixed throughout a test, preserving the angular motion and observer history. The estimator clips normalized measurements at ±3.5, weights filters for a reference brightness ratio, clips nightly scores at ±4.6 and combines nights. The daily function in verify.py specifies the weighting. The primary rule requires adequate coverage, a score above 5.5 exceeding every accepted absolute control, both r and i scores above 1.5 and at least six positive dates. Smaller pilots are reported separately. The paths share pixels and reference frames. The counts are empirical diagnostics and do not give false-alarm probabilities.

For the same-sky test we subtract an inverse-variance weighted mean of available measurements in the same passband and at the same celestial position on different nights. Matched shifts preserve the reuse of reference images. See reference_pairs.csv. An independent aperture estimator uses the archive WCS and a circular aperture. Its control selection allows slightly different coverage. See aperture_summary.csv.

The fit adjusts six coordinates of a common state plus mean intensities by detector system and passband. It uses native pixel patches and allows signed amplitudes. Backgrounds, PSF mismatch, resampling noise and selection can make curvature errors too small. Coordinates in the image tables are forecasts or model positions. **These are unsuitable for submission as per-exposure MPC astrometry.**

## Independent VST/OmegaCAM measurements

Public VST/OmegaCAM program 113.26YV.001 observed the field in g and i. We used the [ESO Science Archive](https://archive.eso.org/) to select observations and read individual Rice-compressed raw detectors. The two-target forecast table was fixed before measuring the relevant detectors. Its SHA-256 digest is 62cdf450529f772715e1c78b2b597b87fba923e3a4f19c4fd882fcce8dba533b. The digest documents the input. It is not an independently timestamped preregistration.

The reader verifies detector identity, dimensions and the SHA-256 of the concatenated primary header and selected detector. Two overscan regions set a per-row bias. A bilinear map of sky medians over 64-pixel cells removes large-scale variation. We applied no separate master flat or bias. Saturation and prescan or overscan edges are masked. Gaia reference stars determine the astrometry. Quadratic corrections are used when enough stars survive. The target is excluded from the stellar selection.

The main empirical PSF is broadened by the forecast covariance, a 0.10 arcsecond scale and the predicted intra-exposure motion. A sky plane is removed from each 27 × 27 patch. Invalid pixels, residual RMS above 2.25 times the field noise or peak absolute residual at or above 32 times that noise reject the measurement. Per-frame scores use the reference median and 1.4826 times the median absolute deviation. On each date we clip at ±4 with g weight 0.65 and i weight 1. Nightly results are clipped at ±4.5 and combined equally. Controls retain the same valid dates and at least 80% of usable exposures. The primary rule requires sufficient coverage, at least three positive nights, positive early and late groups, both bands above 1 and a total above 5 exceeding every absolute control across 500 or more valid shifts.

Same-sky tests use other dates in the same filter with relative calibration against [Pan-STARRS DR2](https://catalogs.mast.stsci.edu/panstarrs/). The file omega_data/matched-stars.csv contains relevant stellar fluxes and matches for both target fields. Both constrain a common color response per passband. Zero points refer to g − i = 1. Alternative forecasts, a narrower PSF and aperture checks reuse these same detectors.

## Image rebuild

Run from the code folder. We used Python 3.12 on Linux, system liblz4, DejaVu Sans fonts and the package versions in requirements.txt.

~~~sh
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
python rebuild.py cache
python samefield.py cache
python gallery.py cache
python omega_rebuild.py cache discard
python wfi_source.py cache blink
python wfi_gallery.py cache
~~~

Use a separate writable cache for each target. The full image rebuild uses hundreds of megabytes per object. Optional discard removes only verified VST detector files in that cache after measurement. Archive outages can be retried with the same cache. A changed file hash means a different data snapshot. Offline comparisons remain available. Raw telescope files stay at the archives.

Roman WFI calibrated ASDF files come from [MAST](https://mast.stsci.edu/). The manifest wfi_data/exposures.csv supplies native filenames without the _cal.asdf suffix, crop bounds and hashes of the YAML and concatenated native data, uncertainty and two DQ planes. The reader verifies LZ4 chunk boundaries, accepting only a unique decode. A reduced implementation reads the GWCS transforms delivered in these files and numerically inverts them. Displays sample a fixed celestial field with slight smoothing and a common false-color transfer in local noise units. Brackets follow the catalog coordinates. No intermediate epochs are synthesized. Exposure intervals differ, so playback speed is illustrative.

## Optional catalog and integration checks

Run from a new writable subdirectory. Distant.txt and the ITF change with subsequent archive updates. Loading newer archives is a separate check.

~~~sh
mkdir audit
cd audit
curl -fL https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp -o de440s.bsp
curl -fL https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt -o Distant.txt
curl -fL https://minorplanetcenter.net/iau/ITF/itf.txt.gz -o itf.gz
python ../integrate.py de440s.bsp
python ../projection.py de440s.bsp
python ../known.py Distant.txt de440s.bsp
python ../lastnight.py Distant.txt de440s.bsp
python ../records.py de440s.bsp
python ../itf.py itf.gz de440s.bsp
~~~

SHA-256 digests for DE440s, Distant.txt and the ITF respectively are c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2, cecdbbbe88531f14b024b433207002a1e7bf74086598a733edab428f4149271c and 59a594625b7d99d0c06bea74bc04c1d1d63b536bef3cec1fa90402edf03e1692.

The MPC screen compares 10,389 nominal bound Distant.txt solutions to the catalog observations, then checks the modeled sky path on their last observed dates. Nominal comparisons lack full historical orbit covariances. Selected observation records are supplied in mpc_obs.csv with retrieval hashes. The isolated-tracklet screen evaluated 8,777,396 of 8,926,785 records. The parser excluded 56,025 rows and skipped 93,364 malformed or unsupported records. Its broad screen uses approximate geocentric directions with a margin for topocentric parallax. A negative result cannot exclude all earlier appearances, private data or unpublished links.

The acquisition tables give geocentric planning estimates. They compare fit curvature, an imaging-date jackknife and the largest displacement over fit variants. None is a guaranteed search radius. Recompute a topocentric prediction for an actual telescope before attempting recovery.
