---
id: gaia-dr4-dyson-audit-2026
name: "Multi-Survey Archival Audit of 393 Mid-IR-Excess Stars (Gaia DR4, LoTSS DR3, RACS, AllWISE)"
short_description: "Uniform Gaia DR4 + LoTSS DR3 audit of 393 Dyson-sphere candidates: 82% of fresh dual-band excess stars vetoed"
claim: "Uniform archival audit of 393 unique mid-infrared-excess stars (10 Project Hephaistos M-dwarfs, 53 Contardo & Hogg 2024 FGK candidates, and 331 fresh 150-pc W1-W3 > 1.5 mag stars from 158,870 quiet main-sequence stars; 1 overlap Hephaistos_A == Fresh_159) combining Gaia DR4, LOFAR LoTSS DR3 (144 MHz), RACS-low/mid/high, VLASS, NVSS, FIRST, CatWISE2020, AllWISE, 2MASS, DES DR2, and VHS DR5 finds zero confirmed technosignatures. Seven of 10 Hephaistos candidates fail hard archival vetoes, Candidate D has a newly identified suggestive 144 MHz LoTSS DR3 source (ILTJ232751.20+050628.0 at 2.37 arcsec NW, 1.77 mJy, 8.26 sigma peak, local Poisson p_all = 0.00060), and E/F remain unresolved outside Northern LOFAR coverage. In the fresh 150-pc sample, 82.4% (112/136) of dual-band excess stars fail automated hard archival vetoes (89.0%, 121/136, if Gaia H-alpha emission is also excluded)."
claim_type: null-result
kind: technosignature-audit
uat:
  - "Technosignatures"
  - "Infrared excess"
  - "Debris disks"
  - "Radio astronomy"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
identifiers:
  - "doi:10.5281/zenodo.25736487"
  - "ILTJ232751.20+050628.0"
summary_rows:
  - label: sample audited
    value: "393 unique stars (10 Hephaistos, 53 Contardo+24, 331 fresh 150-pc)"
    dim: "Fresh sample drawn from 158,870 WISE-selected quiet MS stars; 1 overlap (Hephaistos_A == Fresh_159)"
  - label: Project Hephaistos (A-J)
    value: "7 hard-vetoed · 1 suggestive radio (D) · 2 unresolved (E, F)"
    dim: "New LoTSS DR3 source ILTJ232751.20+050628.0 at 2.37 arcsec NW of D (1.77 mJy, 8.26 sigma, p_all = 0.00060)"
  - label: Contardo & Hogg (2024)
    value: "40/53 (75.5%) hard-vetoed · 1/53 dual-band survivor"
    dim: "10 radio hits (4 new in LoTSS DR3), 15 DR4 beam neighbors; sole dual-band survivor is known Moor+21 debris disk"
  - label: fresh 150-pc dual-band
    value: "112/136 (82.4%) fail automated hard vetoes"
    dim: "121/136 (89.0%) if Gaia H-alpha emission is also vetoed; 3 Southern unexplained survivors outside DES/LOFAR"
reproduce:
  command: "pip install -r requirements.txt && python3 verify_all.py"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/aliens/gaia_dr4_dyson_audit"
  data_inputs: "ESA Gaia DR4, LOFAR LoTSS DR3 (J/A+A/707/A198), RACS-low/mid/high, VLASS, NVSS, FIRST, CatWISE2020, AllWISE, 2MASS, DES DR2, VHS DR5, Herschel-PACS"
credit:
  observed_by: "ESA Gaia, LOFAR, ASKAP/RACS, NRAO/VLASS/NVSS/FIRST, NASA WISE/2MASS, DES, VISTA/VHS"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted analysis and 3-round cross-lab blind adversarial refereeing (Claude Opus 5.6 and GPT-6.3 Astra)"
  found_by: "Published candidates from Suazo et al. (2024), Ren et al. (2026), Contardo & Hogg (2024); uniform Gaia DR4 + LoTSS DR3 audit by Ricardo Pinho (@rpinho)"
data:
  survey: "Gaia DR4, LOFAR LoTSS DR3, RACS, AllWISE, CatWISE2020"
  release: "Public archival releases through 2026"
  usage_rules: "CC-BY-4.0; public astronomy archives"
known_check:
  date: "2026-12-29"
  sources:
    - "Suazo et al. (2024); Ren et al. (2026); Contardo & Hogg (2024); Shimwell et al. (2026, LoTSS DR3)"
    - "Skydex spherex-hephaistos (PR #113, SPHEREx check on Hephaistos A-J) and allwise-fully-enclosed-dyson-sphere-null"
  result: "Extends prior Hephaistos checks to Gaia DR4 + LOFAR LoTSS DR3 across 393 unique stars and identifies the new 144 MHz source 2.37 arcsec NW of Hephaistos D."
reported_to: "Zenodo, DOI 10.5281/zenodo.25736487"
---

## Evidence
- Every one of the 393 unique mid-infrared-excess stars is audited with an identical pipeline separating hard archival vetoes (AllWISE quality/blends/low W3 SNR, Gaia DR4 RUWE >= 1.2, DR4 NSS orbits/accelerations/resolved pairs, DR4 YSO/EB/AGN/QSO flags, 12.5 arcsec DR4 beam neighbors, epoch-propagated astrometric offsets > 1.0 arcsec, and 12 arcsec explicit VizieR radio/QSO/known-disk cross-matches) from informational flags (generic variability, H-alpha emission, CatWISE2020 proper-motion tension).
- Three rounds of independent cross-lab blind adversarial refereeing (Claude Opus 5.6 and GPT-6.3 Astra) closed all fatal issues; `verify_all.py` recomputes every per-source decision offline from archived `raw_sources/`.

## Measured
- **Project Hephaistos (A-J):** 7 fail hard archival vetoes (A, B, C, G previously flagged radio/blends; H, I, J marginal W3 SNR 2.2-2.4, with I also having an 11.53 arcsec DR4 neighbor). Candidate D (`Gaia DR3/DR4 2660349163149053824`) has a newly identified 144 MHz LOFAR LoTSS DR3 source, `ILTJ232751.20+050628.0` (2.37 arcsec NW, 1.77 mJy integrated, 8.26 sigma peak; local 30-arcmin Poisson chance alignment p_all = 0.00060, p_>= = 0.00024). Candidates E and F remain unresolved outside Northern LOFAR coverage.
- **Contardo & Hogg (2024) (53 FGK):** 40/53 (75.5%) fail hard vetoes (including 10 explicit radio hits, 4 newly detected in LoTSS DR3, and 15 DR4 beam neighbors). Only 1/53 (`Contardo_50`, known Moor et al. 2021 extreme debris disk) survives hard vetoes with dual-band W4 SNR >= 3.5.
- **Fresh 150-pc WISE Sample (158,870 parent stars):** 331 stars have W1 - W3 > 1.5 mag (92/331 survive hard vetoes). Among 136 dual-band excess stars (W3 >= 5, W4 >= 3.5), 112/136 (82.4%) fail automated hard vetoes (68 DR4 beam neighbors, 65 DR4 YSOs, 34 known disks/PMS, 12 radio hits, 8 DR4 NSS binaries), leaving 24/136 (15/136 without H-alpha emission; 3 Southern targets without distinct DES/VHS neighbors in our archive).

## Limitations
- Candidate D is classified as suggestive radio contamination rather than conclusively debunked because Ren et al. (2026) place the AllWISE W3 centroid to the NE (3.09 arcsec from the NW LoTSS peak); high-resolution VLA/e-MERLIN + JWST/MIRI imaging is needed.
- Because the 158,870-star parent sample is WISE-flux-censored and lacks injection-recovery completeness, we report exact conditional survival counts rather than a population occurrence upper limit.

## Reproduce
Clone `https://github.com/rpinho/space` (`aliens/gaia_dr4_dyson_audit/`), install `requirements.txt`, and run `python3 verify_all.py`. Zenodo archive: `10.5281/zenodo.25736487` (concept `10.5281/zenodo.25736486`, CC-BY-4.0). Not externally peer-reviewed.
