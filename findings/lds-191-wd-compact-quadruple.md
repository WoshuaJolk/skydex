---
id: lds-191-wd-compact-quadruple
name: LDS 191 white-dwarf + dark compact quadruple candidate
short_description: Candidate (Aa,Ab)-(Ba,Bb) quadruple at 66.8 pc pairing a 1,420-d DA WD + dark companion (M2>=0.27 Msun) with a K binary.
subtitle: Candidate quadruple · (Aa,Ab)-(Ba,Bb) · DA WD + compact companion · P = 1419.9 d · 66.8 pc
claim: LDS 191 (WDS 07377-2946; Gaia DR4 5599364639228062208 + 5599365360779915008) is a candidate four-body hierarchical system (Aa,Ab)-(Ba,Bb) at 66.8 pc. Independent refits of Gaia DR4 epoch astrometry reproduce the 1,419.9-day, a0 = 13.130 mas orbit of DA white dwarf B (Delta BIC = 631 over jerk; LOO stable), where the WISE W1 light limit excludes any main-sequence companion by 6.0 mag and requires a compact companion of M2 >= 0.27 Msun (most likely a second white dwarf). Unconfirmed candidate; spectroscopy of B and high-resolution imaging of A are needed.
claim_type: archival candidate
status: candidate
kind: hierarchical-multiple-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2026-12-30
viewer: data-plot
coords:
  ra_deg: 114.4238067857084
  dec_deg: -29.752556912490668
  epoch_mjd: 57936.375
identifiers:
- LDS 191
- WDS 07377-2946
- CD-29 4677
- TYC 6551-2644-1
- GSC 06551-02644
- WDJ073739.33-294456.83
- TIC 110481335
- TIC 110481341
- Gaia DR4 5599364639228062208
- Gaia DR4 5599364639228062209
- Gaia DR4 5599364639228062211
- Gaia DR4 5599365360779915008
images:
  cutout: findings/assets/lds-191-wd-compact-quadruple/cutout.webp
  cutout_label: DSS2 colour cutout (120 arcsec, north up, east left) centred on LDS 191 A (CD-29 4677) with DA white dwarf B 34.6 arcsec west-northwest.
  fov_arcsec: 120.0
  scale_label: 24 arcsec (about 1,600 au at 66.8 pc)
summary_rows:
- label: White-dwarf orbit (Ba+Bb)
  value: P = 1419.9 d · e = 0.023 · a0 = 13.130 mas
  dim: 103 transits · Delta BIC 631 vs jerk · LOO P 1418.9-1421.1 d
- label: Compact companion mass
  value: M2 >= 0.27 Msun (p16; 0.28-0.36 Msun median)
  dim: WISE W1 excludes any MS star of 0.27 Msun by 6.0 mag (likely second WD)
- label: Resolved hierarchy
  value: Aa-Ab 0.139 arcsec (9.3 au) · A-B 34.64 arcsec (2,313 au)
  dim: A-B dv_tan 0.69-0.80 km/s vs v_esc 1.28-1.36 km/s; chance ~1e-5
- label: Distance
  value: 66.8 pc (corrected parallax 14.973 +/- 0.031 mas)
  dim: Mardling-Aarseth stable at every eccentricity up to e_out = 0.9
reproduce:
  script: findings/code/lds-191-wd-compact-quadruple/verify_lds191.py
  results: findings/code/lds-191-wd-compact-quadruple/results.json
  command: python3 verify_lds191.py
viewer_data:
  export_pill: Gaia DR4 LDS 191 B (DA WD) refit · P = 1419.9 d · a0 = 13.130 mas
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
    - label: Ba+Bb refit 1419.9 d (a0 = 13.130 mas)
      style: line
      color: '#13699d'
      points:
      - [8.92198, -2.68822]
      - [8.28176, -2.10853]
      - [7.5769, -1.51231]
      - [6.81279, -0.9041]
      - [5.99522, -0.28853]
      - [5.13043, 0.32972]
      - [4.225, 0.94595]
      - [3.28581, 1.55545]
      - [2.32002, 2.1536]
      - [1.33497, 2.73584]
      - [0.33817, 3.29774]
      - [-0.66281, 3.83503]
      - [-1.66035, 4.34361]
      - [-2.64684, 4.81961]
      - [-3.61479, 5.25942]
      - [-4.55683, 5.65968]
      - [-5.46578, 6.01734]
      - [-6.33474, 6.3297]
      - [-7.15708, 6.59436]
      - [-7.92655, 6.80932]
      - [-8.6373, 6.97293]
      - [-9.28391, 7.08396]
      - [-9.86146, 7.14156]
      - [-10.36555, 7.14529]
      - [-10.79236, 7.09512]
      - [-11.13863, 6.99143]
      - [-11.40173, 6.83501]
      - [-11.57965, 6.62706]
      - [-11.67104, 6.36916]
      - [-11.67521, 6.06326]
      - [-11.59212, 5.7117]
      - [-11.4224, 5.31715]
      - [-11.16735, 4.88262]
      - [-10.82891, 4.4114]
      - [-10.40966, 3.9071]
      - [-9.91278, 3.37354]
      - [-9.34205, 2.81479]
      - [-8.70183, 2.2351]
      - [-7.99698, 1.63888]
      - [-7.23286, 1.03067]
      - [-6.4153, 0.4151]
      - [-5.55051, -0.20315]
      - [-4.64507, -0.81938]
      - [-3.70588, -1.42888]
      - [-2.74009, -2.02703]
      - [-1.75504, -2.60927]
      - [-0.75824, -3.17118]
      - [0.24274, -3.70846]
      - [1.24027, -4.21704]
      - [2.22677, -4.69304]
      - [3.19472, -5.13285]
      - [4.13675, -5.53311]
      - [5.04571, -5.89078]
      - [5.91467, -6.20313]
      - [6.73701, -6.46779]
      - [7.50648, -6.68275]
      - [8.21723, -6.84636]
      - [8.86383, -6.95739]
      - [9.44138, -7.01499]
      - [9.94548, -7.01872]
      - [10.37229, -6.96855]
      - [10.71856, -6.86486]
      - [10.98166, -6.70845]
      - [11.15958, -6.50049]
      - [11.25097, -6.24259]
      - [11.25514, -5.93669]
      - [11.17204, -5.58513]
      - [11.00233, -5.19058]
      - [10.74728, -4.75605]
      - [10.40884, -4.28483]
      - [9.98959, -3.78053]
      - [9.4927, -3.24697]
      - [8.92198, -2.68822]
---

## Summary

LDS 191 (`WDS 07377-2946`) at 66.8 pc pairs a near-twin K-dwarf close binary (`A = CD-29 4677`, resolved by Gaia DR4 `gaia_source_environment` into `Aa` and `Ab` at 138.8 mas = 9.3 au, backed by RUWE 27.4 and 90/118 blended transits) with the DA white dwarf `B = WDJ073739.33-294456.83` (`Gaia DR4 5599365360779915008`) 34.64 arcsec (2,313 au) away.

Independent refitting of B's 103 binned Gaia DR4 astrometric transits recovers a 1,419.9-day, `e = 0.023`, `a0 = 13.130 mas` (`0.877 au`) Keplerian orbit (`Delta BIC = +750` over single star, `+631` over jerk, `+646` to `+671` over jerk + scan harmonics; leave-one-transit-out `P = 1418.9–1421.1 d`; 300-sample bootstrap passes ESA's 3.5-sigma rule). The WISE W1 measurement (`W1 = 15.17`) excludes any main-sequence companion of `0.27 Msun` by **6.0 mag** (and even an `0.075 Msun` L2V star by `1.8 mag`), establishing a dark compact companion (`M2 >= 0.27 Msun` at p16 under all M1 priors — most likely a second white dwarf).

## Prior Art & Credit

- **Luyten (LDS 191 / WDS 07377-2946):** known A–B wide pair since 1920 (no Aa–Ab or Ba–Bb entry in WDS or MSC `newmsc-20260619`).
- **Gentile Fusillo et al. (2019, 2021), Jiménez-Esteban et al. (2018), Torres et al. (2019), Vincent et al. (2024):** catalogued B as a DA white dwarf (`~0.43–0.45 Msun`).
- **Madurga Favieres et al. (2024):** confirmed B has no WISE infrared excess.
- **Gaia Collaboration (DR3 NSS, DR4 NSS & `gaia_source_environment`):** DR3 `Acceleration9` and DR4 `Orbital`/`OrbitalAlternative` solutions for B, and the `Aa+Ab` decomposition of A.
- **Bulk triage / audit mentions (not system claims):** GAMS (`arXiv:2612.15890`) bulk triage row for B; Skydex `plato-lops2-gaia-dr4-companion-audit` bulk CSV flags A's `environment` entry (does not list B or the quadruple).
- **SIMBAD & live MSC recheck (2026-12-29):** all 6 SIMBAD references for B are bulk white-dwarf/GCNS catalogues; A has 0 references. Zero hits on Zenodo, arXiv, or Skydex for the quadruple or B's dark companion.

## Caveats & Needed Follow-Up

This is an **unconfirmed archival candidate**:
1. **No Gaia RV check:** all 47 RVS epochs of B are invalid (`S/N ~ 2.7`), so Balmer-line spectroscopy of B (`K ~ 6.5 km/s`) is needed to confirm the orbit and test for a double-lined DA+DA/DC spectrum.
2. **Speckle/AO imaging of A** at `<= 0.1 arcsec` is needed to confirm the 138.8 mas `Aa–Ab` pair independently of Gaia's pipeline decomposition.
