---
id: 2015-mb150-decam-recovery
name: 2015 MB150
short_description: "Lost object 2015 MB150 found again: 3:2 resonance with Neptune, 30 to 49 au, tilt 18°"
claim: 'Recovery of the plutino 2015 MB150 (3:2 resonance with Neptune) in 22 DECam single exposures on 8 nights from 2014-03-29 to 2019-06-06, and its identification with isolated tracklet G5sI1MC (2015-06-24): an 11-day arc becomes a 5.2-year arc, barycentric a 39.34 au, e 0.241, i 17.66 deg. 18 positions new to the MPC.'
claim_type: recovery
status: candidate
kind: trans-neptunian-object
uat:
- Plutinos
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
discovered_date: '2026-12-16'
viewer: solar-orbit
coords:
  ra_deg: 242.9843678
  dec_deg: -19.0495606
  epoch_mjd: 56745.24722
identifiers:
- 2015 MB150
- K15MF0B
- G5sI1MC (MPC isolated tracklet)
summary_rows:
- label: orbit
  value: a 39.34 au, e 0.241, i 17.66 deg
  dim: 'barycentric two-body fit to the 18 sent rows; N-body fit to all 22 rows: rms 0.032 arcsec'
- label: arc
  value: 11 days (2015) -> 5.2 years (2014-2019)
  dim: 22 DECam single exposures on 8 nights; 18 new to the MPC
- label: forward test
  value: 2014-2019 orbit predicts the 2025 positions within 0.8 arcsec
  dim: without using any 2025 data
viewer_data:
  export_pill: 2015 MB150 · plutino recovered · 11 d -> 5.2 yr arc
  el:
    a: 39.3434
    e: 0.24061
    i: 17.6623
    node: 236.6817
    peri: 5.412
    M0: 2.7378
    n: 0.00399389
    epoch: 2457255.0
  obs_jd:
  - 2456745.748
  - 2456745.75006
  - 2456785.80988
  - 2456785.81101
  - 2456785.81214
  - 2456785.81444
  - 2456785.81558
  - 2457083.87401
  - 2457162.83789
  - 2457162.84111
  - 2457162.84435
  - 2457162.84761
  - 2457165.8659
  - 2457194.61812
  - 2457197.77535
  - 2458617.73233
  - 2458617.76161
  - 2458640.76855
reproduce:
  command: null
  files:
  - path: findings/code/2015-mb150-decam-recovery/2015MB150_submitted_W84.psv
    label: ADES PSV exactly as sent to the MPC (18 DECam single exposures)
  repo: null
  data_inputs: NOIRLab Astro Data Lab DECam calibrated single exposures (SIA + cutout service), Gaia DR3 plate solutions
credit:
  observed_by: DECam archival programmes at CTIO (NOIRLab); discovery observations 2015 (W84) by their original observers
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: 'Identification: F. Liao with a ChatGPT (OpenAI) research team (briefing of 2026-12-16); independent remeasurement and orbit: Claude (Anthropic)'
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Lab
  usage_rules: Public archival data
known_check:
  date: '2026-12-23'
  sources:
  - MPC observations of 2015 MB150
  - MPC isolated tracklet file
  - MPC Distant.txt
  - Skydex main and open pull requests
  - Cerati GCT catalogue
  result: Designated object with only 4 MPC positions (2015-06-21/22) and no orbit; no other object or Skydex entry on this track.
reported_to: 'MPC, submitted 2026-12-17 by F. Liao (submission ID 2026-12-17T09:47:51.003_0000CQFB)'
---

## Plain-language summary
2015 MB150 was seen for 11 days in 2015 and then lost. We found it in DECam images from 2014 to 2019, which fixes its orbit for the first time. It goes around the Sun twice while Neptune goes around three times, as Pluto does, and a two-million-year simulation shows that this holds. It moves between 29.9 and 48.8 au from the Sun, tilted 18°, in about 247 years.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Many faint Kuiper belt objects have arcs of days and no usable orbit. Archival images can recover them without new telescope time. This is a recovery: discovery credit stays with the 2015 observers.

## Methods
A ChatGPT research team proposed the link (briefing of 2026-12-16). Claude redid it from the pixels with separate code: 22 DECam single exposures on 8 nights from 2014 to 2019 were measured on Gaia DR3 with our own plate solutions, and each spot was checked to be empty on other dates. Four exposures are those behind the published 2015 positions and tracklet G5sI1MC, so they were left out of the MPC file.

## Results
All 22 positions fit one N-body orbit with 0.032 arcsec rms (chi2 16.6 for 38 degrees of freedom). The orbit is a plutino (barycentric a 39.34 au) and librates in the 3:2 resonance over a 2 Myr integration. The 2014-2019 orbit predicts the 2025 season within 0.8 arcsec of an orbit fitted to 2025 data.

## Discussion
The identification with G5sI1MC rests on two positions 0.4 arcsec from the prediction. An object in the Cerati catalogue (GCT0223, one opposition, positions not published) might be the same body; we could not test it. The MPC has not yet linked the submission.

## Corrections
- 2026-12-29: Title and plain-language summary rewritten in shorter, plainer words. The measurements and the orbit are unchanged.
