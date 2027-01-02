---
id: favia-2015-runaway-m-dwarfs-gaia-dr4
name: "Gaia DR4 Finds 18 of 20 Listed Runaway M Dwarfs Slower Than 400 km/s"
short_description: "Measured distances put 18 of 20 candidate runaway red dwarfs below the speed cut of their 2015 list"
claim: "Favia, West and Theissen (2015) listed 20 M dwarfs as runaway candidates, moving faster than 400 km/s in the frame of the Galaxy, with distances estimated from colour because none had been measured. With Gaia DR4 distances and proper motions and the radial velocities of that paper, 18 move slower than 400 km/s and 2 move at 404 and 416 km/s, each with an error of 8 km/s. The median speed is 280 km/s and none reaches the escape speed near the Sun (550 ± 50 km/s in the paper). Colour distances from the same catalogue are right on average; choosing stars for high speed picks those whose distance came out too large. The star listed at 659 km/s, which the authors named for a test with Gaia, moves at 319 km/s."
claim_type: audit
kind: catalogue-test
batch_count: 20
uat:
  - "M dwarf stars"
  - "Runaway stars"
  - "Stellar kinematics"
  - "Proper motions"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "SDSS J003012.87-184446.9"
  - "SDSS J121441.21+414924.8"
  - "SDSS J224403.71+231532.4"
summary_rows:
  - label: "Above 400 km/s"
    value: "2 of 20"
    dim: "20 of 20 with the 2015 numbers, by our code; neither of the 2 is above by twice its error"
  - label: "Fastest"
    value: "416 ± 8 km/s"
    dim: "escape speed near the Sun 550 ± 50 km/s, as quoted in the 2015 paper"
  - label: "Median speed"
    value: "280 km/s"
    dim: "range 103 to 416"
  - label: "Distance, Gaia over 2015"
    value: "0.59 median"
    dim: "0.40 to 1.16"
reproduce:
  command: "python3 findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/check.py"
  files:
    - path: findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/listed.csv
      label: "The 20 stars: 2015 values and Gaia DR4 and DR3 values"
    - path: findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/control.csv
      label: "310 M dwarfs that pass the same numerical cut but are not on the list"
    - path: findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/random.csv
      label: "1,500 random M dwarfs of the parent catalogue, not chosen by speed"
    - path: findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/check.py
      label: "Recomputes the speeds and counts (Python with numpy, under a minute)"
  data_inputs: "Tables of Favia et al. (2015), VizieR J/ApJ/813/26; SDSS DR7 M dwarf catalogue of West et al. (2011), VizieR J/AJ/141/97, for the comparison and random stars; Gaia DR4 and DR3 source tables (ESA Gaia archive)"
credit:
  observed_by: "ESA Gaia and the Sloan Digital Sky Survey"
  measured_by: "ESA Gaia DPAC; radial velocities from Favia et al. (2015)"
  found_by: "The 20 candidates are by Favia, West and Theissen (2015). Rescoring by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Favia et al. (2015), arXiv:1509.01591 (one version; no correction listed by Crossref)"
    - "Ten citing works listed by Semantic Scholar; Boubert et al. (2018, arXiv:1804.10179), Kiman et al. (2019, arXiv:1904.05911), Li et al. (2020, arXiv:2011.10206), Scholz et al. (2018, arXiv:1808.01793) and arXiv:1806.10167 searched as text"
    - "SIMBAD paper lists of the 20 stars"
    - "Zenodo, arXiv, web search and the Skydex index, 2027-01-01"
  result: "We found no earlier rescoring of the list with measured distances. Scholz et al. (2018) placed one of the stars, RdM 10, among subdwarfs with its Gaia DR2 parallax. Boubert et al. (2018) found with Gaia DR2 that nearly all earlier candidates for unbound cool stars are bound; this list is not named in their text. The 20 stars have had Gaia parallaxes since 2018, and Gaia DR3 gives the same outcome as DR4, 2 of 20 above 400 km/s, so the count could have been made from DR3."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/favia-2015-runaway-m-dwarfs-gaia-dr4/chart.csv", "x": "speed_2015", "y": ["speed_dr4"], "line": ["limit"]}
    mode: "scatter"
    x_label: "Speed with 2015 distance (km/s)"
    y_label: "Speed with Gaia DR4 (km/s)"
    series:
      - label: "Speed with Gaia DR4 (km/s)"
        style: points
        points:
          [[400.2, 324.1], [412.5, 193.1], [417.3, 346.2], [418.9, 128.3], [424.4, 293.3], [427.2, 254], [434.9, 226.1], [438.3, 291],
           [454.6, 250.2], [462.1, 251.5], [479, 103.3], [487.2, 211.6], [490.8, 351.1], [515, 259.3], [539.9, 404], [543.1, 290.9],
           [548.1, 415.5], [571.5, 335.7], [594.9, 269.8], [658.5, 318.7]]
      - label: "Cut of 400 km/s"
        style: line
        points:
          [[400.2, 400], [658.5, 400]]
---

## Plain-language summary
In 2015 astronomers picked 20 small red stars that seemed to be racing through the Galaxy, perhaps flung out by a supernova or by the black hole at the centre. No measured distances existed, so each was judged from the star's colour. That works well on average, but a star judged too far away also seems too fast, and a search for fast stars collects those. Gaia has now measured the distances, the test the authors themselves proposed. Most of the stars are closer than thought, and so slower. Two are still just above the line the authors drew.

## Methods
The speed is the one in the 2015 paper: the star's motion in the frame of the Galaxy, from its radial velocity, proper motion and distance, with the Sun's motion (11.1, 12.24, 7.25) km/s added to a rotation of 250 km/s. With the 2015 numbers our code returns all 20 above 400 km/s, with a median difference of 0.03 per cent from the printed speeds.

For the new speeds we took parallax and proper motion from Gaia DR4 and kept the paper's radial velocities. All 20 have parallaxes with errors of 0.03 to 0.09 mas, RUWE no higher than 1.07, and no second Gaia source within 4 arcseconds. Errors come from random draws of parallax, motion and radial velocity. The pass rules were written before any DR4 value was read: at least 19 of 20 reproduced, and at least 18 of 20 testable. Gaia DR2 or DR3 parallaxes of some of these stars had been seen when the rules were written.

## Results

| Star | 2015 speed | DR4 speed | DR4 distance |
|---|---|---|---|
| RdM 1 | 659 | 319 ± 7 | 427 pc |
| RdM 2 | 595 | 270 ± 7 | 383 pc |
| RdM 8 | 540 | 404 ± 8 | 197 pc |
| RdM 17 | 548 | 416 ± 8 | 296 pc |

Speeds are in km/s; all 20 are in the file. RdM 1 is the star the authors put forward as possibly unbound, and they wrote that Gaia should settle it. The paper gives errors of 23 to 253 km/s on its speeds. For 17 of the 20, the listed speed is within one such error of 400 km/s.

Distance explains most of the change. For 17 of the 18 stars that fall below 400 km/s, the measured distance alone does it, with the old proper motion. The other, RdM 12, is farther than estimated, and it falls because its proper motion is 21 mas per year in DR4 against 55 in the list.

**Why the distances ran high for these stars.** We took 1,500 random M dwarfs from the parent catalogue with the same quality cuts but no cut on speed. For the 1,275 with a usable DR4 solution (RUWE at most 1.4, parallax above 5 times its error), the DR4 distance is 1.04 times the catalogue one in the median, with a scatter of 26 per cent. The paper states the same 26 per cent for its own distances. So the method has no large bias.

The selection makes the difference. We gave random stars of normal metallicity their DR4 speeds, redrew their distances with a scatter of 26 per cent, and picked those above 400 km/s. Their true distance is 0.63 of the estimate in the median, close to the 0.59 of the listed stars.

**The same cut on the whole catalogue.** The numerical cut (speed above 400 km/s, good photometry and proper motion, no white dwarf companion flagged, distance under 1 kpc) returns 310 stars besides the 20. Of 258 usable in DR4, 23 are above 400 km/s. This is not a like-for-like comparison: the catalogue distances carry no correction for low metallicity, and the paper's do.

## Limits
- Speeds of 200 to 400 km/s are still high. Several of these stars may belong to the halo of the Galaxy; we did not classify them.
- The radial velocities are those of the 2015 paper. We did not measure them again.
- "Runaway" here is the 400 km/s line of the list. A slower star can still have been ejected from its birthplace. The escape speed is the one quoted in the paper, and we made no orbit integration.
- The result hardly depends on the assumed rotation: with 233 instead of 250 km/s the same two stars stay above 400.
- The authors report 196 stars after their numerical cut, where ours gives 330. The metallicity correction explains part of this; with our rough version of it 122 of the 330 remain. We could not reproduce the 196. The authors then inspected spectra and proper motions to reach 20, which we did not repeat.
- The selection model was added after the main test and uses one scatter for all stars.
- A single star in a pair too close for Gaia to separate cannot be ruled out, though nothing in the DR4 astrometry suggests one.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 20, the number of objects that carry the finding. Nothing else changed.
