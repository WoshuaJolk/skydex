---
id: dso0230-tilted-kuiper-belt-tno-2012-2017
name: DSO0230
short_description: "Kuiper belt object on a 312-year orbit, 39 to 53 au, tilt 26°"
claim: 'Candidate hot classical Kuiper belt object DSO0230: a 46.02 au, e 0.146, i 26.11°, H_V about 6.3 (roughly 160-370 km), measured in 11 single archival exposures on 6 nights, 2012-08-26 to 2017-09-13 (5.0 years, three seasons). No match to a known or posted object as of 2026-12-26. Positions submitted to the MPC (2026-12-26T11:36:52.845_0000CSDr), not yet designated.'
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
  ra_deg: 7.184078
  dec_deg: 30.743274
  epoch_mjd: 56165.45452
identifiers:
- DSO0230 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0230-tilted-kuiper-belt-tno-2012-2017/2012-08-26.webp
    label: CFHT r · 2012-08-26 · 16 arcsec wide
  - src: findings/assets/dso0230-tilted-kuiper-belt-tno-2012-2017/2013-07-10.webp
    label: CFHT r · 2013-07-10 · 16 arcsec wide
  - src: findings/assets/dso0230-tilted-kuiper-belt-tno-2012-2017/2017-08-16.webp
    label: CFHT r · 2017-08-16 · 16 arcsec wide
summary_rows:
- label: orbit
  value: a 46.02 au, e 0.146, i 26.11°
  dim: 39.3 to 52.7 au from the Sun, 312 years per lap, now 42.6 au and approaching
- label: size
  value: roughly 160-370 km
  dim: H_V about 6.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 22.45
  dim: magnitudes in the archival images
- label: positions
  value: 11 single exposures on 6 nights, all sent to the MPC
  dim: 2012-08-26 to 2017-09-13 (5.0 years, three seasons)
viewer_data:
  export_pill: DSO0230 · a 46.02 au, e 0.146, i 26.11°
  el:
    a: 46.0177
    e: 0.14605
    i: 26.1103
    node: 307.6218
    peri: 157.592
    M0: 291.5352
    n: 0.00315731
    epoch: 2456165.9545218055
  obs_jd:
  - 2456165.95452
  - 2456165.96211
  - 2456484.09953
  - 2456484.10277
  - 2456484.1085
  - 2456484.11066
  - 2456484.11283
  - 2457982.00102
  - 2457983.07629
  - 2457994.05342
  - 2458010.06799
reproduce:
  command: null
  files:
  - path: findings/code/dso0230-tilted-kuiper-belt-tno-2012-2017/candidate230_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: CADC archive; Gaia DR3
credit:
  observed_by: 'CFHT MegaPrime (runs 12BC10, 13BC01, 17AP99, 17BP99). Used for finding only: TESS (NASA), ZTF'
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: CFHT (568)
  release: CADC archive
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
reported_to: MPC, submission 2026-12-26T11:36:52.845_0000CSDr by F. Liao; not yet designated
---

## Plain-language summary
A Kuiper belt object, probably 160 to 370 km across. It belongs to the “hot” population, the part of the belt with tilted orbits. It moves between 39.3 and 52.7 au from the Sun, tilted 26°, in about 312 years. It is 42.6 au away now and will be closest around 2072.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
The hot part of the Kuiper belt is thought to have been moved outward from nearer the Sun by the giant planets. Well-measured orbits of its members help to test that.

## Methods
The object was first picked up in TESS full-frame images by adding them up along many trial motions, and then seen in public images of the Zwicky Transient Facility (ZTF) added up the same way. The orbit from those stacks said where to look in older single images from larger telescopes. TESS and ZTF were used only to find it: the positions in the file all come from single exposures. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
Eleven CFHT exposures in three seasons fit one orbit (largest miss 0.05 arcsec). In the two images of 2012, found last, the object is 0.04 arcsec from the predicted place. Orbit: a 46.02 au, e 0.146, i 26.11°. Brightness: r 22.45, which at this distance gives H_V about 6.3.

## Discussion
The orbit is well fixed: a is known to a few thousandths of an au. 2005 UQ513 has a similar orbital plane but was 42 arcmin away on the sky and is a different object. The colour was not measured, and the size is an estimate from brightness alone. The positions were uploaded to the MPC by F. Liao (2026-12-26T11:36:52.845_0000CSDr); no designation yet. The orbit drawn in the viewer is a simplified fit to the same positions, for display.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
