---
id: venus-phosphine-frozen-family-2026
name: "Venus Phosphine (266.94 GHz): Frozen Pipeline-Family Reanalysis of JCMT 2017 and ALMA 2019"
short_description: "Frozen 648-1296 pipeline family on JCMT 2017 & ALMA 2019 Venus data finds no robust PH3 detection"
claim: "A pre-registered family of 648-1296 spectral processing configurations applied to the public JCMT 2017 (S16BP007) and ALMA 2019 (2018.A.00023.S, Nov 2020 recalibrated all-baseline cubes) Venus 266.94 GHz datasets, calibrated against line-free null windows and injected absorption lines, finds no robust PH3 J=1-0 detection. ALMA 2019 yields median calibrated z = 0.67 with 1.2% of 409 passing configurations reaching z = 3; JCMT 2017 yields median z = -0.59 with 0 of 826 reaching z = 3, though its calibrated noise (2.9e-4 of continuum) is comparable to the published JCMT depth so our method cannot directly test the 2017 JCMT claim."
claim_type: null-result
kind: planetary-spectroscopy-reanalysis
uat:
  - "Venus"
  - "Planetary atmospheres"
  - "Submillimeter astronomy"
  - "Biosignatures"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-14"
identifiers:
  - "doi:10.5281/zenodo.25192116"
  - "ALMA 2018.A.00023.S"
  - "JCMT S16BP007"
summary_rows:
  - label: ALMA 2019 (2018.A.00023.S)
    value: "median z = 0.67 · 1.2% of 409 configs >= 3"
    dim: "Nov 2020 recalibration, all baselines; published depth detectable on our line-to-continuum scale"
  - label: JCMT 2017 (S16BP007)
    value: "median z = -0.59 · 0/826 configs >= 3"
    dim: "Calibrated noise 2.9e-4 of continuum (~published depth), so JCMT test is sensitivity-limited"
  - label: calibration controls
    value: "648-1296 pre-fixed configs"
    dim: "Calibrated on line-free windows and synthetic injections plus JCMT image-sideband SO2 check"
reproduce:
  command: "python tests/test_pipeline.py && python scripts/analyze.py alma_narrow"
  files: []
  repo: "https://github.com/rpinho/venus-phosphine-frozen-family-2026"
  data_inputs: "CADC JCMT archive (S16BP007), ALMA archive (2018.A.00023.S), CDMS and JPL line catalogs"
credit:
  observed_by: "JCMT (EAO/CADC) and ALMA (ESO/NRAO/NAOJ)"
  measured_by: "Ricardo Pinho (@rpinho), with Claude AI agents and blind clean-room AI refereeing"
  found_by: "Original claim by Greaves et al. (2020, 2021); frozen pipeline-family reanalysis by Ricardo Pinho (@rpinho)"
data:
  survey: "JCMT 2017, ALMA 2019"
  release: "Public archival cubes and raw scans"
  usage_rules: "CC-BY-4.0"
known_check:
  date: "2026-12-14"
  sources:
    - "Greaves et al. (2020, 2021); Snellen et al. (2020); Villanueva et al. (2021); Akins et al. (2021)"
    - "Skydex venus-jcmt-2022-2025-phosphine-null-fourier-audit (2022-2025 JCMT campaigns; distinct epochs)"
  result: "Distinct from prior single-pipeline reanalyses and from the 2022-2025 JCMT Namakanui audit: evaluates a pre-fixed, injection-calibrated family of 648-1296 choices across both JCMT 2017 and ALMA 2019."
reported_to: "Zenodo, DOI 10.5281/zenodo.25192116"
---

## Evidence
- `FREEZE.md` fixed the family of 648-1296 polynomial/baseline/window processing configurations before inspecting the PH3 266.94 GHz window, calibrating every configuration on line-free null windows and injected lines.
- An independent `xcheck/` re-implementation of the controls written from `FREEZE.md` alone verifies the pipeline; a blind clean-room AI referee audited the study (`REFEREE_R1.md`) followed by two wording reviews.

## Measured
- **ALMA 2019 (Nov 2020 recalibrated all-baseline cubes):** Across 409 configurations passing null and injection controls, median calibrated z is 0.67 and only 1.2% reach z = 3. Lines at the published depth would have been recovered on our all-baseline line-to-continuum scale.
- **JCMT 2017 (raw S16BP007 data):** Across 826 passing configurations, median calibrated z is -0.59 and 0/826 reach z = 3. However, our calibrated noise floor is 2.9e-4 of the continuum (about the published line depth), versus 0.8e-4 quoted by Greaves et al. from a different pipeline.
- Includes a JCMT image-sideband SO2 check and comparison against the sibling ALMA QA3 analysis (`rpinho/venus-phosphine-alma-qa3-2026`).

## Limitations
- Greaves et al. (2021) normalized to the continuum remaining after a >33 m baseline cut; if a real line is spatially compact, its depth on our all-baseline scale is ~4x smaller and below this test's sensitivity.
- Because the calibrated JCMT noise (2.9e-4) matches the published depth, the JCMT result is sensitivity-limited rather than a refutation. Calibrated z uses overlapping line-free windows and carries tens-of-percent uncertainty. Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/venus-phosphine-frozen-family-2026`, run `tests/test_pipeline.py` and `scripts/analyze.py alma_narrow` (or full reruns per `RUNS.md`). Zenodo DOI: `10.5281/zenodo.25192116`.
