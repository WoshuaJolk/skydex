---
id: nsc-dr2-fast-star-motions
name: "The NOIRLab Source Catalog DR2 loses track of many fast stars"
batch_count: null
short_description: "Look up a very fast star in this catalogue and its motion is wrong or missing three times in four; a tool recovers most"
claim: "In an audit of 1,592 isolated Gaia DR3 stars (G 15–20.7), the NOIRLab Source Catalog DR2 entry nearest to a star faster than 0.5 arcsec/yr has a wrong or missing motion in 406 of 527 cases (77%), against 3% for matched slow stars; at 0.1–0.2 arcsec/yr the excess is 13 points (95% interval 8–20). Relinking the single sightings recovers 469 of the 555 stars that no entry gets right (85%)."
claim_type: archival audit
kind: catalog-audit
uat:
  - Proper motions
  - Catalogs
  - Astrometry
moving: false
discoverer: "Patrick Manev (@patrickmanev); AI-assisted analysis"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  figure: "findings/assets/nsc-dr2-fast-star-motions/figure.webp"
  figure_caption: "Left: 38 sightings of one sample star along its true Gaia path, split into five catalogue entries. Right: raw share of stars with a wrong or missing catalogue motion versus speed; the table below gives the excess over the slow stars. Red: entry nearest the star at 2016.0. Blue: no entry of the star is right. Grey: colour-matched slow stars (line) and stars at 0.02–0.1 arcsec/yr (diamonds). Dashed: predicted from visit dates and position errors. Bars: 95% intervals."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "NOIRLab Source Catalog DR2"
  - "nsc_dr2.object"
  - "nsc_dr2.meas"
summary_rows:
  - label: "Nearest entry wrong, above slow stars"
    value: "+13 points at 0.1–0.2 arcsec/yr"
    dim: "95% interval 8–20; +73 (66–79) above 0.5 arcsec/yr"
  - label: "No entry right, above slow stars"
    value: "+7 points at 0.1–0.2 arcsec/yr"
    dim: "95% interval 2–12; +48 (42–55) above 0.5 arcsec/yr"
  - label: "Outcome predicted from visit dates and position errors"
    value: "849 of 987 (86%)"
    dim: "stars above 0.3 arcsec/yr with 6 or more sightings; a plain guess scores 62%"
  - label: "Lost stars recovered by relinking"
    value: "469 of 555 (85%)"
    dim: "23 others get a wrong motion that looks usable; the warning caught 15 of 24 in a fresh test"
viewer_data: {}
reproduce:
  command: "python3 findings/code/nsc-dr2-fast-star-motions/reproduce_table.py"
  files:
    - path: findings/code/nsc-dr2-fast-star-motions/nsc_mover_relink.py
      label: Tool that relinks one star or a list (standard library only)
    - path: findings/code/nsc-dr2-fast-star-motions/results.md
      label: Full tables, both sets of slow stars, definitions, tool usage
    - path: findings/code/nsc-dr2-fast-star-motions/reproduce_table.py
      label: Prints every table and draws the figure from the two CSV files
    - path: findings/code/nsc-dr2-fast-star-motions/stars.csv
      label: Fast stars with outcome, prediction and relinking result
    - path: findings/code/nsc-dr2-fast-star-motions/controls.csv
      label: Slow comparison stars, both sets
    - path: findings/code/nsc-dr2-fast-star-motions/example_star.csv
      label: The 38 sightings of the star in the figure, with the entry each was filed under
    - path: findings/code/nsc-dr2-fast-star-motions/corrections.csv
      label: "Corrections: 824 stars whose nearest entry is wrong, with all their entries and the joined motion"
    - path: findings/code/nsc-dr2-fast-star-motions/make_corrections.py
      label: Builds the corrections table from the downloads
    - path: findings/code/nsc-dr2-fast-star-motions/rules.md
      label: Rules fixed in advance and every later change
    - path: findings/code/nsc-dr2-fast-star-motions/code_test.py
      label: Test of the public grouping code
    - path: findings/code/nsc-dr2-fast-star-motions/measure.py
      label: Download and classification
    - path: findings/code/nsc-dr2-fast-star-motions/outcome2.py
      label: Definition of a right motion and of each outcome
    - path: findings/code/nsc-dr2-fast-star-motions/eligible2.py
      label: Which stars could have been measured
    - path: findings/code/nsc-dr2-fast-star-motions/match2.py
      label: Choice of slow stars of the same colour
    - path: findings/code/nsc-dr2-fast-star-motions/grouping.py
      label: Grouping steps used for the prediction
    - path: findings/code/nsc-dr2-fast-star-motions/curve.py
      label: Fitted curve for the 10-point speed
    - path: findings/code/nsc-dr2-fast-star-motions/common.py
      label: Star paths and shared settings
  repo: null
  data_inputs: "NOIRLab Astro Data Lab, anonymous queries: nsc_dr2.object, nsc_dr2.meas, nsc_dr2.exposure, gaia_dr3.gaia_source"
credit:
  observed_by: "DECam (Blanco 4-m), Mosaic-3 (Mayall 4-m) and 90Prime (Bok 2.3-m) observers; ESA Gaia"
  measured_by: "NOIRLab Source Catalog DR2 (Nidever et al. 2021) and ESA Gaia DPAC; audit by Patrick Manev (@patrickmanev)"
  found_by: "Patrick Manev (@patrickmanev); AI-assisted analysis"
data:
  survey: "NOIRLab Source Catalog and ESA Gaia"
  release: "NSC DR2 and Gaia DR3"
  usage_rules: "This work uses the NOIRLab Source Catalog and services of the Astro Data Lab at NSF NOIRLab, which is operated by AURA under a cooperative agreement with the National Science Foundation, and data from the ESA mission Gaia, processed by the Gaia DPAC."
known_check:
  date: "2026-12-27"
  sources:
    - "NSC DR1 paper (arXiv:1801.01885) and DR2 paper (arXiv:2011.08868)"
    - "Astro Data Lab NSC page"
    - "44 relevant papers citing NSC DR2 and 8 citing DR1, opened in full"
    - "NASA ADS: all 83 papers citing DR1 or DR2, 77 of them searched in full text for passages on lost, split or limited fast stars"
    - "Best et al. 2018 (arXiv:1701.00490), Bihain 2023 (arXiv:2308.00104), Nosirov et al. 2026 (arXiv:2611.35343), Fasbender and Nidever 2021 (arXiv:2109.00088)"
    - "Skydex: all 2,816 entries, checked 2026-12-27"
  result: "The DR1 paper states the limit in words, and split fast stars are mentioned elsewhere. No published measurement of the DR2 loss against speed was found."
reported_to: "not yet"
---

## Plain-language summary
Nearby stars often stand out by moving quickly across the sky. Catalogues join sightings from different nights into one entry per star, but fast stars move on between visits. The NOIRLab Source Catalog DR2 often files them as several objects with wrong or missing motions. Even when no entry is right, the single sightings give the true motion 85% of the time.

## Introduction
DR1's authors warned that motions "are effectively limited to ≲200 mas yr⁻¹ (although this depends on the cadence)", or 0.2 arcsec/yr (arXiv:1801.01885, §3.4). Data Lab calls DR2's grouping (arXiv:2011.08868) "substantially upgraded in DR2 to better handle faster moving stars". Split fast stars were relinked in Pan-STARRS (arXiv:1701.00490) and counted in NSC (27 stars, arXiv:2308.00104), but we found no earlier measurement of loss against speed.

## Methods
We took 1,592 isolated Gaia DR3 stars (G 15–20.7) faster than 0.1 arcsec/yr with enough DR2 visits, and paired 1,372 with slow stars of similar colour, brightness and visits. A motion is right within 15% or 30 mas/yr of Gaia's, whichever is larger. We asked whether the entry nearest each star's 2016.0 position is wrong, and whether no entry is right. To predict this, we ran DR2's published grouping on each star's true path, with its sightings' real dates and position errors. Colour was matched only after the first result, because fast stars are redder; the original table, with larger losses, is attached.

## Results
Above 0.5 arcsec/yr, the nearest entry has a wrong or missing motion for 406 of 527 stars (77%), against 3% for matched slow stars. Excess over them, in percentage points (95% intervals):

| Speed (arcsec/yr) | Pairs | Nearest wrong | No entry right |
|---|---:|---:|---:|
| 0.1–0.2 | 230 | +13 (8–20) | +7 (2–12) |
| 0.2–0.3 | 243 | +30 (22–37) | +17 (11–24) |
| 0.3–0.4 | 223 | +33 (26–40) | +18 (13–24) |
| 0.4–0.5 | 221 | +49 (40–57) | +25 (18–33) |
| 0.5–0.6 | 288 | +66 (58–74) | +38 (30–46) |
| 0.6–0.8 | 94 | +81 (73–89) | +64 (53–74) |
| 0.8–1.2 | 62 | +85 (76–93) | +65 (51–78) |

In all, 824 of 1,592 nearest entries are wrong: 169 list no motion, 200 an impossible one (above 10 arcsec/yr) and 455 a believable one.

The cause is the gap between visits. For the 987 stars above 0.3 arcsec/yr with six or more sightings, we predicted correctly for 86% (95% interval 84–88) whether any entry is right; a constant guess scores 62%. We expected "no entry right" to reach 10 points at 0.22 arcsec/yr, but it does so at 0.13 (0.18 after colour matching).

Starting from a motion 20% off, relinking recovered 469 of the 555 stars with no right entry (85%). Another 23 got a wrong motion that looks usable; in a fresh test the tool flagged 15 of 24 such cases. Empty sky gave a false motion in 1.5% of tries.

## Discussion
DESI took some fast-star targets from NSC (arXiv:2306.06308, B.11). Above 0.2 arcsec/yr, or 0.1 when the nearest entry must be right, use the single sightings, as a Solar System search did (arXiv:2109.00088). `nsc_mover_relink.py` does this from an approximate motion, so it cannot discover movers. `corrections.csv` lists which entries belong together for the 824 stars, with joined motions; Gaia's are more accurate. None of this covers fainter or crowded stars.
