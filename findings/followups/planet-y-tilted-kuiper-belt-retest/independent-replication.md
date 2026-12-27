---
parent: planet-y-tilted-kuiper-belt-retest
id: independent-replication
title: "190 Kuiper belt objects, sorted with a second program, also rule out the published tilted plane"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "A check of the entry. New: our own sorting of 190 of its 250 objects for resonance with Neptune also rules out the published plane. The tilt of the 46 objects fades here too, as Ilpo Väätäinen was first to publish. Whether the belt is flat stays open."
evidence:
- label: Data checked
  value: The 46 objects and the entry's 250 others; Minor Planet Center orbits of 2026-12-23
- label: The 46, where found
  value: tilt 5.4°, strength 1.22, 48% by chance (the entry has the same)
- label: The others, published plane
  value: ruled out with the entry's sorting (250 objects) and with ours (190); none of 30,000 swaps fits it as badly
- label: Not checked
  value: How the entry chose its 250 objects, and its planet simulation
images:
  figure: findings/followups/planet-y-tilted-kuiper-belt-retest/assets/independent-replication/figure.webp
  figure_caption: "Mean planes that the objects allow. Left: the 46 objects of the 2025 study, with places of May 2025 (orange) and where they were found (blue). Right: the other objects, sorted for resonance with Neptune by the entry (green) and by us (violet). The star is the plane printed in the 2025 study, the cross the plane of the planets."
reproduce:
  command: 'cd findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/ && uv run --with numpy,scipy python measure.py && uv run --with numpy,scipy python others.py'
  files:
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/README.md
    label: What each file is, how it was checked, sources
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/measure.py
    label: The 46 objects and the simulated belts
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/numbers.json
    label: Its results
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/others.py
    label: The other objects
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/others.json
    label: Its results with 30,000 swaps
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/objects.csv
    label: The 46 objects with discovery dates, positions and velocities
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/others.csv
    label: The 250 others with positions, velocities and both resonant shares
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/discovery_check.csv
    label: Computed places against the marked discovery measurements
  - path: findings/followups/planet-y-tilted-kuiper-belt-retest/code/independent-replication/make_figure.py
    label: Draws the figure
  data_inputs: Orbits, error matrices and discovery records of the Minor Planet Center; the 46 objects in Table 1 of Siraj, Chyba and Tremaine (2025); object list, discovery dates and resonant shares from the parent entry; JPL ephemeris DE440.
---

## Findings
Wentao Li, Samir Mohammad and Mithil Salunkhe found that the reported tilt of 46 distant objects fades when each is placed where it was found, and that 250 other objects rule out the published plane. Ilpo Väätäinen had published the fading for the 46 in October 2026. We repeated both tests with our own programs and agree. New here is a second sorting for resonance: 190 of the 250 objects, sorted with a different program, also rule the published plane out.

| | This check | The entry |
|---|---|---|
| **The 46 objects:** strength of the tilt, places of May 2025 | 2.62 | 2.62 |
| The same, where found | 1.22 (48% by chance) | 1.22 (48%) |
| Flat belts that look as strong with places of May 2025 | 10-12% | 8.5% (10% if its code uses a finer grid) |
| Average false tilt of those belts | 5° | 4.9° |
| **250 others, sorted by the entry:** 2 Δ ln L against the published plane (15°, node 120°) | 36.9 (none of 30,000 swaps) | 36.9 (below 1 in 30,000) |
| Against a flat belt | 8.7 (0.8%) | 8.6 (0.8%) |
| **190 of them, sorted by us:** against the published plane | 35.6 (none of 30,000 swaps) | |
| Against a flat belt | 6.4 (3.6%) | |

Δ ln L says how much better the best plane fits the orbits than the plane tested (the logarithm of the likelihood ratio). Strength is √(2 Δ ln L) against the plane of the planets, as in the 2025 paper. The paper prints 2.74; we get 2.73 if the spread of the orbits is not fitted again for that plane. Strength is not a Gaussian sigma: 2.62 means 3% by chance if the method is unbiased. A swap replaces orbits at random by their mirror images (the entry's test); the share of swaps that fit as badly is the chance. 2 Δ ln L above 6 excludes a plane at 95%, above 12 at the level the entry asks for (99.7%).

The last two rows are the new part. On 24 December (UTC), before the entry appeared, we had sorted 190 of these objects for resonance with Neptune with a different program: 91 possible orbits each, followed for 10 million years. The other 60 we have not sorted. Both sortings give the entry's verdict: the published plane is ruled out, and whether the belt is flat stays undecided. A flat belt fits poorly in both (0.8% and 3.6% by chance; the entry's rule asks for over 5%), because both show the entry's weak lean, about 7° in another direction. This is not a second sign of the lean: our 190 objects are among the entry's 250. The entry takes the lean for chance, because 138 further objects do not share it.

## Ruled out
| Could the result come from | Answer |
|---|---|
| wrong places? | They match all 49 marked discovery measurements (of 45 objects) within 1.6 arcsec. |
| the choice of discovery date? | Three objects have a second possible date. All combinations give 1.21 to 1.31. |
| a single object? | Leaving out any one gives 0.9 to 1.6 where found, 2.2 to 2.9 with places of May 2025. |
| a test that rejects everything? | In 1,000 simulated belts tilted as published, our test rejects that plane in 0.4%; in flat ones, in 93%. |

## Limits
- Not new for the 46: Ilpo Väätäinen published the drop from 2.62 to 1.31 in October 2026 (doi:10.5281/zenodo.23296659). For larger samples: Joseph Bolle (26 December 2026, doi:10.5281/zenodo.25661461) sorted the current catalogue with shorter simulations and found no significant tilt in 110 to 215 objects. Earlier looks are listed in the entry.
- The two analyses are not fully independent: both used Claude AI models, the same likelihood and public orbits, and we took the 250 objects and their discovery dates from the entry. We had seen a rough version of the second result before this test.
- Like the entry, we count each object by the share of its possible orbits that are not in resonance with Neptune. Under the 2025 paper's strict rule (no resonant orbit at all) our sorting keeps only 14 of the 190. These are too few to decide: they do not rule out the published plane (2 Δ ln L 1.9). With a looser cut, chosen afterwards (at most 10% of the orbits resonant, no weights), 85 objects remain and do rule it out (21.2; none of 2,000 swaps fits as badly). Cuts at 5, 20 and 50% agree.
- That the paper used places of May 2025 is inferred from matching numbers.
- An object enters the lists only if it was also seen again later, and the test does not model this. As a rough check, places 1, 3 and 5 years after discovery give a strength of 1.3, 1.5 and 1.6 for the 46.
- The 46 alone do not exclude the published plane (2 Δ ln L 4.55, 10% by chance).

Measured by Haden Wasserbaech, working with Claude AI agents. Data: Minor Planet Center; JPL DE440 (Park et al. 2021); for our sorting of ten objects, orbits from Skydex entries by Nikhil Vinay Sharma (eight), by Joshua Wolk, Will DePue and Luke Farritor (2022 TW58) and by J. Cody (2026 DB67). The entry's sorting, used here for the 250 objects, was made with SBDynT (Spencer et al. 2026, AJ 171, 336; Volk and Malhotra 2025, arXiv:2405.05185). Method and sample: Siraj, Chyba and Tremaine 2025 (MNRAS 543, L27, arXiv:2508.14156).

## Corrections
- 2026-12-27: Title and summary now lead with the new part, our second sorting for resonance, and name Ilpo Väätäinen as the first to publish the fading of the 46. The numbers are unchanged.
