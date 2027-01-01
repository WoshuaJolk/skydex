# The rule
Saved 2027-01-01 17:32 EST, before the velocities were compared with any other orbit and before any DR4 position or single velocity of these stars was opened. Known then: the 2018 orbits, the DR4 orbits, and the plotted places of the 2018 points.

For HIP 40479 and HIP 43004, each alone, all needed:
- (a) positions alone, full orbit, period held near each value: listed period worse than DR4's by chi2 of at least 25.
- (b) older velocities from the 2018 figure. Date = T0 + P_listed x (phase + n), n free for each point inside 2012.0 to 2017.83. Orbit held at the fit of DR4 velocities and positions, one zero point free: rms of the normal-weight points at most 1.2 km/s.
- (c) the same with velocities shuffled among the points, 2,000 times: at most 2 as good.
- (d) the same with the orbit moved in time: best shift within 2 days of zero.
- (e) HIP 40479 only: HARPS velocity within 1.5 km/s of the DR4 orbit and more than 2.5 from the 2018 one.
- Control, run first: figure points of four stars of the same paper whose period agrees with DR4 (HIP 79234, 12444, 73700, 104514), with their DR4 orbits: rms at most 1.2 km/s (or 1.5 times the paper's) in at least three.

HIP 1063 and HIP 113770: only (a) and the DR4 velocities, since the older velocities were not available.

# Result, one run
| | Control | (a) | (b) | (c) | (d) | (e) | |
|---|---|---|---|---|---|---|---|
| HIP 40479 | 4 of 4 | 3164 | 0.75 | 0 | 0.0 d | -55.20; orbits say -55.16 and -59.68 | pass |
| HIP 43004 | | 34964 | 0.66 | 106 | -2.0 d | | fails (c) and (d) |
| HIP 1063 | | 894 | | | | | Gaia only |
| HIP 113770 | | 19 | | | | | positions do not decide |

The first run of the joint fit read a wrong column as the position and gave a chi2 near 400,000. (a) does not use that code. The corrected run is the one shown.

Added after the result, not in the rule: the free period scan (scan.py). Without any velocity, the positions pick 43.68 d for HIP 40479, 117.66 for HIP 43004 and 15.98 for HIP 1063. For HIP 113770 they pick no period.
