# Which correction reproduces each table?

From here, `python3 check.py` needs only numpy and pandas. It verifies the override exception, rounding test, chart inputs, radio velocities, light curve differences and principal expansion sensitivities from the attached tables. For a full rerun, place the public inputs from inputs.csv under their given names in a directory called raw and use a new working directory below this one.

```
mkdir rerun
cd rerun
OPENBLAS_NUM_THREADS=1 python3 ../derive.py ../raw
cp ../check.py .
python3 check.py
```

Tested with Python 3.12, numpy 2.3.5, pandas 2.2.3, scipy 1.17.0, astropy 7.2.0, sncosmo 2.13.4, extinction 0.4.10 and h5py. All inputs are checked by SHA-256. The script reads only the named permutation CSV in order.zip. Group velocities are in km/s. Redshifts are dimensionless. Treat identifiers as text. This analysis is exploratory. A second Codex agent independently reconstructed the joins, group and calibrator checks and a differential light curve fit.

## Redshifts

Use the [Pantheon+ and SH0ES release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8). File paths and URLs are in inputs.csv. The distance and override files entered the repository in July 2022, the auxiliary table in October. Each is a distinct data product. See [Carr et al.](https://arxiv.org/abs/2112.01471), especially Table 2, and the discussion of alternatives in [Peterson et al.](https://arxiv.org/abs/2110.03487) and [their later work](https://arxiv.org/abs/2408.14560).

- Strip surrounding spaces on SNID, then join all 2,287 auxiliary rows to the 2,333 CMB and velocity overrides. These are identifier counts, not necessarily distinct explosions. All except SN 1981B match the listed group CMB redshift where present, otherwise the individual one, to 0.000001. Every final distance row matches its own override within printing precision.
- All 1,701 light curves have override IDs. To identify group membership for the 22 distance IDs missing from the auxiliary file, match the nearest auxiliary supernova within 2 arcsec. The next nearest is over 35 arcsec away. Two group aliases enter, 2008fv_comb to 2008fv and 2012bh to 370356. Repeat observations share a redshift. The 132 group-associated IDs contribute 188 rows.
- Infer the implied correction in km/s as 299792.458 × [(1 + zcmb_group)/(1 + zHD_group) − 1]. This is the catalogue's low-velocity convention. Compare using forward interval overlap for ±0.0000005 in group CMB redshift, ±0.000005 in expansion redshift and ±0.5 km/s in the proposed velocity. All 132 are consistent with PV. The largest absolute residual is 1.85 km/s. Only 66 are consistent with PV_group. These subsets overlap. This tests how columns were combined, not the accuracy of the underlying velocities. The final file VPEC matches PV_group within 0.5 km/s. Chart values for the final file use its higher precision VPEC override, one point per auxiliary ID.
- Expansion redshifts in the two tables differ by more than 0.000011 for 94/188 rows (63 IDs), including 16 of 31 grouped rows in the flagged Hubble-flow sample. The example 2009fv has PV = +473 and PV_group = −104. Its two rows are outside that flagged sample. See linked.csv, whose row numbers are zero based. Column alternative means the auxiliary zHD_group.

## Size of the effect

Illustrative generalized least squares with flat matter density 0.30 and a cosmological constant. Regress m_b_corr minus a reference modulus on an intercept and an indicator for non-calibrators. The latter coefficient b gives H = 70 × 10^(−b/5) km/s/Mpc. Use CEPH_DIST for calibrators, following the [released likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/main/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py). For the others use the flat luminosity distance with integral to zHD and prefactor (1 + zHEL)c/70. Substitute only the group expansion redshift and hold all other columns fixed. The main fit uses IS_CALIBRATOR or USED_IN_SH0ES_HF. The wide fit uses calibrators or zHD above 0.01. The absolute fits are illustrative. No cosmological marginalization, selection refit or recalculation of the covariance.

In sensitivity.csv the last five columns are changes from baseline in km/s/Mpc. groups_cut reapplies the 0.0233 lower threshold to already selected flow rows after the substitution. This drops two 2009cz observations. It does not reselect the survey. Use the full statistical and systematic covariance symmetrized in release order. Repeat with the proposed permutation supplied by [Joel Meyers in issue 17](https://github.com/PantheonPlusSH0ES/DataRelease/issues/17) and with only the released diagonal. These are stress tests. The permutation shifts the baseline itself, but the main change from swapping redshifts remains −0.019 to three decimals. In influence.csv, weight maps the main sample residual to b, and delta gives the change in the residual. The small result once averaged does not bound individual distance shifts.

## SN 1981B

The [photometry header](https://github.com/PantheonPlusSH0ES/DataRelease/blob/main/Pantheon%2B_Data/1_DATA/photometry/PS1s_LOWZ_JRK07_NOCFA_DS15/LOWZ_JRK07_1981B.DAT) gives heliocentric 0.006011 and CMB 0.0071566. A replacement CMB redshift of 0.003502 propagates to the distance table, where zHEL is 0.00236 and zHD is 0.00317. Compare optical-convention cz with the nearest [ALFALFA](https://doi.org/10.3847/1538-4357/aac956) and [FASHI DR2](https://arxiv.org/abs/2606.31539) H I detections around NGC 4536 at 188.61271°, +2.18814°. Both lie within 13 arcsec. The next nearest in each catalogue is beyond 8 arcmin. These check the galaxy's velocity. The provenance of the replacement, possibly intentional, is unresolved.

The light curve test compares two assumed heliocentric redshifts on identical photometry. It does not establish which was used for the published light curve fit. Use released B21 SALT2 model 000, Land2 throughput and BD17 primary magnitudes. Apply observer-frame Fitzpatrick (1999) extinction with E(B−V) = 0.015715 and R_V = 3.1. Use photon weighting, observer time and wavelength divided by (1+z) in the source model, and flux density scaled by 1/(1+z). Vary peak time, amplitude, shape and color. The standardized quantity −2.5 log10(x0) + 0.148 x1 − 3.09 color is compared only in differences. Constants including the model's 0.27 magnitude normalization cancel.

The illustrative choice uses 45 BVR observations before day 45 after MJD 44672.6, with 2.5% fractional uncertainty added in quadrature. Alternate bands, weights, time cut and floor are shown, including a nonstandard energy weighting for comparison. BV alone gives +0.0041 and UBVR +0.0248 magnitude. Band choice matters more than the floor. This simple fit omits the full training and bias corrections. Only a dedicated pipeline rerun could establish a published brightness change.

Data credit to the constituent surveys and Pantheon+ team including [Scolnic et al.](https://arxiv.org/abs/2112.03863), [Brout et al. on calibration](https://arxiv.org/abs/2112.03864), [Brout et al.](https://arxiv.org/abs/2202.04077), the SH0ES team [Riess et al.](https://arxiv.org/abs/2112.04510), Arecibo and the ALFALFA team led by Haynes and Giovanelli, FAST and Zhang et al., and the SNCosmo developers.
