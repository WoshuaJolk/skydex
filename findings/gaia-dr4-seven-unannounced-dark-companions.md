---
id: gaia-dr4-seven-unannounced-dark-companions
name: "Seven unannounced Gaia DR4 dark-companion candidates and 3D-jerk wide-orbit null across 9.3M solutions"
batch_count: 7
short_description: "7 unannounced Gaia DR4 dark-companion candidates (3 two-body + 4 wide-orbit accel.) and 69/69 3D-jerk null"
subtitle: "Gaia DR4 5.94M two-body + 3.37M acceleration solutions · 7/7 live SIMBAD clear · 11 prior postings & 5 impostors excluded"
claim: "A blind search of 5,938,714 Gaia DR4 two-body orbits and 3,365,947 accelerating stars vetted with raw Gaia DR4 RVS spectra, 3D jerk, live SIMBAD (simbad.idia.ac.za), arXiv, OpenAlex, Zenodo, and Skydex checks yields 7 strictly unannounced dark-companion candidates: 1 high-confidence metal-poor ([M/H]=−1.47) AstroSpectroSB1 system (P = 20.944 d, M₂ = 1.41 ± 0.10 M☉, 41 clean RVs), 2 dormant NS candidates requiring optical spectroscopy (P = 187.7–1,000.2 d, M₂ = 1.61–1.70 M☉), and 4 DR4–DR3 PM-confirmed wide-orbit acceleration targets (P ~ 19.5–25.0 yr, M₂,min,2D = 2.62–5.50 M☉), while establishing a 69/69 (100%) 3D-jerk collapse null across RVS-measured accelerators."
claim_type: "new dark compact-companion candidates and wide-orbit 3D-jerk null"
status: candidate
kind: compact-object-candidate
uat:
  - Neutron stars
  - White dwarf stars
  - Astrometric binary stars
  - Compact objects
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  figure: findings/assets/gaia-dr4-seven-unannounced-dark-companions/figure.webp
  figure_caption: "Left: mass–period plane of all 7 unannounced Gaia DR4 candidates (20 d to 25 yr). Right: raw RVS impostor screening."
  crosshair: false
coords: null
identifiers:
  - "Gaia DR4 6388944520600431744"
  - "Gaia DR4 537489322871170304"
  - "Gaia DR4 1293857493467063168"
  - "Gaia DR4 3848906183209626624"
  - "Gaia DR4 3336261330598571136"
  - "Gaia DR4 3713570836000052992"
  - "Gaia DR4 4546478798445229824"
summary_rows:
  - label: unannounced systems
    value: "7 (3 two-body + 4 wide-orbit accel.)"
    dim: "0 matches in 139 arXiv papers, Zenodo, or 3,511 live Skydex findings; 7/7 live SIMBAD clear"
  - label: lead two-body system
    value: "AstroSpectroSB1, P = 20.944 d, M₂ = 1.41 ± 0.10 M☉"
    dim: "metal-poor [M/H]=−1.47, 41/41 clean RVs (χ²_ν=0.81), Ca II FWHM 34.6 km/s"
  - label: wide-orbit 3D-jerk null
    value: "0 high-confidence BHs (69 / 69 killed)"
    dim: "100% of RVS-measured accelerators in 3.37M NssAccelerationAstro collapsed under 3D jerk"
  - label: wide exploratory targets
    value: "4 DR4–DR3 PM-confirmed (P ~ 20–25 yr)"
    dim: "M₂,min,2D = 2.62–5.50 M☉, G = 14.0–15.9, PM cos 0.952–0.999; need ground RV curvature"
  - label: excluded systems
    value: "11 prior Dec-2026 postings + 5 impostors"
    dim: "10 Zenodo postings + HD 346253 (ouranos-gaia-dr4-dark-companions) credited on Zenodo; 5 impostors rejected"
  - label: SIMBAD & follow-up
    value: "7 / 7 SIMBAD clear; optical RVs needed"
    dim: "2026-12-29 live simbad.idia.ac.za 15″ check (2 DR3 NSS-only, 5 none); ground RVs required"
viewer_data:
  export_pill: "7 strictly unannounced Gaia DR4 dark-companion candidates · raw RVS, SIMBAD & 3D-jerk vetted"
  plot:
    mode: scatter
    title: "Orbital period versus dark companion mass (7 unannounced candidates)"
    x_label: "Orbital period (days; estimated for wide accelerators)"
    y_label: "Dark companion mass M₂ or M₂,min,2D (M☉)"
    legend_pos: top-left
    series:
    - label: "Two-body high-confidence candidate (1)"
      color: "#257de0"
      style: points
      points:
      - [20.944, 1.41, 0.10]
    - label: "Two-body RV-follow-up NS candidates (2)"
      color: "#f47230"
      style: points
      points:
      - [1000.202, 1.70, 0.14]
      - [187.701, 1.61, 0.08]
    - label: "Wide-orbit acceleration exploratory candidates (4)"
      color: "#6c5ce7"
      style: points
      points:
      - [9131, 5.50]
      - [7119, 3.06]
      - [7805, 2.70]
      - [7809, 2.62]
reproduce:
  command: "python3 findings/code/gaia-dr4-seven-unannounced-dark-companions/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-seven-unannounced-dark-companions/verify_finding.py
      label: "Checks every count, range, plotted point, and table row against both released CSVs (standard library only)"
    - path: findings/code/gaia-dr4-seven-unannounced-dark-companions/gaia_dr4_novel_two_body_dark_companions.csv
      label: "3 strictly unannounced two-body Gaia DR4 dark-companion candidates"
    - path: findings/code/gaia-dr4-seven-unannounced-dark-companions/gaia_dr4_novel_wide_accel_candidates.csv
      label: "4 strictly unannounced wide-orbit NssAccelerationAstro exploratory candidates"
  repo: null
  data_inputs: "Full note, 7 unannounced candidates, and separate credit-preserving raw-RVS verification table for 11 prior December 2026 systems (10 Zenodo notes plus HD 346253 from ouranos-gaia-dr4-dark-companions): https://doi.org/10.5281/zenodo.25773525. Derived from public ESA Gaia DR4 tables and RVS spectra."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia"
  release: "Gaia DR4 (nss_two_body_orbit, nss_acceleration_astro, RVS spectra, epoch RVs)"
  usage_rules: "Public data. Please credit ESA Gaia."
known_check:
  date: "2026-12-29"
  sources:
    - "Live SIMBAD via IDIA Cape Town mirror (simbad.idia.ac.za, 15″ cone + bibcodes, 2026-12-29; alf Lyr control recovered)"
    - "Gaia DR4 bh_two_body_orbit (126), El-Badry et al. (2024) (21), Shahaf et al. (2023), Andrews et al. (2022)"
    - "139 indexed arXiv papers plus live arXiv and Zenodo APIs (2026-12-29), live OpenAlex (2026-12-26), and all 3,511 live Skydex findings + 27,135 companion code files (2026-12-29)"
  result: "Zero prior compact-companion claims for all 7 systems across live SIMBAD (7/7 clear: TYC 9133-226-1 and TYC 2560-1313-1 carry only Gaia DR3 NSS catalog 2023A&A...674A..34G; the remaining 5 have zero SIMBAD entries within 15″), arXiv, Zenodo, OpenAlex (2026-12-26), and live Skydex. Eleven other vetted two-body systems from the same blind search appeared in December 2026 Zenodo notes (10) or in Skydex finding ouranos-gaia-dr4-dark-companions (HD 346253, SB1, P = 344.93 d, by mjsechrest2) and are strictly excluded from new-discovery claims (credited separately in the companion Zenodo dataset)."
reported_to: "Zenodo (doi:10.5281/zenodo.25773525). Not peer reviewed."
---

## Plain-language summary

I searched all 5.94 million Gaia DR4 binary orbits and all 3.37 million accelerating stars, then tested survivors directly with raw Gaia RVS spectra, 3D orbital jerk, live SIMBAD queries, and literature cross-checks. This removes hot A-star impostors, collapses 69/69 RVS-measured wide-orbit accelerators, credits 11 previously posted December 2026 community systems separately, and isolates 7 strictly unannounced dark-companion candidates.

## Methods

Pre-unblinding gates passed on both catalogs: two-body blind control recall 33 / 36 (91.7%), 499 / 500 synthetic triple rejection, 0 / 20,500 noise/alias nulls; wide-orbit acceleration Gaia BH3 recall 16 / 17 (94.1%), 179 / 200 injected BHs (89.5%), 495 / 500 luminous-triple and 200 / 200 real WDS visual-double rejection, and 0 / 10,000 noise nulls. Raw Gaia DR4 RVS vetting excluded 5 impostors (including a 4.15 M☉ hot A-star/Algol risk with `P14/Ca854 = 1.11`). OpenAlex screening excluded 10 previously posted December 2026 Zenodo systems, and a 2026-12-29 live Skydex check excluded 1 additional system (`HD 346253`, `P = 344.93 d`, `SB1`) already listed in `ouranos-gaia-dr4-dark-companions` (`mjsechrest2`).

## Results

Three unannounced two-body orbit candidates (`0` arXiv, `0` Zenodo, `0` prior Skydex claims, `3 / 3` live SIMBAD clear on 2026-12-29):

| Gaia DR4 Source | Class | Solution | P (d) | e | M₁ (M☉) | M₂ (M☉) | RVS S/N | Valid RVs |
|---|---|---|---:|---:|---:|---|---:|---:|
| 6388944520600431744 | high_confidence | AstroSpectroSB1 | 20.944 | 0.049 | 0.81 | 1.41 ± 0.10 | 61.4 | 41 |
| 537489322871170304 | candidate_needs_rv_spec | Orbital | 1000.202 | 0.289 | 1.47 | 1.70 ± 0.14 | 5.2 | 0 |
| 1293857493467063168 | candidate_needs_rv_spec | SB1 | 187.701 | 0.471 | 1.37 | 1.61 ± 0.08 | 76.1 | 52 |

Four unannounced wide-orbit `NssAccelerationAstro` exploratory targets (`DR4–DR3` PM-aligned, `4 / 4` absent in live SIMBAD on 2026-12-29, `0` arXiv/Zenodo/Skydex; `69 / 69` RVS-measured accelerators collapsed under 3D jerk):

| Gaia DR4 Source | G (mag) | d (pc) | M₁ (M☉) | a_perp (AU/yr²) | P_est (yr) | M₂,min,2D (M☉) | PM cos |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3848906183209626624 | 13.99 | 872 | 1.06 | 0.871 | 25.00 | 5.50 | 0.952 |
| 3336261330598571136 | 14.36 | 1146 | 1.22 | 1.060 | 19.49 | 3.06 | 0.981 |
| 3713570836000052992 | 15.85 | 876 | 0.83 | 1.050 | 21.37 | 2.70 | 0.994 |
| 4546478798445229824 | 15.59 | 1329 | 0.90 | 1.024 | 21.38 | 2.62 | 0.999 |

## Discussion

- **Optical spectroscopy required:** All 7 systems remain candidates until ground-based high-resolution spectroscopy excludes inner binaries (3 two-body systems) or measures line-of-sight RV curvature `j_z` to break inclined-quadrature degeneracy (4 wide-orbit accelerators).
- **Completed live SIMBAD check (2026-12-29 UTC):** All 7 candidates were checked via `simbad.idia.ac.za` (`15″` cone + bibcodes): `6388944520600431744` (`TYC 9133-226-1`, `SB*`) and `1293857493467063168` (`TYC 2560-1313-1`, `SB*`) list only the Gaia DR3 NSS catalog (`2023A&A...674A..34G`), and the other 5 candidates have zero SIMBAD entries. Unauthenticated OpenAlex returned HTTP 429 on 2026-12-29 (all 7 cleared live OpenAlex with `0` hits on 2026-12-26).
- **Credit to prior December 2026 postings:** Eleven additional vetted two-body survivors — 10 posted on Zenodo in December 2026 and `HD 346253` (`P = 344.93 d`, `SB1`) posted in Skydex finding `ouranos-gaia-dr4-dark-companions` (`mjsechrest2`, `2026-12-18`) — are strictly excluded from this new-discovery page and credited in my companion Zenodo dataset.

AI tools assisted with the code, analysis, and writing. The full note and tables are at [doi:10.5281/zenodo.25773525](https://doi.org/10.5281/zenodo.25773525).
