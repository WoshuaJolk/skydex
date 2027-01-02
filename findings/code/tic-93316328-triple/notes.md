# V1355 Aql (TIC 93316328) • Discovery #21 • technical notes

Saurabh Prakash, Independent Researcher • GitHub @lightninGod100 • 2027-01-02 • v1.0

## Read this first

- **Provisional hierarchical triple candidate (`converged: false`).**
- **Convergence.** Split-walker R-hat exceeds 1.05 for 19 of 21 parameters in Mode 0 (worst 1.174, `P_in`) and for 21 of 21 in Mode 1 (worst 2.940, `dnode`, the node difference between the two orbits). Definition: drop the first third of each run, cut each of the 48 walkers into two halves, treat the 96 half-walkers as chains and compute the classic Gelman-Rubin R-hat, without rank normalization. This is `split_rhat` in diagnostics.json. The retained 6,670 steps are only 14 autocorrelation times for the slowest Mode 0 parameter and 7.5 for Mode 1, against a target of 50.
- **Free period change.** The fit needs a free period-change term (`Pdot`). It settles near 1.1e-9 days per cycle, but twelve published minima from 1995–2005 contradict that rate and allow only about 1.7e-10. The term is a local correction, not a measured secular change. See "The 1995–2005 minima".
- **Aliases.** Only four TESS sectors were timed. On their own they also allow outer periods near 200–201 d and 132 d, and even slightly prefer 200 d. Gaia alone selects 422 d. The sampler also searched only 250–700 d, so it could not have found the aliases itself.
- **Velocities.** Gaia has 7 RVS velocity epochs for this star and flags all 7 as invalid (0 of 7 valid). They are kept for audit and confirm nothing.
- **Outages.** SIMBAD's main CDS site was down, but its CfA mirror answered. VizieR was down on every mirror tried and remains unchecked.
- **Zenodo-only files.** Optional MCMC resampling with `fit_triple.py` requires `starts.npy`, and the full chain is `chain.npz`. Both are only in the Zenodo archive (excluded from Skydex).
- Use `rebound==4.4.10` and `emcee==3.1.6`. REBOUND 5 removed the integrator interface used here.

## Observations

**TESS.** 361 mid-eclipse times, 181 primary and 180 secondary, from SPOC light curves in sectors 14, 40, 54 and 81 (BTJD 1683.4–3533.1). Halfcycle 0 is the first primary and odd numbers are secondaries. BTJD is BJD (TDB) minus 2457000. The median formal error is 0.14 min. Primary and secondary offsets correlate at r = 0.985, so both eclipses shift together.

**Gaia astrometry.** 128 of 138 DR4 transits of source 4321412719641946496, those with at least three CCDs accepted by AGIS. Each position is the median along-scan value, with the median formal error divided by sqrt(number of CCDs) and a fitted extra noise term. Times have the barycentric correction and the TCB to TDB conversion.

**Gaia velocities.** rvs_epochs.csv holds all 7 RVS epochs. Every one has `rv_validity_flag = False`. Their values run from −148 to +46 km/s with errors of 5 to 26 km/s. They did not enter the likelihood or the priors, and no velocity check of this orbit exists.

## Model

Three Newtonian point masses, in Jacobi elements at the first primary eclipse, with axes north, east and away from the observer. REBOUND WHFast steps at P_in/8 with a fifth-order corrector. Against IAS15, three forecast eclipses between 2027 and 2029 agree to 0.006 s. Mid-eclipse is the projected minimum separation plus the light delay of the inner pair, plus 0.5 `Pdot` N² at cycle N. `Pdot` has a zero-mean normal prior of width 1e-8 days per cycle. Position, proper motion, parallax and one Gaussian timing shift per sector are integrated out.

Not modeled: tides, relativity, starspots, eclipse depths and the full light curve. The inner e sin ω is fixed at zero. Star masses rest mostly on broad dwarf priors, 0.74 ± 0.18 and 0.43 ± 0.18 solar masses, so M_C depends on them too. The third star's share of the G light has a loose prior (±0.16) around a mass-to-the-fourth rule. No long-term stability test was made.

## Mode 0 and Mode 1

The two runs of 48 walkers and 10,000 steps started from mirrored sky nodes. Gaia positions alone cannot tell the two apart, but eclipse timing can. Mode 0 is the solution.

|Quantity|Mode 0 best draw (MAP)|Mode 0 median [16%, 84%]|Mode 0 R-hat|Mode 1 median|Mode 1 R-hat|
|---|---:|---:|---:|---:|---:|
|P_out (d)|420.04|422.20 [421.36, 423.11]|1.144|411.11|1.350|
|e_out|0.340|0.342 [0.314, 0.372]|1.104|0.562|1.201|
|i_out (deg)|52.7|55.9 [53.9, 57.7]|1.113|21.5|1.537|
|M_A (solar)|0.576|0.758 [0.602, 0.935]|1.147|0.768|1.248|
|M_B (solar)|0.440|0.429 [0.260, 0.585]|1.138|0.302|1.188|
|M_C (solar)|0.333|0.336 [0.290, 0.382]|1.124|1.816|1.833|
|P_in (d)|0.5157890|0.5157884 [0.5157875, 0.5157891]|1.174|0.5157758|1.225|
|Pdot (1e-10 d per cycle)|9.9|11.4 [8.7, 15.3]|1.141|100.7|1.187|
|Sector shift (min)|0.015|1.08 [0.27, 2.14]|1.169|6.95|1.158|
|Mutual inclination (deg)|54|107 [54, 141]|1.069|101|1.740|

- Intervals describe an unconverged sample. The mutual inclination is not determined: 61% of Mode 0 draws are retrograde.
- **The best draw is not typical.** Only 0.7% of draws have a shorter outer period than its 420.04 d, which lies outside the central 95% range of 420.49–424.07 d. Its sector shift is almost zero, a narrow peak that few walkers reached. Quote the median for the orbit.
- Mode 0 touches weak limits. 6.8% of its draws lie within 1° of the inner-inclination limits (77° and 103°), and 0.5% have M_A above 1.2 (limit 1.25).
- Mode 1 presses against its own limits: 36% of its draws have ω_out within 1° of the 380° limit, and M_C reaches 3.0 (limit 3).
- A cross-ensemble R-hat is also stored (`cross_mode_rhat`, up to 317). It compares two different solutions, so it says nothing about convergence within one.

## ln L and ln P are different numbers

`ln L` is the timing plus sky likelihood after integrating the nuisance terms. `ln P` adds the log priors and is what the sampler used. Both omit the same constants. Each row is one draw or one optimized control, so no difference here is a Bayes factor.

|Model|ln L timing|ln L sky|ln L total|ln prior|ln P|Timing RMS (min)|Timing χ²|
|---|---:|---:|---:|---:|---:|---:|---:|
|**Mode 0 triple, MAP**|606.91|190.02|796.93|−12.93|**784.00**|0.10|180|
|**Mode 1 triple, MAP**|581.13|127.76|708.88|−23.77|**685.12**|12.62|2,601,066|
|Linear clock, Mode 0 sky orbit kept|354.06|190.02|544.08|−14.62|**529.46**|4.72|365,259|
|Quadratic clock (`Pdot` only), Mode 0 sky orbit kept|354.11|190.02|544.13|−14.63|**529.50**|4.75|370,013|

- Δ ln P between Mode 0 and Mode 1 is 98.89 and Δ ln L is 88.05. Against the linear clock they are 254.5 and 252.8.
- RMS and χ² use the raw residuals and the formal errors only. The sampler may shift each sector as a block. Mode 1 uses that freedom: its sector means miss by −7, +9, +7 and −21 min. With those shifts absorbed, its model-weighted χ² is 183, against 178 for Mode 0. A low model-weighted χ² alone is therefore not evidence of a good fit.
- The two clock rows use the same freedom, so their raw RMS is large. **Plain weighted clocks are the fairer picture of the size of the signal:** linear χ² = 15,095 and RMS 0.94 min (period 0.51579012 d), quadratic χ² = 1,788 and RMS 0.30 min.
- The clock rows keep the Mode 0 sky orbit, so they test only the timing. With no orbit in the Gaia data either, sky ln L falls from 190.0 to −52.6 and the scatter rises from 0.12 to 0.77 mas. Gaia's own orbit had already shown that.
- One Gaia transit near BTJD 1715 misses Mode 0 by 1.0 mas. It was kept.

## Do the eclipses and Gaia agree independently?

Partly. We gave the eclipses the Mode 0 period, eccentricity and periastron time, but left the size and direction of the delay free.

|Clock used with the orbit|Delay amplitude (s)|Angle of the pair's orbit (deg)|χ²|
|---|---:|---:|---:|
|Expected from the Mode 0 orbit|118.9|299.1||
|Linear clock|114.1|252.1|392|
|Quadratic clock|112.2|297.8|177|

With a free period change, size and angle both match. **Without it the angle is off by 47°.** This is why `Pdot` was added, and also why the match is weaker evidence than it looks.

**Period aliases.** With a free quadratic clock, the eclipses alone give χ² = 169.2 at 423.8 d, **163.4 at 200.2 d** and 173.1 at 131.6 d (361 times). The same scan of the Gaia data alone gives 126.8 at 422.5 d, but 3,730 near 200 d and 1,932 near 132 d (128 transits). The outer period therefore rests on Gaia.

## The 1995–2005 minima

These published times were not in the fit. We collected them afterward as a test. The refit uses all twelve, with 0.002 d added in quadrature to each error. The two V1355 Aql entries on page 1 of OEJV 3 are HJD 2453517.545 and 2453611.415, each with a published uncertainty of 0.003 d. HJD was treated as BJD apart from the UTC to TDB shift, which costs a few seconds. Three BAV times (IBVS 5484, 5643, 5731) have no published eclipse type. They fall on the secondary, so we labeled them that way.

- **Mode 0 fails this test.** Its best draw misses the five minima of 2005 by 66–71 minutes and those of 1995 by 193–200 minutes. The middle 68% of draws misses the 2005 times by 57–131 minutes.
- **The triple does not fail with it.** Refitted to all the data, the same orbit gives P_out = 421.382 d, e_out = 0.31865, M_C = 0.31964 solar masses and `Pdot` = 1.74089e-10 days per cycle, and has a maximum absolute residual of 7.91 min across all twelve minima (χ² = 5.191).
- On TESS, Gaia and the old minima together, ln L is 762.841 for this refit, 516.532 for a quadratic clock and 496.926 for a linear clock. ln P is 749.936, 503.675 and 483.695.
- **The refit has a cost.** It needs shifts of −0.25, −1.14, −0.64 and +1.65 min in the four sectors, and its TESS and Gaia ln P is 15.40 below the MAP. Something else moves the eclipses by about a minute: a further slow change, starspots, or a wrong detail in the model.
- The refit is the best of four local searches (ln P 748.539–749.936, P_out 420.793–421.382 d). It is not a sampled posterior and has no error bars.

## Forecasts for 2027–2029

forecast.csv lists all 2,125 primary eclipses. It compares Mode 0 with the plain linear and quadratic clocks. The failed Mode 1 is not included.

- `mode0_map` is one draw, the MAP. `mode0_draws16` to `mode0_draws84` is the 68% spread of 128 Mode 0 draws. The spread leaves out measurement noise and sampling error.
- `mode0_archive_anchored` is the refit above. **The 1995–2005 minima favor this column for planning.** It predicts primaries 0.65–7.41 min after the linear clock, while the MAP predicts 9–28 min. The 68% spread does not include it, because every draw uses the large `Pdot`.
- One primary timed to a minute or two in 2027 would separate the two.

## Prior work, checked 2027-01-02

- **Name and binary.** SIMBAD (CfA mirror) and AAVSO VSX identify the star as V1355 Aql, type EB, P = 0.5157881 d, with 18 references since 1980. Gaia DR3 and DR4 eclipsing-binary tables and the TESS EB catalog (Prša et al. 2022, P = 0.5157767 d) also list it. The eclipsing binary is not our discovery.
- **Outer orbit.** Gaia DR4 publishes two astrometric solutions: 423.11 ± 0.52 d (Orbital) and 422.89 ± 0.52 d (OrbitalAlternative), e = 0.33, significance 109. The 423-day orbit is not our discovery either. Our starting walkers came from a refit of the same Gaia data near 423.2 d. DR4 has no multiple-orbit row. The Gaia DR4 acceleration table was available on recheck and returned no row for this star. Gaia DPAC lists a companion mass range of 0.25–0.95 M☉ in `gaiadr4.nss_masses`.
- **Light-time effect.** The VarAstro database of the Czech Astronomical Society changed this star's interest field from "Nothing" to "Light time effect (LTE)" on 2026-10-09. We found no orbit or paper behind it, but the suspicion is public and earlier than this work.
- **What we add.** One dynamical fit of eclipse times and Gaia positions, and the test against old minima. We found no earlier one and claim no priority.
- **ExoFOP.** No TOI, no CTOI, and none of the 33,575 observing notes. Public TESS candidate lists and the K2 list have no other match.
- **Skydex** revision 328ed4b: none of 4,626 finding pages names the star. Data files there were not all searched. **Zenodo**, **DataCite** and **arXiv** return nothing for the TIC number, Gaia ID or V1355 Aql. **OpenAlex** returns one 2014 survey of variable-star templates.
- **Outages.** SIMBAD's main CDS site was down, but its CfA mirror answered. VizieR was down on every mirror tried and remains unchecked. Published triple-star tables hosted there were not searched. The 18 SIMBAD references were not all read.
- TESS guest-investigator programs G022003, G04047, G04171, G06057 and G06112 targeted this star, so others may be working on it.

## Files and figures

clock.webp uses events.csv, chart.csv and forecast.csv. evidence.webp uses sky.csv and aliases.csv. limits.webp uses draws0.csv, anchored.json and archive_test.csv. The interactive chart uses chart.csv.

## Reproduction

Python 3.12 with `rebound==4.4.10`, `emcee==3.1.6`, numpy==2.0.2, scipy, pandas, astropy==6.1.7, Pillow, matplotlib and PyYAML. Run `python verify_93316328.py`. It works offline and takes about a minute. fit_triple.py is the code that ran, except that two environment-variable names were changed.
