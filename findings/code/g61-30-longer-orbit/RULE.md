# Rule of the test, written and saved before the position values were opened

This is the rule as written, with wording shortened. At that point the along-scan positions had not been loaded. The control used only times, scan angles, parallax factors, position errors and used-flags.

## Data
- Unused: Gaia DR4 epoch astrometry: 62 usable transits, 547 CCD points, BJD 2457043.9 to 2458839.7.
- Not used to decide: 54 published velocities and 20 Gaia DR4 velocities, which had been seen. They fix the predictions.

## The two predictions (velocity elements, held fixed in the test)
| | P (d) | T (JD) | e | omega (deg) | K (km/s) |
|---|---|---|---|---|---|
| Listed (Latham et al. 2002) | 2310.3 +- 4.1 | 2450906.6 +- 2.1 | 0.860 +- 0.010 | 54.4 +- 3.0 | 8.08 +- 0.32 |
| Longer (published + DR4 velocities) | 5288 +- 340 | 2450904.6 +- 1.1 | 0.927 +- 0.005 | 49.8 +- 2.0 | 8.04 +- 0.24 |

## Fit
For each orbit, seven free numbers: position (2), proper motion (2), parallax, node, inclination. The orbit size is K P sqrt(1-e^2) / (2 pi sin i), times the fitted parallax. The companion is taken to give no light. Epoch J2017.5. CCD points flagged used_by_agis_al are averaged to one point per transit with weights 1/error^2 (points with absolute value above 1e6 mas dropped); the point error is the combined error with 0.05 mas added in quadrature.

## Pass line (rules.json)
N = number of transit points; chi2L longer orbit, chi2S listed orbit.
- Longer orbit: chi2S - chi2L >= 1000, and chi2S >= 2 chi2L, and chi2L/N <= 100.
- Listed orbit: the same with L and S exchanged.
- Otherwise no answer.

The ceiling of 100 per point is loose because the velocity elements are held fixed: made-up stars on the listed orbit, with its published errors, reach chi2/N of 12.8 (median) and 78 (95th percentile).

## Control (200 random tilts and nodes per orbit, elements drawn within their errors)
| made-up truth | right | wrong | no answer |
|---|---|---|---|
| longer | 100% | 0% | 0% |
| listed | 97% | 0% | 3% |

Same counts with the noise tripled. Required: right >= 90%, wrong < 5%. The thresholds 1000 and 100 were chosen from this made-up data.

A pass says that the DR4 positions fit the longer velocity orbit far better than the listed one. It does not measure the period, which is not free in the test.
