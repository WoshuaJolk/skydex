---
id: h504321-centaur-candidate
name: Centaur candidate H504321
short_description: A tiny icy body, 1 to 2 km across, crossing the paths of Saturn and Uranus
claim: Five unlinked Subaru tracklets on five nights in February and March 2017 fit one Centaur orbit with a about
  17.9 au, perihelion 8.1 au, e 0.55 and i 10.6 degrees. It was 8.3 au from the Sun at magnitude about 26.
claim_type: link of existing observations
status: candidate
kind: Centaur candidate
uat: [Centaurs]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-25'
viewer: solar-orbit
images:
  cutouts:
  - {src: findings/assets/h504321-centaur-candidate/2017-02-23.webp, label: Subaru HSC · 23rd Feb 2017 · night stack}
  - {src: findings/assets/h504321-centaur-candidate/2017-02-25.webp, label: Subaru HSC · 25th Feb 2017 · night stack}
  - {src: findings/assets/h504321-centaur-candidate/2017-03-04.webp, label: Subaru HSC · 4th Mar 2017 · night stack}
  crosshair: false
  fov_arcsec: 10.2
  scale_label: 10 arcsec across · ring marks the recorded place
coords: {ra_deg: 150.515333, dec_deg: 2.021972, epoch_mjd: 57805.33887}
identifiers: [H504321, H504313, H504318, H504316, H504308]
summary_rows:
- {label: distance, value: 8.3 au from the Sun when seen}
- {label: orbit, value: a 17.7 to 18.2 au · q 8.1 au · i 10.6°, dim: '68% range, assuming 0.10 arcsec shared error
    per night'}
- {label: arc, value: 20 positions · 5 nights · 13 days}
- {label: size, value: about 1 to 2 km, dim: 'H about 17, assumed albedo'}
viewer_data:
  el: {a: 17.93475364, e: 0.54805292, i: 10.62841396, node: 202.78593683, peri: 327.52247936, M0: 355.42441985,
    n: 0.012976601, epoch: 2457812.29758}
  obs_jd: [2457805.83887, 2457805.88619, 2457805.90807, 2457805.91191, 2457807.95915, 2457807.9728, 2457807.98645,
    2457809.86493, 2457809.91636, 2457809.9202, 2457809.93849, 2457816.9413, 2457816.94514, 2457816.94888, 2457816.9708,
    2457816.99253, 2457817.01049, 2457818.99634, 2457818.9995, 2457819.0271]
reproduce:
  command: python3 findings/code/h504321-centaur-candidate/orbit_check.py findings/code/h504321-centaur-candidate/observations.txt
    findings/code/h504321-centaur-candidate/orbits.csv
  files:
  - {path: findings/code/h504321-centaur-candidate/orbit_check.py, label: Independent two-body refit and leave-one-night-out
      test}
  - {path: findings/code/h504321-centaur-candidate/observations.txt, label: MPC 80-column positions exactly as held
      in the Isolated Tracklet File}
  - {path: findings/code/h504321-centaur-candidate/orbits.csv, label: Fitted orbits and tracklet names}
  data_inputs: https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz
credit: {observed_by: 'Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP) and the original observing teams at
    the Subaru Telescope, Maunakea', measured_by: 'COIAS volunteers (Come On! Impacting ASteroids, a citizen science project), who found and measured
    these tracklets in Subaru images and reported them to the Minor Planet Center (station T09)', found_by: 'Paul Friend, with analysis assistance from Claude (Anthropic), linked tracklets that
    others had measured and reported'}
data: {survey: MPC Isolated Tracklet File; Subaru Hyper Suprime-Cam, release: ITF downloaded 26th December 2026; HSC-SSP
    PDR3 single exposures, usage_rules: 'Based on data collected at the Subaru Telescope and retrieved from the
    HSC data archive system, operated by the Subaru Telescope and the Astronomy Data Center at NAOJ. Credit the
    HSC-SSP survey, the original observers and the Minor Planet Center.'}
known_check:
  date: '2026-12-26'
  sources: [MPC Distant.txt and other MPC orbit files (24th-25th December 2026), IMCCE SkyBoT (24th-25th December 2026),
    'MPC Isolated Tracklet File, all tracklets still present (26th December 2026)', 'Skydex repository, by tracklet
      name, position and orbit (26th December 2026)', 'F. M. Giorgi catalogue, Zenodo 25157200, Tables S1 and S5 (26
      December 2026)', Huang et al. DECam candidate list (24th-25th December 2026), OrbitSift GCT list (25th December
      2026)]
  result: No match.
reported_to: Minor Planet Center identifications form, 25th December 2026 11:09 UTC; receipt acknowledged, no reference
  number, no decision yet
---

## Plain-language summary

Centaurs are icy bodies that wander among the giant planets. This one is probably only 1 to 2 km across, and Subaru caught it on five nights near the closest point of its orbit to the Sun.

## Introduction

Centaurs this small are rarely seen, because they are bright enough only when close to the Sun. I searched the Minor Planet Center's file of unmatched sightings for tracks that share a Centaur orbit.

## Methods

The search recovered 56 of 60 known Centaurs planted in it. It gave 103 groups in the real data, most of them like Jupiter's Trojans, against two in total from four scrambled runs. I refitted this orbit with the attached script and looked at the public HSC-SSP exposures.

## Results

The refit to 20 positions has a radial rms of 0.25 arcsec, and each night is predicted from the other four to 0.20 arcsec or better. The object is there in all 20 exposures, at signal-to-noise 5 to 7 a night when stacked. The same places are empty on other nights.

## Discussion

The arc is only 13 days, so the orbit could shift when more data arrive. I found no further tracklets within 800 days. A sighting from another season is the test that matters.

## Acknowledgements

Every tracklet used here was found and measured by volunteers of COIAS (Come On! Impacting ASteroids), who look for moving objects in Subaru images by eye and report them to the Minor Planet Center. This entry only links their work. Thank you to all of them.

## Corrections

2026-12-27 · Added credit to the COIAS volunteers, which was missing when this was first posted. No measurements or orbits changed.
