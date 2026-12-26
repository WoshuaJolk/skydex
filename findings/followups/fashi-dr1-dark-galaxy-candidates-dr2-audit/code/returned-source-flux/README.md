# Comparing the ten DR1–DR2 associations

This extends [Ruturaj Bhosale's Skydex audit](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit) of the [Monaci et al. list](https://arxiv.org/abs/2604.14699). The specific question is how much the estimated integrated line flux agrees for the ten associations. No new observations were made.

## Reproduction

Use Python 3.12 with numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, astropy 8.0.3 and matplotlib 3.11.2 for plotting. In this directory run

```
python audit.py
python plot.py
```

The audit downloads four public CSVs if absent, checks their hashes, recomputes the selections and verifies the derived files. To supply local originals or change the default download folder `fashi-flux-inputs`, add `--cache DIR` containing `dr1.csv`, `dr2.csv`, `dark_class_sources.csv` and `monaci_dgc_ids.csv`. The two small inputs are from the [original audit at its published commit](https://github.com/macrogrants/skydex/tree/35eeee73cf3ae7e484a4dbbc27786f07853210ba/findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit). No external scripts are run. Option `--write` overwrites only derived tables in this folder. The plot reads `returns.csv`.

## Matching and checks

Start with all 41,741 DR1 and 156,411 DR2 rows. Match spherical positions and heliocentric optical velocities `cz` and `v_opt`. Keep the closest angular match passing both limits. Count degrees before choosing a partner to flag any many-to-one or one-to-many association in the entire catalogue. The main cuts are 3′ and 150 km/s. The strict and wide checks repeat selection at (1.5′, 50 km/s) and (6′, 250 km/s). Restrict DR1 to 200 ≤ cz ≤ 3,500 km/s and |b| ≥ 20°, including 68 of the 70 input IDs. The code checks agreement with the original audit's match flag for all visually classified rows. All ten standard target pairs are isolated edges in the full match graph.

Across all 40,190 DR1 rows with a match, 24,826 have DR2 coordinates within half a unit of the final printed DR1 decimal in *each* coordinate (0.00005°, inclusive). Among these, 24,824 also have identical printed major and minor axes. This agreement can reflect the release workflow. A matching catalogue centre offers limited evidence for independent astrometric confirmation. Exact equality of the sexagesimal name is a separate diagnostic. The stated separations are computed from rounded decimal positions.

As a chance alignment check, shifted copies of all 68 candidate positions preserve declination and velocity. Projected RA shifts of ±0.1° to ±5° in 0.1° steps give 0.08 associations per set on average, maximum one, for the standard match. This cannot test measurement errors, shared input data or confusion with members of the same group.

## Flux ratios

Compare the busy-function fit `S_bf` and direct channel sum `S_sum` in mJy km/s, separately dividing DR2 by DR1. Both use the same source spectrum within each release. The selected statistic is whether **both** ratios are below a chosen threshold. All DR1 fluxes are positive. One DR2 direct sum is negative among the 2,798 other returned rows, ID corresponding to DR1 J024755.49+343457.2. Its fitted ratio is 0.631 so including that pair does not change the count of 26. Ratios are derived from the catalogue values without weighting by published errors or comparing DR1 and DR2 S/N. See [Wentao Li's error and S/N check](https://skydex.org/fashi-dr2-flux-errors-and-snr). All cuts use the original numbers before output rounding.

The angular aperture is described by its two axes (arcmin) and position angle (degrees). For velocity window comparisons convert the DR1 optical endpoints using v = cz/(1 + cz/c) to the radio definition used by DR2. `window_iou` is the length of their interval intersection divided by the union. This only approximates the overlap of actual signal channels. Both small-ratio pairs with near-identical centres and matching axes have circular apertures. DR1 20230039489 has an overlap of 0.921 and 20230062294 has 0.884. The remaining two have smaller angular apertures in DR2. A changed angular aperture alone cannot account for all four pairs. Baseline removal, correlated noise, updated observations, boundaries and source assignment all merit inspection.

* `returns.csv` gives all ten candidates. Suffixes 1 and 2 identify the releases. Velocities and W50 are in km/s, aperture noise in mJy. `blind_D` marks the **non-Monaci** control only. `both_half` flags the two-ratio test.
* `comparison.csv` gives the same test for all 2,807 positive pairs in the sample. The broader control group with no visible galaxy takes all 53 matched non-Monaci rows with `eye=D` from Bhosale's classifications. It includes brighter sources, rejected groups and close neighbours.
* `summary.json` records threshold scans, alternative radii and velocity limits, one-to-one matches and repeated aperture subsets. `shifted_positions.csv` contains the chance alignment checks.
* `nearest_results.csv` varies the comparison sets. For each target select the nearest k non-Monaci matches by Euclidean distance in log S/N, log W50, log direct flux and cz, standardized by comparison population standard deviations. The three logs and cz all come from DR1. Require the same position-agreement class unless labelled `free_centre`. `more_dr1` adds log DR1 rms, peak/rms and major axis with logarithms for all three. `with_dr2_noise` additionally includes log(rms2/rms1), and `with_dr2_window` also includes the log major axis in DR2 and log interval overlap, floored at 0.0001. DR2-based matching may condition on the extraction process itself. `neighbors.csv` lists all 20-neighbour selections for the basic and noise-augmented checks. A row can be used for several targets. Counts of unique comparison IDs are separate.
* These comparisons are exploratory. The flux metric and threshold were selected after looking at the catalogues. The ten returning candidates have already passed two survey selections. They are neither a random sample of all detections nor representative of the 58 missing objects. The four low ratios occur for the four largest DR1 catalogue S/N values among the ten. Among the ten, the DR2/DR1 rms ratio has Spearman rank correlation 0.782 with each flux ratio. All four flagged rows have rms ratios below 0.70. Within that post hoc subset the counts are 4/5 candidates and 17/895 others. Requiring both this cut and the parent’s blind label D gives 2/3 and 4/18. This small comparison set illustrates how optical selection and correlated noise can change the contrast. Three of the ten candidates, including 20230007184 and 20230039489, have the label F. The controls do not remove all selection effects. No formal tail probability is assigned to the flux comparison.

## Separate check on the 58 missing candidates

The first question considered was whether the 58 concentrate at velocities where other DR1 rows more than 10° away also have low return rates. `velocity_check.csv` gives the mean fraction of non-Monaci losses per sightline in ±10, ±30 and ±60 km/s windows, using an all-latitude reference sample (140–3,560 km/s). The control draws one comparison for each missing candidate from k nearest neighbours in the parent sample with the logged quantities and velocity divided by the specified scales. Each of 20,000 trials uses the same draws for the three statistics. `max_three_fraction` compares maximum standardized excess across widths with that of the observed group, including a one-trial continuity correction.

At 30 km/s the means are 5.79% and 4.71% for the initial k=30 check. The exploratory maximum statistic is sensitive to velocity matching and to omitting broad suspect zones (Dec −5° ± 0.6°, +34.9° ± 0.6°, or RA 330–345°). There is no comparable excess against the tight velocity-only comparisons. Those checks share the same velocity reference, and conditioning on velocity can suppress a genuine effect. No correction is made across alternative control designs. Heliocentric velocities cannot isolate interference at a fixed receiver frequency without observation times. These data give no secure explanation for the 58 missing entries.

## Credit

[FAST release page](https://zcp521.github.io/fashi) and [Zhang et al. DR1](https://arxiv.org/abs/2312.06097). This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).

[NADC DR2, dataset 10.12149/103421](https://nadc.china-vo.org/res/r103421/). C.-P. Zhang, M. Zhu, P. Jiang et al., [The FAST All Sky H I Survey DR2: the FASHI Catalog and the H I Mass Function](https://doi.org/10.1007/s11433-026-3072-1), Science China Physics, Mechanics & Astronomy (2026).

The original candidate list is from Monaci et al., with the IDs and optical control labels compiled by Bhosale. OpenAI Codex agents carried out this follow-up's analysis, code, figure and drafting under @uson1x's direction.
