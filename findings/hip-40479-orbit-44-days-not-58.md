---
id: hip-40479-orbit-44-days-not-58
name: "Binary Star HIP 40479 Has a Period of 43.67 Days; the SB9 Catalogue Lists 58.2"
short_description: "A HARPS spectrum and older velocities support Gaia's 43.67-day orbit of HIP 40479 over the 58.2 days listed in SB9"
claim: "The orbital period of the binary star HIP 40479 (HD 69151) is 43.67 days. Gaia DR3 and DR4 already publish this period. The SB9 catalogue lists 58.206, based on 14 velocities published in 2018, which both periods fit. This entry tests the two with data from outside Gaia. A HARPS spectrum of 2015 gives -55.20 km/s, where the Gaia orbit says -55.16 and the listed orbit -59.68. Thirteen of the 14 older velocities, read from the published figure, fit the Gaia orbit with a scatter of 0.75 km/s, and none of 2,000 shuffled sets does as well. The DR4 positions alone, scanned over all periods, also pick 43.68 days."
claim_type: audit
kind: correction
uat:
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
moving: false
coords:
  ra_deg: 123.972314
  dec_deg: 2.457066
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HIP 40479"
  - "HD 69151"
  - "TIC 455137251"
  - "Gaia DR4 3090408984437826944"
summary_rows:
  - label: "Period"
    value: "43.674 +- 0.003 d"
    dim: "all data together; listed 58.206 +- 0.010, DR4 43.671 +- 0.003"
  - label: "Older velocities"
    value: "0.75 km/s scatter"
    dim: "13 points from the 2018 figure against the Gaia orbit; 0 of 2,000 shuffles as good"
  - label: "HARPS, 20 Nov 2015"
    value: "-55.20 km/s"
    dim: "Gaia orbit -55.16, listed orbit -59.68"
  - label: "Positions alone"
    value: "43.68 d"
    dim: "chi2 19 for 47 transits; best separate period 1695"
reproduce:
  command: "python3 findings/code/hip-40479-orbit-44-days-not-58/check.py"
  files:
    - path: findings/code/hip-40479-orbit-44-days-not-58/check.py
      label: "Recomputes the numbers (Python with numpy and scipy, about a minute)"
    - path: findings/code/hip-40479-orbit-44-days-not-58/RULE.md
      label: "The rule and its result"
    - path: findings/code/hip-40479-orbit-44-days-not-58/model.py
      label: "Orbit models and tests"
    - path: findings/code/hip-40479-orbit-44-days-not-58/scan.py
      label: "Free period scan of the positions"
    - path: findings/code/hip-40479-orbit-44-days-not-58/scan.csv
      label: "Scan result, four stars"
    - path: findings/code/hip-40479-orbit-44-days-not-58/curve.csv
      label: "Data of the chart"
    - path: findings/code/hip-40479-orbit-44-days-not-58/figure_points.csv
      label: "Points read from the 2018 figure, six stars"
    - path: findings/code/hip-40479-orbit-44-days-not-58/orbits_2018.csv
      label: "Orbits of the 2018 paper"
    - path: findings/code/hip-40479-orbit-44-days-not-58/controls_dr4.csv
      label: "DR4 orbits of the control stars"
    - path: findings/code/hip-40479-orbit-44-days-not-58/transits.csv
      label: "DR4 along-scan positions, four stars"
    - path: findings/code/hip-40479-orbit-44-days-not-58/velocities_dr4.csv
      label: "DR4 velocities, three stars"
    - path: findings/code/hip-40479-orbit-44-days-not-58/harps_lines.csv
      label: "HARPS line velocities"
    - path: findings/code/hip-40479-orbit-44-days-not-58/README.md
      label: "File notes"
  data_inputs: "Gaia DR4 epoch astrometry and epoch velocities (DataLink) for four stars; source files of arXiv:1712.06389; ESO archive spectrum ADP.2015-11-21T02:00:23.267"
credit:
  observed_by: "ESA Gaia; Gorynya and Tokovinin (Simeis); HARPS programme 096.D-0402"
  measured_by: "ESA Gaia DPAC; Gorynya and Tokovinin (2018); HARPS lines measured here"
  found_by: "Binary and first orbit: Gorynya and Tokovinin (2018). Period of 43.67 d: Gaia DR3 and DR4. Test against older data by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4; Simeis velocities; HARPS"
  release: "Gaia DR4; arXiv:1712.06389"
  usage_rules: "Public data. Gaia data ESA/Gaia/DPAC. Based on data obtained from the ESO Science Archive Facility."
known_check:
  date: "2027-01-01"
  sources:
    - "Gaia DR3 and DR4 orbit tables"
    - "SB9 (B/sb9) as served by VizieR"
    - "SIMBAD paper list; arXiv and Zenodo searches on both star names"
    - "HARPS velocity bank J/A+A/683/A125"
    - "Skydex index"
  result: "Gaia DR3 and DR4 publish 43.67 d. SB9 has one orbit, 58.206 d. No paper or record was found that compares the two or tests them with other data. HIP 1063: three later papers on its orbit could not be opened. The HARPS bank leaves this star's velocity empty. SIMBAD papers were read by title; ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hip-40479-orbit-44-days-not-58/curve.csv", "x": "orbit_phase", "y": ["older_2018_paper", "gaia_dr4", "harps"], "line": ["orbit_43.67_d"]}
    mode: "scatter"
    x_label: "Phase of the 43.67-day orbit"
    y_label: "Velocity (km/s)"
    series:
      - label: "Older velocities (2018 paper)"
        style: points
        points:
          [[0.0033, -50.69], [0.0982, -40.04], [0.1018, -41.39], [0.1051, -42.21], [0.1349, -37.98], [0.3409, -30.06], [0.478, -33.71], [0.5969, -40.29],
           [0.6068, -41.52], [0.6613, -45.36], [0.7707, -55.21], [0.8898, -57.37], [0.952, -54.26], [0.9744, -52.39]]
      - label: "Gaia DR4"
        style: points
        points:
          [[0.0113, -49.9], [0.0125, -49.78], [0.0598, -45.73], [0.0755, -44.05], [0.0772, -43.6], [0.0942, -42.25], [0.1789, -34.72], [0.2704, -30.49],
           [0.283, -29.83], [0.3061, -29.87], [0.3604, -30.04], [0.4463, -32.27], [0.4734, -33.88], [0.4751, -33.09], [0.5091, -35.18], [0.5108, -35.44],
           [0.5602, -38.46], [0.599, -40.92], [0.762, -52.28], [0.7637, -52.23], [0.774, -52.7], [0.883, -56.18], [0.9081, -55.88], [0.9741, -52.69]]
      - label: "HARPS 2015"
        style: points
        points:
          [[0.9289, -55.2]]
      - label: "Orbit, 43.67 d"
        style: line
        points:
          [[0, -50.93], [0.025, -48.78], [0.05, -46.43], [0.1, -41.53], [0.125, -39.19], [0.15, -37.02], [0.175, -35.1], [0.2, -33.45],
           [0.225, -32.1], [0.25, -31.06], [0.275, -30.32], [0.3, -29.87], [0.325, -29.71], [0.35, -29.8], [0.375, -30.14], [0.4, -30.7],
           [0.425, -31.47], [0.45, -32.42], [0.475, -33.54], [0.5, -34.81], [0.525, -36.22], [0.55, -37.74], [0.575, -39.36], [0.6, -41.05],
           [0.625, -42.81], [0.675, -46.39], [0.7, -48.16], [0.725, -49.86], [0.75, -51.46], [0.775, -52.9], [0.8, -54.14], [0.825, -55.11],
           [0.85, -55.76], [0.875, -56.03], [0.9, -55.89], [0.925, -55.29], [0.95, -54.25], [0.975, -52.78], [1, -50.93]]
---

## Plain-language summary
HIP 40479 is a star a little heavier than the Sun, about 200 light years away. A fainter star circles it. The SB9 catalogue of binary orbits lists one round trip as 58 days. The Gaia spacecraft later found 44 days. We asked whether measurements made outside Gaia can tell the two apart. They can. A spectrum taken in Chile in 2015 shows the speed that the 44-day orbit predicts, and the velocities behind the listed value fit that orbit too.

## Methods
**Where this came from.** We compared the periods in the SB9 catalogue with Gaia DR4. Of 584 stars for which DR4 has two agreeing periods, SB9 matches for 92 per cent. Seven stars had clearly different periods. This entry follows up all seven.

**Older velocities.** The listed orbit rests on velocities by Gorynya and Tokovinin (2018), taken between 2012 and 2017. Their table could not be reached (the journal page refuses automated access). The source files at arXiv hold the figures as vector drawings, so each point can be read as a velocity and a phase of the 58.2-day orbit. The date is then known except for the number of cycles. Under the Gaia orbit this leaves three possible places for each point, and the test takes the best one inside the paper's dates.

**HARPS.** One public spectrum exists, taken on 2015-11-20. We measured 21 iron, calcium and nickel lines at their lowest points.

**Gaia.** DR4 velocities (24) and positions (47 transits) were fitted together for the orbit that the older data are tested against. An error of 0.05 mas was added to each position.

**The rule** was saved before any comparison (RULE.md). As a control, four stars of the same paper whose periods agree with DR4 went through the same steps first. Their points scatter by 0.42 to 0.80 km/s about the DR4 orbits, within the limit of 1.2.

## Results
**HIP 40479 passes every part.**

| Test | 43.67 d | 58.21 d |
|---|---|---|
| HARPS, -55.20 +- 0.02 km/s | predicts -55.16 | predicts -59.68 |
| 24 DR4 velocities, chi2 | 9.5 | 18,628 |
| 47 DR4 transits, positions alone, chi2 | 19 | 3,183 |
| 13 older velocities, scatter | 0.75 km/s | 0.80 km/s (the paper's fit) |

The older velocities fit both periods: in about 175 days there are three turns at 58.2 days and four at 43.67. Alone they cannot choose. Still, they are a real test of the Gaia orbit. None of 2,000 shuffled sets reaches 0.75 km/s (the best has 0.88), and moving the orbit in time by more than 0.8 days spoils the fit.

HARPS does choose. Refitting a 58.2-day orbit to the older velocities and the HARPS value together, with HARPS on Gaia's zero point, raises its chi2 from 18 to 35, and the DR4 velocities rule it out.

A scan of about 6,000 periods from 2.5 to 1,500 days, with the positions alone, also picks 43.68 days. The next separate period has a chi2 of 1,695. This scan was added after the rule.

All three sets together give a period of 43.674 +- 0.003 days, eccentricity 0.104 and K 13.19 km/s.

**The other six.**

| Star | Listed (d) | DR4 (d) | Outcome |
|---|---|---|---|
| HIP 43004 | 70.69 | 117.68 | Older velocities fail the rule: 106 of 2,000 shuffles fit as well. Gaia's velocities, and its positions alone, both give 117.7. The listed orbit was published as provisional. |
| HIP 1063 | 11.2153 | 15.977 | DR4 velocities and positions each give 15.98. Later papers on its orbit could not be opened and may already give this period. |
| HIP 113770 | 5.2146 | 3.2298 | DR4 velocities of both stars give 3.23. DR4 also lists a position orbit of 3.229 d, but our scan of the positions picks no period. |
| HIP 67669 (component B) | 17.428 | 73.13 | DR4 velocities and positions agree (table values only). |
| HIP 32797 | 1256 | 1128 | No error. The 1256-day orbit belongs to the other star of the pair. The right one is listed with 1132. |
| BD+45 741 | 1021.3 | 940 +- 9 | Open. The listed orbit allows for a third, outer body and DR4's does not. |

For HIP 43004, HIP 113770 and HIP 67669 the evidence for the DR4 period comes from Gaia alone, and DR4 has already published it.

## Limits
- The older velocities test the Gaia orbit, not its period in general. At most other trial periods each point has more possible dates, and many such orbits fit as well.
- The older velocities were read from a figure, to about 0.05 km/s, and their dates depend on the best-place choice. The shuffles make the same choice.
- One of the 14 older points is drawn as having low weight. It misses the Gaia orbit by 2.5 km/s and was left out of the scatter, as in the rule.
- The older velocities lie 0.86 km/s below the Gaia zero point. For the four control stars this offset runs from -0.6 to +0.2.
- The error of the HARPS velocity is the scatter between lines. Another set of 21 iron lines gives -55.15. Moved to Gaia's zero point, the listed orbit predicts about -58.8, still 3.6 km/s away.

## Sources
- Gorynya & Tokovinin 2018, MNRAS 475, 1375 (arXiv:1712.06389), text and figure files
- SB9, Pourbaix et al. 2004, A&A 424, 727, as served by VizieR
- Gaia DR3 and DR4 orbit tables and DR4 epoch data
- HARPS spectrum ADP.2015-11-21T02:00:23.267, ESO Science Archive

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
