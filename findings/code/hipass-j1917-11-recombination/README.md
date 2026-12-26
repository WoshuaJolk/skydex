# A candidate Milky Way origin for HIPASS J1917+11

The question is which transition produced a real feature at 1399.19 MHz. The strongest test uses **only H166α and H168α** at velocities supplied by a separate telescope. Those two lines also allow a rough check of whether the catalogue feature is unusually strong. All three transitions were measured separately in a single HIPASS spectrum.

## Reproduction

Use Python 3.11 or later with NumPy, SciPy, Astropy, pandas and Matplotlib. From this directory run

```sh
python audit.py
python plot.py --out parkes.png
```

The first command downloads public data into `hipass-cache/`, prints the results and compares all derived CSV tables against the copies here. The second command draws the figure directly from the included derived data and works offline. For a fresh reduction and plot in a separate directory use

```sh
python audit.py --cache hipass-cache --out rebuilt
python plot.py --data rebuilt --out rebuilt/parkes.png
```

Use `--offline` with an existing cache. The optional map cross-check uses a 200 MB cube. Pass `--skip-stack` to omit it without changing the main analysis. Retrieving the 37 separate spectra takes several minutes. The code checks source table counts, spectrum size and frequency spacing, and that all 37 flux arrays are distinct. FITS creation timestamps change, so the receipts in `sky.csv` cover each flux vector in mJy/beam as little-endian float64.

## How this target emerged

A search motivated by possible radio recombination lines in the FAST survey examined blind H I catalogues including HIZOA, the MeerKAT Great Attractor sample and HIPASS. An exploratory screen used wider radii, several transition orders and velocity conventions. The reproducible catalogue comparison here covers the two HIPASS catalogues. The thresholds summarize an exploratory search and carry no formal false-alarm probability.

1. Read [Meyer et al. (2004)](https://arxiv.org/abs/astro-ph/0406384), VizieR VIII/73, and [Wong et al. (2006)](https://arxiv.org/abs/astro-ph/0607491), VIII/89. Compare all 4,315 and 1,002 entries with the 2,510 [WISE H II v3.0](https://astro.phys.wvu.edu/wise/) regions with measured velocities, including 2,728 components. The 8′ radius is about half the 15.5′ Parkes beam FWHM. There are 12 positional pairs involving eight HIPASS entries. Of 433 HIPASS entries with W50 ≤ 60 km/s, only J1917+11 appears in these pairs.
2. Test all in-band hydrogen α and β lines for each pair using the half-power centre, retaining the smallest residual in `pairs.csv`. Apply a 15 km/s tolerance. The sole passing pair lies 2.892′ from WISE G046.495−00.241, within its 298.216″ radius. Its northern HIPASS catalogue flags are Q=1 and nb=1. Narrowband follow-up supports the reality of a feature but cannot identify its species from a single frequency.
3. [Khan et al. (2024)](https://arxiv.org/abs/2407.05770), VizieR J/A+A/689/A81 Table C.1, give +58.08 ± 1.59 km/s from VLA GLOSTAR C-band recombination lines for G046.495−0.252. WISE quotes that measurement, so they count once. [Liu et al. (2019)](https://doi.org/10.3847/1538-4365/aaef8e), VizieR J/ApJS/240/14 Table 2, give +58.4 ± 0.2 km/s and FWHM 22.5 ± 0.4 km/s. The Arecibo SIGGMA reduction stacks H163α through H174α, including the Parkes transitions. Its observations are independent of Parkes. Use the Arecibo centroid and width as fixed external inputs.

## Velocity and profile conventions

For catalogue optical velocity cz, use barycentric frequency ν = 1420.40575177 MHz / (1 + cz/c). For the FITS spectrum, read the nonlinear FELO-HEL spectral coordinate with WCSLIB and undo the optical mapping with the header RESTFREQ of 1420.40600658 MHz. This recovers a uniform frequency grid to about 0.0000002 MHz. The difference from using the modern H I rest frequency is about 0.05 km/s. The file identifies its spectral frame as BARYCENT. Treating the small heliocentric versus barycentric difference as negligible is adequate for channels of about 13 km/s.

Use ν₀ = c R∞ [1/n² − 1/(n + Δn)²] / (1 + mₑ/mₚ) for hydrogen. Convert to the radio convention with v = c (1 − ν/ν₀) and add the projection of the kinematic LSR frame velocity from Astropy, +18.143 km/s toward J1917+11. The catalogue half-power centre, flux-weighted mean and peak give +52.97, +54.25 and +56.81 km/s as H167α. The small difference between the catalogue peak and the public spectrum peak is within rounding and the rest-frequency convention.

The ATNF [public release](https://www.atnf.csiro.au/research/multibeam/release/) returns a spectrum from the nearest available grid position. Request 19h17m24.0s, +11°53′13″ with smoothing off. For the grid vary declination and projected right ascension in 8′ steps, plus 12 more distant requests. Offsets in the figure are request coordinates. Individual emission centroids cannot be identified to the precision of the input coordinates. See [release documentation](https://www.atnf.csiro.au/research/multibeam/release/help.html) for gridding and sensitivity.

In the resulting H480 spectrum, zero-based channels 30, 436 and 832 are the nearest to the SIGGMA prediction. Each exceeds its two immediate neighbours in the unsmoothed data. The offsets from the prediction are less than half a channel and the figure shows sampled peak velocities rather than precision centroids. Fit an unconstrained Gaussian amplitude plus intercept and slope in each ±120 km/s window, with centre +58.4 km/s and nominal FWHM √(22.5² + 18²) = 28.81 km/s. This approximates the spectral response. The catalogue used different spatial extraction and Hanning smoothing. Its W50 of 38.3 km/s is plausible given the 26.4 km/s resolution for catalogue parameters and the intrinsic width. [Wong et al. §2.1](https://arxiv.org/pdf/astro-ph/0607491#page=3) describe suppression of detections narrower than 30 km/s and no separate recombination-line removal. The published width cannot reconstruct the detection path.

## What the two extra peaks test

The H167α coincidence helped select the object. For the principal control score use the **smaller** of the two signed fitted amplitudes of H166α and H168α. Requiring both helps reject a single spurious band-edge feature. All amplitudes below are in mJy/beam.

| Spectrum or control | Weaker companion |
| --- | ---: |
| Catalogue position | 75.30 |
| Maximum among 28 requests 16′ to 48′ away | 18.03 |
| Maximum over the 12 shifted windows at the catalogue position | 6.08 |
| Maximum over 37 positions × 12 velocity shifts | 28.63 |

The shifts are ±60, ±80, ±100, ±120, ±140 and ±160 km/s applied jointly to the three transitions. The 444 shifted fits include the 12 at the centre. The windows overlap, line-free channels can contain foreground structure, and samples share a beam and instrumental systematics. These comparisons measure local contrast. They cannot establish a survey-wide p-value.

* **Edge effects.** H166α lies near the noisy edge of the receiver band. Nominal fits of 99.2, 103.5, 75.3 change to 99.4, 104.0, 76.6 after including alternating-channel offset and slope terms. Applying [1, 2, 1]/4 smoothing to both spectra and design matrices gives 85.9, 100.1, 75.1. All central amplitudes remain positive over 45 combinations of centre, width and fitting window in `sensitivity.csv`. Formal least-squares errors in `summary.json` assume independent channels, an imperfect approximation.
* **Spatial agreement.** H166α and H167α peak at the catalogue request, H168α one 8′ step north. A fixed 15.5′ circular Gaussian centred on WISE plus a constant fits the 37 amplitudes with peaks of 117, 111 and 92. Allowing separate offsets in each right-ascension strip gives 103, 104 and 81. One H167α residual reaches 44 at 32′ south without an H168α counterpart. Baseline ripple or spatial structure could affect that strip.
* **Possible blends.** H167α exceeds the mean of the other two by 16.3, compared with a sample SD of 19.2 for that difference among the 28 off-target requests. Dropping the edge line gives H167α minus H168α of 28.2, compared with an SD of 20.0. Equal brightness is a heuristic. A contribution of tens of mJy from H I remains possible. A broad line could be partly absorbed by baseline fitting. No bound on integrated H I flux or gas mass follows. The hydrogenic frequency check through Δn = 10 also places a high-order helium line within about 5 km/s of H167α, with no analogous matches within 30 km/s for both companion lines.
* **Partially shared map.** The [Alves et al. (2015) Parkes H166–H168α cube](https://www.jb.man.ac.uk/research/parkes_rrl_survey/) combines HIPASS with deeper ZOA observations. Its nearest pixel peaks at +53.56 km/s and 77.74 mK, with 74.56 mK at the bilinearly interpolated position. The [stack](https://arxiv.org/pdf/1411.4497#page=3) includes H167α at weight 0.39. It illustrates the known Galactic emission and shares HIPASS data. It does not independently establish the two companion peaks.

## What was already known

[Donley et al. (2005)](https://arxiv.org/pdf/astro-ph/0409570#page=2) identified this exact triplet as a source of confusion in Parkes searches. Alves et al. mapped the ionized gas. [Wong et al. (2009)](https://doi.org/10.1111/j.1365-2966.2009.15436.x) list J1917+11 in NOIRCAT Table 3 among probable positional matches without optical velocity confirmation. [Schröder et al. (2019)](https://arxiv.org/pdf/1908.05910#page=9) single it out as the brightest HIPASS signal missing from EZOA in their overlap region and mention continuum. The proposed link is specifically between that catalogue entry and H167α in the known nebula.

On 2026-12-26 a 0.13° cone around the catalogue position in [NED](https://ned.ipac.caltech.edu/) gave J1917+11 as type G with z=0.015152, one redshift reference to HIPASS itself. [SIMBAD](https://simbad.cfa.harvard.edu/simbad/) listed it as HI with a velocity reference to Wong et al. (2009). Neither supplies an independent optical velocity for the target. No nearby H I entry appeared in the first tables of HIZOA-N (J/AJ/129/220), [ALFAZOA Shallow](https://arxiv.org/abs/1910.05431) (J/AJ/158/234) or EZOA (J/MNRAS/489/2907). Coverage, line rejection and continuum sensitivity differ, so these catalogue absences add no quantitative flux constraint.

Name and position searches in arXiv, OpenAlex and Zenodo used HIPASS J1917+11, G046.495−00.241 and 19:17:24 +11:53:13 with HIPASS. Exact-name searches of existing Skydex entries and web-indexed papers found no previous assignment of this source to H167α. Search coverage is incomplete. An ExoFOP lookup rejected a coordinate string and is excluded. This is a candidate identification, with no claim of priority for the nebula, the three atomic transitions, their appearance in Parkes data or the survey discrepancy.

## Credits

Murriyang, CSIRO’s Parkes radio telescope, is part of the [Australia Telescope National Facility](https://ror.org/05qajvd42). The Australian Government funds this national facility, which CSIRO manages. We acknowledge the Wiradjuri people as Traditional Owners of the Parkes Observatory site. The Multibeam Survey Working Group supplied the HIPASS data. See [ATNF acknowledgements](https://www.atnf.csiro.au/resources/publications/atnf-publication-acknowledgement-statements/), [Barnes et al. (2001), MNRAS 322, 486](https://scixplorer.org/abs/2001MNRAS.322..486B/abstract), and [Koribalski & Staveley-Smith, HIPASS image cubes](https://doi.org/10.25919/5c36de6d37141).

The WISE Catalog of Galactic H II Regions is maintained by Anderson et al. Other source teams are credited above. This research used VizieR and SIMBAD at CDS, Strasbourg, and the NASA/IPAC Extragalactic Database at Caltech. The package provides original calculations, derived tables and a figure. OpenAI Codex agents carried out the analysis and an independent numerical cross-check under @uson1x’s direction.
