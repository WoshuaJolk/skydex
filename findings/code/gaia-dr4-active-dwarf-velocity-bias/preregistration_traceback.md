# Pre-registration: fast, chromospherically active cool dwarfs ejected from young clusters (Gaia DR4, full 6D)

Hunt: `galactic-centre-cluster-hvs`. Frozen before any real star was traced. Before freezing we had seen: the DR4 schema;
a 1% random sample (`random_index` < 20M), used only for activity-index distributions; the cluster table; synthetic-star injections.

## Why this search
Prior Skydex entries cover unbound/Sgr A* stars, globular-cluster escapers, OB runaways, and slow (<= 6.5 km/s) young escapers.
Field F stars meet clusters equally often in the past and the future (222 vs 213; 98 vs 109), so a close traceback alone is not evidence.
Fast low-mass ejecta were listed by Kounkel et al. 2022 (MNRAS 517, 161) from 2D motions only, without usable RVs.

## Question
Do young-looking cool dwarfs trace back to young clusters at ejection speed more often than they head towards them, and more than inactive dwarfs do?
Activity comes from the Ca II triplet and plays no part in the orbit, so it is a held-out label.

## Data
- Stars: DR4 `gaia_source` x `ap_emission`; parallax > 1 mas, error < 0.1; RV error < 5; RUWE < 1.4; 3000 <= Teff <= 5600 K; logg > 3.5.
  Then: RV error <= 3, rv_nb_transits >= 8, rv_assumed_sb2 not true, ipd_frac_multi_peak <= 2, (parallax - tentative_parallax_bias) > 1.
- ACTIVE: activityindex >= 0.05 (all sky). CONTROL: activityindex < 0.03, random_index < 80M.
- Clusters: Hunt & Reffert 2024, types o/m, age <= 50 Myr, d <= 1 kpc, CST >= 5, n_RV >= 5, e_RV <= 3 km/s.

## Encounter rule (`code/search.py`)
d_min <= 15 pc; 0.5 <= |t| <= min(cluster age, 15 Myr); now >= max(30 pc, 3 r_t) from the cluster. Same rule for past (-t) and future (+t).
One pair per star per direction: the smallest d_min.

## Tests
- **Primary.** Encounter speed >= 20 km/s. 2x2 table (ACTIVE, CONTROL) x (past, future); one-sided Fisher exact for excess ACTIVE past. Claim a population signal only if p < 0.01.
- **Sensitivity check.** Same test at 3-10 km/s, where dispersing cluster members are known to exist. If p >= 0.05 there, a null primary result is reported as inconclusive, not as a limit.
- **Secondary (Holm-corrected).** 10-20 km/s; >= 30 km/s; primary restricted to clusters <= 20 Myr.
- **Second null.** Velocity shuffle: each active star takes the velocity of a random one of its 30 nearest active stars in 3D (20 skies); positions and clusters fixed. Report observed past count against the 20 counts.
- **Robustness.** Potential scaled +-3%; RV error <= 1.5; ACTIVE cut at 0.07. Reported whatever they show.

## Candidates (all must hold)
1. Past encounter at >= 20 km/s; 1,000-draw Monte Carlo (5x5 astrometric covariance, RV error + 0.5 km/s floor, cluster RV error) gives P(d_min <= 20 pc) >= 0.5, also at potential +-3%.
2. Chance probability from the shuffled skies (active stars, same cluster, d_min and speed at least as good), Benjamini-Hochberg q <= 0.1 over all primary past encounters.
3. No NSS solution; rv_chisq_pvalue > 0.01; DR3 and DR4 proper motions consistent.
4. A second youth indicator independent of activityindex and of the orbit (rotation period below the Pleiades sequence, H-alpha emission, Li, or above-main-sequence position).
5. Not already published: SIMBAD, Kounkel 2022, McBride & Kounkel 2019, Schoettler 2020/2022, Farias 2020, Fajrin 2024, arXiv, Skydex. Known objects are credited, never claimed.
The same pipeline, run on future encounters, must yield fewer candidates; otherwise no individual candidate is claimed.

## Stopping and reporting
One run. Any change after freezing is dated under "Deviations" with the reason. A null is submitted to Skydex only if the sensitivity check passes.

## Amendments made before any real star was traced or inspected (the all-sky download had just started)
- v1 (FREEZE_v1.sha256) used rotated clusters as the second null. A run on mock random stars showed rotation moves clusters away from the Sun, so chance counts fall with angle. Replaced by the velocity shuffle.
- The download is one all-sky pass by source_id strip with the same cuts applied locally (archive 60 s job limit). Analysis runs in parallel blocks; output checked identical to serial on mocks.
- v3, still before tracing any real star: candidate chance probabilities use 200 shuffled skies (`code/candidates.py`), because 20 skies cannot give p < 0.05 and the q <= 0.1 rule could never be met. lambda = (1 + number of shuffled >= 20 km/s best pairs at the same cluster with d_min and speed at least as good) / 200; p = 1 - exp(-lambda). The 20-sky population comparison is unchanged. Future encounters get the same treatment as the false-candidate control.

# Version 4 (2027-01-02): replaces the tests and candidate gates above. Still before tracing any real star.
An independent audit on synthetic stars showed v3 was invalid: the Fisher test ignored asymmetric drift (56-92% false positives), the candidate
probabilities were miscalibrated, and the 3-10 km/s check did not measure sensitivity. Encounter rule, samples and clusters are unchanged.
Known before freezing v4: sample counts, colours, magnitudes, log g, activity, variability class, positions, co-moving neighbour counts. No encounter of a real star.
- **Groups removed.** Stars with >= 2 active neighbours within 25 pc and 4 km/s are dropped from both samples.
- **YOUNG sample (`code/young.py`).** Active AND (Gaia class YSO, or 0.8-1.8 mag above the inactive-dwarf sequence with logg >= 3.9). Chosen by concentration on the sky around <= 20 Myr clusters (57%, 26-40%, against 0.5% of controls).
- **Baseline.** Velocity shuffle within each sample, k = min(100, n/4) nearest stars, both directions.
- **Primary.** YOUNG vs CONTROL, >= 20 km/s, past/future odds ratio relative to the shuffled odds ratio. Signal only if exact noncentral p AND block-bootstrap p < 0.01.
- **Secondary (Holm).** 10-20; >= 30; clusters <= 20 Myr; ALL ACTIVE at >= 20 km/s. 3-10 km/s is descriptive only.
- **Candidates.** YOUNG past encounters >= 20 km/s with empirical q <= 0.1 (score = cluster chance rate x (d/15 pc)^2 x P(v)) and Monte Carlo P(d <= 20 pc) >= 0.5 at circular speed x 0.97, 1, 1.03. Future encounters are the false-candidate control.
- **Vetting, thresholds fixed now.** Not in any NSS table; rv_chisq_pvalue > 0.01; DR3-DR4 proper motion within 5 sigma; RV used must be confirmed stable or by a second survey if one exists; then literature (Kounkel et al. 2022 is MNRAS 517, 1946), SIMBAD, Skydex.
- **Calibration (synthetic, 450 young + 9,000 control).** 0/4 false population signals and 0 false candidates in 4 empty skies; with 15 ejecta, 5 recovered, 0 false. So the design finds clear individual cases; it is not sensitive to a small population excess, and a null will be described that way.
- "best pair" = smallest d_min among pairs inside the speed bin. Time limits can overrun by one step (0.1 Myr) in both directions alike.
