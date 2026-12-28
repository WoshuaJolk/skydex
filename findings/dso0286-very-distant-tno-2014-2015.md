---
id: dso0286-very-distant-tno-2014-2015
name: DSO0286
short_description: 'One of the more distant bodies known: 75.5 au from the Sun, 2.5 times as far as Neptune; full orbit still open'
claim: 'Candidate very distant trans-Neptunian object DSO0286: distance 75.5 au, i 15.1°; a 57 to 69 au, e 0.33 to 0.52, H_V about 5.8 (roughly 210-460 km), measured in 11 single archival exposures on 6 nights, 2014-04-24 to 2015-04-26 (1.0 year, two seasons). No match to a known or posted object as of 2026-12-26. Positions submitted to the MPC (2026-12-26T11:31:39.810_0000CSDp), not yet designated.'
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
  ra_deg: 208.86324
  dec_deg: -16.639241
  epoch_mjd: 56771.13408
identifiers:
- DSO0286 (MPC trkSub)
summary_rows:
- label: orbit
  value: distance 75.5 au, i 15.1°; a 57 to 69 au, e 0.33 to 0.52
  dim: distance and tilt are fixed, the shape of the orbit is not
- label: size
  value: roughly 210-460 km
  dim: H_V about 5.8; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 24.3
  dim: magnitudes in the archival images
- label: positions
  value: 11 single exposures on 6 nights, all sent to the MPC
  dim: 2014-04-24 to 2015-04-26 (1.0 year, two seasons)
viewer_data:
  export_pill: DSO0286 · distance 75.5 au, i 15.1°; a 57 to 69 au, e 0.33 to 0.52
  el:
    a: 58.6534
    e: 0.35992
    i: 15.0869
    node: 15.8896
    peri: 351.41
    M0: 229.5925
    n: 0.00219414
    epoch: 2456771.6340773613
  obs_jd:
  - 2456771.63408
  - 2456777.54803
  - 2456777.58251
  - 2456778.53531
  - 2456778.57014
  - 2456781.51723
  - 2456781.55334
  - 2456781.58774
  - 2457137.59864
  - 2457138.62855
  - 2457138.66298
reproduce:
  command: null
  files:
  - path: findings/code/dso0286-very-distant-tno-2014-2015/decam2014_dso0286_v2_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Lab; Gaia DR3
credit:
  observed_by: DECam programmes 2014A-0283, 2013B-0536 and 2015A-0610 at CTIO (NOIRLab)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Lab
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
reported_to: MPC, submission 2026-12-26T11:31:39.810_0000CSDp by F. Liao; not yet designated
---

## Plain-language summary
When these images were taken, this object was 75.5 au from the Sun, about two and a half times as far as Neptune. Neptune, for comparison, is 30 au out (1 au is the distance from the Earth to the Sun). Sunlight takes more than ten hours to get there. Few bodies have been seen that far out: in the MPC list of distant objects (2026-12-26), counting only those seen in at least two seasons, 39 of 4,681 are farther than 75 au today.

To be visible at such a distance it has to be fairly big, probably 210 to 460 km across.

What we know well is how far away it is and that its orbit is tilted 15 degrees from the plane of the planets. What we do not know yet is the full shape of the orbit, because it was followed for only one year out of a lap of several centuries. The best fit is an oval with an average distance of about 59 au (the data allow 57 to 69), which would mean that we see it near its far end. The orbit drawn here is that best fit, not a final answer.

## Introduction
The farther a body is, the slower it seems to move. This one crept along at 1.8 arcsec per hour, about 40 percent slower than ordinary Kuiper belt objects in the same images.

## Methods
It was found by comparing nine deep DECam exposures of 2014 April 30 to May 4, removing everything that stays put and joining the leftover dots into tracks. A test with shuffled images gave no track nearly as long. Every position was measured on a single exposure against Gaia DR3 stars, and where another night covers the same spot, the spot is empty. A second, independent analysis remeasured the object from the pixels before the positions went to the MPC.

## Results
The first orbit led to it in shallower images a week earlier, and it was found again in 2015 April where the 2014 orbit allows. All 11 exposures fit one orbit with a typical miss of 0.09 arcsec. Orbit: distance 75.5 au, i 15.1°; a 57 to 69 au, e 0.33 to 0.52. Brightness: VR 24.3, which at this distance gives H_V about 5.8.

## Discussion
Each single image is faint (5 to 10 times the noise), and the arc is one year. Images from any later year deep enough to reach magnitude 24.3 would settle the orbit. The size is an estimate from brightness alone. The positions were uploaded to the MPC by F. Liao (2026-12-26T11:31:39.810_0000CSDp); no designation yet. The orbit drawn in the viewer is one of the orbits that fit, for display.

## Corrections
