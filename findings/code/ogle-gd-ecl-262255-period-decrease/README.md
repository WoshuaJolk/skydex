# Measuring the period of OGLE-GD-ECL-262255 one year at a time

[Ludvig Flink](https://doi.org/10.5281/zenodo.25596448) reported the period decrease and the later timing discrepancy in December 2026. [His revision](https://doi.org/10.5281/zenodo.25666165) explains the sensitivity to timing windows and to which eclipse is matched. These fits use the same ATLAS measurements. They test whether we can see the change without matching the phase to an earlier eclipse or carrying cycle counts across years. This is a retrospective test of one selected system.

## Reproduce the numbers

From this folder run `python3 refit.py rebuilt.csv`. Compare the output file with `chart.csv`. The script prints additional diagnostics. It needs NumPy, SciPy and pandas. Tested with Python 3.12, NumPy 2.5.5, SciPy 1.18.1 and pandas 3.1.2. No network or earlier analysis code is needed. Use the last displayed decimal of a fit only to check reproduction. Minor numerical differences may occur across platforms.

To reconstruct the inputs, download [CS1_period_change_data_v1.zip](https://zenodo.org/records/25596448/files/CS1_period_change_data_v1.zip) and run `python3 extract.py CS1_period_change_data_v1.zip` in a separate directory with a copy of extract.py. It checks the archive digest and writes two tables. Keep the downloaded archive intact. No included program from the archive runs.

## Data credit and modifications

ATLAS observations from the University of Hawaiʻi project funded by NASA, via CATCH. Both input tables adapt photometry from Ludvig Flink (2026), [version 1](https://doi.org/10.5281/zenodo.25596448), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The new scripts convert selected arrays to CSV, change the aperture time origin, encode sparse regressors compactly and compute new period estimates. The binary and orbital scale come from [OGLE](https://www.astrouw.edu.pl/ogle/ogle4/OCVS/gd/ecl/) (Soszyński et al., [2026](https://arxiv.org/abs/2611.25024)) and [ESA Gaia DR3](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/358/veb). No endorsement by the original authors is implied.

- **atlas.csv** contains all 1,986 positive-weight rows of `in/atl_gls.npz`. The columns t, f, w and bandsite are Flink's ta (BJD minus 2450000), F (brightness), W (weight multiplying residuals) and B. The letters o and c denote orange and cyan, C and S the Chilean and South African sites. The two remaining columns compress N. Each active block contains z, its square and one of five season indicators. The extraction verifies this encoding. We fit those coefficients anew.
- **apertures.csv** retains dates, filter and site codes, width and the five brightness series of `in/atl_lc.npz`. We add 5197.5 days to t as in the archived b2.py. With each aperture and each site, filter and year, we retain groups with at least eight finite measurements and clip at four times 1.4826 MAD from the median. Fit an intercept, centered width clipped to ±1.5 and its square. Use inverse robust scale as the multiplier. These diagnostic fits use the same exposures with different extraction choices and cuts.
- **chart.csv** gives the arithmetic mean Julian year, period and its simulated standard deviation in seconds, reference period in seconds, exposure count and number of distinct integer BJDs. The comparison line samples the derivative of the phase model in Flink's revision. The reference parameters from eph.npz are P = 1.56751037655 d and dP/dt = −12.02354 s/yr at BJD 2458000. For an offset x in Julian years, the reference period in seconds is Pₛ / (1 − x (dP/dt) / Pₛ). This line is an extrapolation after 2023. It is not fitted to the plotted points.

## Yearly measurements

Use floor(2000 + (BJD − 2451545)/365.25) for year membership, covering 2022.036–2026.665. For each year separately minimize the sum of squared weighted residuals. We fit a sine and cosine at twice the orbital frequency together with the archive's nuisance columns. A singular-value decomposition removes the nuisance subspace from both data and basis. Scan 1.5675 days ±648 s in 4 s steps and refine the best peak by nonlinear least squares. Different years can choose unrelated phases. The similar eclipses make the double wave useful, but it cannot identify the deeper minimum on its own. The orbital interpretation uses the catalog identification. This targeted test does not search all frequencies.

The reported slope fits the five periods with equal weight per year at the mean observation dates. It is a descriptive average over the interval. A fitted constant period for each year need not equal the instantaneous period at that mean date.

## Errors and controls

- **Sampling scatter.** Use a wild bootstrap with independent random signs for each integer BJD within a year. Add the signed residuals to the fitted signal, search the full grid again, then interpolate each interior peak with a local parabola. Projecting the synthetic data onto the same nuisance-free bases accounts for refitting the nuisance terms. The 2,000 realizations give standard deviations of 28.88 s for the endpoint change and 6.38 s/yr for the slope. The additional SE entries printed for individual fits are local linearized day-cluster errors.
- **No periodic wave.** Flip the signs of whole days after removing nuisance terms alone. Repeat the annual frequency search. For each of the five years, 0 of 2,000 trials match that year's observed maximum improvement in weighted sum of squares. This checks periodicity in the selected interval only.
- **Continued early trend.** Instead inject Flink's earlier quadratic phase, fit a fresh amplitude and phase within each year and randomize the signs of residual blocks around that fit. Across all five years, 13 of 2,000 day-block realizations give slopes at or below −30.44 s/yr. Grouping by floor((BJD − 2450000)/7) within year gives 10 of 2,000. The early parameters are held fixed. These are conditional, one-sided diagnostics. They omit target and model selection, uncertainties in the earlier orbit, evolving eclipse shapes, residual blending and long-term instrumental changes. They do not give the probability of an astrophysical acceleration.

## What survives changes of method

| Analysis | Slope (s/yr) |
| --- | ---: |
| Five yearly periods | −30.4 ± 6.4 |
| Start in 2023 | −24.0 ± 9.3 |
| Start in 2024 | −23.3 ± 15.7 |
| Drop each year in turn | −33.9 to −24.0 |
| Archive seasons instead of Julian years | −30.2 |
| Four harmonics | −35.3 |
| Separate double waves by site and filter | −25.1 |
| Include two harmonics at the neighbor's period | −30.8 |
| Chile / South Africa | −34.7 / −17.9 |
| Orange / cyan | −34.7 / +89.5 |
| Square root of W as multiplier | −26.7 |
| Equal weights for every exposure | +35.8 |
| Equal weights after excluding the lowest 5%, 10%, 25% of W per year, site and filter | −28.4 / −27.3 / −25.8 |
| Simple aperture series y15, y20, y25, y30, y40 | −22.2 / −9.4 / +71.2 / +202.9 / +66.5 |

The orange observations supply 1,529 of 1,986 points. Cyan alone selects a different peak in 2025. Some aperture estimates also wander to the edge of the search or beyond it during local refinement. Treat these as failures to recover a stable sequence. Giving the weakest rows full weight especially destabilizes 2022 and 2023. The trimming experiments are retrospective sensitivity checks. Neither the individual year-to-year differences nor monotonicity in every subset are established.

The catalog neighbor [VSX 8853078](https://www.aavso.org/vsx/index.php?view=detail.top&oid=8853078), Gaia DR3 5859014894269900032, is about 6.1 arcsec north. We included sine and cosine terms at its 1.46653-day period and half that period. This tests leakage at a known frequency. It cannot isolate the source of all flux in this crowded field.

## A fit that connects the years

For comparison, a common quadratic phase fit has an effective slope of −25.64 s/yr with a local day-cluster error of 2.04 s/yr. At BJD 2460500 let u be elapsed days divided by trial period in days. Fit phase u − (dP/dt) u² / (2 × 86400 × 365.25) in cycles. Search the same period interval in 12 s steps and rates from −144 to +144 s/yr in 12 s/yr steps, then refine. Subsets start at that solution. Omitting one year gives −31.9 to −20.9 s/yr. Separate four-harmonic profiles per channel give −26.2 s/yr. This comparison imposes phase continuity and reuses the data. Its smaller formal error does not include model choice.

The 2024–26 subset alone has little power to distinguish rates. A discrete period drop can also produce a steep five-year slope. Further resolved measurements covering both minima and the full orbital cycle are needed to test persistence. No merger date or physical cause follows from these fits.

