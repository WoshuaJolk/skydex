---
id: ucac4-805-020623-quadruple-candidate
name: UCAC4 805-020623 + UCAC4 805-020624 quadruple candidate
short_description: Candidate quadruple ((Aa+Ab)+Ac)+B at 160.5 pc adding a 0.145 Msun outer star Ac around a 4.26-d SB1 + WDS pair.
subtitle: Candidate quadruple · ((Aa+Ab)+Ac)+B · P_in = 4.26 d, P_out ~ 3,550-4,260 d · 160.5 pc
claim: "UCAC4 805-020623 (Gaia DR4 1076692848785487104) and UCAC4 805-020624 (Gaia DR4 1076692883146065024, WDS 10216+7059 DAM2331 at 2.13 arcsec = 342 au) form a candidate quadruple ((Aa+Ab)+Ac)+B at 160.5 pc. Independent refits of A's 85 binned DR4 transits (with control-star jitter floor) recover both the 4.259-day inner SB1 photocentre orbit (a0 = 0.1123 mas, K1 = 46.63 km/s) and a long-period outer companion Ac (P ~ 3,553-4,258 d, a0 ~ 2.8-3.3 mas, M_Ac = 0.145 Msun M dwarf; Delta BIC = 381 vs jerk, 116 vs poly4; confirmed by independent DR2/DR3 proper-motion offsets). Unconfirmed candidate; long-baseline RV monitoring is needed."
claim_type: archival candidate
status: candidate
kind: hierarchical-multiple-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2026-12-30
viewer: data-plot
coords:
  ra_deg: 155.40453057358766
  dec_deg: 70.97910410652004
  epoch_mjd: 57936.375
identifiers:
- UCAC4 805-020623
- UCAC4 805-020624
- WDS 10216+7059
- DAM2331
- 2MASS J10213675+7058455
- Gaia DR4 1076692848785487104
- Gaia DR4 1076692883146065024
- Gaia DR3 1076692848784465792
images:
  cutout: findings/assets/ucac4-805-020623-quadruple-candidate/cutout.webp
  cutout_label: DSS2 colour cutout (60 arcsec, north up, east left) centred on UCAC4 805-020623 (A) and B (2.13 arcsec northeast, blended in DSS2).
  fov_arcsec: 60.0
  scale_label: 12 arcsec (about 1,925 au at 160.5 pc)
summary_rows:
- label: New outer orbit (Ac)
  value: P ~ 4258 d (ESA 3553 +/- 778 d) · a0 = 3.34 mas
  dim: 85 transits · Delta BIC 381 vs jerk · 116 vs poly4 · DR2/DR3 PMs confirm curvature
- label: Inner SB1 (Aa+Ab)
  value: P = 4.2588 d · K1 = 46.63 km/s · a0 = 0.1123 mas
  dim: Detected in DR4 astrometry (13 sigma) & 42 RVs; M_Ab = 0.428 Msun
- label: Ac mass & class
  value: M_Ac = 0.145 Msun (0.128-0.169; >= 0.111 Msun)
  dim: "Low-mass M dwarf (not brown dwarf); B cannot cause A's acceleration (chi2 1392)"
- label: Outer binding (A-B)
  value: 2.13 arcsec (342 au) · dv_tan = 1.68 km/s
  dim: v_esc = 3.13 km/s · El-Badry R_chance = 3.9e-11 · stable for e_AB <= 0.625
reproduce:
  script: findings/code/ucac4-805-020623-quadruple-candidate/verify_ucac4_805_020623.py
  results: findings/code/ucac4-805-020623-quadruple-candidate/results.json
  command: python3 verify_ucac4_805_020623.py
viewer_data:
  export_pill: Gaia DR4 UCAC4 805-020623 (A) outer orbit · P = 4258 d · a0 = 3.34 mas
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
    - label: (Aa+Ab)+Ac outer refit 4258 d (a0 = 3.34 mas)
      style: line
      color: '#13699d'
      points:
      - [-1.27563, -1.37762]
      - [-1.50177, -1.33404]
      - [-1.71307, -1.27663]
      - [-1.90792, -1.20581]
      - [-2.08484, -1.12213]
      - [-2.24249, -1.02624]
      - [-2.37965, -0.91884]
      - [-2.49529, -0.80077]
      - [-2.58854, -0.67292]
      - [-2.65867, -0.53627]
      - [-2.70515, -0.39185]
      - [-2.72764, -0.24077]
      - [-2.72596, -0.08417]
      - [-2.70012, 0.07676]
      - [-2.65032, 0.24078]
      - [-2.57693, 0.40666]
      - [-2.48053, 0.57312]
      - [-2.36183, 0.73891]
      - [-2.22175, 0.90276]
      - [-2.06135, 1.06342]
      - [-1.88185, 1.21967]
      - [-1.68462, 1.37032]
      - [-1.47115, 1.51422]
      - [-1.24308, 1.65029]
      - [-1.00214, 1.77748]
      - [-0.75016, 1.89483]
      - [-0.48906, 2.00144]
      - [-0.22082, 2.0965]
      - [0.05251, 2.17929]
      - [0.32884, 2.24917]
      - [0.60609, 2.30563]
      - [0.88214, 2.34822]
      - [1.15488, 2.37662]
      - [1.42224, 2.39062]
      - [1.68219, 2.3901]
      - [1.93275, 2.37509]
      - [2.17201, 2.34568]
      - [2.39815, 2.3021]
      - [2.60945, 2.24468]
      - [2.80431, 2.17387]
      - [2.98123, 2.09019]
      - [3.13887, 1.99429]
      - [3.27604, 1.8869]
      - [3.39168, 1.76883]
      - [3.48492, 1.64098]
      - [3.55505, 1.50433]
      - [3.60154, 1.35991]
      - [3.62403, 1.20882]
      - [3.62234, 1.05222]
      - [3.5965, 0.8913]
      - [3.5467, 0.72727]
      - [3.47332, 0.5614]
      - [3.37691, 0.39493]
      - [3.25822, 0.22915]
      - [3.11814, 0.0653]
      - [2.95774, -0.09536]
      - [2.77824, -0.25161]
      - [2.58101, -0.40226]
      - [2.36754, -0.54617]
      - [2.13947, -0.68223]
      - [1.89852, -0.80942]
      - [1.64654, -0.92677]
      - [1.38544, -1.03338]
      - [1.11721, -1.12844]
      - [0.84388, -1.21123]
      - [0.56754, -1.28112]
      - [0.2903, -1.33757]
      - [0.01425, -1.38016]
      - [-0.25849, -1.40856]
      - [-0.52586, -1.42256]
      - [-0.78581, -1.42205]
      - [-1.03636, -1.40703]
      - [-1.27563, -1.37762]
---

## Summary

UCAC4 805-020623 (`A`, metal-poor K dwarf `[Fe/H] = -0.56` at 160.5 pc) and its 2.13-arcsec (342 au) M-dwarf companion UCAC4 805-020624 (`B`) were previously known as a triple (`Aa+Ab` DR3 SB1 + `A–B` WDS pair). Independent refitting of A's 85 binned Gaia DR4 transits (using a `0.02 mas` jitter floor from a co-scanned control star) confirms a fourth body **`Ac`** (`M_Ac = 0.145 Msun`, 16–84% `0.128–0.169 Msun`, low-mass M dwarf) orbiting the inner 4.26-day binary:
- **Outer orbit (`Ac`):** `P = 4258 d` (ESA `3553 +/- 778 d`; half-orbit arc, `>= 2879 d` at `dchi2 <= 4`), `a0 = 3.34 mas`, beating jerk by `Delta BIC = 381.2`, 4th-order polynomial by `+116.0`, and scan harmonics by `+31,281`. Independent Gaia DR2 and DR3 proper motions match the predicted orbital offset (`chi2 = 11.97` vs `690.4` without orbit). B's own epoch acceleration rules out the A–B orbit as the source (`chi2 = 1,392`).
- **Inner SB1 (`Ab`):** `P = 4.25881 d`, `K1 = 46.63 +/- 0.55 km/s`, also detected blindly in A's DR4 astrometric residuals at `13.0 sigma` (`a0 = 0.1123 mas`, `K1 >= K(a0)` passes; `M_Ab = 0.428 Msun`).

## Prior Art & Credit

- **Published triple:** Gaia Collaboration (DR3 NSS, A&A 674, A34) for the 4.26-d SB1; WDS (`DAM2331`), Hartman & Lépine (2020), El-Badry+ (2021), Hwang+ (2022), Medan+ (2023) for the 2.13-arcsec A–B pair; Limberg+ (2021) and Shank+ (2022) for Gemini GMOS metallicity.
- **New body (`Ac`):** present only in ESA Gaia DR4 catalogue tables (`OrbitalAlternativeMultiple`, `JerkColour`, `DiverseJerk`); zero claims across SIMBAD, Zenodo (136 bulk tables + full text), arXiv, MSC, Shariat+2025, VizieR (198 tables), and Skydex.

## Caveats & Needed Follow-Up

This is an **unconfirmed archival candidate**: the DR4 baseline covers ~half of `Ac`'s orbit (`P` remains open above ~3,500 d) and Gaia RVs (`sigma_K = 0.94 km/s`) cannot yet detect `Ac`'s `K_out ~ 1.2 km/s` reflex. Multi-year high-precision RV monitoring of A's systemic velocity is needed to close the outer period.
