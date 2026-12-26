---
id: c-2026-s1-euclid-july-2025-precovery
name: C/2026 S1 (Euclid), possible sighting in July 2025
short_description: Euclid's first comet may have been recorded 14 months before it was discovered
claim: An unlinked Pan-STARRS 2 tracklet (P22capW, five positions on 28th July 2025) fits the orbit of comet C/2026
  S1 (Euclid). It would start the record almost 14 months before the first observation in the JPL solution.
claim_type: precovery
status: candidate
kind: Long-period comet
uat: [Long period comets, Comets, Astrometry]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-25'
viewer: solar-orbit
coords: {ra_deg: 293.5522, dec_deg: 49.038922, epoch_mjd: 60884.3484}
identifiers: [C/2026 S1, P22capW]
summary_rows:
- {label: sighting, value: '28th July 2025, 08:21 to 12:33 UTC', dim: Pan-STARRS 2 (F52) · magnitude about 21.8}
- {label: JPL record starts, value: 16th September 2026}
- {label: joint fit, value: 0.09 arcsec rms on the five positions, dim: perihelion 8.74 au in September 2027}
- {label: distance, value: about 9.8 au from the Sun in July 2025}
viewer_data:
  el: {a: 3679.664319712758, e: 0.9976249585907623, i: 85.2208516459825, node: 304.1350511621126, peri: 102.3205413295768,
    M0: 359.998509188398, n: 4.415620810373022e-06, epoch: 2461322.5}
  obs_jd: [2460884.848404, 2460884.857252, 2460884.866123, 2460885.022439, 2460885.023071]
reproduce:
  command: null
  files:
  - {path: findings/code/c-2026-s1-euclid-july-2025-precovery/observations.txt, label: P22capW exactly as held in
      the MPC Isolated Tracklet File}
  data_inputs: JPL Small-Body Database orbit for C/2026 S1; MPC observations of C/2026 S1; MPC Isolated Tracklet
    File
credit: {observed_by: 'Pan-STARRS 2, Haleakala (station F52)', measured_by: Pan-STARRS team, found_by: 'The comet
    was discovered with the Euclid space telescope. Paul Friend, with analysis assistance from Claude (Anthropic),
    matched the earlier tracklet to it.'}
data: {survey: MPC Isolated Tracklet File; Pan-STARRS 2, release: ITF downloaded 26th December 2026; JPL orbit solution
    of 1st December 2026, usage_rules: Public astrometry. Credit Pan-STARRS and the Minor Planet Center.}
known_check:
  date: '2026-12-26'
  sources: [JPL Small-Body Database (26th December 2026), MPC Isolated Tracklet File (26th December 2026), 'Skydex repository,
      by tracklet name and comet designation (26th December 2026)']
  result: The tracklet is still unmatched in the MPC file, and Skydex has no entry for it.
reported_to: Minor Planet Center identifications form, 25th December 2026 16:14 UTC; receipt acknowledged, no reference
  number, no decision yet. The rules may reject a single extra night automatically.
---

## Plain-language summary

C/2026 S1 is the first comet found by the Euclid space telescope. It seems a telescope in Hawaii had already recorded it in July 2025, more than a year earlier, without anyone noticing what it was.

## Introduction

Early sightings of a long-period comet pin down its orbit and show how bright it was further from the Sun. I compared about 1,950 known comets with the Minor Planet Center's file of unmatched sightings.

## Methods

I predicted where each comet should have been and looked for tracklets with the right place and motion. As a control I shifted every tracklet by 1.5 degrees, in both directions. I then fitted the 2025 and 2026 positions together.

## Results

An orbit from the 2026 positions alone misses P22capW by 55 arcsec, against a predicted scatter of 64 arcsec. One orbit then fits both years, with an rms of 0.09 arcsec on the five 2025 positions and no worse fit to the 2026 ones. The search gave 39 comet matches closer than 3 arcsec, and none with the tracklets shifted.

## Discussion

This rests on one night, and I have not seen the Pan-STARRS images. Finding the comet in them, or on another night between July 2025 and September 2026, would confirm it.
