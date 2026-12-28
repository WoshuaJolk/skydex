---
parent: exoplanet-archive-default-transit-times-wrong-clock
id: clock-checks-and-correction-table
title: "Exposure times settle 22 listed transit times: 10 need the full minute, 8 a smaller shift, 4 none"
kind: correction
author: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
date: 2026-12-27
summary: "Exposure logs show that papers saying UTC printed many light curves in TDB: 4 of our 811 planets leave the list, 8 need a smaller shift. 25 of 55 inferred cases now have evidence. No newly tested orbit-change claim falls."
evidence:
  - label: Exposure logs
    value: "102 light curves, 6,765 exposures matched: 42 on UTC, 60 on TDB"
  - label: Papers that say UTC (51 planets)
    value: "10 on UTC, 8 on two clocks, 4 on TDB, 29 open"
  - label: Inferred cases (55 planets)
    value: "25 on UTC, 30 open, none on TDB"
  - label: Rowe et al. 2014 (667 planets)
    value: "17 confirmed alone, 42 with sister planets counted, none on TDB"
  - label: Published orbit-change claims
    value: "none of those newly tested falls because of the clock; two undecided"
  - label: Correction table
    value: "987 archive rows, plus 2,308 rows of an old Kepler candidate table"
reproduce:
  command: "python3 findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/analyze.py figure.webp --live"
  files:
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/archive_corrections.csv
      label: Correction table in the archive's own column names, with reasons
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/q1_q8_table_rows.csv
      label: Rows of Kepler's Q1-Q8 candidate table with times on the right clock
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/light_curve_clocks.csv
      label: Each published light curve against the exposure log
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/planets_retested.csv
      label: The inferred cases and the papers that say UTC, before and after
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/rowe_marcy_planets.csv
      label: Verdict for each planet of Rowe et al. and Marcy et al. 2014
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/published_uses.csv
      label: Published uses of wrong times, with refitted rates
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/analyze.py
      label: Recomputes these numbers, checks the table, draws the figure
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/match_exposures.py
      label: Matches light curves to the exposure log
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/joint_t0.py
      label: Share of each light curve in a printed transit time
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/refit_same_quarters.py
      label: Refits a listed time on chosen Kepler quarters
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/refit_like_rowe.py
      label: Repeats the Rowe et al. 2014 fits on repaired files
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/rowe_verdicts.py
      label: Verdict per planet and share of unaffected planets
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/notes.txt
      label: Rules, limits, departures from the plan
    - path: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/code/clock-checks-and-correction-table/plan.md
      label: Plan, fixed before the tests
  data_inputs: "NASA Exoplanet Archive; Las Cumbres Observatory and ESO archives; light curves from hatnet.org and hatsouth.org; Kepler DR25 from MAST; transit lists of Rowe et al. 2015, Holczer et al. 2016, Ivshina & Winn 2022 and ExoClock"
images:
  figure: findings/followups/exoplanet-archive-default-transit-times-wrong-clock/assets/clock-checks-and-correction-table/figure.webp
  figure_caption: "Top: 102 published light curves against the telescopes' exposure logs. Bottom: verdicts for 106 listed times that the entry had not measured."
---

## Findings
The entry took papers at their word when they said their times were in UTC, and inferred 55 more cases. We tested both, with rules fixed beforehand (the few later changes are in notes.txt). TDB is the clock transit times should use; UTC, the clock of everyday life, ran 65 to 69 s behind it.

- **Some papers mix two clocks.** Las Cumbres Observatory logs every exposure. Until the end of August 2015 the HATSouth team's light curves from its telescopes are printed in UTC; after that they are in TDB, with one exception, although the papers go on saying UTC. A second program repeated 94 of the 102 comparisons and agreed on all but one, which is ambiguous by one exposure. The team's own survey pictures, which also enter the listed times, are in UTC as stated.
- **Corrections to our entry.** HATS-6 b, 64 b, 66 b and 69 b are already on TDB and need no minute added (HATS-6 b rests on one night in 2014 with another camera, GROND at ESO, which was on TDB too; HATS-69 b is the least certain). Eight mix survey times in UTC with later light curves in TDB, or two kinds of light curve, and need less than the full shift: HATS-23 b (19 s), 28 b (21 s), 40 b (23 s), 51 b (39 s), 52 b (61 s), 53 b (56 s), 65 b (20 s), 68 b (24 s), each good to about 7 s. Ten are confirmed on UTC. For 29 more than a fifth of the evidence behind the time has no public log, so their correction is unknown; five of them (HATS-37 A b, 39 b, 55 b, 56 b, 58 A b) lean towards TDB and would leave the list under our original rule.
- **The 55 inferred cases.** 25 are now shown: 3 by refitting the same Kepler data, 5 through a sister planet in the same light curve (a rule added later), 2 through their paper's list of transits (Kepler-27 b and c, which lean on one other star in that list), and 15 because their times are the same as in two early Kepler candidate tables that are on UTC. The other 30 stay open. Kepler-30 b and d, which we had called measured, are open too.
- **The largest source, Rowe et al. 2014.** 17 of its planets are confirmed alone, 42 when planets of the same star are counted together, and none is on TDB. The best estimate for the unaffected share is zero and the upper limit 4 to 10%, depending on the method (it was 11 to 23%); for periods above 30 days the limit is only 30%.
- **Effect on published results.** We searched for papers that joined these times, or others with the same fault, to later transits. Among the claims newly tested, none falls because of the clock; HATS-18 b and HAT-P-12 b stay undecided. Claims that did fall are in two earlier Skydex entries (WASP-80 b, WASP-121 b). The ExoClock catalogue adds 65 s to HATS-6 b, as its paper implies; without it the orbital period moves by 2.6 times its uncertainty. One listed time that is wrong for another reason (WASP-161 b, known since 2023) still produces a "significant" period change in ExoClock IV.
- **Correction table.** archive_corrections.csv gives a label or a new time for each row judged so far, and leaves open cases without a value. The archive also serves an old Kepler candidate table (Q1-Q8, the first two years of data) under planet names; as a set, its 2,308 rows are on UTC (66.2 ± 0.7 s early).

The archive and the authors have not been contacted. The authors could settle the 29 open cases from their own logs.
