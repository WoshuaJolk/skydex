# What we can defend

HSC 73317313 is at 11.95491828°, −25.23591332° in NGC 253. We use a distance of 3.5 Mpc. Flux densities are in microjanskys (µJy). We treat the optical fade as real. The division of the blended infrared emission among individual stars is a much harder measurement.

## Three experiments that should stay separate

1. **Spitzer from 2006 to 2015–16.** The early minus late centroid is close to the Hubble source. An assignment of about 213 and 147 µJy to the fading source at 3.6 and 4.5 µm gives the original 92% and 82% estimates. Blending can change these fractions. In a separate fit at many known positions, March 2016 minus March 2015 gives −5.27 and −6.89 at the Hubble position, but +6.74 and +5.55 near source 66. The pair changed in opposite directions in this fit. Nearby fitted fluxes are correlated.
2. **Ground-based Ks in June 2010.** We measure about 22 µJy above 2019 with ∼10 µJy local scatter. These images have better angular resolution than WISE. Even here, a source only 0.21 arcseconds away can explain the change. Simulated changes on that neighbor can be mistaken for changes on the target. A 10% contribution by the Hubble star cannot be established. The ordinary last-light estimate assumes a quiet shutdown by October 2009, pre-shutdown luminosity up to 200,000 Suns and the tested equilibrium grains. A missed flash, slowly cooling ejecta and other stars change the question.
3. **WISE, 2010 versus later years.** The short bands are 3.4 and 4.6 µm. These sample other wavelengths, dates and a much broader area. The June 2010 WISE visit followed the June 4 ground-based Ks exposures by about 17 days. The strongest long-term WISE decline is northwest, while the earlier Spitzer decline is close to the Hubble position. These statements can both hold. The data do not require the infrared source to have moved.

## Two checks that changed our interpretation

![How allowing another star to change affects the WISE estimate at the target](../../assets/ngc-253-hsc-73317313-fade/f33.webp)

We found extra stars blended with a bright reference star 59 arcseconds to the north. We calibrated the images using field standards, [mission point response profiles](https://irsa.ipac.caltech.edu/data/WISE/docs/release/All-Sky/expsup/sec4_4c.html) and the original masks. We measured the June 2010 excess against later exposures in the same scan direction. Numbers below give the central estimate and nearby scatter. Negative changes are allowed.

| What may vary | 3.4 µm at the Hubble position | 4.6 µm at the Hubble position |
|---|---:|---:|
| Only the target | +39 ± 17 | +56 ± 30 |
| Target and source 66 | −12 ± 27 | +19 ± 43 |

We then built a single sky from the 611 later exposures and projected it onto the detectors. We searched 234 trial positions within six arcseconds, including known sources. In the reduction that estimates the noise after removing the background gradient, we retained 552 of the 664 input frames at the target. For the 2010 versus December 2018 to June 2024 contrast the best grid point is 2.25 arcseconds west and 0.75 north. One of 168 nearby positions gives a stronger peak anywhere in the search disk. Nine reductions give 0–5 such comparisons. These reductions share the same pixels, the comparisons overlap and we chose the windows after exploring the data. These counts are useful diagnostics. They cannot be interpreted as false-alarm probabilities.

We tested the more ambitious idea that different objects faded in successive intervals. Using four visits spanning the 2015–16 Spitzer campaign, 15 of 168 injected single-location cases showed at least as much improvement when we allowed the position to change within four arcseconds. Using only the two WISE visits inside the campaign, 97 of 168 did. We have no secure detection of a switch.

Letting every position vary freely creates unphysical solutions. For example, one December 2010 fit with the luminous model at full strength would require a physically impossible negative brightness of about −81 µJy at a southeastern position in the 3.4 µm band. Its mid-decade Spitzer estimate is only about 1 µJy. We rejected that solution. Requiring positive light favors a smaller contribution from the target in a restricted field, but allowing more western neighbors to vary weakens the constraint. We cannot transfer a precise fraction to the June Ks images.

## What the longer wavelengths add

We projected four later Webb images onto 14 WISE frames at 12 µm and 14 at 22 µm in June 2010. We estimated the relative colors of the surrounding galaxy away from the test position. The 12 µm excess is about 92 µJy against 181 µJy of local scatter. Adding back the estimated Webb contribution gives roughly 118 µJy. Its one-sided comparison value at the 95th percentile is about 605 µJy. At 22 µm the analogous upper value is about 4,160 µJy. All depend on the model for extended emission.

For a blackbody radiating 100,000 solar luminosities at 310 K we expect 701 µJy in the 12 µm band. We integrated the [WISE spectral response](https://irsa.ipac.caltech.edu/data/WISE/docs/release/All-Sky/expsup/sec4_4h.html) and checked the published color corrections. A 17% change in calibration for a red source or a different model of the local background can remove this discrepancy. We do not use it to exclude a surviving star.

## Physical tests

The fully enclosing shell at 105 AU and 110,500 solar luminosities predicts 449 µJy versus Webb’s 31.75 at 7.7 µm. This is a failure of that example. A small optically thick cloud can intercept much less of the luminosity while occulting almost all of the stellar disk. We found no robust optical return.

The three forecasts in the article use a buried accretor with a long gas confinement time, a contracting survivor with 1.15 solar masses of ejecta, and a luminous pulsating survivor with an obscuring cloud. They were chosen to illustrate sensitivity. They use different physical assumptions and have different residuals. The factor of nineteen compares examples in one band. The mechanisms can overlap. A weaker survivor can mimic an accretor. A new 3–5 µm image should measure the target and northwest sources independently. A repeated 7.7 µm measurement would test the subsequent cooling with the same filter.

For NGC 3621 the measured late Spitzer quantity is 4.5 µm flux density minus 0.65 times the 3.6 µm flux density. It is +3.39 µJy with 0.51 local scatter. A [carefully arranged echo](https://github.com/macrogrants/skydex/blob/main/findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo.md) that fits Hubble and Webb gives about −0.145 instead. The echo can work better if a hidden transient supplied extra energy. A separate surviving companion heating dust plus a variable neighbor can also reproduce the three measurements. Those stars have not been identified.

## Was 2006 typical?

Six Wide Field Imager exposures from July 23 and 30, 1999 give a red excess of 1.47 µJy with local scatter 0.58, using a later DECam reference. The four deeper frames alone give 1.27 with scatter 0.60. In one fit, extending the 2002 bright state back to 1999 gives 5.95. The 2MASS observations of July 22 offer an independent check. Compared with a later VISTA scene, the changes in J, H and K are 31, 62 and 44. A weighted sum, 0.35336 J + 0.47289 H + K, is 84 against 265.5 in the same example. None of 879 overlapping control positions shows a negative fluctuation large enough to hide the difference. Extreme calibration, extinction and reference changes weaken this comparison. It cannot establish that the star itself brightened.

The WFI row is all99, iz, 2.4 and corr. The high-state example is plateau, p35/002 in the history table. The 2MASS position is dx = dy = 0. Empty entries mean no usable measurement. The detailed [2003 and 2006 timing evidence](reflection.md) includes the alternate position that fits the 2003 exposures about as well.

## Independent checks for a return or an explosion

- **Hubble.** Four pixels near the target in ie3w05vf carry the cosmic ray flag. In the 2020 F606W fit, expanding that mask by one pixel changes the result from 0.053 ± 0.016 to 0.004 ± 0.020 µJy. Omitting the exposure gives 0.005 ± 0.020. In the mask table compare base, both, with pipe, padded and exclusive. The quoted errors here come from the fit.
- **A moving reflection.** A flash could illuminate an expanding arc of dust. We looked for motion from 2020 to 2025 in Hubble F814W and a corresponding earlier signal in F606W. We tested four flash dates from October 2006 to March 2009. In the joint search, 279 of 307 controls reached at least the observed statistic. The absence of an arc tells us little without knowing where the dust lies.
- **Radio.** A peak in a broad Australian survey image was worth checking. A sharper [MeerKAT observation](https://doi.org/10.48479/dnt7-6q05) on February 21, 2021, about six to eight weeks later, gives a point-source excess of 15 µJy with scatter of 67 against 394 comparable positions. A steady point source producing the full earlier apparent excess looks unlikely. Extended emission and differences in how the maps were made matter. In the radio table use mk, radius 1.8, regularization 0.1, degree and width 1, disk. These are fitted statistics. The [original map](https://archive-gw-1.kat.ac.za/public/repository/10.48479/dnt7-6q05/decompressed/NGC_0253.FITS) is credited to [Condon et al.](https://arxiv.org/abs/2108.07891) and SARAO. The [23 ATCA files, Swift and Chandra results](reflection.md) cover other dates and frequencies.

## How to interpret the forecasts

The [first two calculations](reflection.md) and the three in the [current article](whose-light.md) explore different models. For example, the earlier contracting star gave 1.65 µJy at 3.6 µm in late 2027. The more recent version includes radiation stored in expanding gas before silicate dust grows and gives 4.85. It assumes a particular ejection and leaves the preceding binary interaction unexplained. The buried black hole example depends on how gas stays confined and how much dust forms in the inner flow. The bright survivor depends on the cloud geometry and the phase of the star’s pulsation. The observations at 7.7 and 21 µm in 2023 and at 10 and 11.3 µm in 2026 used different filters. They do not provide a direct measurement of fading in any one of those filters.

[Williams & Bonanos](https://arxiv.org/abs/1601.06970) and [Maravelias et al.](https://doi.org/10.1051/0004-6361/202554866) give relevant prior catalog work. NGC_253-275 and SSTSL2 J004749.17−251409.0 are close to the Hubble position. The separate Skydex object [Gaia23apy](https://skydex.org/gaia23apy-ngc253-brightening) lies about 54 arcseconds away.

## Scope

These are preliminary archival results. The original survey selects variable sites. It cannot measure the rate of direct collapse from its recovery fraction. The additional observing dates and the infrared source assignment remain the most important uncertainties. No new external observations were commissioned.


## Reproduction from the saved measurements

Run [check_update.py](check_update.py) with Python 3 to verify the new numbers and [reflection.py](reflection.py) for the earlier observations. These checks use reduced tables. They do not reprocess the detector images or solve the dust models. In the paired table, NW means the fitted target after allowing the northwest position to vary. Subtract med from F. Source 0 is the Hubble site. The 2010 and 2015–16 contrasts are distinct. In the position file, turn counts comparison locations with as high a peak inside the search radius. In the switch file, ref counts simulated changes at a common site giving at least as much advantage to a free pair. The forecast uses p38/000 and the rows at 2027.842 in the other two models.

- [Locations from nine reductions](neighborhood-positions.csv)
- [Common-position simulations](neighborhood-switch.csv)
- [Frames used at the target in the corrected reduction](neighborhood-weights.csv)
- [WISE short-band images](neighborhood-frames.csv)
- [WISE differential contributions](neighborhood-paired.csv)
- [Per-frame astrometry and photometry](neighborhood-calibration.csv)
- [WISE 12 micron exposures](neighborhood-w3.csv)
- [WISE 22 micron exposures](neighborhood-w4.csv)
- [12 micron analysis](neighborhood-long3.csv)
- [22 micron analysis](neighborhood-long4.csv)
- [Position search at each time interval](neighborhood-peaks.csv)
- [Tests against known positions](neighborhood-injections.csv)
- [Image shift and focus tests](neighborhood-pointing.csv)
- [March 2016 minus March 2015 Spitzer changes](neighborhood-march.csv)
- [Brightness near each source](neighborhood-baseline.csv)
- [Positions relative to the star](neighborhood-location.csv)
- [July 1999 red image estimates](neighborhood-wfi.csv)
- [Luminous survivor predictions](neighborhood-cloud.csv)
- [Contracting remnant predictions](neighborhood-merger.csv)
- [Buried source predictions](neighborhood-remnant.csv)
- [Pre-fade brightness tests](neighborhood-history.csv)
- [Hubble cosmic ray and exposure checks](neighborhood-mask.csv)
- [Rolling search for a reflected flash](neighborhood-arc.csv)
- [Point-source radio fits and comparison fields](neighborhood-radio.csv)
- [2MASS measurements and local controls](neighborhood-mass.csv)
