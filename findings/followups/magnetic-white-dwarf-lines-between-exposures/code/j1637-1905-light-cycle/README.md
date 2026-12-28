# J1637+1905

Run python verify.py and python plot.py with Python 3, NumPy, SciPy, Astropy, Matplotlib and Pillow. The tables contain the measurements used in the tests, in time order within each filter. No network access is needed.

## Data and attribution

- Gaia DR4 source 4563431652837573760, ICRS 249.48992937, +19.09051997 degrees. The Gaia DR4 vari_classifier_feature row gives ls_frequency 6.748092 and hybrid_frequency 6.748102 cycles/day. Both are close to the measured frequency. This follow-up tests the light cycle against a separate survey and the epochs of the changing spectrum. No priority claim for the frequency.
- Gaia epoch photometry from ESA/Gaia/DPAC. Keep positive G flux and error. Convert g_obs_time plus JD 2455197.5 (TCB) to BJD TDB. Relative brightness is 2.5 log10(flux) minus its median. Errors are 1.0857362 times fractional flux error.
- [ZTF public light curves at IRSA](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20249.4899294%2019.0905200%200.00083&FORMAT=CSV). The supplied sample ends near JD 2460961. Use catflags zero, 0 < magerr < 0.30 mag, and objects with median position within 1.5 arcsec. The five matched objects have median offsets below 0.10 arcsec. IDs are 585112300006176, 1630103300004703 (g), 585212300017018, 1630203300006256 (r) and 585312300011156 (i). Subtract each magnitude from its object median. Keep the lowest-error point per exposure in each filter. Reject absolute deviations reaching the larger of 0.35 mag and seven scaled median absolute deviations. Invert the heliocentric correction on mid-exposure HJD UTC at Palomar, then apply the barycentric correction in TDB. Brightness increases upward in all bands.
- [Haden Wasserbaech's SDSS measurements](https://github.com/macrogrants/skydex/blob/bcaa0d49c8ee13de315b4fe6ff757ea6d5557035/findings/code/magnetic-white-dwarf-lines-between-exposures/exposures.csv), rows WDJ163757.59+190526.13, BOSS 4061-55362-0012. The last two columns reproduce the parent's fractional change in line pattern and uncertainty, not equivalent widths. Convert mid-exposure MJD TAI at Apache Point to BJD TDB with Astropy. In both CSV files t is BJD TDB minus 2458500, in days. Coordinates are held fixed.

## Tests

Search 0.2 to 30 cycles/day with a floating mean, inverse variance weights, and local refinement of the eight strongest peaks. Repeat after splitting each time series in half by point count. Refine the shared frequency near the three matching peaks, allowing a different mean, amplitude and phase for each band. Quoted amplitudes are peak to peak for a single sinusoid. The i-band peak is reported separately.

For phase zero use fitted maximum light in ZTF g. Refit 1,000 resamples of whole days (integer t), drawing Gaia separately and ZTF g and r together. These intervals describe scatter near the chosen frequency for a constant period. They do not include secular drift, alias selection or changes of waveform. All five predicted phases shift together. The separate fits give a check on extrapolation.

For the parent line index, average each night's measurements with inverse variance weights. The final chi squares in verify.py describe the five values rounded in the parent table. The three models fit a constant, two nightly offsets, and a sinusoid at the photometric frequency with free offset, amplitude and phase. With just two nights these are descriptive comparisons. The spectra alone do not establish a repeating cycle.
