# J2215−3152 · Reproducing the 64-minute period

From the repository root, run `python3 findings/code/j2215-64-minute-pulsation/verify.py` with Python 3, numpy, scipy, pandas, astropy, matplotlib and Pillow. The script reads only the adjacent CSV files and saves `findings/assets/j2215-64-minute-pulsation/fold.webp`.

## Archive inputs

- [ESA Gaia Archive](https://gea.esac.esa.int/archive/), DR4 source 6613823540724703872. The 61 rows of gaia.csv are all available G transits from EpochPhotometry. g_obs_time is BJD(TCB) minus 2455197.5, in days. Adopt 1.0857362 divided by g_flux_over_error for the approximate magnitude error. Treat transit and source identifiers as integers or strings. No sigma clipping.
- source.csv combines the Gaia DR4 source position, mean G and automatic class with the two classification features from [vari_classifier_feature](https://gaia.aip.de/metadata/gaiadr4/vari_classifier_feature/). Frequencies are cycles per day. These features are inputs to classification. Neither is a dedicated pulsation solution.
- [SkyMapper DR4](https://skymapper.anu.edu.au/), master object 1989900. Join dr4.photometry and dr4.images on image_id. Keep g and r, flags and imaflags both zero, 5 < mag_psf < 30 and 0 < e_mag_psf < 0.35. Times in skymapper.csv use the UTC exposure midpoint (MJD start plus half the exposure in seconds), converted to TCB, then corrected for light travel to the solar system barycentre. Use the object direction 333.85802°, −31.880835° and Siding Spring at 149.066° E, 31.273° S, 1165 m. Subtract JD 2455197.5.
- [Gentile Fusillo et al. (2019)](https://doi.org/10.1093/mnras/sty3016), [catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/482/4570) row WDJ221525.93-315250.99 gives Pwd = 0.26371. The entry alone does not establish a white dwarf identification.

## Measurement

Search 0.1–100 cycles per day in each series, with ten samples per inverse baseline. Refine the highest peak using a direct floating-mean Lomb–Scargle evaluation. Split the time-ordered Gaia sample into groups of 31 and 30 for separate searches. The alias control uses a noiseless 64-minute best-fit sinusoid evaluated only at the Gaia timestamps, with the original weights. It tests whether the sampling can create power at the two catalogue frequencies.

Keep the full Gaia frequency fixed when estimating the SkyMapper amplitudes and relative phases. Fit a mean and two sinusoidal coefficients independently in each band. Resample whole integer barycentric days 3,000 times to estimate conditional amplitude intervals. This procedure leaves uncertainty in the selected frequency and survey zero points outside the intervals. The ground-based free searches are reported separately.

## Cross-checks on 2026-12-28

SIMBAD within 10 arcsec identifies the Gaia DR3 star and the 2019 reference. NED returns GALEXASC J221525.93-315250.1 within 1 arcsec. ExoFOP gives TIC 2028141489. No second Gaia DR3 source appeared within 10 arcsec. VizieR searches used B/vsx/vsx within 15 arcsec and J/ApJS/249/18/table2, II/366/catv2021, J/AJ/156/241/table4, J/ApJS/213/9/table3 and J/MNRAS/469/3688/table4 within 6 arcsec. The VSX mirror identified its snapshot as 2026-10-18. I also checked Skydex, GitHub PRs and searched arXiv and Zenodo using identifiers and position strings. OpenAlex API queries were rate-limited. These checks cannot exclude an earlier report in a large data table.

Credit to the ESA Gaia mission and Gaia Data Processing and Analysis Consortium (DPAC) and to the SkyMapper Southern Survey, Australian National University and the National Computational Infrastructure. See [Gaia acknowledgements](https://www.cosmos.esa.int/web/gaia/credits) and [SkyMapper](https://skymapper.anu.edu.au/).

