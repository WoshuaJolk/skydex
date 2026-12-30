# J1642-4247 · Period and alternating-cycle test

Run `python3 findings/code/j1642-alternating-minima/verify.py` from the repository root. The script reads the three adjacent tables, prints the tests, and writes `findings/assets/j1642-alternating-minima/fold.webp`. It uses Python 3, NumPy, SciPy, pandas, Astropy, Matplotlib and Pillow. Preserve source and transit IDs as integers or text.

## Observations

- [ESA Gaia Archive](https://gea.esac.esa.int/archive/), source 5967770887866744448. The 58 rows in gaia.csv are the G transits from Gaia DR4 EpochPhotometry with BP and RP values where available. Times are BJD(TCB) minus 2455197.5 days. Approximate magnitude errors are 1.0857362 divided by flux over error. All G observations enter the fit. In BP and RP require positive finite uncertainties and reject measurements at least five scaled median absolute deviations from the median. These filters retain 52 BP and 53 RP observations.
- source.csv records Gaia DR4 position, epoch, proper motion, parallax, G, BP-RP and variability flag. The best class is empty. The LS, hybrid and model frequencies from vari_classifier_feature are in cycles per day. The displayed distance and absolute magnitude use inverse parallax without extinction or zero-point corrections.
- [ESO Archive](https://archive.eso.org/) VVV/VVVX VIRAC2 light curves, table VVVX_VIRAC_V2_LC. Select sourceid 14757954000856 and 14757954000678, filter Ks, phot_flag = 0 and ambiguous_match = 0. The two positions in [VIRAC2](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=II/387/virac2) are (250.6306652, -42.7976833) and (250.6308513, -42.7973838) degrees, 1.19 arcsec apart. The nearer source is 0.15 arcsec from the Gaia position. The redder neighbor is 1.33 arcsec from Gaia. Both have a correlation between seeing and measured Ks magnitude.
- For the Ks tests, convert MJD UTC to BJD(TCB) at Paranal using the Gaia direction. All fits use times relative to BJD(TCB) 2457697.5. The formal fixed-frequency F tests assume independent residuals. Their p-values are diagnostic only, especially for the crowded infrared data.

## Model comparison

For G and its chronological halves use a separate floating-mean Lomb–Scargle search over 0.01 to 100 cycles/day with inverse variance weights and seven grid samples per inverse time span. In each 10 cycles/day interval re-evaluate the strongest 80 fast grid samples by direct calculation, then refine separated peaks. For all folds retain the strongest full-sample frequency f. Phase zero is the maximum of the G sinusoid.

The shorter model uses f and 2f. The doubled model also has f/2 and 3f/2. The reported BIC difference is n ln(RSS_long/RSS_short) + 4 ln(n). For the split check, train each model on the first half and predict the second, then reverse. Sum the two prediction residual sums of squares and divide the longer model's total by the shorter model's. Both fits share the full-sample frequency. Repeat after omitting each transit in turn, keeping the original split. Run the comparisons with catalog errors, a 0.01 mag floor added in quadrature and equal weights.

## Credits

This analysis uses ESA Gaia data processed by DPAC and VIRAC2 measurements from the VVV and VVVX surveys at ESO. The archive observations and the period analysis are credited separately.
