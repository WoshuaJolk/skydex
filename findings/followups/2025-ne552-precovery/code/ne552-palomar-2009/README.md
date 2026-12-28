# 2025 NE552 in three public surveys

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## What is new

[Nikhil Vinay Sharma](https://doi.org/10.5281/zenodo.25099487) proposed five 2016–18 DECam positions for the known trans-Neptunian object [2025 NE552](https://doi.org/10.48377/mpec/2026-t73). The [parent finding](https://skydex.org/2025-ne552-precovery) gives his measurements. I tested the implied orbit with images from three other surveys. The object is faint. Measurements over many nights support an association with light in 2009. The evidence cannot establish its size, shape or a 17-year astrometric arc.

## Verify without downloading images

Use Python 3 with numpy, pandas, scipy, astropy, requests, pillow and matplotlib. From this folder run

    python3 -B review.py

The script works in a temporary copy. It recomputes ranks from the saved measurements, checks the leave-out and mask results, audits the saved centroid trials and renders both figures. Run blink.py and figure.py individually to keep their output. The combined PTF and ZTF maps, bootstrap locations and centroid tables are derived products. To reconstruct these products from image pixels, use the procedures below. CSV precision, package versions and fonts can introduce small differences.

## Orbit and attribution

positions.csv contains 25 rows in UTC MJD and ICRS degrees. Five W84 rows come from Sharma. Thirteen X05 and seven T14 positions come from Rubin and CFHT via the Minor Planet Center. The [MPC observations service](https://data.minorplanetcenter.net/api/get-obs) query used the designation 2025 NE552 and OBS80 format. The [JPL Small-Body Database](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2025%20NE552) and MPC snapshots of 27 December 2026 cover 4 July 2025 to 4 September 2026. The 427-day official arc and Sharma's proposed 10.07 years refer to positions. The 17.19-year interval starts at the first PTF exposure on 25 June 2009. Four frames that day average only +0.61 in the standardized measure. The strongest support comes later, especially in July.

For the following checks add jplephem and a C++17 compiler named c++. Run in this directory.

    python3 trajectory.py
    python3 neighbors.py

The first downloads and checks the [DE440s kernel](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp). A gravity fit with equal 0.10 arcsec weights gives 0.1214 arcsec radial RMS, with a 0.410 arcsec maximum. All 507 archive predictions are checked, using the scheduled time for the one missing warp. No trial image here contributed a position to the orbit. The two forecasts in scores.csv are identical by design.

The second compares PTF, usable PS1, W84 and X05 placements to nominal predictions of 9,805 elliptical orbits with a ≥ 12 au from [MPC Distant](https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt). The snapshot SHA-256 was 20702837d3446829a79cfd934d2e0d540457313fe0d3e2f1d96304d4a35a2d69. Use the original version if available. The nearest other prediction was 1,169 arcsec away across the PS1 and PTF images. The large own-catalog separations reflect extrapolation of the short arc. The screen omits closer asteroids, unknown objects and uncertainty in catalog orbits. Two IMCCE SkyBoT requests for 22 July returned empty responses. Only one of three on 17 September gave usable results, with 2001 EJ21 at 62 arcsec. Empty responses give no exclusion.

As of 27 December I found only Sharma's report and the discovery circular under this designation in the searches of Skydex, GitHub, OpenAlex and DataCite. Checks of arXiv, Crossref and Zenodo identified no earlier 2009 claim. ADS was inconclusive. Incomplete indexing, alternate identifiers and unpublished measurements prevent a priority claim.

## Measurement and controls

protocol.txt records the local plans and later checks. There was no external preregistration. The initial search also tested 2026 DC93. The 2010 and later PS1 comparison there had only 44 qualifying controls before masking. The PTF check failed with 95 of 432 as high and a peak 6.5 arcsec away. ZTF supported the intervening trajectory. The tables in this follow-up concern NE552 only.

Smooth intensities, subtract the local comparison median and divide by 1.4826 times the median absolute deviation. Clip to ±4 before averaging by UTC date and weighting dates equally. A positive response need not be an individual detection. Comparison tracks need at least 90% of the relevant target night count. Shifts are correlated and can have different masks. No rank here is a global false-alarm probability. The figure shows the unmasked averages with at least 90% date coverage. The maps use 0.25 arcsec sampling, with separate brightness scales.

## Reconstruct from public images

Run in a disposable copy after trajectory.py. Scripts can replace tables and retrieve large images. The saved archive lists permit reruns even if the search services change. The fixed lists sample available archives and may miss exposures.

### Palomar Transient Factory

    python3 getptf.py download
    python3 ptfmeasure.py extract
    python3 ptfsky.py fetch
    python3 pairs_ptf.py extract
    python3 stability.py
    python3 julypixels.py
    python3 julyfit.py
    python3 julycentroid.py
    python3 julytest.py
    python3 blink.py --extract

For a fresh [IRSA](https://irsa.ipac.caltech.edu/) footprint query run ptflist.py first. The schedule ptf_target.csv identifies the 74 PTF R exposures. A one-pixel Gaussian and 4 arcsec comparison spacing give 432 controls. ptf_fg.csv records symmetric Legacy DR10 foreground tests. The check on the same patch of sky compares each target against frames on other dates within seven days when the prediction is 10–50 arcsec away. offgrid.csv contains the target and 72 translated placements per comparison in pairs_ptf.csv order. The reference values are averaged within and then across reference dates. In paired_robustness.csv the optional veto rejects a placement above three local scatter units in any usable Legacy band. Each omission removes the date from both roles. Each of 2,000 bootstrap trials resamples 22 nightly maps with replacement. The peak within ±8 arcsec is within 1.5 arcsec in 1,891 trials. These are sensitivity tests on the same images.

The July pair was chosen after inspection. Two R exposures 109 minutes apart give 1.68 arcsec west and 0.23 north, compared with 1.85 west and 0.21 south predicted. A moving fit beats a stationary fit, but 16 of 216 offset positions match the score. One also matches the improvement over a stationary source. The Gaussian model, fitted shifts and shared sky errors limit this comparison. To repeat the Legacy query run julytest.py in a copy without july_legacy.csv. The animation samples the actual PTF frames, aligned with Gaia DR3 field stars, smoothed with a 0.76-pixel Gaussian and displayed with the same color scale in local scatter units. The brackets remain fixed.

### Pan-STARRS1

    mkdir -p warps
    python3 retry.py
    python3 reduction.py
    python3 legacy.py
    python3 skytest.py
    python3 edges.py
    python3 pan.py
    python3 assess.py
    python3 bigwarps.py
    python3 large.py
    python3 gaiafit.py
    python3 centroid.py

To repeat the [STScI PS1](https://ps1images.stsci.edu/) query first create raw/ and run fetch.py and precise.py. jobs.csv specifies the fixed DR2 warp list. Of 96 scheduled images, 34 were masked, 17 failed near edges and one was unavailable. The 44 usable warps use a two-pixel Gaussian and 2.25 arcsec shifts. map0 and map1 split the response grids by filename. [Legacy DR10](https://www.legacysurvey.org/dr10/) vetoes remove persistent light using g, r and z images. Masked 2013–14 data alone give three of 305 comparisons as high. On 17 September 2009 a stationary source fits slightly better during the 13 minutes covered. Omitting the best frame changes the fitted east offset by 0.58 arcsec. Neither candidate.csv nor julycandidate.csv is proposed MPC astrometry. Their uncertainties come from synthetic source trials and omit selection and systematic errors.

### Zwicky Transient Facility

    python3 ztf_get.py
    python3 ztf_measure.py
    python3 ztf.py --fresh
    python3 ztf_maps.py

For a fresh [IRSA ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) selection run ztf_collect.py and ztf_plan.py first. nights.csv lists 337 dates, with 27 masked. The ztf0 to ztf3 tables record the target in t0 and displaced placements in t1 through t432. The 1.1-pixel smoothed r-band difference images share reference noise on some dates. The target ranks first in each chronological half. The 2021 subset alone gives one of 402 tracks as high.
