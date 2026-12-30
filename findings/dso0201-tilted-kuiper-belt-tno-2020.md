---
id: dso0201-tilted-kuiper-belt-tno-2020
name: DSO0201
short_description: Small Kuiper belt object, 40 au from the Sun in 2020, tilt 19 to 24°; probably also seen in 2019
claim: 'Candidate Kuiper belt object DSO0201: 39 to 41 au from the Sun in 2020, i 19 to 24°, H_V 8.1 to 8.3 (roughly 70-160 km), measured in 5 single archival exposures on 3 nights, 2020-02-20 to 2020-03-04 (13 days). No match to a designated object as of 2026-12-28. The unidentified MPC tracklet H477133 (2019, reported by others) is probably the same object. Positions submitted to the MPC (2026-12-28T07:34:28.548_0000CSfv), not yet designated.'
claim_type: new discovery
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
  ra_deg: 191.313355
  dec_deg: 0.613397
  epoch_mjd: 58899.38926
identifiers:
- DSO0201 (MPC trkSub)
summary_rows:
- label: orbit
  value: 39 to 41 au from the Sun in 2020, i 19 to 24°
  dim: 'from our 13 days alone; with the probable 2019 track: a 42.9 au, e 0.07, i 21.05°'
- label: size
  value: roughly 70-160 km
  dim: H_V 8.1 to 8.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.9
  dim: magnitudes in the archival images
- label: positions
  value: 5 single exposures on 3 nights, all sent to the MPC
  dim: 2020-02-20 to 2020-03-04 (13 days)
viewer_data:
  export_pill: DSO0201 · 39 to 41 au from the Sun in 2020, i 19 to 24°
  el:
    a: 42.9187
    e: 0.07176
    i: 21.0432
    node: 22.2423
    peri: 191.063
    M0: 338.3594
    n: 0.00350537
    epoch: 2458899.8892590743
  obs_jd:
  - 2458899.88926
  - 2458906.70084
  - 2458906.80046
  - 2458906.85027
  - 2458912.80416
reproduce:
  command: null
  files:
  - path: findings/code/dso0201-tilted-kuiper-belt-tno-2020/ngc4636_c201_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2020A-0353 at CTIO (NOIRLab)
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
  result: No match to a designated object. The unidentified MPC tracklet H477133 (T09, 2019-05-08), reported by others, is probably the same object.
reported_to: MPC, submission 2026-12-28T07:34:28.548_0000CSfv by F. Liao; not yet designated
---

## Plain-language summary
A small Kuiper belt object, probably 70 to 160 km across. Our images cover only 13 days of 2020. They show that it was 39 to 41 au from the Sun, on an orbit tilted 19 to 24°, and leave the rest open. An unidentified track that someone else reported in 2019 (H477133) probably shows the same object. If so, it moves between about 40 and 46 au from the Sun, tilted 21°, in about 281 years. There is roughly a 1 in 24 chance that this match is an accident.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in deep DECam images taken in 2020 around the galaxy NGC 4636, as a faint dot that moved steadily between exposures and nights. Every position was measured on a single exposure against Gaia DR3 stars. Two more exposures that show it were left out, one because of a fixed source underneath and one because it is too faint. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Five exposures on three nights fit one orbit; the typical miss is 0.02 arcsec. The three positions of H477133 (Subaru, 2019-05-08) fit the same orbit: a 42.92 ± 0.07 au, e 0.07 ± 0.03, i 21.05°. Orbit: 39 to 41 au from the Sun in 2020, i 19 to 24°. Brightness: r 23.9, which at this distance gives H_V 8.1 to 8.3.

## Discussion
The match with H477133 is probable, not proven. In 24 trials with our positions moved to other places in the sky, one trial matched some other track equally well. If the match is right, the first sighting belongs to whoever reported H477133. Those positions are not in our file. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:34:28.548_0000CSfv); no designation yet. The orbit drawn in the viewer assumes that the match with H477133 is right.

## Corrections
