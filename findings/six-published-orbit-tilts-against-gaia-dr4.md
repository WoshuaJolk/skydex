---
id: six-published-orbit-tilts-against-gaia-dr4
name: "Six Published Orbit Tilts Disagree with Gaia DR4"
short_description: "Gaia DR4 positions put six stars' companion orbits at tilts 4 to 18 degrees from the published values"
claim: "Six orbital inclinations published from radial velocities and the Hipparcos-Gaia change in motion disagree with orbits fitted to the individual Gaia DR4 positions, by 41 sigma for HD 87899 (89.3 deg published, 71.3 fitted), 6.6 for HD 154697 (141.5, 145.7), 6.1 for HD 103459 (110.3, 126.7), 4.6 for HIP 39064 (57.2, 63.7), 3.8 for HD 225155 (77.7, 62.7) and 3.3 for HD 11131 (58.2, 61.9). The last two are the weakest cases. Errors of the published values are included."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "Orbit determination"
moving: false
coords:
  ra_deg: 152.307732
  dec_deg: 46.283847
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "HD 87899"
  - "HD 154697"
  - "HD 103459"
  - "HIP 39064"
  - "HD 65430"
  - "HD 225155"
  - "HD 11131"
  - "Gaia DR4 810438136660206592"
  - "Gaia DR4 4367462362525377664"
  - "Gaia DR4 3602296587073060224"
  - "Gaia DR4 670853314448533888"
  - "Gaia DR4 2333073415404139264"
  - "Gaia DR4 2461045711199481472"
  - "Xiao et al. 2023 (arXiv:2303.12409)"
  - "Barbato et al. 2023 (arXiv:2303.16717)"
  - "An et al. 2025 (arXiv:2508.08374)"
  - "Kiefer et al. 2019 (arXiv:1909.00739)"
summary_rows:
  - label: "HD 87899"
    value: "71.3 deg (70.8 to 71.8)"
    dim: "published 89.32 +/- 0.41; 41 sigma apart"
  - label: "HD 154697"
    value: "145.7 deg (144.0 to 147.5)"
    dim: "published 141.53 +/- 0.32; 6.6 sigma"
  - label: "HD 103459"
    value: "126.7 deg (124.9 to 128.6)"
    dim: "published 110.3 +2.6 -2.9; 6.1 sigma"
  - label: "HIP 39064"
    value: "63.7 deg (61.3 to 65.9)"
    dim: "published 57.2 +1.2 -1.1; 4.6 sigma"
  - label: "HD 225155"
    value: "62.7 deg (61.0 to 64.5)"
    dim: "published 77.7 +5.0 -3.9; 3.8 sigma, weaker"
  - label: "HD 11131"
    value: "61.9 deg (61.3 to 62.4)"
    dim: "published 58.2 +/- 1.1; 3.3 sigma, weaker"
reproduce:
  command: "python3 findings/code/six-published-orbit-tilts-against-gaia-dr4/check_tilts.py"
  files:
    - path: findings/code/six-published-orbit-tilts-against-gaia-dr4/tilts.csv
      label: The numbers in the chart
    - path: findings/code/six-published-orbit-tilts-against-gaia-dr4/check_tilts.py
      label: "Orbit fits and tilt tests (Python with numpy and scipy, under a minute)"
    - path: findings/code/six-published-orbit-tilts-against-gaia-dr4/check_published_periods.py
      label: "The same fits with the published periods held"
    - path: findings/code/six-published-orbit-tilts-against-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each visit to the seven stars"
  data_inputs: "Gaia DR4 epoch astrometry, orbit and mass tables (ESA archive); published tilts, periods and eccentricities from arXiv:2303.12409, 2303.16717 and 2508.08374, entered in the script as constants."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper lists since 2019 for all seven stars (mirror simbad.idia.ac.za), 2026-12-31"
    - "arXiv abstracts on Gaia DR4 and Hipparcos-Gaia orbits, 2026-12-31"
    - "Zenodo and the Skydex repository by star name, 2026-12-31"
    - "Text of arXiv:1909.00739, 2208.12720, 2303.12409, 2303.16717, 2310.02758, 2403.13055 and 2508.08374, 2026-12-31; the full online table of 2303.16717 was not available and may hold a second tilt for HD 154697"
    - "Online table of 2208.12720 (VizieR J/ApJS/262/21), 2026-12-31: a second tilt for HIP 39064, none for the other five"
    - "Gaia DR3 and DR4 orbit tables and the DR4 mass table, 2026-12-31"
  result: "The DR4 tilts are public: Gaia DR4 lists 71.4, 146.0, 126.7, 63.7, 62.3 and 62.1 deg for the six stars, in the order of the table above, and companion masses for five of them. No text found that compares them with the published values. For HD 87899 an estimate of 67 to 80 deg from Gaia DR1 scatter (arXiv:1909.00739) already agreed with the DR4 tilt. For HIP 39064 a second published tilt exists, 73.1 +1.6/-1.1 deg (arXiv:2208.12720), and DR4 lies between the two. A seventh star, HD 17155, was left out of the claim because arXiv:2310.02758 and arXiv:2403.13055 had already revised its tilt."
reported_to: "Zenodo doi:10.5281/zenodo.25839623; no journal submission yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/six-published-orbit-tilts-against-gaia-dr4/tilts.csv", "x": "published_tilt", "y": ["gaia_tilt"], "line": ["equal_tilts"]}
    mode: "scatter"
    x_label: "Published tilt (degrees)"
    y_label: "Tilt from Gaia DR4 positions (degrees)"
    series:
      - label: "Tilt from the Gaia DR4 positions"
        style: points
        points:
          [[57.2, 63.67], [58.2, 61.87], [66.2, 71.87], [77.7, 62.73], [89.32, 71.32], [110.3, 126.67], [141.53, 145.73]]
      - label: "Equal tilts"
        style: line
        points:
          [[57.2, 57.2], [141.53, 141.53]]
---

## Plain-language summary
When a star circles an unseen companion, the tilt of the orbit is needed to turn the star's wobble into the companion's mass. For many stars the tilt was worked out from the star's speed and from a small change in its motion between two satellites flown 25 years apart. Gaia has now followed the orbits themselves. For six stars its positions give a different tilt. The companions' masses change little.

## Introduction
Radial velocities alone give a companion's mass only up to the tilt of its orbit. Xiao and co-workers (2023, arXiv:2303.12409), Barbato and co-workers (2023, arXiv:2303.16717) and An and co-workers (2025, arXiv:2508.08374) obtained the tilt by adding the change in proper motion between Hipparcos and Gaia. Gaia DR4 now provides the position of each star at every visit, so those tilts can be tested directly.

## Methods
We compared 125 published tilts with the Gaia DR4 orbit table and chose stars more than 3 sigma apart for a closer test. There were 22. Seven of them already have Skydex entries (HD 31487, HD 29461, HD 4392, HD 187878, HD 91208, HD 49641 and HD 200063). In the test described below, HD 35956, HD 141937 and HD 33636 also disagree strongly, at 10.5, 9.6 and 8.6 sigma, and HD 125390 is marginal at 3.1. They are not claimed here because we have not checked earlier publications on them. HD 107574, HD 73267, HD 77712 and HD 107541 are within 3 sigma. The other seven are the six stars claimed here and HD 17155, the test star.

For each star we averaged the Gaia positions within each visit (49 to 95 visits) and fitted a position, a straight motion, a parallax and one orbit with everything free. Gaia's own orbit was not used as input. The error of each visit was given a floor of 0.05 mas, and for HD 11131 a further 0.082 mas was needed. We then held the tilt at a series of values with everything else free. The disagreement quoted is the smallest combined distance from the positions and from the published tilt with its error. Where a tilt and its mirror image (180 deg minus the tilt) are both possible, the closer one is used.

## Results
The fitted tilts, with 99.7 percent ranges, are in the table above. They agree with the tilts Gaia DR4 lists for the same stars to within 0.5 deg. The fitted periods are within 2 percent of the published ones.

Gaia orbits near the length of its own data can come out with the wrong period (see the Skydex entry gaia-dr4-long-orbits-hipparcos-test). Here the periods are known from the radial velocities. With the published period and eccentricity held, the tilts are 70.7, 146.1, 127.0, 63.7, 62.9 and 62.0 deg in the order of the table, and the disagreements are 43, 8.3, 6.3, 5.0, 3.8 and 3.5 sigma. For HD 87899 this raises chi-square from 36 to 112, so its published period of 1513 d does not fit the positions well either; the free fit gives 1536 d.

For HD 87899 the published orbit is seen almost edge-on, and the positions exclude that at any period or eccentricity we tried. Our tilt agrees with an earlier estimate: Kiefer and co-workers (2019, arXiv:1909.00739) derived 67 to 80 deg (1 sigma) from the scatter of the Gaia DR1 positions, while their fit to the Hipparcos positions gave 137 deg, which they advised using with caution. For HIP 39064 (HD 65430) there are two published tilts. The one in the table, 57.2 deg, is from An and co-workers. Feng and co-workers (2022, arXiv:2208.12720), also using Hipparcos and Gaia, gave 73.1 (+1.6/-1.1) deg. Our range of 61.3 to 65.9 deg lies between the two and includes neither.

HD 225155 and HD 11131 are weaker cases, at 3.8 and 3.3 sigma. In 125 comparisons about 0.1 would be expected beyond 3.3 sigma by chance if the published errors were normal.

HD 17155 served as a test of the method. Its 2023 tilt of 66.2 +/- 1.3 deg is 4.3 sigma from our 71.9 deg. The companion has since been resolved with the GRAVITY instrument, which with Gaia DR3 gave 71.5 +/- 0.4 deg (arXiv:2403.13055), in agreement with our fit.

The companion masses change by 12 percent or less where both values exist. Gaia DR4 lists 0.241, 0.132, 0.185, 0.112 and 0.401 solar masses for HD 87899, HD 154697, HD 103459, HIP 39064 and HD 11131. The published values are 0.228, 0.118, 0.168, 0.117 and 0.40. For HD 225155 Gaia DR4 gives only a range, 0.30 to 1.80, and the published value is 0.32.

## Discussion
We have not refitted the radial velocities or the Hipparcos-Gaia motions, so we do not know why these tilts are off or whether the published errors are too small in general. Gaia followed these stars for 1690 to 1904 d. HD 225155, HIP 39064 and HD 11131 have longer periods, so Gaia has seen less than one full turn of them. All six are bright stars (G = 6.6 to 8.7), for which Gaia's errors are less well known than for fainter ones. If every visit error is doubled, the disagreements become 36, 3.8, 5.8, 3.3, 3.7 and 3.3 sigma, so all six remain above 3 but only HD 87899 and HD 103459 stay above 5.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
