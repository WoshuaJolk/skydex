# TIC 165793290 • Discovery #20 • technical notes

Saurabh Prakash, Independent Researcher • GitHub @lightninGod100 • 2027-01-01 • v1.0

## Read this first

**This is a provisional hierarchical triple candidate. The sampling has `converged: false`.**

- 16 of 20 parameters pass cross-ensemble R-hat < 1.05. Four correlated parameters along the outer-orbit ridge do not: `P_out = 1.28`, `e_out = 1.23`, `M_C = 1.19` and `P_in = 1.14`.
- **R-hat definition.** Drop the first third of each run. At every saved step, average the 48 walkers of an ensemble. Treat the two resulting series as two chains, without splitting them or ranking the values, and compute the Gelman-Rubin R-hat, sqrt((n−1)/n + var(chain means)/mean(within-chain variance)). This is `cross_ensemble_rhat` in diagnostics.json and `cross_rhat` in agreement.csv.
- That is the more lenient of our checks. Split R-hat over the walkers inside one ensemble exceeds 1.05 for 12 of 20 parameters in ensemble 0 (largest 1.33, `P_out`) and 6 of 20 in ensemble 1 (largest 1.28, mutual inclination). The retained 6,670 steps are only 25 autocorrelation times for the slowest parameter, against a target of 50.
- The outer period is a broad curved ridge with a tail over about 2,130–4,850 d. The refined draws themselves run from 2,112 to 4,823 d, and 4.7% lie above 3,500 d.
- The draws touch prior boundaries slightly. `M_A` comes near its 1.25 solar-mass limit in about 0.1% of draws (0.08% above 1.24). `M_B` reaches 0.080 (limit 0.08) and `i_in` reaches 77.0° and 102.9° (limits 77° and 103°).
- Use `rebound==4.4.10` and `emcee==3.1.6`. REBOUND 5 removed the integrator interface used here.

## Observations

**TESS.** 162 mid-eclipse times, 83 primary and 79 secondary, from TESS-SPOC PDCSAP light curves in 11 sectors (15, 16, 22, 23, 24, 49, 50, 51, 76, 77, 78; BTJD 1712.7–3450). Halfcycle 0 is the first primary and odd numbers are secondaries. BTJD is BJD (TDB) minus 2457000. Median depths are 35.3% and 10.4%. In the 65 orbits where both eclipses were measured, their timing offsets correlate at r = 0.997, so both eclipses shift together.

**Gaia astrometry.** 79 DR4 transits of source 1603058197763982976 with at least three CCDs accepted by AGIS. Each position is the median along-scan value, with the median formal error divided by sqrt(number of CCDs) and a fitted extra noise term. Times have the barycentric correction and the TCB to TDB conversion.

**Gaia velocities.** The 48 valid RVS visits never entered the fit. They are used only in the check below.

## Model

Three Newtonian point masses, in Jacobi elements at the first primary eclipse, with axes north, east and away from the observer. REBOUND WHFast steps at P_in/12 with an 11th-order corrector. Against IAS15, three forecast eclipses between 2027 and 2029 agree to better than 0.0001 s. Mid-eclipse is the projected minimum separation plus the light delay of the inner pair. Position, proper motion, parallax and one Gaussian timing shift per sector are integrated out.

Not modeled: tides, relativity, starspots, eclipse depths and the full light curve. The inner e sin ω is fixed at zero. Star masses rest mostly on broad dwarf priors, 0.74 ± 0.18 and 0.43 ± 0.18 solar masses, so M_C depends on them too. The third star's share of the G light has a loose prior (±0.16) around a mass-to-the-fourth rule. No long-term stability test was made.

## Refined solution

Two independent ensembles of 48 walkers ran 10,000 steps each, from separate starts below and above 2,505 d. No draw was cut by period or posterior. Intervals are 16th–84th percentiles of the 128,064 pooled, correlated rows. They describe an unconverged sample.

|Quantity|Ensemble 0|Ensemble 1|Pooled median [16%, 84%]|R-hat|
|---|---:|---:|---:|---:|
|P_out (d)|2405.5|2398.6|2402 [2271, 2821]|1.28|
|e_out|0.533|0.531|0.532 [0.506, 0.565]|1.23|
|M_C (solar)|0.445|0.440|0.442 [0.387, 0.502]|1.19|
|P_in (d)|2.410268|2.410268|2.410268 [2.410261, 2.410271]|1.14|
|i_out (deg)|95.7|95.6|95.6 [94.4, 96.8]|1.04|
|M_A (solar)|0.814|0.805|0.809 [0.654, 0.972]|1.02|
|M_B (solar)|0.429|0.430|0.430 [0.287, 0.575]|1.00|
|Third light in G|0.084|0.084|0.084 [0.074, 0.094]|1.00|
|Mutual inclination (deg)|28.0|28.5|28 [12, 60]|1.02|

The mutual inclination is poorly known and about 5% of draws are retrograde (above 90°).

## ln L and ln P are different numbers

`ln L` is the timing plus sky likelihood after integrating the nuisance terms. `ln P` adds the log priors and is what the sampler used. Both omit the same additive constants. Each row is one draw or one optimized control, so none of these differences is a Bayes factor.

|Model|ln L timing|ln L sky|ln L total|ln prior|ln P|Timing RMS (min)|Timing χ²|
|---|---:|---:|---:|---:|---:|---:|---:|
|Refined triple, ensemble 0|206.96|60.48|267.44|−16.34|**251.10**|0.20|86.6|
|Refined triple, ensemble 1|206.90|60.25|267.15|−16.44|**250.71**|0.20|86.7|
|Original run, mirrored node (Mode 1)|94.34|53.19|147.52|−22.20|**125.32**|4.57|98,854|
|Linear clock, refined sky orbit kept|117.69|60.48|178.17|−17.65|**160.52**|3.50|56,932|
|Quadratic clock, refined sky orbit kept|170.21|60.48|230.69|−16.40|**214.29**|0.73|2,020|

- χ² uses the formal eclipse errors. A χ² of 87 for 162 times means those errors are probably too large.
- **Refined versus mirrored:** Δ ln P = 125.8 and Δ ln L = 119.9. The mirrored run was not refined. It drifted to 14,054 d near the 15,000 d limit, needs 3.9 min of sector noise and did not fit the eclipses, so a better mirrored solution could exist.
- **Refined versus linear clock:** Δ ln P = 90.6 and Δ ln L = 89.3. This control frees the eclipse clock and its noise terms but keeps the sky orbit and every other prior term. A separate fit weighted only by formal errors gives χ² = 53,274 and RMS 3.49 min.
- A quadratic clock removes most of the curvature but leaves 0.73 min, more than three times the triple's residual.
- Gaia alone without an orbit gives sky ln L = −91.70 and 1.63 mas of scatter, against 0.22 mas with the triple. One transit, at BTJD 593.11, misses by 1.75 mas. Without it the triple's scatter is 0.11 mas.

## The 48 withheld Gaia velocities

Each prediction is a receding velocity from an IAS15 integration. Only the listed terms were fitted to the velocities. These scores are ln L only. No prior applies, so there is no RVS ln P. ln L here includes the formal errors and omits −(n/2) ln 2π.

|Prediction|Free terms|χ²|ln L|RMS (km/s)|
|---|---:|---:|---:|---:|
|Constant|1|13,244.2|−6671.9|42.65|
|Circular pair on the linear clock|2|126.9|−113.2|4.42|
|Same plus a straight drift|3|111.5|−105.5|4.23|
|**Refined, star A**|1|**62.7**|**−81.2**|3.37|
|Refined, star A, inner orbit only|1|122.8|−111.2|4.47|
|**Mirrored Mode 1, star A**|1|**295.6**|**−197.6**|6.56|
|Refined, ensemble 1, star A|1|185.3|−142.4|5.09|
|Refined, ensemble 1, inner amplitude free|2|61.9|−80.8|3.37|

The inner orbit dominates these velocities, so the useful test is the slower outer motion. With separate free scales for the inner and outer parts, the refined orbit needs an outer scale of **+0.96 ± 0.12** (1 is a perfect prediction). The mirrored orbit needs **−0.91 ± 0.13**, the opposite sign. Over 32 posterior draws the outer scale is 0.99 [0.96, 1.02]. This supports the refined node without having been used to choose it.

Caveats:

- **Which star was measured.** The velocities are assumed to belong to star A, the brightest. Star B (χ² = 100,739) and star C (14,029) fail badly as sole sources. The pair and third star are not resolved, and the third star gives about 7–10% of the G light, so blended lines could still bias the values.
- **The direct χ² depends on the masses.** The fit did not use velocities, so draws predict different inner amplitudes. Direct χ² ranges over 88–1,825 (16th–84th percentile, median 290) across 32 draws. With the inner amplitude free it is 61–63 for the same range. The best draw's 62.7 is therefore partly luck in the masses, while the outer-motion result is stable.
- These visits also feed Gaia's own catalog orbit. They are withheld from this fit but are not a new observation.

## Forecasts for 2027–2029

forecast.csv lists all 454 primary eclipses and compares only the refined triple with the linear clock. `triple_btjd` is the best draw of ensemble 0. The `draws` columns give the 16th, 50th and 84th percentiles of 128 draws, 64 per ensemble, as minutes from the linear clock. They exclude measurement noise and sampling error.

The spread is lopsided. For the first eclipse of 2027, draws near 2,280 d predict about 13 minutes late, draws near 2,640 d about 1 minute early and draws near 3,670 d about 24 minutes early. A single primary timed to one minute would cut the ridge sharply. By the end of 2029 the best draw is 7.8 min late. All 128 draws keep eclipsing under the fit's visibility limit.

## Prior work, checked 2027-01-01

- **Gaia DR3 and DR4** already publish this star as a single-lined binary (DR4: 2.410295 d, K = 59.96 km/s). DR4 also lists an OrbitalAlternative astrometric solution at 3648 ± 3002 d, e = 0.595, with significance 1.12. Evidence for outer motion therefore precedes this work, and the original run started from it. A count query found no row in DR4 multiple-orbit, acceleration or eclipsing-binary tables. The resolved-pair table returned 503 today and no row on 2026-12-30.
- **Eclipsing binary.** The [Snowstar38 R623 report](https://github.com/Snowstar38/eclipses-by-appointment/blob/HEAD/reviews/2026-11-01-remaining136/reports/165793290/REPORT.md) identified the eclipses and fitted 16 times. We found no outer-orbit claim there. Credit for the eclipsing binary belongs to that work.
- **ExoFOP.** No TOI, no CTOI, no files. The observing-notes table (33,575 notes) has none for this star.
- **TESS EB catalog** (Prša et al. 2022). Not among 4,584 entries in a saved copy. Saved copies of six public TESS candidate lists and the K2 list have no matching signal.
- **Skydex** revision 9898773: no match for the TIC, Gaia or 2MASS name in the findings. **Zenodo**, **arXiv** and **OpenAlex** identifier searches returned nothing.
- **VSX.** The AAVSO service returned no object within 0.01°.
- **Not checked because of outages.** SIMBAD and VizieR at CDS returned "Page unavailable" or refused connections, and the US VizieR mirror looped on redirects. ASAS-SN, ZTF, WDS and published compact-triple tables on VizieR were therefore not searched.

We claim no priority. A hierarchical-triple paper that lists this star under another name could have been missed.

## Files and figures

- clock.webp uses events.csv, curve.csv and forecast.csv. evidence.webp uses velocities.csv, outer_curve.csv and sky.csv. chain.webp uses draws0.csv and draws1.csv. The interactive chart uses chart.csv.
- Mode names follow the saved runs. The files starting with `initial_` hold the original two-mode run, where Mode 1 is the mirrored node.

## Reproduction

Python 3.12 with `rebound==4.4.10`, `emcee==3.1.6`, numpy==2.0.2, scipy, pandas, astropy==6.1.7, Pillow, matplotlib and PyYAML. Run `python verify_165793290.py`. It works offline and takes about a minute.

Optional resampling with fit_triple.py needs `starts.npy` and `proposal.npz`, which are only in the Zenodo archive. The full chains are also only there. fit_triple.py is the code that ran, except that two environment-variable names were changed.
