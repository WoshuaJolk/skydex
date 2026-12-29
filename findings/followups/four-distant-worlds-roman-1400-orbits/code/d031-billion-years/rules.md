# R1400-D031: does its orbit last? Rules, version 2, fixed 2026-12-29 before any run of D031 or a control
(changed once from a first version, after a second opinion and after reading Khain et al. 2020 and Bannister et al. 2017; nothing had been run except starting values and a speed test)
Input: page four-distant-worlds-roman-1400-orbits at commit 64eddd892 (@guillochon), orbits.csv. The page is read again, and Skydex searched for "D031", just before the result is shown; if the orbit moved by more than 0.2 au or 0.004 au in q, or someone published this, that is said first.
## Questions
1. Class. 2. Does it survive 1 Gyr, and how far do a and q wander? 3. Is it held by a resonance of Neptune?
## Setup
Sun (with the inner planets' mass) and four giants, JPL Horizons DE441 vectors and masses at 2461398.8 TDB; D031 and copies massless; REBOUND 4.6.0; WHFast, step 0.4 yr. Barycentric elements. a is taken only at samples with r above 100 au. No Planet Nine, Galaxy, passing stars or other small bodies. Checked at the start: a 238.965, q 43.418 as published; Neptune a 30.05.
## Copies
Nominal and 100 copies: a +-0.2 au (the page's advice, 3 x the formal error), q +-0.004 au, i, node, perihelion argument +-0.001 deg, distance today +-0.006 au. The page gives no covariance. Second set: 20 copies with a +-2 au.
## Definitions
- **Excursion** = largest |a(t) - a(0)|, a(0) = first sample beyond 100 au.
- **Class, main test** (Khain et al. 2020, for a above 100 au): 100 Myr; scattering if excursion / a above 0.0375 (9 au). Also reported: Gladman et al. 2008: 10 Myr, 1.5 au. If the two differ, both are said, never one alone.
- **Lost** = first time q is below 33 au or a outside 50 to 2,000 au at any sample (0.1 Myr); a lost copy counts as lost for good, whatever it does later. This keeps every counted copy more than 3 Hill radii from Neptune's orbit, where WHFast is not valid.
- **Resonance list:** all m:n with Neptune, n up to 5, centre within 1 au of 238.96. Angle m*lambda - n*lambda_N - (m-n)*varpi, 2 kyr samples of the first 10 Myr. **Librates** = an empty sector of 40 degrees or more during all 10 Myr. Resonance is tested before class.
## Controls, run and judged before D031
A. 2013 SY99 (JPL), 20 copies, 1 Gyr: published (Bannister et al. 2017): survives, a wanders about 250 au over 4 Gyr, thus about 125 au over 1 Gyr. Pass: half the 16-84 per cent range of a at 1 Gyr between 40 and 400 au, 15 or more of 20 survive.
B. 2012 VP113 (JPL), 20 copies, 1 Gyr: published as not moving by diffusion. Pass: excursion below 9 au in all copies.
C. Made-up D031 with q 34 au, 20 copies, MERCURIUS, 100 Myr. Pass: 15 or more scattering.
D. Numbers, on 2012 VP113 and the q = 34 case, 30,000 years: step 0.2 yr and IAS15 against the standard setup: a within 0.1 au (0.5 au for q = 34), q within 0.01 au (0.05). Planets' energy to 1e-7.
E. Pluto, 3:2: the test must say "librates"; and must not for 5:3 and 7:4.
A control that fails: no D031 run until the cause is found.
## Words allowed
"Detached" / "scattering" / "resonant" if the nominal and at least 95 of 100 copies agree; otherwise the shares. "Lasts": the share not lost at 1 Gyr. No statement on Planet Nine, origin or cause. All results are reported.

# Later notes, all written before any run of D031
A1, 2026-12-29 09:30 local, before any run of D031. Control D asked for the planets' energy "to 1e-7". The momentary error at a 0.4-yr step wobbles by up to 1.3e-6 and so misses that limit. It does not drift: averages over 20,000 years stay within 4e-9, at half the step the wobble is 4 times smaller, and a and q of the test orbits agree between steps and with IAS15 (control D's main test, passed). New wording: no drift of the average above 1e-7. The original limit was missed; this is said in any report.
Controls so far: C pass (20 of 20 scattering, excursion 38-367 au), D pass on a and q, E pass (Pluto 3:2 empty sector 190 deg; 5:3 and 7:4 1 deg).
A pass (half range 243.9 au at 1 Gyr, 20 of 20 survive; my rough expectation was 125, limits 40-400), B pass (excursion 0.0 au). All controls judged 10:07 local; D031 started after this line.

(Copy for publication: a few lines about how the work was organised are left out, and one name is replaced by a handle. No rule, limit or number is changed.)
