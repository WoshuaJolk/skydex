---
id: hd-95872-b-gaia-dr4-true-mass
name: "HD 95872 b"
short_description: "Gaia weighs a Jupiter-like planet 235 light-years away: about five Jupiters, not a hidden brown dwarf"
claim: "A joint fit of 44 published velocities and 65 Gaia DR4 along-scan transits gives HD 95872 b a true mass of 5.1 (+0.5/-0.4) MJ and an inclination of 111 (+13/-15) deg. This supports a planet rather than a brown dwarf, and refines the ESA DR4 fit that was made without the published orbital phase."
claim_type: refinement
kind: exoplanet
status: candidate
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry
uat:
  - Exoplanets
  - Astrometry
  - Radial velocity
discoverer: "Thomas Coffy (@k4rm)"
discovered_date: "2026-12-27"
viewer: figure
images:
  figure: findings/assets/hd-95872-b-gaia-dr4-true-mass/figure.webp
  figure_caption: "Left: published velocities and the joint orbit. Right: the star's wobble from Gaia DR4 transits grouped in time, after removing the position, proper motion and parallax fitted together with the orbit, so these points are not independent of the model."
  survey: auto
coords:
  ra_deg: 165.865730
  dec_deg: -22.094375
identifiers:
  - HD 95872 b
  - HD 95872
  - Gaia DR4 3537576785745979904
summary_rows:
  - label: True mass
    value: "5.1 (+0.5/-0.4) MJ"
    dim: "95% range 4.4-6.3 MJ; m sin i = 4.7 +/- 0.3 MJ"
  - label: Inclination
    value: "111 (+13/-15) deg"
    dim: "95% range 84-133 deg"
  - label: Period
    value: "4301 (+130/-107) d"
    dim: "Gaia covers 5.1 of about 11.8 years"
  - label: Evidence
    value: "dBIC 92 over a single star"
    dim: "0 of 24 control stars come close; dBIC 5 over a plain acceleration"
reproduce:
  command: "python3 findings/code/hd-95872-b-gaia-dr4-true-mass/verify.py"
  files:
    - path: findings/code/hd-95872-b-gaia-dr4-true-mass/verify.py
      label: Offline check of the best orbit, model comparison, split tests and figure
    - path: findings/code/hd-95872-b-gaia-dr4-true-mass/epfit.py
      label: Epoch-astrometry fitter, including the joint MCMC
    - path: findings/code/hd-95872-b-gaia-dr4-true-mass/transits_hd95872.csv
      label: Gaia DR4 transits reduced from the CCD data
    - path: findings/code/hd-95872-b-gaia-dr4-true-mass/rv_hd95872_endl2016.csv
      label: Published velocities (Endl et al. 2016)
    - path: findings/code/hd-95872-b-gaia-dr4-true-mass/best_params.txt
      label: Best joint-fit parameters
    - path: findings/code/hd-95872-b-gaia-dr4-true-mass/joint_fit.json
      label: Posterior percentiles (2.5, 16, 50, 84, 97.5)
  data_inputs: "Gaia DR4 DataLink EPOCH_ASTROMETRY and rv_constrained_single_systems; VizieR J/ApJ/818/34"
credit:
  observed_by: "ESA Gaia; McDonald Observatory and Keck/HIRES (Endl et al. 2016)"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Planet: Endl et al. 2016. Mass analysis: Claude (Anthropic AI agent) for Thomas Coffy (@k4rm)"
data:
  survey: "Gaia DR4 epoch astrometry"
  release: "Gaia DR4 (2026-12)"
  usage_rules: "Public data; acknowledge ESA/Gaia/DPAC and Endl et al. 2016"
known_check:
  date: "2026-12-27"
  sources:
    - "Gaia DR4 rv_constrained_*, rv_combined, gaia_exoplanet_candidates, nss_* and nss_masses tables, by source id"
    - "Skydex index, the 18 entries of this hunt, and open issues and pull requests, by name and source id"
    - "NASA Exoplanet Archive (all published parameter sets) and exoplanet.eu"
    - "arXiv and OpenAlex by name; full text of 15 recent papers on Gaia planets and orbits"
    - "NASA ADS full text for \"HD 95872\" since 2016: 8 records, all from 2025 or earlier, before Gaia DR4 (screened by title)"
    - "VizieR by position: Washington Double Star catalogue, Gaia DR3 non-single stars, Kervella et al. 2022"
  result: "ESA's rv_constrained_single_systems has this planet (a0 0.406 mas, i 138 deg, equivalent to about 5.8 MJ) but with the RV reference time and argument of periastron set to zero. Kiefer et al. 2021 gave only a 3-sigma upper limit of 52 MJ. No joint fit to the velocities was found. SIMBAD was down."
reported_to: "not yet"
---

## Plain-language summary
HD 95872 b was found in 2016 from the to-and-fro motion of its star, which gives only a minimum mass. Gaia has now seen the star swing sideways as well, and together the two show a planet of about five Jupiter masses.

## Introduction
Velocities alone cannot rule out that a "planet" is a heavier object on a tilted orbit. The star has no Hipparcos data, so the usual Hipparcos-Gaia method could not settle this one.

## Methods
We fitted the 44 published McDonald and Keck velocities (Endl et al. 2016) together with 65 Gaia DR4 transits, assuming a stellar mass of 0.95 +/- 0.05 solar masses. The same astrometric code gave masses within about 1 sigma of published values for five known systems (Gaia-4 b, Gaia-5 b, HD 81040 b, BD-17 63 b, HD 132406 b). We also tested 24 similar field stars, 144 injected orbits, and a second published fitter.

## Results
The true mass is 5.1 (+0.5/-0.4) MJ and the inclination 111 (+13/-15) deg. The orbit beats a single-star model by dBIC = 92, and both Gaia fields of view show it at the predicted strength (1.03 +/- 0.10 and 0.97 +/- 0.10). No control star comes close, and the second fitter gives 5.0 MJ and 109 deg.

## Discussion
Gaia saw less than half an orbit, so its data alone cannot tell this orbit from a plain acceleration (dBIC = 5). The match with the velocity orbit is what supports the planet. If a free extra acceleration is allowed, the mass is 4.9 (+0.6/-0.5) MJ but the direction of the orbit becomes uncertain. ESA's inclination of 138 deg is about 2 sigma from ours. The missing orbital phase can shift the inclination that way, but we have not proved it is the cause. New velocities, or Gaia DR5, would test the orbit.

The analysis, code and text were produced by Claude (Anthropic) at the discoverer's request and have not been checked by a professional astronomer.
