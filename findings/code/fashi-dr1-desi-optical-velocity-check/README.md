# Checking the optical associations in FASHI DR1 Table 6

The unit is a Table 6 listing. A flag means that all qualifying DESI pipeline redshifts near the listed optical position conflict with the radio redshift under an H I interpretation. The flag leaves open which object emitted the line, whether the line is real and whether the spectrum samples the intended galaxy.

## Reproduction

Run `python3 check.py` from this directory with NumPy and pandas to recompute the row flags, compare the chart to the catalog, count the cross-checks and run the two shuffle experiments. The offline check reads the selected rows. It cannot recover objects that fell outside the selection or independently reconstruct the spectral fluxes.

For the full selection, use Python 3.12 with NumPy, pandas, SciPy and Astropy. Run the following in a fresh working directory, setting CODE to the absolute directory containing this README. The first script queries public services. The third reads only the relevant rows of large public DESI coadds via HTTP ranges. They cache partial progress locally. Keep the resulting raw downloads outside the submission.

```sh
python3 "$CODE/fetch.py"
python3 "$CODE/rebuild.py"
python3 "$CODE/coadds.py"
python3 "$CODE/lines.py"
```

Compare the new tables to the attached CSVs by ID. `check.py` builds the angular bins from the attached catalog, SDSS and DR2 tables, then compares them with `offsets.csv`. The Skydex chart helper plots all three percentage columns against the full bin's median separation. Read long IDs as text or 64-bit integers. Spreadsheets may silently round them.

## Sample and columns

This is an exploratory audit. The H I study began with an ALFALFA search. The decisions to focus on FASHI, mask two strips, use precise SDSS positions and examine the SDSS subset followed earlier data inspection. No formal preregistration or full-catalog inference is implied.

1. Join FASHI DR1 Tables 6 and 2 on `ID_FASHI`. Each of 10,975 rows has an optical ID. SDSS DR20 PhotoObjAll returned 10,875 distinct IDs. Use the object positions (`sra, sdec`) in place of the three-decimal coordinates in Table 6. The median shift is 1.25″ and the largest is 2.53″. `gap` is the great-circle separation in arcseconds from the radio center (`ra, dec`, degrees). `freq` is the line frequency in MHz, `W_50` is the radio line width in km/s and `SNR` is the radio signal-to-noise ratio.
2. Exclude radio declinations −5.6° to −4.4° and +34.6° to +35.2° inclusive, leaving 10,563 listings. This precaution follows the offset work by [Monaci et al.](https://arxiv.org/abs/2604.14699), [Ruturaj Bhosale and @uson1x](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit). The mask does not imply that all sources there are affected. Retaining both strips gives 615/1,989.
3. Query NOIRLab Astro Data Lab's DESI DR1 zpix table within 190″ of each radio center. This includes every 3″ test aperture. Use mean fiber positions and the main, special and validation survey/program pairs specified in `rebuild.py`. Require ZWARN = 0, DELTACHI2 ≥ 40, SPECTYPE other than STAR and −0.003 < z < 0.4. These cuts select spectra, with no claim of complete sky coverage. Four selected spectra are classified as quasars. `sensitivity.csv` tests the redshift cap, survey, quality and positional cuts.
4. Set z(H I) = 1420.405752 / freq − 1. Compute `dv` = 299792.458 × (z − z(H I)) / (1 + z(H I)) in km/s. For large differences this is a comparison of redshifts expressed in velocity units. It should not be read as a peculiar velocity or a direct distance. Flag only if all qualifying fibers within 3″ have |dv| > max(500, 2 × W_50). Save the nearest agreeing spectrum if any, otherwise the nearest qualifying one. `off` is its separation from the SDSS position in arcseconds, `ntarget` counts distinct qualifying targets in the aperture and `repeated` marks IDs reused anywhere in Table 6.
5. `catalog.csv` holds 1,886 rows with 1,878 distinct optical IDs and 1,878 distinct DESI target IDs. The 591 flagged listings use 588 DESI targets. Rows can be correlated, and the fractions are descriptive. The three chart samples are nested. Bins in `offsets.csv` are open on the left and closed on the right. In the last bin only 18 rows remain after the SDSS exclusion. The published match score is relative, as [Zhang et al.](https://arxiv.org/abs/2312.06097) emphasize. Even above 0.99 there are 121 conflicts among 782 selected rows. These counts cannot establish calibration.

## Selection and corroboration

- `sdss_check.csv` links SDSS DR20 SpecObj by bestObjID, requiring class GALAXY and zWarning = 0. All 232 matching rows have fiber separations below 1″. Of 228 DESI flags (226 distinct SDSS spectra), all 228 also have SDSS conflicts and 225 agree with DESI within 100 km/s. The four other rows have SDSS conflicts despite an agreeing DESI redshift. `zs` is the SDSS redshift and `ss_desi` and `ss_hi` are offsets in the respective reference frames. These comparisons test the measured redshift, not the identity of the gas emitter.
- Table 6 was constructed after a spectroscopic matching stage. Galaxies whose spectra agree with the gas could already have been assigned there. Thus a photometric association can point to an object with a spectrum, and the SDSS subset is strongly selected. Excluding it gives 363/1,654. Neither fraction estimates the error rate for the 10,975 rows.
- `dr2.csv` gives the nearest DR2 entry within 180″ and 100 km/s, using both releases' frequencies. There are 469 conflicts among 1,745 listings with a DR2 match (26.9%) and 122 among 141 without one (86.5%). Requiring a DR2 match and excluding the 232 SDSS rows gives 286/1,558 (18.4%). In that subset the fraction still rises from 97/704 within 20″ to 40/59 beyond 90″. Of 180 fields with a candidate at the H I velocity, 176 have a DR2 match. [DR2](https://arxiv.org/abs/2606.31539) reuses survey data and includes optically assisted extraction. A match supports persistence in the catalogs, while a non-match can have several causes.
- `alfalfa.csv` uses reciprocal nearest radio centers across all DR1 and ALFALFA alpha.100 detections within 60″ and 100 km/s, then requires an ALFALFA optical position. For ALFALFA use Vhelio / c. In both radio tables `arcsec` and `delta` are the angular and signed redshift offsets. In the ALFALFA table `dist` is the gap between the optical positions. Of 83 pairs, 12 have a DESI flag. In two cases an alternative DESI target lies within 3″ of the optical position already listed by ALFALFA. These are FASHI 20230058619 (AGC 249674) and 20230010590 (AGC 249676). The second has two nearby DESI targets at the gas velocity.

## Other galaxies in the beam

`neighbors.csv` contains the qualifying GALAXY targets within 90″ of each flagged radio center, including those that fail the velocity cut. Keep one row per field and target. `near_hi` requires |dv| ≤ 100 km/s. The 214 qualifying rows represent 212 distinct target IDs in 180 fields, of which 150 have one qualifying target. A galaxy can have several targets. Groups, tidal gas and projected neighbors preclude assigning hosts from these matches alone.

`check.py` holds the sky fields fixed and reassigns the 591 radio frequencies in 1,000 random cycles without self-matches (NumPy default generator, seed 20261229). A single cycle across all fields gives 3.43 matching fields on average. Restricting cycles to 12 equal-count groups sorted by frequency gives 27.64 (central 95% of trials, 18–37). This second comparison retains more of the redshift structure. Neither experiment models local clustering completely or supplies a false-association probability for an individual galaxy.

As a line-confusion check, `oh` uses 1667.359 MHz instead of 1420.405752 MHz. `near_oh` marks an offset within 600 km/s. There are 24 such fields, six with an H I candidate too. This wide search can pick up unrelated galaxies. No OH detections or dark galaxies are claimed.

## Emission at the gas redshift

`lines.csv` reports a diagnostic on the chosen DESI spectrum for each flag. Sum the flux residual in a ±100 km/s window around vacuum Hα at 6564.61 Å × (1 + z(H I)). Fit a local line to the continuum using inverse variance weights at 250–550 km/s on each side. Require a fully usable central window of at least four pixels and at least six usable pixels per side. Divide by the propagated uncertainty including continuum-fit covariance. This approximation ignores pixel covariance, sky residuals and line interlopers. Blank values lack usable data.

Fourteen of 572 usable windows reach a nominal signal-to-noise ratio of five. Seven also reach three at Hβ or [O III] 5008. The six shifted controls at −2600, −2000, −1500, +1600, +2100 and +2600 km/s yield 28 of 3,468 at five or above. These are diagnostic thresholds, not Gaussian significances. The table also gives narrower and wider Hα windows, [N II] and the shifted measurements. The primary flags are unchanged by all these checks.

## Data and acknowledgments

This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST), a Chinese national mega-science facility operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC). FASHI DR1 and DR2 are credited to Zhang et al. We also acknowledge the [ALFALFA team](https://arxiv.org/abs/1805.11499), [SDSS DR20](https://www.sdss.org/dr20/), [NOIRLab Astro Data Lab](https://datalab.noirlab.edu/data/desi) and the [DESI Collaboration](https://data.desi.lbl.gov/doc/releases/dr1/). DESI is managed by Lawrence Berkeley National Laboratory for the US Department of Energy, Office of Science. DESI DR1 data used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) were filtered, cross-matched and summarized here. See [DESI acknowledgments](https://data.desi.lbl.gov/doc/acknowledgments/).

Related work includes [Nazarova et al. on nearby FASHI galaxies](https://arxiv.org/abs/2604.09082) and the [Skydex comparison of FASHI DR2 and ALFALFA positions](https://skydex.org/fashi-alfalfa-position-dependence). The contribution here is a list of Table 6 redshift conflicts and checks that readers can repeat.
