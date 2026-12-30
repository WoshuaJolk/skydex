# Checking the inner orbit of TYC 4192-1243-1

Gaia DR4 1629472560168891520 · TIC 199571279 · 29 December 2026

## Run locally

Use Python 3.12 with NumPy, SciPy, pandas and Matplotlib. Tested with 2.5.5, 1.18.1, 3.1.2 and 3.11.2 respectively. From this directory, run the following commands in order. The computation needs no network access. It replaces the local results file and writes the plot in the current directory.

```sh
python3 check.py
python3 figure.py
```

The main script reads the input files next to itself and writes results.json in the working directory. Run from this directory for figure.py to see regenerated results. Small changes in local optimizers can change the fitted last digits. Periods are in days, radial velocities in km/s, angular displacements in mas and inclinations in degrees.

## Inputs from ESA Gaia DR4

Retrieved 29 December 2026. Use the [Gaia Archive](https://gea.esac.esa.int/archive/) or its [TAP service](https://gea.esac.esa.int/tap-server/tap). Export each result as CSV in the order multi.csv, sb.csv, validation.csv, orbits.csv.

```sql
SELECT * FROM gaiadr4.nss_multiple_orbits WHERE source_id=1629472560168891520

SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=1629472560168891520

SELECT * FROM gaiadr4.nss_orbital_alternative_validation_criteria_k2_a0 WHERE source_id=1629472560168891520

SELECT source_id, period, period2, inclination, inclination2, pos_ascending_node, pos_ascending_node2, semi_major_axis, semi_major_axis_error, semi_major_axis2, semi_major_axis2_error, astrometric_jitter, rv_used FROM gaiadr4.nss_multiple_orbits WHERE solution_type='OrbitalAlternativeMultiple'
```

The SB1 row gives 5.340804 ± 0.000439 d. For the multiple solution, orbit 1 is outer and orbit 2 is inner. The source passes the strict validation cut. Summing bins 91–180 of its [180-bin distribution](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_performance_verification/ssec_dm_nss_orbital_alternative_validation_criteria_k2_a0.html) gives 99.96% of the normalized mass above 90°. This is strong evidence conditional on that orbit. It does not compare alternative periods.

To rebuild positions.csv and velocity.csv, save the three original DataLink ZIP files in the working directory using the names below. Run `python3 reduce.py` there. The archives are unnecessary for the supplied tables.

- [EPOCH_ASTROMETRY.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=1629472560168891520&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)
- [EPOCH_PARAMETERS_RVS_SINGLE.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&ID=1629472560168891520&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)
- [EPOCH_FLAGS_NSS.zip](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_FLAGS_NSS&ID=1629472560168891520&RELEASE=Gaia%20DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&USE_ZIP_ALWAYS=true)

Observation times include the barycentric correction and are in days relative to J2017.5 (TCB). The velocity table retains all 30 valid transits. Epoch flags identify 27 inputs to the single-lined fit and zero velocities used in the multiple solution. The remaining three have outlier status 8. Their residuals are a retrospective check only.

For positions, NSS uses the published multiple-orbit mask (473 CCD measurements in 61 visits). AGIS uses the astrometric global solution mask, removing deviations from each transit median of at least four formal CCD errors (618 in 70 visits). The sets overlap and are fitted separately. Each row gives the transit ID, selection, time, inverse-variance mean along-scan coordinate, formal error of the mean, scan angle in radians, parallax factor, CCD count and processing flags. Weights assume independent errors. Differences in correlated errors or calibration may matter. The two samples have different masks as well as different visit counts.

## Tests and limitations

1. **Velocities.** Search 20,001 frequencies uniform from 0.02 to 1 cycle/day and refine the best circular fit. Repeat before and after J2017.5 and with all 30 velocities. At each frequency fit a constant and both quadratures of each orbit with inverse-variance weights. Fix the outer period, eccentricity and periastron epoch to Gaia's multiple solution. The two halves share this constraint. Use the two candidate periods to seed local eccentric fits within ±0.00345 d of 5.3417 and 5.658438 d. Try 16 combinations of eccentricity and phase. The long-period fit reaches the eccentricity bound of 0.85. Allowing the outer period (105–111 d), eccentricity (0–0.65) and epoch to vary leaves a large residual gap. The reported RMS is unweighted. No formal detection significance is inferred from these local searches.
2. **Positions.** Fit position, parallax, proper motion and two sets of Thiele–Innes constants linearly. Optimize eccentricities, epochs and periods locally (inner ±0.006 d, outer 106–110 d). For fixed_short, fix only the inner period to the 27-velocity estimate. The geometry array gives inner and outer inclinations, then both relative inclinations in increasing order. The free short and long solutions have equal parameter counts. At the fixed velocity period the NSS χ² is 56.43. The catalog-period fit recovers 47.29 and both published angles. Compare periods within each selection only.
3. **Sampling.** Inject only the fitted short-period inner displacement at the observed times and scan angles, without noise. After projecting out the five astrometric terms and the fitted outer basis, measure the fractional reduction in weighted residual sum of squares from a circular inner model on 321 periods spanning 5.62–5.70 d. For NSS, 5.65675 d recovers 90.0% with apparent inner inclination 159°. This targeted experiment was designed after seeing the two periods. It gives no false-alarm rate or probability of a wrong catalog solution.
4. **Joint fit.** Fit both eccentric Keplerians at the short-period solution with shared elements, fitted parallax and angular axes, and eight starting geometries. Tie the velocity amplitudes to projected orbital sizes. A factor of 1 means the photocenter follows the measured primary. Scaling only the inner or only the outer photocenter orbit to 70% of that primary’s orbit gives 5.85° and 3.25° respectively, versus 2.29° at unity. These illustrative cases do not cover all light ratios, line blending, additional bodies or orbital perturbations. They give no confidence interval. Independent spectroscopy would help check which component supplies the signal.
5. **Catalog.** Use both semimajor axes above 10 times their errors, astrometric jitter below 0.05 mas and period ratio above 10. For each node choice evaluate cos Φ = cos i₁ cos i₂ + sin i₁ sin i₂ cos ΔΩ, adding 180° to ΔΩ for the alternate branch. The [Gaia flag definition](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_multiple_orbits.html) is important here. Within the 298 records flagged 3, 129 pass Φ < 15° for at least one choice, 124 for the listed choice and zero for both. Pair all 298 inner orbits with all 298 outer orbits using listed nodes. The fraction below 15° (2,994/88,804) is the exact mean under random permutation, including self-matches. The comparison preserves the catalog node ranges and marginal distributions but ignores selection correlations and orbital uncertainties. It cannot establish a physical coplanarity fraction.

Data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). DPAC funding comes from national institutions participating in the Gaia Multilateral Agreement.
