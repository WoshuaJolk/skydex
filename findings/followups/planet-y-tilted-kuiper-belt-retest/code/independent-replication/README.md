# Files

| File | What it is |
|---|---|
| `measure.py` | The 46 objects at both dates and the simulated belts. Writes `numbers.json`. About a minute. |
| `others.py` | The other objects. With no argument 1,000 swaps, about a minute, writes `others_quick.json`. `others.json` is from `others.py 30000`. |
| `objects.csv` | The 46 objects of Table 1 of Siraj, Chyba and Tremaine (2025): orbit values as printed there; date and station of the discovery; position (au) and velocity (au/day) at 2025 May 5 and at discovery, from the centre of mass of the solar system, ecliptic J2000. |
| `others.csv` | The entry's 250 other objects. From the entry's `catalog.csv`: group (B left out in 2025, C entered later), discovery date, resonant share. Ours: resonant share, position and velocity at discovery. |
| `discovery_check.csv` | All 49 observations marked as a discovery in the Minor Planet Center's records of the 46 objects, and their distance from our computed place: at most 1.6 arcsec, median 0.24. |
| `make_figure.py` | Draws the figure (also needs matplotlib and pillow). |

Orbits: MPCORB of 2026-12-23, moved with the Sun and eight planets of JPL DE440. For the 250 objects our orbital planes differ from the entry's by 0.0004° (median) and 0.06° at most.

# Definitions
- Strength is √(2 Δ ln L), as in the paper: the gain in log likelihood of the best plane over the plane of the planets (inclination 1.6°, node 107°). It has two free numbers, so it is not a Gaussian sigma: 2.74 means 2% by chance, 2.62 means 3%, 1.22 means 48%.
- "Refitted": the concentration of the orbits (gamma) is fitted again for the plane of the planets. This is the proper likelihood ratio and is used on the page. "Held": gamma stays at its best value in both fits. The paper's numbers match "held", so we think it used that; it does not say.
- JPL gave orbits for the standard date 2025 May 5 when the paper's list was downloaded (2025 May 14). That the paper used the places of that date is our inference.
- Discovery date: the earliest observation marked as a discovery. 2013 RK109 has no mark; its first observation is used. Four objects have a second mark. For 2015 TV361, 2013 VU71 and 2015 SO20 `measure.py` tries both dates. The second mark of 1999 CF119 is from March 2026 and is not used.

| Orbits | Objects | Paper | 2025 May 5, held | 2025 May 5, refitted | Where found, refitted | with the other dates |
|---|---|---|---|---|---|---|
| 80-400 au | 46 | 2.74 | 2.73 | 2.62 | 1.22 | 1.21-1.31 |
| 80-200 au | 33 | 2.52 | 2.51 | 2.39 | 0.96 | |

# Flat belts that look tilted
Found at the 46 real places, moved to 2025 May 5, 4,000 belts for each law:

| Law | as strong as the 46 (2.62) | the same with places of discovery | false tilt |
|---|---|---|---|
| orbits mirrored at random about the plane of the planets | 11.2% (10.4 ± 0.1% in 50,000 belts) | 3.1% | 5.0°, node 114° |
| exp(12 cos i) | 11.5% | 4.3% | 4.9°, node 111° |
| sin i Rayleigh, 18° | 10.0% | 3.5% | 4.8°, node 112° |

The entry finds 8.5% with mirrored orbits. Its swap test (`swaps` in `tilt_test.py`) uses 14 values of the concentration, on which the real 46 score 2 Δ ln L = 7.21 instead of 6.88. With 60 values and a 1.5° grid of planes the same code gives 6.82 and 10.1%.

Belts tilted as printed in the paper (15°, node 120°) look as weak as the 46 where they were found (1.22 or less) in 1.2% (gamma 12) and 0.5% (gamma 14.85) of cases. The likelihood test on the page (10% by chance) asks another question: how much worse the printed plane fits than the best one.

# Our sorting for resonance
Made on 24 December 2026 (UTC) with the Minor Planet Center's orbits of that time. The nominal orbit and 90 others drawn from its error matrix were followed for 10 million years with the Sun and the giant planets. One orbit counts as resonant if some angle p:q with Neptune (q up to 12) swings instead of circling in at least half of the windows of 0.5 million years, or if the orbit is lost. For 10 of the 190 objects we had only an orbit and its error from a Skydex entry; `our_clones_from` says which. We have no sorting for the other 60 objects. The entry used SBDynT. The two shares correlate at 0.69 and fall on the same side of one half for 82% of the objects. Ours is the stricter one for the paper's own 46: it finds some resonant orbit for 27 of them, the entry for 6.

`others.json` also has two lines that are not on the page. The entry's shares on the same 190 objects: published plane ruled out (none of 10,000 swaps), flat belt 5.7% by chance. Our shares on the 180 objects with error matrices only: published plane ruled out (none of 10,000), flat belt 3.0%. So the flat belt sits near the 5% line of the entry's rule either way.

An earlier test of ours, planned on 24 December (UTC), used only objects without any resonant orbit. It kept 16 new ones and decided nothing. Among the 190 objects used here, 14 have no resonant orbit in our sorting (`our_resonant_share` 0 in `others.csv`). Alone they give 2 Δ ln L 1.94 against the published plane, and 47% of 5,000 swaps fit as badly (in Python: `from others import *; print(test(ours == 0, ours, 5000))`). The 85 objects with a share of at most 0.1, counted without weights, give 21.18, and none of 2,000 swaps fits as badly (`print(test(ours <= .1, 0*ours, 2000))`). Cuts at 0.05, 0.2 and 0.5 give 15.74 (45 objects), 27.27 (113) and 43.02 (160), each with none of 1,000 swaps. In these four samples a flat belt fits: 32%, 29%, 15% and 9% by chance. Looser rules tried afterwards gave strengths of 0.6 to 2.7, and all those above 1.6 pointed away from the published side. So the direction of the second result was known to us when we wrote the plan for the test shown here.

# How it was checked
Claude AI agents did the work in separate steps with separately written programs: a first measurement; an attempt to break it; a re-measurement by an agent that was given the question but not our numbers; and on 27 December a new calculation from the raw orbits with another integrator and another fit. For the 46 all give 2.62 with places of 2025 May 5 and 1.21 to 1.31 where found, depending on the discovery dates. All these programs were written by AI agents of the same family, so their agreement does not rule out a shared mistake.

# Sources
- Li, Mohammad and Salunkhe 2026, the parent entry on Skydex (2026-12-25): object list, discovery dates and resonant shares in `others.csv`
- Siraj, Chyba and Tremaine 2025, MNRAS 543, L27, arXiv:2508.14156
- Väätäinen 2026, code and data for "How significant is the warp of the distant Kuiper belt?", doi:10.5281/zenodo.23296659 (CC BY 4.0)
- Qin and Li 2026, code and data for "Can an inclined terrestrial 'Planet Y' warp the observed distant Kuiper belt?", doi:10.5281/zenodo.25174175
- Bolle 2026, support record with a Planet Y re-test (file 03-planet-y.md), doi:10.5281/zenodo.25661461
- SBDynT, used by the entry for its resonant shares: Spencer et al. 2026, AJ 171, 336; Volk and Malhotra 2025, arXiv:2405.05185
- Further earlier work is listed in the parent entry
- Skydex entries that gave the ten orbits: eight by Nikhil Vinay Sharma; 2022 TW58 by Joshua Wolk, Will DePue and Luke Farritor; 2026 DB67 by J. Cody
- Minor Planet Center; JPL DE440 (Park et al. 2021)
