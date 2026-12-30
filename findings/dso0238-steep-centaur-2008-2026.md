---
id: dso0238-steep-centaur-2008-2026
name: DSO0238
short_description: Centaur on a steep orbit from 18 to 38 au, tilt 31°, with images over 18 years
claim: 'Candidate high-inclination Centaur DSO0238: a 27.68 au, e 0.359, i 31.47°, H_V about 9.05 (roughly 40-110 km), measured in 17 single archival exposures on 5 nights, 2008-10-26 to 2026-12-07 (18.1 years, four seasons). No match to a designated object as of 2026-12-28. The unidentified MPC tracklets LA10352 (2025-12-21) and C1M26YP (2026-01-17), reported by others, are the same object. Positions submitted to the MPC (2026-12-28T07:43:02.465_0000CSg5), not yet designated.'
claim_type: link
status: candidate
kind: centaur
uat:
- Centaur group
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 14.09044
  dec_deg: 41.839892
  epoch_mjd: 54765.28222
identifiers:
- DSO0238 (MPC trkSub)
- LA10352 (MPC isolated tracklet)
- C1M26YP (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0238-steep-centaur-2008-2026/2009-09-21.webp
    label: CFHT i · 2009-09-21 · 16 arcsec wide
  - src: findings/assets/dso0238-steep-centaur-2008-2026/2025-01-23.webp
    label: Bok, no filter · 2025-01-23 · 28 arcsec wide
  - src: findings/assets/dso0238-steep-centaur-2008-2026/2026-12-07.webp
    label: Bok, no filter, star subtracted · 2026-12-07 · 28 arcsec wide
summary_rows:
- label: orbit
  value: a 27.68 au, e 0.359, i 31.47°
  dim: 17.7 to 37.6 au from the Sun, 146 years per lap, now 18.3 au
- label: size
  value: roughly 40-110 km
  dim: H_V about 9.05; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 21.5 (2026); g 23.5, i 22.7 (2009)
  dim: magnitudes in the archival images
- label: positions
  value: 17 single exposures on 5 nights, all sent to the MPC
  dim: 2008-10-26 to 2026-12-07 (18.1 years, four seasons)
viewer_data:
  export_pill: DSO0238 · a 27.68 au, e 0.359, i 31.47°
  el:
    a: 27.6767
    e: 0.35883
    i: 31.4723
    node: 300.2453
    peri: 189.616
    M0: 302.4682
    n: 0.00676911
    epoch: 2454765.78221625
  obs_jd:
  - 2454765.78222
  - 2454765.78803
  - 2454765.79379
  - 2455095.85745
  - 2455095.86323
  - 2455095.92345
  - 2455095.92922
  - 2455095.93499
  - 2455096.91534
  - 2455096.95983
  - 2460698.81354
  - 2460698.82674
  - 2460698.83235
  - 2461381.89123
  - 2461381.89681
  - 2461381.90239
  - 2461381.90813
reproduce:
  command: null
  files:
  - path: findings/code/dso0238-steep-centaur-2008-2026/candidate238_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; NASA PDS Small Bodies Node; Gaia DR3
credit:
  observed_by: 'CFHT MegaPrime (runs 08BP02, 09BP01); Catalina Sky Survey Bok NEO Survey (Bok 2.3 m). Used for finding only: ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: The observers of LA10352 (G37) and C1M26YP (V00, Catalina Sky Survey); independently, with the orbit and earlier images, F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Bok (V00)
  release: CADC archive; NASA PDS Small Bodies Node
  usage_rules: Public archival data
known_check:
  date: '2026-12-28'
  sources:
  - MPChecker (when the find was made)
  - MPC distant-object list
  - MPC published observations, including objects without an orbit (rechecked 2026-12-28)
  - MPC isolated tracklet file
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-28)
  result: No match to a designated object. It is the same object as the unidentified MPC tracklets LA10352 (G37, 2025-12-21) and C1M26YP (V00, 2026-01-17), reported by others.
reported_to: MPC, submission 2026-12-28T07:43:02.465_0000CSg5 by F. Liao; not yet designated
---

## Plain-language summary
A Centaur, an object that moves among the giant planets, probably 40 to 110 km across. It moves between 17.7 and 37.6 au from the Sun, tilted 31°, in about 146 years. Only five known Centaurs that stay beyond 17 au are tilted more than 30°. It is 18.3 au away now and will be closest in 2032. Two unidentified one-night tracks belong to it, LA10352 (2025-12-21) and C1M26YP (2026-01-17). Their observers reported it before us. We found its orbit and images back to 2008.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons. Centaurs are counted here as objects with an average distance below 29.5 au and a closest point beyond Jupiter.

## Introduction
Centaurs move between the giant planets on orbits that do not last. Well-measured ones show where they come from.

## Methods
The object was found in the public source lists of the Bok NEO Survey (Catalina Sky Survey) by looking for slow movers and comparing them with the MPC’s file of unidentified observations. Images of the Zwicky Transient Facility (ZTF), added up along the orbit, show it in every season from 2018 to 2025. The orbit then led to CFHT images of 2008 and 2009. ZTF was used only for finding: every position in the file was measured on a single exposure against Gaia DR3 stars. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Seventeen exposures on five nights fit one orbit; the largest miss is 0.07 arcsec for CFHT and 0.13 arcsec for Bok. LA10352 and C1M26YP fit the same orbit. Orbit: a 27.68 au, e 0.359, i 31.47°. Brightness: r 21.5 (2026); g 23.5, i 22.7 (2009), which at this distance gives H_V about 9.05.

## Discussion
Credit for the first reports belongs to the observers of LA10352 (code G37) and C1M26YP (code V00). Their positions are not in our file. The orbit is very well fixed: a is known to about 0.0003 au. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:43:02.465_0000CSg5); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
