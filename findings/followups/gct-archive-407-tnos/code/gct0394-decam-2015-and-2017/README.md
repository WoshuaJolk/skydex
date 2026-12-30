# GCT0394 in 2015 and 2017

Two additional candidate nights for [Gioele Cerati’s GCT0394](https://arxiv.org/abs/2611.14330). The source is already reported. The 2015 and 2017 images fall within the longer observation arc proposed in [our 2014 follow-up](https://skydex.org/gct-archive-407-tnos#followup-gct0394-decam-2014-occultation). They test its predictions. They do not lengthen it or change the forecast of the 2027 occultation.

## Reproduction

Run `python3 -B ranks.py` with NumPy and pandas. It recalculates target and control scores, separates the two input orbits, and tests the effect of optimizing the stationary source. For the optional image replay use a clean copy of the directory and install requests, Astropy, SciPy, Matplotlib and Pillow. Run these commands from that copy.

```
python3 analysis.py
python3 test17.py
python3 mobile.py
python3 ranks.py
python3 visible.py
python3 static.py
```

The first command checks the retrieved HDU files against the SHA-256 digests. NOIRLab may return temporary errors. The script skips previously retrieved chips. The final command downloads two Pan-STARRS stacks, about 130 MB. The two data tables contain the exact seven exposures used, archive MD5 identifiers, HDUs, fitted predictions, local stellar offsets, sky coordinates, model covariance projections, PSF width in pixels and photometric zero points. The image replay uses those predictions and calibration parameters as inputs. The code recalculates photometry and the displacement tests from the pixels.

## Orbit and calibration

The later model uses 29 positions from Cerati, May 2019 to July 2025. The joint model adds two candidate nightly means from May 2014. See orbit-inputs.csv, adapted from late.csv of the earlier follow-up. For the two orbits, use the last 29 rows or all 31 rows with the W84 N-body fit from the [earlier supplement](https://github.com/VictorLiwentao/skydex/tree/ceb5552c6f381f1fb07827d2ae474d380f3ac791/findings/followups/gct-archive-407-tnos/code/gct0394-decam-2014-occultation). That fit gives χ² of 69.68 and 72.34 respectively. Neither uses the seven measurements tested here. In data15 and data17, oldra and oldde are the 29-point predictions, pra and pde the 31-point ones. Values are ICRS degrees, UTC exposure midpoint times in MJD, and barycentric W84 observer positions in au. The image WCS minus Gaia DR3 translations de and dn are in arcseconds east and north. We used the tie routine in the earlier supplement with proper motions and parallaxes propagated from 2016.0.

## Samples and possible failures

We first recovered the object again with a blind search in DEFSuS field N52. Once the match was recognized we switched to the two published fits for testing. Preliminary attempts to identify its 2019 images from the blind fit alone admitted unrelated field stars. None of those attempts enters either fit. The present comparison uses DECam exposures from 2013B-0536 and 2017A-0002.

Our prior study could use 24 May 2015 but lacked a usable opposite date. We checked the overlapping detectors again. Two 20 May VR exposures put the predicted point about 59 and 25 pixels from the edge of HDU 32. Other requested chips were unavailable, missed the forecast or fell outside the detector. At the 20 May sky position the 24 May references run off the detector. This rules out the paired subtraction design. Instead we report exploratory direct photometry, keeping the earlier 24 May data out of the tests. The motion expected over 4.6 minutes is too small to distinguish a stationary source reliably.

Of six 150 s Y exposures on 17 May 2017, one fell off the tested detector. We checked the first four before finding coverage for the last exposure on another detector. Only that last exposure was unseen when we chose the moving and static comparisons. The earlier planning notes in lock15.txt distinguish the changes. These are retrospective tests of one candidate selected by prior evidence.

## Calculations

Use a zero-mean 13 by 13 pixel Gaussian filter per chip, divide by 1.4826 times the median absolute deviation in the local sky window, and measure at the Gaia-adjusted WCS coordinates without moving the predicted position to a peak. Repeat for 616 common sky shifts with 2.55″ spacing excluding radii below 4″. Clip each response at ±5 and average within a night requiring at least 75% coverage. Weight the two nights equally regardless of the number of images. Edge losses reduce the paired grid to 366. The broader sensitivity comparison takes all 366 × 616 combinations. It reuses the individual scores many times. Neither count represents independent trials or a calibrated false-alarm probability.

The 2017 prediction moves about 0.94″ over 14.9 minutes. Stationary and reverse controls use the mean predicted sky position and cadence. The fitted comparison in optim17.csv varies each position by up to 0.45″ on a 0.09″ grid. The fixed forward path scores 3.024, compared with 2.720 for the best shifted stationary source and 2.112 for the best reverse path. No control matched the fixed path's advantage over a fitted stationary position. When all paths can be repositioned, 20 of 616 controls equal or exceed the corresponding advantage. We regard these motion tests as suggestive. The individual nights rank only 6 of 366 and 14 of 616 by number of brighter controls. 

Pan-STARRS skycell 0770.025 y and z stacks have no positive central response at the 2017 mean position under the smoothing test in static.py. This comparison uses a different telescope and checks a fixed background source. It is not independent detection of GCT0394. Blends and faint background objects remain possible. We recommend no new astrometry or observing site selection from these measurements.

For an additional offline propagation test install Astropy and SciPy and run `python3 predictions.py`. The two rows of states.csv give the barycentric equatorial state in au and au/day at MJD 60760 TDB, first the 29-position solution and then the 31-position one. The file observer.csv lists W84 locations at reception times, in the same coordinate system. The integrator uses the supplied JPL DE440s samples, evaluates the Sun and eight planetary systems and accounts for light travel time. It verifies both χ² values and all seven predicted directions per orbit against the original pipeline.
