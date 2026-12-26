---
id: alfalfa-pair-centroids
name: "Galaxy pairs appear closer in neutral hydrogen in ALFALFA"
short_description: "Radio positions put 167 galaxy pairs 7.4% closer together on average than optical positions do"
claim: "In 167 held-out ALFALFA pairs separated by 3.5–7 arcmin and less than 50 km/s, the mean H I centroid offset toward the partner is 11.55 arcsec per galaxy. A large-velocity-gap control gives 0.07 arcsec. Beam blending is a candidate explanation."
claim_type: link
kind: radio and optical galaxy positions
moving: false
hunt: multiwavelength-galaxy-connections
uat:
  - Galaxy pairs
  - H I line emission
  - Radio astrometry
  - Radio source catalogs
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/alfalfa-pair-centroids/pair-centroids.png
  figure_caption: "Left, mean signed offset of the two members in each held-out pair. Right, sample means and 95% pair bootstrap intervals. SDSS selects pairs by optical redshifts and reuses many of the original galaxies."
coords: null
identifiers:
  - "ALFALFA α.100, Haynes et al. 2018, Table 2"
  - "Yu et al. 2022, ApJS 261, 21, Table 2"
  - "MPA-JHU SDSS DR7 gal_info"
summary_rows:
  - label: Held-out sample
    value: "131 of 167 pair averages point inward"
    dim: "11.55″ per galaxy, 95% interval 9.25–13.86″"
  - label: Perpendicular direction
    value: "−0.03″"
    dim: "95% interval −2.05 to +2.03″"
  - label: Mean angular separation reduction
    value: "7.4%"
    dim: "Direct spherical distances, 95% interval 5.9–8.9%"
  - label: Projection control
    value: "+0.07″"
    dim: "293 pairs with velocity differences of 1500–4000 km/s"
reproduce:
  command: "python3 findings/code/alfalfa-pair-centroids/measure.py --fetch --optical --verify && python3 findings/code/alfalfa-pair-centroids/figure.py"
  files:
    - path: findings/code/alfalfa-pair-centroids/measure.py
      label: Retrieve catalogs, construct samples and run geometry, velocity and selection tests
    - path: findings/code/alfalfa-pair-centroids/figure.py
      label: Regenerate the plot from the derived data
    - path: findings/code/alfalfa-pair-centroids/pairs.csv
      label: AGC identifiers and derived measurements for all close pairs in each comparison
    - path: findings/code/alfalfa-pair-centroids/statistics.json
      label: Pair and sky-block bootstrap results, sign counts and velocity controls
    - path: findings/code/alfalfa-pair-centroids/README.md
      label: Selection sequence, data dictionary, sensitivity tests and limitations
  data_inputs: "Cornell ALFALFA code 1+2 release dated 2019-08-08, Yu et al. 2022 Table 2 and MPA-JHU DR7 gal_info_dr7_v5_2.fit.gz."
credit:
  observed_by: "Arecibo ALFALFA and SDSS collaborations"
  measured_by: "Haynes et al., Yu et al. and MPA-JHU for the input catalogs. OpenAI Codex agents for the pair analysis."
  found_by: "@uson1x using OpenAI Codex"
data:
  survey: "ALFALFA and SDSS"
  release: "Haynes et al. 2018, Yu et al. 2022 and MPA-JHU DR7"
  usage_rules: "Public data credited to the ALFALFA team, Yu et al., SDSS and MPA-JHU. Only identifiers and derived comparisons are redistributed."
known_check:
  date: "2026-12-26"
  sources:
    - "Skydex index, prior ALFALFA entries and the FASHI position audit"
    - "ALFALFA release and caveats, Yu et al. 2022 and Jones et al. 2015"
    - "arXiv and web searches for ALFALFA confusion, pair separations and directional H I centroid offsets"
  result: "The risk of blended H I signals is well known. No earlier measurement of this signed pair effect in these samples was located. The result does not establish its physical cause."
reported_to: "not yet"
---

## Plain-language summary

In a set of galaxy pairs, the two centers of radio emission from hydrogen usually lie closer together than the galaxies appear in visible light. The difference averages 7.4% of the optical separation, large enough to matter when using radio positions to study close neighbors.

## Introduction

The [ALFALFA survey](https://arxiv.org/abs/1805.11499) measured hydrogen positions and assigned optical counterparts. Nearby galaxies can [blend in a radio beam](https://arxiv.org/abs/1502.07359). We asked whether the positional differences point preferentially toward a neighbor even beyond the 3.5 arcmin radius used by [Yu et al.](https://arxiv.org/abs/2203.13404) to screen for companions.

## Methods

We selected mutually nearest optical neighbors within 500 projected kpc among 21,250 galaxies, then projected each radio position relative to its optical counterpart onto the direction toward the other galaxy. We limited each component to ±60″ before averaging the two members. The initial 50–350 km/s search showed little signal at the primary 7–30′ separations but a positive offset at 3.5–7′, so we excluded all 4,447 galaxies in the initial pair tests and tested the latter range on pairs differing by less than 50 km/s.

## Results

In the held-out sample, 131 of 167 pair averages pointed inward, with no comparable perpendicular shift. Directly measuring the two angular separations gave a mean reduction of 7.4% (95% pair bootstrap interval 5.9–8.9%). Selecting pairs by [SDSS optical redshifts](https://wwwmpa.mpa-garching.mpg.de/SDSS/DR7/) also gave inward offsets.

| Velocity selection | Pairs at 3.5–7′ | Inward offset with 95% interval | Mean at 7–30′ |
|---|---:|---:|---:|
| Held out, <50 km/s | 167 | 11.55″ (9.25 to 13.86) | 1.89″ |
| Initial, 50–350 km/s | 498 | 4.41″ (3.08 to 5.76) | 0.31″ |
| SDSS, 50–350 km/s | 230 | 5.44″ (3.47 to 7.44) | 0.64″ |
| Control, 1500–4000 km/s | 293 | 0.07″ (−1.43 to 1.57) | −0.38″ |

## Discussion

Among the 498 initial close pairs, the offset averaged 5.74″ where the hydrogen lines overlapped at half height and 0.21″ elsewhere. Blending, the way counterparts were assigned and genuine gas structure could all contribute. High-resolution 21 cm maps of these same pairs, measured before and after smoothing to the Arecibo beam, could separate those effects.

## AI disclosure

OpenAI Codex agents designed the tests, wrote the analysis, independently checked the pair matches and prepared this note for @uson1x.
