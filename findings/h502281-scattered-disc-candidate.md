---
id: h502281-scattered-disc-candidate
name: Scattered-disc candidate H502281
short_description: A distant icy body, 58 times as far from the Sun as Earth, on a long stretched orbit
claim: Seven unlinked Subaru tracklets on six nights from November 2016 to March 2017 fit one orbit with a about
  69 au (64 to 74), e about 0.47 and i 17.6 degrees. The object was 58 au from the Sun.
claim_type: link of existing observations
status: candidate
kind: Scattered-disc object candidate
uat: [Trans-Neptunian objects, Scattered disk objects]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-25'
viewer: solar-orbit
images:
  cutouts:
  - {src: findings/assets/h502281-scattered-disc-candidate/2017-01-02.webp, label: Subaru HSC · 2nd Jan 2017 · night
      stack}
  - {src: findings/assets/h502281-scattered-disc-candidate/2017-01-23.webp, label: Subaru HSC · 23rd Jan 2017 · night
      stack}
  - {src: findings/assets/h502281-scattered-disc-candidate/2017-03-04.webp, label: Subaru HSC · 4th Mar 2017 · night
      stack}
  crosshair: false
  fov_arcsec: 10.2
  scale_label: 10 arcsec across · ring marks the recorded place
coords: {ra_deg: 150.289958, dec_deg: 2.290833, epoch_mjd: 57720.59911}
identifiers: [H502281, H502535, H502245, H502232, H502277, H502522, H502544]
summary_rows:
- {label: distance, value: 58.0 au from the Sun in January 2017}
- {label: orbit, value: a 64 to 74 au · e 0.40 to 0.52 · i 17.6°, dim: '68% ranges, assuming 0.10 arcsec shared
    error per night'}
- {label: arc, value: 47 positions · 6 nights · 96 days}
- {label: size, value: roughly 75 to 125 km, dim: 'H about 8.4, assumed albedo'}
viewer_data:
  el: {a: 69.37364498, e: 0.4708866, i: 17.57290367, node: 299.77005552, peri: 310.5908186, M0: 315.64486507, n: 0.0017057379,
    epoch: 2457771.19513}
  obs_jd: [2457721.09911, 2457721.10294, 2457721.10679, 2457755.934, 2457755.93785, 2457755.94183, 2457755.95331,
    2457755.95714, 2457755.96097, 2457756.0008, 2457756.01228, 2457756.01611, 2457756.01993, 2457756.03399, 2457756.05486,
    2457756.10039, 2457774.92049, 2457774.94467, 2457774.96362, 2457774.98947, 2457774.99713, 2457775.01563, 2457775.01947,
    2457775.0233, 2457775.04547, 2457775.08134, 2457775.10826, 2457776.89955, 2457776.91887, 2457776.9431, 2457776.95653,
    2457776.99071, 2457777.00215, 2457777.006, 2457777.0319, 2457777.04331, 2457777.04715, 2457777.06544, 2457777.06929,
    2457777.09947, 2457786.92933, 2457786.95873, 2457786.97353, 2457816.94514, 2457816.94888, 2457816.9708, 2457816.99253]
reproduce:
  command: python3 findings/code/h502281-scattered-disc-candidate/orbit_check.py findings/code/h502281-scattered-disc-candidate/observations.txt
    findings/code/h502281-scattered-disc-candidate/orbits.csv
  files:
  - {path: findings/code/h502281-scattered-disc-candidate/orbit_check.py, label: Independent two-body refit and
      leave-one-night-out test}
  - {path: findings/code/h502281-scattered-disc-candidate/observations.txt, label: MPC 80-column positions exactly
      as held in the Isolated Tracklet File}
  - {path: findings/code/h502281-scattered-disc-candidate/orbits.csv, label: Fitted orbits and tracklet names}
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
  result: No match. 2017 DE157 has a similar orbit but was 0.4 degrees away and 37 au from the Sun, not 58 au.
reported_to: Minor Planet Center identifications form, 25th December 2026 07:46 UTC; receipt acknowledged, no reference
  number, no decision yet. H502544 (28th November 2016) was found afterwards and was not part of what was sent.
---

## Plain-language summary

This looks like an icy body about 100 km across, far beyond Neptune. Its orbit is long and stretched, so it spends most of its time further out than where Subaru caught it.

## Introduction

Bodies on stretched orbits like this were probably thrown outwards by Neptune long ago. I searched the Minor Planet Center's file of unmatched sightings for slow tracks that share one orbit.

## Methods

I linked Subaru tracklets and fitted orbits with Find_Orb, then refitted them with the attached script. Six control searches with whole nights shifted gave no links of this kind. I also looked at the public HSC-SSP exposures.

## Results

The refit to 47 positions has a radial rms of 0.21 arcsec. When each night is predicted from the other five, the miss is 0.06 to 0.12 arcsec for the middle nights and 0.8 to 0.9 arcsec for the first and last. The object shows in stacks on all three nights I checked, and its 23rd January 2017 position is empty on other nights.

## Discussion

The arc is only 96 days, so the distance is well known but the size and shape of the orbit are not. The 2nd January 2017 image is faint. A sighting in another year would confirm the link and fix the orbit.

## Acknowledgements

Every tracklet used here was found and measured by volunteers of COIAS (Come On! Impacting ASteroids), who look for moving objects in Subaru images by eye and report them to the Minor Planet Center. This entry only links their work. Thank you to all of them.

## Corrections

2026-12-27 · Added credit to the COIAS volunteers, which was missing when this was first posted. No measurements or orbits changed.
