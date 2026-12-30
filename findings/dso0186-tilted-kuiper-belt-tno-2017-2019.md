---
id: dso0186-tilted-kuiper-belt-tno-2017-2019
name: DSO0186
short_description: 'Small object near the 2:1 resonance with Neptune: 36 to 59 au, tilt 23°, 325 years per lap'
claim: 'Candidate high-inclination trans-Neptunian object DSO0186: a 47.25 au, e 0.246, i 22.72°, H_V about 8.4 (roughly 60-140 km), measured in 18 single archival exposures on 5 nights, 2017-08-16 to 2019-08-26 (2.0 years, two seasons). No match to a designated object as of 2026-12-28. Positions submitted to the MPC (2026-12-28T07:38:35.865_0000CSfz), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-23'
viewer: solar-orbit
coords:
  ra_deg: 328.198024
  dec_deg: -11.372349
  epoch_mjd: 57981.34176
identifiers:
- DSO0186 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0186-tilted-kuiper-belt-tno-2017-2019/2017-08-16.webp
    label: CFHT gri · 2017-08-16 · 11.3 arcsec wide
  - src: findings/assets/dso0186-tilted-kuiper-belt-tno-2017-2019/2017-08-27.webp
    label: CFHT gri · 2017-08-27 · 11.3 arcsec wide
summary_rows:
- label: orbit
  value: a 47.25 au, e 0.246, i 22.72°
  dim: 35.6 to 58.9 au from the Sun, 325 years per lap, now 36.6 au; barycentric orbit
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.3, i 23.1
  dim: magnitudes in the archival images
- label: positions
  value: 18 single exposures on 5 nights, all sent to the MPC
  dim: 2017-08-16 to 2019-08-26 (2.0 years, two seasons)
viewer_data:
  export_pill: DSO0186 · a 47.25 au, e 0.246, i 22.72°
  el:
    a: 47.245
    e: 0.24593
    i: 22.7149
    node: 149.651
    peri: 162.878
    M0: 7.9927
    n: 0.00303508
    epoch: 2457981.841756759
  obs_jd:
  - 2457981.84176
  - 2457992.76788
  - 2457992.80371
  - 2458706.7025
  - 2458718.80679
  - 2458721.59464
  - 2458721.59799
  - 2458721.77431
  - 2458721.77684
  - 2458721.77979
  - 2458721.78314
  - 2458721.78648
  - 2458721.78984
  - 2458721.79319
  - 2458721.79653
  - 2458721.79988
  - 2458721.80323
  - 2458721.80658
reproduce:
  command: null
  files:
  - path: findings/code/dso0186-tilted-kuiper-belt-tno-2017-2019/candidate186_combined_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; CADC archive; Gaia DR3
credit:
  observed_by: DECam programmes 2019A-0305 and 2019A-0308 at CTIO (NOIRLab); CFHT MegaPrime (run 17BC08)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84), CFHT (568)
  release: NOIRLab Astro Data Archive; CADC archive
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
  result: No match.
reported_to: MPC, submission 2026-12-28T07:38:35.865_0000CSfz by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 60 to 140 km across. One lap takes about 325 years, close to twice Neptune’s 165, so it may be locked in the 2:1 resonance. We have not tested that. It moves between 35.6 and 58.9 au from the Sun, tilted 23°. It was closest around 2010 and is 36.6 au away now.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in deep DECam images taken in August 2019 of the galaxy cluster Abell 2420, as a faint dot that moved steadily between exposures and nights. Its possible orbits then led to CFHT images of August 2017 that happen to cover it. Every position was measured on a single exposure against Gaia DR3 stars, and the same spots are empty at other times. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Eighteen exposures on five nights (15 from DECam, 3 from CFHT) fit one orbit with a typical miss of 0.07 arcsec. The average distance is 47.25 ± 0.02 au around the centre of mass of the Solar System. The usual heliocentric value for 2019 is 47.61 au. Orbit: a 47.25 au, e 0.246, i 22.72°. Brightness: g 24.3, i 23.1, which at this distance gives H_V about 8.4.

## Discussion
Images from a third season would show whether the lap matches the resonance. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2026-12-28T07:38:35.865_0000CSfz); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
