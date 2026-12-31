---
id: wdj162608-m-dwarf-triple-quadruple
name: WDJ162608.76+055240.06 + 2MASS J16260818+0552366 quadruple candidate
short_description: Nested 3+1 quadruple (((Aa+Ac)+Ab)+B) at 84.5 pc pairing a magnetic DA WD with a luminous M-dwarf triple.
subtitle: Candidate quadruple · (((Aa+Ac)+Ab)+B) · P_in = 216.7 d, P_out = 2,345 d · 84.5 pc
claim: "2MASS J16260818+0552366 (Gaia DR4 4438653541403500416) and its 9.26-arcsec magnetic DA white dwarf companion WDJ162608.76+055240.06 (Gaia DR4 4438653541403499776) form a candidate nested 3+1 quadruple (((Aa+Ac)+Ab)+B) at 84.5 pc. Independent refits of A's 87 binned Gaia DR4 transits recover both the 2,345-day outer orbit (Delta BIC = 10,092 vs single star) and the 216.7-day inner orbit (Delta BIC = 102.5 over one orbit; blind-scan rank 1, FAP < 0.007). A's 1.18-mag over-luminosity rules out two dark brown dwarfs (P = 0.007) and indicates a luminous M-dwarf triple. Unconfirmed candidate; spectroscopy is needed."
claim_type: archival candidate
status: candidate
kind: hierarchical-multiple-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 246.5340164905812
  dec_deg: 5.876621565160671
  epoch_mjd: 57936.375
identifiers:
- WDJ162608.76+055240.06
- SDSS J162608.75+055239.9
- GALEX J162608.7+055240
- 2MASS J16260818+0552366
- UCAC4 480-060390
- TIC 5894829
- TIC 1204304291
- Gaia DR4 4438653541403499776
- Gaia DR4 4438653541403500416
images:
  cutout: findings/assets/wdj162608-m-dwarf-triple-quadruple/cutout.webp
  cutout_label: DSS2 colour cutout (60 arcsec, north up, east left) showing the M-dwarf triple A and 8 MG magnetic white dwarf B 9.26 arcsec (784 au) away.
  fov_arcsec: 60.0
  scale_label: 12 arcsec (about 1,015 au at 84.5 pc)
summary_rows:
- label: Inner orbit (Aa+Ac)
  value: P = 216.7 d · a0 = 0.406 mas (e2 unconstrained)
  dim: Blind-scan rank 1 (dchi2 = 133.2 vs max 29.4 in 300 null runs; Delta BIC 102.5 over 1 orbit)
- label: Outer orbit (Ab)
  value: P = 2,345 d · e = 0.24 · a0 = 4.09 mas
  dim: 87 binned transits · Delta BIC 10,092 vs single star · agrees with DR3 Acceleration7 (0.3 sigma)
- label: Light budget
  value: A is 1.18 mag over-luminous (top 2.2% of 23,875 controls)
  dim: Refutes ESA brown-dwarf dark masses (P(both dark) = 0.007); indicates 3 luminous M dwarfs
- label: Wide WD companion (B)
  value: 0.74-0.80 Msun magnetic DAH WD (8 MG) · 9.26 arcsec (784 au)
  dim: dv_tan = 0.56 vs v_esc = 1.78 km/s · El-Badry R_chance = 1.55e-5 · MA P(stable) = 96-100%
reproduce:
  script: findings/code/wdj162608-m-dwarf-triple-quadruple/verify_wdj162608.py
  results: findings/code/wdj162608-m-dwarf-triple-quadruple/results.json
  command: python3 verify_wdj162608.py
viewer_data:
  export_pill: Gaia DR4 A outer orbit refit · P = 2,345 d · a0 = 4.09 mas (+ 216.7 d inner)
  plot:
    mode: scatter
    x_label: Photocentre Delta alpha* (mas, east left)
    y_label: Photocentre Delta delta (mas, north up)
    equal_aspect: true
    invert_x: true
    x_ref: 0
    y_ref: 0
    legend_pos: bottom-left
    series:
    - label: (Aa+Ac)+Ab outer refit 2,345 d (a0 = 4.09 mas)
      style: line
      color: '#13699d'
      points:
      - [0.9289, -0.9289]
      - [0.67956, -1.16894]
      - [0.42281, -1.39786]
      - [0.16061, -1.6139]
      - [-0.10504, -1.81543]
      - [-0.37213, -2.00091]
      - [-0.63862, -2.16892]
      - [-0.90248, -2.3182]
      - [-1.1617, -2.4476]
      - [-1.41431, -2.55615]
      - [-1.6584, -2.643]
      - [-1.89209, -2.70751]
      - [-2.11362, -2.74918]
      - [-2.32129, -2.7677]
      - [-2.51353, -2.76292]
      - [-2.68887, -2.73488]
      - [-2.84599, -2.68379]
      - [-2.98367, -2.61004]
      - [-3.10088, -2.5142]
      - [-3.19672, -2.39699]
      - [-3.27046, -2.25931]
      - [-3.32155, -2.1022]
      - [-3.34959, -1.92686]
      - [-3.35437, -1.73462]
      - [-3.33586, -1.52694]
      - [-3.29419, -1.30542]
      - [-3.22968, -1.07172]
      - [-3.14282, -0.82764]
      - [-3.03428, -0.57502]
      - [-2.90488, -0.3158]
      - [-2.7556, -0.05194]
      - [-2.58758, 0.21455]
      - [-2.4021, 0.48163]
      - [-2.20058, 0.74729]
      - [-1.98453, 1.00949]
      - [-1.75562, 1.26623]
      - [-1.51558, 1.51558]
      - [-1.26623, 1.75562]
      - [-1.00949, 1.98453]
      - [-0.74729, 2.20058]
      - [-0.48163, 2.4021]
      - [-0.21455, 2.58758]
      - [0.05194, 2.7556]
      - [0.3158, 2.90488]
      - [0.57502, 3.03428]
      - [0.82764, 3.14282]
      - [1.07172, 3.22968]
      - [1.30542, 3.29419]
      - [1.52694, 3.33586]
      - [1.73462, 3.35437]
      - [1.92686, 3.34959]
      - [2.1022, 3.32155]
      - [2.25931, 3.27046]
      - [2.39699, 3.19672]
      - [2.5142, 3.10088]
      - [2.61004, 2.98367]
      - [2.68379, 2.84599]
      - [2.73488, 2.68887]
      - [2.76292, 2.51353]
      - [2.7677, 2.32129]
      - [2.74918, 2.11362]
      - [2.70751, 1.89209]
      - [2.643, 1.6584]
      - [2.55615, 1.41431]
      - [2.4476, 1.1617]
      - [2.3182, 0.90248]
      - [2.16892, 0.63862]
      - [2.00091, 0.37213]
      - [1.81543, 0.10504]
      - [1.6139, -0.16061]
      - [1.39786, -0.42281]
      - [1.16894, -0.67956]
      - [0.9289, -0.9289]
---

## Summary

At 84.5 pc, the M-dwarf system `A = 2MASS J16260818+0552366` (`Gaia DR4 4438653541403500416`) and the 8.0 MG magnetic DA white dwarf `B = WDJ162608.76+055240.06` (`Gaia DR4 4438653541403499776`, `0.74–0.80 Msun`) separated by `9.26 arcsec` (`784 au`) form a candidate nested 3+1 quadruple `(((Aa+Ac)+Ab)+B)`:

- **Independent two-orbit recovery in DR4 epoch astrometry (87 binned transits, 1,839 d):**
  - **Outer orbit (`Ab`):** `P = 2,345 d`, `e = 0.24`, `a0 = 4.09 mas` (`Delta BIC = +10,092` vs single star, `+3,307` vs acceleration, `+764` vs jerk), agreeing with Gaia DR3 `Acceleration7` within `0.3 sigma`.
  - **Inner orbit (`Ac`):** `P = 216.7 d`, `a0 = 0.406 mas` (`Delta BIC = +102.5` over outer orbit alone). A blind 10–700 d second-Keplerian scan ranks `216.3 d` #1 at `dchi2 = 133.2` against a maximum of `29.4` across 300 Gaussian and shuffled-residual null simulations (`FAP < 0.007`; ESA `FAP = 10^-7.1`). It survives baseline swaps, scan-angle harmonics, and variability-induced motion checks (`11.4 d` rotation period).
- **Luminous M-dwarf triple (refuting brown-dwarf dark masses):** ESA's dark-companion masses (`0.049` and `0.023 Msun`) fail the photometry: `A` sits `1.18 mag` above 23,875 single-star DR4 controls at the same colour (three equal stars add `1.19 mag`). Marginalised three-star fits give `Aa ~ 0.25 Msun`, `Ab ~ 0.19 Msun`, `Ac ~ 0.20 Msun` (`P(both dark) = 0.007`; `P(Ac brown dwarf) = 0.12–0.17`).
- **Stability & binding:** `A–B` has `dv_tan = 0.56` vs `v_esc = 1.78 km/s` (`El-Badry R_chance = 1.55e-5`). The inner triple (`P_out/P_in = 10.8`) is marginally stable (`Mardling-Aarseth P(stable) = 96–100%`, ESA `hill_ratio = 1.16`).

## Prior Art & Credit

- **El-Badry, Rix & Heintz (2021)** and **Kervella et al. (2022):** catalogued the `A–B` wide pair.
- **Nagarajan et al. (2024, PASP 136):** published `A+B` as a triple (white dwarf + DR3 `Acceleration7` M dwarf).
- **Kilic+ (2020), Gentile Fusillo+ (2021), Jiménez-Esteban+ (2023), Vincent+ (2024), Moss+ (2025):** catalogued `B` as an 8 MG magnetic DAH white dwarf.
- **ESA Gaia DR4 & GAMS:** published the two-orbit `OrbitalAlternativeMultiple` catalogue row for `A` and GAMS bulk triage.
- **New here:** combining the two-orbit M-dwarf subsystem with the wide magnetic white dwarf into a nested 3+1 quadruple and showing from the 1.18-mag light budget that ESA's inner companions are luminous M dwarfs rather than brown dwarfs. SIMBAD (IDIA + Harvard), live MSC, Skydex, and 182 Zenodo bulk tables cleared (2026-12-31).

## Caveats & Needed Follow-Up

This is an **unconfirmed archival candidate**:
1. Only 4 of 49 Gaia RVS epochs are valid (`S/N ~ 2`), so **optical/NIR spectroscopy of A** is needed to confirm both orbits via RVs and resolve the M-dwarf spectral components.
2. Inner eccentricity `e2` is unconstrained in transit bootstraps (hitting the 0.95 cap in 61% of draws); only the period (`216.7 d`) and amplitude (`0.406 mas`) are well constrained.
