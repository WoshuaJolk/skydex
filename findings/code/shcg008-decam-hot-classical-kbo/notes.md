# SHCG008: detailed checks

## Search
- 13.8 million catalogued DECam detections (NOIRLab Source Catalog DR2) in 937 one-degree tiles at RA 135° to 250°, Dec −64° to −20°, 2.3 million after cleaning.
- 22 links of five or more nights. 15 are known objects, six are false, and one held this object on three nights with two stray nights.
- Ten scrambled skies gave 55 false links of five nights (5.5 per search) and none of six or more. By our own rule a lead needed six nights, so this one was followed up on images, not claimed from the catalogue.
- The simulated-body test of the search missed one of its limits: 2.3% of its links held a stray detection, against 2% allowed.

## 2014 images
- 14 of 15 VR exposures of 28 April, 29 April and 2 May 2014 show the object. The archive's file of the 15th (c4d_140429_051956) is damaged.
- Each night's place was predicted from the other two nights. The places are empty on the other nights. None of 2,000 shifted tracks shows a source in more than 5 of the 14 images.
- The check failed as first coded: it skipped pixels flagged by the archive as transient, which marks moving objects, and used the header's brightness scale, 0.70 mag off the catalogue's. It recognised 1% of 206 other one-night sources in these images, and 86% after both corrections. The corrections were made after the pixels were seen.
- One limit is still not met: on a single night 0.4% to 2.4% of shifted places pass, against 0.1% written down, because fixed stars lie there.

## Pan-STARRS1, 2014
- 18 exposures of three nights, one joint search: score 12.4 where 14.2 was needed. Not found by the rule. The search finds only 38% of artificial objects this faint, so it excludes nothing.
- Its best orbit led to two catalogued DECam detections of 19 May 2015. The chance of such a lead by accident is about 2%.

## May 2015 images
- The orbit had been fitted to two detections of 19 May. The test night was 20 May: a source at the predicted place in all five exposures added together, 98% of artificial objects found, 1 of 1,500 random places as good. On 19 May: 97% and 0 of 1,500. 21 May was cloudy and shows nothing either way.
- This season does not count as a test in our standard, because part of it was used for the orbit.

## April 2017 images
- The rule was written before the download, and the orbit used nothing of 2017. The place was known to 51″ (1σ) along a strip and 0.35″ across it.
- 621 orbits along the strip, five images, one brightness for all. The scoring was corrected on shifted tracks and artificial objects, then frozen before the object's strip was opened. Controls with fresh draws: 264 of 300 artificial objects found, 1 of 1,500 shifted searches passes, none scores as high as the object.
- One of the five images does not cover the place. The other four show the object. The places of both nights are empty on the other night.

## 2018 to 2025 images
- 20 public exposures of 12 nights lie on the path of the orbit of 2014 to 2017. The rule was written before the download. The object itself was searched before the comparison with 1,500 shifted places and 300 artificial objects per season, with the same frozen code.
- **2018:** score 12.2 where 4.2 was needed, no shifted search as strong. In the third exposure a star covers the place.
- **2021:** score 4.8 where 7.8 was needed; 63 of 1,500 shifted searches were as strong. **2024:** 14.1 where 19.6 was needed; 45 of 1,500. The magnitudes of these images are on Gaia's G scale, not on that of their filter, so the expected brightness was about 0.5 mag too high. The searches were not repeated.
- The orbit of 2014 to 2018 then predicted the object to 0.5″ in 2021, 0.9″ in 2023 and 1.2″ in 2024 (1σ). The nearest source lies within about 0.4″ in all seven clean exposures. The places of 2021 and 2024 read below S/N 2.2 in the images of the other nights.
- **2025:** score 33.4 where 27.7 was needed, but the images show a galaxy in July and the glare of a bright star in September. The seven places do not fit one orbit. Rejected.
- **2020:** one exposure, too shallow (S/N 2.7). On 27 January 2024 a bright star covers the place.

## Positions
- Each exposure was tied to Gaia DR3 stars, moved to the date with their proper motions, by a plane fitted within 400″ of the object (94 to 254 stars). Stars left out in turn come back to 0.01″ per axis.
- Object and stars were measured the same way, with a Gaussian of the image's own width.
- The orbit has the Sun and the four giant planets. Formal errors do not include the calibration, which is shared within a night.
- c4d_150520_231408 is too faint to use alone and is left out of the fit. It lies 0.4″ from the orbit.

## Brightness
- VR is on Gaia's G scale. g, r and z of 2017 are on the NOIRLab Source Catalog DR2 scale, those of 2018 on the images' own Pan-STARRS1 scale. The images of 2021 to 2024 are tied to these through Gaia stars and their colours.
- H_V comes from g and r of 7 April 2017, taken two minutes apart (g − r = 0.75 ± 0.19), with the H-G phase law and G = 0.15. The VR brightness of 2014 agrees. In r the object was 0.5 mag fainter in July 2023 than in April 2017, which may be its rotation.

## Dynamical class
Each test orbit was integrated for 10 Myr with the Sun and the four giant planets (symplectic Wisdom-Holman map, 120-day step, elements saved every
1,000 years, planet positions from JPL Horizons). The inner planets are added to the Sun, in mass and in motion. Pluto was run as a control and stays in
the 3:2 resonance with an amplitude of 82°. An object counts as resonant in a 500,000-year window if the resonance angle leaves a gap of at least 30° and
never goes round the circle. Classes follow Gladman et al. (2008): scattering if a changes by more than 1.5 au in 10 Myr, detached if e is above 0.24,
classical otherwise. "Hot" means i above 5°, a common convention. dynamics.csv has one row per test orbit: the fit, and 40 orbits drawn from its full covariance.

- a lies within 0.03 au of the 10:7 resonance. Its angle was tested separately and does not librate in any window of any test orbit.
- a changes by at most 0.2 au in 10 Myr.

## Known objects
All comparisons were made on local copies: MPCORB (26 December 2026), the unlinked file and SkyDex (both 27 December 2026) and the Giorgi et al. catalogue. As a control, our own EAST0001 went through the same SkyDex step, and all 19 of its positions were found. SkyBoT, asked for the place of 31 January 2024, lists no trans-Neptunian object; the nearest known asteroid is 505352 (2013 CO36), 4.6′ away. SIMBAD and Gaia did not answer the SkyDex checker.
