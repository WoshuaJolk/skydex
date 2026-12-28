---
id: dso0229-tilted-scattered-tno-2009-2018
name: DSO0229
short_description: Red, distant world on a steep 868-year orbit (tilt 43°) that never comes closer to the Sun than 39 au
claim: 'Candidate high-inclination scattered or detached object DSO0229: a 91.00 au, e 0.566, i 43.05°, H_V about 6.5 (roughly 150-330 km), measured in 21 single archival exposures on 14 nights, 2009-05-21 to 2018-03-15 (8.8 years, four seasons). No match to a known or posted object as of 2026-12-26. 19 CFHT and Mayall positions submitted to the MPC (2026-12-28T06:48:09.990_0000CSfF), not yet designated; the 2 Bok positions are not lodged there.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 154.423572
  dec_deg: 33.867574
  epoch_mjd: 54972.2939
identifiers:
- DSO0229 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0229-tilted-scattered-tno-2009-2018/2009-05-23.webp
    label: CFHT r · 2009-05-23 · 16 arcsec wide
  - src: findings/assets/dso0229-tilted-scattered-tno-2009-2018/2017-04-03.webp
    label: CFHT r · 2017-04-03 · 16 arcsec wide
  - src: findings/assets/dso0229-tilted-scattered-tno-2009-2018/2018-02-13.webp
    label: CFHT r · 2018-02-13 · 16 arcsec wide
summary_rows:
- label: orbit
  value: a 91.00 au, e 0.566, i 43.05°
  dim: 39.5 to 142.5 au from the Sun, 868 years per lap, now 42.3 au and receding
- label: size
  value: roughly 150-330 km
  dim: H_V about 6.5; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.3, r 22.2, z 21.5
  dim: magnitudes in the archival images
- label: positions
  value: 21 single exposures on 14 nights, 19 of them lodged with the MPC
  dim: 2009-05-21 to 2018-03-15 (8.8 years, four seasons)
viewer_data:
  export_pill: DSO0229 · a 91.00 au, e 0.566, i 43.05°
  el:
    a: 91.006
    e: 0.56632
    i: 43.0496
    node: 120.0497
    peri: 27.425
    M0: 1.2226
    n: 0.00113527
    epoch: 2454972.7939037504
  obs_jd:
  - 2454972.7939
  - 2454972.80372
  - 2454972.80771
  - 2454974.76958
  - 2454974.78465
  - 2454974.78972
  - 2454974.79366
  - 2454974.79794
  - 2457427.88803
  - 2457430.87371
  - 2457430.92198
  - 2457433.8974
  - 2457456.86363
  - 2457801.91401
  - 2457811.8936
  - 2457816.89033
  - 2457830.86907
  - 2457846.76245
  - 2458160.983
  - 2458162.93625
  - 2458193.06333
reproduce:
  command: null
  files:
  - path: findings/code/dso0229-tilted-scattered-tno-2009-2018/candidate229_v2_submit.psv
    label: ADES PSV exactly as lodged with the MPC (19 positions)
  - path: findings/code/dso0229-tilted-scattered-tno-2009-2018/candidate229_submit.psv
    label: All 21 positions, with the 2 Bok positions that are not lodged with the MPC
  repo: null
  data_inputs: CADC archive; Legacy Surveys DR9; Gaia DR3
credit:
  observed_by: 'CFHT MegaPrime (runs 09AC08, 17AP30); Mayall z-band Legacy Survey (Mayall 4 m); Beijing-Arizona Sky Survey (Bok 2.3 m). Used for finding only: TESS (NASA), ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Mayall (695), Bok (V00)
  release: CADC archive; Legacy Surveys DR9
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
reported_to: MPC, submission 2026-12-28T06:48:09.990_0000CSfF by F. Liao (19 of the 21 positions); not yet designated
---

## Plain-language summary
This is a reddish icy body, probably 150 to 330 km across, on a long and steeply tilted path beyond Neptune. It swings from 39.5 au out to about 142 au and back once every 868 years, on an orbit tipped 43 degrees from the plane of the planets. Neptune, for comparison, is 30 au out (1 au is the distance from the Earth to the Sun).

We are seeing it near the best moment: it made its closest approach to the Sun around 2006 and is now 42 au away, moving outward. For most of its lap it would be far too faint for this kind of search.

What stands out is the mix of a big orbit, a steep tilt and a closest point well outside Neptune's reach. In the MPC list of distant objects (2026-12-26), counting only those seen in at least two seasons, only eight objects have a similar combination (average distance 80 to 150 au, tilt above 40 degrees, never closer than 35 au). Close passes by Neptune alone do not easily produce such orbits, which is why astronomers collect them.

## Introduction
Bodies whose closest point lies well beyond Neptune (30 au) feel the planet only weakly today, so their stretched, tilted orbits are clues to what happened in the early Solar System.

## Methods
The object was first picked up in TESS full-frame images by adding them up along many trial motions, and then seen in public images of the Zwicky Transient Facility (ZTF) added up the same way. The orbit from those stacks said where to look in older single images from larger telescopes. TESS and ZTF were used only to find it: the positions in the file all come from single exposures. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Twenty-one exposures from three telescopes fit one orbit (largest miss 0.14 arcsec). The 2009 images, seven years before the others, show it 0.9 arcsec from the predicted place. It is clearly red (g minus r is 1.08). Orbit: a 91.00 au, e 0.566, i 43.05°. Brightness: g 23.3, r 22.2, z 21.5, which at this distance gives H_V about 6.5.

## Discussion
The orbit is well fixed: a is known to about 0.01 au. Whether Neptune can still change this orbit slowly needs a long simulation, which was not run here. The size is an estimate from brightness alone. F. Liao submitted the 19 CFHT and Mayall positions to the MPC (2026-12-28T06:48:09.990_0000CSfF); no designation yet. The 2 Bok positions of 2016 are not lodged with the MPC, because its list of observatory codes starts the Bok code (V00) on 2019-08-12. They are given here as supporting measurements, and without them the orbit is the same within its errors (a 91.00 ± 0.01 au). The orbit drawn in the viewer is a simplified fit to all 21 positions, for display.

## Corrections
- 2026-12-28: The MPC refused the first upload (2026-12-26T11:41:01.758_0000CSDs) because it held 2 Bok positions from before 2019-08-12, when the Bok code V00 starts. The other 19 positions were submitted again without them (2026-12-28T06:48:09.990_0000CSfF). This entry now gives the new ID and says which positions are lodged. No measurement or orbit changed.
