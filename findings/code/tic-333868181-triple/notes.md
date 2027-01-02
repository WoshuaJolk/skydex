# TIC 333868181 (NEV402) • Discovery #22 • technical notes

Saurabh Prakash, Independent Researcher • GitHub @lightninGod100 • 2027-01-02 • v1.0

## Read this first

- **Provisional hierarchical triple candidate (`converged: false`).**
- **Convergence.** Cross-ensemble R-hat exceeds 1.05 for 3 of 20 sampled parameters: 1.083 (`sector_min`, the timing shift shared by a sector), 1.059 (`node_u`, the sky-node switch) and 1.057 (`M_B`). Split-walker R-hat exceeds 1.05 for 0 of 20 in ensemble 0 (worst 1.046, `fB_in`) and for 2 of 20 in ensemble 1 (worst 1.068, `M_B`, then 1.065, `fB_in`, the light share of star B). Both are classic Gelman-Rubin R-hat values without rank normalization, after dropping the first third of each run. Cross-ensemble: average the 48 walkers at each saved step, cut each of the two series in half and compare the 4 pieces. Split-walker: cut each of the 48 walkers of one ensemble in half and compare the 96 pieces. These are `cross_ensemble_rhat` and `split_walker_rhat` in diagnostics.json. Among derived values, `P_in` has a cross-ensemble R-hat of 1.052. The 8,000 retained steps are about 30 autocorrelation times for the slowest parameter (`fB_in`), against a target of 50.
- **Mirror orbit.** Two mirrored sky orbits fit the data almost equally well. The mirror node holds 31.2% of the draws. We prefer node 0 on physical grounds only: in the mirror orbit a star of about 0.25 solar masses would have to give about 25% of the light, while a normal dwarf of that mass gives about 0.4%.
- **Velocities.** Gaia lists 20 RVS velocity epochs for this star, and only 1 is valid by its own flag. They were kept out of the fit and confirm nothing.
- **Relativity.** Relativistic apsidal motion is included (a 14 s peak-to-peak effect in the best draw) but is **not detected**. A refit without it scores as well.
- **Prior work.** The eclipsing binary, its eccentric orbit and a Gaia orbit of 2564 ± 157 days were all published before this work.
- **Outages.** SIMBAD's main CDS site was down, but its Harvard CfA mirror answered. VizieR was down at CDS and CfA, but its IDIA mirror answered. There we searched selected tables by name, not all of VizieR.
- **Zenodo-only files.** Optional MCMC resampling with `fit_triple.py` requires `starts.npy` and `proposal.npz`, and the saved full chain is `chain.npz`. All three are only in the Zenodo archive (excluded from Skydex).
- Use `rebound==4.4.10` and `emcee==3.1.6`. REBOUND 5 removed the integrator interface used here.

## Observations

**TESS.** 58 mid-eclipse times, 29 primary and 29 secondary, in 22 sectors (16–19, 24–26, 49, 52, 53, 57–59, 73, 76–79, 83–86; BTJD 1741–3662). SPOC 120 s light curves in 14 sectors and TESS-SPOC in 8. Sector 56 is missing because the star fell outside the lit part of the detector. Depths are about 15.6% and 9.6%. Formal timing errors run from 10 to 35 s, with a median of 15 s. BTJD is BJD (TDB) minus 2457000.

**Gaia astrometry.** 72 of 88 DR4 transits of source 2275274734832938624, those with at least three CCDs accepted by AGIS. Each position is the median along-scan value, with the median formal error divided by sqrt(number of CCDs) and a fitted extra noise term. Times have the barycentric correction and the TCB to TDB conversion.

The 2,512-day outer period is longer than the TESS baseline (1,920 d) and the Gaia baseline (1,881 d). The two overlap by 111 d and together span 3,691 d, about 1.5 outer orbits.

## Model

Three point masses in REBOUND WHFast at 32 steps per inner orbit with an 11th-order corrector. IAS15 agrees with it to 0.2 ms on all 58 eclipses. Mid-eclipse is the minimum projected separation plus the light delay of the pair. Light travel time, dynamical perturbation, Newtonian apsidal motion and orbital precession all come out of the same integration. The relativistic apsidal motion of the pair is added to first order.

Position, proper motion, parallax, the eclipse epoch, the mean period and the mean secondary offset are integrated out. Each sector may shift its eclipses together (`sector_min`) or in opposite directions (`split_min`), with half-normal priors of 0.3 min. Eclipse depths follow the projected separation with a free slope, which limits precession.

Not modeled: tides, starspots and the full light curve. Star masses lean on broad dwarf priors, 0.90 ± 0.20 (`M_A`) and 0.75 ± 0.25 (`M_B`) solar masses, and `M_C` follows from them. Which star of the pair is heavier is undetermined: `M_B` exceeds `M_A` in 56% of draws.

## Solution

Two ensembles of 48 walkers ran 12,000 steps each, started on opposite sky nodes. Intervals are the 16th to 84th percentiles of 153,600 pooled, correlated rows of an unconverged sample. MAP is the best single draw of each ensemble. **MAP and median are different things:** the two MAP draws have lower masses than the medians.

|Quantity|MAP 0|MAP 1|Median 0|Median 1|Pooled median [16%, 84%]|Cross R-hat|Split R-hat (0, 1)|
|---|---:|---:|---:|---:|---:|---:|---:|
|P_out (d)|2,509.9|2,507.5|2,511.8|2,511.8|2,511.8 [2,506.1, 2,517.3]|1.024|1.023, 1.027|
|e_out|0.2529|0.2536|0.2516|0.2512|0.2514 [0.2455, 0.2573]|1.047|1.021, 1.025|
|i_out (deg)|71.32|71.30|71.37|71.37|71.37 [71.10, 71.63]|1.001|1.022, 1.023|
|M_A (solar)|0.771|0.733|0.839|0.840|0.840 [0.740, 0.957]|1.033|1.030, 1.042|
|M_B (solar)|0.821|0.760|0.850|0.846|0.848 [0.732, 0.966]|1.057|1.043, 1.068|
|M_C (solar)|0.2396|0.2263|0.2543|0.2536|0.2540 [0.2290, 0.2817]|1.040|1.033, 1.034|
|Mutual inclination (deg)|20.73|21.96|20.99|21.00|21.00 [19.80, 22.01]|1.001|1.023, 1.021|
|e_in|0.2419|0.2417|0.2413|0.2414|0.2413 [0.2389, 0.2439]|1.003|1.016, 1.029|
|P_in (d)|15.615385|15.615384|15.615382|15.615382|15.615382 [15.615379, 15.615386]|1.052|1.019, 1.027|
|Parallax (mas)|5.797|5.803|5.796|5.796|5.796 [5.789, 5.803]|1.002|1.002, 1.002|

No draw is retrograde. ln P of the two MAP draws is 569.84 and 569.46.

Gaia's own DR4 orbit has P = 2563.9 ± 157.3 d, e = 0.254 ± 0.021 and i = 71.7 ± 0.8 deg. Ours agrees, but it uses the same Gaia data, so this is a consistency check and not a confirmation.

## What the eclipse times need

`ln L` is the likelihood of times, sky and depths after integrating the nuisance terms. `ln P` adds the log priors and is what the sampler used. Constants are omitted in the same way throughout. Timing RMS and χ² use formal errors only, after a weighted fit of epoch, period and secondary offset, with no sector shifts. Differences are not Bayes factors.

|Model|ln L timing|ln L sky|ln L depth|ln L total|ln prior|ln P|Timing RMS (s)|Timing χ²|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|**Triple, MAP of ensemble 0**|53.94|177.16|339.43|570.53|−0.69|**569.84**|11.4|26.5|
|**Triple, MAP of ensemble 1**|53.86|176.68|339.78|570.32|−0.86|**569.46**|11.5|27.4|
|Triple, best draw on the mirror node|53.93|176.85|339.42|570.20|−1.81|568.39|11.4|26.6|
|Light travel time only, refitted|−39.29|177.21|322.28|460.20|−31.68|428.52|142.3|7,642|
|Light travel time only, same orbit as MAP 0|−5,834.36|177.19|313.91|−5,343.26|−0.69|−5,343.95|177.4|12,720|
|Linear clock, same sky orbit|−78.36|177.16|322.28|421.08|−40.34|380.75|205.4|16,879|
|Triple, refitted|54.82|177.35|339.94|572.12|−0.70|571.42|11.2|25.7|
|Triple without relativity, refitted|55.10|177.31|339.96|572.36|−0.72|571.64|11.1|25.2|
|Triple without relativity, same orbit as MAP 0|51.33|177.16|339.43|567.92|−0.69|567.23|12.5|31.8|

- **Linear clock.** One period and a free secondary offset leave 205 s RMS (χ² = 16,879). The triple leaves 11.4 s. Δ ln P = 189.1.
- **Light travel time only.** Here both orbits stay fixed, so the third star delays both eclipses alike and does not disturb the pair. Refitted to all data with the same priors, it still misses by 142 s (χ² = 7,642), and Δ ln P = 141.3 in favor of the dynamical triple. It survives in ln P only by shifting primaries and secondaries apart by about 2.4 min per sector, far beyond the 0.3 min prior.
- **A more generous test.** With eclipse times alone, any size and direction of delay, and any outer period from 300 to 12,000 d, the best light-travel-time curve has χ² = 5,187 (at 1,793 d). Giving primary and secondary their own periods, as steady apsidal motion would, lowers it to 3,510 (at 1,721 d). The triple has 26.5 for 58 times.
- **Depths help too.** The triple's slowly changing tilt also matches small depth changes. Holding the depths constant costs 17.1 in ln L, which is part of the Δ values above.
- A χ² of 26 for 58 times means the formal errors are probably too large.
- The control refits are the best of a local search from several starts, not sampled posteriors. MAP rows are single draws, not optima, which slightly disfavors the triple in these comparisons.

**Size of each effect** in the best draw, at the 58 eclipses, after removing its own best linear clock:

|Effect|Peak to peak (s)|RMS (s)|
|---|---:|---:|
|Dynamical perturbation of the pair|628|175.8|
|Light travel time|214|61.2|
|Relativistic apsidal motion|13.9|4.3|

**Relativity is not detected.** Dropping it from the best draw without refitting raises χ² from 26.5 to 31.8. After refitting both versions, ln P is 571.42 with relativity and 571.64 without. Small changes in the other parameters absorb it. It is in the model because physics requires it.

## The mirror orbit

Turning the outer orbit by 180 deg on the sky, and moving the light from the pair to the third star, gives the same timing and almost the same astrometry.

||Node 0|Mirror node|
|---|---:|---:|
|Share of draws, ensemble 0|68.2%|31.8%|
|Share of draws, ensemble 1|69.4%|30.6%|
|Best ln P|569.84|568.39|
|Third star's share of the G light, median|0.8%|25.5%|

Light roughly follows mass to the fourth power for dwarfs, which gives the third star 0.4%. The fit used a loose prior around that rule (σ = 0.16), which leaves the mirror node 31.2%. Reweighting the same draws with a tighter σ of 0.08 leaves 1.1%, and σ = 0.05 leaves 6e-06. **So the share reflects the prior, and the data do not choose.** Node 0 is preferred because no 0.25 solar-mass dwarf is that bright. An unrelated star hidden in the same light could weaken this argument and was not tested. Periods, masses, eccentricities, mutual inclination and eclipse forecasts do not depend on the node.

## The 20 Gaia velocities

Only the first epoch (BTJD −105.9, −24.18 ± 0.56 km/s) has Gaia's validity flag. One value and one unknown offset test nothing. The other 19 are listed in velocities.csv for audit.

For the record, all 20 taken at face value with one free offset give χ² = 117 for a constant, 78 for the motion of the pair's centre, 4,132 for star A, 1,963 for star B and 1,069 for star C. Star A should swing by 63 km/s over these epochs, yet the values span only 14 km/s. Blended lines of two similar stars could average out that way, which would also explain the flags. **None of this supports the triple.** Proper double-lined spectroscopy would test it directly, because both stars of the pair should show large velocity swings.

## Forecasts for 2027–2029

forecast.csv lists all 70 primary eclipses and compares only the triple with the linear clock. `map_btjd` is one draw, the MAP of ensemble 0. `draws16` to `draws84` is the 68% spread of 128 draws, 64 per ensemble. The spread leaves out measurement noise, sampling error and model error.

The triple predicts primaries 11.7 to 17.8 minutes before the linear clock (MAP). The 68% spread is at most 1.1 min wide. No stellar radii were measured, so this is a model statement: in every draw the eclipses stay inside the visibility limit that the fit itself uses (1.2 solar radii of separation per solar mass of the pair; the largest value is 0.98). In the MAP draw the separation is 0.80 solar radii throughout, no wider than at the observed eclipses.

## A difference with published work

Tang et al. (2025) measured e = 0.2238 and e sin ω = 0.031 from the eclipse shapes. Our timing fit gives e = 0.241 and, in their convention, e sin ω = 0.098 ± 0.007. The two agree on e cos ω (0.222 and about 0.220). Shape-based values of e sin ω depend on the two eclipses crossing the stars alike, and ours depends on the three-body model, so the difference is unresolved. A joint light-curve and timing model would settle it.

## Prior work, checked 2027-01-02

- **Binary.** AAVSO VSX lists NEV402, type EA, 15.6155 d, V = 11.90–12.08. The TESS EB catalog (Prša et al. 2022, [ApJS 258, 16](https://doi.org/10.3847/1538-4365/ac324a)) gives 15.6154549 d. Shi et al. (2022, [ApJS 259, 50](https://doi.org/10.3847/1538-4365/ac59b9)) include it in a pulsation search. The eclipsing binary is not our discovery.
- **Eccentric orbit.** Tang et al. (2025, [AJ 170, 356](https://doi.org/10.3847/1538-3881/ae18c4)) list it among 514 eccentric eclipsing binaries. We found no mention of timing changes or of a third star for it there.
- **Outer motion.** Gaia DR3 published an acceleration solution (Acceleration7, significance 69). Gaia DR4 publishes two astrometric orbits: 2563.9 ± 157.3 d (Orbital) and 2558.6 ± 138.6 d (OrbitalAlternative). The long-period companion is therefore not our discovery either. The DR4 multiple-orbit, acceleration and eclipsing-binary tables have no row.
- **What we add.** One dynamical fit of eclipse times and Gaia positions, and the test showing that light travel time alone fails. We found no earlier one and claim no priority.
- **SIMBAD** (CfA mirror) lists TYC 4455-1245-1 as a plain star with 4 references: the three papers above and a 2018 red-clump calibration.
- **VizieR** (IDIA mirror): VSX, the TESS EB catalog, Shi et al. and the Gaia DR3 binary tables confirm the above. The Washington Double Star catalog has nothing within 60″.
- **VarAstro** has had a page for NEV402 since 2026-09-27, with no observations. We saw no light-time note on it. **ASAS-SN** lists no variable within 0.5′.
- **ExoFOP.** No TOI, no CTOI, no files, and none of the 33,575 observing notes. Public TESS candidate lists and the K2 list have no match.
- **Skydex** revision afa5f6a: none of 4,634 finding pages names the star, and none of the 3,638 with coordinates lies within about 2′. Data files there were not all searched. **Zenodo**, **DataCite**, **arXiv**, **OpenAlex** and **Europe PMC** return nothing for the TIC number, the Gaia ID or the Tycho and 2MASS names.
- **Outages.** SIMBAD's main CDS site was down, but its Harvard CfA mirror answered. VizieR was down at CDS and CfA, but its IDIA mirror answered. There we searched selected tables by name, not all of VizieR. Published triple-star tables were therefore not all searched.

## Files and figures

clock.webp uses events.csv, curve.csv and forecast.csv. dynamics.webp uses events.csv and results.json. nodes.webp uses sky.csv, draws0.csv, draws1.csv and nodes.json. The interactive chart uses chart.csv.

## Reproduction

Python 3.12 with `rebound==4.4.10`, `emcee==3.1.6`, numpy==2.0.2, scipy, pandas, astropy==6.1.7, Pillow, matplotlib and PyYAML. Run `python verify_333868181.py`. It works offline and takes about a minute. fit_triple.py is the code that ran, except that two environment-variable names and the spacing around one operator were changed.
