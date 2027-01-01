---
parent: gaia-dr4-70-star-groups
id: magvas-78-known-since-2019
title: "Magvas 78 was already listed in 2019 as a small group of infrared young stars"
kind: correction
author: "Eric Magvas (@ericmagvas)"
date: "2026-12-29"
summary: "Magvas 78, one of the 70 candidates, is not new. Winston et al. (2019) had listed young stars at this place as sub-cluster 9 of the cluster G104.64+0.32, and three of them are among our 13 likely members. Gaia DR4 adds a shared motion and a distance."
evidence:
  - label: "Listed before"
    value: "Winston et al. 2019, cluster G104.64+0.32 (221 young stars), sub-cluster 9: seven stars, four of them within 0.8 arcmin of Magvas 78"
  - label: "Stars in both lists"
    value: "Gaia DR4 2007872613620185600, 2007872304382521216 and 2007872235663049216"
  - label: "Motion along l and b"
    value: "Magvas 78: -3.07, -0.25 mas/yr; the group around it, G104.6+0.3 (Kuhn et al. 2021): -2.99 ± 0.11, -0.15 ± 0.10"
  - label: "What Gaia DR4 adds"
    value: "one shared motion, a distance of 4.1 to 5.0 kpc and ten more likely members"
  - label: "The other 93 candidates of our three entries"
    value: "none has a likely member among the infrared young stars of these lists, which cover only part of the sky we searched"
reproduce:
  command: "python3 findings/followups/gaia-dr4-70-star-groups/code/magvas-78-known-since-2019/compare.py"
  files:
    - path: findings/followups/gaia-dr4-70-star-groups/code/magvas-78-known-since-2019/compare.py
      label: "Works out the distances on the sky and the difference in motion"
    - path: findings/followups/gaia-dr4-70-star-groups/code/magvas-78-known-since-2019/subcluster9.csv
      label: "The seven stars of sub-cluster 9, with their Gaia DR4 numbers where they are our members"
    - path: findings/followups/gaia-dr4-70-star-groups/code/magvas-78-known-since-2019/known_groups.csv
      label: "The two published groups around Magvas 78, as in VizieR"
  data_inputs: "VizieR J/ApJ/880/9 (Winston et al. 2019), J/ApJS/254/33 (Kuhn et al. 2021); catalog.csv and members.csv of the main entry"
---

## What was known
[Winston et al. 2019](https://doi.org/10.3847/1538-4357/ab27c8) searched infrared pictures of the Spitzer telescope for young stars. Their cluster G104.64+0.32 has 14 sub-clusters without names. Number 9 lies at Magvas 78, and three of its seven stars are likely members of ours. The group around it is also in [Winston et al. 2020](https://doi.org/10.3847/1538-3881/ab99c8) and, as G104.6+0.3, in [Kuhn et al. 2021](https://doi.org/10.3847/1538-4365/abe465). Added 2027-01-01: even earlier, P. W. Lucas (University of Hertfordshire) had a cluster candidate at this place, number 205 of 331 in [a list from the UKIDSS infrared survey](https://star.herts.ac.uk/~pwl/Lucas/clusters/331clusters_Bayesian_search_results_1.2arcmin_Kband.pdf), online since November 2009 and cited by [Solin et al. (2012)](https://arxiv.org/abs/1203.5292). It lies 0.6 arcmin from the center of Magvas 78. The credit for finding this group belongs to these authors.

## What was wrong
Our entry says that no larger moving group lies around any of the 70. For Magvas 78 that is wrong: it moves like the young stars around it. We had compared the 70 with lists of clusters, not with lists of young stars. SIMBAD, which leads to these papers, did not answer that day.

## What stands
The counts, motions and distances of the entry do not change. Gaia DR4 shows that these stars move together, and it adds ten likely members.

## Not settled
The larger group was drawn from places on the sky, and its gas has two speeds, so its parts may lie at different distances. Magvas 78 also sits in the glowing gas cloud WISE G104.393+00.049 ([Kim et al. 2018](https://arxiv.org/abs/1809.04865)). No speed of that gas is known, so the link is not proven.
