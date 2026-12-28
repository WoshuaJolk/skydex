# S44-01 · three observing seasons

S44-01 is a local label for one moving source. The search began in DECam images without using known orbit positions. The provisional identification with a Webb source is the central inference. No astrometry has been sent to the MPC.

## Quick verification

From this directory run `python3 -B verify.py`. The offline script uses Python 3.12, NumPy, pandas, SciPy and Astropy. It replays the fixed-coordinate controls from exposure scores, checks which measurements entered the fit, propagates a state with light travel time, refits the ground and combined astrometry and checks the retrospective Webb tests. The optional reconstruction below starts from telescope data.

The main tables are `astrometry.csv` for 40 ground measurements and `space.csv` for four Webb measurements. Sky coordinates are astrometric directions in degrees. DECam reception times use archive dateobs_center and Webb uses EXPMID. Columns tdb and mjd give the reception date in days, TDB and UTC respectively. Observer positions ox, oy and oz are barycentric equatorial au. The working interchange file `astrometry.psv` uses S4401 as a local identifier. The W84 entries leave the reference catalog blank. Webb uses observatory 274 and geocentric spacecraft vectors in km. This research export needs catalog, weighting and observer metadata review before any official submission.

## Discovery path

1. We used public NOIRLab DECam Community Pipeline images from 2024A-496962 and 2025A-697040, DEFSuS, PI Newman-Penny. Earlier development used other fields. S44 was prioritized for depth. Of 13 considered images we searched 11 science images and the May 6 template. The field is close to the Galactic center. A sky position alone rarely singles out a unique source.
2. We removed smooth backgrounds, matched stars by a cubic spatial transform, convolved each image to include the other's seeing and solved for a local residual kernel. The blind pass fitted positive and negative sources. It removed recurring static peaks within 0.64″ and tested 11,773 retained positive detections. Three-date parallax trials scanned the equivalent of 22–550 au, allowing 1.02 mag variation and 0.42″ positional tolerance. Overlapping triples yielded 6,007 four-date proposals. Four survived the fit. No solution survived the corresponding 3,534 reversed-parallax trials. We selected ID 0 in accepted1.csv after inspecting the additional signed detections. The other three are retained. Four-date links alone can occur by chance.
3. The separate injection run used 2,750 artificial orbits over a larger area than the usable detector coverage. The linker recovered 1,639 distinct injected IDs. The seeds have mixed distances, magnitudes and sky coverage. They use empirical point spread functions and omit additional source shot noise. These counts cannot be used as a population completeness estimate. Injections never enter the real candidate images.
4. Eight dates, including a single position for the template, fixed the first predictions before checking the extra r observations. See selected.csv, initial-fit.csv, tests.csv and hold44.md. The first 19-night checkpoint used a smaller set of available files. This audit recomputes a uniform statistic on 21 additional r exposures on 11 distinct nights and 11 additional z exposures. The filters can share nights. We use the same sky offset for every exposure in a control track. Each measurement is scaled to the local median absolute deviation times 1.482602. Clip at ±6, average within each UTC night, then sum and divide by the square root of usable nights. Require at least 82% night coverage. Row 0 is the tested path. Other rows use the fixed44.py grid of 2.55″ translations. The alt statistic uses a zero-mean matched kernel. These empirical scores share templates and correlated noise.
5. An intermediate 2025 fit used the data available before the final July test. The 2024 search ranged over 40,393 offsets in a propagated uncertainty grid. Ten nights in July and August gave a maximum of 11.72 at (11.20, 1.76) in the two search coordinates. The strongest maximum in 80 usable translated searches was 8.12. The z test at that location gave 8 positive nights but only 3.26, with 2 of 34 controls as high. A separate February–March 2025 r search scored 7.17, exceeded by 10 of 396 comparison searches. Its fixed z check scored 2.31, exceeded by 16 of 369. The separate S40 test yielded little evidence. Bright residuals and edges cause unavailable or unreliable measurements. The earlier r selection contributes to the model and is not an independent confirmation of the fit.
6. The 38-position solution predicted two 150 s r exposures from a different program, 2024A-537967, PI Nugent, on June 2 and 8. Both contained a source before recentering. Each serves as the other's template in a different part of the sky. These nights scored 8.46 against 6.24 for the strongest absolute control among 1,027. The first position was 0.42″ west of its prediction. Both dates enter the 40-position solution.

## A separate telescope

Webb program 10678, the JWST/NIRCam Legacy Survey of the Galactic Center (PI Rainer Schödel), covered the forecast region in four F212N exposures on detector A4 on 14 September 2026. The initial grid in first-webb-plan.txt uses the 38-point fit. It allowed ±4.2″ east and ±1.25″ north. Exposures 4 and 5 missed the detector. We did not adjust the orbit using any Webb light before this test.

A first attempt that masked large regions around bad pixels had almost no usable area. A normalized difference filter then favored a peak at (−3.84, +0.60)″, dominated by one exposure and strong under reversed motion. That peak was rejected. The F480M images were crowded and yielded no secure support. These negative tests remain in the tables. They motivated a second analysis, so the following test is exploratory.

We fitted the static sky separately at each pixel while testing a moving Gaussian with an approximate trail. A positive peak at (+1.02, +0.99)″ was strongest in the original box. Its standardized response was 11.41. Ten of 46 other boxes with at least 75% usable coverage had stronger peaks. Artifacts beside bright stars often dominate this statistic. We then tested whether light followed the path in the native pixels on every exposure. This avoids requiring all four images to have good pixels after resampling.

The consistency test was chosen after seeing the source. In both directions we checked every local maximum with response at least 3 inside the translated boxes. For each we fitted a Gaussian and plane per exposure. We required at least 27 usable pixels per fit, no coordinate correction touching the 1.6-pixel bound (limit 1.59), minimum fitted amplitude divided by its residual error of 4, minimum flux at least 33% of the maximum and combined coordinate scatter under 0.025″ relative to the predicted motion. Only the candidate passed among 1,083 forward maxima. None of 1,152 reverse maxima passed. The score threshold and checks are diagnostic and cannot provide a formal false alarm probability. This crowded field has correlated residuals. All four images contributed to candidate selection.

We used 12–18 [Gaia DR3](https://www.cosmos.esa.int/web/gaia/dr3) ties per exposure after proper-motion propagation from 2016.0. The field shift toward increasing declination in the pipeline coordinates is about 0.21″. Star selection uses RUWE below 1.5 and robust positional clipping. Stellar parallax and nonlinear motion are neglected. Our short-visit motion is 0.188″ versus 0.211″ predicted. Changing the fitted Gaussian width and aperture shifts that value by up to about 0.01″. The final native position is within 0.021″ of the motion extrapolated from the first three positions. All eight underlying rate integrations have positive flux with fitted amplitude-to-error ratios above 4.3. These integrations reuse the same photons. No precise infrared photometry is claimed.

## Astrometry and limitations

The ground fit keeps positions with both central score at least 3 and matched score at least 2 and without a centroid fit hitting the boundary. The 54 initial r measurements include 16 rejected points in all.csv. Errors combine a 0.065″ floor with a seeing and signal-dependent term. Webb has a working 0.019″ per-axis uncertainty to allow for crowding and the tie scatter. At the epoch MJD 60760 TDB the joint barycentric osculating solution gives a radius of 40.183 au, semimajor axis of 40.251 au, perihelion of 36.745 au and inclination of 17.917°. The 44 positions span 834.039 days. The Sun and eight planetary systems use JPL DE440s, and the telescope vectors use W84 site geometry or JPL Horizons for Webb. Quadrature uses a light-time iteration and the offline propagation uses an 8-day step with Hermite interpolation. The sky forecasts in recovery.csv are provisional W84 directions at 00:00 UTC. They include formal, local, one-standard-error ellipse axes in arcseconds. They are not an observing schedule.

The nominal χ² is 109.7 for 82 degrees of freedom. Several ground residuals are large. The ground-only solution gives 40.265 au in semimajor axis, moving to 40.247 au under stricter selection. Adding 0.08″ per measurement and a 0.06″ common nightly term to all data gives 40.252 au and χ² of 70.35. This broad perturbation also downweights Webb. Orbit errors are model dependent. Do not use the formal errors alone to assess resonance or long-term stability. The survey brightness estimate is r ≈ 22.4 with appreciable scatter. There is no direct diameter measurement.

## Identity and priority

* MPCORB calculation using a December 25 local snapshot, SHA-256 `6010d04690f35fce69027c377f265f7c2fef4946584e888edb3420a827c266fb`. Across 1,604,101 readable elliptical entries the nearest nominal positions on April 25 and June 24, 2025 missed by 323.7″ and 79.8″. These are different objects. The best combined mismatch is 2,907″. The table retains the closest and diagnostic rows. No propagation of the catalog uncertainties was attempted.
* We screened the 38-measurement fit against the MPC Isolated Tracklet File at each parsed epoch. Of 8,926,785 lines, 56,025 were outside the selection and 93,364 failed the format or direction checks. The nearest of 8,777,396 parsed lines was 852″ away. This test uses interpolated geocentric directions.
* The [JPL Small-Body Database](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html) returned 10,464 TNO and Centaur entries. We compared nominal two-body directions at noon on 9,936 valid first dates and 10,464 last dates. The smallest misses were 2,883″ and 17,618″. Partial dates or those outside the propagation interval were skipped. [SkyBoT](https://ssp.imcce.fr/webservices/skybot/) queried from W84 reported 2012 UK38 at 51.7″ on 2024 June 2 and returned HTTP 204 for 2025 July 3. The separate JPL field identification request was inconclusive.
* Literature.csv preserves targeted OpenAlex and Crossref title searches, including irrelevant results. The approaches used here build on survey work including [Exploring the Solar System with the NOIRLab Source Catalog](https://doi.org/10.3847/1538-3881/ac2230). The public checks cannot exclude an unpublished linkage, a poorly determined orbit, a recently submitted object or a simultaneous independent discovery. We claim no priority.

## Rebuilding from telescope data

Run from a working copy of this folder. The additional packages are fitsio, sep, requests, jplephem, pyarrow and Pillow. The rendering requires DejaVu Sans. Optional computations write products locally. Some stages can take hours. Use Python 3 with a C++17 compiler.

```sh
export OPENBLAS_NUM_THREADS=1
for name in image trip engine quads trajectory
do
    g++ -O3 -std=c++17 -fPIC -shared "$name.cpp" -o "$name.so"
done
python3 -B rebuild.py all
python3 -B grid.py
python3 -B spacecheck.py --controls
```

The first script retrieves the exact 104 DECam image sections from the [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) into cache and verifies their digests. Reissue the command to continue interrupted downloads. Science images and templates are registered and subtracted again. For just the art subset use `rebuild.py figures`. The optional offset scan recomputes the early and previous r trials from the same image sections. The fixed time logs include hashes for local work arrays, some of which are regenerated and omitted from the bundle.

The Webb script retrieves the initial byte ranges through the science extensions from [MAST](https://mast.stsci.edu/) using the receipts in webbfiles.csv. It requires several GB of RAM. It uses the original Webb prediction, recomputes the star ties, remeasures the source and rate integrations and generates the blink. The optional controls recompute the moving-PSF and opposite-motion search including translated boxes. The input star list and ADQL query are in gaia44.csv and gaia44.json. The display resamples onto a fixed sky grid, smooths by 0.61 pixel and applies a nonlinear brightness scale. Black patches mark bad or saturated pixels. The orange marks in the animation follow fitted positions. Colors encode brightness in one filter. Only native pixels enter the centroid fits.

## Optional blind search and identity checks

Get the public [DE440s kernel](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) and name it de440s.bsp here. The full discovery search uses over four GB of mosaics. The injection command also runs the unmodified discovery search. The seed generator takes the median pointing of the search plan. Keeping a different subset of epochs when generating seeds will change the synthetic geometry slightly. Always use the archived input tables to compare published counts.

```sh
python3 -B rebuild.py search
python3 -B rebuild.py injections
curl -fL 'https://www.minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz' -o MPCORB.DAT.gz
python3 -B fullscan.py MPCORB.DAT.gz de440s.bsp scan.csv ./trajectory.so comparison.csv
curl -fL 'https://minorplanetcenter.net/iau/ITF/itf.txt.gz' -o itf.gz
curl -fL 'https://ssd-api.jpl.nasa.gov/sbdb_query.api?sb-class=TNO,CEN&fields=pdes,full_name,epoch,q,e,i,om,w,tp,first_obs,last_obs,condition_code,n_obs_used,data_arc&full-prec=true' -o obs-remote.data
python3 -B dated.py
```

The catalog snapshots change. Only the comparison summaries are bundled. The all-orbit approximation propagates nominal elliptic states with four-day steps, gravity and light time. The first and last date tests use two-body orbits. Errors are especially relevant for short arcs and close approaches. Single-coordinate coincidences cannot establish identity. The plans record timestamps from the analysis environment, without external time certification.

## Additional 2026 ground test

We also tried CTIO program 2025B-560332 in fields D01 and D02. The initial forecast was weak. After inspecting some exposures, a common-offset search in May and June suggested a shift of +1.76″ east and +0.50″ north. We therefore treated the 26 already available images as exploratory. A separate prediction from the early Webb peak and 40 ground positions, before refining the Webb centroids, was saved for 30 more images. The input position for each Webb exposure was the nominal forecast plus (1.015, 0.780)″. Twenty-nine of the remaining files were obtained. Some share nights and reference images with the exploratory set.

In these 29 images from 12 nights, 10 nights were positive. Ten of 1,360 shifted tracks reached the central-pixel score of 4.47. The matched-kernel alternative was weak, with 333 tracks reaching 0.95. These mixed results are excluded from the fitted arc. See further.csv and further-controls.csv. Each row uses its referenced exposure in the same table on the same detector. Fetch by md5sum with the NOIRLab URL pattern in archives.csv. Use fixed44.fixed with the row's pra, pde, hdu and ref. The summary is reproduced offline. Archive availability is a selection effect.

## Local astrometric calibration

After fitting the orbit, we checked all 40 ground exposures against Gaia DR3 stars with G magnitudes of 14.5–19.2 and RUWE below 1.4. We propagated catalog proper motion and applied annual parallax with negative parallaxes set to zero. We compared bright isolated point sources within the local detector window, initially within 0.6″ and then within 0.22″, 0.13″ and 0.085″ of the iterated median offset. After clipping, 58–333 stars contributed to each exposure. Columns east and north in ground-ties.csv give median archive positions minus reference positions in arcseconds. The last two columns are the scatter among reference stars.

Subtracting the two offsets from each ground measurement changes the joint distance by less than 0.001 au. The joint χ² falls from 109.70 to 101.93 for 82 degrees of freedom. The semimajor axis becomes 40.255 au. We retain the archive coordinates in the primary result. This is a calibration sensitivity test using the same images. Blending, local distortions and color effects can remain.

To remeasure the offsets run `python3 -B rebuild.py ties` with SEP installed. The command uses the DECam archive cache, executes the six Gaia TAP queries and writes repeated-ties.csv. The offline replay needs only ground-ties.csv.

## Earlier archive search

An exploratory check of 2015–23 DECam difference images did not establish an earlier observation. The nominal path gave a negative score in the first eight usable images. Testing 567 combinations of displacement along and across the local uncertainty axis suggested a shift of −0.7 times the major-axis uncertainty toward lower right ascension. The score was 4.81, with one of 231 fully covered comparison searches at least as high. With that path fixed, ten more images from eight dates gave 2.31, below the specified threshold of 3.0. Nine of 268 fully covered shifted paths scored at least as high. The samples share some dates and background images, the exposures vary in sensitivity, and the displacement approximation ignores changes in the shape of the orbit uncertainty. No position from this search entered the fit.
