---
id: h455837-h503922-two-jupiter-trojans
name: Two Jupiter Trojan candidates, H455837 and H503922
short_description: Two small asteroids that appear to share Jupiter's path around the Sun
claim: 'Two sets of four unlinked Subaru tracklets, from 2016 and 2017, each fit a Jupiter Trojan orbit: a 5.17
  au, e 0.07, i 14.0 degrees, and a 5.29 au, e 0.01, i 29.4 degrees. Each covers four nights over 26 days.'
claim_type: link of existing observations
status: candidate
kind: Jupiter Trojan candidates
uat: [Jupiter trojans]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-25'
batch_count: 2
viewer: solar-orbit
images:
  cutouts:
  - {src: findings/assets/h455837-h503922-two-jupiter-trojans/h455837-2016-03-09.webp, label: H455837 · Subaru HSC
      · 9th Mar 2016}
  - {src: findings/assets/h455837-h503922-two-jupiter-trojans/h455837-2016-04-04.webp, label: H455837 · Subaru HSC
      · 4th Apr 2016}
  - {src: findings/assets/h455837-h503922-two-jupiter-trojans/h503922-2017-02-02.webp, label: H503922 · Subaru HSC
      · 2nd Feb 2017}
  - {src: findings/assets/h455837-h503922-two-jupiter-trojans/h503922-2017-02-23.webp, label: H503922 · Subaru HSC
      · 23rd Feb 2017}
  crosshair: false
  fov_arcsec: 8.6
  scale_label: about 9 arcsec across · dark on light · ring marks the recorded place
coords: {ra_deg: 225.411625, dec_deg: -1.226111, epoch_mjd: 57456.63261}
identifiers: [H455837, H455696, H501972, H501959, H503922, H273994, H503941, H272202]
summary_rows:
- {label: H455837, value: a 5.17 au · e 0.07 · i 14.0°, dim: 13 positions · 9th March to 4th April 2016 · H 16.3}
- {label: H503922, value: a 5.29 au · e 0.01 · i 29.4°, dim: 19 positions · 28th January to 23rd February 2017 · H 17.4}
viewer_data: {orbits_file: findings/code/h455837-h503922-two-jupiter-trojans/orbits.csv}
reproduce:
  command: python3 findings/code/h455837-h503922-two-jupiter-trojans/orbit_check.py findings/code/h455837-h503922-two-jupiter-trojans/observations.txt
    findings/code/h455837-h503922-two-jupiter-trojans/orbits.csv
  files:
  - {path: findings/code/h455837-h503922-two-jupiter-trojans/orbit_check.py, label: Independent two-body refit and
      leave-one-night-out test}
  - {path: findings/code/h455837-h503922-two-jupiter-trojans/observations.txt, label: MPC 80-column positions exactly
      as held in the Isolated Tracklet File}
  - {path: findings/code/h455837-h503922-two-jupiter-trojans/orbits.csv, label: Fitted orbits and tracklet names}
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
  result: No match for either object. SkyBoT listed no known object within 30 arcsec of any of the eight tracklets.
reported_to: Minor Planet Center identifications form, 25th December 2026 16:14 UTC; receipt acknowledged, no reference
  number, no decision yet
---

## Plain-language summary

Trojans are asteroids that share Jupiter's orbit, travelling well ahead of the planet or behind it. These two are only a few kilometres across, and nobody seems to have joined up their sightings before.

## Introduction

Faint Trojans turn up often in deep surveys, but many are left as single-night tracks. I searched the Minor Planet Center's file of unmatched sightings for tracks that share one orbit.

## Methods

The search gave 103 groups in the real data against two in total from four scrambled runs. I kept the two best that cover four nights, refitted them with the attached script, and looked at the public HSC-SSP exposures.

## Results

| | H455837 | H503922 |
|---|---|---|
| Radial rms | 0.12 arcsec | 0.13 arcsec |
| Miss when a night is predicted from the others | 0.05 to 0.14 arcsec | 0.07 to 0.17 arcsec |

Both show at the recorded places on all four nights. The faintest night, 21st February 2017, needed its two usable images combined.

## Discussion

Each arc is 26 days in one season. That fixes the present orbit well, but I haven't tested whether either stays locked to Jupiter over the long term. About 45 other groups look like Trojans, and were left out because their arcs are too short. A second season would confirm these two.

## Acknowledgements

Every tracklet used here was found and measured by volunteers of COIAS (Come On! Impacting ASteroids), who look for moving objects in Subaru images by eye and report them to the Minor Planet Center. This entry only links their work. Thank you to all of them.

## Corrections

2026-12-27 · Added credit to the COIAS volunteers, which was missing when this was first posted. No measurements or orbits changed.
