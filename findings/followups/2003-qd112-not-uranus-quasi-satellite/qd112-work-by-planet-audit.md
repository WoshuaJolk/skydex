---
parent: 2003-qd112-not-uranus-quasi-satellite
id: qd112-work-by-planet-audit
title: "2003 QD112: independent rerun confirms Uranus is not the cause; Jupiter supplies over a third of the push"
kind: follow-up
author: jobiweiss (@jobiweiss)
date: 2026-12-29
summary: "DE421, own clones, two integrators: the turn survives with Uranus massless in 201/201 clones and never without Saturn. Work by planet: Saturn 59%, Jupiter 36%, Uranus 8%, Neptune -3%. The Jupiter-massless 0/101 depends on setup."
reproduce:
  command: python3 findings/followups/2003-qd112-not-uranus-quasi-satellite/code/qd112-work-by-planet-audit/audit.py .
  files:
    - path: findings/followups/2003-qd112-not-uranus-quasi-satellite/code/qd112-work-by-planet-audit/angle.csv
      label: The numbers in the chart
    - path: findings/followups/2003-qd112-not-uranus-quasi-satellite/code/qd112-work-by-planet-audit/audit.py
      label: Standalone audit script
    - path: findings/followups/2003-qd112-not-uranus-quasi-satellite/code/qd112-work-by-planet-audit/results.txt
      label: Full output of the run quoted here
  data_inputs: "JPL SBDB elements and covariance for 2003 QD112 (solution 2021-04-14) and elements for 2007 RW10; JPL DE421 via skyfield-data"
evidence:
  - label: Uranus massless
    value: turn in 201/201 clones, median -48.3 deg (full mass -47.6 deg)
  - label: Saturn massless
    value: turn in 0/201 clones; also 0/201 at 0.25 and 0.5 Saturn masses
  - label: Change of a over 1430 yr, by planet
    value: Saturn 59%, Jupiter 36%, Uranus 8%, Neptune -3%
  - label: Jupiter massless
    value: 201/201, 0/201 or 43/201 depending on start epoch and frame
viewer_data:
  plot:
    made_from: {"file": "findings/followups/2003-qd112-not-uranus-quasi-satellite/code/qd112-work-by-planet-audit/angle.csv", "x": "years_from_2004", "line": ["all_planets", "uranus_massless", "saturn_massless", "jupiter_massless"]}
    mode: "scatter"
    x_label: "Years from 2004"
    y_label: "Longitude minus Uranus (deg, 165-yr mean)"
    series:
      - label: "All planets"
        style: line
        points:
          [[-1500, 96], [-1480, 94.7], [-1460, 93.2], [-1440, 91.4], [-1420, 89.2], [-1260, 71], [-1220, 66.1], [-1200, 63.5],
           [-1180, 60.7], [-1160, 57.8], [-1140, 54.6], [-1060, 41.1], [-1000, 31.1], [-900, 15.3], [-820, 2.3], [-800, -0.8],
           [-760, -6.8], [-740, -9.6], [-720, -12.2], [-700, -14.7], [-680, -17], [-640, -21.4], [-620, -23.4], [-580, -27.4],
           [-540, -31.2], [-480, -36.5], [-440, -39.9], [-400, -43.1], [-380, -44.4], [-360, -45.6], [-340, -46.5], [-320, -47.2],
           [-300, -47.5], [-280, -47.5], [-260, -47], [-240, -46.1], [-220, -45.1], [-200, -43.9], [-120, -38.4], [-80, -35.9],
           [-60, -34.8], [-40, -33.9], [-20, -33.1], [0, -32.5]]
      - label: "Uranus massless"
        style: line
        points:
          [[-1500, 93.3], [-1480, 92.1], [-1460, 90.6], [-1440, 88.8], [-1420, 86.8], [-1260, 69.5], [-1220, 64.9], [-1180, 60],
           [-1160, 57.3], [-1140, 54.5], [-1120, 51.4], [-960, 26.6], [-900, 16.9], [-840, 6.5], [-800, 0], [-760, -6.1],
           [-740, -8.9], [-720, -11.5], [-700, -13.9], [-660, -18.4], [-600, -24.6], [-540, -30.5], [-500, -34.3], [-400, -43.3],
           [-380, -44.8], [-360, -46.1], [-340, -47.1], [-320, -47.9], [-300, -48.2], [-280, -48.2], [-260, -47.7], [-240, -46.7],
           [-220, -45.6], [-200, -44.4], [-140, -39.9], [-120, -38.5], [-80, -36], [-60, -34.9], [-40, -33.9], [-20, -33.1],
           [0, -32.5]]
      - label: "Saturn massless"
        style: line
        points:
          [[-1500, -105.4], [-1460, -104.9], [-1420, -104.2], [-1340, -102.5], [-1300, -101.6], [-1260, -100.4], [-1220, -99.1], [-1180, -97.5],
           [-1160, -96.5], [-1120, -94.5], [-1100, -93.4], [-1060, -91.1], [-1020, -88.5], [-980, -85.7], [-940, -82.7], [-840, -75],
           [-800, -72], [-780, -70.5], [-740, -67.8], [-720, -66.6], [-700, -65.4], [-680, -64.3], [-660, -63.3], [-640, -62.4],
           [-600, -60.8], [-560, -59.5], [-540, -58.9], [-460, -56.6], [-400, -54.7], [-360, -53.2], [-320, -51.5], [-280, -49.6],
           [-260, -48.5], [-220, -46.2], [-200, -45], [-160, -42.4], [-80, -36.9], [-60, -35.6], [-40, -34.5], [-20, -33.6],
           [0, -32.8]]
      - label: "Jupiter massless"
        style: line
        points:
          [[-1500, -25.4], [-1460, -25.4], [-1420, -25.2], [-1400, -25.3], [-1380, -25.7], [-1360, -26.3], [-1340, -27.2], [-1320, -28.4],
           [-1300, -30], [-1280, -31.8], [-1260, -34], [-1240, -36.2], [-1220, -38.3], [-1200, -40.2], [-1180, -42], [-1160, -43.5],
           [-1140, -44.9], [-1120, -46.2], [-1100, -47.4], [-1060, -49.7], [-1040, -50.9], [-1000, -53.3], [-900, -59.8], [-880, -61],
           [-860, -62.1], [-840, -63.2], [-820, -64.3], [-800, -65.2], [-780, -66.2], [-760, -67], [-740, -67.8], [-720, -68.5],
           [-700, -68.9], [-680, -69.1], [-660, -69.1], [-640, -68.8], [-620, -68.3], [-600, -67.5], [-580, -66.4], [-520, -62.6],
           [-460, -58.7], [-400, -54.6], [-360, -51.8], [-320, -48.9], [-300, -47.5], [-280, -46.1], [-260, -44.9], [-240, -43.6],
           [-220, -42.4], [-200, -41.3], [-180, -40.2], [-140, -38.2], [-100, -36.2], [-80, -35.2], [-60, -34.4], [-40, -33.6],
           [-20, -33], [0, -32.4]]
---

## Findings

This is a rerun of @ncvedi's result for 2003 QD112 with separate code. **The main conclusion holds: Uranus does not cause the turning point.** One supporting number, the Jupiter control, is less firm than it looks.

**What differs from the parent.** DE421 instead of DE440s; start at the JPL covariance epoch (JD 2453010.5) instead of JD 2461200.5; a new draw of 200 clones plus the nominal orbit; IAS15, with a Bulirsch-Stoer check of the nominal orbit (same turn). The inner planets are added to the Sun. Carried to JD 2461200.5, the nominal orbit has a = 19.05694 au, against JPL's 19.05659 ± 0.00285 au. Times below count from 2004.0. A "turn" is an extremum of the 165-yr running mean of the angle within the past 1430 yr, with at least 3° of change on both sides. This is my definition, not the parent's test.

**Planet masses (nominal + 200 clones)**
- All planets: turn in 201/201, median −295 yr, −47.6°. Uranus massless: 201/201, −295 yr, −48.3°.
- Saturn massless, or at 0.25 or 0.5 of its mass: 0/201. At 0.75 and 1.25: 201/201.

**Uranus moved along its orbit (nominal orbit, 36 positions, 10° apart).** The turn appears at 27 positions, always between −250 and −295 yr, wherever Uranus is. With Uranus massless it appears at 28. At the other positions the early change of angle is below the 3° threshold with or without Uranus's mass. The two runs differ by a median of 2.3° at most over 1430 yr, but by 6° to 76° at six positions, so Uranus can matter after the turn when it is placed elsewhere. At its real position the largest difference is 2.5°.

**Work done by each planet.** This needs no planet removed. Summing the direct and indirect pull along the unchanged nominal trajectory gives the change in heliocentric a going back 1430 yr: +0.542 au in total, of which Saturn +0.319 (59%), Jupiter +0.195 (36%), Uranus +0.046 (8%) and Neptune −0.017 (−3%). Between −250 and −450 yr, around the Saturn pass (1.41 au at −334 yr), Saturn gives 58%, Jupiter 38% and Uranus 4%. Saturn leads, but "Saturn drives the signal" leaves out a large Jupiter share.

**The Jupiter-massless control depends on the setup.** The parent reports 0/101. I get:
- 201/201 (median −675 yr, −69°) with Jupiter removed at the covariance epoch, heliocentric state kept;
- 0/201 with Jupiter removed at JD 2461200.5, heliocentric state kept;
- 43/201 with Jupiter removed at JD 2461200.5, barycentric states kept.

Removing Jupiter changes the starting orbit itself, so this count should not be used as evidence for or against Jupiter's role. The same two variants at JD 2461200.5 leave the other controls unchanged: Saturn massless 0/201 and Uranus massless 201/201 in both.

**Positive control.** 2007 RW10, the known Neptune quasi-satellite, nominal orbit, 8 kyr back: the angle stays between −30° and +27°. With Neptune massless it drifts from 10° to 157°. With Saturn massless it stays between −28° and +26°.

**Limits.** The work budget, the Uranus displacement and the positive control use nominal orbits only. The arc ends in 2007 and non-gravitational forces are not modeled, although the object was active. Both analyses use the same JPL orbit, so an error there would affect both. I did not check the parent's 276-object census, 2020 PG3, 2012 DS85 or 2010 KR59. The analysis and text were AI-assisted.

Credit for the finding, and for the idea of the massless-planet control, goes to @ncvedi.
