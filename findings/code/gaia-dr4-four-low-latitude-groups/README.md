# Rechecking four candidate groups in Gaia DR4

The letters A–D follow the row order in [catalog.csv](catalog.csv). The labels are internal search identifiers. The measurements support further observations. Neither a common origin nor gravitational binding has been established.

## Quick check

Run the following commands in this directory with Python 3.10 or newer. The default check is offline. The full replay also uses SciPy. Tested with NumPy 2.3.5, pandas 3.0.5 and SciPy 1.18.0.

```sh
python3 verify.py
python3 audit.py --queries
```

For an independent recount, run the six printed queries against the [ESA Gaia Archive](https://gea.esac.esa.int/archive/) as asynchronous ADQL jobs with a row limit above 310,000. Save each full-precision CSV under `fields/` using the object name in the query comment, for example `fields/G52-160-L-HA-081.csv`. Check for overflow and compare the totals with `field_n` in [targets.csv](targets.csv). Preserve each source ID as an integer or string throughout. A spreadsheet import can silently round the last digits.

```sh
python3 verify.py --fields fields
python3 audit.py --fields fields --out replay.csv
```

Compare the integer counts and ranks in replay.csv with [results.csv](results.csv). The six fields include two positive controls. Seeds are in targets.csv. Replaying the tests from full CSV exports gave identical output in the tested environment. The code verifies the supplied lists at fixed centres. It does not repeat the survey-wide search or refit isochrones.

## What was selected

The discovery sample required G ≤ 19.2, a BP−RP colour, parallax between 0.18 and 3.5 mas with signal-to-noise ≥ 3, and both proper motion uncertainties ≤ 0.45 mas/yr. D was first detected in the G ≤ 18.4 branch. We ran the aperture checks for all four to G = 19.2. The DR4 selections were obtained through NADC. We queried ESA for the full set of selected source IDs and recovered all 89 with matching astrometry. Both archives serve the same Gaia observations.

Clustering used Galactic longitude scaled by the cosine of field latitude, latitude, parallax and the two ICRS proper motions. A and B came from HDBSCAN leaf selections. Their spatial, parallax and motion scale triples were (0.30°, 0.10 mas, 0.25 mas/yr) and (0.22°, 0.08 mas, 0.20 mas/yr), respectively, with minimum group size 18 and minimum samples 10. C and D came from DBSCAN with scaled radius 1, scale triples (0.11°, 0.09 mas, 0.25 mas/yr) and (0.14°, 0.11 mas, 0.30 mas/yr), and minimum samples 8 and 9.

In [members.csv](members.csv), consensus = 1 means the intersection of the detection and its two matching settings within the same algorithm. The matching Jaccard thresholds were 0.50 for HDBSCAN and 0.40 for DBSCAN. These flags are not membership probabilities. The best overlap with the other algorithm is especially low for D (Jaccard 0.074). The viewer plots the 31 stars listed for A and 110 non-list stars from 1.8 aperture radii out to 0.467 degrees, using the wide kinematic window for comparison stars. This diagram is uncorrected for extinction.

The sample was chosen retrospectively. Of 322 reviewed search records, 45 were prioritised and 17 of those had substantial CCATS membership overlap. Four of the remaining 28 passed both photometric screens and the catalogue and fit checks. The screens compared colour differences between stars at similar G and the quality of isochrone fits against magnitude-matched field samples. Both used the same photometry. The apparent coherence is affected by selection, extinction and unresolved binaries.

## Measurements and controls

Positions are in degrees, Gaia proper motions in mas/yr (pmra includes cos δ), parallaxes in mas and velocities in km/s. The source reference epoch is J2017.5. We used uncorrected catalogue parallaxes. Recentring used medians of tangent-plane positions of recurrent stars. The published kinematics are medians after parallel transport to a common tangent basis. Parallax scatter is 1.4826 times the median absolute deviation between stars. The number of digits stored allows exact recounts and exceeds the physical precision.

In [controls.csv](controls.csv), aperture 0 is central. The eight equal comparison apertures are 2.8 radii away at intervals of 45° starting toward increasing Galactic longitude. For central population N, comparison population B and comparison window count K, expected = N × (K + 0.5)/(B + 1). The window includes any field source passing both the absolute parallax and vector proper motion limits, regardless of list membership. The narrow, baseline and wide limits in mas and mas/yr are (0.060, 0.18), (0.085, 0.25) and (0.120, 0.35). After removing the supplied lists, only 1, 5, 2 and 1 baseline stars remain respectively. Just one baseline star per field is fainter than G = 18.4.

We froze supplementary controls after inspecting the eight-aperture results. For each window we tested 4,096 equal-area sky placements outside two radii, 4,096 motion offsets uniform in area between 0.75 and 2.0 mas/yr, and 4,096 permutations within magnitude bins. Sky and motion tests compare hypergeometric enrichment conditional on the total star count, respectively in the field and within 3.8 radii. The permutation test compares counts within the central aperture. The separate local background in results.csv uses the 1–3.8 radius annulus.

Ranks are (1 + trials at least as extreme)/4,097. All four candidates and two known recoveries (CWNU 578 and CCATS 1987) met the rank limits of 0.01 at baseline and 0.05 in both other windows for all three tests. No baseline trial reached the corresponding enrichment or shuffle count for the candidates. Simple raw counts sometimes tied or exceeded the target. The weakest wide-window candidate result was 116/4,096 motion trials for C. Overlapping placements, reuse of discovery data and the choice of positive examples preclude interpreting these ranks as discovery probabilities or estimates of completeness.

Eight stars have radial velocities. We required a valid single-star velocity, no invalidity flag or assumed SB2, positive uncertainty ≤ 10 km/s, at least five transits, outlier probability ≤ 0.2 and spectral signal-to-noise ≥ 3. A's two qualifying velocities are −78.31 ± 7.04 and −63.59 ± 2.11 km/s. Only the first belongs to a recurrent star. The difference and possible variability warrant repeat spectra. No velocities were assumed for missing stars.

## Prior reports checked on 2027-01-01

We compared both positions and kinematics and also checked individual members where available. The primary centre window used 0.5°, 0.12 mas and 0.5 mas/yr. The checks used [CCATS I](https://doi.org/10.5281/zenodo.25562149), [AstroLink II](https://doi.org/10.5281/zenodo.24863117), the [UCC](https://ucc.ar/), Hunt & Reffert, SIMBAD via IDIA, [Sharma](https://doi.org/10.5281/zenodo.25132108) and the [second list](https://doi.org/10.5281/zenodo.25753004), [Ramakrishnan](https://doi.org/10.5281/zenodo.25738660) and [additional groups](https://doi.org/10.5281/zenodo.25751635). No listed source matched any of the 1,548,239 CCATS membership rows by DR4 ID. The available [Skydex group tables](https://skydex.org/gaia-dr4-70-star-groups) and the other Gaia DR4 cluster entries examined yielded no counterpart. We also searched arXiv, OpenAlex and Zenodo for the two brightest recurrent IDs per group and rounded coordinates. Text searches can miss supplementary tables. Many SIMBAD entries lack full astrometry.

| Group | Projected neighbour | Separation | Difference in vector proper motion |
|---|---|---:|---:|
| A | NGC 5822 | 0.764° | 1.725 mas/yr |
| B | HSC 354 | 0.696° | 1.041 mas/yr |
| C | CWNU 4429 | 0.154° | 3.134 mas/yr |
| D | Ryu 353 | 0.627° | 1.902 mas/yr |

We checked 370 DR2 entries for Theia 5869, 7002, 5647, 5918, 2206 and 6405 in [Kounkel et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/160/279). None lies within 3 arcsec of the 89 stars. A few overlap in projection. A relationship to more extended structures remains possible. The full official DR4 cluster membership tables were unavailable for this check. No priority claim is made.

## Data credit

This work has made use of data from the European Space Agency (ESA) mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia [Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium) (DPAC). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. See the [Gaia DR4 release](https://www.cosmos.esa.int/web/gaia/dr4). We thank the National Astronomical Data Center, China-VO, the ESA Gaia Archive and the catalogue authors. The attached lists and measurements are derived from public data.
