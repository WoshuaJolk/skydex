---
id: hd-28495-quadruple-candidate
name: HD 28495 (MS Cam) + PM J04338+6438 quadruple candidate
short_description: Nearby 2+2 quadruple candidate at 27.9 pc linking HD 28495 (1,178 d) with M-dwarf binary PM J04338+6438 (491.7 d).
subtitle: Candidate quadruple · ((Aa+Ab)+(Ba+Bb)) · P_A = 1178 d, P_B = 491.7 d · 27.9 pc
claim: "HD 28495 (MS Cam; Gaia DR4 476247246758218112) and PM J04338+6438 (Gaia DR4 476247968312726144) form a candidate bound 2+2 quadruple ((Aa+Ab)+(Ba+Bb)) at 27.9 pc (40.17 arcsec = 1,121 au projected; chance alignment <= 5e-6). Independent DR4 epoch refits recover both A's 1,177.6-day orbit (confirmed by epoch RVs, M_Ab = 0.545 Msun early-M dwarf) and B's 491.7-day orbit (Delta BIC = 2,932 over single star, 1,826 over scan-angle harmonics 1-8; over-luminosity favours a near-twin M-dwarf companion). Unconfirmed candidate; high-resolution spectroscopy of B is needed."
claim_type: archival candidate
status: candidate
kind: hierarchical-multiple-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2026-12-30
viewer: data-plot
coords:
  ra_deg: 68.47524201662017
  dec_deg: 64.6333820047138
  epoch_mjd: 57936.375
identifiers:
- HD 28495
- MS Cam
- HIP 21276
- BD+64 458
- TYC 4073-1190-1
- GJ 3295
- PM J04338+6438
- TIC 65890294
- TIC 65890297
- Gaia DR4 476247246758218112
- Gaia DR4 476247968312726144
images:
  cutout: findings/assets/hd-28495-quadruple-candidate/cutout.webp
  cutout_label: DSS2 colour cutout (120 arcsec, north up, east left) showing HD 28495 (A) at centre and PM J04338+6438 (B) 40.2 arcsec west.
  fov_arcsec: 120.0
  scale_label: 24 arcsec (about 670 au at 27.9 pc)
summary_rows:
- label: B inner orbit (Ba+Bb)
  value: P = 491.71 d · e = 0.144 · a0 = 1.614 mas
  dim: 105 transits · Delta BIC 2,932 vs single · 1,826 vs scan harmonics 1-8
- label: A inner orbit (Aa+Ab)
  value: P = 1177.6 d · e = 0.320 · a0 = 30.36 mas
  dim: Confirmed by 60 epoch RVs (K1 = 9.35 km/s) · M_Ab = 0.545 Msun
- label: Outer binding (A-B)
  value: 40.17 arcsec (1,121 au) · dv_tan = 0.66 km/s
  dim: v_esc = 1.65-1.81 km/s · Delta parallax 0.35 sigma · chance <= 5e-6
- label: Distance
  value: 27.90 pc (weighted parallax 35.837 mas)
  dim: Mardling-Aarseth stable for e_out <= 0.98
reproduce:
  script: findings/code/hd-28495-quadruple-candidate/verify_hd28495.py
  results: findings/code/hd-28495-quadruple-candidate/results.json
  command: python3 verify_hd28495.py
viewer_data:
  export_pill: Gaia DR4 PM J04338+6438 (B) refit · P = 491.71 d · a0 = 1.614 mas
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
    - label: Ba+Bb refit 491.71 d (a0 = 1.614 mas)
      style: line
      color: '#13699d'
      points:
      - [0.83311, 0.59328]
      - [0.72519, 0.67357]
      - [0.6107, 0.74798]
      - [0.49048, 0.81594]
      - [0.36547, 0.87693]
      - [0.23661, 0.93048]
      - [0.10488, 0.97619]
      - [-0.02871, 1.01372]
      - [-0.16315, 1.04277]
      - [-0.29742, 1.06312]
      - [-0.43049, 1.07463]
      - [-0.56135, 1.07719]
      - [-0.689, 1.0708]
      - [-0.81248, 1.0555]
      - [-0.93084, 1.0314]
      - [-1.04318, 0.9987]
      - [-1.14865, 0.95764]
      - [-1.24645, 0.90853]
      - [-1.33582, 0.85174]
      - [-1.4161, 0.78771]
      - [-1.48666, 0.71693]
      - [-1.54698, 0.63993]
      - [-1.59659, 0.55731]
      - [-1.63511, 0.46968]
      - [-1.66226, 0.37772]
      - [-1.67782, 0.28212]
      - [-1.68168, 0.18362]
      - [-1.67381, 0.08296]
      - [-1.65427, -0.01909]
      - [-1.6232, -0.12176]
      - [-1.58085, -0.22426]
      - [-1.52753, -0.32581]
      - [-1.46366, -0.42564]
      - [-1.38971, -0.52299]
      - [-1.30625, -0.61712]
      - [-1.21391, -0.70731]
      - [-1.11341, -0.79288]
      - [-1.00549, -0.87318]
      - [-0.89099, -0.94759]
      - [-0.77078, -1.01555]
      - [-0.64577, -1.07653]
      - [-0.51691, -1.13009]
      - [-0.38518, -1.1758]
      - [-0.25159, -1.21333]
      - [-0.11714, -1.24237]
      - [0.01712, -1.26273]
      - [0.15019, -1.27423]
      - [0.28105, -1.2768]
      - [0.4087, -1.27041]
      - [0.53218, -1.2551]
      - [0.65054, -1.23101]
      - [0.76288, -1.19831]
      - [0.86835, -1.15724]
      - [0.96615, -1.10813]
      - [1.05552, -1.05135]
      - [1.1358, -0.98732]
      - [1.20636, -0.91654]
      - [1.26668, -0.83954]
      - [1.31629, -0.75692]
      - [1.35481, -0.66929]
      - [1.38196, -0.57732]
      - [1.39753, -0.48173]
      - [1.40139, -0.38323]
      - [1.39352, -0.28256]
      - [1.37397, -0.18051]
      - [1.34291, -0.07785]
      - [1.30055, 0.02465]
      - [1.24723, 0.1262]
      - [1.18336, 0.22603]
      - [1.10941, 0.32338]
      - [1.02595, 0.41751]
      - [0.93361, 0.50771]
      - [0.83311, 0.59328]
---

## Summary

At 27.9 pc, HD 28495 (`MS Cam`, G8–K0V) and PM J04338+6438 (M4e, 40.17 arcsec = 1,121 au away) share identical barycentric parallaxes (`35.820 +/- 0.059` vs `35.845 +/- 0.041 mas`, `0.35 sigma`) and common proper motion (`dv_tan = 0.66 km/s` vs `v_esc = 1.65–1.81 km/s`, `Delta v_r = -1.25 +/- 0.66 km/s`, chance alignment `<= 5e-6`). Earlier EDR3 wide-binary catalogues missed the pair because A lacked an EDR3 parallax.

Both stars carry independently verified Gaia DR4 orbits:
- **Aa+Ab (HD 28495):** `P = 1177.6 d`, `e = 0.320`, `a0 = 30.36 mas`, independently confirmed by 60 epoch RVs (`K1 = 9.35 km/s >= K(a0) = 8.07 km/s`), yielding a luminous early-M companion (`0.545 Msun`, `0.517–0.574`).
- **Ba+Bb (PM J04338+6438):** `P = 491.71 d`, `e = 0.144`, `a0 = 1.614 mas`, beating single star by `Delta BIC = 2,932` and scan-angle harmonics 1–8 by `Delta BIC = 1,826`, stable under leave-one-transit-out (`491.1–492.0 d`) and odd/even/early/late half splits. B sits `1.10 mag` above single stars of its colour (`0.9%` tail), favouring a luminous near-twin M-dwarf companion (`q ~ 0.9`, `~0.32 Msun`) over the `18.6 MJup` dark branch.

## Prior Art & Credit

- **Narrow novelty:** ESA Gaia DR4 published both inner catalogue orbits; Nordström+2004, Makarov & Kaplan 2005, Frankowski+2007, Kervella+2019/2022, Ammler-von Eiff & Guenther 2009, Grandjean+2021/2023, and Gratton+2025 previously flagged HD 28495 as an accelerating/RV binary (without an orbit or B). Skydex `three-hidden-white-dwarfs-red-dwarf-orbits` lists A only as a background `"other"` row in `orbits_40pc.csv` (does not list B or the pair).
- **SIMBAD & Zenodo recheck (2026-12-30):** all 78 SIMBAD references for A and 6 for B were checked live on the Harvard mirror, plus 31 new names on Zenodo — zero prior art links A with B or gives either inner orbit.

## Caveats & Needed Follow-Up

This is an **unconfirmed archival candidate**:
1. **High-resolution spectroscopy of B** (`R >= 40,000` near quadrature of the 491.7-d orbit) to separate the near-twin M-dwarf vs brown-dwarf branches (`Delta V ~ 17 km/s` for twin).
2. **Dense RV monitoring of A** to test its coherent `1.52 km/s` short-period RV residuals.
