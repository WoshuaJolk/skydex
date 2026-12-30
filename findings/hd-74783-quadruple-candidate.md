---
id: hd-74783-quadruple-candidate
name: HD 74783 + B quadruple candidate
short_description: "Candidate 2+2 MS quadruple at 66.7 pc linking HD 74783's 1,730-d eccentric orbit with a 0.533-arcsec M-dwarf pair."
subtitle: Candidate quadruple · ((Aa+Ab)+(Ba+Bb)) · P = 1730 d (e = 0.87) · 66.7 pc
claim: "HD 74783 (Gaia DR4 5754165602840413440) and its resolved 0.533-arcsec M-dwarf companion pair (Gaia DR4 5754165637202702464 + 5754165637202702336) at 18.3 arcsec (1,223 au) form a candidate 2+2 main-sequence quadruple ((Aa+Ab)+(Ba+Bb)) at 66.7 pc. Independent refits of A's 68 binned DR4 transits recover the eccentric 1,730-day orbit (Delta BIC = 91,945 vs single star, 12,967 vs jerk + scan harmonics), independently confirmed by 58 Gaia epoch RVs (K1 = 1.33 +/- 0.15 km/s; M_Ab ~ 0.21 Msun M dwarf). Unconfirmed candidate; imaging and spectroscopy are needed."
claim_type: archival candidate
status: candidate
kind: hierarchical-multiple-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2026-12-30
viewer: data-plot
coords:
  ra_deg: 131.47023070924286
  dec_deg: -6.966504553532117
  epoch_mjd: 57936.375
identifiers:
- HD 74783
- TYC 4876-940-1
- BD-06 2717
- 2MASS J08455278-0657581
- TIC 95747317
- Gaia DR4 5754165602840413440
- Gaia DR4 5754165637202702464
- Gaia DR4 5754165637202702336
images:
  cutout: findings/assets/hd-74783-quadruple-candidate/cutout.webp
  cutout_label: DSS2 colour cutout (90 arcsec, north up, east left) showing HD 74783 (A) at centre and the Ba+Bb M-dwarf pair 18.3 arcsec north.
  fov_arcsec: 90.0
  scale_label: 18 arcsec (about 1,200 au at 66.7 pc)
summary_rows:
- label: A inner orbit (Aa+Ab)
  value: P = 1729.7 d · e = 0.872 · a0 = 7.41 mas
  dim: 68 transits · Delta BIC 91,945 vs single · 12,967 vs jerk+harmonics
- label: RV confirmation
  value: 58 Gaia RVs · K1 = 1.33 +/- 0.15 km/s
  dim: RV-only search lands on P = 1667 d, e = 0.87 · M_Ab ~ 0.21 Msun M dwarf
- label: Resolved pair (Ba+Bb)
  value: 0.533 arcsec (35.6 au) · PA 188.2 deg
  dim: Fixed sky offset over 70 shared transits · scan artefact rejected at dchi2 5.7e8
- label: Outer binding (A-B)
  value: 18.3 arcsec (1,223 au) · dv_tan = 0.95 km/s
  dim: v_esc = 1.81 km/s · Delta parallax -0.013 +/- 0.027 mas · chance < 1e-6
reproduce:
  script: findings/code/hd-74783-quadruple-candidate/verify_hd74783.py
  results: findings/code/hd-74783-quadruple-candidate/results.json
  command: python3 verify_hd74783.py
viewer_data:
  export_pill: Gaia DR4 HD 74783 (A) refit · P = 1729.7 d · e = 0.872 · a0 = 7.41 mas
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
    - label: Aa+Ab refit 1729.7 d (a0 = 7.41 mas)
      style: line
      color: '#13699d'
      points:
      - [-0.84089, 0.38212]
      - [-0.95177, 0.08652]
      - [-1.01181, -0.22955]
      - [-1.02054, -0.56369]
      - [-0.97791, -0.91336]
      - [-0.88424, -1.27588]
      - [-0.74025, -1.6485]
      - [-0.54702, -2.0284]
      - [-0.30603, -2.41266]
      - [-0.01911, -2.79838]
      - [0.31155, -3.18261]
      - [0.68344, -3.56243]
      - [1.09372, -3.93495]
      - [1.53928, -4.29734]
      - [2.01672, -4.64683]
      - [2.52241, -4.98077]
      - [3.0525, -5.29661]
      - [3.60296, -5.59196]
      - [4.1696, -5.86456]
      - [4.7481, -6.11234]
      - [5.33406, -6.33341]
      - [5.92303, -6.5261]
      - [6.51051, -6.68893]
      - [7.09205, -6.82066]
      - [7.66321, -6.9203]
      - [8.21964, -6.98708]
      - [8.75712, -7.0205]
      - [9.27155, -7.0203]
      - [9.75901, -6.98648]
      - [10.2158, -6.9193]
      - [10.63844, -6.81928]
      - [11.02371, -6.68717]
      - [11.36868, -6.52397]
      - [11.67073, -6.33094]
      - [11.92756, -6.10954]
      - [12.1372, -5.86145]
      - [12.29808, -5.58857]
      - [12.40896, -5.29297]
      - [12.46899, -4.97689]
      - [12.47773, -4.64275]
      - [12.4351, -4.29309]
      - [12.34143, -3.93057]
      - [12.19743, -3.55794]
      - [12.0042, -3.17805]
      - [11.76321, -2.79378]
      - [11.4763, -2.40807]
      - [11.14564, -2.02384]
      - [10.77375, -1.64402]
      - [10.36346, -1.2715]
      - [9.91791, -0.90911]
      - [9.44046, -0.55962]
      - [8.93477, -0.22568]
      - [8.40468, 0.09017]
      - [7.85422, 0.38551]
      - [7.28759, 0.65811]
      - [6.70909, 0.90589]
      - [6.12312, 1.12697]
      - [5.53416, 1.31965]
      - [4.94667, 1.48248]
      - [4.36514, 1.61421]
      - [3.79398, 1.71385]
      - [3.23754, 1.78063]
      - [2.70007, 1.81405]
      - [2.18564, 1.81385]
      - [1.69818, 1.78003]
      - [1.24139, 1.71286]
      - [0.81875, 1.61283]
      - [0.43348, 1.48072]
      - [0.0885, 1.31753]
      - [-0.21355, 1.1245]
      - [-0.47037, 0.9031]
      - [-0.68002, 0.65501]
      - [-0.84089, 0.38212]
---

## Summary

HD 74783 (F7–F8V at 66.7 pc) and its 18.3-arcsec (1,223 au) companion B form a candidate 2+2 main-sequence quadruple `((Aa+Ab)+(Ba+Bb))`:
- **Aa+Ab:** Blind refitting of A's 68 binned Gaia DR4 transits recovers `P = 1729.7 d`, `e = 0.872`, `a0 = 7.41 mas` (`Delta BIC = 91,945` vs single star, `21,768` vs jerk, `12,967` vs jerk + scan-angle harmonics; LOO `P = 1722.8–1735.4 d`). A's 58 Gaia epoch RVs independently recover the same eccentric orbit (`K1 = 1.33 +/- 0.15 km/s`; joint `K1 >= K(a0)` passes at `i ~ 166 deg`), giving a `~0.21 Msun` M-dwarf companion (bright twin root excluded by A sitting `0.08 mag` below the single-star sequence and zero double-lined RVS transits).
- **Ba+Bb:** Over 70 shared transits across 5/6 scan-angle bins, `Bb` sits at a fixed sky offset of `532.9 mas` (`35.6 au`, PA `188.2 deg`) from `Ba` (scan-frame artefact rejected at `dchi2 = 5.7e8`; `dv_tan = 2.62` vs `v_esc = 6.47 km/s`; chance alignment `2.4e-5`).
- **A–B binding:** `Delta parallax = -0.013 +/- 0.027 mas`, `dv_tan = 0.95 km/s` vs `v_esc = 1.77–1.86 km/s`, co-moving chance alignment `< 1e-6`.

## Prior Art & Credit

- **Kervella et al. (2022, A&A 657, A7, Table A3):** previously listed the wide pair `HD 74783 + Gaia EDR3 5754165637201378432` as a single wide pair (unresolved B, no A orbit).
- **ESA Gaia DR4 & GAMS:** published the individual catalogue rows (`Orbital`/`OrbitalAlternative`/`rvs_two_body_orbit` for A; `ResolvedPairLinear`/`gaia_source_environment` for B) and GAMS bulk triage for A.
- **SIMBAD recheck (2026-12-30):** cleared on the Harvard mirror; zero multiplicity claims for HD 74783 or B across SIMBAD, Zenodo, arXiv, WDS, MSC, and Skydex.

## Caveats & Needed Follow-Up

This is an **unconfirmed archival candidate**: Bb's individual parallax is blend-affected, so Ba–Bb binding rests on chance alignment (`2.4e-5`) and relative motion (`0.41 v_esc`); resolved imaging and spectroscopy of Ba/Bb are needed.
