---
id: likely-six-solar-mass-black-hole
name: 'A likely six-solar-mass black hole missed by every Gaia search'
short_description: 'An unseen ~6 Msun companion on a 148.75-day orbit around an A-type giant; no published Gaia search flagged it'
subtitle: Gaia DR4 4306843262838331008 · A-type giant · 1.7-2.2 kpc · black-hole candidate
claim: 'The A-type giant Gaia DR4 4306843262838331008 is most probably orbited by a dormant black hole of about 6 Msun that no published Gaia search identified. Gaia''s 41 RVS epoch spectra move with its 148.75-day orbit (Bayes factor 592:1, K = 92 km/s), and for a 2.70 Msun host the astrometry requires M2 >= 3.75 Msun (joint fit 6.2, 5.0-7.6). Black-hole probability 0.75 (0.71 calibrated) with hidden stars around a stripped host omitted; 0.54 (uncalibrated) if they are admitted; calibrated 0.29 (0.18-0.50 over choices) at the 95% visit-noise limit, and 0.19 without the most influential visit.'
claim_type: new discovery (black-hole candidate)
kind: compact-object
uat:
- Black holes
- Astrometric binary stars
- Compact objects
moving: false
discoverer: Varun Mathur (@twobitapps)
discovered_date: '2026-12-27'
viewer: sky-cutout
coords:
  ra_deg: 286.24148
  dec_deg: 7.61992
identifiers:
- Gaia DR4 4306843262838331008
- doi:10.5281/zenodo.25695650
- doi:10.5281/zenodo.25727091
- doi:10.5281/zenodo.25853966
images:
  fov_arcsec: 60
  survey: auto
summary_rows:
- label: Companion mass
  value: 6.2 (5.0-7.6) Msun joint fit; >= 3.75 Msun from the astrometry
  dim: dark companion, host 2.70 +- 0.45 Msun
- label: Orbit
  value: P = 148.75 d, e = 0.50
  dim: our sky-only refit of Gaia DR4 astrometry; OpenOrbit P = 148.76 d, e = 0.51
- label: Black-hole probability
  value: 0.75 on all data, hidden stars around a stripped host omitted
  dim: 0.97 (0.91 calibrated) for any dark compact companion; 0.44-0.88 over sampler runs and neutron-star priors; 0.54 if stripped-host groups are admitted; at the 95% visit-noise limit at most 0.58, calibrated 0.29 (0.18-0.50 over choices); 0.44 without the most influential visit (calibrated 0.19)
- label: Test
  value: five spectra in mid-2027
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: 'Gaia DR4 epoch astrometry and RVS epoch spectra (public); OpenOrbit; SDSS-V. Paper, stored results and paper-only code: doi:10.5281/zenodo.25695650.'
credit:
  observed_by: ESA Gaia (DPAC); SDSS-V
  measured_by: Varun Mathur (analysis with AI agents)
  found_by: 'Orbit: OpenOrbit (El-Badry et al. 2026, arXiv:2612.30798) from Gaia DR4 data. Black-hole identification and the evidence beyond the orbit: Varun Mathur.'
data:
  survey: Gaia DR4
  release: Gaia DR4 (Dec 2026)
  usage_rules: Public data; acknowledgements in the Zenodo paper
known_check:
  date: '2026-12-27'
  sources:
  - Gaia DR4 non-single-star orbit tables (no orbit) and Gaia DR4 black-hole candidates (not listed)
  - OpenOrbit (arXiv:2612.30798; orbit below all 371 orbits its black-hole search selected, in signal-to-noise) and El-Badry et al. (arXiv:2612.41239; not listed)
  result: 'No published work identifies this star as a black-hole host; the literature log is in the paper.'
reported_to: Zenodo preprint doi:10.5281/zenodo.25695650 (2026-12-27); version 2 doi:10.5281/zenodo.25727091 (2026-12-28); version 3 doi:10.5281/zenodo.25853966 (2026-12-31).
---

## Summary
Paper (version 3): https://doi.org/10.5281/zenodo.25853966 · Overview: https://astrophysics.hyper.space/likely-six-solar-mass-black-hole/

## Caveats
Still a candidate: the host mass is unmeasured and the limit weakens without two visits. Five mid-2027 spectra would test it.
