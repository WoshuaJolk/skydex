# J0309+1022 · Reproducing the two eclipse windows

From the repository root, run `python3 findings/code/j0309-unequal-eclipses/verify.py` with Python 3, numpy, pandas, numba, matplotlib and Pillow. The first execution compiles the box search on the CPU. The script uses only the adjacent CSV files and writes `findings/assets/j0309-unequal-eclipses/fold.webp`.

## Archive inputs

- [ESA Gaia Archive](https://gea.esac.esa.int/archive/), DR4 source 15489954171887232. All 70 G transits from EpochPhotometry are in gaia.csv. The time column gives BJD(TCB) minus 2455197.5 in days. For plotting use 1.0857362 divided by g_flux_over_error as the approximate magnitude uncertainty. Read source and exposure IDs without floating-point conversion.
- source.csv combines the Gaia DR4 position, mean G and automatic class with LS and hybrid frequencies in cycles per day from [vari_classifier_feature](https://gaia.aip.de/metadata/gaiadr4/vari_classifier_feature/). These are classification features. The Gaia DR4 eclipsing-binary specialist table has no orbital solution for this source.
- [ZTF at IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [light-curve request](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%2047.298016%2010.371095%200.00055556&BAD_CATFLAGS_MASK=32768&FORMAT=CSV). Retain zg and zr detections with catflags equal to zero. Sort by HJD and keep one row per exposure ID. Each band covers three object IDs in different fields. Subtract the median of each object ID before combining. The magnitude extrema of this faint source are sensitive to the survey detection limit.

## Measurement

Use a circular histogram with 100 phase cells. At each trial frequency maximize the fraction of magnitude variance explained by a single fainter interval with width 4, 6, 8 or 10 cells. Require at least four and at most 30 percent of observations in the interval. Use equal weights. Search 0.4–12.1 cycles per day in Gaia and 0.4–6 in each ZTF band with steps of 0.00001 cycles per day. Ties go to the first grid point. The reported peaks are grid locations and the power is a variance fraction. Nearby half and double periods are tested within one inverse baseline of the corresponding frequency.

For the independent window comparison retain the initial Gaia screening period of 878.5309 minutes, distinct from the grid estimates. Anchor the centre of the primary window halfway between the phase extremes of the six faintest Gaia G measurements, unwrapped around the faintest. The two windows extend 0.06 cycles each side of the centre and its opposite. Day offsets use the same reference JD. The original ZTF HJD and Gaia BJD(TCB) conventions differ by roughly a minute here, small relative to the 53-minute half-width. This is a test of average brightness, unsuitable for precise eclipse timings.

In each band resample entire observing nights 10,000 times, retaining both windows together. The code groups by integer HJD and reports percentile intervals conditional on the chosen period and windows. No inference about component masses follows from a window contrast.

## Cross-checks on 2026-12-28

No SIMBAD entry within 10 arcsec, no NED result within 10 arcsec and no other Gaia DR3 source within 10 arcsec. ExoFOP gives TIC 640127947 and SDSS DR9 1237664088596938867. VizieR searches used B/vsx/vsx within 15 arcsec and J/ApJS/249/18/table2, II/366/catv2021, J/AJ/156/241/table4, J/ApJS/213/9/table3 and J/MNRAS/469/3688/table4 within 6 arcsec. The VSX mirror identified its snapshot as 2026-10-18. I also checked Skydex, GitHub PRs and searched arXiv and Zenodo using identifiers and position strings. OpenAlex API queries were rate-limited. These checks cannot exclude an earlier report in a large data table.

Credit to the ESA Gaia mission and Gaia Data Processing and Analysis Consortium (DPAC), and to the Zwicky Transient Facility at Palomar Observatory and NASA/IPAC IRSA. See [Gaia acknowledgements](https://www.cosmos.esa.int/web/gaia/credits) and [ZTF acknowledgements](https://www.ztf.caltech.edu/acknowledgments.html).

