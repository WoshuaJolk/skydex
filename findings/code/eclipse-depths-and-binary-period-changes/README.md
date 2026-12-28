# How to reproduce the eclipse-depth comparison

Run the following from the Skydex repository root with Python 3.10 or later. The calculation uses only the standard library. It reads the attached tables, recombines the light curves of each target and prints the results, including the checks below.

```sh
python3 findings/code/eclipse-depths-and-binary-period-changes/verify.py
```

To redraw the figure, run `plot.py` in the same code directory with Matplotlib. The two counts printed below each group name refer to the first and second ZTF samples in that order.

To fit Skydex’s submission size limit, the twelve `ogle-*` and `gaia-*` comparison tables store identifiers as signed base-36 differences. Within each file, start at zero and add each `_delta36` value in order using Python’s `int(value, 36)`. Files ending in `-e.csv` contain group E and the others contain U. All measured values retain their original units and precision. The function `read` in `verify.py` restores the identifiers and group labels automatically. For example, run this in the code directory to export a table with full Gaia IDs.

```sh
python3 - <<'PY' > expanded.csv
import csv, sys
from verify import read
rows = list(read('gaia-e.csv'))
writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys())
writer.writeheader()
writer.writerows(rows)
PY
```

## What the test measures

The outcome is the fitted fractional rate of change in orbital period, in units of 10⁻⁸ per year. Positive values mean longer periods. Each target contributes one rate. The depth ratio is the smaller eclipse depth divided by the larger one, measured in the same passband. We used OGLE I-band depths for OGLE and Gaia DR4 G-band depths to group the Gaia and ZTF targets.

| Group | Period in days | Depth ratio |
|:--|:--|:--|
| E, nearly equal | 0.55 ≤ P < 0.85 | ≥ 0.90 |
| U, unequal | 0.40 ≤ P < 0.85 | 0.35 ≤ ratio < 0.60 |
| S, short-period control | 0.27 ≤ P < 0.40 | ≥ 0.80 |

The boundaries came from the OGLE bulge after a broader split had shown the pattern in both OGLE fields and Gaia. Those comparisons are exploratory. We fixed the ZTF estimator, groups, exclusions and decision rules before measuring the second sample. The primary test required the lower end of the two-sided 95% interval for E minus U to exceed zero. To describe opposite directions we also required the separate intervals for E and U to exclude zero on the expected sides. The control interval allows a modest offset. The intervals quantify sampling scatter conditional on these choices.

## ZTF targets and timings

We selected Gaia binaries north of −12° with 13.6 < G < 17.5, both eclipses deeper than 0.08 mag and no OGLE eclipsing match in our selection. We prioritized deep eclipses, brighter stars and short periods. In each group the score was (d₁ + d₂) / [0.012 × √(1 + 10^(0.8(G − 16.5))) × √P]. We took the top 3,000 E and 4,500 U targets and a random 1,000 of the top 20,000 S targets. The control draw used pandas seed 5 and the final shuffle used seed 11. The supplied target list defines the sample.

The first 3,000 and last 1,500 rows made up the first sample. Rows 3,001–7,000 made up the second. The two samples share no Gaia identifiers or retained ZTF light-curve identifiers. One of the second sample's light curves had been downloaded during a pilot. We found no previous rate for that target. Removing Gaia DR4 1970196331555058176 gave a gap of +21.37 ± 5.27 in 3,021 systems. The first sample gave +25.00 ± 4.94 in 3,455 systems. We kept the two estimates separate.

Of 4,000 requests in the second sample, all returned responses. For 118 targets no curve had 30 points, 393 more yielded no usable fit and 28 failed the uncertainty cut. No further rates were clipped. The final 3,461 include 439 controls. Of those 3,461 systems, 3,121 also occur in the Gaia rate analysis. The two instruments provide overlapping evidence.

### Repeat the measurements from the archive

`remeasure.py` reads cached JSON responses or retrieves missing targets from [SNAD DR24](https://db.ztf.snad.space/api/v3/help) with a 1.5 arcsecond search radius. It checks the new fits against the attached curves. The first run used SNAD's moving release alias on 27 December 2026. The pinned DR24 response for Gaia 1002425717412458496 matched all 968 saved points. The entire second sample used DR24 explicitly. To check one target, run these commands in the finding's code directory in an isolated Python 3.12 environment.

```sh
python3 -m pip install -r requirements.txt
python3 remeasure.py second dr24 --row 3001 --fetch
```

Omit the row option for the whole second sample. Substitute `first` to check the earlier sample. Omit the fetch option when the cache is complete. Cache filenames are Gaia DR4 source IDs followed by `.json.gz`. The check compares each target and passband with a relative tolerance of 10⁻⁶ and an absolute tolerance of 0.0001 rate units. A full second-sample run against the archived responses recovered all 8,607 curve fits.

The mirror's time field is already heliocentric. We applied the Sun-to-barycentre correction once. We timed g and r curves separately with at least 80 observations, at least four seasons spanning 3.4 years, and residual scatter below 75% of the original scatter. The templates used up to five harmonics for E and S and eight for U. Seasonal shift errors had to be below 0.05 cycle. We added 0.001 cycle in quadrature and fitted a quadratic to the shifts. For quadratic coefficient c₂ in cycles per year squared, the fractional rate is 2c₂P/365.25 with P in days. We multiplied formal errors by √χ²ᵣ when χ²ᵣ exceeded one.

We combined curves by inverse variance. For target rate x and uncertainty e, retain e < 600 and |x| < 2,000 + 3e. Weight each accepted system by 1/(e² + 150²). If the normalized weights are w, the standard error of mean m is √Σ[w(x − m)]². Combine disjoint group errors in quadrature and use ±1.96 standard errors for the intervals. The uncertainty excludes shared model bias.

### Reading the files and checking filter agreement

In `catalog.csv`, preserve all identifiers as text. The row number links the sample, input and per-curve tables. Y means retained, C means no 30-point curve, F means no valid fit, E means excluded by error and R means clipped by rate. The input tables preserve the original period, depth ratio and coordinates. Each fit row is a separate light curve. A band may occur more than once. Of the 3,907 usable first-sample stars, 3,590 had fits in both filters. The corresponding second-sample count was 3,193 of 3,461.

For the first-sample filter diagnostic we used the lowest-error fit per band before cuts on combined rates. With only |xᵣ| > 100, signs agreed in **1,013 of 1,221** systems. Requiring both errors below 150, |xᵣ| > 4eᵣ and |xᵣ| < 5,000 raised agreement to **266 of 269**. The latter fraction describes high-confidence cases. The equivalent second-sample counts are 848 of 1,015 and 241 of 241.

## OGLE and Gaia checks

These are supporting comparisons. Their attached tables start at fitted rates, while the ZTF code also supports remeasurement from photometry. The values below give E minus U with one standard error. The last column groups nearby systems to check sensitivity to shared errors.

| Sample | Difference | Sky-cell error |
|:--|--:|--:|
| OGLE bulge | +24.03 ± 1.48 | 1.83 |
| OGLE disk | +28.82 ± 1.66 | 1.66 |
| Gaia without an OGLE eclipsing match | +18.47 ± 4.02 | 4.10 |
| First ZTF sample | +25.00 ± 4.94 | 5.01 |
| Second ZTF sample | +21.38 ± 5.27 | 5.29 |

For this check we used the same 2° by 2° equatorial coordinate grid for all five samples. Sum the E residual contributions w(x − m) minus the U contributions within each cell, square these cell sums, add them, multiply by K/(K − 1) for K occupied cells and take the square root. The tile number is 100 × floor(RA/2) + floor((Dec + 90)/2) in degrees. The original Gaia diagnostic used a separate Galactic grid. The table gives the uniform-grid recalculation.

### OGLE

We used [OGLE I-band photometry](https://arxiv.org/abs/2611.25024) from 2001–2024 in the bulge and 2010–2024 in the disk. Bulge fits required eight seasons spanning at least 17 years. Disk fits required five spanning nine. We retained errors below 150, clipped at |x| ≥ 2,000 + 5e and used a weight floor of 100 instead of 150. The same clipping and weight floor apply to Gaia.

The `ogle-*` files separate fields, groups and the shorter U periods outside the shared range. Prepend OGLE-BLG-ECL- or OGLE-GD-ECL- to the six-digit index. Group and regularity flags were set before rounding. The regular flag means reduced χ² < 2 at full precision. Contact is the catalogue classification. The bins are floor((P − 0.55)/0.05), floor(I magnitude) and floor(10 × deeper eclipse depth in mag).

Across the six shared period bins we weighted each bin by its smaller group count. The gaps were +25.97 ± 1.53 in the bulge and +28.76 ± 1.79 in the disk. OGLE classified 4,027 of 6,857 bulge E systems as contact, compared with 13 of 16,502 U systems. In the disk those counts were 4,433 of 5,553 and 213 of 13,798. Restricting to non-contact stars and also matching brightness and deeper eclipse depth left **+16.07 ± 2.59** in the bulge and **+5.37 ± 4.42** in the disk. We retained cells with at least five systems per group and summed the within-cell variances with squared normalized bin weights. This exploratory restriction changes the population and reduces precision.

In the bulge, 1,180 of 16,502 U systems with |x| > 100 supplied 82% of the signed weighted sum. E systems with regular timings averaged +32.2 units, while those with irregular timings averaged −10.7. Neither result supports predicting a system's future from eclipse depth alone.

### Gaia

The [Gaia archive](https://gea.esac.esa.int/archive/) tables for eclipsing binaries shared 1,555,288 exact source identifiers. We excluded 198 lacking DR4 positions, leaving 1,555,090. This is an identifier join. [ESA's crossmatch documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_cross_match/ssec_dm_dr3_neighbourhood.html) explains why some sources change identifiers. We used DR4 periods from 0.27 to <1 day, positive depths, reference times more than 0.8 years apart and quadrature relative frequency errors below 3 × 10⁻⁵. Frequencies had to agree within 1% after allowing half or double periods.

For matching factor k in {0.5, 1, 2}, the rate proxy is −10⁸(f₄/(kf₃) − 1)/Δt with Δt in years. We divided the combined relative error by Δt and scaled it by 10⁸, retaining values below 3,000. The releases share observations. The [model reference times](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_variability_tables/ssec_dm_vari_eclipsing_binary.html) need not be the effective epochs of the fitted frequencies. With equal weights the E mean falls to +3.83 ± 6.06.

Of 874,543 retained Gaia estimates, 341,123 had a match in the OGLE eclipsing collection, including the Magellanic Clouds. We assigned each OGLE system its nearest Gaia candidate within 1.2 arcseconds. The remaining 533,420 have no assigned match. They can still lie in the OGLE footprint. The release counts are by DR4 identifier range. The Gaia comparison files contain only unmatched E and U rows. U files begin at 0.40, 0.45, 0.50, 0.55 and 0.65 days and end at the next boundary or 0.85 days.

For a separate same-star check, `paired.csv` contains 748 E systems with Gaia errors from 800 to below 3,000 and OGLE rates. We required period agreement within 0.6% allowing factors of two and applied both clipping rules. On the same **747** systems, Gaia minus OGLE was **−23.4 ± 38.7** with the survey weights and **−14.5 ± 47.6** with equal weights. We subtracted the two weighted residual contributions for each star before summing their squares. There is no clear discrepancy here.

## Related work and data credits

[Hong et al.](https://arxiv.org/abs/2202.07852) studied period changes in OGLE contact binaries. [Kouzuma](https://arxiv.org/abs/2511.13617) analyzed binaries selected for monotonic changes. [Awiphan et al.](https://arxiv.org/abs/2612.28395) studied contact and cyclic timing variations. [Colegrove's Skydex search](https://skydex.org/no-coming-star-merger-in-376395-pairs) asked whether individual binaries show accelerating shrinkage. Our result is a comparison of group means. It establishes neither a cause nor a merger forecast.

We thank the [OGLE team](https://ogle.astrouw.edu.pl/) and use ESA Gaia mission data processed by the [Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium), supported by national institutions participating in the Gaia Multilateral Agreement. The ZTF observations were obtained with the Samuel Oschin Telescope at Palomar Observatory. We acknowledge the National Science Foundation, the ZTF partnership, Caltech Optical Observatories, IPAC and the [NASA/IPAC Infrared Science Archive](https://irsa.ipac.caltech.edu/Missions/ztf.html). Photometry was retrieved via [SNAD](https://arxiv.org/abs/2211.07605).
