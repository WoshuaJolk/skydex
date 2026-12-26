# Testing a common stretch in position and redshift

[Monaci et al.](https://arxiv.org/abs/2604.14699) described a clock problem near Dec −5°, with sources appearing west of plausible galaxies and about 2,000 km/s too low in velocity. Appendix C, Table C1 identifies five affected entries. [Ruturaj Bhosale's Skydex audit](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit) reported another group near +34.9°. This follow-up asks whether a common fractional scale can predict the offset *along* each strip and suggest additional associations. The physical cause of the northern pattern remains open.

## Reproduction

Use Python 3.12, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, astropy 8.0.3 and matplotlib 3.11.2 for plotting. From this directory run

```
python audit.py
python plot.py
```

The audit downloads and checks five public CSVs, reads the dated NED subset and verifies all derived tables. Specify `--cache DIR` to supply local `dr1.csv`, `dr2.csv`, `alfa.csv`, `fault_twins.csv` and `monaci_dgc_ids.csv`. The default is `clock-inputs` under the working directory. URLs, release identifiers and hashes are embedded in the script. The two small inputs are from [Bhosale's published commit](https://github.com/macrogrants/skydex/tree/35eeee73cf3ae7e484a4dbbc27786f07853210ba/findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit). Option `--write` replaces derived tables. The figure reads only deposited results.

Use `python audit.py --update-ned` for an optional live check of the archived [NASA/IPAC NED Object Directory](https://ned.ipac.caltech.edu/Documents/Guides/Interface/TAP) subset. The script reads 13 batches of cones with radii 0.030° (108″), centered on all 51 predictions. Retrieve all objects with 0.001 ≤ z ≤ 0.12, keep the preferred redshift fields, deduplicate by all columns and sort into `ned.csv` format. The archived subset from 26 December 2026 has 35 distinct records. A changed NED release may disagree. The command compares against the snapshot and never updates it.

## Model

For a reference with heliocentric optical velocity v and catalogue DR1 velocity u, let

```
q = (v − u)/(c + u) = (1 + z_ref)/(1 + z_DR1) − 1
predicted velocity = u + q (c + u)
predicted RA = RA_DR1 + q (RA_DR1 − RA_start)
predicted Dec = Dec_DR1
```

Use c = 299,792.458 km/s. The intuition is that an error proportional to elapsed scan time causes a position difference growing with right ascension. The hypothesis is that its fractional slope equals the fractional spectral stretch. The start longitudes of 330° in the north and 0° in the south were inferred from the prior examples. They are convenient anchors and need not be actual scan start times.

Take the 13 northern DR1 rows with no standard DR2 match and an ALFALFA reference in `fault_twins.csv`. The parent had already selected these for shifts, similar widths and fluxes. Average q within each AGC number to give the repeated AGC 320787 a single vote. The median over twelve galaxies is 0.0065895263. Resampling these twelve galaxies with replacement 30,000 times gives a central 95% range of 0.006580–0.006607 for the median. This describes scatter in a selected set. A free straight-line fit to the **coordinate** difference in RA against RA − 330°, in degrees before projection, has slope 0.006385 and intercept 0.00374°. The Theil–Sen slope is 0.006333 with nominal 95% limits 0.004910–0.007614. The spectral median alone sets the predictions.

## Target list and selection

The analysis reconstructs the 1,551 DR1 rows without a DR2 entry within 3′ and 150 km/s. Restrict to 330°–360°, Dec +34.3° to +35.5°, or 0°–30°, Dec −5.6° to −4.4°. Among 51 rows, exclude 15 previously listed by Bhosale and three more from Monaci Table C1, counting their two common entries once. None of the 51 belong to the final Monaci list. These boundaries, predictions and tolerances were recorded locally after inspecting the prior cases and before seeking further links. This remains an exploratory analysis.

For each of the 33 remaining DR1 rows, search all FASHI DR2 and Cornell ALFALFA α.100 code 1+2 entries and the NED subset for a separation ≤ 60″ from the prediction and a velocity difference ≤ 100 km/s. The spherical radius differs from the unprojected RA displacement shown in the figure. In NED require galaxy classification G and a [spectroscopic flag](https://ned.ipac.caltech.edu/Documents/Guides/Database) beginning with S. Spectroscopic redshifts can come from a radio line. No flux or width cuts apply.

Five DR1 rows match DR2 or ALFALFA and nine have NED associations. Three overlap, including two NED redshifts from ALFALFA itself. Count each DR1 row once, preferring a direct radio match and then the nearest accepted centre. The result is 11 proposed associations, eight southern and three northern. The median absolute residual of the preferred velocities is 14.5 km/s, compared with 31.7 km/s under a constant +2,000 km/s. With the same RA correction, that constant gives the same 11 matches at the primary tolerance. Most of the added reach comes from the angular prediction.

For the two direct DR2 links the widths are 223 vs 204 km/s and 58 vs 74 km/s. DR1 20230060160 has a substantial fitted flux discrepancy, 2.18 vs 3.97 Jy km/s. Among the ALFALFA associations, AGC 334644 has width 407 vs 371 km/s. AGC 335265 has 27 vs 83 km/s and AGC 322728 has 153 vs 77 km/s. The last two connections are weaker. The six NED-only links identify galaxies with compatible redshifts. Four of these redshifts trace back to H I data ([Theureau et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/430/373) twice, [Paturel et al.](https://doi.org/10.1051/0004-6361:20031412) and [Springob et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=VIII/77) once each). The two remaining redshifts come from 6dF. The sky positions do not establish that all the measured H I belongs to those galaxies.

The four H I references allow a width check independent of the positional and redshift selection. For DR1 20230060177 and 20230060184, VizieR J/A+A/430/373/table2 lists W50 of 295 ± 16 and 417 ± 14 km/s for PGC 3851 and 4048, compared with DR1 278 and 404. For 20230060201, VII/238/newobs gives PGC 16 a W50 of 299 versus DR1 301. For 20230060205, VIII/77/table3 lists a corrected width WC of 382 ± 8 for AGC 400521 (NGC 327), versus DR1 W50 of 388. The width definitions differ. These are checks against the measurements behind the NED redshifts and add no new galaxies. The historical widths can be looked up by those identifiers using [VizieR](https://vizier.cfa.harvard.edu/). They play no role in the automated analysis.

## Controls

- Reapplying the 60″ and 100 km/s cuts to the 18 prior rows recovers only 15. The two rows associated with AGC 320787 and DR1 20230060200 fail. Ten of the eleven preferred additional counterparts lie south of the prediction, including all six NED-only links. A residual pointing or centroid offset is possible.
- The complete DR2 and ALFALFA tables give five links after the RA correction, none keeping the old RA and none reversing the shift. The largest count over 41 constant east displacements of 0–10′ in 0.25′ steps is two. Applying the same scale from 30° RA block starts to the other 1,500 unmatched DR1 rows outside the strips gives no radio link.
- For all three catalogues, every new link survives reducing the velocity tolerance to 50 km/s. Six survive a 30″ radius with the original velocity cut, ten at 45″, and twelve pass at 90″. The latter includes a provisional association beyond the primary radius.
- Shift all predicted velocities at the same positions by ±200 to ±3,000 km/s in 200 km/s steps. No match survives in any trial. Keeping the sky positions fixed and randomly reassigning all 33 predicted velocities within their respective strips 20,000 times gives a mean of 0.636 matching rows and a maximum of five. Testing each position against every predicted velocity in the same strip leaves only its original velocity eligible for the 3 northern and 8 southern matches. Every shuffled success therefore comes from an accidental self-assignment. The expected count is 3/12 + 8/21 = 0.631. This tests the specificity of the velocities and cannot estimate chance sky associations. The strips and model were motivated by previous cases, matches are clustered, and catalogue coverage and sensitivities vary. The controls are descriptive and do not establish a formal global significance.
- The plot shows the original northern calibration galaxies and the selected additional matches. The requirement of being within 1′ of the prediction already constrains the plotted residuals. Ticks below the axis mark the DR1 positions without a match, some of which nearly coincide. One near RA 0° has only a small predicted angular correction, so its redshift is the more informative test.

## Files and units

- `calibration.csv` contains the thirteen original rows and ALFALFA values. `predictions.csv` gives all 51 positions with prior and retained-candidate flags.
- `ned.csv` is the minimal NED reference subset, including the redshift bibcodes. `alternatives.csv` keeps all eligible galaxy and radio positions within 107.9″, including rejected redshifts. `passes` marks accepted sky and velocity matches, including prior examples. `links.csv` gives one preferred reference for each additional case.
- `results.json` contains control outputs and calibration checks. For `fixed_2000kms` the first number is radio-only and the second is the union. The Theil–Sen array gives lower bound, estimate and upper bound.
- Coordinates are in degrees. The east displacement columns in the tables include cos(Dec). Velocities and widths are in km/s and `dv_kms` means reference minus prediction. Fitted or survey catalogue fluxes in `links.csv` are Jy km/s. `predictions.csv` retains DR1 S_bf in mJy km/s. Empty NED flux and width fields are intentional.

## Credits

[FAST release and data policy](https://zcp521.github.io/fashi) and [Zhang et al. DR1](https://arxiv.org/abs/2312.06097). This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).

[NADC DR2, dataset 10.12149/103421](https://nadc.china-vo.org/res/r103421/). C.-P. Zhang, M. Zhu, P. Jiang et al., [The FAST All Sky H I Survey DR2: the FASHI Catalog and the H I Mass Function](https://doi.org/10.1007/s11433-026-3072-1), Science China Physics, Mechanics & Astronomy (2026).

[Cornell ALFALFA α.100](https://egg.astro.cornell.edu/alfalfa/data/), [Haynes et al. 2018](https://doi.org/10.3847/1538-4357/aac956). This research used the NASA/IPAC Extragalactic Database (NED), operated by the California Institute of Technology under contract with NASA. Original redshift references are retained in `ned.csv`.

OpenAI Codex agents performed the analysis, coding, plotting and drafting under @uson1x's direction.
