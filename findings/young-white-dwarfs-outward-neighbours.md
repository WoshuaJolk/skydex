---
id: young-white-dwarfs-outward-neighbours
name: 'Candidate: within 500 parsecs, slow neighbours of young white dwarfs tend to move away from them'
short_description: 'Within 500 parsecs, 42-44% of slow neighbours of young white dwarfs move outward; chance alone would give 25%'
claim: 'Around white dwarfs younger than 10 million years (cooling age) and closer than 500 pc, Gaia DR4 shows too many slow neighbours moving outward, within 45 degrees of straight away: 71 of 161 at 0.1-3 pc projected separation, where 40 are expected if all directions are equal. A second count of the same data with separate code gives 65 of 155 (39 expected). A stricter test, fixed before looking at this sample, passed: around white dwarfs under 3 million years, 71 stars move outward at about the speed that fits the cooling age, against 39 with the velocities turned, p = 7e-5 (1e-4 once six neighbours missed by our download are added). In the simple count, white dwarfs of 10-30 and 200-1,000 million years show no clear excess, nor do empty points beside the same white dwarfs. Companions lost when the white dwarf formed would look like this. It is not independently confirmed: two later tests fixed beforehand, on farther and fainter white dwarfs, did not repeat it; the three together give p = 4e-4 to 7e-4. No single pair is proven, and the cause is open.'
claim_type: population measurement
status: candidate
kind: stars that may have been lost by newborn white dwarfs
uat:
- White dwarf stars
- Wide binary stars
- Stellar kinematics
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/young-white-dwarfs-outward-neighbours/figure.webp
  figure_caption: 'Top: share of slow neighbours that move outward, with the counts; bars are 68% ranges. The empty points are 12-40 pc from the same white dwarfs and get their distance, errors and motion. Bottom left: all directions around the young, near white dwarfs. Bottom right: separation divided by speed against the cooling age of the white dwarf; the band is a factor of 2 either way; four stars that do not move outward lie outside the frame. Not shown: the third sample, which has no excess (56 of 219, 26%), and further controls (counts.csv).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- 442 pairs of Gaia DR4 stars in pairs.csv (not a list of lost companions: at least about half of the outward ones would be chance neighbours)
summary_rows:
- label: Young white dwarfs under 500 pc
  value: 71 of 161 and 65 of 155 neighbours move outward
  dim: two counts; 40 and 39 expected
- label: Stricter test, fixed beforehand, under 500 pc
  value: 71 outward, 39 expected
  dim: under 3 million years, speed must fit the age; p = 7e-5; not the same 71 as above
- label: A narrower test, fixed beforehand, 500-770 pc
  value: failed (15 outward, 10 expected)
  dim: p = 0.15; with the limits of the first test 82 against 78, p = 0.38
- label: Third test, fixed beforehand, fainter or farther
  value: no excess (56 of 219, 55 expected)
  dim: only about 4 to 6 extra stars were to be expected (worked out after the count); the three tests together p = 4e-4 to 7e-4
- label: Empty points beside the same white dwarfs
  value: 26% outward (270 of 1,023)
  dim: same limits on distance and speed, so the limits do not make the excess
- label: White dwarfs of 200-1,000 million years
  value: 25% outward in both counts
  dim: 263 of 1,071 and 136 of 548
- label: Match with the cooling age, under 500 pc
  value: 40 of 71 and 34 of 65 outward stars within a factor 2
  dim: 22 +- 4 and 21 +- 4 with shuffled ages; found afterwards; no match at 500-770 pc; not established for temperatures from spectra
reproduce:
  command: 'cd findings/code/young-white-dwarfs-outward-neighbours/ && uv run --with numpy,scipy python verify.py'
  files:
  - path: findings/code/young-white-dwarfs-outward-neighbours/README.md
    label: What each file is, all cuts, and which tests were fixed beforehand
  - path: findings/code/young-white-dwarfs-outward-neighbours/verify.py
    label: Recomputes directions, counts, tests and the age match from the Gaia rows
  - path: findings/code/young-white-dwarfs-outward-neighbours/pairs.csv
    label: The 442 pairs of either count (not a list of lost companions)
  - path: findings/code/young-white-dwarfs-outward-neighbours/test_pairs.csv
    label: The pairs in the outward and turned boxes of the tests fixed beforehand
  - path: findings/code/young-white-dwarfs-outward-neighbours/gaia_rows.csv
    label: Gaia DR4 values of the 1,461 stars in both pair lists
  - path: findings/code/young-white-dwarfs-outward-neighbours/centres.csv
    label: The 4,400 young white dwarfs of the first count, with their ages
  - path: findings/code/young-white-dwarfs-outward-neighbours/control_pairs.csv
    label: Neighbours of the older white dwarfs, ordinary stars and third sample (first count)
  - path: findings/code/young-white-dwarfs-outward-neighbours/selection_pairs.csv
    label: Neighbours of the empty points, stars at other distances, and faster stars
  - path: findings/code/young-white-dwarfs-outward-neighbours/counts.csv
    label: Counts by direction of every sample in the simple count
  - path: findings/code/young-white-dwarfs-outward-neighbours/velocities.csv
    label: Line-of-sight velocities where spectra exist
  - path: findings/code/young-white-dwarfs-outward-neighbours/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: 'Gaia DR4 gaia_source and published white dwarf tables, listed under data. The Gaia rows of all pairs around young white dwarfs are attached. Controls of the first count are attached as pair lists, those of the second as totals.'
credit:
  observed_by: ESA Gaia (DPAC); spectra from SDSS, DESI, LAMOST and ESO telescopes
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. That white dwarfs lose wide companions when they form was inferred from the separations of surviving pairs by El-Badry & Rix 2018 (MNRAS 480, 4884) and studied further with surviving pairs by Hwang & Zakamska 2025 (ApJ 991, 226) and Pham et al. (MNRAS 554, stag2287; arXiv:2609.20941), and in theory by Fuller 2026 (PASP 138, 094208), O''Connor 2026 (ApJ 998, 280) and Majeski et al. (MNRAS 554, stag2356; arXiv:2609.20940). The search was prompted by the Skydex entry tyche-2026-gaia-dr4-galah-dr4-disrupted-conatal-pairs (Chris Korhonen, @ckorhonen).'
data:
  survey: Gaia DR4; SDSS; DESI; LAMOST; ESO archive
  release: 'Gaia DR4 gaia_source; white dwarf catalogue of Gentile Fusillo et al. 2021; clusters of Hunt & Reffert 2024; published white dwarf temperatures (listed in the README); spectra from SDSS DR20, DESI DR1, LAMOST, and UVES and X-shooter at ESO'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required), read from the ESA file server and through Gaia@AIP (Leibniz Institute for Astrophysics Potsdam). White dwarfs: Gentile Fusillo et al. 2021 (MNRAS 508, 3877). Clusters: Hunt & Reffert 2024 (A&A 686, A42). Cooling models: Bedard et al. 2020 (ApJ 901, 93). Temperatures: Kilic et al. 2026 (arXiv:2602.07246), Swan et al. 2026 (arXiv:2609.04314), Montreal White Dwarf Database (Dufour et al. 2017) and the papers in the README. SDSS and SDSS-V (www.sdss.org). DESI DR1: DESI Collaboration et al. 2026, AJ 171, 285 (CC BY 4.0). LAMOST: Guoshoujing Telescope, National Astronomical Observatories, Chinese Academy of Sciences. Based on data obtained from the ESO Science Archive Facility, programmes 111.24MQ.001, 116.2964.001 and 167.D-0407(A) (CC BY 4.0). Wide binaries: El-Badry, Rix & Heintz 2021 (MNRAS 506, 2269). Catalogues read through VizieR (CDS, Strasbourg).'
known_check:
  date: '2026-12-26'
  sources:
  - 'Skydex entries (copy of 2026-12-26) and pull requests, open and merged'
  - 'ADS (abstracts, citations of the papers below, and full text), arXiv, GitHub'
  - 'Zenodo (seven queries, and our index of 2,359 records up to 2026-12-23 that mention Gaia DR4)'
  - 'Wide-binary catalogue of El-Badry, Rix & Heintz 2021 (VizieR J/MNRAS/506/2269), by Gaia number'
  - 'El-Badry & Rix 2018 (arXiv:1807.06011), Hwang & Zakamska 2025 (arXiv:2508.08364), Fuller 2026 (arXiv:2608.07455) and Pham et al. (arXiv:2609.20941), full text searched for lost companions; O''Connor 2026 (arXiv:2509.08880) and Majeski et al. (arXiv:2609.20940), abstracts'
  result: 'We found no earlier search for the lost companions themselves. The papers above work from pairs that survived, or are theory. Of our 113 pairs under 1.05 pc, 46 were already listed as candidate wide binaries by El-Badry, Rix & Heintz 2021 (marked in pairs.csv). SIMBAD was offline and could not be checked.'
reported_to: not yet
---

## Plain-language summary
A dying star like the Sun throws off much of its mass and leaves a white dwarf. A distant companion can then come loose and drift away. We looked at nearby stars that move almost together with a white dwarf formed less than 10 million years ago, within 500 parsecs (1,600 light-years) of us. Of these neighbours, 42 to 44% move outward, where chance gives 25%. Around older ones it is 24 to 27%. This may be lost companions leaving. But two later tests, fixed beforehand, did not repeat it, so it may be a lucky first sample. We cannot say which stars the companions would be.

## Methods
Around white dwarfs of Gentile Fusillo et al. (2021), without cluster members, we took Gaia DR4 stars 0.1 to 3 pc away on the sky, slower than 1.5 km/s, whose parallax agrees within the errors. "Outward" means within 45 degrees of straight away. The second count (separate code and ages, same data and limits) checks our work and is no new evidence.

A stricter test was fixed in our dated notes before any count around young white dwarfs. It took stars 0.1-10 pc from white dwarfs under 3 Myr that move close to straight outward, with separation / speed within a factor 3 of the cooling age, and compared them with the same stars after turning their velocities by 90, 180 and 270 degrees.

## Results

| Centres | Outward, first count | Second count |
|---|---|---|
| White dwarfs under 10 Myr, under 500 pc | 71 of 161 (44 +- 4%) | 65 of 155 (42 +- 4%) |
| Same, 500-770 pc | 70 of 196 (36 +- 3%) | 71 of 208 (34 +- 3%) |
| 10-30 Myr, under 500 pc | 64 of 235 (27 +- 3%) | 46 of 192 (24 +- 3%) |
| 200-1,000 Myr, under 500 pc | 263 of 1,071 (25 +- 1%) | 136 of 548 (25 +- 2%) |
| Ordinary stars, same fields | 959 of 3,782 (25 +- 1%) | 804 of 3,049 (26 +- 1%) |

| Test fixed beforehand | Outward | Velocities turned | p |
|---|---|---|---|
| Under 500 pc, as described | 71 (not the same 71) | 39 | 7e-5, passed |
| 500-770 pc, narrower limits | 15 | 10 | 0.15, failed |
| Fainter or farther, all directions | 56 of 219 | 55 expected | 0.45, failed |

Taken together, the three give p = 4e-4. Another test fixed beforehand, on wide pairs that may still be bound, had too few stars to decide (20 outward, 16 inward). Our first download had missed six neighbours; with them the first test gives 72 against 41, p = 1e-4, and the three together 7e-4.

Under 500 pc, separation / speed is within a factor 2 of the cooling age for 40 of 71 and 34 of 65 outward stars; shuffled ages give 22 and 21 (+- 4). We noticed this afterwards.

## Ruled out

| Other explanation | Why not |
|---|---|
| Our limits on distance and speed favour "outward" | Same limits at empty points 12-40 pc beside the same white dwarfs: 270 of 1,023 (26 +- 1%) |
| A few white dwarfs with many neighbours | Nearest neighbours alone: 66 of 145 and 61 of 139 |
| Wide pairs still bound | Stars too fast for that: 64 of 148 and 61 of 143 |

## Limits
- The limits of the first table (10 Myr, 3 pc, no use of the age) were chosen after looking.
- The third sample was weak: our models, run after the count, predict only 4 to 6 extra stars there, and chance scatters by about 9.
- At 500-770 pc the simple count is also high (36 and 34%), but that was a second look, after the test fixed beforehand had failed there. Counting the choices we tried, a result as good as 70 of 196 has a chance of about 0.5 to 1.5%. There is also no match with age (27 of 70 and 24 of 71; 24 and 23 with shuffled ages). Under 500 pc it is not established for temperatures from spectra (6 of 17 and 9 of 16; 4 and 6 with shuffled ages).
- With the limits of the stricter test, white dwarfs of 10-30 Myr also lean outward: 1,110 against 1,046 (p = 0.05), and 541 against 468 (p = 0.002) with a tighter limit on depth.
- Few neighbours move inward (17 and 22, against 37 and 34 to each side), which lost companions cannot cause. They should raise the total number of neighbours, and that is not clearly seen (161 +- 14, against 142 +- 12 around matched white dwarfs of 10-30 Myr). Chance probably helps.
- Not excluded: unlisted young groups drifting apart. Line-of-sight velocities are inconclusive (README).
- We cannot tell a kick at birth from very fast mass loss.
