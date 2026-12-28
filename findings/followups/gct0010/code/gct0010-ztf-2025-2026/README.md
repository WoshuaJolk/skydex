# ZTF recovers dwarf-planet candidate GCT0010 in 2025

**Wentao Li • 28 December 2026 • Follow-up to [Gioele Cerati’s GCT0010](https://skydex.org/gct0010)**

GCT0010 is a previously reported detached trans-Neptunian object. Its estimated diameter of 440–760 km depends on an assumed reflectivity. Our measurements do not determine its diameter or hydrostatic equilibrium. Cerati reported a 2017–2024 DECam arc and AppleLamps [tested earlier images in DECam and Pan-STARRS](https://skydex.org/gct0010#followup-decam-2014-ps1). Here we ask if a separate camera sees flux at the expected positions in later years. No ZTF point enters the prediction.

## Independent-image test

The Zwicky Transient Facility at Palomar obtained 375 public r-band exposures on separate dates in our selection. After subtracting a reference sky image, the light at the predicted coordinates was positive on 328 dates. The robust score was 27.20, compared with a maximum absolute score of 3.94 for 436 displaced tracks. **The empirical score compares tracks and has no direct conversion to Gaussian significance.** The exposures are much too shallow for reliable individual astrometry of this object.

| ZTF r sample | Positive | Score | Largest absolute control | Controls at least as extreme |
| --- | --- | --- | --- | --- |
| First available 2020–2023 dates | 44/48 | 10.74 | 3.52 | 0/436 |
| Other 2018–2024 dates | 230/261 | 23.50 | 4.20 | 0/436 |
| 2025 | 29/32 | 6.93 | 3.47 | 0/436 |
| 2026 | 25/34 | 5.72 | 7.80 | 35/436 |
| Both later years | 54/66 | 8.93 | 7.16 | 0/436 |

The 2025 exposures span August 18 to December 22. A fit to the aligned 2025 stack gives an offset of 0.39″ from the fixed prediction. The 2025 and 2026 stack together has an offset of 0.33″. These are measurements of stacked light. They do not identify a particular exposure as a last sighting. The two-season test required each year to beat all displaced controls. It failed that requirement in 2026.

## What weakens the 2026 signal?

Some 2026 difference images have extreme negative backgrounds and locally flat regions. In the full 2026 sample, 35 comparison tracks perform at least as well as the prediction. An exploratory check excluding frames with the lower one-percent quantile below −5,000 data units retained 11 dates in 2026. Ten were positive. The center scored 6.30 compared with 3.29 for the strongest comparison. The exclusion rule was chosen after inspecting the failure, so the full-sample result takes precedence.

We then checked the original science images from all 66 later dates. After clipping the background-subtracted pixels at five robust noise units, we applied a difference of Gaussians at the seeing width and three times that width. We used the original predictions, control grid, temporal clipping and coverage rule. In 2025, 28 of 32 positions were positive and the score was 7.89 versus 3.32 for the largest absolute control. In 2026, 32 of 34 were positive with a score of 12.96 versus 3.26. The brightest pixel in the aligned 26″ field was 0.4″ from the prediction in 2025 and on the central grid point in 2026. These tests use the same photons and were designed after the annual failure. They support a recovery in both seasons, with a remaining question about 2026 subtraction artifacts.

![Position and comparison tests in both later years](../../assets/gct0010-ztf-2025-2026/test.webp)

## How we predicted the position

We used the eight 2014–2019 DECam measurements linked as NSC0202 in [Federico M. Giorgi’s catalog](https://doi.org/10.5281/zenodo.25157200), Tables S1 and S5. The catalog identifies the object as GCT0010. The published examples agree with the identification. We propagated the fitted orbit to the 2024 DECam images from NOIRLab program 2019A-0305. Peaks in November and early December suggested a common search offset of about 1.46″ east and 1.00″ north. We then fit all four exposures at that offset and tied the astrometry to Gaia DR3. The November 9 and December 7 chips each had nine usable reference stars, below our ten-star cut. December 9 and 10 had 12 and 16. We used only these last two centroids in addition to the eight NSC positions. Each of the two late observations lies within 0.06″ of a fit omitting that observation. These ground measurements can overlap Cerati's original data.

The fitted orbit uses the DE440s ephemeris, planetary perturbations and a rotating Earth with observer codes W84 and I41. Supplementing the NSC-only fit matters. The median separation between the two predictions across the later 66 ZTF dates is 3.36″. In a secondary pixel-clipped reduction, scores on the two orbits are 8.36 with the 2024 positions and 1.10 without. Shifting the refined prediction by −5.76 or +5.76 hours gives −0.91 or +0.53 in the same reduction. These are sensitivity tests on the same observations.

## Methods and limits

ZTF selection used the deepest eligible exposure per UTC date with nominal detector margins above 72 pixels, no information flags, seeing below 3″ and nominal r depth above 19.7. Additional archive queries tightened these bounds to 2.8″ and 20.16 in 2018–2019 and 2024, and 2.75″ and 20.2 in a 140-day window around mid-October in 2025–2026. These cuts were chosen for archive availability before the later image measurements. The sample is incomplete. The 48 initial images were the first successful downloads in a pilot. The subsequent test used the remaining 261 earlier dates and 66 later dates.

Each 143-pixel cutout is filtered by a Gaussian with the reported seeing. The measurement and all control positions have identical treatment. The grid uses 4.5″ steps up to 45″ per coordinate, excluding the central 6″. At each date we subtract the control median and divide by 1.4826 times the median absolute deviation. We cap scores at ±3.5, sum over dates, divide by the square root of the usable count and require at least 80% coverage for comparisons. Shared sky subtraction, bright-star artifacts, correlated offsets, and reliance on a single orbit model preclude a simple probability interpretation. The bootstrap in summary.csv resamples dates and omits systematic prediction errors.

This is an independent-camera recovery of light along the proposed trajectory. The 2026 association remains provisional. Obtain deeper images on multiple nights before assigning a precise post-2024 position or revising an official orbit. No MPC submission or new-object claim is made.

## Reproduction

Use Python 3.12 with NumPy, pandas, SciPy, requests, Astropy, jplephem, sep, matplotlib and Pillow. The offline command `python replay.py` reads the tabulated control responses. The four grid files follow points.csv in order, in blocks of 94, 94, 94 and 93 rows. The science grid follows science-dates.csv. Each row starts with the predicted track and gives all 436 control responses. The dated pilot, limits and science notes are collected in protocol.txt. The 375 image hashes and URLs are in retrieved.jsonl. The 2025–2026 science reduction is separate. Use a new work directory for source-level tests.

1. Compile the propagation kernel with `g++ -O3 -std=c++17 -fPIC -shared engine.cpp -o engine.so` and download [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) into the same directory. Run `python prepare.py` to restore the orbit input and exposure plan.
2. Run `python get24.py`, `python locate.py` and `python fit24.py` to check the two late positions and rebuild the fit. The Gaia rows and dates are frozen. Query URLs are in gaia.txt. The initial state and covariance of the fit to the eight NSC measurements are in initial.json.
3. Run `python recover.py` to retrieve and verify the selected ZTF image cutouts from IRSA. Public image responses may time out or be revised. The selected dates and original predicted coordinates are in points.csv. The science cutout receipts are in science.jsonl.
4. Run `python ztest.py`, `python controls.py`, `python details.py`, `python qa.py`, `python compare_quality.py`, `python science_check.py` `python plots.py` and `python contrast.py` to repeat the reductions and generate the figures. The columns in the control matrix begin with the target, followed by the ordered offset grid in ztest.py.

The science stacks show the mean of the filtered values after clipping at ±3.5 with a shared stretch. The full nine-year display stacks use clipped, robustly scaled difference pixels, interpolation on a common 0.4″ grid and light display smoothing. Orange marks indicate the forecast center. The stretch is independent in each panel. The ZTF images are credited to the Zwicky Transient Facility and Caltech/IPAC IRSA. Additional data come from DECam and the NOIRLab Astro Data Archive, NSC, ESA Gaia and DPAC, VizieR, the Minor Planet Center and JPL.
