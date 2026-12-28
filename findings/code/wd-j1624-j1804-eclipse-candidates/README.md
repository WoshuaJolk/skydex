# How to check the two eclipse candidates

The two rows in `catalog.csv` are the candidates we are reporting. `search_sample.csv` records all eight original selections, including five previously reported periods and J1834, which we study separately. Keeping the original sample preserves the denominators of the control experiments. None of the reported fractions gives the probability that either candidate is false.

## What the figure shows

Run `python3 plot.py eclipses.webp` with Matplotlib and Pillow to recreate the main figure. On the left, TESS points average the change in electron rate within one-minute bins around the fitted eclipse time, using the input windows before rejection. Bars show the ordinary standard error within each bin. Each exposure lasted about 200 seconds. The bins combine many cycles and do not resolve a dip lasting 100 seconds. The panels use different vertical scales.

On the right, each point is a Gaia detector reading with its measurement error. J1624 faded during the 9 March 2016 visit. For J1804 the blue diamonds show 3 April 2018 and the orange circles show 18 October 2019. Times refer to the fitted centers. The 2019 visit on 25 August was too noisy for the fit.

## Start with the measured light

From this directory, run the commands below in a Python 3.12 environment. The first command uses the tables only. The second recomputes the seven model fits, the grouped resampling errors and the timing errors from 35,141 retained measurements plus the rejected points in the fitting windows. Both check the reported precision.

~~~sh
python3 reproduce.py
python3 reproduce.py --refit
~~~

The offline checks need NumPy, pandas and SciPy. The full workflow also uses PyArrow, Astropy, Numba and Matplotlib. Tested with NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, PyArrow 27.0.0, Astropy 8.0.3, Numba 0.68.1 and Matplotlib 3.11.2. Keep identifiers as text or signed 64-bit integers. An ordinary spreadsheet can silently change them.

- `catalog.csv` retains the archived Gaia DR4 values. Coordinates are ICRS degrees at Julian epoch 2017.5, parallax is in milliarcseconds and proper motions are in milliarcseconds per year. G, BP, RP and BP−RP are magnitudes. The last digits reflect the source files. Measurement errors still apply. The fit columns have separate, rounded precision. The retained search record gives all eight positions and their roles.
- `gaia_visits.csv` contains visit summaries, including the noisy J1804 visit. For the seven systems together, nine of 577 median detector fluxes were below 0.85 of normal. All nine fall within 3.2 minutes of a fitted center. This is a retrospective description of data used in the fit. A visit can be on an eclipse edge outside the half-depth width.
- `decam.csv` preserves the NOIRLab Source Catalog DR2 measurements for J1424 (174600_28475). Select by objectid in `nsc_dr2.meas`. Use the exposure and detector to identify images. The two J1424 exposures on 18 July 2019 show a recovery that the constant-period model fits poorly. Shifting the prediction by about 12 seconds improves only the first point.

## Archival images for supplementary Figure 3

The two images in each row compare a reference exposure on the left with an exposure during a predicted eclipse on the right. The blue circles mark the targets. Each panel spans 12 arcseconds and has its own background normalization. Compare the nearby stars and the target positions visually. Use the archive photometry for brightness ratios. Figure 3 uses WebP compression at the original dimensions. The measurements come from the archived science images.

| Target and band | Reference image | Predicted eclipse | What the other exposures show |
|:--|:--|:--|:--|
| J1624, VISTA Z | 30 April 2015 | 2 May 2015, about 4% of the reference flux | Three VISTA Y images on 1 July 2011 also give no clear detection. The four faint exposures sample two eclipses. |
| J1353, VST H-alpha | 23 May 2018 | 16 February 2015, consistent with zero flux | A second 120-second exposure started 5.48 minutes after the first and recorded 79% of the 2018 reference flux. |

The recovery exposure for J1353 and the 2011 exposures for J1624 are in `archive_images.csv` alongside the four displayed images. We fitted both systems using Gaia and TESS. The ESO measurements were outside those fits. We looked for these images after finding the periods, so this is a retrospective check. For J1424 the two 2019 DECam measurements described above disagree with the predicted recovery.

Use the `dp_id` values to identify [ESO archive](https://archive.eso.org/) products. The four panel labels refer to the displayed frames. Start and end times are UTC MJD and the signed offsets in minutes refer to the nearest fitted mid-eclipse after barycentric correction. The listed intervals can include gaps between integrations. The reference suffix identifies the final three digits of the reference product in each band.

For the aperture check, propagate the Gaia positions with proper motion to each image. Estimate local sky in a 1.15–1.8 arcsecond annulus. The three flux columns use aperture radii of 0.5, 0.7 and 0.9 arcseconds, scaled to an 18th-magnitude reference using the median zero point of field stars. For the narrow filter use Gaia DR3 stars with 14 ≤ G ≤ 17.5 within 2.2 arcminutes, and for VISTA use VVV DR2 (VizieR II/348/vvv2) aperture-3 stars within 2.4 arcminutes at magnitudes 13–17 and errors below 0.06 mag in the band. Only like-filter ratios are compared. The 0.7 arcsecond results are quoted here. Negative sky-subtracted estimates near eclipse are consistent with a weak signal or a local background error. A bright neighbor 2.1 arcseconds from J1624 makes its flux particularly sensitive to subtraction.

The ten usable observations include a further J1624 Z measurement in 2011, product ending in `.893`. It gave 85% of the 2015 Z reference (`.922`) over an interval 3.33 to 9.56 minutes after the predicted center, with 80 seconds of integration spread across the interval. The earlier faint exposures were in Y. The change of filter and gaps between integrations prevent precise timing of the recovery. For J1353 we excluded a separate frame ending in `.358` because the target lay only seven pixels from the edge. We required at least 14 pixels. The two usable exposures ending in `.351` and `.350` constrain the change between integrations, without pinning down the instant of recovery.

## How often the searches triggered

We knew the candidates before designing these retrospective controls. `plan.md` records the rules set before resampling. Round zero in each file uses the actual observations. The seed is 20261224. The paired check and the comparison of overlapping Gaia batches were added during review. They are exploratory.

| Rule | Real stars flagged | Scrambled trials flagged | Mean per scrambled survey | Range per survey |
|:--|--:|--:|--:|--:|
| Gaia first pass with historical overlaps | 443 / 193,651 | 177,360 / 193,457,349 | 177.54 | 140–224 |
| Gaia with one set of masks per star | 439 / 193,651 | 172,333 / 193,457,349 | 172.51 | 138–211 |
| Blind TESS period search | 21 / 59 | 609 / 5,841 | 6.15 | 3–10 |
| Both automatic rules on the same 59 targets | 17 / 59 | 40 / 5,841 | 0.40 | 0–2 |

For the final row we intersected the Gaia and TESS triggers by source ID and round for the first 99 resamples. Any qualifying TESS period counts. The 0.685% rate applies to this two-rule screen in the already selected cohort. The search included known variables and targets later rejected. It can find real variability at an unrelated period. Four stars account for 354 of the 609 TESS control triggers, so the individual trials have very different risks.

The original second pass revisited deep dips with inconclusive colors. J1624 and J1353 entered through this route. The original team also rejected shared dips using other stars, examined individual detectors, compared ATLAS periods and chose follow-up data by hand. We cannot recreate those decisions with a single automatic threshold. The 59 targets are fixed in the experiment. Do not extrapolate the rates to all Gaia stars, multiply them, or use them to estimate the fraction of the seven that are false. A truly periodic neighbor can pass every timing check.

### Gaia selection

The ADQL in `gaia_fetch.py` implements the white dwarf color and absolute magnitude cuts after Gentile Fusillo et al. (2019). Export the integer IDs as `parent.csv` from [Gaia@AIP](https://gaia.aip.de/). The first step checks the complete ordered ID list against the archived list. The optional second command requests a large [epoch photometry delivery](https://gaia.aip.de/files/cms/services/data-delivery-service/) in chunks of at most 1,000 sources. Use a new results directory for fresh data.

~~~sh
python3 gaia_fetch.py parent.csv gaia
python3 gaia_fetch.py parent.csv gaia --fetch
python3 gaia_screen.py gaia gaia-results
~~~

`groups.txt` has one letter per sorted Gaia ID, ignoring line breaks. The g and s lists are the bright sample and original shortlist. X means both, and a through f are the remaining magnitude groups. The pilot searches covered bright chunk 2, bright chunks 1–5 and shortlist chunks 1–2, counting from 1. They estimated bad time intervals separately. Counting the union of accepted visits once per source and transit reproduces all 443 archived source IDs exactly. With one mask per star we give the bright sample precedence and omit the pilot runs.

Require positive finite G flux, at least five detector measurements and at least eight retained visits. Normalize each band by its median. Mask quarter-days with excess low measurements among quiet stars. Require a G decrease over 4% and over five times the combined scatter and error, support in BP or RP, and no contradiction in either band. The script implements the exact thresholds. In 999 controls we shifted BP and RP together by a random nonzero number of visits per star, carrying their errors and missing values while fixing G and its times. In overlapping batches the same random fraction sets the shift for each version of a star. This tests accidental color support. It breaks simultaneous instrumental effects along with real color agreement.

The historical comparison list in `benchmark.csv` contains the 88 overlapping systems from the ZTF eclipsing white dwarf compilation of van Roestel, accessed 23 December 2026. The first pass flagged 33 systems and the second added five, giving 38 of 88 (43.2%). This counts stars flagged by the search, regardless of whether it recovered their known periods. It describes this comparison sample only. The second-pass labels are historical. Use `gaia_union.csv` for first-pass counts, with omitted stars having no qualifying G dip.

### The two TESS tests ask different questions

Use fresh cache directories. These commands download several gigabytes of 11 by 11 SPOC images from [MAST TESScut](https://mast.stsci.edu/tesscut/). The blind search can use several CPU cores. The final argument below is the worker count.

~~~sh
python3 blind.py blind_manifest.csv blind-cache blind-results 4
python3 check_tess.py tess_checks.csv cutouts > repeated.csv
python3 extra_test.py cutouts > repeated-extra.csv
python3 aliases.py cutouts
~~~

1. **Can a blind search find a period?** Of 198 archived cutouts for 67 targets, 182 sectors from 59 targets had usable 200-second data and at least two eligible sectors per target. Negative frame codes mean wrong cadence or product (−1) or position outside science pixels (−2). The code ignores the saved frame counts. It requires 2,000 samples after cuts and uses a tapered aperture with slow drift removed. For every star and each of 99 controls it searches 1–24 hours with a harmonic sum and 2- and 5-minute box filters. It retains 25 peaks per width and sector, requires two sectors with scores of at least 4 within 0.15% in period, and requires a combined score of at least 8 in quadrature. These scores rank peaks. They are not Gaussian significances. Each control rotates detrended flux independently inside each one-day block, keeping the times, gaps and much of the short-term correlation. Day boundaries can distort signals and residual periodic structure may remain. No candidate ephemeris enters this search.
2. **Does the proposed timing recur?** The 23 original and 18 additional target–sector pairs use the archived aperture centers, tagged `cutout`, and the original fit parameters. The coordinates in this file preserve the extraction settings. The precise stellar positions are in `search_sample.csv`. Sector 38 placed J1353 and J1424 outside the imaging columns. The fixed test models finite exposure length and two smooth orbital harmonics. Uncertainty in the measured deficit clusters residuals by day. The seven combined original scores all exceed 5 at the predicted phase and none does half a cycle later. Sector 105 for J2013 gives 3.85 ± 0.27 electrons per second lost. The original sectors helped select the predictions.
3. For the additional data only, draw an independent phase on a 1,024-point grid for each day, 9,999 times. Project the exposure-averaged box off a constant and two harmonics, divide its signed correlation with the deficit by template norm and sector scatter, then combine sectors with equal weights. The one-sided tail fraction is (1 + exceedances) / 10,000. Apply Holm’s correction across the seven targets. This controls the seven comparisons under this phase model. It does not account for the historical period search or selection of follow-up targets. Additional means outside the final fit. Some images may have been inspected previously.

| Target | Supported Gaia visits | Best blind period (d) | Score | Proposed period recovered | Controls passing at any period / 99 | Additional sectors | Adjusted p |
|:--|--:|--:|--:|:--|--:|--:|--:|
| J2013 | 1 | 0.139886 | 32.99 | Yes | 4 | 2 | 0.0007 |
| J1804 | 1 | 0.839350 | 14.87 | No | 25 | 2 | 0.285 |
| J1624 | 0 | 0.136823 | 17.33 | Yes | 2 | 2 | 0.0375 |
| J1424 | 1 | 0.063879 | 20.62 | Yes | 3 | 1 | 0.285 |
| J0947 | 1 | 0.044081 | 6.88 | No | 9 | 6 | 0.0007 |
| J1353 | 0 | 0.147722 | 40.56 | Yes | 19 | 1 | 0.0065 |
| J1121 | 1 | 0.081325 | 15.48 | Yes | 0 | 4 | 0.0152 |
| J1834 | 2 | 0.083369 | 8.06 | No proposed period | 31 | — | — |

The highest J0947 peak fell below threshold. Its six additional sectors all show deficits. J1804 is the only original target whose proposed period was missed by both the blind and daily tests. Two Gaia recoveries independently constrain the cycle count, although the TESS data used to compare those counts also contributed to the fit. Interpolating the 72% level and testing 12,962 possible cycle counts with five small offsets gives the best match at 6,836 cycles (118.7127 minutes) and the next at twice that period. This is targeted support, with no new false-alarm calibration. The short eclipse is unresolved within a 200-second TESS exposure. J1834 barely passed the blind threshold at about two hours. A peak in this screen does not establish a common phase for the seven faint Gaia visits. We assign it no period.

### Sensitivity to shifting all nights together

The preceding table counts color-supported Gaia visits in the first pass. The adjusted values there use daily shifts. We also tried a common phase offset for each star, keeping all nights and sectors aligned. This second check was added after examining the original result. Run `python3 phase_test.py cutouts > repeated-phase.csv` after `check_tess.py`. The code evaluates 8,192 equally spaced phases including the prediction, using the same signed score as the daily test. Divide the number at least as large as the predicted score by 8,192. Holm correction uses all seven original periods for each test separately.

| Original target | Daily shifts, adjusted | Common phase, adjusted | Role in this report |
|:--|--:|--:|:--|
| WD J2013-3000 | 0.0007 | 0.0077 | independent recovery |
| WD J0947-4552 | 0.0007 | 0.0081 | independent recovery |
| Gaia J1121-6325 | 0.0152 | 0.0262 | independent recovery |
| WD J1353-5931 | 0.0065 | 0.0327 | independent recovery |
| WD J1624-5024 | 0.0375 | 0.0670 | lead eclipse candidate |
| WD J1804-5534 | 0.2850 | 0.2175 | tentative eclipse candidate |
| WD J1424-5100 | 0.2850 | 0.2175 | independent recovery |

J1624 has 183 of 8,192 phases at least as strong as predicted. At a 0.05 threshold it passes only the daily test. Sector 39 shows a deficit while sector 12 does not. Four of the original seven clear both thresholds, all of them independent recoveries. The timing tests use overlapping observations. They measure sensitivity to the control choice and cannot be combined as independent evidence.

For J1804 the blind peak of 0.83935 days misses the spacing of the two Gaia recoveries by about 507 minutes at the nearest integer cycle count. A separation of 6,836 cycles at 118.7127 minutes also allows 3,418 cycles at 237.4254 minutes. The four TESS sectors used for the fit favor the shorter solution. Neither timing check on the two other sectors settles this question. Observe consecutive predicted dips with short exposures and resolve the neighbor 3.76 arcseconds away. Spectroscopy could help constrain the companion.

## Refit the light curves

The seven files named for the stars hold the full-precision measurements that entered the fitting windows. `seeds.csv` contains the initial solutions. Times are BJD TDB minus 2,400,000.5. G and A give fractional light lost in Gaia and ATLAS, T gives a deficit in electrons per second in TESS. The group is the Gaia visit number, ATLAS day or TESS sector. `exposures.csv` supplies the shared exposure lengths and errors for each sector. Gaia detector and ATLAS exposures are modeled as 4.42 and 30 seconds.

The original preprocessing removed the first Gaia detector, excluded the noisy J1804 visit on 25 August 2019 and converted Gaia TCB to TDB. It normalized by the median outside 12 minutes of center. The seed set the time window, bounded by 9 and 18 minutes from center. TESS times approximate the spacecraft with Earth for the barycentric correction. ATLAS measurements use the cyan filter. The archived data start at extracted photometry. The original visual choices and ATLAS image extraction are outside the automated refit.

`refit.py` fits two uniform disks crossing at constant speed and period, averaging over each exposure. The WD mapping holds the adopted white dwarf mass, log gravity, provisional companion mass and any fixed Gaia light fraction. The first three set the model scale. The companion masses remain unmeasured. The assumed TESS loss for full coverage of J1804 is 2.2 ± 0.35 electrons per second. The code fits the other amplitudes and baselines, allows 0.07 minutes of timing noise on Gaia eclipse edges, rescales errors and clips outliers. It makes 40 exponential-weight refits by Gaia visit, ATLAS night and 6.5-day TESS block. Period and epoch errors take the larger of the grouped estimate and the scatter from separately timed eclipse edges and observing blocks. Width errors have a floor of 0.10 minutes. These are formal uncertainties conditional on a constant period, the selected alias, stellar assumptions and attribution of the lost light. The main figure shows TESS in electrons per second.

## Why J1804’s companion remains unclassified

`infrared.py` uses the archived May 2026 [Montréal hydrogen-atmosphere grid](https://www.astro.umontreal.ca/~bergeron/CoolingModels/) of Bédard et al. (2020) and collaborators. The five grid columns give temperature, log gravity, G3, the first J column and Ks. We use the temperatures and gravities from Vincent et al. (2024), 20,000 draws and the original G normalization settings. The extinction coefficients for G, J and Ks are 0.86, 0.29 and 0.12 times A_V. Distances in the input file are legacy assumptions from inverse parallax, combining J1804 with its wide neighbor. They cancel from these G-normalized excesses.

| Target | Method | J excess | Ks excess |
|:--|:--|--:|--:|
| J2013 | Image profile fit | 23 ± 11% | 50 ± 42% |
| J2013 | VHS DR5 | 4 ± 9% | 49 ± 39% |
| J1804 | Local background apertures | 3 ± 6% | −4 ± 17% |
| J1804 | VHS DR5 | 22 ± 8% | 45 ± 27% |

Excess is relative to the predicted light of the white dwarf. The reductions share exposures. The disagreement is an uncertainty in the interpretation, especially for J1804 with a bright neighbor 3.76 arcseconds away. These data alone cannot identify the companion.

To inspect the photometry, request the ESO VIRCAM products by `dp_id` in `vista_images.csv` from the [ESO archive](https://archive.eso.org/). Use the listed filenames in the corresponding target directories. The original work used cutouts retaining the FITS world coordinates. The first line of each reference TSV gives the VizieR query for Gaia DR3 or VHS DR5. The J2013 fit uses individual stellar profiles. For J1804 compare 30 positions around the neighbor using radii of 0.5, 0.7 and 0.9 arcseconds. The adopted result uses 0.7. The inputs retain the analysis choices for rounding and error floors. The J2013 catalog J magnitude combines two entries by inverse variance.

~~~sh
python3 irpsf.py J2013 gaia_J2013.tsv ref_J2013.tsv 303.455411 -30.009786
python3 ringphot.py J1804 gaia_J1804.tsv ref_J1804.tsv 271.086984 -55.582835 271.08516133448 -55.58263015226 ring.png r=0.7
python3 infrared.py
~~~

## Independent recoveries

Five of the periods in our original search now have earlier public reports. These analyses use overlapping survey data. They do not constitute independent observations.

- On 25 December [Wentao Li](https://skydex.org/white-dwarfs-eclipsed-by-likely-brown-dwarfs) reported J2013. The historical infrared comparison above is retained for reproducibility.
- On 25 December [Wentao Li, Samir Mohammad and Mithil Salunkhe](https://skydex.org/white-dwarfs-gaia-caught-switching-off) reported J1424, J0947 and J1121. The [Gaia classifier](https://gaia.aip.de/metadata/gaiadr4/vari_classifier_feature/) already gives 15.670027 cycles per day for J1424, equivalent to 91.89518 minutes. The DECam discrepancy remains. For J1121 the source of the dimming is uncertain because a brighter star lies 2.04 arcseconds away.
- On 26 December [Danielius Stasiulis](https://skydex.org/sixteen-white-dwarfs-eclipsed-gaia-decam-tess) reported J1353 as star 13. The lower row of Figure 3 adds an archival check of this previously reported period.
- J1804 appears in [Haden Wasserbaech’s pulsation sample](https://skydex.org/massive-white-dwarfs-pulsate-less) without an eclipse-period claim. We found no prior report of the two eclipse periods in the current catalog in the sources we could check.

## Prior reports and coverage

We checked for prior reports on 27 December 2026. The reference date of 23 December records when we identified these candidates in our own search. The public record may change before submission.

- We searched [2,985 Skydex entries](https://github.com/macrogrants/skydex/tree/90be57c73761669f66a8fec0497caab8873c8bdd/findings), 1,017 follow-ups and searchable supporting files, then checked [subsequent changes](https://github.com/macrogrants/skydex/compare/90be57c73761669f66a8fec0497caab8873c8bdd...cf59f70b340d2af390e1833eda018838c58cef24) through 18:01 UTC, along with recent pull requests. Searches used Gaia IDs, names, nearby TIC identifiers and coordinate pairs.
- We checked Gaia variability, orbit and exoplanet tables, NED, ALeRCE, the NASA Exoplanet Archive, [ExoFOP](https://exofop.ipac.caltech.edu/tess/) and the [TESS eclipsing binary catalog](https://tessebs.villanova.edu/search). No TESS binary, TOI or CTOI record matched within 60 arcseconds or by nearby TIC ID. The TESS binary list contained 17,605 rows. Planet catalogs have incomplete binary coverage.
- We searched OpenAlex, arXiv, Zenodo and recent DataCite titles. We inspected the [eclipse](https://doi.org/10.5281/zenodo.25631567) and [variability](https://doi.org/10.5281/zenodo.25646995) supplements directly. The broader Zenodo date search timed out. Aliases and unpublished or unindexed results can escape these searches.
- The [SIMBAD status page](https://simbad.cds.unistra.fr/) reported degraded access. Live SIMBAD and VSX requests failed on 27 December. We queried the Harvard VizieR mirror of VSX, dated 18 October 2026. It returned no entries within 30 arcseconds of [J1624](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B%2Fvsx%2Fvsx&-c=246.128678+-50.416197&-c.rs=30&-out.max=100&-out=Name%2CType%2CPeriod%2CEpoch%2CRAJ2000%2CDEJ2000&-out.add=_r&-sort=_r) and [J1804](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B%2Fvsx%2Fvsx&-c=271.086966+-55.582586&-c.rs=30&-out.max=100&-out=Name%2CType%2CPeriod%2CEpoch%2CRAJ2000%2CDEJ2000&-out.add=_r&-sort=_r) using proper-motion-corrected J2000 positions. The same query recovered [Algol](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B%2Fvsx%2Fvsx&-c=47.042218+%2B40.955648&-c.rs=30&-out.max=100&-out=Name%2CType%2CPeriod%2CEpoch%2CRAJ2000%2CDEJ2000&-out.add=_r&-sort=_r) within 0.08 arcseconds. The older snapshot cannot rule out recent reports.
- The SIMBAD IDIA mirror and AAVSO VSX columns in `prior_checks.csv` record 24 December checks within 30 and 10 arcseconds respectively. The newest object update returned by that mirror was 22 April 2026. About a third of the 4,845 VizieR catalogs examined earlier lacked positional searches. Earlier checks of ATLAS, ASAS-SN, ZTF and OGLE were not repeated in full.

Use `python3 refresh.py catalog.csv new-directory` for a fresh subset of the catalog and literature requests. Inspect each response for errors. A failed request tells us nothing about matches. This script does not repeat the full Skydex, literature or attachment review.

Data include ESA Gaia and DPAC via ESA and AIP, NASA TESS via MAST, ATLAS, the ESO VISTA and VST programs 179.A-2010, 179.B-2002, 198.B-2004 and 177.D-3023, the Dark Energy Camera and NOIRLab Source Catalog DR2. We used SIMBAD and VizieR, operated at CDS in Strasbourg, and their mirrors.
