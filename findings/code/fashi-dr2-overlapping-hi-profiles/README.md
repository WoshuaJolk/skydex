# Three H I measurements in one beam

The result is a catalogue of overlaps to inspect before adding FASHI DR2 fluxes. In each of twelve fields the release lists a broad line and two narrower entries on opposite sides. The two together have nearly the broad line's integrated flux. A single field can contain multiple galaxies, a double-horned rotating disc, extended gas or a superposition. These tables do not assign a unique physical interpretation, remove any survey entries or estimate a bias in the published H I mass function.

## Reproduction

Use Python 3.12, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, astropy 8.0.3 and matplotlib 3.11.2. In this directory, run

```
python survey.py
python profiles.py
python plot.py
```

The first command downloads four public catalogue tables. The second checks 12 public ALFALFA spectra from seven fields. Both validate inputs and verify deposited results. For local inputs or another cache location, use `--cache DIR` with either command. The default is `fashi-profile-inputs` in the working directory. Put `dr1.csv`, `dr2.csv`, `cross.csv` and `alfa.csv` there, with archived spectra under `profiles/<AGC number>.fits.gz`. The URLs and hashes for catalogues are in `survey.py`. Paths relative to https://ned.ipac.caltech.edu and hashes of the uncompressed FITS files are in `archive.csv`. NED downloads may require a retry. If tables change, use the original release for exact verification. `--write` replaces derived tables. The plot needs only the deposited derived data. No FAST data cubes were available for this work.

## How the sample arose

A search for the OH 1667/1665 MHz doublet led to an alternative question about ordinary H I. In the pilot, two FASHI entries toward AGC 333206 lay on opposite sides of the ALFALFA velocity. A search for narrow pairs spanning broad ALFALFA lines then identified three fields with an additional broad FAST entry. Two of those fields, AGC 125404 and 252123, pass the DR2-only selection below. The rules were written down locally after this pilot and before searching DR2 for all such triples. All comparisons are exploratory. The pilot fields contributed to choosing the tolerances.

[Haden Wasserbaech's Skydex search](https://skydex.org/fashi-dr2-hidden-oh-megamasers) had already described three rows around J131353.59+415019.3 as possibly one broad line. The broad member of that triplet is 20260124272. Its possible OH origin remains open. The present test is independent of line identity at the level of the catalogue windows. Omitting that triplet and both pilot fields leaves nine triplets with a median fitted ratio of 0.951.

## Selection in FAST DR2 alone

Search all 156,411 [FASHI DR2 rows](https://nadc.china-vo.org/res/r103421/). `mid` denotes the broad entry, flanked by `low` and `high` in heliocentric optical velocity. Within a triplet all three IDs must differ.

1. Use the published W50 and signal-to-noise ratio. Require W50 ≥ 150 km/s and S/N ≥ 8 for the broad line. Write W for that width. Both fitted and directly summed fluxes must be positive in all rows.
2. Require all three pairwise sky separations ≤ 90″. For each side require an absolute offset above 50 km/s and at most 0.65 W from the central velocity. The separation of the sides must be 0.4–1.1 W and both side widths below 0.70 W. W50 is taken as published. A maximum width cut on the narrower rows does not enforce flux agreement.
3. In the native radio-velocity limits, the start of the high window must be within 30 km/s of the end of the low window. Either a gap or overlap is allowed. Require the interval from the start of the low window to the end of the high window to cover at least 70% of the broad window. This is the outer envelope. A separate exact union calculation removes internal gaps. All twelve also pass a 70% union cut.
4. No constraint is placed on the ratio of fluxes. Compare the sum of both side rows with the broad row, separately for busy-function fits and direct channel sums. Both flux estimates derive from the same underlying survey.

[Zhang et al. DR2](https://arxiv.org/abs/2606.31539) §4.3 describes merging the blind and optically guided catalogues with a velocity tolerance of 50 km/s for duplicates. Our offsets explicitly exceed that tolerance. The paper's seventh caveat says the two origins are not distinguished in the final list. No detection route can be assigned from these rows. See also the [Skydex S/N and error checks](https://skydex.org/fashi-dr2-flux-errors-and-snr). We do not weight differences by the reported flux errors.

### Stability and limitations

The parent pool contains all combinations within 180″ of a central row of W50 ≥ 100 km/s and with one neighbour on each side within 1.1 W. Tightening all separations to 60″ gives seven triples and loosening to 120″ gives 21. With the original angular cuts, requiring end-to-start agreement within 15 km/s gives four. The proposed list is selective. Four fields are more than 3° from any ALFALFA catalogue position, giving a fitted median ratio of 0.907. This is a distance check and does not determine the ALFALFA footprint.

Of the twelve primary triplets, nine have fitted ratios within 20% of unity. Among 25 other combinations passing every requirement except the 90″ limit, 18 also agree that well. Many of these still lie inside one beam. This comparison gives no evidence for a sharp distinction at 90″. Nearby galaxy pairs are clustered, the velocities and windows are selected, and the flux estimates can share observing data. We assign no formal significance.

## Arecibo comparisons

For each broad position use all [Cornell α.100 code 1+2 rows](https://egg.astro.cornell.edu/alfalfa/data/) within 270″ and ±500 km/s of the broad line. This deliberately includes neighbours. Seven fields have matches. Read the official DR2 Table 3 by ID as an additional check. In five fields the broad entry has a counterpart. In two other fields both side entries do. For the Table 3 reference take the matched broad flux when present, otherwise the sum of both side counterparts. The reference is a convenient accounting convention. The field totals include **every** FAST and ALFALFA entry satisfying the same sky and velocity bounds, including those absent from Table 3.

| Broad DR2 ID | Table 3 association | All FAST / all ALFALFA fitted flux¹ |
| --- | --- | ---: |
| 20260000105 | Both sides, IC 5374 and IC 5375 | 2.41 |
| 20260005602 | Broad, AGC 491 | 1.94 |
| 20260017372 | Broad, AGC 125404 | 2.22 |
| 20260064198 | Broad, AGC 180094, plus neighbour AGC 183018 | 1.99 |
| 20260065422 | Both sides, AGC 180645 and 721261 | 2.01 |
| 20260085627 | Broad and one side, crowded field around UGC 5506 | 1.33 |
| 20260151756 | Broad, AGC 252123 | 1.77 |

¹ FAST fitted fluxes divided by ALFALFA catalogue fluxes. For the six fields above 1.7, using directly summed FAST fluxes gives ratios of 1.84–2.36. UGC 5506 has five FAST and three ALFALFA rows nearby. The ratio there changes from 2.35 for the three entries against the broad Table 3 match alone to 1.33 for the complete field. The interpretation is sensitive to neighbouring sources.

For context, `survey.py` takes one-to-one Table 3 matches passing the same broad width and S/N thresholds with positive fluxes, ALFALFA code 1, separations over 0.2″ and at most 120″, and velocity offsets ≤ 100 km/s. Exclude FAST neighbours within 180″ and ALFALFA neighbours within 270″ at ±500 km/s. Among 8,013 comparison pairs take the nearest 30 per field by standardized optical velocity, log W50, log major axis and log rms in DR2. The 210 selections (204 distinct) have median FAST/ALFALFA ratio 0.85 and central 90% range 0.52–1.33. Isolated galaxies offer a calibration comparison only. This cannot model how extended or blended sources are extracted.

## Applying all three windows to the same archived spectrum

The twelve [NED spectra](https://ned.ipac.caltech.edu/forms/SearchSpectra.html) are separate ALFALFA extractions in seven grids. Each extraction supplies a one-dimensional example for its field. In the two IC galaxies the spectra share the same grid, have essentially identical velocity sampling and show both peaks. The Pearson flux correlation is 0.839 in 827 off-line channels over 100 km/s outside the outermost windows with both weights ≥ 0.5. This is a direct check on shared noise. ALFALFA positions also recur in DR2 as documented by [Wentao Li](https://skydex.org/fashi-alfalfa-position-dependence). The position of DR2 20260000111 matches AGC 331073 to five decimal places. These coincidences preclude claiming independent centroids.

We use the archived baseline-subtracted FLUX column without additional smoothing or clipping negative values. For each FAST radio-velocity endpoint u convert to optical velocity u/(1−u/c). Include channels whose centres fall in that interval and whose weights are at least 0.5. Multiply flux density by local VHELIO spacing and sum, converting mJy to Jy. For the once-only statistic take each included channel once. For the three-window statistic, count a channel once per enclosing interval. The ratio is 1.96–2.12 over the twelve extractions. No channels in the union fail the weight criterion except 16 in AGC 331073. Including low-weight finite channels or removing a residual off-line median has little effect.

The window overlap is deliberately selected. This exercise illustrates its consequence on real spectra and does not establish how many FAST pixels were actually reused. The [ALFALFA catalogue measurement](https://arxiv.org/abs/1805.11499) involves spatial weighting and selected signal limits. A sum over catalogue windows on an archived spectrum need not equal the published flux for an individual galaxy.

## The example and an independent second pair

[Karachentsev's pair 601](https://ned.ipac.caltech.edu/level5/Sept02/Keel/Keel_app1f.html) is long known. ALFALFA identifies the optical counterparts as IC 5374 and IC 5375, separated by 150.04″. The farthest optical centre is 113.64″ from a DR2 aperture centre. Even half the smallest listed minor axis exceeds that. The DR2 positions differ by only 22–34″. In the native spectrum of AGC 331074 the three-window sum is 10.879 Jy km/s, versus 5.322 once. The figure uses a centred three-channel mean for display. Dot positions are DR2 line centres. The intervals denote the integration limits, not W50.

In a second field the NED Object Directory lists [CGCG 149-013 NED02](https://ned.ipac.caltech.edu/byname?objname=CGCG%20149-013%20NED02) and [NED01](https://ned.ipac.caltech.edu/byname?objname=CGCG%20149-013%20NED01) at SDSS redshifts 0.044954 and 0.046442. Their optical cz values are 13,477 and 13,923 km/s, close to the side entries at 13,499 and 13,909 km/s. The system can have two genuine galaxies and still be susceptible to double counting.

## File guide

- `triplets.csv` and `members.csv` give all 12 systems and 36 DR2 rows. Fluxes in these two files are mJy km/s unless labelled Jy. Widths, velocities and gaps are in km/s. Sky coordinates are degrees, separations in arcsec unless otherwise labelled, ellipse sizes in arcmin.
- `parent_pool.csv` contains the 296 preselection combinations with flags. `results.json` gives sensitivity and control counts. Each range is minimum, median, maximum.
- `alfalfa.csv`, `fast_near.csv` and `dr1_near.csv` list all catalogue neighbours within 270″ and ±500 km/s, including the selected DR2 entries themselves in `fast_near.csv`. The DR1 check is contextual because releases share data.
- `comparisons.csv` gives Table 3 and full-neighbourhood ratios. `controls.csv` gives the comparison pairs, with fluxes in Jy km/s.
- `spectra.csv` reports the channel accounting in Jy km/s. `low_only` and `high_only` exclude the other narrow interval only. The last two columns give sensitivity ratios. `pair.json` gives the IC pair geometry and correlation. `plot_data.csv` contains a short derived slice used to draw the figure.

## Data and acknowledgment

[FAST data policy](https://zcp521.github.io/fashi) and [Zhang et al. DR1](https://arxiv.org/abs/2312.06097). This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).

[NADC DR2, dataset 10.12149/103421](https://nadc.china-vo.org/res/r103421/). C.-P. Zhang, M. Zhu, P. Jiang et al., [The FAST All Sky H I Survey DR2: the FASHI Catalog and the H I Mass Function](https://doi.org/10.1007/s11433-026-3072-1), Science China Physics, Mechanics & Astronomy (2026).

[Haynes et al. 2018](https://doi.org/10.3847/1538-4357/aac956) and the ALFALFA team supplied the Arecibo measurements. This research used the NASA/IPAC Extragalactic Database (NED), operated by the California Institute of Technology under contract with NASA. OpenAI Codex agents performed the search, analysis, independent code checks, figure and draft under @uson1x's direction.
