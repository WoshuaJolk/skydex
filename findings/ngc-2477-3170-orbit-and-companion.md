---
id: ngc-2477-3170-orbit-and-companion
name: "Red Giant 3170 in the Cluster NGC 2477: a 15.7-Year Orbit and a Companion of About 0.6 Suns"
short_description: "Gaia DR4 lengthens the orbit of a red giant in NGC 2477 from 5110 to about 5750 days and gives its tilt"
claim: "The red giant NGC 2477 MMU 3170 has an orbital period of about 5750 days (95 per cent of resamples: 5674 to 5773), against 5110 +- 132 days in the 2007 orbit. Sixteen published velocities, 26 Gaia DR4 velocities and 94 DR4 transit positions were fitted together. The rule was written before the positions were opened, and after a first, wider test on velocities had failed. Adding the positions makes 5110 days worse than 5728 by a further 174 in chi2. All the data together reject a period twice as long by 54. The positions also give the tilt, 59 degrees, and so a companion of about 0.63 Suns if the giant has 2.33 Suns and the companion gives no light."
claim_type: audit
kind: correction
uat:
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
  - "Open star clusters"
moving: false
coords:
  ra_deg: 118.188082
  dec_deg: -38.563911
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Cl* NGC 2477 MMU 3170"
  - "2MASS J07524513-3833501"
  - "TIC 131570448"
  - "Gaia DR4 5538865588144799488"
summary_rows:
  - label: "Period"
    value: "5748 d"
    dim: "middle 68 per cent of resamples 5718 to 5758; listed 5110 +- 132"
  - label: "Eccentricity and K"
    value: "0.50, 3.61 km/s"
    dim: "listed 0.53 and 3.47"
  - label: "Tilt"
    value: "59.3 deg"
    dim: "57.7 to 61.2; not known before"
  - label: "Companion mass"
    value: "0.63 Suns"
    dim: "0.56 to 0.69 (95 per cent) for a 2.33-Sun giant and a dark companion"
reproduce:
  command: "python3 findings/code/ngc-2477-3170-orbit-and-companion/check.py"
  files:
    - path: findings/code/ngc-2477-3170-orbit-and-companion/check.py
      label: "Recomputes the numbers (Python with numpy and scipy, under a minute)"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/RULE.md
      label: "The rule, what was known before it, and its result"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/model.py
      label: "Orbit, velocity and position model"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/scan.py
      label: "Period scan"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/scan.csv
      label: "Scan, 4500 to 14000 days"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/control.py
      label: "Control with made-up positions"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/control.csv
      label: "Control results, 60 sets"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/bootstrap.py
      label: "Resampling"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/bootstrap.csv
      label: "400 resamples"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/transits.csv
      label: "DR4 along-scan positions, one per transit"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/velocities_old.csv
      label: "16 published velocities"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/velocities_dr4.csv
      label: "26 Gaia DR4 velocities"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/velocities_check.csv
      label: "Two later velocities, not fitted"
    - path: findings/code/ngc-2477-3170-orbit-and-companion/README.md
      label: "File notes"
  data_inputs: "Gaia DR4 epoch astrometry and epoch velocities (DataLink) for source 5538865588144799488; VizieR J/A+A/485/303; for the check, III/283 and J/AJ/147/138"
credit:
  observed_by: "ESA Gaia; the CORAVEL cluster survey of Mermilliod, Mayor and Udry"
  measured_by: "ESA Gaia DPAC; Mermilliod et al. (2007, 2008)"
  found_by: "Binary and first orbit: Mermilliod, Andersen, Latham and Mayor (2007). New fit by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4; CORAVEL velocities"
  release: "Gaia DR4; VizieR J/A+A/485/303, J/A+A/473/829"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Gaia DR4 tables: nss_two_body_orbit, nss_multiple_orbits and their supplements, nss_masses and supplement, rvs_two_body_orbit, rv_constrained tables"
    - "SB9 (B/sb9) as served by VizieR, and the 2007 orbit table J/A+A/473/829"
    - "SIMBAD paper list; arXiv, Zenodo, DataCite and Crossref searches on the cluster and star names"
    - "Skydex index"
  result: "SB9 lists one orbit, that of 2007. DR4 has no orbit and no companion mass for this star in any table listed; it has an acceleration solution and a velocity trend. Van der Swaelmen et al. (2017) use the 2007 mass function. No later orbit was found. RAVE and Carlberg (2014) have one later velocity each. SIMBAD papers were read by title; ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ngc-2477-3170-orbit-and-companion/scan.csv", "x": "period_d", "y": ["chi2_all"], "line": ["chi2_velocities"], "log": "y"}
    mode: "scatter"
    x_label: "Period (days)"
    y_label: "chi2 (lower is better)"
    y_log: true
    series:
      - label: "chi2, velocities and positions"
        style: points
        points:
          [[4500, 455.7], [4600, 438.5], [4700, 427.2], [4800, 417.5], [4900, 412.7], [5000, 406.5], [5100, 395.8], [5110, 394.3],
           [5200, 357.4], [5300, 304], [5400, 243.7], [5500, 171.3], [5525, 151.4], [5550, 132.1], [5575, 114.7], [5600, 99.7],
           [5625, 86.7], [5650, 75.3], [5675, 65.5], [5700, 57.8], [5725, 53.2], [5728, 52.9], [5750, 51.9], [5775, 53.5],
           [5800, 57.6], [5825, 63.8], [5850, 71.5], [5875, 80.7], [5900, 90.9], [5925, 101.7], [5950, 112.7], [5975, 123.7],
           [6000, 134.8], [6200, 232.1], [6400, 317], [6600, 370.7], [6800, 407.8], [7000, 425.8], [7200, 434.7], [7400, 440.1],
           [7600, 444.1], [7800, 447.6], [8000, 450.8], [8200, 454.1], [8400, 457.5], [8600, 461], [8800, 464.7], [9000, 468.4],
           [9200, 472.1], [9400, 474.8], [9600, 493.5], [9800, 504.7], [10000, 483.7], [10200, 403.1], [10400, 364.4], [10600, 320],
           [10800, 271.9], [11000, 220], [11050, 206.2], [11100, 192], [11150, 177.5], [11200, 163], [11250, 149.4], [11300, 137.6],
           [11350, 127.8], [11400, 119.8], [11450, 113.5], [11500, 108.9], [11550, 106.3], [11600, 105.9], [11650, 107.6], [11700, 111],
           [11750, 115.7], [11800, 121.2], [11850, 127.2], [11900, 133.5], [11950, 139.9], [12000, 146.4], [12200, 171.9], [12400, 196],
           [12600, 217.3], [12800, 235.5], [13000, 251.1], [13200, 264.6], [13400, 276.4], [13600, 286.9], [13800, 296.3], [14000, 304.8]]
      - label: "chi2, velocities only"
        style: line
        points:
          [[4500, 257.6], [4600, 244.4], [4700, 232.6], [4800, 216.1], [4900, 213.9], [5000, 204.9], [5100, 194.1], [5200, 180.9],
           [5300, 159.7], [5400, 123.2], [5500, 78.7], [5525, 68.5], [5550, 59.1], [5575, 50.6], [5600, 43.1], [5625, 36.8],
           [5650, 31.8], [5675, 28.1], [5700, 25.9], [5725, 25.1], [5728, 25.1], [5750, 25.6], [5775, 27.3], [5800, 30],
           [5825, 33.8], [5875, 43.3], [5900, 48.7], [5925, 54.3], [5950, 59.8], [5975, 65.2], [6000, 70.6], [6200, 115.4],
           [6400, 161.6], [6600, 209.6], [6800, 233], [7000, 238.9], [7200, 239.9], [7800, 238.3], [8000, 238.5], [8400, 240.6],
           [8800, 244.7], [9000, 247.4], [9400, 254], [9600, 246.6], [9800, 233.6], [10000, 219.5], [10200, 203.4], [10400, 182.7],
           [10600, 153.8], [10800, 116.3], [11000, 78.9], [11100, 63.8], [11150, 57.7], [11200, 52.7], [11250, 48.8], [11300, 46.1],
           [11350, 44.4], [11400, 43.8], [11450, 44.1], [11500, 45.2], [11550, 46.9], [11600, 49], [11750, 56.6], [11850, 62.1],
           [12000, 71], [12200, 82.1], [12400, 89.8], [12600, 93.8], [12800, 96], [13000, 97.7], [13400, 101.7], [14000, 109]]
---

## Plain-language summary
NGC 2477 is a star cluster in the southern sky. One of its red giants moves to and fro because something circles it. In 2007 the trip was put at 14 years, from 16 speed measurements. Gaia has since measured the star's speed and also its path on the sky. Together they give 15.7 years. The path shows how the orbit is tilted, and that gives the weight of the hidden companion: about 0.6 times the Sun.

## Methods
**Data.** We used 16 velocities published by Mermilliod et al. (2008), from 1983 to 1997, 26 Gaia DR4 velocities, and the DR4 along-scan positions averaged to one per transit (94 transits, 2014 to 2020). Each velocity set has its own zero point.

**Why this star.** An earlier test asked whether 77 listed long orbits still fit once DR4 velocities are added. We had asked for at least five clear cases and found three, so that test failed. This star was one of the three, with 5728 days. It was held back because it has only 16 old velocities and because 13 per cent of resampled data sets went to about twice that period.

**The rule.** A new rule was then written for this star alone, to be scored with the positions, which the first test had not used. It was fixed before any position was loaded. It asks that the position part favour 5728 over 5110 days by 25 in chi2, that the full fit beat every period above 8000 days by 25, that the best period lie within 150 days of 5728, and that the positions fit to a chi2 of 2 per transit or better. DR4's summary acceleration row had been seen before, and was not compared with any orbit. Made-up positions at the real times and angles passed 19 of 20 times when the true period was 5728 days. They passed 0 of 20 times for 5110 and 0 of 20 for 11500.

**Errors.** As the rule says, 0.05 mas was added in quadrature to each position error. That value came from an earlier test of ours on [another star](https://github.com/dexes-org/skydex/pull/6549). The median error before this is 0.027 mas.

## Results
**All four parts of the rule passed, in one run.**

| | 0.05 mas added (the rule) | Errors as given |
|---|---|---|
| Added by the positions to 5110 against 5728 days | 173.6 | 312.7 |
| All data: twice the period worse by | 53.9 | 62.8 |
| Best period (days) | 5748 | 5747 |
| Position chi2 for 94 transits | 23.5 | 87.9 |

The added 0.05 mas was too much here. Without it the positions fit to their stated errors, 0.94 per transit, and both margins grow. The column with the added error decides.

**Orbit.** The fit gives e 0.503, K 3.61 km/s, argument of closest approach 251.9 degrees, node 271.4 degrees (where the giant moves away from us), tilt 59.3 degrees and a path of 1.92 au for the giant. The parallax is 0.645 mas. In 400 resamples of all three data sets, 95 per cent of the periods fall between 5674 and 5773 days. Two of the 400 prefer about twice the period. The published 5110 days is off by 4.8 of its quoted errors.

**What the positions do.** They cannot set a period alone: without velocities, any period from 4000 to 11500 days fits them about equally well (chi2 20.8 to 21.0). They decide because the velocities fix the shape and timing of the orbit at each trial period. Only near 5750 days does that orbit match the path.

**Two checks the rule did not ask for.** Two other velocities fall in the gap between our two sets and were not fitted: 4.40 +- 0.82 km/s from RAVE on 2011-03-24, and 5.0 +- 0.4 from Carlberg (2014) on 2012-01-30. Their zero points are not known, so we tried both of ours. The largest miss of the new orbit is 1.1 errors with one zero point and 2.0 with the other. For 5110 days it is 2.8 and 5.0, and for twice the period 4.3 and 7.3.

Once the orbit is taken out, the star moves by (-2.44, 0.89) mas/yr. The cluster's mean is (-2.43, 0.91) (Hunt & Reffert 2023), well inside its spread of 0.15. So the star moves with the cluster. DR4's own acceleration solution, which has no orbit, gives (-2.91, 1.00).

**Companion.** The mass function is 0.0181 Suns. Van der Swaelmen et al. (2017) give this giant 2.33 Suns, in line with turn-off masses of 2.1 to 2.3 in two other studies of the cluster (arXiv:2303.12205, arXiv:1608.08398). The companion then has 0.63 Suns. Giants of 2.1 and 2.5 Suns would give 0.59 and 0.66. A cool dwarf or a white dwarf of this mass is far fainter than the giant, which agrees with the assumption of no light. These data do not tell the two apart.

## Limits
- No data set covers a whole orbit. The old velocities span 14 years and the DR4 data five.
- The tilt and the companion mass rest on the positions of one instrument over five years, a third of the orbit.
- Gaia DR4 lists a tentative parallax bias of -0.064 mas for this star. We did not correct for it. Allowing for it gives a tilt of 61.7 degrees and 0.61 Suns, and a period of 5751 days.
- The companion mass assumes one dark companion. Light from it, or a third body, was not modelled.
- The rule was written after the first test had pointed at about 5728 days. Only the positions were new. Their file was on disk, unread except for times, angles and errors, when the rule was saved.

## Sources
- Mermilliod et al. 2007, A&A 473, 829 (orbit) and 2008, A&A 485, 303 (velocities), tables from VizieR
- Van der Swaelmen et al. 2017, A&A 597, A68 (arXiv:1608.04949)
- RAVE DR6 (VizieR III/283) and Carlberg 2014, AJ 147, 138 (J/AJ/147/138), one velocity each
- Hunt & Reffert 2023, A&A 673, A114, table from VizieR

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
