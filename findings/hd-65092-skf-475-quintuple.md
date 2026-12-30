---
id: hd-65092-skf-475-quintuple
name: HD 65092 (SKF 475) quintuple candidate
short_description: Candidate quintuple at 166.6 pc upgrading WDS triple SKF 475 with a 966-d C orbit and a 0.17-arcsec M-dwarf pair.
subtitle: Candidate quintuple · ((Ca+Cb)+(A+(Ba+Bb))) · P_C = 966.3 d · 166.6 pc
claim: "WDS 07552-4353 (SKF 475; A = HD 65092, Gaia DR4 5531530887821946752) is a candidate five-star main-sequence hierarchical system ((Ca+Cb)+(A+(Ba+Bb))) at 166.6 pc. Both new subsystems beyond the WDS triple pass independent checks: C's 966.3-day orbit (Delta BIC = 68,790 vs single star) is independently recovered by 25 Gaia epoch RVs (K1 = 7.59 +/- 0.54 km/s >= K(a0) = 7.15 km/s; Cb ~ 0.33 Msun M dwarf), and B's 0.17-arcsec pair is confirmed by directional multi-peak transit flags along PA 75 deg (26/36 along vs 0/19 across) and orbital relative motion. Unconfirmed candidate; imaging and RVs are needed."
claim_type: archival candidate
status: candidate
kind: hierarchical-multiple-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2026-12-30
viewer: data-plot
coords:
  ra_deg: 118.79621127439744
  dec_deg: -43.8757297223246
  epoch_mjd: 57936.375
identifiers:
- HD 65092
- WDS 07552-4353
- SKF 475
- CD-43 3727
- CD-43 3726
- TYC 7658-57-1
- TYC 7658-2331-1
- TIC 143744363
- TIC 143744365
- TIC 143744332
- Gaia DR4 5531530887821946752
- Gaia DR4 5531530887824854912
- Gaia DR4 5531530887824855043
- Gaia DR4 5531530956541404672
images:
  cutout: findings/assets/hd-65092-skf-475-quintuple/cutout.webp
  cutout_label: DSS2 colour cutout (150 arcsec, north up, east left) showing HD 65092 (A) and B (5.3 arcsec) at centre, with C (CD-43 3726) 54.7 arcsec northwest.
  fov_arcsec: 150.0
  scale_label: 30 arcsec (about 5,000 au at 166.6 pc)
summary_rows:
- label: C inner orbit (Ca+Cb)
  value: P = 966.27 d · e = 0.754 · a0 = 2.791 mas
  dim: 73 transits · Delta BIC 68,790 vs single · 25 RVs give K1 = 7.59 +/- 0.54 km/s
- label: B close pair (Ba+Bb)
  value: 0.174 arcsec (28.5 au) · PA 75 deg
  dim: Multi-peak flags in 26/36 scans along PA 75 deg vs 0/19 across; orbital motion 8 mas/yr
- label: WDS outer hierarchy
  value: A-B 5.3 arcsec · A-C 54.7 arcsec
  dim: Mardling-Aarseth stable for e_out <= 0.54 (margin 1.13 at e = 0.5)
- label: Distance & group
  value: 166.6 pc · Carina-Extended (~34 Myr, Luhman 2024)
  dim: All 5 main-sequence stars; survives even with 30% lower young M-dwarf masses
reproduce:
  script: findings/code/hd-65092-skf-475-quintuple/verify_hd65092.py
  results: findings/code/hd-65092-skf-475-quintuple/results.json
  command: python3 verify_hd65092.py
viewer_data:
  export_pill: Gaia DR4 CD-43 3726 (C) refit · P = 966.27 d · e = 0.754 · a0 = 2.791 mas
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
    - label: Ca+Cb refit 966.27 d (a0 = 2.791 mas)
      style: line
      color: '#13699d'
      points:
      - [-0.18247, -0.24302]
      - [-0.26827, -0.10872]
      - [-0.34776, 0.03208]
      - [-0.42035, 0.1783]
      - [-0.48548, 0.32883]
      - [-0.54266, 0.48253]
      - [-0.59146, 0.63823]
      - [-0.6315, 0.79473]
      - [-0.66247, 0.95086]
      - [-0.68415, 1.10542]
      - [-0.69636, 1.25724]
      - [-0.69902, 1.40515]
      - [-0.6921, 1.54805]
      - [-0.67566, 1.68482]
      - [-0.64982, 1.81445]
      - [-0.61477, 1.93593]
      - [-0.57079, 2.04835]
      - [-0.51821, 2.15085]
      - [-0.45743, 2.24265]
      - [-0.38891, 2.32305]
      - [-0.31318, 2.39144]
      - [-0.23081, 2.4473]
      - [-0.14242, 2.4902]
      - [-0.04869, 2.51982]
      - [0.04967, 2.53593]
      - [0.1519, 2.53841]
      - [0.25723, 2.52724]
      - [0.36487, 2.5025]
      - [0.47398, 2.46439]
      - [0.58374, 2.41319]
      - [0.69332, 2.3493]
      - [0.80187, 2.27319]
      - [0.90858, 2.18545]
      - [1.01264, 2.08675]
      - [1.11324, 1.97783]
      - [1.20962, 1.85954]
      - [1.30106, 1.73275]
      - [1.38685, 1.59845]
      - [1.46634, 1.45766]
      - [1.53893, 1.31144]
      - [1.60406, 1.1609]
      - [1.66125, 1.0072]
      - [1.71004, 0.85151]
      - [1.75008, 0.695]
      - [1.78106, 0.53887]
      - [1.80273, 0.38431]
      - [1.81495, 0.2325]
      - [1.8176, 0.08458]
      - [1.81068, -0.05831]
      - [1.79424, -0.19509]
      - [1.7684, -0.32472]
      - [1.73336, -0.4462]
      - [1.68938, -0.55862]
      - [1.6368, -0.66112]
      - [1.57602, -0.75292]
      - [1.5075, -0.83332]
      - [1.43176, -0.90171]
      - [1.34939, -0.95757]
      - [1.261, -1.00047]
      - [1.16727, -1.03009]
      - [1.06892, -1.0462]
      - [0.96668, -1.04868]
      - [0.86135, -1.03751]
      - [0.75372, -1.01277]
      - [0.6446, -0.97466]
      - [0.53484, -0.92346]
      - [0.42527, -0.85956]
      - [0.31671, -0.78346]
      - [0.21, -0.69572]
      - [0.10595, -0.59701]
      - [0.00535, -0.4881]
      - [-0.09104, -0.3698]
      - [-0.18247, -0.24302]
---

## Summary

WDS 07552-4353 (`SKF 475`, A = HD 65092) at 166.6 pc is a candidate five-star main-sequence hierarchical system `((Ca+Cb)+(A+(Ba+Bb)))` upgrading the known WDS triple with two independently tested Gaia DR4 subsystems:
- **Ca+Cb (CD-43 3726):** Independent refitting of C's 73 binned DR4 transits recovers `P = 966.27 d`, `e = 0.754`, `a0 = 2.791 mas` (`Delta BIC = +68,790` vs single star, `+64,501` vs jerk, `+62,524` vs scan harmonics 2–5; LOO `965.1–966.8 d`). C's 25 Gaia epoch RVs independently recover the orbit (`K1 = 7.59 +/- 0.54 km/s >= K(a0) = 7.15 km/s`), indicating an `~0.33 Msun` M-dwarf companion.
- **Ba+Bb (0.174 arcsec):** Independent logistic analysis of B's raw transit flags shows multi-peak detections in `26/36` scans along `PA 75 deg` and `0/19` across it (ruling out stray light from A at `PA 136 deg`), matching ESA's `gaia_source_environment` components moving at `7.7–8.3 mas/yr` perpendicular to separation.
- **A (HD 65092):** RUWE 1.00, 72 transits and 24 RVs consistent with a single star.

## Prior Art & Credit

- **WDS / Skiff (SKF 475):** previously catalogued the A–B (`5.3 arcsec`) and A–C (`54.7 arcsec`) triple (no Ba–Bb or Ca–Cb entries).
- **Luhman (2024):** SIMBAD recheck (2026-12-30) identified C as a member of the ~34 Myr Carina-Extended group (no companion claim); the system survives even with 30% lower young M-dwarf masses.
- **ESA Gaia DR4 & GAMS:** published the catalogue orbit for C, `gaia_source_environment` split for B, and GAMS bulk triage for C. Zero hits on Zenodo, arXiv, MSC, or Skydex for the quintuple.

## Caveats & Needed Follow-Up

This is an **unconfirmed archival candidate**: the outer `(A+B)–C` level is marginally stable (`e_out <= 0.54`, Mardling–Aarseth margin `1.13` at `e_out = 0.5`), and a faint `G = 15.2` 2-parameter source `0.92 arcsec` from C is flagged for follow-up imaging alongside AO confirmation of `Ba–Bb`.
