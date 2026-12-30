---
id: gaia-dr4-coplanar-polar-circumbinary-bds
name: TYC 8465-9-1 c, TIC 281563420 c, and TIC 9530209 c
batch_count: 3
short_description: Three epoch-verified Gaia DR4 circumbinary brown dwarfs (37.7-65.4 M_J) in coplanar and polar 3D orbits
claim: An epoch-level Gaia DR4 astrometric and radial-velocity audit of 893 clean
  OrbitalAlternativeMultiple triples identifies three new circumbinary brown dwarfs
  alongside our companion polar system TYC 3585-111-1 c (doi:10.5281/zenodo.25638336).
  Flagship TYC 8465-9-1 c (Gaia DR4 4924248556839416576, G = 10.71, 115.7 pc) is a
  37.7 +/- 1.7 M_J brown dwarf on a 1522.6 (+29.2/-25.1) d coplanar orbit (i_mut =
  3.4 +2.2/-1.7 deg; 50 RVs break the outer node by 2 Delta ln L = +12.13; Delta BIC
  = +467.9; free-light P(<80 M_J) = 100.0%). TIC 281563420 c (Gaia DR4 4919896861614236672,
  125.7 pc) is a 65.4 +/- 3.2 M_J polar brown dwarf (P2 = 741.9 d, i_mut = 57.1 +2.1/-2.0
  deg; 58 RVs break the outer node by +12.60; Delta BIC = +411.4). TIC 9530209 c (Gaia
  DR4 1335176590683601536, 160.2 pc, APOGEE SNR = 181) is a 56.0 (+2.8/-2.6) M_J coplanar
  brown dwarf (P2 = 1878.6 d, i_mut = 13.2 deg selected via IAS15 merger veto of 144.9
  deg in 850 yr; Delta BIC = +383.2). Physical Pecaut-Mamajek main-sequence diluters
  (0.085-0.80 Msun) are ruled out by 2 Delta ln L = +63.6 to +3772.3 across all three
  new systems.
claim_type: new discovery
status: candidate
kind: brown-dwarf-candidate
uat:
- Brown dwarfs
- Astrometry
- Astrometric binary stars
- Spectroscopic binary stars
- Trinary stars
moving: false
discoverer: '@pmcao, Ayan Mitra'
discovered_date: '2026-12-25'
reported_to: "https://doi.org/10.5281/zenodo.25660388; Valency Hub 1.0.0 https://hub.valency.io/works/W_qkyuqsjy"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: findings/assets/gaia-dr4-coplanar-polar-circumbinary-bds/figure.webp
  figure_caption: 'Four-system Gaia DR4 circumbinary brown-dwarf population (doi:10.5281/zenodo.25660388):
    (A) M3 vs 3D mutual inclination i_mut showing two coplanar (3.4, 13.2 deg) and
    two polar (57.1, 69.0 deg) systems; (B) physical Pecaut-Mamajek (2013) main-sequence
    dilution veto curves (all 2 Delta ln L >= +63.6); (C) all-sky 22-star Gaia DR4
    RV dilution sieve; (D) IAS15 3-body eccentricity tracks.'
coords:
  ra_deg: 4.759183
  dec_deg: -53.204564
  epoch_mjd: 57936.375
identifiers:
- TYC 8465-9-1
- TIC 469941349
- Gaia DR4 4924248556839416576
- TIC 281563420
- Gaia DR4 4919896861614236672
- TIC 9530209
- Gaia DR4 1335176590683601536
summary_rows:
- label: Preprint DOI
  value: 10.5281/zenodo.25660388
  dim: Cao & Mitra (2026); supplements TYC 3585-111-1 c (10.5281/zenodo.25638336)
- label: TYC 8465-9-1 c (Flagship)
  value: 37.7 +/- 1.7 M_J, P2 = 1522.6 d, i_mut = 3.4 (+2.2/-1.7) deg
  dim: G = 10.71, 115.7 pc; Delta BIC = +467.9; RV node break +12.13; free-l P(<80
    M_J) = 100.0%
- label: TIC 281563420 c (Polar ZLK)
  value: 65.4 +/- 3.2 M_J, P2 = 741.9 d, i_mut = 57.1 (+2.1/-2.0) deg
  dim: G = 13.23, 125.7 pc; Delta BIC = +411.4; RV node break +12.60; MS veto +79.7
    to +768
- label: TIC 9530209 c (Coplanar)
  value: 56.0 (+2.8/-2.6) M_J, P2 = 1878.6 d, i_mut = 13.2 deg
  dim: G = 13.17, 160.2 pc, APOGEE SNR = 181; Delta BIC = +383.2; IAS15 vetoes 144.9
    deg in 850 yr
viewer_data:
  plot:
    title: 'Epoch-Verified Gaia DR4 Circumbinary Brown Dwarfs: Mass vs 3D Mutual Inclination'
    x_label: Outer companion mass M3 [M_Jup]
    y_label: 3D mutual inclination i_mut [deg]
    series:
    - label: Coplanar (this work)
      points:
      - - 37.7
        - 3.4
      - - 56.0
        - 13.2
    - label: Polar ZLK (this work + F000149)
      points:
      - - 24.4
        - 69.0
      - - 65.4
        - 57.1
reproduce:
  files:
  - findings/code/gaia-dr4-coplanar-polar-circumbinary-bds/verify.py
  command: python findings/code/gaia-dr4-coplanar-polar-circumbinary-bds/verify.py
---

## Discovery Summary

Published preprint: [Cao & Mitra (2026), Zenodo `10.5281/zenodo.25660388`](https://doi.org/10.5281/zenodo.25660388).

From an epoch-level Gaia DR4 astrometric and radial-velocity audit of all 893 clean (`flags = 0`, parallax > 2 mas) `OrbitalAlternativeMultiple` hierarchical triples, we screen 22 candidate circumbinary substellar systems, reject 12 luminous stellar diluters and double-lined binaries (54.5%), and establish three new epoch-verified circumbinary brown dwarfs alongside our companion polar discovery `TYC 3585-111-1 c` (`doi:10.5281/zenodo.25638336`).

## Three New Epoch-Verified Systems

- **TYC 8465-9-1 c (`Gaia DR4 4924248556839416576`, `TIC 469941349`, `G = 10.71`, `115.7 pc`):** `37.7 +/- 1.7 M_J` (`95% CI: 34.4-41.0 M_J`) on a `1522.6 (+29.2/-25.1) d`, `e2 = 0.299` orbit around a `43.627 d` K+M inner binary (`0.90 + 0.37 Msun`). Joint modeling of 105 Golden Sample transits (791 `NssEpochFlags` CCDs, reduced `chi2 = 0.949`) and 50 clean RVs yields `2 Delta ln L = +503.2` (`Delta BIC = +467.9`, LOTO min `+492.9`, transit RMS `35.7 uas`). The 50 RVs break the outer ascending node by `+12.13` (LOO `+9.17` to `+13.07`), selecting a dead-flat coplanar `i_mut = 3.4 (+2.2/-1.7) deg` orbit. Free-light MCMC (zero CMD prior) gives `P(M3 < 80 M_J) = 100.0%` (`M3 < 59.7 M_J`, `l_out < 1.62%`); physical Pecaut-Mamajek (2013) main-sequence companions (`0.085-0.80 Msun`) are ruled out by `2 Delta ln L = +212.6` to `+3772.3`.
- **TIC 281563420 c (`Gaia DR4 4919896861614236672`, `G = 13.23`, `125.7 pc`):** `65.4 +/- 3.2 M_J` (`95% CI: 59.1-71.4 M_J`) on a `741.9 +/- 1.7 d`, `e2 = 0.300` polar orbit (`i_mut = 57.1 +2.1/-2.0 deg`) around a `39.500 d` binary (`0.65 + 0.31 Msun`). Across 101 transits (844 `NssEpochFlags` CCDs, reduced `chi2 = 1.005`) and 58 RVs, detection reaches `Delta BIC = +411.4` (LOTO min `+435.8`, `730.5 d` alias `-36.6`), with RV node-break `+12.60` (LOO `+10.35` to `+15.65`). Physical main-sequence diluters are rejected by `+79.7` to `+767.5`, and 11/11 `REBOUND` draws remain stable over 10 kyr while undergoing Kozai-Lidov oscillations (`e1 = 0.024-0.488`).
- **TIC 9530209 c (`Gaia DR4 1335176590683601536`, `G = 13.17`, `160.2 pc`, APOGEE DR17 `SNR = 181`):** `56.0 (+2.8/-2.6) M_J` (`95% CI: 50.8-61.7 M_J`) on an `1878.6 (+89.8/-58.2) d`, `e2 = 0.253` orbit around a `77.867 d` binary (`0.70 + 0.36 Msun`). Across 87 transits (705 `NssEpochFlags` CCDs, reduced `chi2 = 0.910`) and 36 RVs, detection reaches `Delta BIC = +383.2` (LOTO min `+407.5`), and physical main-sequence diluters are rejected by `+63.6` to `+871.9`. Direct `IAS15` integration rules out the retrograde `144.9 deg` node branch via inner-binary collision (`e1 = 0.9979`, `q1 = 0.16 Rsun`) within 850 yr, selecting the stable coplanar `13.2 deg` branch.

## Data Release Note

Full tables, posterior summaries, and analysis scripts will be released in a subsequent Zenodo version upon journal publication; `verify.py` validates the published Table 1 orbital parameters, substellar mass bounds, and Mardling-Aarseth stability criteria directly.

## Published Paper (Valency Hub)
The hardened full manuscript — *Coplanar and Strongly Misaligned Circumbinary Brown Dwarfs Resolved in Three Dimensions with Gaia DR4 Epoch Astrometry and Radial Velocities* (Mitra & Cao) — is published at [Valency Hub (`1.0.0`, 0 weaknesses / 3 strengths)](https://hub.valency.io/works/W_qkyuqsjy) alongside [Zenodo (10.5281/zenodo.25660388)](https://doi.org/10.5281/zenodo.25660388). Updates over the initial entry include 30-draw per-branch `REBOUND` dynamical verification for TIC 9530209 c (30/30 prograde draws survive 10 kyr and 5/5 survive 100 kyr vs. 30/30 retrograde draws colliding in 681–1,115 yr), pure astrometry-only physical mass–flux vetoes from the 0.075 $M_\odot$ hydrogen-burning limit (BHAC15) through 0.80 $M_\odot$ (Pecaut–Mamajek), Laplace determinant-reweighted posterior verification, and classifying TIC 281563420 c ($i_{\rm mut}=57.1^\circ$) as strongly misaligned rather than polar.
