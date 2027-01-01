---
id: m2-escapee-candidates-gaia-dr4-distances
name: "Three Proposed Escapees from the Cluster M2, Rechecked with Gaia DR4"
short_description: "Corrected Gaia distances: of three stars said to be thrown from cluster M2, two are too near and one fits"
claim: "Zhang et al. (2026, ApJL 1008, L10) proposed that three stars were thrown out of the cluster M2 within the last few million years. Gaia parallaxes need an offset correction, which that paper did not apply. With Gaia DR4 and the offset measured on 93 stars of M2 itself (-0.051 +/- 0.002 mas), the GALAH star is 5.2 sigma too near for its past path to meet M2 (3.7 sigma if the offset also varies over the sky), star A is 2.9 sigma too near (2.5 sigma), and star B agrees with the distance it needs, 10.8 kpc."
claim_type: audit
kind: literature-recheck
uat:
  - "Globular star clusters"
  - "High-velocity stars"
  - "Stellar kinematics"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-26"
identifiers:
  - "NGC 7089 (M2)"
  - "Gaia DR4 6911870360985029632 (star A)"
  - "Gaia DR4 2685523104637923968 (star B)"
  - "Gaia DR4 2686021935024183552 (GALAH star)"
  - "Zhang et al. 2026, doi:10.3847/2041-8213/ae99c8"
summary_rows:
  - label: "Parallax offset"
    value: "-0.051 +/- 0.002 mas"
    dim: "from 93 M2 stars, G = 12 to 14.6"
  - label: "GALAH star"
    value: "7.7 kpc, needs 11.5"
    dim: "5.2 sigma too near, 3.7 with sky variation; 0 of 100,000 paths meet M2"
  - label: "Star A"
    value: "7.5 kpc, needs 11.2"
    dim: "2.9 sigma too near, 2.5 with sky variation; 0.07% of paths meet M2"
  - label: "Star B"
    value: "10.8 kpc, needs 10.8"
    dim: "agrees; 12% of paths meet M2"
  - label: "Chance match as good as star B"
    value: "3 in 20 control fields"
    dim: "about 14% for one field"
reproduce:
  command: "python3 findings/code/m2-escapee-candidates-gaia-dr4-distances/check_m2_escapees.py"
  files:
    - path: findings/code/m2-escapee-candidates-gaia-dr4-distances/check_m2_escapees.py
      label: "Offset, distances and past paths (Python standard library only, 10 s)"
    - path: findings/code/m2-escapee-candidates-gaia-dr4-distances/three_stars_dr4.csv
      label: "Gaia DR4 values for the three stars"
    - path: findings/code/m2-escapee-candidates-gaia-dr4-distances/three_stars_dr3.csv
      label: "Gaia DR3 parallaxes of the three stars and their published offset"
    - path: findings/code/m2-escapee-candidates-gaia-dr4-distances/m2_member_parallaxes.csv
      label: "Gaia DR4 values for 93 bright M2 stars"
    - path: findings/code/m2-escapee-candidates-gaia-dr4-distances/chart.csv
      label: "The numbers in the chart"
  data_inputs: "Gaia DR4 and DR3 gaia_source (ESA archive); DR3 offset from Lindegren et al. (2021); M2 distance and motion as adopted by Zhang et al. (2026), who cite Baumgardt & Hilker (2018); the same distance is in Baumgardt & Vasiliev (2021). The 20 control fields, the 500 simulated stars and the paths in a model of the Galaxy are not attached."
credit:
  observed_by: "ESA Gaia; candidates proposed by Zhang et al. (2026)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Full text of Zhang et al. (2026), doi:10.3847/2041-8213/ae99c8, and its Crossref record (no updates), 2027-01-01"
    - "OpenAlex, 2027-01-01: one citing paper, on the cluster NGC 6717 (doi:10.1051/0004-6361/202664057), read by title only"
    - "SIMBAD paper lists for the three stars (mirror simbad.idia.ac.za), 2027-01-01: one paper for star A, none for star B, four for the GALAH star, all older than Zhang et al."
    - "arXiv and Zenodo, by cluster name and by topic, 2027-01-01"
    - "Skydex list of findings, 2027-01-01; gaia-dr4-bright-gc-sgra-escaper-census-null is a whole-sky census that does not discuss these stars"
  result: "We found no other Gaia DR4 test of these three stars. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/m2-escapee-candidates-gaia-dr4-distances/chart.csv", "x": "needed_mas", "y": ["measured_mas"], "line": ["if_it_fits_mas"], "err": "error_mas"}
    mode: "scatter"
    x_label: "Parallax needed for the path to meet M2 (mas): GALAH star, star A, star B"
    y_label: "Measured parallax, Gaia DR4 corrected (mas)"
    series:
      - label: "Measured parallax, Gaia DR4 corrected (mas)"
        style: points
        points:
          [[0.0873, 0.1303, 0.0084], [0.0892, 0.1332, 0.0154], [0.0929, 0.0929, 0.0099]]
      - label: "Where a star that fits would lie"
        style: line
        points:
          [[0.0873, 0.0873], [0.0929, 0.0929]]
---

## Plain-language summary
A 2026 paper proposed that three fast stars were thrown out of the star cluster M2, perhaps by a hidden massive object. It named Gaia's next distances as a decisive test. Those distances are now public. One star is far too close to us to have left M2 on the path the paper describes, a second is probably too close, and the third fits. The answer depends on a known correction to Gaia's distances, which we checked on M2's own stars.

## Introduction
An escaped star can be anywhere, so being nearer than M2 proves nothing by itself. What can be tested is its past path. Gaia gives each star's direction and motion across the sky, and its speed toward us. Together with a distance, these fix where the star was in the past. For each of the three stars the path meets M2 only for a distance near 11 kpc.

Zhang et al. (2026) called the stars candidates and named distance as the main weakness. They compared Gaia DR3 parallaxes as they stand in the catalogue, and found star B too far away, the GALAH star too near and star A in agreement. Gaia parallaxes are known to be slightly too small, and the Gaia team publishes an estimated offset for each star.

## Methods
We measured the offset on 93 bright M2 stars (G = 12 to 14.6, RUWE below 1.2, motion within 0.25 mas/yr of the cluster), using the cluster's distance of 11.69 kpc. For each candidate we found the distance at which its past path comes closest to M2, and compared it with the corrected Gaia DR4 distance. We then drew 100,000 sets of values within the Gaia errors and counted paths that pass within M2's tidal radius (111 pc).

The attached script uses straight paths. A separate run followed the stars back 100 million years in a model of the Milky Way's gravity with the Gaia team's own offset, and gave 0.05%, 11.7% and 0% for star A, star B and the GALAH star. Offsets also vary over the sky. The DR4 documentation (Table 4.9) puts this at about 0.008 mas, and we quote each result with and without it. If the M2 stars carry the same kind of error, the GALAH star is 3.0 sigma too near and star A 2.3.

For the chance rate we gave 20 imaginary clusters M2's distance and motion at other Galactic longitudes, and traced real stars moving faster than 300 km/s relative to each. Four more fields were planned but could not be downloaded.

## Results
The offset is -0.051 +/- 0.002 mas, against an average of -0.057 in Gaia's own table for the same stars.

The GALAH star lies at 7.7 kpc (7.2 to 8.2) and needs 11.5. That is 5.2 sigma too near, or 3.7 with the sky variation. None of its 100,000 paths meet M2, and the typical path misses by 2.7 kpc. Star A lies at 7.5 kpc (6.7 to 8.5) and needs 11.2, which is 2.9 sigma too near, or 2.5 with the sky variation; 0.07% of its paths meet M2. Star B lies at 10.8 kpc (9.7 to 12.0), as needed, and 12% of its paths meet M2.

Three stars in the 20 control fields matched their imaginary cluster at least as well as star B matches M2. One such match by chance in a single field therefore has a probability of about 14%.

## Discussion
The Gaia test depends on the offset. Without it, star A (4%) and the GALAH star (6%) would have paths that meet M2 and star B would have none. M2's own stars would then lie at more than twice the cluster's distance, so some correction is needed. To bring the GALAH star within 2 sigma the offset would have to be -0.024 mas, less than half the measured value.

Two published distances that come from spectra and brightness agree that both stars are nearer than they need to be. Hogg et al. (2019, AJ 158, 147) give the GALAH star 0.145 +/- 0.008 mas, or 6.9 kpc. Zhang et al. (2023, AJ 165, 224) give star A 7.1 +/- 1.1 kpc. The first method was trained on Gaia DR2 parallaxes, so it is only partly independent.

Much of the change was already possible with the older data. With the offset published for Gaia DR3, the GALAH star was 4.1 sigma too near, star A 1.9 sigma too near, and star B in agreement. Gaia DR4 makes the errors 37 to 47 percent smaller, and the M2 stars test the correction at the right brightness.

Star B is the one candidate that the correction helps. In a simulation of 500 stars thrown from M2 within 5 million years and measured with errors like those of star B, half had fewer than 6% of their paths meeting the cluster, so 12% is ordinary for a true escapee. It is also not rare enough among unrelated stars to show that star B came from M2, or that M2 holds a massive black hole. The chance rate does not use its metal content, which is close to M2's.

These results test the recent ejections that the paper describes, 0.8 to 2.6 million years ago. An older ejection, more than 100 million years ago, was not tested. We also did not test the unusual sodium and oxygen content of the GALAH star. A detailed chemical comparison of star B with M2 would be a useful next test.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic, and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
