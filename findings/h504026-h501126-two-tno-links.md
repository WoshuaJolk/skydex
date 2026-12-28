---
id: h504026-h501126-two-tno-links
name: Two trans-Neptunian candidates, H504026 and H501126
short_description: Two small icy bodies beyond Neptune, pieced together from unmatched Subaru sightings
claim: Seven unlinked Subaru tracklets from 2019 fit one orbit with a 43.1 au and i 19.4 degrees, and five from
  2016-17 fit another with i 14.2 degrees and a poorly known size. They were 37.7 and 43.7 au from the Sun.
claim_type: link of existing observations
status: candidate
kind: Trans-Neptunian object candidates
uat: [Trans-Neptunian objects, Kuiper belt]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-25'
batch_count: 2
viewer: solar-orbit
images:
  cutouts:
  - {src: findings/assets/h504026-h501126-two-tno-links/h504026-2019-11-27.webp, label: H504026 · Subaru HSC · 27
      Nov 2019 · night stack}
  - {src: findings/assets/h504026-h501126-two-tno-links/h504026-2019-12-04.webp, label: H504026 · Subaru HSC · 4
      Dec 2019 · night stack}
  - {src: findings/assets/h504026-h501126-two-tno-links/h501126-2017-01-23.webp, label: H501126 · Subaru HSC · 23
      Jan 2017 · night stack}
  crosshair: false
  fov_arcsec: 10.2
  scale_label: 10 arcsec across · ring marks the recorded place
coords: {ra_deg: 37.288458, dec_deg: -4.054333, epoch_mjd: 58755.4541}
identifiers: [H504026, H504007, H504012, H504018, H504034, H504040, H504045, H501126, H501122, H501091, H501077,
  H501107]
summary_rows:
- {label: H504026, value: a 43.1 au · e 0.14 · i 19.4° · 37.7 au away, dim: 27 positions · 7 nights · 66 days in
    2019 · H about 10}
- {label: H501126, value: i 14.2° · 43.7 au away · a at least 48 au, dim: 48 positions · 5 nights · 36 days in 2016-17
    · H about 9.5}
viewer_data: {orbits_file: findings/code/h504026-h501126-two-tno-links/orbits.csv}
reproduce:
  command: python3 findings/code/h504026-h501126-two-tno-links/orbit_check.py findings/code/h504026-h501126-two-tno-links/observations.txt
    findings/code/h504026-h501126-two-tno-links/orbits.csv
  files:
  - {path: findings/code/h504026-h501126-two-tno-links/orbit_check.py, label: Independent two-body refit and leave-one-night-out
      test}
  - {path: findings/code/h504026-h501126-two-tno-links/observations.txt, label: MPC 80-column positions exactly
      as held in the Isolated Tracklet File}
  - {path: findings/code/h504026-h501126-two-tno-links/orbits.csv, label: Fitted orbits and tracklet names}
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
  result: No match for either object.
reported_to: Minor Planet Center identifications form, 25th December 2026 07:46 UTC; receipt acknowledged, no reference
  number, no decision yet
---

## Plain-language summary

These look like two small icy bodies beyond Neptune, roughly 30 to 75 km across. The Subaru Telescope recorded both several times, but nobody seems to have joined the sightings up.

## Introduction

The Minor Planet Center's Isolated Tracklet File holds short runs of sightings that have not been matched to an object. I searched the Subaru part for slow tracks that share one orbit.

## Methods

I linked tracklets and fitted orbits with Find_Orb, then refitted them with the attached script. Six control searches with whole nights shifted gave no links of this kind. I also looked at the public HSC-SSP exposures.

## Results

| | H504026 | H501126 |
|---|---|---|
| Nights | 7 (29th September to 4th December 2019) | 5 (25th December 2016 to 30th January 2017) |
| Radial rms | 0.17 arcsec | 0.21 arcsec |
| Miss when a night is predicted from the others | 0.05 to 0.19 arcsec, 1.1 for the first | 0.08 to 0.37 arcsec |

Both show in stacks on all three nights I checked, and one position of each is empty on other nights.

## Discussion

H501126 is the weaker orbit: its size runs from about 48 au to well beyond 70 au. It is also faint in the 30th January 2017 images. Sightings in another year would confirm both. A third link from the same search was left out because F. M. Giorgi had already published it as HSC1396.

## Acknowledgements

Every tracklet used here was found and measured by volunteers of COIAS (Come On! Impacting ASteroids), who look for moving objects in Subaru images by eye and report them to the Minor Planet Center. This entry only links their work. Thank you to all of them.

## Corrections

2026-12-27 · Added credit to the COIAS volunteers, which was missing when this was first posted. No measurements or orbits changed.
