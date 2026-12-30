# SDSS J2204+0031: files behind the page

`measure.py` recomputes every quoted number from the tables here (`uv run --with numpy python measure.py`). It writes `numbers.json` and `series.csv`. `make_figure.py` (numpy, matplotlib, pillow) draws the figure from them.

| File | Content |
|---|---|
| `spectra.csv` | Five spectra averaged in 5 Å steps, vacuum wavelength as observed, flux and error in 1e-17 erg/s/cm2/Å, as published (no rescaling). SDSS 2000-09-01, BOSS 2010-10-11, eBOSS 2017-10-14, DESI 2021-10-03 and 2021-10-20 |
| `photometry.csv` | Point-source magnitudes in each survey's own filters: 12 SDSS runs, the Pan-STARRS mean of 2010 to 2014, DECam, ZTF field 443, and ZTF alerts (corrected to total light) up to 2026-12-19 |
| `filter_offsets.csv` | Difference between each filter and its Pan-STARRS counterpart, computed on the quasar's own five spectra. `measure.py` interpolates it in time |
| `wise_w1.csv` | AllWISE and NEOWISE single exposures in W1 |
| `field_stars.csv` | Every ZTF source within 60 arcsec, medians of 2018-19 and 2024-25 |
| `comparison_light.csv` | The same medians for quasars from SDSS DR16Q. `bright`: the 140 nearest to i = 16.77 at redshift 1.2 to 1.5. `faint`: i = 17.6 to 19.4 at redshift 1.1 to 1.53, picked to match other 3000 Å break quasars in redshift and brightness. Used when g and r both have at least 10 points in both windows: 112 and 156 quasars |
| `comparison_spectra.csv` | Median flux in three rest-frame windows in the first SDSS and the last DESI DR1 spectrum: the same two sets (74 and 133 usable), and quasars with broad Mg II absorption from Gibson et al. 2009 at redshift 1.05 to 1.6, without known break quasars (48 usable) |
| `extract.py` | How these tables were made from the raw data |

Windows in the rest frame (z = 1.353): 2250-2450, 3150-3350 and 3700-3900 Å. Break depth = -2.5 log10 (first / second).

## The same quantities from four analyses

| Quantity | This script | First analysis | Critic | Blind |
|---|---|---|---|---|
| Break depth 2000, 2010 | 0.67, 0.57 | 0.66, 0.58 | 0.67, 0.57 | other bands |
| Break depth October 2021 | 0.18, 0.17 | 0.18, 0.17 | 0.17, 0.16 | other bands |
| Light at 1700-2500 Å, 2021 / 2000 | 2.16, 2.12 | - | - | 2.04, 2.06 (tied to photometry) |
| Light at 3150-3900 Å, 2021 / 2000 | 1.08, 1.03 | - | - | 1.09, 1.07 (tied to photometry) |
| Change of g, 1999-2000 to 2025 | -1.00 | -1.00 | - | -1.01 |
| Change of i | -0.10 | -0.08 | - | -0.08 |
| Change of g minus r, 2018-19 to 2024-25 | -0.33 | -0.33 | - | -0.33 |
| Largest among comparison quasars | 0.30 of 268 | 0.26 of 270 | - | 0.26 of 111 |
| Mg II absorption quasars that changed as much | 4 of 48 | - | 3 of 48 | - |

The change in r is 0.35 to 0.44 mag, depending on the filter: the break lies inside r.

## Notes

- ZTF alerts agree with the ZTF light curves in the same exposures: -0.002 mag in g (298 exposures, scatter 0.015), 0.005 in r (67). They give the 2026 season, because our copy of the light curves ends in October 2025: g changed by -0.004 mag against 2025 (123 alerts), r by 0.002 (36).
- Random errors of the break depth are 0.002 to 0.005 mag. The real uncertainty is flux calibration: 95% of the ordinary quasars, which also flicker, changed by less than 0.15 (bright) or 0.17 mag (faint) between SDSS and DESI.
- The eBOSS spectrum of 2017 gives 0.48. Its g minus i colour is about 0.2 mag redder than ZTF measured eight months later, so no result on the page uses it.
- The 2010 BOSS spectrum has no photometry of the same month to test it. The Pan-STARRS mean of 2010 to 2014 agrees with little change up to then.
- DECam alone, in one camera, shows g 0.32 mag and i 0.13 mag brighter in 2018 than in 2013. Its zero points differ from Pan-STARRS by up to 0.1 mag, so it is not in the figure.
- "Light of an ordinary quasar" means the median break depth of the 74 bright comparison quasars in their DESI spectra, -0.49 (5 to 95%: -0.66 to -0.34).
- Dust test: a uniform screen in front of a steady source, laws of Pei (1992). A screen that covers the source only partly, or dust with a much steeper law, can fit the change and is not excluded. Nor is a source that faded by about 1.2 mag while the dust cleared.
- The narrow Mg II absorption at redshift 1.335 is present in every spectrum.
- The redshift 1.353 is from Hall et al. (2002), by comparison with the twin SDSS J0105-0033.
- An earlier version of this work claimed that 3000 Å break quasars change far more often than other quasars. It did not survive a fair comparison: equally red quasars with broad Mg II absorption change about as often. The claim was dropped.
