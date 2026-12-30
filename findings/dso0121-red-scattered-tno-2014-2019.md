---
id: dso0121-red-scattered-tno-2014-2019
name: DSO0121
short_description: 'Red object, 100-230 km wide, at the near end of a 409-year orbit: 32 to 78 au, tilt 13°'
claim: 'Candidate scattered trans-Neptunian object DSO0121: a 55.10 au, e 0.412, i 12.76°, H_V about 7.3 (roughly 100-230 km), measured in 30 single archival exposures on 12 nights, 2014-06-29 to 2019-04-30 (4.8 years, six seasons). No match to a designated object as of 2026-12-28. The MPC marks all 30 positions as near-duplicates of another report. Positions submitted to the MPC (2026-12-28T05:54:58.765_0000CSeU), not yet designated.'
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
  ra_deg: 255.542367
  dec_deg: -35.697904
  epoch_mjd: 56837.1053
identifiers:
- DSO0121 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0121-red-scattered-tno-2014-2019/2015-03-23.webp
    label: DECam r · 2015-03-23 · 11.8 arcsec wide
  - src: findings/assets/dso0121-red-scattered-tno-2014-2019/2016-08-25.webp
    label: DECam r · 2016-08-25 · 11.8 arcsec wide
  - src: findings/assets/dso0121-red-scattered-tno-2014-2019/2017-04-20.webp
    label: DECam i, stars subtracted · 2017-04-20 · 11.8 arcsec wide
summary_rows:
- label: orbit
  value: a 55.10 au, e 0.412, i 12.76°
  dim: 32.4 to 77.8 au from the Sun, 409 years per lap, now 33.0 au
- label: size
  value: roughly 100-230 km
  dim: H_V about 7.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.0, r 22.1, i 21.7, z 21.6
  dim: magnitudes in the archival images
- label: positions
  value: 30 single exposures on 12 nights, all sent to the MPC
  dim: 2014-06-29 to 2019-04-30 (4.8 years, six seasons)
viewer_data:
  export_pill: DSO0121 · a 55.10 au, e 0.412, i 12.76°
  el:
    a: 55.0964
    e: 0.41236
    i: 12.7558
    node: 0.7101
    peri: 267.029
    M0: 356.6391
    n: 0.00241001
    epoch: 2456837.6053030556
  obs_jd:
  - 2456837.6053
  - 2456837.60622
  - 2457104.82939
  - 2457104.83204
  - 2457104.83469
  - 2457104.83734
  - 2457104.84246
  - 2457139.70597
  - 2457139.70804
  - 2457139.71027
  - 2457616.69425
  - 2457616.69494
  - 2457624.6777
  - 2457624.67876
  - 2457624.67945
  - 2457624.6805
  - 2457625.69771
  - 2457625.69877
  - 2457863.86658
  - 2457863.86726
  - 2457863.86793
  - 2457863.86862
  - 2457864.87084
  - 2457864.87151
  - 2457871.90094
  - 2457873.86596
  - 2457873.86702
  - 2457873.86772
  - 2458332.55693
  - 2458603.9002
reproduce:
  command: null
  files:
  - path: findings/code/dso0121-red-scattered-tno-2014-2019/decaps_c121_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: DECaPS2 catalogue; NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: 'DECam at CTIO (NOIRLab): the DECaPS2 survey, programme 2014A-0327 and other public programmes'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: DECaPS2 catalogue; NOIRLab Astro Data Archive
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
  result: No match. The MPC marks all 30 positions as near-duplicates, which usually means that someone else has already reported the same images. That other report is not public.
reported_to: MPC, submission 2026-12-28T05:54:58.765_0000CSeU by F. Liao; not yet designated
---

## Plain-language summary
A red object, probably 100 to 230 km across, on a long oval orbit. It moves between 32.4 and 77.8 au from the Sun, tilted 13°, in about 409 years. It was closest in 2018 and is 33 au away now. Its lap is close to two and a half times Neptune’s, so it may be locked in the 5:2 resonance. We have not tested that. Someone else may have reported the same images before us: the MPC marks our positions as near-duplicates of another report.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in the public catalogue of the DECaPS2 survey of the Milky Way: three nights of August 2016 have sources that are missing on all other nights and fit one distant orbit. That orbit led to images of 2014 to 2019. In crowded fields the stars were removed by subtracting images of other nights. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Thirty exposures on 12 nights fit one orbit with a typical miss of 0.07 arcsec. With any one year left out, the orbit from the other years finds that year again to within about 0.1 arcsec. The colour is red (g minus r about 0.9). Orbit: a 55.10 au, e 0.412, i 12.76°. Brightness: g 23.0, r 22.1, i 21.7, z 21.6, which at this distance gives H_V about 7.3.

## Discussion
The orbit is well fixed: a is known to about 0.002 au. Whether it is tied to Neptune’s needs a long simulation, which was not run. The size is an estimate from brightness alone. The MPC marks all 30 positions as near-duplicates, which usually means that someone else has already reported the same images. That other report is not public. F. Liao uploaded the positions to the MPC (2026-12-28T05:54:58.765_0000CSeU); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
