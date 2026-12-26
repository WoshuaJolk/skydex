# Two radio surveys of the same galaxy pairs

## Reproduction

Use a checkout containing the original `findings/code/alfalfa-pair-centroids/measure.py`. The follow-up imports that file to preserve the exact parent selection. Python 3.12, NumPy, SciPy, pandas, Astropy, Matplotlib and curl were used.

```sh
python3 findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/compare.py --fetch --sdss
python3 findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/figure.py
```

Use `--data` to point to an existing parent data directory. Missing inputs are fetched over HTTPS and hashes checked. Without `--sdss` the additional MPA-JHU spectrum check is omitted. The two CSVs and graphic are identical with either option. For a quick plot use `--input` with this directory on the figure command. The default calculation writes tables to `fashi-results` and the figure to `two-surveys.png`.

## Question and order of tests

After the ALFALFA study, we specified a repetition with [FASHI DR1](https://doi.org/10.1007/s11433-023-2219-7), predicting an inward offset at 3.5′ to <7′, under 50 km/s. **This prediction failed.** The measured mean in a separate FAST sample pointed outward. A planned check of the same pairs detected in both surveys also showed opposite signs. The direct difference between the two radio separations, the requirement of agreement with the published crossmatch, spectral-overlap splits and extraction geometry checks are subsequent diagnostics. Their bootstrap intervals describe these samples. They have no adjustment for the multiple comparisons.

## Inputs

The [FASHI project page](https://zcp521.github.io/fashi) provides four DR1 tables. Table 2 contains 41,741 radio sources, Table 3 contains 3,620 links to ALFALFA, and Tables 4 and 5 supply 16,972 SGA and SDSS counterparts. We use DR1 throughout because [many DR2 radio positions coincide exactly with ALFALFA](https://skydex.org/fashi-alfalfa-position-dependence). The original [ALFALFA](https://arxiv.org/abs/1805.11499) selection includes the [Yu et al. 2022](https://doi.org/10.3847/1538-4365/ac626b) quality checks.

Both catalogs give optical-definition heliocentric velocities. FASHI `cz` agrees with `v_radio / (1 − v_radio / c)` to better than 0.01 km/s in all rows. Sky separations use great-circle geometry. The nominal half-power beam widths are roughly [3.3′ × 3.8′ at Arecibo](https://alfalfasurvey.github.io/caveats.html) and [2.9′ at FAST](https://arxiv.org/abs/2312.06097). These are angular scales. The effective resolution also depends on data processing.

## Same pairs

1. Rebuild the initial and held-out pair lists from the parent finding, keeping both lists disjoint. Fix the same optical positions, companions and angular windows for both radio measurements.
2. Accept reciprocal nearest sky matches within 180″ and under 100 km/s. This gives 3,619 radio links, with both members found in 70 close pairs. Require each link to agree with the published FASHI DR1 Table 3 identification. Three pairs fail this extra check, leaving 67 pairs and 134 distinct galaxies. The wide control has 289 pairs. This selection conditions on both catalogs reporting separate sources.
3. Compute the FAST separation minus the Arecibo separation of the two radio centers directly. No projection, offset clipping or optical position enters this subtraction. Optical positions define sample membership. Positive values mean a larger separation in FAST. For comparison with the original work compute R with the same optical origins and directions for both telescopes, limiting each projected component to ±60″, then averaging the two members.
4. Resample whole galaxy pairs 49,999 times. The mean difference of +25.06″ has a 95% interval of +15.48 to +34.76″. For 5° sky-block resampling, 34 occupied cells and 12,000 draws give +16.03 to +34.51″. The mean difference in the perpendicular projections is +0.59″ (−3.29 to +4.52″).

Agreement of the two radio matching methods alone cannot verify individual counterparts. The result persists if both galaxies have optical entries in FASHI DR1 Tables 4–5 within 10″ of their ALFALFA optical positions. These 42 pairs give +23.69″ (+12.58 to +35.28″). Requiring unique radio candidates in both directions leaves 61 pairs at +25.45″. A tighter 60″ limit on each inter-survey radio association leaves 41 at +16.96″. Requiring the angular bin to hold for both radio separations as well leaves 53 at +17.65″. Using all 70 reciprocal matches gives +24.59″. Using published links alone gives +27.93″.

We label a pair as overlapping if the velocity gap is less than half the sum of the two catalog W50 values. This is a proxy for overlap in velocity, with no claim about faint spectral wings. The ALFALFA split gives +37.38″ for the 49 overlapping pairs and −8.49″ for the other 18. With FASHI velocities and widths the corresponding values are +37.47″ for 51 and −14.52″ for 16. When both classifications agree on overlap, the 48 pairs give +38.93″. Using the ALFALFA definition, the difference between the overlap and remaining groups is 45.87″ at close separation and 7.42″ at wide separation. Subtracting these contrasts gives 38.45″ (21.54 to 55.65″) across 50,000 stratified pair resamples. Both telescopes measure these widths on the same signals used to determine their positions.

## Separate FAST sample

Exclude all 3,706 FASHI entries with **any** ALFALFA radio association inside the position and velocity cuts. Require a Table 4 or 5 counterpart, positive W50 and distance, signal-to-noise at least 6.5, heliocentric velocity 1000–15000 km/s and radio-to-optical distance below 120″. This leaves 11,088 galaxies. Apply the parent mutual nearest-neighbor search within 500 projected kpc separately per velocity range. Different ranges can share a galaxy. This is a different population and counterpart procedure.

The mean R is −6.19″ for 204 close pairs below 50 km/s and +1.29″ for 447 wide pairs in that velocity bin. At 2.9′ to <5.8′, corresponding approximately to one to two FAST beam widths, the mean is −6.92″ for 141. The 155 close projected controls with 1500–4000 km/s differences give +0.57″. Requiring the two counterpart redshifts each to agree with FAST within 100 km/s gives −6.60″ for 192 low-velocity pairs. Catalog redshifts in SGA can be compiled from other measurements. For a direct spectroscopic check, 8,679 galaxies have [MPA-JHU SDSS DR7](https://wwwmpa.mpa-garching.mpg.de/SDSS/DR7/) matches passing the parent criteria. Using both positions and velocities from these spectra gives −6.56″ (−9.16 to −4.02″) for 139 close low-velocity pairs.

The catalog reports equal aperture axes at its tabulated precision for both members of 186 of 204 close low-velocity pairs and 39 of 155 projected pairs. Circularity alone cannot establish manual treatment. Section 3 of [Zhang et al.](https://arxiv.org/abs/2312.06097) discusses difficulties separating nearby sources and interactive changes to extraction regions. The measurements cannot choose between the two surveys or assign a cause. Finite beams, deblending, aperture choices, optical matching and selection for two reported detections can all influence the comparison. Higher-resolution H I maps or tests that insert mock pairs into the survey cubes would help.

## Files and credits

- `matched.csv` gives parent sample, AGC identifiers, FAST DR1 identifiers F1/F2, ALFALFA velocity difference in km/s and overlap indicators. All distances are in arcsec. The delta column is FAST minus Arecibo separation. The delta_T column compares the perpendicular projections in Arecibo minus FAST order. Optsep and cross refer to inter-survey optical and radio distances for individual galaxies.
- `separate.csv` gives the FAST identifiers, optical separation theta in arcmin, absolute velocity difference in km/s and projected means R and T in arcsec.
- `checks.json` contains counts, medians, pair bootstrap intervals, sign statistics and controls. The optical label refers to the companion tables. SDSS labels indicate the direct spectroscopic test.

This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). The National Astronomical Observatories of the Chinese Academy of Sciences (NAOC) operate this Chinese national mega-science facility. We also acknowledge the ALFALFA team, Arecibo, Yu et al., SGA, SDSS and MPA-JHU.
