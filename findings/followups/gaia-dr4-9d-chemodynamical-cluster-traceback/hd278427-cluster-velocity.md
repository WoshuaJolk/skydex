---
parent: gaia-dr4-9d-chemodynamical-cluster-traceback
id: hd278427-cluster-velocity
title: "HD 278427 and NGC 752 came closest about 45 Myr ago, but how close depends on the reference stars"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "Two estimates of the cluster's radial motion differ by 0.46 km/s on average. Swapping just that component shifts the median pass from 12.3 to 27.3 pc. The chemical comparison depends strongly on two titanium lines."
images:
  figure: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/assets/hd278427-cluster-velocity/distance.webp
  figure_caption: "Minimum separation of HD 278427 from NGC 752 over 300 Myr. Each row uses 8,192 draws, with both target and cluster treated consistently. The dashed line marks the original 25 pc cut."
evidence:
  - label: Giant-only reference
    value: "14 red giants. Raw parallaxes give a median of 19.3 pc, or 27.1 pc with tentative bias subtracted."
  - label: Mixed reference
    value: "25 stars. The projected velocity is 5.84 km/s, compared with 5.38 km/s for the giants alone."
  - label: Cluster velocity swap
    value: "Replacing one velocity component changes the fraction passing within 25 pc from 96.0% to 35.3%."
  - label: Seven chemical coordinates
    value: "108 of 872 matched giants score as close or closer. Varying only Ti across the star's catalogue interval changes the count to 290 or 2."
reproduce:
  command: python3 findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/replay.py
  data_inputs: "ESA Gaia DR4 gaia_source, ap_rvs, ap_chem and DR3 gaia_source, Hunt & Reffert (2024) and the six target IDs in the parent table. Optional comparison with Boffin et al. (2022), Kos (2024) and Risbud et al. (2025)."
  files:
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/NOTES.md
      label: Methods, provenance and archive retrieval
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/replay.py
      label: Offline orbit integration, chemistry checks and figure
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/chemistry.py
      label: Abundance ranks, sensitivity tests and exact archive selection
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/chemistry.csv
      label: HD 278427, 14 reference giants and 872 matched control stars
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/targets.csv
      label: Candidate and comparison star measurements
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/cores.csv
      label: Joined Gaia reference samples before final velocity cuts
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/summary.csv
      label: Orbit results including forward and direction controls
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/build_inputs.py
      label: Rebuild inputs from ESA and VizieR exports
    - path: findings/followups/gaia-dr4-9d-chemodynamical-cluster-traceback/code/hd278427-cluster-velocity/position_check.py
      label: Independent position and prior-catalogue checks
---

## A passage near the 25 pc boundary

My four fits place HD 278427 closest to NGC 752 44.5–47.3 Myr ago, consistent with @SinatrasC and collaborators. The 25 pc cut is sensitive to reference stars and parallaxes.

I selected [Hunt & Reffert (2024)](https://doi.org/10.1051/0004-6361/202348662) members inside the tidal radius. With raw parallaxes, the 14 red giants among 25 Gaia DR4 reference stars give 127.6 pc and 4.36 km/s today, matching the reported 127.5 pc and 4.36 km/s. The original core IDs are unspecified. I tested [ESA’s tentative parallax bias](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html) on every star.

| Reference | Parallaxes | Median closest distance (central 68%) | Fraction below 25 pc |
| --- | --- | --- | --- |
| 25 stars | Raw | 9.3 pc (5.0–14.4) | 99.7% |
| 25 stars | Bias subtracted | 12.3 pc (6.2–19.3) | 96.0% |
| 14 giants | Raw | 19.3 pc (13.0–25.5) | 81.9% |
| 14 giants | Bias subtracted | 27.1 pc (20.4–33.7) | 37.8% |

## Which velocity matters?

Along one sightline the giants average 5.38 km/s and the other 11 stars 6.43 km/s. Overlapping Gaia DR3 stars show a similar difference. With bias subtracted, I replaced only the mixed sample's line-of-sight velocity with the giant estimate in each draw, a mean change of −0.46 km/s. The median pass shifted from **12.3 to 27.3 pc**. The reverse swap gave 12.8 pc.

Each draw combined correlated target astrometry, an independent radial velocity and a bootstrap of whole cluster stars. I integrated for 300 Myr in a smooth [Milky Way model](https://gala.adrian.pw/en/latest/_modules/gala/potential/potential/builtin/special.html). Varying halo mass by ±12% moved the bias-subtracted giant median to 25.0–29.4 pc.

## Two titanium lines influence the chemical match

I compared HD 278427 with 872 field giants matched in temperature, gravity, brightness and parallax. Only 8 matched the cluster at least as closely in [M/H], [α/Fe] and [Mg/Fe]. Among the closest fifth, 113 of 175 did at least as well on Fe, Si, Ca and Ti after allowing for correlations with those three coordinates.

Across all seven, 108 controls matched as well or better. Changing only the target's [Ti/Fe] from −0.107 dex to its [Gaia](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrophysical_parameters/ssec_dm_ap_chem.html) 16th or 84th percentile (−0.152 or −0.047 dex) changed that count to **290 or 2**, respectively. These empirical ranks depend on a small reference sample and cannot establish common birth. Independent spectroscopy of titanium and radial velocities on a common scale would address both sensitivities.

## Earlier work and Hyades

I found no plotted point within 1° of HD 278427 in [Boffin et al. (2022)](https://arxiv.org/abs/2205.11949v2), Figs. 3–4. Comparison star 331052784938332800 matched both panels.

[Risbud et al. (2025)](https://doi.org/10.1051/0004-6361/202453302) already identify 398125914810267904 in the Hyades leading tail. With a 94-star DR4 core, 99.7% of draws pass within 25 pc, but only 44.8% do so within 10 Myr of the reported 72 Myr epoch. Full-window fractions for 469486109244322176 and 488210684884782976 are 100% and 46.5%.

Data from ESA/Gaia/DPAC and VizieR. OpenAI Codex agents performed the archive queries, analysis, checks, figure preparation and writing under @uson1x's direction.
