---
id: ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole
name: 'Heaviest neutron star or lightest black hole? A red giant''s unseen companion'
short_description: 'An unseen 2.39 Msun companion (if dark) on a ~39-yr orbit around the red giant UCAC2 9255556; its nature is open'
subtitle: Orbit and mass measurement · Gaia DR4 epoch astrometry + RVS epoch velocities + RAVE 2012 + TESS asteroseismology · nature open
claim: 'The red giant UCAC2 9255556 (Gaia DR4 6077537779376095104) has an unseen companion of 2.39 (+0.28, -0.22) Msun if dark (95%: 1.98-2.98). If it is one dark object, it is a neutron star at the top of the known mass range or a black hole at the bottom, at the lower edge of the mass gap. Gaia DR4 lists the star only as an acceleration and a velocity trend. Its epoch astrometry and velocities cover the 2015.4 periastron and, with a 2012 RAVE velocity, give this mass and an e = 0.63 orbit of 39 (+24, -11) yr. As one orbit the companion exceeds the 1.4 Msun white-dwarf limit in every posterior. The data do not choose among a heavy neutron star or light black hole, hidden ordinary stars and white-dwarf hierarchies: the orbit misses companion light below about 11%, enough to hide 2-3 main-sequence stars, and short arcs can mislead.'
claim_type: orbit and dynamical-mass measurement (nature open)
kind: compact-object
uat:
- Astrometric binary stars
- Red giant stars
- Multiple stars
- Compact objects
- Neutron stars
- Black holes
moving: false
discoverer: Varun Mathur (@twobitapps)
discovered_date: '2026-12-15'
viewer: figure
coords:
  ra_deg: 185.43637
  dec_deg: -52.34303
identifiers:
- UCAC2 9255556 = Gaia DR4 6077537779376095104 = TIC 15530449
- doi:10.5281/zenodo.25217392
- doi:10.5281/zenodo.25823055
images:
  figure: findings/assets/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/figure.webp
  figure_caption: 'Every neutron star and black hole with a measured mass and orbital period (compilation: Mathur 2026, doi:10.5281/zenodo.25162299). Grey: accreting binaries and binary pulsars. Black squares and open vermilion circles: dormant black holes and candidates found from a star''s motion; purple: published mass-gap candidates. Blue: 68% and 95% regions for UCAC2 9255556 if its companion is one dark object. Radio pulsars in wider orbits (PSR J2032+4127, PSR J1024-0719) have no measured masses.'
  fov_arcsec: 60
  survey: auto
summary_rows:
- label: Companion mass (if dark)
  value: '2.39 (+0.28, -0.22) Msun; 95% 1.98-2.98; 2.53 (95% 2.01-3.30) with even odds on the asteroseismic host'
  dim: 'asteroseismic host of 1.03 Msun; the mass rises with the prior-capped period, 2.18 at 25 yr and 2.74 at 100'
- label: Orbit
  value: 'P = 39 (+24, -11) yr, e = 0.63, periastron 2015.4'
  dim: 'Gaia DR4 epoch astrometry and velocities, which cover the periastron, with a 2012 RAVE velocity; the DR4 catalogue lists only an acceleration and a velocity trend'
- label: White-dwarf limit
  value: 'as one orbit, above 1.4 Msun in every posterior; in uncalibrated profile fits a dark companion at 1.4 Msun costs delta chi2 = 51 (31 for a 0.82 Msun host)'
  dim: 'without RAVE, for a 0.82 Msun host the light-free delta chi2 = 9 bound is 1.41-1.49 Msun, depending on light and chromatic term: at the limit, not an exclusion'
- label: Tests on simulated companions
  value: 'none of 196 simulated white-dwarf-mass companions gave a posterior like this star''s; 4 of 60 at 1.4-1.8 Msun did, none reaching the 1.98 Msun bound'
  dim: 'short arcs can mislead: 3 of 7 simulated companions below 2 Msun (39-150 yr, most periastra unseen) were put confidently above it, and 11 of 15 shortened arcs of nine giants put their known white dwarfs above 1.4 Msun, all with intervals over fivefold (this star: 1.7)'
- label: Nature
  value: 'open: if it is one dark object, a neutron star at the top of the known mass range or a black hole at the bottom; hidden ordinary stars and white-dwarf hierarchies also remain; the data do not choose'
  dim: 'the orbit misses companion light below about 11%, enough to hide 2-3 main-sequence stars; a shorter orbit with a third body is not excluded (it fits as well only with a dark one of 5 Msun or more)'
- label: Test
  value: 'high-resolution spectra can test for a hidden solar-type star; the orbit predicts RV -86.5 km/s (-87.0 to -85.8) on the Gaia RVS scale at the end of 2026'
  dim: 'a candidate TESS cycle, as from a close inner pair, is not established by rules set in advance'
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: 'Gaia DR4 epoch astrometry and RVS epoch velocities for source 6077537779376095104 (public); RAVE DR6; TESS light curves. Paper, code, inputs, thinned posterior samples and a one-file verifier: doi:10.5281/zenodo.25823055.'
credit:
  observed_by: ESA Gaia (DPAC); RAVE; TESS
  measured_by: Varun Mathur (with Claude via Claude Code)
  found_by: 'Acceleration and velocity trend: Gaia DR3/DR4 non-single-star catalogues. Orbit and dynamical mass: Varun Mathur.'
data:
  survey: Gaia DR4
  release: Gaia DR4 (Dec 2026)
  usage_rules: Public data; acknowledgements in the Zenodo paper
known_check:
  date: '2026-12-15'
  sources:
  - Gaia DR3 SecondDegreeTrendSB1 and DR4 TrendSB1 + JerkColour (credited as the detection of the acceleration)
  - No published orbit or mass found (SIMBAD, arXiv, Zenodo, Skydex; Dec 13 2026)
reported_to: Zenodo preprint doi:10.5281/zenodo.25217392 (version 3.1, 2026-12-14); version 4.1 doi:10.5281/zenodo.25738741 (2026-12-28); version 4.3 doi:10.5281/zenodo.25823055 (2026-12-31).
---

## Summary
Paper (version 4.3): https://doi.org/10.5281/zenodo.25823055 · Overview: https://astrophysics.hyper.space/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/

## Caveats
Still a candidate. The period is capped by the prior, the host mass rests on an asteroseismic detection, and a shorter orbit with a third body is not excluded. High-resolution spectra can test for a hidden solar-type star.
