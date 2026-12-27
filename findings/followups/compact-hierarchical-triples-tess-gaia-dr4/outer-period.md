---
parent: compact-hierarchical-triples-tess-gaia-dr4
id: outer-period
title: 'TIC 311502928: two earlier dips suggest a 664.8-day outer orbit, but the one direct test leans against it'
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: Gaia (January 2016) and ASAS-SN (February 2025) each saw this triple star about 0.04 to 0.06 mag fainter once. With the TESS eclipse these fit an outer period of 664.79 days, not 667.35. The one visit during the eclipse then due, on 18 December 2026, leans against it.
evidence:
- label: Dip of 2016-01-16
  value: '0.035 to 0.050 mag in G, BP and RP; one Gaia visit, the faintest of 101'
- label: Dip of 2025-02-21
  value: '0.05 to 0.06 mag in each of two ASAS-SN cameras (errors 0.010 to 0.017); six images'
- label: Outer period, if both are eclipses like the one in TESS
  value: '664.79 days (99.7% range 664.66 to 665.00). Published: 667.35 ± 0.69'
- label: 2026-12-18, date from that period
  value: '0.013 to 0.023 ± 0.02 mag in the one ASAS-SN visit; 0.045 to 0.065 expected. 1.5 to 3 sigma against a dip of 0.055 mag'
- label: 2026-12-23 to 27, published dates
  value: 'No dip in 12 ASAS-SN visits, all with quality flags'
- label: Next eclipse
  value: '12 October 2028, about 21 h UT (range 12 October 11 h to 13 October 12 h). Published period: 20 October 2028 ± 2.1 days'
images:
  figure: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/assets/outer-period/figure.webp
  figure_caption: 'Brightness around four line-ups of a 664.79-day orbit, after removal of the 0.37-day wave of the close pair; fainter is down. Grey curve (not drawn in the TESS panel): smooth shape of the TESS dip, its depth set by hand. The 2016 point lies at zero because it helps to define the period. Dashed line and shading: date from the published period and its error (off the plot in 2016). Dotted line: the alternative date in the preprint, which has an error of 2.6 days. Each ASAS-SN point is two or more images. Open circles: at least one image was not marked good by ASAS-SN or is among its shallowest tenth. TESS points are hourly means.'
reproduce:
  command: 'cd findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/ && uv run --with numpy python measure.py && uv run --with numpy python second_measure.py'
  files:
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/README.md
    label: What each file is, the four analyses compared, checks that went against the result
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/measure.py
    label: Dips, period, controls and next dates, from the tables
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/second_measure.py
    label: The same with separate code
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/gaia_transits.csv
    label: All 101 Gaia visits
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/gaia_neighbours.csv
    label: 31 neighbour stars in the Gaia scan of January 2016
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/asassn_visits.csv
    label: ASAS-SN visits, 2016 to 27 December 2026
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/second_visits.csv
    label: The same visits, reduced separately
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/asassn_images.csv
    label: Single ASAS-SN images around the dates discussed
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/tess_dip.csv
    label: TESS dip, 20-minute means
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/comps.csv
    label: ASAS-SN comparison stars
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/orbit.py
    label: Light-travel delay, from the published orbit
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/depth_model.py
    label: Expected depth in December 2026
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/fetch.sh
    label: Download of the public data
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/photometry.py
    label: From ASAS-SN light curves to visits
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/second_photometry.py
    label: The same with separate code
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/tess_dip.py
    label: From TESS pixels to the dip
  - path: findings/followups/compact-hierarchical-triples-tess-gaia-dr4/code/outer-period/make_figure.py
    label: The figure
  data_inputs: ASAS-SN light curves of 56 stars, Gaia DR4 epoch photometry of the star and one TESScut cut-out (fetched by fetch.sh). Not needed for the two measuring scripts.
---

## Findings
**The one direct test leans against the period proposed here.** That period puts an eclipse on 18 December 2026. The one ASAS-SN visit of that night, close to the expected middle, shows 0.013 to 0.023 mag instead of 0.045 to 0.065. This counts against a dip of 0.055 mag by 1.5 to 3 sigma, depending on how the error is measured.

Anton Wilhelm Doos found this triple: a close pair, partly covered in April 2023 (TESS) by the third star on its wide orbit. From an outer period of 667.35 ± 0.69 days he predicted the next one for 23 December 2026, ± 1.4 days; he reports no other in Gaia's 101 visits. We removed the pair's 0.37-day wave from the Gaia and ASAS-SN brightness and found two more dips.

| UT | Seen by | Fainter by (mag) |
|---|---|---|
| 2016-01-16, 08 h | Gaia, one visit | 0.035 to 0.050 in all three Gaia filters (G, BP, RP) |
| 2023-04-28, 11 h | TESS (published) | 0.04; 0.058 without the neighbours' light |
| 2025-02-21, 08 h | ASAS-SN, two cameras | 0.05 to 0.06 |
| 2026-12-18, 02 h | ASAS-SN, one visit | 0.013 to 0.023 ± 0.02 |
| 2026-12-23 to 27 | ASAS-SN, 12 visits, flagged | no dip seen |

- **Period.** If all three dips are the same kind of eclipse, the outer period is 664.79 days (99.7% range 664.66 to 665.00). ASAS-SN and TESS alone give 664.6 to 665.1. Only one of Gaia's 101 visits falls on a line-up (the third star in front of the pair) for such a period, and it is the one faint visit; chance would do that about 1 time in 100.
- **December 2026.** The eclipse was then due on 18 December near 02 h UT (17 December 20 h to 18 December 12 h). We wrote this down before opening the December data.

## Ruled out

| Explanation | Test |
|---|---|
| A bad Gaia scan | 31 neighbour stars in it: median offset under 0.001 mag, largest 0.011 (G) |
| A chance ASAS-SN dip | Of 1,149 half-days with unflagged images from two or more cameras, only this one has every camera over 0.03 mag faint. With the date of the TESS eclipse shifted at random 3,000 times, no period fits the ASAS-SN data as well |
| The published 667.35 days | Three ASAS-SN cameras are flat at its February 2025 date |

## Limits
- Each new dip was seen on one occasion only. The period is a candidate. It also puts eclipses in November 2017, September 2019 and July 2021, but none of the data used here fall inside those.
- It lies 3.7 published errors from the published value, which we cannot explain, and 2.0 from Gaia's own orbit (668.20 ± 1.70 days).
- The published range is only partly tested. For a 0.05-mag dip, February 2025 rules out 666.3 to 666.9, 667.2 to 667.6 and 668.4 to 669.1 days (3 sigma). No data test 667.7 to 668.1.
- "Flagged" means that an image was not marked good or is among the shallowest tenth. One of the six images of 2025 has another flag (position fit); the dip is the same without it. December rows are preliminary.

**What would decide it:** other photometry from 17 and 18 December 2026, or the eclipse of October 2028. TESS sector 112 began on 22 December, too late for our date; a flat light curve there would count only against the published one.

## Already known
The triple, its TESS eclipse, its orbit (used here for the light-travel delay) and the prediction are Doos's work (parent entry; doi:10.5281/zenodo.25114994). Roberts lists the star as a triple candidate (doi:10.5281/zenodo.25626603); Boubée fitted its timing (doi:10.5281/zenodo.25597508). Avi Agola's follow-up to the same entry calls the December date still untested. On 27 December 2026 we found no other report of a second such eclipse or a revised outer period in Skydex, GitHub, ADS, arXiv or Zenodo (to 01 h UT); SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: Gaia DR4 (ESA/Gaia/DPAC, CC BY-NC 3.0 IGO); ASAS-SN Sky Patrol V3, release 85548276addd484b with live rows to 27 December 2026 (Shappee et al., in prep.; Kochanek et al. 2017; Shappee et al. 2014), supported by the Gordon and Betty Moore Foundation (GBMF5490, GBMF10501), the Alfred P. Sloan Foundation (G-2021-14192, G-2026-79678) and the U.S. National Science Foundation (AST-2407205); TESS (NASA; TESScut at MAST, Brasseur et al. 2019).
