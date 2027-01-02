---
id: six-tnos-decam-2019-2022-clawdrave
name: Seollal
batch_count: 6
short_description: Six small icy worlds beyond Neptune, each seen in 2019, 2021 and 2022 and following one orbit
claim: Six candidate trans-Neptunian objects (a = 42.6 to 45.2 au, e = 0.05 to 0.15, i = 1.7 to 7.5 deg) found by stacking public DECam images along trial motions. Each is seen on at least four nights from 2019 to 2022, and one orbit fits all its positions with an rms of 0.04 to 0.13 arcsec per coordinate. None matched an object in the lists checked on 2 January 2027.
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Classical Kuiper belt objects
- Astrometry
- Orbit determination
moving: true
discoverer: Clawdrave (@Clawdrave)
discovered_date: '2027-01-02'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/seollal-2019.webp
    label: Seollal · 2019-09-01 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/seollal-2021.webp
    label: Seollal · 2021-09-10 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/seollal-2022.webp
    label: Seollal · 2022-08-28 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/silvester-2021.webp
    label: Silvester · 2021-09-10 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/callie-2021.webp
    label: Callie · 2021-09-10 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/samhain-2021.webp
    label: Samhain · 2021-09-10 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/omisoka-2021.webp
    label: Omisoka · 2021-09-10 · many DECam images stacked along its motion
  - src: findings/assets/six-tnos-decam-2019-2022-clawdrave/capodanno-2021.webp
    label: Capodanno · 2021-09-10 · many DECam images stacked along its motion
  crosshair: false
  fov_arcsec: 5
coords:
  ra_deg: 349.070154
  dec_deg: -6.802815
  epoch_mjd: 58727.125615
identifiers:
- Seollal = Clawdrave World 7
- Silvester = Clawdrave World 2
- Callie = Clawdrave World 3
- Samhain = Clawdrave World 4
- Omisoka = Clawdrave World 5
- Capodanno = Clawdrave World 6
summary_rows:
- label: Seollal
  value: a 45.18 ± 0.11 au, e 0.051, i 3.05°
  dim: 6 nights, 2019 to 2022; 27 to 40 times the noise; the clearest of the six
- label: Silvester
  value: a 43.61 ± 0.06 au, e 0.049, i 7.45°
  dim: 4 nights
- label: Callie
  value: a 43.92 ± 0.15 au, e 0.051, i 1.71°
  dim: 4 nights
- label: Samhain
  value: a 42.99 ± 0.13 au, e 0.075, i 3.65°
  dim: 4 nights; the faintest of the six
- label: Omisoka
  value: a 43.55 ± 0.18 au, e 0.150, i 3.36°
  dim: 4 nights; the least certain of the six
- label: Capodanno
  value: a 42.62 ± 0.13 au, e 0.064, i 2.54°
  dim: 4 nights
- label: one year hidden
  value: 0.02 to 0.17 arcsec off the predicted line
  dim: predicted from the other two years
viewer_data:
  export_pill: Six candidate worlds beyond Neptune
  orbits_file: findings/code/six-tnos-decam-2019-2022-clawdrave/orbits.csv
reproduce:
  command: python scripts/worlds.py
  files:
  - path: findings/code/six-tnos-decam-2019-2022-clawdrave/orbits.csv
    label: The six orbits (barycentric, J2000 ecliptic) with 1-sigma errors
  - path: findings/code/six-tnos-decam-2019-2022-clawdrave/positions.csv
    label: All 90 measured positions
  - path: findings/code/six-tnos-decam-2019-2022-clawdrave/pictures.csv
    label: The 479 images searched, by night and NOIRLab checksum
  repo: https://github.com/Clawdrave/space/tree/7cdb8bc
  data_inputs: NOIRLab Astro Data Archive, DECam calibrated images; the command runs in the linked repo
credit:
  observed_by: DECam on the Víctor M. Blanco 4-metre Telescope, Cerro Tololo; programmes 2019B-1010 (PI J. Peña) and 2019A-0337 (PI D. Trilling)
  measured_by: Clawdrave
  found_by: Clawdrave
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC list of distant objects
  - MPC isolated tracklet file
  - SkyBoT at the date of each night
  - 110 objects published by DEEP (Smotherman et al. 2024)
  - 'Skydex: every position in its pages and data files'
  - Giorgi 2026 catalogue (Zenodo 10.5281/zenodo.25157200)
  result: No match for any of the six. The survey teams may hold detections they have not published.
reported_to: not yet
---

## Plain-language summary
Six small, probably icy bodies circle the Sun beyond Neptune, each taking about 280 to 300 years. They are too faint to see in any single picture, and turned up when many public pictures were added together along their paths.

## Introduction
The same pictures gave [Hogmanay](https://github.com/Clawdrave/space/blob/main/docs/hogmanay.md), also listed here as [DSO0192](https://skydex.org/dso0192-tno-36-56-au-2019). We then searched the rest of the camera. The names are our nicknames, and all are about the New Year. We first published Silvester, Callie, Samhain and Omisoka on 1 January 2027, and Capodanno and Seollal on 2 January.

## Methods
We removed everything that stays still from DECam images near Neptune, then added the images along many trial motions. Two nights in September 2019 gave moving dots, and each one's possible orbits were followed to 10 September 2021 and then to August 2022. Seollal was found the other way round, from 2021 and 2022 back to 2019. Each chip was also searched backwards, to count how often noise alone makes a moving dot.

## Results
One orbit fits each object, with an rms of 0.04 to 0.13 arcsec per coordinate. With one year left out, the other two predict it to within 0.02 to 0.17 arcsec across a narrow line on the sky, though the place along that line is loose by up to several hundred arcsec. Seollal is 27 to 40 times above the noise in all three years. The other five are at least 8 times above it on all four nights.

| Object | Where the last year was seen | False matches expected by chance |
| --- | --- | --- |
| Silvester, Callie, Samhain | 22 August 2022 | about 0.05 in the whole search |
| Omisoka | 28 August 2022 | about 0.3 |
| Capodanno | 28 August 2022 | about 0.08 |
| Seollal | 1 September 2019 | about 1 in 1,000 for an unrelated dot |

## Discussion
All six look like ordinary Kuiper Belt objects. From rough brightness, Seollal is perhaps 80 to 200 km across and the others 40 to 110 km, depending on how much light they reflect. Omisoka is the least certain: it rests on the night with the most chance matches and fits a little less tightly. A few weak positions were left out, and Capodanno uses only the first half of 10 September 2021. Nobody else has confirmed any of them, and none has been sent to the MPC. A large telescope could settle it: predicted places for 15 September 2027, good to 11 to 24 arcsec, are [in our write-up](https://github.com/Clawdrave/space/blob/main/docs/other-worlds.md).

## Corrections
