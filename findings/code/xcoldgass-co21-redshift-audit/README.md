# xCOLD GASS CO(2–1) redshift audit

The main finding is an exact numerical identity in a public table. It does not depend on choosing a spectroscopic center. The profile measurements illustrate the consequences of using that field as an independent velocity.

## Reproducing the audit

Run in a clean directory containing these Python files, with Python 3.12, NumPy, SciPy, pandas, Astropy and Matplotlib installed.

```sh
python3 audit.py --fetch
python3 figure.py
```

The scripts read the public [IRAM LP008 release](https://www.iram.fr/ILPA/LP008/) and the [IOP catalog archive](https://content.cld.iop.org/journals/0067-0049/233/2/22/revision1/apjsaa97e0.tar.gz). The first command checks file digests and saves inputs in `xcold_inputs/` and results in `xcold_results/`. The figure script writes `audit.png` there. For an offline run pass `--data DIRECTORY` with the three original IRAM files and the IOP archive named `publisher.tar.gz`. Use `--out DIRECTORY` for a different output folder. The compressed and transparently decompressed IRAM tar files both work.

The bundled `velocity_check.csv` is a derived audit trail sorted by GASS ID. It covers 336 galaxies with spectra in CO(2–1). The 196 without this observation are excluded. The archive row names use the GASS number because some other identifiers differ between the publisher and IRAM tables. For the earlier UCL/IRAM cross-check we compared [UCL](http://www.star.ucl.ac.uk/xCOLDGASS/data.html) to the IRAM copies. Their catalog bytes are identical. All 868 spectral files in each of the ASCII and FITS archives have identical member contents across the two sites. These mirrors represent the same observations.

## Reading the results

- `backend21` comes from the spectrum's BACKEND header. This is a spectrometer designation. The EMIR receiver and IRAM telescope are common to both samples.
- `flag21` uses the catalog detection flag. 1 means detected and 2 means undetected. `equal21` is exact floating-point equality between Z_CO21 and Z_SDSS, with no tolerance. Z_SDSS uses a FITS double, Z_CO21 a single float. Comparing the decoded numbers avoids byte-width confusion.
- `selected` marks the 73 quality pairs used in the figure and offset checks. The 103 and 88 detection counts include all flagged rows. GASS 8096 carries both detection flags but has zero Z_CO and zero SN_CO21. It contributes no quality pair and is excluded from the 332 positive CO(1–0) verification redshifts. GASS 114137 has nonfinite CO(1–0) channels. Its valid CO(2–1) measurement contributes to the 25 FTS comparisons. The optional correlation using both remeasured edges has 24 FTS pairs.
- All velocity columns are heliocentric optical-definition differences, c times the redshift difference from SDSS in km/s. They are not rest-frame internal velocities. `vcat` denotes catalog values, `edge` a half-height midpoint, `moment` a first moment. `10` and `21` specify the transition. Empty fields indicate unavailable measurements. Outside the quality sample, estimator output can be unreliable.
- `profiles.csv` records every spectral file, `paired.csv` all observations of CO(2–1), and `high_quality.csv` only the quality pairs. `summary.json` gives interval estimates and estimator changes. `injections.csv` records the tests described below.

## Checks and limitations

1. The FITS row check uses fixed offsets specific to this release. Astropy and the independent decoder agree. In the 532-row publisher and IRAM tables, all 11 fields used for the catalog and quality comparison agree when indexed by GASS ID. Positions in the spectrum headers agree with IRAM catalog positions to 0.018 arcsec. Velocity and frequency columns agree to 0.044 km/s at rest frequencies 115.2712018 and 230.538 GHz. The ASCII and FITS axes agree within 0.051 km/s.
2. The SDSS redshifts of all 202 WILMA targets fall on a five-decimal grid after conversion to single precision. None of the 134 FTS optical redshifts do. For WILMA a full grid interval corresponds to about 3 km/s. The unchanged values include all 43 detections with integrated CO(2–1) signal-to-noise ≥10. The count of 8 accidental matches uses all ordered pairs of *different* WILMA detected galaxies. It measures repeated values in the catalog. It cannot model the true gas–optical redshift correlation of an individual galaxy.
3. The [release paper](https://arxiv.org/abs/1710.02157) and [data dictionary](https://www.iram.fr/ILPA/LP008/xCOLDGASS_README.txt) describe the field as a line measurement. The paper's third example, GASS 11956, has no CO(1–0) detection. Its [CO(2–1) plot](https://arxiv.org/pdf/1710.02157#page=21) shows a small blueward displacement from the optical reference. Our midpoint gives −24.7 km/s, while the catalog difference is zero. This lower-quality example lies outside our 73 pairs. We do not treat markers repeated across the two CO panels as independent fits.
4. The velocity estimators use the **published width** as a scale and SDSS as the initial search position. Smooth with a Gaussian of standard deviation 1.25 channels. On each side inside 0.85 full widths, use the peak on that side and interpolate at the first outward half-height crossing. The independent first moment integrates the unsmoothed spectrum out to 0.70 full widths on both sides using fractional end bins. Negative channels are retained. The script also tests smoothing widths 0.8 and 1.8 channels and integration limits 0.60 and 0.85 full widths. Seven WILMA and zero FTS quality pairs have offsets beyond 20 km/s to the same side in all six tests. This threshold is descriptive and was inspected after fitting. Percentile intervals use 10,000 bootstrap draws of galaxies within each sample. The audit was prompted by an unexpected pattern in an earlier gas-profile investigation.
5. Injections add centered and shifted symmetric lines to contiguous off-line noise segments measured beyond 1.6 full widths in each spectrum. Segments can overlap. These are sensitivity checks, not independent trials. For GASS 25327 the central 95% of recovered zero-shift midpoints lies from −4.2 to +8.8 km/s for a Gaussian and −0.8 to +1.2 km/s for a two-horn profile. The actual profile is asymmetric. These ranges cannot be used as its physical velocity uncertainty.
6. Neither estimator replaces the original survey fits. A paired sign test of whether the CO(1–0) catalog value improves the WILMA midpoint comparison gives 27/48 wins (two-sided p = 0.47). Among 13 WILMA quality pairs with APEX detections the median absolute difference to APEX is 44.0 km/s for our midpoint and 21.3 km/s for the catalog. APEX samples a different beam. This cross-check cautions against treating any of the fitted midpoints as ground truth. No claim is made about errors in integrated flux, physical gas motions or a specific software defect.

This work made use of the xCOLDGASS IRAM-30m legacy survey (Saintonge et al. 2011, 2017).
