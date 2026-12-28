# J1828+3236 | Reproduce the two-color comparison

Run `python3 findings/code/j1828-unequal-eclipses/check.py` with Python 3.11+, NumPy, SciPy, Astropy, Matplotlib and Pillow with WebP support. No network access is needed. The program prints the measurements and regenerates the four-panel plot. One small set of points lies outside the displayed magnitude limits.

## Inputs

The Gaia DR4 classifier lists Gaia DR4 4592199446865014912 as ECL with hybrid_frequency = 3.5394034 cycles/day. The DR4 positions of the target and control differ by 3.28 arcsec. To check the adopted frequency and positions, use the ESA Gaia Archive.

```sql
SELECT g.source_id,g.ra,g.dec,g.phot_g_mean_mag,g.phot_variable_best_class,c.hybrid_frequency
FROM gaiadr4.gaia_source AS g LEFT OUTER JOIN gaiadr4.vari_classifier_feature AS c
ON g.source_id=c.source_id
WHERE g.source_id IN (4592199446865014912,4592199442568797184)
```

The photometry is from the [IRSA ZTF light curve service](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves). The attached ztf.csv is a selection of public g and r epochs with catflags = 0, finite magnitude and positive reported magnitude error. HJD is in days. mag and magerr are in magnitudes. The object column gives the role of each source. The four ZTF OIDs are below.

| Role | Gaia DR4 | g | r |
| --- | --- | --- | --- |
| Target | 4592199446865014912 | 683105200025776 | 683205200048232 |
| Neighbor | 4592199442568797184 | 683105200025781 | 683205200043254 |

## Test design

Each band is median centered. For the equal-weight blind searches and regressions only, deviations are clipped to [−0.6,+0.8] mag. The blind frequency grid has step 0.08 divided by the time span in days. The highest peak is refined within one grid step.

Phase = ((HJD − 2459000) × 3.5394034 / 2 − 0.18) modulo 1. The common center was rounded from the minima of a shared folded profile using even harmonics. No per-filter phase shift is fitted. Raw median differences use windows centered on 0 and 0.5. Bootstrap intervals are conditional on this sample and phase choice. The time halves are split at each filter's median HJD. Points from one integer HJD day are resampled as a block.

The baseline fit uses six harmonics of the short frequency. The targeted fit adds one contrast term equal to +0.5 and −0.5 in the two windows and zero elsewhere. The alternative adds sine and cosine terms at six odd harmonics of the long cycle to the baseline. Positive BIC gain favors the added terms under a common independent Gaussian scatter approximation. Day-clustered standard errors on the contrast offer a separate check. The comparisons are descriptive and do not correct for selection from the parent search.

Data credits go to ESA Gaia and DPAC and to the Zwicky Transient Facility and its partners via NASA/IPAC IRSA.
