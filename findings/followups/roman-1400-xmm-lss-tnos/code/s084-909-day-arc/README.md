# R1400-S084 and the 909-day observation arc

From a directory outside this code folder, replace CODE with its actual path. The first run creates a local working copy named audit-s084. The sections JSON files collect small, readable CSV tables indexed by relative name. The script writes the tables to their documented locations. All scripts, larger tables and supporting methods are included.

~~~sh
python -m pip install -r CODE/requirements.txt
python CODE/replay.py
cd audit-s084
~~~

This offline replay recomputes DECam amplitudes from the native patches for the primary samples and checks the earlier failed season from its reduced fluxes. It verifies the forecasts and VST score against the per-exposure measurements, compares translated tracks, refits the orbit and replays the WFI photometry from intermediate tables. Refer to [Methods and archive checks](METHODS.md) for source-level commands. Run those from audit-s084. Only the image rebuild reads all pixels.

## Why the 2024 measurements matter

The [original Roman catalog by @lbillings-pixel with Claude](https://skydex.org/roman-1400-xmm-lss-tnos) introduced this candidate. Our work tested whether older images could establish a longer arc. The 17 original positions and two pass-73 F129 detections reported in their checks were fitted. The latter two are inputs, not independent recoveries here.

S084 was a secondary target in a larger search. In 32 available 2025 DECam images on 13 dates, the highest score across 11,255,524 trajectories was 9.865. Repeating the full search at 62 displaced positions gave a maximum of 8.912. These comparisons cannot account for all other targets and changes to the analysis. The 10.00 score in verify.py is a subsequent fit on the same data.

Four centroid fits were all from 16 September. Instead of selecting on centroid strength, we fit 30 suitable 2025 patches with the Roman observations. That model supplied fixed positions for 2024. The 44 DECam exposures gave 42 positive measurements and 20 positive nights out of 21. The score of 11.08 stayed above 10.11 after removing any one date. All 23 fixed variants passed. The independent archive-WCS aperture score was 8.76. Same-sky subtraction gave 8.25 in 37 images on 18 nights. Five later retrieved r-band frames from 2025 gave 6.08, but lack the second band and share the search season. They were excluded from the preferred fit.

VST used the joint 2024–2025 DECam solution. A second forecast with 2025 DECam alone scored 5.91. One VST frame had no suitable PSF stars and another failed the residual test. Fifteen of 17 usable measurements were positive across five nights. The score was 6.43. The aperture method was weaker at 4.72. The VST images do not enter the preferred fit.

The 2023 test failed on all 47 variants. The primary score of 4.97, the same-sky score of 3.35 and the aperture score of 2.67 were below the adopted threshold. Tables in test2023 preserve the challenge. Its measurements are excluded from the fitted arc, preferred photometry and figures.

At MJD 61400 TDB the 74 DECam patches on 33 dates and 19 Roman positions give barycentric distance 51.86 au, semimajor axis 46.23 au, perihelion 35.98 au and inclination 23.83 degrees. Formal and night-deletion scales on semimajor axis are 0.025 and 0.024 au. Alternative background and error models span 46.21–46.30 au. Native i and r magnitudes are approximately 24.03 and 24.66. Other-night subtraction gives 24.33 ± 0.18 and 24.43 ± 0.20. No precise optical color or size is inferred.

The nearest nominal Distant.txt orbit was over 5,000 arcseconds from the Roman measurements. The closest of 697 directly checked MPC positions was about 391 arcseconds from the fitted path. These screens and the named literature checks in literature.csv do not establish priority or exclude unpublished data.

## Roman pixels outside the fit

The fixed 25–26 December forecast is in wfi_data. Three F106 images show a bright source within 0.023 arcsecond. The nearest catalog coordinates were over 0.83 arcsecond away and flagged as extended. Nearby backgrounds complicate source extraction. These results do not show a pipeline defect.

Four F213 exposures form two pairs separated by about five hours and 6.19 arcseconds. Individual fixed-aperture scores were 4.58, 4.45, 3.40 and 5.28. One translated track exceeded the unreferenced mean in the matched comparison set. Subtracting both opposite-epoch images at each location gave 7.19 versus 2.96 in 216 matched translations. The two halves scored 4.97 and 4.96 with shared references.

We convert count rates with conversion_megajanskys and the local GWCS solid angle. We require finite data and positive errors, veto bit 0 of either DQ plane and use a 2.4-pixel aperture with sky from 5–8 pixels. Nonextended calibration stars have flux S/N at least 20, neighbor distance at least 0.88 arcsecond, unflagged PSF fits and goodness of fit below 2. The F213 correction of 1.57 uses 32 calibrators. The largest of field, formal and repeatability uncertainties is combined with empirical aperture and header calibration terms.

The F213 estimate is 468 ± 71 nJy. Relative to the Sun and normalized to F129, this gives 0.88 ± 0.15. The passbands are nonsimultaneous. F146 changed substantially between visits, but only one complete core survived in the first visit. No rotation period or composition follows. The solar spectra and SVO curves are identified in wfi_data/solar.csv.

## Further checks

After the image commands in METHODS.md, use the same cache. The full search requires a C++ compiler and is the longest step. The WFI commands rebuild 26 on-target crops and 20 other-visit references, then optionally recalibrate using public MAST catalogs and external response curves.

~~~sh
python search.py cache full
python flux.py cache
python stress.py cache
python wfi_source.py cache all
python wfi_measure.py cache
python wfi_calibrate.py cache
python wfi_measure.py cache newcal
~~~
