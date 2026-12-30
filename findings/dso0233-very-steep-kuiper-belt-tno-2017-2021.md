---
id: dso0233-very-steep-kuiper-belt-tno-2017-2021
name: DSO0233
short_description: "Kuiper belt object with one of the steepest known orbits: tilt 49°, 35 to 47 au"
claim: 'Candidate very high-inclination Kuiper belt object DSO0233: a 40.94 au, e 0.138, i 48.56°, H_V about 6.9 (roughly 120-280 km), measured in 11 single archival exposures on 8 nights, 2017-04-05 to 2021-04-19 (4.0 years, three seasons). No match to a known or posted object as of 2026-12-26. 7 CFHT and Mayall positions submitted to the MPC (2026-12-28T06:48:50.382_0000CSfG), not yet designated; the 4 Bok positions are not lodged there.'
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
  ra_deg: 147.760512
  dec_deg: 58.886965
  epoch_mjd: 57848.26019
identifiers:
- DSO0233 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0233-very-steep-kuiper-belt-tno-2017-2021/2017-04-21.webp
    label: Bok r · 2017-04-21 · 16 arcsec wide
  - src: findings/assets/dso0233-very-steep-kuiper-belt-tno-2017-2021/2021-02-12.webp
    label: CFHT r · 2021-02-12 · 16 arcsec wide
  - src: findings/assets/dso0233-very-steep-kuiper-belt-tno-2017-2021/2021-04-03.webp
    label: CFHT r · 2021-04-03 · 16 arcsec wide
summary_rows:
- label: orbit
  value: a 40.94 au, e 0.138, i 48.56°
  dim: 35.3 to 46.6 au from the Sun, 262 years per lap, now 35.4 au
- label: size
  value: roughly 120-280 km
  dim: H_V about 6.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 22.3
  dim: magnitudes in the archival images
- label: positions
  value: 11 single exposures on 8 nights, 7 of them lodged with the MPC
  dim: 2017-04-05 to 2021-04-19 (4.0 years, three seasons)
viewer_data:
  export_pill: DSO0233 · a 40.94 au, e 0.138, i 48.56°
  el:
    a: 40.9368
    e: 0.13788
    i: 48.5552
    node: 1.3341
    peri: 148.903
    M0: 335.3978
    n: 0.00376299
    epoch: 2457848.7601884725
  obs_jd:
  - 2457848.76019
  - 2457864.74874
  - 2457864.75146
  - 2458136.90164
  - 2458194.87701
  - 2459257.90557
  - 2459307.76925
  - 2459309.75675
  - 2459309.75762
  - 2459309.75935
  - 2459323.82769
reproduce:
  command: null
  files:
  - path: findings/code/dso0233-very-steep-kuiper-belt-tno-2017-2021/candidate233_v2_submit.psv
    label: ADES PSV exactly as lodged with the MPC (7 positions)
  - path: findings/code/dso0233-very-steep-kuiper-belt-tno-2017-2021/candidate233_submit.psv
    label: All 11 positions, with the 4 Bok positions that are not lodged with the MPC
  repo: null
  data_inputs: Legacy Surveys DR9; CADC archive; Gaia DR3
credit:
  observed_by: 'Beijing-Arizona Sky Survey (Bok 2.3 m); Mayall z-band Legacy Survey (Mayall 4 m); CFHT MegaPrime (run 20BP99). Used for finding only: TESS (NASA), ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: Bok (V00), Mayall (695), CFHT (568)
  release: Legacy Surveys DR9; CADC archive
  usage_rules: Public archival data
known_check:
  date: '2026-12-26'
  sources:
  - MPChecker (when the find was made)
  - MPC distant-object list of 2026-12-26 (10,387 orbits), each orbit compared at its own date
  - MPC observations of single-opposition objects (joint orbit fits)
  - MPC isolated tracklet file
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2026-12-26)
  result: No match.
reported_to: MPC, submission 2026-12-28T06:48:50.382_0000CSfG by F. Liao (7 of the 11 positions); not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 120 to 280 km across, on an orbit tilted 49°. Only five other known objects with an average distance of 36 to 50 au that never come inside 30 au are tilted more than 48°. It moves between 35.3 and 46.6 au from the Sun in about 262 years. It is 35.4 au away now and will be closest around 2035.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au. Counts of known objects are from the MPC distant-object list of 2026-12-26, using only objects seen in at least two seasons.

## Introduction
Neptune's gravity can tilt orbits, but models struggle to tilt many Kuiper belt orbits this far. Each well-measured case helps to say how common they are.

## Methods
The object was first picked up in TESS full-frame images by adding them up along many trial motions, and then seen in public images of the Zwicky Transient Facility (ZTF) added up the same way. The orbit from those stacks said where to look in older single images from larger telescopes. TESS and ZTF were used only to find it: the positions in the file all come from single exposures. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Eleven exposures from the Bok, Mayall and CFHT telescopes fit one orbit (largest miss 0.12 arcsec). The six CFHT positions of 2021 lie 0.2 arcsec from the place predicted from the earlier data. Orbit: a 40.94 au, e 0.138, i 48.56°. Brightness: r 22.3, which at this distance gives H_V about 6.9.

## Discussion
The orbit is well fixed: a is known to a few thousandths of an au. No simulation of its past motion was run. The size is an estimate from brightness alone. F. Liao submitted the 7 CFHT and Mayall positions to the MPC (2026-12-28T06:48:50.382_0000CSfG); no designation yet. The 4 Bok positions of 2017 and 2018 are not lodged with the MPC, because its list of observatory codes starts the Bok code (V00) on 2019-08-12. They are given here as supporting measurements, and without them the orbit is the same within its errors (a 40.945 ± 0.010 au). The orbit drawn in the viewer is a simplified fit to all 11 positions, for display.

## Corrections
- 2026-12-28: The MPC refused the first upload (2026-12-26T11:43:13.694_0000CSDt) because it held 4 Bok positions from before 2019-08-12, when the Bok code V00 starts. The other 7 positions were submitted again without them (2026-12-28T06:48:50.382_0000CSfG). This entry now gives the new ID and says which positions are lodged. No measurement or orbit changed.
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged. The earlier summary counted five other known objects tilted by more than 48 degrees without saying that this covers only objects that never come inside 30 au.
