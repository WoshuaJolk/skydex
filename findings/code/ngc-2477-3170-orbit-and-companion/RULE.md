# The rule, as written before the DR4 positions were opened
Known then: published period 5110 +- 132 days (16 velocities); with 26 Gaia DR4 velocities 5728 +- 31 days. Velocity chi2 at a fixed period: 192.9 at 5110, 25.1 at 5728, 45.2 at 11500. Resampled velocities went to about twice the period in 13 per cent of 400 draws.

**Earlier rule, not met.** The star came from a first test on velocities only: would at least 5 of 77 listed long orbits miss DR4 and get a period three times better? Three stars did, so that test failed and this star was held. The rule below is a new one. It was set after that, for this star alone, and it scores data the first test did not use.

**Seen before the rule.** DR4's summary acceleration row for the star had been printed in a table listing. It was not compared with any orbit. No along-scan position had been loaded. The position file was on disk ten minutes before the rule was saved, because the control needs its times, angles and errors. The control's parallax, 0.643 mas, is the one in the acceleration row.

Model: two sets of velocities with their own zero points, and along-scan positions (place, proper motion, parallax), fitted together. The period is fixed on a grid and the rest is free. Each position error gets 0.05 mas added in quadrature (taken over from an earlier test of ours on another star).

Pass needs all four:
- (a) D(5110) - D(5728) >= 25, where D is the chi2 of the joint fit less the chi2 of the velocities alone at that period;
- (b) the best joint chi2 above 8000 days is at least 25 above the best one;
- (c) the best joint period is between 5578 and 5878 days;
- (d) position chi2 per transit of the best fit is at most 2.

Control (made-up positions at the real times, angles and errors, random node and tilt, 20 sets each; (a) and (b) scored), run before the positions were opened: true period 5728 passes 19 of 20, 5110 passes 0 of 20, 11500 passes 0 of 20. Output: control.csv.

# Result: one run, all four passed
(a) 173.6; (b) 57.0 on the grid, 53.9 with the period free; (c) 5748 days; (d) 0.25.
The errors with the 0.05 mas floor are too large (d is far below 1). With no floor: (a) 312.7, (b) 62.8 with the period free, (d) 0.94. The rule is judged with the floor as written.
