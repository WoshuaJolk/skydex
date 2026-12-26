# A foreground check for FASHI

This is a list of candidate identifications to inspect in the underlying data. The strongest case is Sh 2-235. A row is a detection in a catalogue. The count is neither a census of distinct physical clouds nor a contamination fraction for FASHI.

## Run

Use Python 3.12 with numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, astropy 8.0.3 and matplotlib 3.11.2 for the figure. From this folder run

```
python audit.py
python plot.py
```

The first command downloads only the three public CSVs, validates SHA256 before parsing, recomputes every selection and control, and compares with the deposited tables. Use `--cache DIR` to supply local files labelled `dr1.csv`, `dr2.csv`, `wise.csv` or choose a download directory. The default is `fashi-rrl-inputs` under the working directory. The raw input URLs and hashes are in `audit.py`. If a download host is unavailable, use the corresponding CSV from the source pages below. If any upstream dataset changes, pin the original version for exact reproduction. The `--write` option replaces the derived tables. Redrawing the figure needs only the deposited matches.

* `matches.csv` gives the 21 DR2 and eight DR1 candidates with adopted component, author and measured properties. Velocities and widths are in km/s, angles in degrees or as labelled, frequencies in MHz. A trailing a, b or g denotes α, β or γ. The transition number is the lower level.
* `all_pairs.csv` gives every centre pair within 8′, including failures and duplicate assignments. Filter to 3′ to recover the primary search. Rows beyond the cut support sensitivity checks. The nearest spectral match is listed even when poor. Only `selected` passes all filters and deduplication.
* `alternatives.csv` reports higher-order hydrogen, helium and carbon frequency coincidences at the reference component velocities within 3′. Here `selected` refers to the primary hydrogen selection. Species rest frequencies are hydrogenic reduced-mass approximations. No intensity or abundance prior is applied.
* `trials.csv` gives all control counts and `summary.json` the sensitivities and summary. Trial numbers are offsets in the indicated units or randomization indices. Seed 271828 is used for the two randomized tests.

## How this test arose

[Bhosale's Skydex audit](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit) prompted a full DR1 versus DR2 comparison. Exploring DR1 losses near bright NVSS continuum sources suggested two widely separated frequencies at each of two low-latitude positions. The DR1 pair near Sh 2-235 suggested H211β and H214β. This was outside the original high-latitude dark-galaxy sample. The analysis recorded the 3′, 15 km/s and 60 km/s cuts before comparing WISE velocities and searching DR2 for this sequence. This was an internal exploratory plan. The DR1 β pair helped select the field and the two releases share observations. The α frequencies offer a separate spectroscopic prediction.

## Calculation

For each 3′ match to an entry with published line velocity in [WISE H II V3.0](https://astro.phys.wvu.edu/wise/), evaluate every in-band hydrogen α and β rest frequency against every component. For DR2 these are H167–170α and H209–214β. DR1 ends near 1419.46 MHz so H209β is excluded. Extending the original 1419.5 MHz upper limit to include H209β for DR2 adds no accepted row. The reduced-proton-mass Rydberg values agree within 0.001 MHz with [Hou et al., Table 1](https://arxiv.org/pdf/2211.11301#page=4).

The frequency column is consistent to 0.0001 MHz with both heliocentric H I velocities in every row. For each transition use radio velocity `c (1 − ν/νrest) + ΔLSRK`, where the correction uses the Astropy kinematic local standard of rest at the FAST position. For S235 it is approximately −8.11 km/s. The small difference between barycentric and heliocentric origins is immaterial here. Propagate the printed frequency error by multiplying by `c/νrest`. No position, structure, blending, reference-velocity or calibration terms are included in the figure. W50 is the published H I width. The two transformed widths give first-order equivalents if it was calculated in radio or optical units, respectively. See the [Skydex discussion of mixed width conventions](https://skydex.org/fashi-dr2-flux-errors-and-snr#followup-hiradio-widths).

Use the smallest absolute residual for each sky pair. Among passing pairs select the nearest centre for each FAST row. ID 20260046996 passes for two centres and is counted once. Repeated transitions in separate rows count once per region for the multiplicity statistic. In DR2, 26 rows form 27 pairs before the velocity and width cuts. Of 21 retained rows, 16 are in the five fields below. At 1.5′, 5 km/s and W50 ≤ 50 km/s nine rows remain, including all four toward S235.

| WISE centre | Rows | Distinct lines | Detail |
| --- | ---: | ---: | --- |
| G173.599+02.803 | 4 | 4 | S235. H167α through H170α |
| G151.609−00.233 | 5 | 4 | S209. Two H211β rows. H212β and H213β have DR1 counterparts |
| G150.596−00.955 | 3 | 3 | S206. H168α differs by 8.46 km/s from H169α |
| G225.470−02.587 | 2 | 2 | S297. Both lines are 6–8 km/s above the reference |
| G097.953+01.490 | 2 | 2 | H169α and H211β, offsets +4 and +7 km/s |

These are graded leads. [Quireza et al.](https://arxiv.org/pdf/astro-ph/0603133#page=24) and [Balser et al.](https://arxiv.org/pdf/1106.1660#page=48) give comparison measurements for S206 and S209. Pointings differ. Some discrepancies are large compared with the quoted centroid errors. S235 is the clearest case. The four DR2 centroids differ by 9–88″, more than some individual positional errors, but within the 2.9′ FAST beam and the extended nebula. All four fall within the 187.2″ S235ION aperture of [Anderson et al. 2019](https://arxiv.org/abs/1904.12029). The six α and β entries together give a formal weighted mean of −21.73 km/s (χ² = 5.53 for 5 degrees of freedom). Two more possible S235 lines at 4.55′ and 6.22′ are outside the main cut, IDs 20260043622 and 20260043673. Neither adds a new transition.

## What the controls test

Each trial recomputes the number of unique DR2 matches, number of fields with two or more distinct transitions and maximum multiplicity over the full search. The controls retain different pieces of the pattern. They are descriptive, dependent, and chosen in an exploratory investigation. They do not measure the probability that any particular row is a genuine galaxy.

* Shifting the whole α/β sequence by ±0.1 through ±10 MHz in 0.1 MHz steps produces at most five rows and no multi-line field. The comparisons include shifted lines that may cross band edges.
* Shifting WISE longitudes by ±0.1 through ±5° in 0.1° steps gives at most four rows and one multi-line field. The analogous projected RA shifts include a four-line match at +0.5°. G173.331+02.372 then lands on the same S235 quartet with larger residuals near −10 km/s. Sky shifts can reuse the real signal.
* Permuting frequency and W50 jointly without replacement within absolute Galactic latitude bins bounded at 1°, 3°, 5°, 10° and 20° retains all sky pairs. Across 5,000 trials the maximum is three rows and one multi-line field. This breaks real spectral correlations within a field.
* Permuting whole WISE velocity records within 30° Galactic longitude bins keeps the observed FAST spectra together. In 2,000 trials, 1 attains 21 rows, 34 reach five multi-line fields, and 1,407 reach four distinct lines somewhere. A coherent sequence readily survives exchanging similar Galactic velocities. This cautions against treating four coincidences as independent. Omitting the LSR correction still gives 18 rows with the broad tolerance.
* At the reference velocities, He and C α/β or H γ alone give no match. An exploratory screen through Δn = 10 shows possible blends including He243γ near H169α and a high-order He transition near H167α. Neither accounts for the entire S235 sequence. Different gas velocities, superposed galaxies, correlated artefacts and line confusion require spectra or imaging to exclude.

## Sources and credit

[FAST release page and data policy](https://zcp521.github.io/fashi) and [Zhang et al. DR1](https://arxiv.org/abs/2312.06097). This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).

[NADC DR2, dataset 10.12149/103421](https://nadc.china-vo.org/res/r103421/). C.-P. Zhang, M. Zhu, P. Jiang et al., [The FAST All Sky H I Survey DR2: the FASHI Catalog and the H I Mass Function](https://doi.org/10.1007/s11433-026-3072-1), Science China Physics, Mechanics & Astronomy (2026).

[WISE Catalog of Galactic H II Regions](https://astro.phys.wvu.edu/wise/), Anderson et al. and the original line observers credited in the tables. [NVSS](https://www.cv.nrao.edu/nvss/), Condon et al. 1998, motivated the exploratory step. The released calculation needs only the two FAST catalogues and WISE H II V3.0.

OpenAI Codex agents performed the analysis, cross-checking, coding, plotting and drafting under @uson1x's direction.
