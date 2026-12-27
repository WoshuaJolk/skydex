# Checking the faint visits to WD J1834−6752

Run `python3 reproduce.py` from this directory with Python 3.12, NumPy and pandas. This reads the attached tables offline. It checks the Gaia visit flags, the close neighbor, the field and survey comparisons, both DECam reductions and the TESS trials. Use `python3 plot.py dimming.webp` with Matplotlib and Pillow to redraw the figure. Read all source and transit identifiers as text or signed 64-bit integers.

## Which observations count as dips?

`catalog.csv` gives the Gaia DR4 position in ICRS degrees at Julian epoch 2017.5. Parallax is in milliarcseconds and proper motion in milliarcseconds per year. The star is a catalogued white dwarf candidate. Gaia already flags it as variable. The result we report is the pattern of unusually low fluxes and the behavior of comparison stars.

`gaia_epochs.csv` holds all 151 visits from September 2014 to December 2019. The G, BP and RP channels have separate medians. In `wd_j1834-6752_brightness.csv`, times are barycentric MJD on the TDB scale and brightness is relative to the usual flux in each band. The diagram shows all Gaia G points, with errors on the seven below 90%. We chose that threshold after seeing the gap from 85.8% to 94.3%. The DECam dip label groups the g and later r measurements on each faint visit. The later r measurements do not establish a simultaneous color change.

Our original survey screen required a G decrease exceeding 4% and five times the combined scatter and measurement error, then tested for a consistent decrease in a color channel. Six visits passed that G cut and only two passed the automatic color check (`first_pass.csv`). On 13 April 2016 a negative RP flux helped one visit pass. On 2 December 2015 RP reached 14.1 times its median while G was low. These color measurements are unreliable. The seven visits are a descriptive selection.

Using the [ESA transit identifier convention](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_image.html), the second field of view accounts for 73 of 151 visits and six of seven low points. That imbalance and a brighter neighbor 5.92 arcseconds away leave open scan-dependent contamination, blending or a target-specific photometric error.

## What changes when we remove the flagged day?

We matched all 151 G visits by transit ID to [Gaia DR4 epoch astrometry](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=6433161479496767488&RELEASE=Gaia+DR4&FORMAT=FITS). [Bit 15 of the astrometric transit processing flags](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) records difficulty determining spacecraft orientation for some windows. It appears on all three visits on 2 December 2015 and nowhere else in this light curve. All three lack a usable scan angle. Their G fluxes were 103.4%, 102.4% and 73.3% of the full-sample median. The photometry flags differ from the astrometry flags. The attitude warning alone cannot establish that the low measurement was spurious.

Recomputing the median after removing all three leaves six of 148 visits below 90%. The minimum remains 39.3% on 26 August 2015. All eight usable detector readings during that visit were low. In total, 58 of 60 finite readings across the seven low visits fell below 90% of the usual detector level. These are repeated readings within seven crossings. The [Gaia photometry flags](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry_ccd.html) mark all eight readings of the deepest dip as outliers for the source average. Gaia still includes calibrated measurements in individual visits. Two visits with normal G have red flux above 14 times the red median, so we give the red channel little weight.

The figure uses open symbols for the flagged low Gaia visit and the flagged DECam measurement. Keep both in the record so the full sample can be compared with the restricted one.

### Checking the closest brighter neighbor

We separately checked Gaia DR4 6433161479496767616, 5.92 arcseconds away. This neighbor is outside the set of 45 field comparisons. Its median detector flux per visit ranged from 98.8% to 101.9% of its own baseline across the seven low visits to J1834. Every time difference was under three seconds. A steady neighbor weighs against simultaneous dimming of the pair. It does not eliminate contamination specific to the target.

`gaia_visit_audit.csv` has one row per G visit. `G_relative` and `RP_relative` use each band’s median. `fov` identifies the field of view. `scan_angle_deg` is the median finite scan angle in degrees. The flags are unsigned integers and `astrometry_al_used` counts along-scan observations used in the astrometric solution. Detector columns count finite and low readings and those with photometric bit 7 set. The target and neighbor detector fluxes are normalized to each star’s median of visit medians. `neighbor_dt_sec` gives the neighbor time minus the target time. `gaia_pair.csv` contains both sets of detector summaries, with times in TCB days since JD 2455197.5.

For an optional rebuild, save the ESA astrometry file linked above as `astrometry.fits`. Retrieve `epoch_photometry_ccd` for both IDs using [Gaia@AIP](https://gaia.aip.de/cms/services/data-delivery-service) in VOTable format. With Astropy installed, run `python3 build_audit.py astrometry.fits ccd.vot new-directory`. The offline checks use the attached tables.

## How unusual are seven low visits?

We compared the full 151-visit record with stars of similar brightness and sampling in the original Gaia white dwarf search. We used this separate sample because the field comparisons were brighter and additional nearby data for faint stars were unavailable. The survey comparison spans different sky positions and observing times.

We retained visits with positive finite G flux and at least five detector readings, counted each source and transit once, and divided each star’s G flux by its own median. We selected stars within 0.25 magnitude of the target in median flux, with 121–181 usable visits. The table includes J1834 as a reference. The denominator below excludes it.

| Comparison to J1834 | Other stars meeting the criterion |
|:--|--:|
| Similar brightness and sampling | 4,669 |
| At least seven visits below 90% | 20 |
| Minimum at least as low as J1834’s unrounded minimum | 4 |
| Both conditions | 1 |

The comparison was designed after examining the dips. Real variable stars are included. These counts describe this sample only. They cannot estimate the probability that J1834’s dimming is instrumental. The count of one applies to the original seven-visit selection.

In `gaia_comparison_sample.csv`, `n` counts visits, `lo` and `hi` count visits below 90% and above 110%, `flux` is the median G flux, and `minimum` and `maximum` are fractions of the median. `err` is the median relative error per observation. `magdiff` is 2.5 times the base-10 logarithm of the star’s median flux divided by the target’s.

To repeat the counts from the summary file, use `reproduce.py`. To rebuild the sample from the original Gaia survey batches, use `python3 compare_sample.py input-directory new-table.csv` with PyArrow. Supply the original `epoch_photometry` batches as Parquet tables with `source_id`, `transit_id`, `g_flux`, `g_flux_error` and `g_n_obs`. The parent query and delivery procedure are in `gaia_fetch.py` in the accompanying J1624 and J1804 eclipse package.

## Simultaneous comparison stars and DECam

All seven faint Gaia visits have 32–45 other stars measured within 90 seconds. All 45 comparison stars were 5.1–151.7 times brighter in median detector flux than J1834. The lowest of 288 simultaneous comparisons was 97.1% of the comparison star’s median. These data argue against a field-wide loss of light. A problem confined to the target or its immediate surroundings could still affect the measurements.

`j1834_gaia_field.csv` includes 7,220 visit summaries for the target and 45 comparison stars from the Gaia DR4 `epoch_photometry_ccd` table. Retrieve the listed source IDs through Gaia@AIP. For each transit use the mean finite `af_obs_time` (TCB days since JD 2455197.5) and median finite `af_flux`. Two visits lack usable flux. Divide each visit’s median by the median of that star’s visit medians. Match each low G visit to the target’s detector time on the TDB clock, then count distinct other stars with usable flux within 90 seconds on either side. The G levels in the entry come from visit photometry. The individual detector data serve as a check.

| Gaia dip date | Other stars | Lowest fraction of own median |
|:--|--:|--:|
| 26 Aug 2015 | 44 | 98.5% |
| 2 Dec 2015 | 41 | 97.1% |
| 13 Apr 2016 | 43 | 98.8% |
| 17 Feb 2017 | 42 | 98.8% |
| 21 Jul 2017 | 32 | 99.0% |
| 16 May 2018 | 41 | 98.4% |
| 8 Jan 2019 | 45 | 98.5% |

In DECam g the star measured 83.5%, 100.0% and 85.7% of its usual brightness on 28–29 June 2016. The intervals were 23.52 and 3.00 hours. The middle measurement carries catalog flag 2. Both low g measurements have flag 0. Sparse sampling leaves the duration of each dip uncertain.

`j1834_decam_field.csv` preserves the NOIRLab Source Catalog DR2 field measurements for all five g exposures used to establish the baseline, including the two in 2017. Using object 189473_5019, retain magnitudes below 30 and flags below 4. For each estimator use comparison stars measured in all five frames, iteratively remove median exposure offsets four times, and compare stars within 0.7 magnitude of the target. Among the 28 automatic, 27 larger-aperture and 26 smaller-aperture comparison stars, none had an absolute deviation as large as J1834 on either faint exposure. These are overlapping sets. The intermediate point was near the baseline in all three reductions. These checks do not establish the cause or periodicity of the dimming.

### Removing the flagged DECam exposure

We removed the intermediate exposure and required zero flags for all stars in the other four frames. For each method we averaged the two June 2017 magnitudes to form the baseline, selected comparison stars within 0.7 magnitude of J1834 at baseline, then subtracted their median change from the target’s magnitude change for each 2016 frame. The results are fractions of the reference flux.

| Measurement | 28 June 2016 | 29 June 2016 | Comparison stars |
|:--|--:|--:|--:|
| Automatic | 83.0% | 85.1% | 20 |
| Smaller aperture | 83.6% | 87.0% | 20 |
| Larger aperture | 83.7% | 86.2% | 20 |

No comparison star deviated as much as J1834 in either frame with any of the three methods. The same exposures underlie all three estimates. This check supports the two low measurements but cannot determine what happened between them.

## Search for a period

The seven rows in `blind_manifest.csv` identify the TESS sectors. Round zero in `blind_trials.csv` uses the measured fluxes. To repeat the full search with new downloads of 11 by 11 pixel images from [MAST TESScut](https://mast.stsci.edu/tesscut/), install Astropy and Numba as well and run the following from this directory with fresh cache and output directories.

~~~sh
python3 blind.py blind_manifest.csv blind-cache blind-results 2
~~~

We searched periods of 1–24 hours using 2- and 5-minute filters. We required two or more sectors with scores at least 4 within 0.15% in period and a combined score of at least 8 in quadrature. We shifted detrended flux independently inside each one-day block and repeated the entire search 99 times with the original seed 20261224. The controls preserve gaps and some short-term correlations. Periodic structure can survive shifting. A trigger at any period counts.

The strongest peak at 0.083369220 days scored 8.063. Of 99 control trials, 31 passed the screening threshold and 27 equaled or exceeded the observed score. This fraction measures triggers by the search rule, without requiring a match to the observed period or score. Folding the seven low Gaia times at that peak, the shortest interval covering all seven is one cycle minus the largest gap, or 60.6% of a cycle. The [Gaia classifier features](https://gaia.aip.de/metadata/gaiadr4/vari_classifier_feature/) include frequencies of 20.574667 and 19.444994 cycles per day. We assign this star no period and leave the cause of the dimming open.

## Prior reports and coverage

We checked for prior reports on 27 December 2026. The reference date of 23 December records when we identified these candidates in our own search. The public record may change before submission.

- We searched [2,985 Skydex entries](https://github.com/macrogrants/skydex/tree/90be57c73761669f66a8fec0497caab8873c8bdd/findings), 1,017 follow-ups and searchable supporting files, then checked [subsequent changes](https://github.com/macrogrants/skydex/compare/90be57c73761669f66a8fec0497caab8873c8bdd...cf59f70b340d2af390e1833eda018838c58cef24) through 18:01 UTC, along with recent pull requests. Searches used Gaia IDs, names, nearby TIC identifiers and coordinate pairs.
- We checked Gaia variability, orbit and exoplanet tables, NED, ALeRCE, the NASA Exoplanet Archive, [ExoFOP](https://exofop.ipac.caltech.edu/tess/) and the [TESS eclipsing binary catalog](https://tessebs.villanova.edu/search). No TESS binary, TOI or CTOI record matched within 60 arcseconds or by nearby TIC ID. The TESS binary list contained 17,605 rows. Planet catalogs have incomplete binary coverage.
- We searched OpenAlex, arXiv, Zenodo and recent DataCite titles. We inspected the [eclipse](https://doi.org/10.5281/zenodo.25631567) and [variability](https://doi.org/10.5281/zenodo.25646995) supplements directly. The broader Zenodo date search timed out. Aliases and unpublished or unindexed results can escape these searches.
- The [SIMBAD status page](https://simbad.cds.unistra.fr/) reported degraded access. Live SIMBAD and VSX requests failed on 27 December. We queried the Harvard VizieR mirror of VSX, dated 18 October 2026. It returned no entries within 30 arcseconds of [J1834](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B%2Fvsx%2Fvsx&-c=278.686741+-67.881377&-c.rs=30&-out.max=100&-out=Name%2CType%2CPeriod%2CEpoch%2CRAJ2000%2CDEJ2000&-out.add=_r&-sort=_r) using proper-motion-corrected J2000 positions. The same query recovered [Algol](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B%2Fvsx%2Fvsx&-c=47.042218+%2B40.955648&-c.rs=30&-out.max=100&-out=Name%2CType%2CPeriod%2CEpoch%2CRAJ2000%2CDEJ2000&-out.add=_r&-sort=_r) within 0.08 arcseconds. The older snapshot cannot rule out recent reports.
- The SIMBAD IDIA mirror and AAVSO VSX columns in `prior_checks.csv` record 24 December checks within 30 and 10 arcseconds respectively. The newest object update returned by that mirror was 22 April 2026. About a third of the 4,845 VizieR catalogs examined earlier lacked positional searches. Earlier checks of ATLAS, ASAS-SN, ZTF and OGLE were not repeated in full.

Use `python3 refresh.py catalog.csv new-directory` for a fresh subset of the catalog and literature requests. Inspect each response for errors. A failed request tells us nothing about matches. This script does not repeat the full Skydex, literature or attachment review.

We found no matching report of these seven low visits in the sources checked. The existing variability flag and classifier values are recorded with the catalog. The observations come from ESA Gaia and DPAC via ESA and AIP, NASA TESS via MAST, and the Dark Energy Camera via NOIRLab Source Catalog DR2. We used SIMBAD and VizieR, operated at CDS in Strasbourg, and their mirrors.
