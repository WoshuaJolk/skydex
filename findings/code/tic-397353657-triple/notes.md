# TIC 397353657 • Discovery #17 • technical record

Saurabh Prakash | Independent Researcher | GitHub @lightninGod100 | 30 December 2026

## 1. Scope and prior work

The proposed link is between the eclipses and the wide orbit. Both signals have antecedents. ExoFOP associates the TIC with EPIC 247028425, 2MASS J04431069+1759197 and Gaia DR3/DR4 3409391356492121216. The [TESS Ten Thousand](https://doi.org/10.3847/1538-4365/ade2d8) machine list includes the target as an unvetted candidate. Gaia DR4 already reports an AstroSpectroSB1 solution (3688 ± 239 d, e ≈ 0.301, i ≈ 50.9°, K ≈ 4.91 km/s) and an astrometric alternative (3797 ± 253 d). The EB period is twice the spacing of alternating dips. We make no priority claim.

Search record, 2026-12-30. Local [Skydex](https://github.com/macrogrants/skydex) findings at dbd5dd8f9 gave no TIC, Gaia or EPIC identifier hit. The earlier screen returned empty 21 arcsec VizieR cones for B/vsx/vsx, J/ApJS/258/16, II/366/catalog, J/ApJS/249/18/table2 and B/wds/wds. These are catalogue checks only. We used K2 for archival photometry. Cached OpenAlex, DataCite and arXiv searches and a fresh Zenodo identifier search found no prior timing link. The earlier review also checked Czavalinga et al. J/A+A/670/A75, the Boubée and Roberts tables (Zenodo 25597508, 25600783, 25623996) and four Snowstar38 tables, with incomplete repository coverage.

Extracted publication text returned no exact TIC, Gaia, EPIC or 2MASS stem in [Borkovits et al., Kepler triples](https://arxiv.org/abs/1510.08272), [Rappaport et al., six systems](https://arxiv.org/abs/2204.02539), [seven systems](https://arxiv.org/abs/2403.12041) or [Borkovits et al., ten systems](https://arxiv.org/abs/2510.04565). Kepler field coverage differs from K2. Separate CDS table discovery failed, SIMBAD returned HTTP 404 and ADS returned only a search application shell. Supplemental tables, alias-only records, ADS full text and possible overlap with Zenodo 25662858 remain unchecked. No complete catalogue exclusion is implied.

## 2. Reconstructing the clocks

Times use BTJD = BJD TDB − 2457000. For integer halfcycle n, subtract 2474.73 + n × 2.76407272/2 days. Odd n denotes secondary. In the 63-event table, sectors 43, 44, 70, 71 and 1751 contribute 16, 16, 15, 15 and 1 minima. The first four show systematically deeper primaries (roughly 1.9% versus 1.8%). The timing extraction used quality-zero normalized PDCSAP, preferring 120 s SPOC where available. Cadence-integrated generalized Gaussian profiles with quadratic baselines used median shapes by type. Require two sides, depth above 6 formal errors and timing error below 0.004 d. Keep the lowest-error measurement per event. Columns give depths as fractions and errors in their parent units.

Gaia DR4 epoch astrometry gives 67 independent transit rows after requiring at least three AGIS-accepted CCDs. Use transit medians, formal uncertainty divided by √N, barycentric time correction and TCB to TDB conversion. The fit adds white along-scan noise and marginalizes two offsets, two proper motions and parallax with flat priors. The projected photocentre in AU enters the parallax column. The fitted parallax is 8.027 / 8.022 mas, with along-scan RMS 0.0647 / 0.0635 mas in modes 0 / 1. The outer arc is incomplete.

## 3. Does the Sector 1751 primary look like an eclipse?

Only halfcycle 1148 passed the Sector 1751 cuts. In the full light curve, halfcycles 1145 and 1146 fell in a gap, 1144 and 1149 had flagged samples, and 1147 had clean coverage only after minimum. The released excerpt covers 1148 alone. It arrived 30.63 min earlier than the linear fit to the first four sectors forecast.

MAST product hlsp_tess-spoc_tess_phot_0000000397353657-s1751_tess_v1_lc.fits, halfcycle 1148. Measured minimum 4061.291567 ± 0.000374 d, depth 2.014 ± 0.051% (39.3 formal errors). In ±0.15 d all 130 light-curve samples and 129 TESSCut frames have quality zero. The largest light-curve spacing is 3.3331 min. No flagged momentum dump or gap crosses the dip. Ingress and recovery bracket a negative minimum, inconsistent with a simple positive flare. Independent 200 s integrated Gaussian fits with local quadratic backgrounds give the following results.

|Flux|Centre shift (min)|Depth (%)|Gaussian σ (min)|Local depth S/N|
|---|---:|---:|---:|---:|
|SAP|+0.075|1.899|20.91|44.48|
|PDCSAP|−0.008|1.907|20.87|44.27|

The local S/N uses least-squares covariance scaled by residual variance, assuming independent samples. The two reductions share pixels. In the 13 × 13 cutout subtract the median beyond five pixels per frame. Compare the core (within 20 min) to shoulders beyond 65 min. Core deficits are 1.61%, 1.53%, 1.49% in radii 1.5, 2.5, 3.5 pixels. The median difference image above twice the robust background scatter within 2.6 pixels gives a displacement (+0.207, −0.005) pixels from the WCS target, about 4.3 arcsec. Quadratic shoulder detrending gives mean core centroid shifts (−0.00152, +0.00024) pixels against per-sample shoulder scatter (0.00121, 0.00103). A small column motion is present. There is no large pointing jump. Unresolved blending, correlated noise and unflagged systematics remain possible. This checks morphology and internal timing consistency without an independent spacecraft clock calibration.

K2 Campaign 13, ktwo247028425-c13_llc.fits, spans BTJD 820.60–901.12 in 3145 clean samples. Convert BKJD by subtracting 2167. Divide PDCSAP by a 17-point running median and fold separately by parity. Robust soft-L1 Gaussian fits integrated over 29.4244 min put primary and secondary at −4.09 and −4.59 min with depths 1.03% and 0.97%. Median formal TESS extrapolations at K2 are +3.32 min (linear) and −1.26 min (delay). The latter is closer but misses by about three minutes. Filtering, passband, dilution and coarse sampling limit interpretation. K2 is excluded from the fit. Integrating each best retained orbit backwards and taking the median over distinct K2 halfcycles by parity gives primary and secondary offsets of −5.72 and −5.55 min for Mode 0 versus +13.89 and +14.13 min for Mode 1. Both observed offsets favor Mode 0 independently of which star supplies the RVS spectrum. This comparison uses individual draws and does not quantify the odds.

## 4. Dynamics and scores

Jacobi coordinates use north, east and receding axes. REBOUND WHFast advances Newtonian point masses with a twelfth of an inner period per step and an order-11 corrector. The predicted time is the projected minimum plus the AB barycentre light delay. Fix inner e sin ω to zero and infer e cos ω from secondary phase. Require visibility and hierarchical separation. No tides, relativity, SED fit or long-term stability test. The photocentre uses an inner flux ratio proportional to the fourth power of the mass ratio. Gaussian penalties apply to C mass (0.85 ± 0.15 solar), A minus B (0 ± 0.13 solar), secondary offset (5 min), G fraction relative to fourth-power light (0.16), white and shared timing scatter (2 min each) and AL jitter (0.18 mas). Inclinations have sine priors and outer period a log-uniform prior over 2400–5500 d. See fit_triple.py for support limits.

|Quantity|Listed node 0|Mirror 1|
|---|---:|---:|
|Median period, 16–84% (d)|3516 [3411, 3611]|4703 [4347, 5097]|
|Median e, i, Ω, ω (degrees for angles)|0.286, 50.97, 88.55, 18.27|0.392, 51.75, 263.71, 210.34|
|Median A, B, C (solar)|0.478, 0.376, 0.959|0.603, 0.507, 0.878|
|Median βG, sector scatter (min)|0.901, 0.25|0.844, 6.03|
|Best retained period (d), sector scatter (min)|3500.42, 0.057|4931.17, 4.767|
|Joint ln likelihood at that draw|126.51|104.00|
|Joint ln posterior at that draw|117.78|91.91|

The joint differences are +22.51 and +25.87. The first removes the explicit priors at the same draws and retains the astrometric marginalization determinant. Neither is a Bayes factor or a global maximum-likelihood search. Constants common within each comparison are dropped.

A separate timing-only comparison uses covariance diag(σ² + j²) + h² within each sector block, including the log determinant. Profile j and h for fixed dynamical clocks. For the unlinked clock also fit epoch, slope and secondary offset by generalized least squares. The second column below adds only the two noise penalties and reoptimizes. Gaia is absent throughout this comparison.

|Clock|ln L|ln L plus noise priors|
|---|---:|---:|
|Mode 0|−0.32|−0.32|
|Mode 1|−21.77|−26.82|
|Linear|−20.27|−24.10|

The linear likelihood fit needs h = 7.14 min. These are in-sample scores with different fitted freedoms. Formal errors alone give linear χ² 2458.76 and fixed-phase Gaia delay χ² 43.91 (Δχ² 2414.85). Fit a signed scale of −23.23 min with epoch, slope and secondary offset. The template uses P = 3688.349 d, e = 0.301152849, ω = 20.0297° and periastron 659.6358. In gaia_template_leave_sector_out, training without Sector 43 retains 1751 and gives Δχ² 2288.31. Training without 1751 gives 1.79. Its held-out miss drops from 30.63 to 6.37 min, still much larger than the formal uncertainty. This test refits the scale in each fold and does not cross-validate the joint posterior.

## 5. Velocity audit

All 29 valid Gaia DR4 RVS_SINGLE visits were withheld from sampling. Use the supplied observation times in TCB days from JD 2455197.5 plus the nanosecond barycentric corrections, then convert to TDB. Evaluate the Keplerian velocity of C, positive receding, at each best draw. K follows from the relative semimajor axis times (A+B)/(A+B+C), inclination, eccentricity and period. Fit only an inverse-variance weighted systemic offset.

|Model|K|Offset|RMS|χ² for 28 dof|Pearson r|
|---|---:|---:|---:|---:|---:|
|Mode 0|6.54|1.49|1.73|57.95|+0.936|
|Mode 1|7.76|11.11|9.27|1924.70|−0.922|
|Constant|0|—|—|306.49|—|

Velocities in km/s. The direction favors Mode 0 strongly. Its amplitude exceeds Gaia's catalogue value and residuals exceed formal noise. G-band dominance does not guarantee the same RVS light ratio. Blended lines, template mismatch or additional jitter could bias velocities. Gaia's published spectroscopic orbit informed initialization and the template, so the visits provide an out-of-fit check with shared survey provenance.

## 6. Mixing and prediction

Two 48-walker ensembles ran 11500 steps each, storing every fifth step. Discard the first 766 stored steps. Of the retained Mode 1 samples, 2.2% lie within 100 d of the 5,500 d upper period prior bound. Both report converged: false. Split walker R-hat spans 1.060–1.314 and 1.015–1.207. Mode 0 A, B and βG reach 1.295, 1.314 and 1.280. P also reaches 1.129. The retained lengths cover about 14.4 and 14.5 longest autocorrelation times versus 50 required, with R-hat required below 1.05. Quarter medians of P across the full run are 3561, 3519, 3512, 3519 d and 4514, 4712, 4686, 4699 d. The orbital elements look broadly stationary after initial drift, especially compared with slow mass–light mixing. Stationarity over the entire run is unproven. Keep the modes separate. Masses, mutual tilt and intervals are provisional.

Forecast rows give individual primary midpoints from each best retained integration and the free-noise linear solution. Dates are TDB dates of Mode 0. No random sector shifts are added. Printed decimals identify model values and do not indicate predictive precision. Monitor several consecutive eclipses with at least an hour of baseline on both sides of the entire predicted window. Repeated timings tracking the mirror or linear clock would challenge the preferred link.

## 7. Offline reproduction

Requires Python 3.12 with `rebound==4.4.10`, `emcee==3.1.6`, `numpy`, `scipy`, `pandas`, `astropy`, `Pillow`, `matplotlib`, and `PyYAML` (note: `rebound>=5` removed `ri_whfast`). Run `python3 verify_397353657.py` from the code or unpacked Zenodo folder to verify checksums, recomputed scores, RVS visits, Sector 1751 photometry, K2 offsets, and forecasts.

