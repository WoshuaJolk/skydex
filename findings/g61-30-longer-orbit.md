---
id: g61-30-longer-orbit
name: "G61-30: Gaia DR4 Positions Do Not Fit the Listed 2310-Day Orbit"
short_description: "Gaia DR4 positions fit a longer orbit for HD 113893, not the listed 2310 days; a later fit gives about 5600 days"
claim: "The spectroscopic orbit listed for G61-30 (HD 113893; Latham et al. 2002, period 2310.3 days, given there as preliminary) does not fit its Gaia DR4 along-scan positions (chi2 41023 for 62 points), while a longer orbit of 5288 days does (131), in a test whose rule was written before the positions were opened. The velocity elements were held fixed in that test, a 0.05 mas error floor was added and the companion was assumed to give no light; the test alone does not measure the period. A later, exploratory fit with the period free (published velocities, DR4 velocities and positions together) gives about 5600 days (1 sigma about 5560 to 5640), e about 0.929 and K about 8.0 km/s, chi2 140 for 136 points."
claim_type: audit
kind: correction
uat:
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
  - "Orbit determination"
moving: false
known_host: true
coords:
  ra_deg: 196.647624
  dec_deg: 11.044221
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "G 61-30"
  - "HD 113893"
  - "HIP 63977"
  - "Gaia DR4 3736177211679448704"
summary_rows:
  - label: "Test on DR4 positions"
    value: "chi2 131 against 41023"
    dim: "longer orbit against listed orbit, 62 points"
  - label: "Period, later exploratory fit"
    value: "about 5600 d"
    dim: "1 sigma about 5560 to 5640"
  - label: "Eccentricity and K"
    value: "0.929, 8.0 km/s"
    dim: "same exploratory fit"
  - label: "Companion mass"
    value: "0.28 to 0.32 Suns"
    dim: "inclination near 102 degrees; primary 0.96 to 1.02 Suns"
reproduce:
  command: "python3 findings/code/g61-30-longer-orbit/check.py"
  files:
    - path: findings/code/g61-30-longer-orbit/check.py
      label: "Recomputes the numbers (Python with numpy and scipy, under a minute)"
    - path: findings/code/g61-30-longer-orbit/RULE.md
      label: "The rule of the test and the control results"
    - path: findings/code/g61-30-longer-orbit/test.py
      label: "The test"
    - path: findings/code/g61-30-longer-orbit/control.py
      label: "Control run with made-up positions"
    - path: findings/code/g61-30-longer-orbit/free_period.py
      label: "Exploratory fit with the period free, with bootstrap"
    - path: findings/code/g61-30-longer-orbit/scan.py
      label: "Period scan"
    - path: findings/code/g61-30-longer-orbit/scan.csv
      label: "Scan results, 900 to 8950 days"
    - path: findings/code/g61-30-longer-orbit/acceleration.py
      label: "Comparison with the DR4 acceleration solution"
    - path: findings/code/g61-30-longer-orbit/orbit.py
      label: "Orbit and position model"
    - path: findings/code/g61-30-longer-orbit/orbits.json
      label: "The two sets of velocity elements used in the test"
    - path: findings/code/g61-30-longer-orbit/rules.json
      label: "Thresholds of the test"
    - path: findings/code/g61-30-longer-orbit/transits.csv
      label: "DR4 along-scan positions, one point per transit"
    - path: findings/code/g61-30-longer-orbit/velocities_old.csv
      label: "54 published velocities"
    - path: findings/code/g61-30-longer-orbit/velocities_dr4.csv
      label: "20 Gaia DR4 velocities"
  data_inputs: "Gaia DR4 epoch astrometry and epoch velocities (DataLink) for source 3736177211679448704; VizieR J/AJ/124/1144"
credit:
  observed_by: "ESA Gaia; the velocity survey of Carney, Latham and colleagues"
  measured_by: "ESA Gaia DPAC; Latham et al. (2002)"
  found_by: "Orbit of 2002 by Latham, Stefanik, Torres and colleagues. Test and refit by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4; Carney-Latham velocities"
  release: "Gaia DR4; VizieR J/AJ/124/1144"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "VizieR J/AJ/124/1144 (Latham et al. 2002, tables) and SB9 (B/sb9) as served by VizieR"
    - "SIMBAD paper list for HD 113893"
    - "arXiv and Zenodo name searches"
    - "Skydex index, and the text of the two entries on SB9 orbits"
  result: "SB9 lists one orbit, 2310.3 days from Latham et al. (2002), with no grade. We found no later orbit. The SIMBAD list was read by title; the papers in it were not all opened. The AJ article itself was not opened beyond its abstract. SBX, visual-orbit catalogues and ADS were not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/g61-30-longer-orbit/scan.csv", "x": "period_d", "y": ["chi2_all"], "line": ["chi2_velocities"], "log": "y"}
    mode: "scatter"
    x_label: "Period (days)"
    y_label: "chi2, velocities and positions"
    y_log: true
    series:
      - label: "chi2, velocities and positions"
        style: points
        points:
          [[2900, 445.2], [2920, 526.4], [2940, 600.6], [2960, 685.2], [2980, 797.6], [3000, 951.3], [3020, 1166.4], [4000, 894.8],
           [4020, 849.4], [4040, 836.5], [4060, 826.4], [4080, 812.8], [4100, 795.9], [4120, 777.1], [4140, 757.4], [4160, 737.5],
           [4180, 717.5], [4200, 697.8], [4220, 678.4], [4240, 659.6], [4260, 641.4], [4280, 623.8], [5500, 148.6], [5525, 145.3],
           [5550, 142.7], [5575, 140.9], [5600, 140.2], [5625, 140.8], [5650, 143.3], [5675, 148], [5700, 155.4], [5725, 166],
           [5750, 180.2], [5775, 198.6], [5800, 221.8], [5825, 250.8], [5850, 286.4], [5875, 329.8], [5900, 382.7], [5925, 446.9],
           [5950, 524.8], [5975, 619.9], [6000, 736.8], [6025, 881.9], [6050, 1065.5], [6075, 1309.4], [7700, 3276.1], [7750, 2505.3],
           [7950, 1378.9], [8000, 1372.6], [8050, 1353.8], [8100, 1316.3], [8150, 1271.9], [8200, 1226.6], [8250, 1183], [8300, 1141.9],
           [8350, 1103.8], [8400, 1068.6], [8450, 1036.1], [8500, 1006.2], [8550, 978.6], [8600, 953.1], [8650, 929.5], [8700, 907.7],
           [8750, 887.4], [8800, 868.5], [8850, 850.9], [8900, 834.5], [8950, 819.1]]
      - label: "chi2, velocities only"
        style: line
        points:
          [[900, 1742], [920, 2205], [940, 1891], [960, 1508], [980, 2146], [1000, 1566], [1020, 1905], [1040, 2258],
           [1060, 2041], [1080, 2723], [1100, 2232], [1120, 2187], [1140, 1820], [1160, 1471], [1180, 1494], [1200, 1638],
           [1220, 1613], [1240, 2343], [1260, 1178], [1280, 1867], [1300, 2244], [1320, 1835], [1340, 1520], [1360, 1513],
           [1380, 1545], [1400, 1756], [1420, 1835], [1440, 1547], [1460, 1312], [1480, 1061], [1500, 931], [1520, 799],
           [1540, 2093], [1560, 1459], [1580, 1186], [1600, 1800], [1620, 2330], [1640, 2068], [1660, 1700], [1680, 1251],
           [1700, 1008], [1720, 961], [1740, 989], [1760, 1398], [1780, 1207], [1800, 1271], [1820, 1418], [1840, 1218],
           [1860, 1489], [1880, 694], [1900, 606], [1920, 592], [1940, 617], [1960, 1277], [1980, 1151], [2000, 518],
           [2020, 427], [2040, 1044], [2060, 1766], [2080, 1166], [2100, 911], [2120, 1355], [2140, 1383], [2160, 2186],
           [2180, 1828], [2200, 1370], [2220, 1502], [2240, 1119], [2260, 1018], [2280, 875], [2300, 726], [2320, 648],
           [2340, 763], [2360, 872], [2380, 567], [2400, 903], [2420, 1234], [2440, 749], [2460, 496], [2480, 798],
           [2500, 523], [2520, 421], [2540, 369], [2560, 333], [2580, 279], [2600, 686], [2620, 671], [2640, 466],
           [2660, 383], [2680, 341], [2700, 319], [2720, 309], [2740, 308], [2760, 315], [2780, 330], [2800, 357],
           [2820, 403], [2840, 480], [2860, 579], [2880, 434], [2900, 216.6], [2920, 211.5], [2940, 222.7], [2960, 230.7],
           [2980, 236], [3000, 238.2], [3020, 236.3], [3040, 257], [3060, 1004], [3080, 1918], [3100, 1543], [3120, 1200],
           [3140, 1019], [3160, 953], [3180, 1319], [3200, 1708], [3220, 1535], [3240, 2247], [3260, 1825], [3280, 1983],
           [3300, 1636], [3320, 1660], [3340, 1701], [3360, 1168], [3380, 994], [3400, 900], [3420, 838], [3440, 793],
           [3460, 756], [3480, 724], [3500, 727], [3520, 1086], [3540, 949], [3560, 753], [3580, 658], [3600, 1104],
           [3620, 1422], [3640, 1173], [3660, 1007], [3680, 1019], [3700, 1198], [3720, 1191], [3740, 730], [3760, 477],
           [3780, 437], [3800, 423], [3820, 419], [3860, 424], [3880, 410], [3900, 858], [3920, 881], [3940, 830],
           [3960, 849], [3980, 429], [4000, 213.9], [4020, 192.4], [4040, 180.4], [4080, 159.5], [4120, 142.7], [4160, 129.4],
           [4180, 123.8], [4220, 114.3], [4260, 106.5], [4280, 103.2], [5500, 63], [5600, 64.1], [5700, 65.8], [5775, 67.6],
           [5900, 71.6], [5950, 72.9], [5975, 73], [6000, 72.2], [6025, 69.9], [6050, 66.2], [6075, 72.8], [6100, 298],
           [6150, 1598], [6200, 1473], [6250, 1076], [6300, 889], [6350, 1072], [6400, 1612], [6450, 1553], [6500, 1842],
           [6550, 1841], [6600, 1366], [6650, 1261], [6700, 1200], [6750, 975], [6800, 862], [6850, 788], [6950, 676],
           [7000, 653], [7050, 1042], [7100, 707], [7150, 501], [7200, 807], [7250, 1123], [7300, 708], [7350, 471],
           [7400, 460], [7450, 560], [7500, 385], [7550, 316], [7600, 278], [7650, 251], [7700, 219.8], [7750, 149.7],
           [7800, 445], [7850, 442], [7900, 271], [7950, 196.8], [8000, 158.2], [8050, 135.2], [8100, 120.4], [8150, 110.2],
           [8200, 103], [8250, 97.7], [8300, 93.7], [8350, 90.7], [8400, 88.4], [8450, 86.7], [8500, 85.3], [8550, 84.3],
           [8650, 82.9], [8800, 82], [8950, 81.9]]
---

## Plain-language summary
G61-30 is a Sun-like star that circles an unseen companion on a very stretched path. The listed orbit takes 6.3 years. Gaia has now measured how the star moved on the sky, and that motion does not fit the 6.3-year orbit. It fits a much longer one, of about 15 years.

## Methods
The 2002 orbit comes from 54 velocities spanning 5360 days; its authors put it among 15 preliminary solutions. A second set of elements, 5288 days, was fitted to those velocities and 20 Gaia DR4 velocities. The rule of the test was then written down, before the DR4 positions were opened: with the velocity elements of each orbit held fixed, fit position, proper motion, parallax, node and inclination to the 62 transit positions, and compare. A 0.05 mas floor is added to each position error and the companion is taken to be dark. A control with made-up positions gave no wrong answers in 200 trials per orbit.

## Results
**The test.** The listed orbit gives chi2 41023 and the longer one 131. The test shows which of these two the positions fit. It does not measure the period.

**Period left free (exploratory, made after the test).** Velocities and positions together give 5602 days, e 0.929, K 8.00 km/s, inclination 102 degrees and parallax 17.66 mas, with chi2 140 for 136 points. A bootstrap of 1000 resamples gives 16th and 84th percentiles of 5563 and 5638 days for the period, 0.928 and 0.933 for e, 7.8 and 8.2 km/s for K, and 96 and 108 degrees for inclination; the chi2 curve with errors scaled gives 5568 to 5632 days. Floors of 0 to 0.1 mas move the period from 5612 to 5587 days. A scan from 900 to 8950 days finds nothing close: more than 1000 days from 5600 the lowest chi2 is 445.

**The published velocities alone** already give chi2 42 near 5420 days (rms 0.51 km/s) against 119 near 2311 days (rms 0.81 km/s). The positions and DR4 velocities are not needed to see a difference, although the velocities alone allow a wider range of periods.

**Companion.** The mass function is 0.0150 Suns (0.0168 +- 0.0029 in 2002). For a primary of 1.02 Suns (Casagrande et al. 2011) or 0.96 Suns (Gaia DR4 FLAME) the companion has 0.30 or 0.29 Suns; the range over the bootstrap inclinations and both primaries is 0.28 to 0.32. A red dwarf of this mass would be several magnitudes fainter than the primary and a white dwarf fainter still, which agrees with the assumption of a dark companion. We cannot tell these apart.

**Gaia DR4 tables.** DR4 has no two-body orbit and no companion mass (nss_masses) for the star. It has an acceleration solution with a jerk term: parallax 17.667 +- 0.015 mas, acceleration (-0.619 +- 0.014, -1.344 +- 0.011) mas/yr2 and jerk (0.329 +- 0.033, 0.442 +- 0.023) mas/yr3 in RA and Dec. The same terms computed from the 5602-day orbit are (-0.625, -1.354) and (0.259, 0.447), within 2.1 of the DR4 errors, and its parallax is 17.666 mas in the same nine-term fit. The listed orbit gives (0.287, -2.163) and (-3.43, 4.74). The 5288-day elements of the test differ by up to 8 errors. This is a consistency check, not independent evidence, since the acceleration solution uses the same DR4 measurements.

## Limits
- The test compares two orbits with fixed velocity elements. The period of about 5600 days comes from a later fit that no rule covered.
- The longer elements used in the test had been fitted with the DR4 velocities; only the positions were unseen.
- The quoted interval is statistical. It depends on the error model: with no error floor chi2 rises to 256 for 136 points.
- DR4 covers about 1800 days, under a third of a 5600-day orbit. Only one closest passage, in 1998, has been observed, so the period rests on the shape of the orbit. Without the published velocities, a fit from one starting point gives a similar period but e 0.85 and K 4.1 km/s.
- The positions and DR4 velocities have not been tested against a model with a third body or a companion that gives light.
- The next closest passage of a 5600-day orbit falls in 2028 or 2029; velocities then would settle the period.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
