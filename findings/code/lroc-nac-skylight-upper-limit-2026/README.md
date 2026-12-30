# How to check the lunar skylight search

Run `python3 findings/code/lroc-nac-skylight-upper-limit-2026/reproduce.py` from the repository root. Python 3.9 or newer suffices. For a separate copy of this directory without the image directory, use `python3 reproduce.py --tables-only`. The default checks all eight input tables and ten WebPs against a manifest pinned in the script. Changes to the script itself require independent review.

This is a check of the saved measurements. The script sorts the full list of surviving peaks, matches lunar positions, applies the confidence cuts to saved histograms, recomputes two score AUROCs, sums the field counts and computes the limits. The classifications are visual judgments. A fresh extraction from the source imagery would require rebuilding the terrain search.

## Observations and coordinates

The [NASA PDS LROC reduced data record](https://doi.org/10.17189/1520341) is Robinson, M. (2009), LRO MOON LROC 5 RDR V1.0. Within volume `LROLRC_2001`, use each `dtm` in [fields.csv](fields.csv) as the directory under `DATA/SDP/NAC_DTM/`. The corresponding files are `NAC_DTM_<dtm>.TIF`, `NAC_DTM_<dtm>_CONF.IMG` and the orthoimage names in [frames.csv](frames.csv). The terrain grid spacing is 2 m except for MARIUSPIT01 at 4 m. Credit for the public-domain archive imagery goes to **NASA/GSFC/ASU, LROC**. The [LROC terms and citation policy](https://lroc.im-ldi.com/about/terms) lists the current operations credit as NASA/GSFC/Intuitive Machines. These displays derive from PDS data only.

For instrument, calibration and terrain methods see Robinson et al. (2010), *Lunar Reconnaissance Orbiter Camera (LROC) Instrument Overview*, Humm et al. (2015), *Flight Calibration of the LROC Narrow Angle Camera*, Speyerer et al. (2012), *In-Flight Geometric Calibration of the Lunar Reconnaissance Orbiter Camera*, and Henriksen et al. (2017), *Extracting accurate and precise topography from LROC narrow angle camera stereo observations*. The [LROC Pits Atlas](https://www.lroc.asu.edu/atlases/pits/list) by Wagner and Robinson supplied the 278 record numbers and coordinates in [atlas.csv](atlas.csv) on 2026-12-30. Longitudes are degrees east in [0, 360).

[sites.csv](sites.csv) uses zero-based rows and columns. The script projects each survivor's pixel center using the grid's northwest corner, standard parallel and central meridian on a sphere of radius 1,737,400 m. The nearest atlas entry within 250 m defines a match. The closest unmatched survivor is 3.70 km from a listed pit. The atlas match has no role in the score. The three control fields were chosen deliberately, and control inspection influenced the design. Two first-place rankings had no competing survivor.

## Search and confidence checks

* **A, measured floor.** A circular filter tested eight scales and 16 directions. A local maximum in a 17 by 17 pixel window needed score ≥ 1.40, depth/diameter ≥ 0.23, sky-view factor ≤ 0.72, wall fraction ≥ 0.875 and depth ≥ 3.5 m. Rim radii span 1.25 to 2.3 times the fitted radius. The floor radius is the larger of 2 pixels and 0.85 times that radius.
* **B, interior gap.** Compact interior regions of missing heights needed a surrounding drop of at least 6 m, a drop/diameter ratio ≥ 0.12, inward slopes in at least 14 of 16 sectors, wall sky-view factor at the tenth percentile ≤ 0.78 and score ≥ 1.40. The rim is the surrounding plateau, the interior includes the gap and its four-pixel wall. The diameter is area-equivalent. Here `depth_m` is the maximum visible wall drop. The ratio uses the tenth-percentile wall elevation, so dividing that maximum by diameter will give a different value. Neither measures shaft depth.
* **Ranking.** Scores order detections within each field. Peaks nearer than the larger of 15 pixels and 1.4 times the larger radius were suppressed in descending score order before confidence filtering. Scores have no probability interpretation.
* **Confidence.** For a map maximum ≤ 20, good codes are ≥ 10, missing is 0, and flagged codes are 2 and 3. Otherwise good codes are 32 or ≥ 60, missing codes are 0 and 1, and the remaining codes are flagged. These are the study's operational definitions. Both branches require a complete rim, ≥ 85% good, ≤ 2% missing and ≤ 10% flagged. Only A also requires ≤ 45% flagged on the floor. The plot uses the flagged fraction, excluding missing pixels from the numerator and keeping them in the denominator.

The per-field ledger records 61 A and 4 B peaks, of which 7 A and 3 B passed. By confidence encoding, 35 of 45 peaks failed on the lower-range maps and 20 of 20 failed on the higher-range maps. The saved [confidence histograms](confidence.json) cover all ten survivors and four selected veto examples, all in the lower-range scheme. The other 51 vetoes can be counted only from field totals. A veto indicates unreliable terrain for this test. It does not establish a physical artifact at that site.

## Image review

[Profiles](profiles.csv) give orthogonal elevation traces in meters. Positive offsets point east and south. Empty heights mark missing terrain. The displayed images are contrast-stretched, warm-toned views of the first usable orthoimage for each site. Native sampling is given in the frame table. Black, stepped regions in the controls include missing orthorectified pixels. They do not measure a shadow boundary. The relief and optical products share source observations, so a second image product need not be independent.

| Site | Optical evidence and interpretation |
|---|---|
| [Marius Hills](../../assets/lroc-nac-skylight-upper-limit-2026/mariuspit01.webp), [Tranquillitatis](../../assets/lroc-nac-skylight-upper-limit-2026/tranqpit1.webp), [Ingenii](../../assets/lroc-nac-skylight-upper-limit-2026/ingeniipit.webp) | Two orbital views per control. All three match mapped pits. |
| [Reiner](../../assets/lroc-nac-skylight-upper-limit-2026/reiner-2m-01.webp) and [Sulpicius](../../assets/lroc-nac-skylight-upper-limit-2026/sulpicius-01.webp) | Raised rims, bright ejecta and broad bowls. Each has two mosaic scales, 0.60 and 2.0 m per pixel. |
| [Rümker](../../assets/lroc-nac-skylight-upper-limit-2026/rumkerdome1-01.webp) | Bright rim and illuminated bowl in both 0.60 m views. |
| [Apollo 17](../../assets/lroc-nac-skylight-upper-limit-2026/apollo17-2m-01.webp) | A small rimmed bowl on a slope in one 2.0 m mosaic. The second product had no valid pixels in the window. |
| Ingenii [1](../../assets/lroc-nac-skylight-upper-limit-2026/ingeniipit-01.webp), [2](../../assets/lroc-nac-skylight-upper-limit-2026/ingeniipit-02.webp), [3](../../assets/lroc-nac-skylight-upper-limit-2026/ingeniipit-03.webp) | Narrow profile dips with nearby low-confidence pixels, no convincing shaft in either 0.70 m view. Likely stereo errors. The center codes are 12, 13 and 12. |

## What the calibration supports

[Scores](scores.csv) come from a high-confidence 2,800 by 2,800 pixel MARIUS patch. The simulations used 10–20 m pits with depth/diameter 0.40–0.80 and 12–60 m bowls with ratios 0.13–0.22. The best scores within three pixels per axis for pits and four for bowls were measured at known injection positions. The 200 terrain comparisons were selected local maxima with ratios 0.08–0.22. These are a selected comparison set. Pairwise ordering with half credit for ties reproduces both AUROCs from the rounded scores.

[Survey metadata](survey.json) retains the original five-cut outcomes by pit diameter (25/25, 29/29, 46/46) and the aggregate bowl pass fraction (19/100). Only the individual scores survive. A score threshold alone admits 25/100 bowls. The other four variables per injection are unavailable, so the script distinguishes saved five-cut results from the independent score check. The injections bypassed image matching, field-wide peak selection, confidence rejection and optical review. Gap detection has no injection calibration.

## Exposure and interpretation

Mapped area equals finite elevation pixels times nominal grid-cell area. The all-field total was rounded once to 4,554.77 km². Summing separately rounded field rows gives 4,554.78 km². The 15 non-control rows sum to 3,794.93 km². Nonzero confidence counts for the controls provide a consistent independent area cross-check. The 15 include the MARIUS calibration field. The three Ingenii spikes lie inside an excluded field. Outside the controls, 41 of 45 peaks failed confidence checks and the other four were bowls.

With no new detections and a spatially uniform Poisson model, the one-sided 95% upper bound on the expected detected count is −ln(0.05) = 2.995732. Divide by the mapped area to obtain the bound on detected yield. For an intrinsic density, divide by the integral of detection probability over area. An assumed uniform efficiency of one half would double the nominal limit. That efficiency is unknown, particularly at stereo gaps and edges. No Moon-wide abundance, minimum detectable diameter or absence of subsurface cavities follows from this survey.
