---
id: dso0235-polar-orbit-tno-2013-2022
name: DSO0235
short_description: Distant icy body circling the Sun at right angles to the planets, on a 1,085-year path from 32 to 179 au
claim: 'Candidate near-polar, slightly retrograde trans-Neptunian object DSO0235: a 105.59 au, e 0.696, i 95.74°, H_V about 7.0 (roughly 120-260 km), measured in 16 single archival exposures on 13 nights, 2013-04-13 to 2022-07-23 (9.3 years, five seasons). No match to a known or posted object as of 2026-12-26. 12 CFHT and Mayall positions submitted to the MPC (2026-12-28T06:46:40.556_0000CSfE), not yet designated; the 4 Bok positions are not lodged there.'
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
  ra_deg: 193.507864
  dec_deg: 30.139069
  epoch_mjd: 56395.29782
identifiers:
- DSO0235 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0235-polar-orbit-tno-2013-2022/2013-04-13.webp
    label: CFHT i · 2013-04-13 · 16 arcsec wide
  - src: findings/assets/dso0235-polar-orbit-tno-2013-2022/2016-03-09.webp
    label: Mayall z · 2016-03-09 · 16 arcsec wide
  - src: findings/assets/dso0235-polar-orbit-tno-2013-2022/2022-06-30.webp
    label: CFHT r · 2022-06-30 · 16 arcsec wide
summary_rows:
- label: orbit
  value: a 105.59 au, e 0.696, i 95.74°
  dim: 32.1 to 179 au from the Sun, 1,085 years per lap, now 39.3 au and receding
- label: size
  value: roughly 120-260 km
  dim: H_V about 7.0; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 22.6
  dim: magnitudes in the archival images
- label: positions
  value: 16 single exposures on 13 nights, 12 of them lodged with the MPC
  dim: 2013-04-13 to 2022-07-23 (9.3 years, five seasons)
viewer_data:
  export_pill: DSO0235 · a 105.59 au, e 0.696, i 95.74°
  el:
    a: 105.5967
    e: 0.69593
    i: 95.7436
    node: 183.44
    peri: 3.388
    M0: 3.8273
    n: 0.0009083
    epoch: 2456395.797823889
  obs_jd:
  - 2456395.79782
  - 2456395.7995
  - 2457421.95389
  - 2457422.98926
  - 2457432.98113
  - 2457436.97596
  - 2457456.90417
  - 2457460.8911
  - 2457517.75942
  - 2457808.92846
  - 2459314.00441
  - 2459753.81222
  - 2459753.83353
  - 2459753.85673
  - 2459760.78573
  - 2459783.80211
reproduce:
  command: null
  files:
  - path: findings/code/dso0235-polar-orbit-tno-2013-2022/candidate235_v2_submit.psv
    label: ADES PSV exactly as lodged with the MPC (12 positions)
  - path: findings/code/dso0235-polar-orbit-tno-2013-2022/candidate235_submit.psv
    label: All 16 positions, with the 4 Bok positions that are not lodged with the MPC
  repo: null
  data_inputs: CADC archive; Legacy Surveys DR9; Gaia DR3
credit:
  observed_by: 'CFHT MegaPrime (runs 13AF21, 19AP30); Beijing-Arizona Sky Survey (Bok 2.3 m); Mayall z-band Legacy Survey (Mayall 4 m). Used for finding only: TESS (NASA), ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568), Bok (V00), Mayall (695)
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
reported_to: MPC, submission 2026-12-28T06:46:40.556_0000CSfE by F. Liao (12 of the 16 positions); not yet designated
---

## Plain-language summary
Nearly everything in the Solar System orbits in roughly the same flat sheet and in the same direction. This object does not: its path stands almost straight up from that sheet (tilt 96 degrees), so it crosses the planets' plane at a right angle and goes very slightly backwards.

It is an icy body beyond Neptune, probably 120 to 260 km across. One lap takes about 1,085 years on a long oval that runs from 32 au, just outside Neptune's orbit, out to about 179 au. Neptune, for comparison, is 30 au out (1 au is the distance from the Earth to the Sun). It was at its closest around 2002 and is now 39 au away and heading out.

Orbits like this are very rare. In the MPC list of distant objects (2026-12-26), counting only those seen in at least two seasons, no other object that always stays beyond 25 au is tilted by more than 80 degrees. The known near-polar bodies, such as 2008 KV42 ("Drac") and 2011 KT19 ("Niku"), come further in, to 21 to 24 au. How such orbits form is not settled, so each new one with a well-measured path is useful.

## Introduction
Objects on steep or backward orbits are hard to explain with the standard picture of a disk stirred by Neptune, and few are known. Searches near the plane of the planets mostly miss them, because they spend little time there. This one turned up in a search of the northern sky.

## Methods
The object was first picked up in TESS full-frame images by adding them up along many trial motions, and then seen in public images of the Zwicky Transient Facility (ZTF) added up the same way. The orbit from those stacks said where to look in older single images from larger telescopes. TESS and ZTF were used only to find it: the positions in the file all come from single exposures. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Sixteen exposures from CFHT, the Bok telescope and the Mayall telescope fit one orbit (largest miss 0.13 arcsec). The two 2013 images were found last, 0.4 arcsec from the predicted place. Orbit: a 105.59 au, e 0.696, i 95.74°. Brightness: r 22.6, which at this distance gives H_V about 7.0.

## Discussion
The orbit is well fixed: a is known to about 0.01 au. The size is an estimate from brightness alone. No simulation of its past or future motion was run here, so nothing is claimed about how it got onto this orbit. F. Liao submitted the 12 CFHT and Mayall positions to the MPC (2026-12-28T06:46:40.556_0000CSfE); no designation yet. The 4 Bok positions of 2016 and 2017 are not lodged with the MPC, because its list of observatory codes starts the Bok code (V00) on 2019-08-12. They are given here as supporting measurements, and without them the orbit is the same within its errors (a 105.59 ± 0.01 au). The orbit drawn in the viewer is a simplified fit to all 16 positions, for display.

## Corrections
- 2026-12-28: The MPC refused the first upload (2026-12-26T11:29:20.335_0000CSDn) because it held 4 Bok positions from before 2019-08-12, when the Bok code V00 starts. The other 12 positions were submitted again without them (2026-12-28T06:46:40.556_0000CSfE). This entry now gives the new ID and says which positions are lodged. No measurement or orbit changed.
