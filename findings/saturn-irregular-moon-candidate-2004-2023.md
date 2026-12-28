---
id: saturn-irregular-moon-candidate-2004-2023
name: Candidate irregular moon of Saturn (S8632a)
short_description: A faint possible moon of Saturn, traced backwards round the planet from 2004 to 2023
claim: Five unlinked Subaru tracklets from 2004 to 2007 fit one retrograde Saturn-centred orbit, a link first reported by
  James Mifflin on 6th December 2026. This entry found the same link separately and adds a source in CFHT images on four
  nights in 2023, about 1 arcsec from the place predicted by the 2004-07 Subaru images once remeasured against Gaia DR3.
claim_type: confirmation
status: candidate
kind: Irregular satellite candidate of Saturn
uat: [Saturnian satellites, Irregular satellites, Astrometry]
moving: true
discoverer: James Mifflin (@JM12344321), who linked it first; found separately and followed to 2023 by Paul Friend (@paulamihc)
discovered_date: '2026-12-06'
viewer: data-plot
images:
  cutouts:
  - {src: findings/assets/saturn-irregular-moon-candidate-2004-2023/moon-2004-12-12.webp, label: Subaru · 12th Dec
      2004 · 2 exposures}
  - {src: findings/assets/saturn-irregular-moon-candidate-2004-2023/moon-2005-01-05.webp, label: Subaru · 5th Jan
      2005 · 6 exposures}
  - {src: findings/assets/saturn-irregular-moon-candidate-2004-2023/moon-2023-08-21.webp, label: CFHT · 21st Aug 2023
      · 44 exposures}
  - {src: findings/assets/saturn-irregular-moon-candidate-2004-2023/moon-2023-09-18.webp, label: CFHT · 18th Sep 2023
      · 43 exposures}
  crosshair: false
  fov_arcsec: 18
  scale_label: 18 arcsec across · N up, E left · ring marks the fitted orbit
coords: {ra_deg: 118.932425, dec_deg: 20.820236, epoch_mjd: 53351.46294}
identifiers: [S8632a, S5212b, S63277, T12873c, w525891]
summary_rows:
- {label: orbit, value: a 17.4 million km · e 0.13 · i 151°, dim: 'Saturn-centred, retrograde, period about 2.3
    years'}
- {label: arc, value: 12th December 2004 to 18th September 2023, dim: 18 published and 6 new positions}
- {label: fit, value: 0.39 arcsec rms, dim: chi-squared 16.8 for 42 degrees of freedom}
- {label: size, value: about 3 km, dim: 'assumes 6% albedo, R about 25.2'}
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: Subaru 2004-07 (MPC positions)
      color: '#1d4ed8'
      points:
      - [0.28, -0.1]
      - [0.19, -0.19]
      - [-0.12, 0.1]
      - [-0.02, -0.07]
      - [0.08, -0.22]
      - [0.28, -0.37]
      - [-0.1, -0.09]
      - [-0.16, -0.26]
      - [0.03, -0.4]
      - [-0.43, -0.17]
      - [-0.42, 0.62]
      - [-0.36, 0.63]
      - [-0.54, 0.56]
      - [0.48, -0.1]
      - [0.23, -0.12]
      - [-0.47, -0.01]
      - [-0.37, 0.14]
      - [-0.22, -0.04]
    - label: CFHT 2023 (this work)
      color: '#d97706'
      points:
      - [0.03, -0.25]
      - [-0.09, -0.06]
      - [-0.1, -0.06]
      - [0.08, -0.11]
      - [0.27, 0.04]
      - [0.22, 0.04]
reproduce:
  command: python3 findings/code/saturn-irregular-moon-candidate-2004-2023/moon_fit.py findings/code/saturn-irregular-moon-candidate-2004-2023/positions.csv
  files:
  - {path: findings/code/saturn-irregular-moon-candidate-2004-2023/moon_fit.py, label: 'Saturn-centred fit with
      solar and Jovian forces, and the 2023 forecast test'}
  - {path: findings/code/saturn-irregular-moon-candidate-2004-2023/positions.csv, label: '24 positions used, with
      adopted errors'}
  - {path: findings/code/saturn-irregular-moon-candidate-2004-2023/itf_observations.txt, label: The five tracklets
      as held in the MPC Isolated Tracklet File}
  data_inputs: MPC Isolated Tracklet File; CFHT MegaCam and Subaru Suprime-Cam images from the Canadian Astronomy
    Data Centre
credit: {observed_by: 'Original Subaru Suprime-Cam observers (station 568); CFHT MegaCam programmes 23BP34 (CLASSY,
    PI W. Fraser) and 23BT05 (PI E. Ashton) in 2023; Saturn moon programmes in 2019-20 including PIs E. Ashton,
    J.-M. Petit and M. Alexandersen', measured_by: Original MPC contributors for the 2004-07 positions; the 2023
    positions were measured for this entry, found_by: 'James Mifflin, who reported the five-tracklet
    link and orbit on the Minor Planet Mailing List on 6th December 2026 (message 42410). Paul Friend, with analysis
    assistance from Claude (Anthropic), found the same link separately on 25th December and added the 2007, 2019-20 and
    2023 sightings from archive images'}
data: {survey: MPC Isolated Tracklet File; Subaru Suprime-Cam; CFHT MegaCam, release: ITF downloaded 26th December
    2026; public images from CADC, usage_rules: 'Public archive data. Credit the original observers, the Subaru
    Telescope, CFHT and the Canadian Astronomy Data Centre.'}
known_check:
  date: '2026-12-27'
  sources: ['MPC natural satellite ephemerides, 268 moons (25th December 2026)', 'MPC Isolated Tracklet File, all
      five tracklets still present (26th December 2026)', 'Skydex repository, by tracklet name, position and orbit
      (26th December 2026)', 'Minor Planet Mailing List archive, by tracklet name (27th December 2026)']
  result: 'Already reported. James Mifflin posted the same five tracklets and nearly the same orbit on the Minor Planet
    Mailing List on 6th December 2026, https://groups.io/g/mpml/message/42410. The first version of this entry missed it
    because that list was not checked. No match among 268 listed moons; the nearest was 689 arcsec away in 2023.'
reported_to: Minor Planet Center identifications form, 25th December 2026 14:42 UTC; receipt acknowledged, no reference
  number, no decision yet. Only the five tracklets were sent, not the CFHT positions.
---

## Plain-language summary

Saturn has hundreds of small outer moons, many circling it backwards. This looks like another: a dot about 3 km across that turns up where one orbit says it should in pictures taken almost 19 years apart. James Mifflin was the first to report it.

## Introduction

The Minor Planet Center's Isolated Tracklet File holds short runs of sightings that nobody has matched to an object. I looked for tracks near Saturn that belong to one moon. James Mifflin had already done this and [reported the same link](https://groups.io/g/mpml/message/42410) on the Minor Planet Mailing List on 6th December 2026, 19 days before I found it. I didn't know about that report when I posted this entry. Thank you to K Ly for pointing it out.

## Methods

I linked tracklets with orbits centred on Saturn, including the pull of the Sun and Jupiter. Within single seasons the search gave 10 groups in the real data, against two and one in two scrambled runs. I joined seasons by predicting each from the others, then stacked CFHT exposures along the predicted path and measured any source near the predicted place.

## Results

The five tracklets cover eight nights from December 2004 to March 2007. In CFHT stacks from 15th and 21st August and 15th and 18th September 2023, a source appears at signal-to-noise 7 to 11, moving as predicted. The fit to all 24 positions has an rms of 0.39 arcsec.

| Test | Result |
|---|---|
| 2023 place predicted from the published 2004-07 positions | 6.2 arcsec off, against an expected scatter of 3.2 |
| 2023 place predicted from 2004-07 images remeasured against Gaia DR3 | 1.1 arcsec off, against an expected scatter of 0.7 |
| Subaru stacks from 18th and 20th February 2007, in no published tracklet | seen within 0.4 arcsec of the predicted place at the expected brightness, signal-to-noise about 4.5 and 5 |
| 197 CFHT exposures from 2019-20, not used in the fit | signal-to-noise 8.9, 0.8 arcsec from the fitted orbit |

## Discussion

Correction, 27th December 2026: credit for the link belongs to James Mifflin. Mifflin's post uses the same 18 positions and gives a 17.24 million km, e 0.152 and i 151.7 degrees. It also predicted where the moon should be on 16th August 2020 and 15th August 2023, and suggested checking CFHT images from those dates, though Mifflin hadn't looked at them. The CFHT source reported here for 15th August 2023 is 6.5 arcsec from that prediction, against a quoted 1-sigma error of about 2.6. This is close to the 6.2 arcsec miss I got from the same published positions. What this entry adds is the CFHT sightings in 2023 and 2019-20, the February 2007 Subaru sightings and the Gaia DR3 remeasurement.

Correction, 26th December 2026: this entry first gave the expected 2023 scatter as 2.4 arcsec. That came from only 12 random draws; 1,200 draws give 3.2. I also remeasured 16 Subaru exposures against Gaia DR3. The published 2006 and 2007 positions were off by 0.5 to 0.8 arcsec, which explains most of the 2023 miss. The January 2007 tracklet couldn't be remeasured because its images aren't in the archive, but its published positions fit. Including five fainter single-exposure detections from February and March 2007 would raise the miss to 1.6 arcsec. The CFHT images come from teams that search for Saturn's moons, so they may already know this object without having announced it. Independent measurements of the 2019-20 and 2023 exposures would settle whether the link is right.
