# 2025 LP2 | Candidate recovery

This note describes an association with a known object. Credit for the 2025 observations and original discovery stays with Rubin. These measurements have no official standing. The data table contains no MPC submission headers.

## Reproduce

Use Python 3.12 with NumPy, SciPy, Astropy, requests and kete==3.3.0. In this directory run

```sh
python fit.py
python measure.py
python measure.py --gaia
python motion.py
```

The fit uses only the bundled numbers and Kete's default SPICE kernels, including DE440s. Its first import may fetch kernels. The optional image checks download selected public NOIRLab detector extensions into lp2-inputs. The second measurement run recomputes the field translations using Gaia DR3. The motion test also requests an April comparison frame. For cached inputs use --offline on the image scripts. Keep the scripts together.

## What went into the fit

- MPC get-obs, ADES_DF for 2025 LP2, non-deprecated rows as of 2026-12-29. The JSON preserves reported coordinate errors. For this fit only, use a 0.10 arcsec floor on each axis, reported correlations and a 0.1 s timing uncertainty. Seed the fit with rounded elements from the JPL catalogue. JPL's 20-observation orbit is a starting point, not the MPC baseline.
- [Fink](https://lsst.fink-portal.org/) Rubin alerts by diaSourceId, checked against ALeRCE. Time in the input is midpointMjdTai. Convert via Astropy, use X05 and assign 0.15 arcsec per axis. The two brokers distribute the same underlying detections. The first search used OrbitSift revision 86f9363d2524944a55148a1a46b314aba4e8b2b3 and a line of variations from the 2025 arc. Forty shifted-field controls produced no multi-night link. That count cannot calibrate a false-match probability.
- [NOIRLab](https://astroarchive.noirlab.edu/) programme 2025A-729671, DECam W84, calibrated individual exposures. UTC midpoints use DATE-OBS plus half the exposure. Use 0.20 arcsec per axis as a working weight. All DECam decisions appear in inputs.json. The remeasurement script covers the four selected exposures and the second June 26 frame. Additional frames during the same season were inaccessible, outside the selected footprint or unreleased at the search date. No completeness claim.
- The exploratory DECam screen used forced S/N ≥6 and a free Gaussian width between 0.7 and 1.5 times the header seeing. Flux noise is a robust spread at nearby control placements. Fit the centroid freely using a fixed Gaussian width. The measured coordinates retain extra numerical digits for repeatability only. The magnitudes and errors of the alert sources are not used to infer size.
- The primary orbit uses 37 MPC, four DECam and two alert positions with no automatic rejection. The displayed heliocentric ecliptic elements refer to JD 2460890.5 TDB. In 512 samples of the formal local covariance, the 16th to 84th percentiles of semimajor axis are 46.641 to 46.655 au. This narrow interval is conditional on the linkage and assumed errors. It excludes systematics and search selection.

## Two different residual tests

The table in the finding uses observed minus calculated for the Gaia-corrected Gaussian centroids, predicting both June exposures from the other 42 positions. Both are outside that fit. The main 43-position solution includes only exposure 1492985. Its two June offsets in arcseconds (east, north) are (+0.087, +0.015) and (+0.084, −0.168). Dropping both May measurements from the July prediction test still gives errors of 0.15 and 0.35 arcsec.

The separate differential test uses an empirical point spread function from unsmoothed field stars and a sloping background. The June r exposures 1492985 and 1492996 are 41.65 minutes apart. Their differential motion, after local registration, is (−1.318, −0.507) arcsec east and north versus (−1.294, −0.300) predicted from the MPC plus Rubin fit. The difference of path lengths is 0.084 arcsec. The norm of the vector difference is 0.209 arcsec. The formal along-track error excludes model and registration systematics.

At their respective positions the empirical profile S/N values are 6.44 and 5.46. At the opposite positions they are −0.34 and +0.78. On 15 April 2026 both locations are consistent with background. A nearby source is about 4–5 arcsec away. The weaker June frame has forced Gaussian S/N 4.995 and is used for the motion test only. The May r profile was narrow on one axis, so fit.py reports the effect of dropping it. The two WebP panels show a common 7.5 arcsec field with north up, east left and linear interpolation for display.

## Scope of the public checks

The MPC and JPL distant-object screens singled out LP2. SkyBoT returned LP2 near the July positions and on some DECam queries but missed it on others. The nearest alternative listed in either June query was 2015 XK246 at more than 75 arcsec. Catalogue omissions cannot establish uniqueness.

No corresponding public linkage surfaced in the sampled SkyDex records, open PRs, [Solar System Alert Linking](https://sso.fullnode.pro/search?q=2025+LP2), [PyRoOrb](https://www.pyroorb.net/rubin-finds/) or [Cerati's tables](https://arxiv.org/abs/2611.38833). The search included designation variants, source IDs and visit IDs where available. A known recovery, 2025 NP191, served as a positive control. These checks cannot rule out a prior unpublished linkage or association inside a survey pipeline. No priority claim or formal submission to Rubin or the MPC is implied.
