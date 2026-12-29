# Dimming during Gaia crossings

Xinghang Yu (@bestdo77), 29 December 2026 UTC

## Reading the sample

The question is whether a star changes brightness during a faint Gaia visit. The 83 fields come from a search for low measurements among white dwarf and hot subdwarf candidates. They are a follow-up list selected for inspection. Two other fields have separate reports for [J1805](https://skydex.org/j1805-108-minute-eclipse) and [J1433](https://skydex.org/j1433-97-minute-eclipse).

The catalog has eight examples discussed below (profile), 45 further fields with a qualifying visit (screened) and 30 with weaker evidence (context). All 83 have selected measurements. Even an extreme change can arise from a neighbor, a detector problem or light falling outside the measurement window. Do not use the counts to estimate an eclipse rate. The separation between faint visits alone cannot determine a period.

## Eight fields to revisit

### Gaia DR4 5912657107319406848

Two visits 8.83 days apart show declines of 0.315 and 0.380 in units of the usual flux. Neither is matched in 57 other visits. Three neighbors lie within 10 arcsec.

### Gaia DR4 4800748966970009600

The 0.35 mag event falls by 0.227 in relative flux. The deeper, 1.02 mag event stays low. A trial period of 92.42 min failed in TESS sector 31.

### Gaia DR4 5224315411888897152

The flux falls by 0.255 over the crossing, larger in absolute value than in 73 other visits. Only one dip was selected.

### Gaia DR4 6159061958064310656

One visit rises by 0.328 and the other falls by 0.127. The blue measurement brightens in the first visit, complicating an eclipse interpretation.

### Gaia DR4 1258222081091751040

Gaia assigns a CV label. One of 86 comparison visits shows a change at least as large. NED lists an SDSS entry 0.6 arcsec away with a redshift field at odds with the Gaia motion. Verify the association.

### Gaia DR4 6117918164233320576

The 0.70 mag fade covers seven valid readings. The end-to-end rise is weaker than changes in 12 of 68 comparison visits.

### Gaia DR4 5255150017231629312

Three low measurements span 6.00 hours. Each visit changes by at most 0.021 in relative flux. The field is crowded and the longer series shows slower changes.

### Gaia DR4 5617529529081057664

Three strongly depressed visits span 6.00 hours. A later visit is also faint. The earlier 120.04649 minute trial did not pass any of four TESS sectors in the cited table.

## Files and checks

Run python verify.py in this directory with NumPy and pandas. Add --plot with matplotlib and Pillow to rebuild the figure in the supplied directory structure. Keep source and transit IDs as text. The input is the selected list, with the original depths, contrast scores, normalized fluxes and comparison visits supplied. The script recomputes the within-visit changes, comparisons and selection flags.

* catalog.csv gives Gaia source IDs, positions in degrees, catalog membership, colors, neighbors and prior reports. WD refers to the [Gentile Fusillo et al. white dwarf candidate catalog](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877), hot subdwarf to the sdO/B candidate list, both to an overlap. Membership and Gaia classifications are leads. ZTF, Pan-STARRS, SkyMapper and TESS columns describe archival coverage in our search. Blanks can mean missing data. Trial periods in the notes are included to identify inconclusive earlier tests.
* events.csv contains 172 selected observations. The time t uses Gaia g_obs_time in days (TCB, JD minus 2455197.5). Day is its integer part. Positive dG, dBP and dRP mean fainter than the reference magnitude for that star. The G signal to noise is the flux divided by its uncertainty. others_5min counts other sources with selected events within five minutes in the wider search. A zero does not exclude a common instrumental effect.
* detectors.csv gives 1,175 individual astrometric field measurements. Each flux and its error are divided by the median flux for that detector and star over all visits. Seconds start at the first valid reading. We keep finite times and normalized measurements with positive finite errors. For visits with at least six readings, edge is the median of the last three ratios minus that of the first three. Negative values indicate fading.
* comparison.csv gives the same statistic for 7,273 other visits with six or more readings. For the same source, as_large counts absolute changes at least as large as the selected one, rounded to six decimals, among matched_n comparison visits. These visits were not matched for scan direction or brightness. The counts are descriptive, with no false alarm probability attached.
* eight_stars.csv gives the visit series for the eight profiles. The dm columns use the median of the available magnitudes in each band, so the reference can differ slightly from the one used for selection.

A base visit requires at least six readings, G signal to noise of at least five, a G fade of at least 0.30 mag and no other selected source within five minutes. There are 89 such visits in 53 fields. Of these, 23 visits in 18 fields also fade by more than 0.10 mag in each of BP and RP (both). Seven visits in four fields also score at least two in each color (contrast). Each score divides the difference between median flux and visit flux by the quadrature sum of the reported flux error and 1.4826 times the median absolute deviation of that star's flux. The scores account for ordinary scatter and are not calibrated significances.

## Provenance and prior records

The primary observations are [ESA Gaia mission](https://www.cosmos.esa.int/gaia) DR4 epoch photometry and individual detector data processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Source and transit IDs identify the observations.

The prior_Skydex_paths column gives repository paths for 15 exact ID matches at the time of review, including [Hixson's search](https://github.com/macrogrants/skydex/blob/main/findings/code/wd-j1624-j1804-eclipse-candidates/gaia_union.csv) and the [TESS trial table](https://github.com/macrogrants/skydex/blob/main/findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/tess-confirms-16-more-outside-ztf/tess_test_all_115.csv). An entry in a table need not report the same dimming. Other identifiers and records outside this search may exist. The new measurements here compare the beginning and end of each selected crossing with the other visits to that star.
