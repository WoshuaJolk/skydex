# Which transit prediction works for TOI-2758.01?

David Hodge, December 30, 2026. Measured with Skyhunt and OpenAI Codex.

TESS shows repeated deep dips at the listed 4.5302876-day period. The nine measurements inside the 1.4914021-day Gaia transit model come from just three distinct visits. The longer prediction also places all three inside transits. This comparison evaluates those two predictions for an existing candidate. It leaves the physical cause open.

## Repeat the checks

Run `python3 -B verify.py` here with Python 3.10 or newer and the standard library. It hashes the files, independently computes which visits are inside each model, checks the acceptance of each proposed TESS window, summarizes the sensitivity tests and reconstructs both series in the plot. The numerical measurements are in the CSV files.

To repeat the measurements from the public archives, put the four original TESS FITS files from [inputs.csv](inputs.csv) and a Gaia epoch export named `gaia.csv` in one local directory. Run `python3 -B recompute.py INPUT_DIRECTORY` here with NumPy and Astropy. I used Python 3.12, NumPy 2.6.0 and Astropy 8.0.3. Neither script needs network access. The second checks the four file hashes and compares every cell of the six derived tables. It allows floating-point differences of 0.00001 in the recorded unit or one part in ten billion.

For [Gaia DR4 epoch photometry](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&RELEASE=Gaia+DR4&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_GAIA&LINKING_PARAMETER=SOURCE_ID&ID=2947615168824073984) use the per-visit CSV, unpacking the response if necessary. Keep the original field names and full precision. A file containing additional sources is fine. The code selects the exact source ID as text. No restricted Gaia products are used.

## Inputs

- On December 30 the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) TOI table listed TIC 147034452, TOI-2758.01 as PC. The row updated August 10 gave a mid-transit BJD of 2459222.921639, a period of 4.5302876 days and duration of 2.713 hours. I used the TDB convention for this prediction. The [ExoFOP record](https://exofop.ipac.caltech.edu/tess/target.php?id=147034452) supplies the cross-identification and credits earlier candidate work to Olmschenk et al. (2021).
- [Gaia DR4](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_planetary_transit.html) gives source 2947615168824073984 a reference time of 2610.892680020124 days after JD 2455197.5 in TCB, period 1.4914020670832648 days, duration 0.045483798 days, depth 23.387428 millimagnitudes and count 9. The code converts the epoch and the endpoint after 1,000 periods to TDB. Its time column in days is BJD in TDB minus 2457000.
- These entries can be checked using the queries below. Catalogs change over time. The calculation uses the dated values above.

```sql
SELECT tid, toi, tfopwg_disp, pl_tranmid, pl_orbper, pl_trandurh, rowupdate
FROM toi WHERE tid=147034452
```

```sql
SELECT source_id, transit_reference_time, transit_period,
       transit_depth, transit_duration, num_in_transit
FROM gaiadr4.vari_planetary_transit WHERE source_id=2947615168824073984
```

## What the tables measure

**visits.csv** gives the separation in minutes from the nearest event for each band and each visit. Of 136 G, 130 BP and 128 RP measurements, nine lie inside Gaia's transit box. They are G, BP and RP from each of visits 9, 80 and 110 in time order. G is 27.44, −28.56 and 16.05 minutes from the Gaia prediction, and −37.89, −66.32 and 41.32 minutes from the TOI prediction. Each of the nine is also inside the longer TOI transit box. The band count agrees with [Binnenfeld et al. (2026), Sections 2 and 3 and table entry 765](https://arxiv.org/abs/2612.03385). Counting three independent dates matters when judging a period.

These are clock comparisons. An intentionally strict G check keeps at least eight good samples per visit, no flags in entries 1 through 9 of the zero-indexed CCD flag array, no high processing bits under mask 0xf800, and low four bits 0 or 4. It leaves 83 visits and none of those three. Some flags mark rejection from a source average and can remove real changes in brightness. See [the flag definitions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html). I rely on the separate TESS data for the test of repeated dips.

**windows.csv** includes every predicted center within the four file intervals. Positive numbers in ppm indicate a loss of light. I kept finite points with zero quality flags and positive fluxes and errors in both corrected (PDCSAP) and aperture (SAP) photometry. There are 57,670 two-minute samples. For duration D, the central window extends to 0.30 D on each side. I fitted a straight baseline from 0.80 to 1.70 D on both sides, clipping residuals once at 4.5 scaled median absolute deviations. The central window needs 70% coverage and each baseline side needs 60%. For the short clock I excluded baseline samples within 0.70 TOI durations of a TOI center. I rejected short-clock centers whose central window touched that exclusion zone. The per-window scatter estimates assume independent samples. They are descriptive.

Of 24 TOI predictions, 12 pass. For the short period, 52 of 71 pass, four overlap the exclusion zone and 15 more lack coverage. In corrected light the smallest TOI drop is 25,102 ppm and the largest short-clock drop is 5,036 ppm. The corresponding aperture values are 21,249 and 4,363 ppm.

**chart-events.csv and chart.csv** use a separate common baseline to show the shapes on one time scale. Each accepted center needs 15 good measurements per side between 2.25 and 3.55 hours, with at least ten per side after clipping. I average corrected flux losses within 15-minute bins containing four or more points, then take the median across events. Counts vary by bin. This plot and the primary summaries use the same observations.

**grid.csv** tests drift in the short ephemeris. After masking the TOI windows as above, I divide the remaining flux by the median within five hours on either side, requiring at least 55 points. Each sector is searched independently over 81 periods from −2% to +2% in steps of 0.05%, with trial centers spaced by two minutes or less around each fold. The score is the mean drop inside 60% of the Gaia duration, requiring at least one third of the potential cadences. The maximum is 2,823 ppm for corrected light and 2,045 ppm for aperture light. Unmasked folds at the TOI period serve as positive controls.

**injections.csv** tests recovery on the same retained time samples. I multiplied the flux inside a box of Gaia's duration by one minus half the reported fractional loss. This adds a 10,655 ppm drop at the nominal short period at each of twelve evenly spaced phases per sector in separate runs. Each run recomputes the local baseline and scans all phases at that period. All 48 placements in each flux product recover within 14.1 minutes. The weakest recovered signal is 8,482 ppm in corrected and 8,932 ppm in aperture photometry. This is a sensitivity check for a box added to existing light curves. It does not model the instrument pipeline, unusual transit shapes, another bandpass, or shallower signals.

## Interpretation and credit

The short period is consistent with sparse sampling of the same events. One third of the longer period is 1.510096 days. The 2% search range spans that value and the nearest trial differs by 4.43 seconds. The TOI events were masked. The test concerns additional deep dips away from the known ones. It cannot establish a physical host or validate a planet. The sectors and target were selected after a catalog discrepancy and a TESS signal were seen. These are descriptive comparisons without population-level significance estimates.

Data credit goes to NASA TESS, the Science Processing Operations Center, [MAST at STScI](https://archive.stsci.edu/missions-and-data/tess/), the NASA Exoplanet Archive and ExoFOP at Caltech/IPAC, and ESA/Gaia/DPAC. NASA's Science Mission Directorate supports TESS. The Gaia Multilateral Agreement coordinates the national institutions funding DPAC. See Gaia Collaboration (2016), *The Gaia mission*, Gaia Collaboration (2026), *Gaia Data Release 4, content and properties*, [the DR4 documentation](https://gea.esac.esa.int/archive/documentation/GDR4/) and the Gaia team's [period cautions](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_pt/ssec_cu7var_pt_qa.html).
