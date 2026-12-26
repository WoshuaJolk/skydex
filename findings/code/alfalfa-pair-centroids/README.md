# ALFALFA pair astrometry

## Reproduction

Use Python 3.12 with NumPy, SciPy, Astropy, pandas, Matplotlib and the command-line tool curl. From the repository root, run

```sh
python3 findings/code/alfalfa-pair-centroids/measure.py --fetch --optical --verify
python3 findings/code/alfalfa-pair-centroids/figure.py
```

The full run downloads about 84 MB into `alfalfa-data/` and writes `alfalfa-results/pairs.csv`, `alfalfa-results/statistics.json` and `pair-centroids.png`. Each file is verified against the catalog version used here. Omit `--fetch` when the inputs are already present. The MPA-JHU archive can take several minutes. Omitting `--optical` reproduces the H I analysis from about 9 MB of downloads. The optical control is then absent. For the plot alone, run `figure.py --input findings/code/alfalfa-pair-centroids` from the root using the full script path above.

## Data and selection

- [Haynes et al. 2018, ApJ 861, 49](https://arxiv.org/abs/1805.11499), [Cornell Table 2](https://egg.astro.cornell.edu/alfalfa/data/). The 2019-08-08 catalog contains 31,502 sources. The H I centroid is derived from a fitted isophote in the radio map. An optical counterpart is assigned to the radio detection. Source positions can be affected by nearby emission and by counterpart selection. See the [survey team's caveats](https://alfalfasurvey.github.io/caveats.html).
- [Yu et al. 2022, ApJS 261, 21](https://doi.org/10.3847/1538-4365/ac626b), [Table 2](https://content.cld.iop.org/journals/0067-0049/261/2/21/revision1/apjsac626bt2_mrt.txt). Their 29,958 integrated profiles come from ALFALFA. They flag overlapping companions within 3.5 arcmin and 500 km/s. Our near bin begins at 3.5 arcmin, outside that search. Absence of a flag gives no assurance that our pairs are free of blending.
- [MPA-JHU SDSS DR7 raw measurements](https://wwwmpa.mpa-garching.mpg.de/SDSS/DR7/raw_data.html). This independent optical velocity control reuses many ALFALFA galaxies. The SDSS flag and distance tests are given below.

Join on the unique integer AGC identifier. Use ALFALFA code 1, signal-to-noise at least 6.5, positive W50 and distance, heliocentric velocity 1000–15000 km/s, optical counterpart present, and radio offset below 120 arcsec. Keep Yu flags `1` and `1p`. This leaves 21,250 galaxies. For each candidate edge, multiply the great-circle separation in radians by the mean of the two estimated angular diameter distances. Approximate each distance as catalog luminosity distance divided by (1 + Vhelio/c)². These distances are selection aids. A high velocity difference usually indicates a projection rather than a physically associated pair.

Search all positive separations up to 500 projected kpc and the chosen velocity window. Sort by projected separation and retain an edge only if each end is the other's nearest eligible neighbor. Select angular bins **after** mutual matching. Close includes 3.5′ and excludes 7′. Wide includes 7′ and 30′. Positions are optical unless specified. Independent Astropy matching in `--verify` repeats the search using 4° spherical cones, sufficient for the smallest adopted distance. The pair sets agree exactly.

## Analysis order

The initial question concerned separations of 7–30′. In the 50–350 km/s search, 1,415 pairs in that range gave a mean of +0.31″ (95% interval −0.35 to +0.98″). The clear result was in the planned **diagnostic** bin at 3.5–7′, with 498 pairs. There were 30 pairs below 3.5′ and 143 above 30′. Pairs in the innermost bin are subject to strong selection from the catalog flags.

After observing the diagnostic result, we specified a separate test on objects absent from the measured pair sets. We removed all 4,447 distinct participants in the 50–350 km/s searches using the ALFALFA midpoint, the Yu velocity, or their average, at all angular separations. The three searches gave 2,086, 2,051 and 2,066 pairs respectively. We reran the entire nearest-neighbor search on the remaining 16,803 objects for absolute differences in ALFALFA midpoint velocity below 50 km/s. This yielded 167 close and 510 wide pairs. We required a positive close-bin shift and two-sided sign-flip p below 0.01 for this check. The low-velocity sample shares the survey, selection and reduction procedures. Its galaxies had been available during the initial search but belonged to none of those measured pairs.

The projected control uses 1500–4000 km/s on the full eligible sample. The 293 close controls share 17 galaxy IDs with the initial close pairs and six with the held-out close pairs. The close SDSS sample shares 408 and 20, respectively. Control sets therefore should not be pooled as independent samples.

## Geometry and statistics

For each galaxy with optical unit vector **a** and partner **b**, the local positive transverse direction is the normalized cross product **a** × **b**. Its cross product with **a** gives the inward direction. Project the difference between the radio and optical unit vectors onto both directions and convert to arcsec. This chord convention differs from the exact angular projection by less than 0.0001″ here. Check the sign using a synthetic pair across RA zero and compare the projections against Astropy position angles.

Clip each component to ±60″, then take the mean across the two galaxies. Each pair gets one vote. Independently compute 100 × (1 − radio separation / optical separation) directly from great-circle distances, without clipping. The projection and distance metrics are distinct. Of the 167 held-out pairs, 131 have positive average projections and 130 have smaller radio than optical separations.

We report percentile intervals from 19,999 pair bootstrap draws, with two-sided tests from 19,999 random sign flips of whole pairs and a plus-one correction. The held-out close-bin sign-flip p reaches the simulation floor of 0.00005. The exact binomial sign test for 131/167 gives p = 6.98 × 10⁻¹⁴ under independent fair signs. These tests address directional symmetry of measured offsets. They do not establish the origin of an effect. Spatial resampling and rotating the two offsets together within each pair check sensitivity to independence and orientation assumptions.

## Checks

- The 5°, 10° and 20° sky-block bootstraps group pairs by the first member's sky cell and use 12,000 resamples of occupied cells. At 5°, the 95% interval for the held-out shift is 9.36–13.71″. Random pair rotations give a central 95% range of −2.50 to +2.53″. Rejecting rotated configurations with radio separation below 3.5′ gives an outward mean of −1.28″. This illustrative cut cannot model the full source detection pipeline.
- The held-out mean is 11.80″ without clipping and 8.81″ at ±30″. It is 11.71″ for 69 pairs with both radio signal-to-noise ratios at least 10. Using all eligible galaxies for the low-velocity search gives 10.83″ in 284 close pairs. Requiring no other eligible neighbor within 500 projected kpc and 350 km/s gives 10.99″ in 149.
- Repeating selection on radio coordinates, including new exclusion sets, while projecting on the optical axes gives 11.19″ in 147 low-velocity pairs, 4.24″ in 468 pairs at 50–350 km/s, and 0.98″ in 303 projected pairs. These are sensitivity tests on changed membership.
- For 378 initial close pairs the midpoint velocity difference is less than half the sum of W50 values. The mean offset is 5.74″ there and 0.21″ for the other 120 pairs. The cut approximates spectral overlap. Matching broad bins of projected separation, overlap and minimum signal-to-noise still gives near-minus-wide means of 2.94″ initially and 8.48″ for the held-out sample. Distance, angular size and selection remain entangled.
- Require SDSS Z_WARNING = 0, positive Z_ERR and 0 < Z < 0.055. Choose the nearest spectrum within 5″ and 300 km/s of the H I midpoint, breaking ties by spectrum signal-to-noise. Of 10,673 matches, 230 pairs are close when selected on optical velocities with differences of 50–350 km/s. Replacing optical counterpart positions with SDSS coordinates as well gives 5.54″ in 229 pairs.

## Velocity check and output fields

Each row of `pairs.csv` is one close pair for the named sample. AGCNr1/2 identify the members in ascending distance order. Theta is in arcmin, rp in kpc, dv in km/s. R and T are the pair-average inward and transverse offsets in arcsec. The direct percentage reduction is net_pct. Overlap implements the half-height criterion above.

The secondary statistic V is the Yu flux-weighted H I velocity minus the ALFALFA midpoint velocity, divided by W50. Multiply by the sign of the companion-minus-target velocity used for selection, clip each galaxy to ±0.15, then average the pair. The km column repeats this in km/s with clipping at ±40 km/s. Positive V means the difference between estimators points toward the other galaxy’s velocity on average in units of each member’s width. Pair assignment on a noisy velocity can induce this effect. The initial wide-bin result changes substantially with the velocity used for pair selection.

The prespecified optical check used V for the 230 close SDSS pairs and required a positive mean and two-sided sign-flip p < 0.01. The mean was +0.0156 (95% interval 0.0085–0.0229, p = 0.00005), versus −0.0007 for 569 wide pairs. This compares two estimators on the **same** radio spectra. The low-velocity sample was reserved for positions. Velocity orientation near zero is poorly determined.

In `statistics.json`, exact denotes half the direct angular separation decrease in arcsec. Vm and Vc for the SDSS check are the two H I estimators minus the galaxy's optical velocity, signed toward the other optical velocity and limited to ±60 km/s. The sky-block arrays give intervals for R, T, V and km in that order. The result is a catalog-level association. Higher resolution imaging is needed to distinguish measurement effects from real gas morphology.
