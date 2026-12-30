---
id: jwst-industrial-gases-2026
name: "Industrial-Gas Technosignatures in 323 Public JWST Exoplanet Spectra (75 Planets, Null Result)"
short_description: "Frozen search of 323 public JWST spectra (75 planets, 649 tests) for NO2/CFCs/CF4/NF3/SF6: 0 detections"
claim: "A frozen survey of all 352 public JWST transmission and eclipse spectra in the NASA Exoplanet Archive on 2026-12-13 (323 spectra across 75 exoplanets covering at least one target band; 649 tests across NIRISS, NIRCam, NIRSpec, and MIRI) finds zero industrial-gas technosignature detections (NO2, CFC-11, CFC-12, CF4, NF3, SF6) at family-wise alpha = 0.01 in the primary model or any variant. Known CO2 at 4.3 microns in WASP-39 b is recovered in 7/8 NIRSpec spectra. Best nominal 95% upper limits (WASP-107 b MIRI transits, H2 envelope, 0.1 bar cloud deck, log10 VMR) reach -9.25 to -10.5, while rocky-planet limits remain far above Earth levels (best: CFC-12 < 629x Earth on GJ 486 b)."
claim_type: null-result
kind: technosignature-atmospheric-survey
uat:
  - "Exoplanet atmospheres"
  - "Transmission spectroscopy"
  - "Technosignatures"
  - "Search for extraterrestrial intelligence"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-14"
identifiers:
  - "doi:10.5281/zenodo.25191852"
summary_rows:
  - label: survey scope
    value: "323 JWST spectra · 75 planets · 649 tests"
    dim: "All 352 NASA Exoplanet Archive JWST spectra (NIRISS, NIRCam, NIRSpec, MIRI); 6 industrial gases"
  - label: detections (alpha = 0.01 FWER)
    value: "0 candidates"
    dim: "Most significant test (NO2 on WASP-17 b NIRISS) has local p = 0.0017 (~1.1 corrected) and 5/28 fake-molecule matches"
  - label: positive control (CO2 4.3 um)
    value: "7 / 8 WASP-39 b NIRSpec spectra"
    dim: "Forward model cross-checked against POSEIDON; 12 unit tests"
  - label: nominal 95% ULs
    value: "WASP-107 b: log10 VMR -9.25 to -10.5 · GJ 486 b: < 629x Earth CFC-12"
    dim: "Nominal limits only (known-gas baseline absorbs broad bands in 133/138 MIRI detection injections)"
reproduce:
  command: "Run tests/ (12 tests) and src/ survey pipeline against Zenodo spectra archive"
  files: []
  repo: "https://github.com/rpinho/jwst-industrial-gases-2026"
  data_inputs: "NASA Exoplanet Archive JWST transmission/eclipse spectra (PROVENANCE.csv), HITRAN, Totterdill+2016, POSEIDON opacities"
credit:
  observed_by: "JWST GTO/GO/ERS teams via NASA Exoplanet Archive"
  measured_by: "Ricardo Pinho (@rpinho), with Claude AI agents and 2-round blind clean-room AI refereeing"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "JWST (NIRISS, NIRCam, NIRSpec, MIRI)"
  release: "NASA Exoplanet Archive snapshot 2026-12-13"
  usage_rules: "CC-BY-4.0"
known_check:
  date: "2026-12-14"
  sources:
    - "Lin et al. (2014); Haqq-Misra et al. (2022); Lustig-Yaeger et al. (2023); Schwieterman et al. (2024)"
    - "Skydex jwst-miri-10planet-industrial-pollution-limits (10 MIRI LRS planets, 5 gases; complementary narrower sample)"
  result: "Covers all 75 planets and 323 JWST spectra across all four instruments including NO2, with wavelength-shifted fake-molecule controls and real-data injection tests."
reported_to: "Zenodo, DOI 10.5281/zenodo.25191852"
---

## Evidence
- Every test fits a per-segment polynomial plus known astrophysical gases (H2O, CO2, CH4, SO2, and others), then scans target gas abundance with a 1-million-draw null threshold corrected across all 649 tests, plus 18,172 wavelength-shifted "fake molecule" negative controls.
- Two rounds of independent blind clean-room AI refereeing (Claude) concluded with minor revisions and no fatal issues, adding real-data injection checks.

## Measured
- **Zero detections:** No test crosses family-wise alpha = 0.01. The lowest local p-value (NO2 in WASP-17 b NIRISS, p = 0.0017) is ~1.1 after multiple-testing correction and is matched by 5 of 28 wavelength-shifted fake molecules. Across the survey, 33/18,172 fake-molecule tests cross the white-noise threshold (0.28 expected), confirming correlated structure in real spectra.
- **Upper limits:** Best 95% nominal limits (WASP-107 b MIRI, H2 envelope, 0.1 bar deck) in log10 VMR: NO2 -9.25, CFC-11 -9.25, CFC-12 -9.5, CF4 -10.5, NF3 -9.25, SF6 -9.25 (formal at 736 K). For rocky planets assuming an N2 atmosphere, best limits are CFC-12 < 629x Earth (GJ 486 b) and < 1,990x Earth (LHS 3844 b).
- **Injection audit:** Re-running real spectra with gases injected at their limit hides the injection in only 7/458 tests, but only 5/138 MIRI injections are formally detected because the known-gas + polynomial baseline absorbs broad bands.

## Limitations
- Limits depend on the isothermal, gray-cloud (0.1 bar) forward model (moving the deck to 1 mbar weakens limits by ~2 dex), and lab cross-sections are near room temperature.
- Only spectra in the NASA Exoplanet Archive table on 2026-12-13 were searched. Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/jwst-industrial-gases-2026` (full spectra and per-test products archived at Zenodo `10.5281/zenodo.25191852`).
