---
parent: gaia-dr4-exoplanet-host-companions-ruwe-audit
id: second-neighbours-carry-first-label
title: "49 second neighbours carry the label of the first"
kind: follow-up
author: "Tim Swanson"
date: '2027-01-01'
summary: "In diluted_transiting_planets.csv, 49 of 741 neighbours are not the host's best_comp but have its comp_cpm label. Seven of them read BOUND_CPM while DR4 puts them at another distance. The 52 main planets are not affected."
evidence:
- label: Labels
  value: "741 host and neighbour pairs; 49 list a star other than best_comp in dr4_flagged_exoplanet_hosts.csv. All 49 have the same comp_cpm as best_comp (26 UNBOUND_BG, 9 BOUND_CPM, 14 empty)."
- label: BOUND_CPM, but parallaxes differ by more than 15 sigma
  value: "Kepler-438, Kepler-553, Kepler-975, Kepler-1093, Kepler-1802, NGTS-10, TOI-209."
- label: Example, Kepler-1093
  value: "Parallax of the host 0.914 mas. Neighbour at 2.91 arcsec: 1.011 +- 0.038 mas, same motion, a likely pair. Neighbour at 3.29 arcsec: 0.042 +- 0.037 mas, a background star."
- label: Not affected
  value: "None of the 49 is among the 52 new planets with a magnitude difference up to 2.5. Dilution and radii do not use the label."
---

The likely cause is that the label was stored once per host and then copied to each of its neighbours. To repair the column, compare parallax and proper motion for each neighbour separately. We noticed this while comparing the file with our own list of [neighbours of Kepler planet hosts](https://skydex.org/kepler-host-neighbours-gaia-dr4).
