---
id: dso0237-neptune-crossing-tno-2012-2025
name: DSO0237
short_description: 'Object that crosses Neptune’s distance: 26 to 35 au, tilt 17°, 169 years per lap; also seen by Catalina'
claim: 'Candidate Neptune-crossing trans-Neptunian object DSO0237: a 30.56 au, e 0.147, i 16.93°, H_V about 7.1 (roughly 110-250 km), measured in 7 single archival exposures on 3 nights, 2012-02-16 to 2025-10-17 (13.7 years, three seasons). No match to a designated object as of 2026-12-28. The unidentified MPC tracklet C1M6NGP (Catalina Sky Survey, 2025-12-22) is the same object. The MPC marks the three CFHT positions of 2019 as near-duplicates of another report. Positions submitted to the MPC (2026-12-28T07:32:16.576_0000CSfu), not yet designated.'
claim_type: link
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 69.731423
  dec_deg: 17.381694
  epoch_mjd: 55973.15199
identifiers:
- DSO0237 (MPC trkSub)
- C1M6NGP (MPC isolated tracklet)
images:
  cutouts:
  - src: findings/assets/dso0237-neptune-crossing-tno-2012-2025/2012-02-16.webp
    label: Mayall VR · 2012-02-16 · 16 arcsec wide
  - src: findings/assets/dso0237-neptune-crossing-tno-2012-2025/2019-11-28.webp
    label: CFHT r · 2019-11-28 · 16 arcsec wide
  - src: findings/assets/dso0237-neptune-crossing-tno-2012-2025/2025-10-17.webp
    label: Bok, no filter · 2025-10-17 · 16 arcsec wide
summary_rows:
- label: orbit
  value: a 30.56 au, e 0.147, i 16.93°
  dim: 26.1 to 35.0 au from the Sun, 169 years per lap, now 28.2 au
- label: size
  value: roughly 110-250 km
  dim: H_V about 7.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 21.5
  dim: magnitudes in the archival images
- label: positions
  value: 7 single exposures on 3 nights, all sent to the MPC
  dim: 2012-02-16 to 2025-10-17 (13.7 years, three seasons)
viewer_data:
  export_pill: DSO0237 · a 30.56 au, e 0.147, i 16.93°
  el:
    a: 30.5783
    e: 0.14694
    i: 16.9343
    node: 87.9826
    peri: 82.508
    M0: 278.1391
    n: 0.00582886
    epoch: 2455973.6519928705
  obs_jd:
  - 2455973.65199
  - 2458816.0372
  - 2458816.03838
  - 2458816.03956
  - 2460965.97193
  - 2460965.97754
  - 2460965.98312
reproduce:
  command: null
  files:
  - path: findings/code/dso0237-neptune-crossing-tno-2012-2025/candidate237_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab archive; CADC archive; NASA PDS Small Bodies Node; Gaia DR3
credit:
  observed_by: 'Mayall 4 m, Mosaic-1 (programme 2012A-0419); CFHT MegaPrime (run 19BH22); Catalina Sky Survey Bok NEO Survey (Bok 2.3 m). Used for finding only: ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: Catalina Sky Survey (tracklet C1M6NGP, 2025-12-22); orbit and earlier images by F. Liao, with Claude (Anthropic)
data:
  survey: Mayall (695), CFHT (568), Bok (V00)
  release: NOIRLab archive; CADC archive; NASA PDS Small Bodies Node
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
  result: No match to a designated object. It is the same object as the unidentified MPC tracklet C1M6NGP (V00 and G96, 2025-12-22), reported by the Catalina Sky Survey. The MPC marks the three CFHT positions of 2019 as near-duplicates, which usually means that someone else has already reported the same images. That other report is not public.
reported_to: MPC, submission 2026-12-28T07:32:16.576_0000CSfu by F. Liao; not yet designated
---

## Plain-language summary
An object probably 110 to 250 km across whose orbit crosses Neptune’s distance from the Sun. It moves between 26.1 and 35.0 au, tilted 17°, in about 169 years. Of the 56 known objects with an average distance of 29 to 34 au and a closest point of 22 to 30 au, only two are as bright for their distance. It is 28.2 au away now and will be closest around 2050. The Catalina Sky Survey reported it first, on 2025-12-22, as the one-night track C1M6NGP. We found its orbit. The MPC also marks our three CFHT positions as near-duplicates of another report.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The starting point was C1M6NGP, a slow one-night track in the MPC’s file of unidentified observations. Images of the Zwicky Transient Facility (ZTF), added up along the possible orbits, showed the object in four seasons. The better orbit led to single images from three larger telescopes. ZTF was used only to find it: every position in the file was measured on a single exposure against Gaia DR3 stars. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Seven exposures from the Mayall telescope (2012), CFHT (2019) and the Bok telescope (2025) fit one orbit; the largest miss is 0.11 arcsec. That orbit, made without the track C1M6NGP, passes its positions within 0.7 arcsec. Orbit: a 30.56 au, e 0.147, i 16.93°. Brightness: r 21.5, which at this distance gives H_V about 7.1.

## Discussion
Credit for the first report belongs to the observers of C1M6NGP (codes V00 and G96). Their positions are not repeated in our file. The lap of 169 years is close to Neptune’s 165, but whether the two orbits are linked was not tested. The average distance is known to 0.016 au. The size is an estimate from brightness alone. The MPC marks the three CFHT positions of 2019 as near-duplicates, which usually means that someone else has already reported the same images. That other report is not public. F. Liao uploaded the positions to the MPC (2026-12-28T07:32:16.576_0000CSfu); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
