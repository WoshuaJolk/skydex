---
id: dso0109-steep-kuiper-belt-tno-2014
name: DSO0109
short_description: 'Small Kuiper belt object on a steep orbit: tilt 29°, about 34 to 53 au; very likely also seen in 2013'
claim: 'Candidate high-inclination Kuiper belt object DSO0109: a 43.9 au, e 0.22, i 28.8° (with the 2013 track), H_V about 8.3 (roughly 70-150 km), measured in 8 single archival exposures on 5 nights, 2014-03-01 to 2014-03-05 (3.9 days). No match to a designated object as of 2026-12-28. The unidentified MPC tracklet S001411 (2013, reported by others) is very likely the same object. Positions submitted to the MPC (2026-12-28T07:36:23.931_0000CSfy), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-22'
viewer: solar-orbit
coords:
  ra_deg: 160.150545
  dec_deg: 0.02311
  epoch_mjd: 56717.16928
identifiers:
- DSO0109 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 43.9 au, e 0.22, i 28.8° (with the 2013 track)
  dim: our four days of 2014 alone allow 32 to 47.5 au
- label: size
  value: roughly 70-150 km
  dim: H_V about 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.0, r 23.6
  dim: magnitudes in the archival images
- label: positions
  value: 8 single exposures on 5 nights, all sent to the MPC
  dim: 2014-03-01 to 2014-03-05 (3.9 days)
viewer_data:
  export_pill: DSO0109 · a 43.9 au, e 0.22, i 28.8° (with the 2013 track)
  el:
    a: 43.8322
    e: 0.21705
    i: 28.8054
    node: 327.7382
    peri: 182.129
    M0: 8.5896
    n: 0.00339637
    epoch: 2456717.669282222
  obs_jd:
  - 2456717.66928
  - 2456717.7645
  - 2456718.83915
  - 2456719.64213
  - 2456719.73336
  - 2456720.64512
  - 2456720.73586
  - 2456721.54925
reproduce:
  command: null
  files:
  - path: findings/code/dso0109-steep-kuiper-belt-tno-2014/candidate109_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: HiTS, DECam programme 2014A-0608 at CTIO (NOIRLab); the 2013 images are from programme 2013A-0455
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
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
  result: No match to a designated object. The unidentified MPC tracklet S001411 (W84, 2013-03-16), reported by others, is very likely the same object.
reported_to: MPC, submission 2026-12-28T07:36:23.931_0000CSfy by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 150 km across. Our file holds only four days of 2014, which leave the orbit open. An unidentified track that someone else reported in 2013 (S001411) very likely shows the same object. With it, the object moves between about 34 and 53 au from the Sun, tilted 29°, in about 291 years. Only about 6 percent of the known objects at similar average distances are tilted that much. We put the match at 98 to 99 percent.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in images of the HiTS supernova survey from March 2014, as a faint dot that moved steadily over five nights. Every position was measured on a single exposure against Gaia DR3 stars. Twelve more exposures in which it is too faint were left out. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Eight exposures on five nights fit one orbit; the typical miss is 0.10 arcsec. S001411 is a track of three positions from 2013-03-16. We measured the object again in the same three public images, and the places fit the common orbit within 0.05 arcsec: a 43.9 ± 0.1 au, e 0.22, i 28.8°. Orbit: a 43.9 au, e 0.22, i 28.8° (with the 2013 track). Brightness: g 24.0, r 23.6, which at this distance gives H_V about 8.3.

## Discussion
The match with S001411 is very likely, not proven; images from a third year would settle it. If it is right, the first sighting belongs to whoever reported S001411. The 2013 positions are not in our file. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:36:23.931_0000CSfy); no designation yet. The orbit drawn in the viewer assumes that the match with S001411 is right.

## Corrections
