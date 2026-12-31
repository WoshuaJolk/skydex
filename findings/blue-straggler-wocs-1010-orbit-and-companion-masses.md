---
id: blue-straggler-wocs-1010-orbit-and-companion-masses
name: "Blue Straggler WOCS 1010: a 981-Day Orbit, and Companion Masses for Five in NGC 188"
short_description: "WOCS 1010 circles in 981 days, not 1144; five NGC 188 blue stragglers get companion masses near 0.55 suns"
claim: "The orbit of the blue straggler WOCS 1010 in NGC 6819 is 981 d long (977 to 989 at 3 sigma), not the published 1144 +/- 3 d. The 32 published radial velocities alone prefer about 986 d (chi-square 26 against 50), and the Gaia DR4 positions alone give 967 +/- 12 d (chi-square 32 against 100 at 1144 d). With tilts from the Gaia positions and the published velocities, the companions of five NGC 188 blue stragglers have masses of 0.53 to 0.61 suns if each blue straggler has 1.5 suns: WOCS 2679, 4348, 4581, 4970 and 5434."
claim_type: audit
kind: literature-correction
uat:
  - "Blue straggler stars"
  - "Open star clusters"
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
moving: false
coords:
  ra_deg: 295.427667
  dec_deg: 40.011167
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "WOCS 1010 (NGC 6819)"
  - "KIC 5025153"
  - "TIC 184010831"
  - "Gaia DR4 2076392769511459712"
  - "WOCS 2679 (NGC 188)"
  - "WOCS 4348 (NGC 188)"
  - "WOCS 4581 (NGC 188)"
  - "WOCS 4970 (NGC 188)"
  - "WOCS 5434 (NGC 188)"
  - "Gaia DR4 573998091072694912"
  - "Gaia DR4 573941844181066368"
  - "Gaia DR4 573943218570566528"
  - "Gaia DR4 573942943692668416"
  - "Gaia DR4 573938305128033920"
  - "Milliman et al. 2014 (arXiv:1408.0239)"
  - "Geller et al. 2009 (AJ 137, 3743)"
  - "Gosnell et al. 2015 (arXiv:1510.04290)"
  - "Narayan et al. 2026 (arXiv:2509.12315)"
summary_rows:
  - label: "WOCS 1010, published"
    value: "1144 +/- 3 d"
    dim: "from 32 radial velocities, 2014"
  - label: "WOCS 1010, same velocities"
    value: "about 986 d"
    dim: "chi-square 26 against 50"
  - label: "WOCS 1010, Gaia positions"
    value: "967 +/- 12 d"
    dim: "chi-square 32 against 100 at 1144 d"
  - label: "WOCS 1010, both together"
    value: "981 d (977 to 989)"
    dim: "eccentricity 0.59, tilt 83 deg, companion 0.46 suns for a 2.4-sun star"
  - label: "WOCS 2679"
    value: "0.61 suns (0.43 to 1.08)"
    dim: "tilt 128 deg (117 to 144)"
  - label: "WOCS 4348"
    value: "0.55 suns (0.43 to 0.71)"
    dim: "tilt 75 deg (66 to 83)"
  - label: "WOCS 4581"
    value: "0.53 suns (0.43 to 0.74)"
    dim: "tilt 69 deg (52 to 81)"
  - label: "WOCS 4970"
    value: "0.60 suns (0.51 to 0.69)"
    dim: "tilt 84 deg (76 to 93)"
  - label: "WOCS 5434"
    value: "0.53 suns (0.44 to 0.64)"
    dim: "tilt 88 deg (79 to 96)"
reproduce:
  command: "python3 findings/code/blue-straggler-wocs-1010-orbit-and-companion-masses/check_stragglers.py"
  files:
    - path: findings/code/blue-straggler-wocs-1010-orbit-and-companion-masses/check_stragglers.py
      label: "Orbit fits, tilts and companion masses (Python with numpy and scipy, about a minute)"
    - path: findings/code/blue-straggler-wocs-1010-orbit-and-companion-masses/wocs1010_speeds.csv
      label: "The 32 published radial velocities of WOCS 1010"
    - path: findings/code/blue-straggler-wocs-1010-orbit-and-companion-masses/gaia_visits.csv
      label: "Gaia DR4 position for each visit to the six stars"
    - path: findings/code/blue-straggler-wocs-1010-orbit-and-companion-masses/periods.csv
      label: "The numbers in the chart"
  data_inputs: "Gaia DR4 epoch astrometry, orbit and mass tables (ESA archive); radial velocities from arXiv:1408.0239 (VizieR J/AJ/148/38); NGC 188 orbits from Geller et al. 2009, AJ 137, 3743, entered in the script as constants."
credit:
  observed_by: "ESA Gaia; WIYN Open Cluster Study and Harvard-Smithsonian Center for Astrophysics (radial velocities)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper lists since 2019 for all six stars (mirror simbad.idia.ac.za), 2026-12-31"
    - "arXiv abstracts on blue stragglers with Gaia, 2026-12-31"
    - "Skydex index by star and cluster name, 2026-12-31"
    - "Text of arXiv:1408.0239, 1510.04290, 2404.13115, 2509.12315 and 2612.07958, 2026-12-31"
    - "Gaia DR4 orbit and mass tables, 2026-12-31"
  result: "Gaia DR4 already lists an orbit for each of the six stars, including 967.5 +/- 12.0 d for WOCS 1010, and masses for the companions only as wide ranges (for example 0.51 to 1.78 suns for WOCS 4348). Wang et al. 2026 (arXiv:2612.07958) fitted Gaia DR4 positions of blue stragglers in many clusters, NGC 188 included; their text gives no companion masses and does not mention NGC 6819 by name, and we have not seen their full table, which may contain WOCS 1010. No text found that revises the published period of WOCS 1010."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/blue-straggler-wocs-1010-orbit-and-companion-masses/periods.csv", "x": "period_days", "line": ["speeds_chi2", "positions_chi2"]}
    mode: "scatter"
    x_label: "Orbital period (days)"
    y_label: "Chi-square (lower is better)"
    series:
      - label: "Published velocities"
        style: line
        points:
          [[900, 295.2], [906, 297.5], [912, 255.1], [918, 252.3], [924, 262.7], [930, 283.1], [936, 278.7], [942, 377.7],
           [948, 221.5], [954, 177.8], [960, 131.8], [966, 103.1], [972, 79], [978, 29.6], [984, 26.2], [990, 27],
           [996, 34.9], [1002, 54.3], [1008, 102.6], [1014, 241.5], [1020, 264.2], [1026, 249.2], [1032, 238.2], [1038, 249],
           [1044, 318.9], [1050, 278.8], [1056, 348.3], [1062, 252.9], [1068, 248.3], [1074, 241.1], [1080, 229.1], [1086, 209.1],
           [1092, 165.3], [1098, 108], [1104, 69.5], [1110, 67.1], [1116, 60.3], [1122, 57.1], [1128, 56.3], [1134, 55.1],
           [1140, 51.8], [1146, 50.8], [1152, 79.1], [1158, 211.1], [1164, 257.7], [1170, 238.8], [1176, 225.1], [1182, 218.5],
           [1188, 234.1], [1194, 331.7], [1200, 279]]
      - label: "Gaia DR4 positions"
        style: line
        points:
          [[900, 46.7], [906, 44.2], [912, 42], [918, 40.1], [924, 38.3], [930, 36.8], [936, 35.5], [942, 34.4],
           [948, 33.6], [954, 32.9], [960, 32.5], [966, 32.3], [972, 32.3], [978, 32.4], [990, 33.2], [996, 33.8],
           [1008, 35.4], [1014, 36.4], [1020, 37.6], [1026, 38.9], [1032, 40.3], [1038, 42], [1044, 44], [1050, 46.4],
           [1056, 49], [1062, 52], [1068, 55.2], [1074, 58.5], [1080, 61.9], [1092, 68.9], [1098, 72.5], [1110, 79.1],
           [1116, 82.8], [1122, 86.7], [1128, 90.7], [1134, 94.3], [1140, 97.7], [1146, 100.8], [1152, 103.6], [1158, 106.1],
           [1164, 108.3], [1170, 110.2], [1176, 111.9], [1182, 113.5], [1194, 116.3], [1200, 117.5]]
---

## Plain-language summary
Blue stragglers are cluster stars that look too young for their cluster. Many are thought to have taken gas from a companion, which would now be a faint white dwarf. One of them, WOCS 1010 in the cluster NGC 6819, was published with an orbit of 1144 days. The same speed measurements fit an orbit of about 986 days better, and the new Gaia positions independently give nearly the same answer. For five blue stragglers in the older cluster NGC 188, Gaia shows how each orbit is tilted, which gives the masses of the companions. They are what white dwarfs would have.

## Introduction
Milliman and co-workers (2014, arXiv:1408.0239) published an orbit of 1144 +/- 3 d for WOCS 1010, the bluest blue straggler they identified in NGC 6819. For NGC 188, Geller and co-workers (2009, AJ 137, 3743) published radial-velocity orbits of the blue stragglers, which give the mass of a companion only up to the tilt of the orbit. Gosnell and co-workers (2015, arXiv:1510.04290) looked for the companions in the far ultraviolet. They found a hot white dwarf beside WOCS 4348 and gave probabilities of a cooler one for WOCS 2679, 4581 and 4970.

## Methods
**WOCS 1010.** We refitted the 32 published velocities, 15 from the CfA telescopes and 17 from WIYN, with everything free. A search from 300 to 4000 d found two acceptable groups of periods. We used an error of 1.13 km/s for each velocity, which is their scatter about the best orbit. Separately, we averaged the Gaia DR4 positions within each visit and fitted a position, a straight motion, a parallax and an orbit. Last, we fitted both sets with one orbit.

**NGC 188.** We fitted the Gaia positions of each star with the published period and eccentricity held within their errors, and stepped the tilt with everything else free. The range quoted is where chi-square rises by less than 9. The companion mass follows from the tilt, the published size of the orbit and an assumed mass for the blue straggler. We took 1.5 suns. The full ranges cover 1.2 to 1.8 suns, the range of tilts and the published velocity errors.

## Results
For WOCS 1010 the chi-square values are:

| Period | Velocities | Positions | Both |
|---|---:|---:|---:|
| near 981 d | 26.0 | 32.2 | 60.6 |
| 1144 d | 49.7 | 99.8 | 206.5 |

The joint orbit has a period of 981 d (977 to 989 at 3 sigma), an eccentricity of 0.59, a tilt of 83 deg (69 to 95) and a velocity half-range of 5.96 km/s. In 300 sets of simulated velocities made with the published orbit and its scatter of 1.56 km/s, none preferred a period near 986 d as strongly as the real ones do. The Gaia visits split into odd and even halves each reject 1144 d.

Milliman and co-workers place WOCS 1010 on the track of a 2.4-sun star and expect that to be a lower limit. With 2.4 suns the companion has about 0.46 suns.

The five NGC 188 results are in the table above. With 1.2 suns for the blue straggler the companions have 0.47 to 0.54 suns, and with 1.8 suns 0.59 to 0.68. We tested the method on 16 simulated orbits for each star, placed at the real visit times. The average recovered tilt was within 3 deg of the true one, and the 3-sigma range held the true tilt every time.

## Discussion
The five NGC 188 masses are those of ordinary white dwarfs, in line with the ultraviolet detection at WOCS 4348 and with an origin by mass transfer. A faint normal star of the same mass would also fit these data. WOCS 5434 was left out of the ultraviolet analysis because it was too faint there. Two other blue stragglers in NGC 188, WOCS 4589 and WOCS 5350, gave tilts too uncertain to use.

For WOCS 1010 the velocities from either telescope alone do not decide the period. The result rests on the two together and on Gaia. We do not know why the 2014 fit settled on 1144 d. The star is also a known variable, and its cluster membership is 86 to 87 percent. Gaia followed all six stars for about 5 years, so it has seen between one and a half and three and a half turns of each orbit. A few new velocities of WOCS 1010 would test the shorter period directly.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
