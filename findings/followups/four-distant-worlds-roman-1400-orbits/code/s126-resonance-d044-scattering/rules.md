# D026, D044, S126: class and stability. Rules, version 1, fixed 2026-12-31 before any run of the three
Asked for by the owner ("start with 1"). Nothing here goes to the loop. Nothing is published without the owner.
Known before writing: both published orbits of each object, that S126 lies 0.02 au from the 3:5 resonance and D044 0.4-0.5 au inside 1:3, D026 near 2:15 (all on our page), and the D031 work. Nothing had been simulated for the three.
## Questions
1. Class: resonant, scattering, or neither (classical / detached)? 2. Stage 2 only: does the orbit last 1 billion years?
## Input
- **P (published):** James Guillochon's refit, five-orbits-older-images/orbits.csv, main at 0ceafad2f, state at JD 2461398.8 TDB. The nominal orbit is copy 0.
- **O (ours):** our own orbit with its covariance, orbits-d026-d044-and-check/orbits.csv, state at MJD 61400.0 TDB, carried back 1.7 days to the epoch of P with the planets (IAS15).
- Before any run the elements must reproduce both tables (a to 0.002 au, e to 0.0001, i to 0.001 deg, q to 0.002 au).
- **Every result on D026 holds only if its link is right** (arc 2.5 years, the least certain of the fourteen). This is said wherever D026 is named.
## Setup
Sun with the inner planets' mass and four giants (JPL Horizons DE441, the file of the D031 work); objects massless; REBOUND 4.6.0, MERCURIUS (needed: D044 comes inside Neptune's distance), step 0.4 yr. Barycentric ecliptic elements every 5,000 yr. No Planet Nine, Galaxy, passing stars, Pluto.
## Copies (own random seed for each object and set)
- P: nominal + 60. a +-0.2 au (D026) or +-0.04 au (D044, S126), the parent page's own least errors; q +-0.02 (D026), +-0.008 (D044), +-0.006 au (S126), about 10 x formal, D026 about 1 x; angles +-0.001 deg; distance today +-0.006 au.
- O: 40 from our full covariance. For D044 the two published a differ by 0.14 au, so the two sets are never merged.
- S (scan, evenly spaced, all else nominal): D026 a 113.9-116.2, 24 orbits; D044 a 61.6-63.4, 37 orbits; S126 a 42.00-42.60, 31 orbits.
- B (base rate): 60 orbits with the a, q and i of P's copies and random node, perihelion direction and place on the orbit.
## Definitions
- **Neptune's a** = the mean over the run, from the simulation. Resonance centres: a_N (m/n)^(2/3) times the cube root of (total mass / Sun + Neptune).
- **Angle** m*lambda - n*lambda_N - (m-n)*varpi. **Held** in a window = an empty sector of 40 degrees or more in all samples of the window. The size of the sector is always reported.
- **Resonances tested:** all m:n with n up to 5 (D026) or up to 7 (D044, S126), order m-n up to 12 for D044 and S126, centre within 1.5 au.
- **Change of a:** D026: samples beyond 100 au from the Sun, as for D031. D044, S126: means over 100,000 years.
- **Class** (Gladman et al. 2008, 10 Myr), in this order: *resonant* = held in one resonance for all of the first 10 Myr; *scattering* = a leaves its first value by more than 1.5 au within 10 Myr; else *classical* (e below 0.24) or *detached*. For D026 Khain et al. 2020 too (100 Myr, 3.75 per cent of a; made for a above 100 au only). If tests differ, both are said.
- **Later:** the same windows of 10 Myr up to 100 Myr; share held in each.
- **Lost** (Stage 2): first sample with q below 15 au, a above 2,000 au, or unbound.
## Controls: classes of Bannister et al. 2018 (OSSOS, VizieR J/ApJS/236/18, table 3), JPL orbits of today, nominal + 4 copies (a +-0.005 au), 10 Myr, judged before the three are run
| Set | Objects | Pass |
|---|---|---|
| 3:1 | 2011 US411, 2013 UB17, 2004 VU130 | nominal held in 3:1 for 2 or more of 3 |
| 5:3 | 2013 SU100, 1999 CX131, 2001 YH140, 2003 YW179 | nominal held in 5:3 for 3 or more of 4 |
| classical | 2013 UM17, 2004 SB60, 2012 UN177 | none held in 5:3, none scattering |
| Neptune crossers | 2004 VH131, 2015 RW245, 2003 QW113 | all scattering |
| large orbits | 2007 LH38 scattering; 2008 JO41 detached; 2007 TC434 9:1 | 2 or more of 3 as published |
A miss is looked into and told, also when the set passes; today's JPL orbit may differ from that of 2018.
**Numbers:** (a) the crossers and 5:3 members over 30,000 yr, step 0.2 yr and IAS15 against standard: a within 0.05 au, q within 0.05 au outside encounters; (b) all control objects 10 Myr with IAS15: the same class for 14 or more of 16; (c) no drift of the planets' energy above 1e-6.
**If the three show locks:** the same orbits with Neptune massless (20 copies) must lose them.
## Words allowed
Without "probably" only if the nominal and 95 per cent or more of both P and O agree. Otherwise shares. "Resonant" also needs B: if half or more of the random orbits are held, being held says little, and this is said. Nothing on Planet Nine, origin or cause. All results are told, whatever they are.
## Stages
1: controls, then 10 and 100 Myr for the three; numbers to the owner. 2: 1 Gyr for those the owner picks. Machine: at most 4 low-priority processes while the loop runs.

# Amendments to RULES.md (0bfd4edf3ea6...)
**A1, 2026-12-31 11:16 local, before any run of the three.** Numbers test (a) FAILED for the three Neptune crossers: a differs by up to 1.6 au after 30,000 yr between step 0.4, step 0.2 and IAS15 (limit 0.05); q by up to 0.25. It passed for the 5:3 members and classicals (0.0003 au) and, tested as well, for the three large orbits (0.0456 au at most, beyond 100 au). Cause (chaos.py): not chaos. IAS15 against itself with the start moved by 0.00001 au stays within 0.02 au for 4 of 6 orbits looked at, MERCURIUS at 0.4 yr does not, and at 0.2 yr it is mostly 4 to 9 times better or more: the step is too coarse for orbits that meet Neptune. (2003 QW113 also has a real close pass, 1.6 Hill radii, where every pair of runs parts.)
So **D044 only:** first 10 Myr of all four sets with IAS15; 10 to 100 Myr (P and O) with MERCURIUS at step 0.1 yr, whose shares in the first 10 Myr are compared with IAS15's and told. D026 and S126 keep the rules' setup. The failed test is said in any report.
Note, 11:26: runs are split into parts (pool.sh, merge.py) to save time; the setup is unchanged. MERCURIUS controls read 11:26: 16 of 16 nominal classes as published. IAS15 samples now fall on fixed times. Each orbit is compared with Neptune's place in its own part (merge.py).
**Controls judged 12:00 local: PASS (16 of 16 classes as published, the same with both integrators; energy no drift; numbers test (a) failed for the crossers, see A1). The three started after this line.** Output: controls_result.txt; analysis ana3.py 73dec11fa7ff
