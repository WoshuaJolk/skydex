# Two pulsating stars with companions: what each file is

Times are BJD (TDB). Delays are in seconds against a steady clock with a pulse of 0.26585 days (SB 796) or 4.6386 days (V1397 Cyg); their zero point is arbitrary. Positions are milliarcseconds along the direction in which Gaia scanned the star.

| File | Content |
|---|---|
| pulse_times_sb796.csv | 70 timings: ASAS-SN 44 (V and g), TESS 4, SuperWASP 5, Catalina 6, Gaia's own light curves 11 |
| pulse_times_v1397cyg.csv | 35 timings from ASAS-SN |
| sky_positions_*.csv | single positions from the Gaia DR4 epoch astrometry: value, error, scan angle, parallax factor, and whether it was used (1) or lies more than 4.5 standard deviations off (0) |
| velocities_v1397cyg.csv | 14 velocities from Gaia's spectrometer; 1 km/s was added to the errors in quadrature |
| gaia_dr4_values.csv | the orbits, parallaxes and companion masses in the Gaia DR4 catalogue |
| comparison_stars.csv | 26 other RR Lyrae stars and SB 796, tried with the orbit of SB 796 (ASAS-SN) |
| verify.py | recomputes the quoted numbers (standard library) |
| orbit_tools.py, make_figure.py | the same fits with numpy and scipy, and the figure |
| time_pulses.py | from the light curves to the timings (numpy, pandas, astropy) |
| searches.json | log of the searches |

The light curves are public but not in this folder. time_pulses.py expects them under these names: asassn_sb796.csv and asassn_v1397cyg.csv (ASAS-SN Sky Patrol V3), catalina_sb796.csv (Catalina Surveys DR2, object 3041012021168), superwasp_sb796.csv (SuperWASP first public release, 1SWASP J020229.05-402225.9), gaia_sb796.vot (Gaia DR4 epoch photometry), tess_sb796_s0003, s0030, s0097 and s0104.fits (MAST: SPOC for the first two, QLP for the others).

## How the numbers come about
- **Timing.** Each light curve is cut into stretches of 100 days (V1397 Cyg: 120; Gaia: 230; SuperWASP, Catalina and TESS by season or sector). In each stretch the pulse keeps its shape; height, shift and a zero point per camera are fitted.
- **Orbit in the pulses.** Delay = constant + drift + slow period change + zero point per data set + size times the distance along the line of sight. The zero points are held to 0 within 200 seconds, those of Gaia BP and RP within 300. "Size" is a sin i in light-seconds.
- **Extra scatter.** The timings scatter more than their formal errors. Added in quadrature: ASAS-SN V 100 s, g 70 s, Catalina 150 s, SuperWASP 80 s, TESS 50 s, Gaia G 40 s, BP and RP 60 s; V1397 Cyg 200 s. These values were chosen so that the fit with an orbit has a chi-squared near the number of timings, so chi-squared tells how much better the orbit is, not how perfect it is.
- **Orbit on the sky.** Place, parallax, steady motion and an orbit are fitted to the single positions, with 0.03 mas (V1397 Cyg: 0.06) added to the errors.
- **From angle to light-seconds.** Parallax of the catalogue with its tentative correction: 0.234 + 0.068 mas for SB 796, 0.234 + 0.056 mas for V1397 Cyg. Without the correction the sky sizes would be 29 and 24 percent larger.
- **Which half is far.** Positions on the sky cannot tell the two halves of an orbit apart. The pulses can: SB 796 was farthest from us in 2005, 2012, 2018 and 2025. For V1397 Cyg the pulses and the velocities pick the same half.
- **Companion of SB 796.** 0.75 (0.66 to 0.87) solar masses for a pulsator of 0.65; 0.69 for 0.55 and 0.80 for 0.75. The companion mass in the Gaia catalogue (1.1 to 3.2) goes with a star of 2.1 solar masses, too much for an RR Lyrae star.
- **Other RR Lyrae stars.** The orbit of SB 796 may move within Gaia's errors and take any size. Thirteen stars have drifting pulses (chi-squared above 5 per timing without an orbit); with this orbit it stays at 2.6 or more, against 1.2 for SB 796. V2369 Cyg (Gaia DR4 2052128918706818944) comes near with 3.0 and a large improvement; it has a similar orbit of its own in Gaia DR4.
- **Is SB 796 a pulsator?** Its light varies 1.64 times as much in Gaia's blue band as in the red, and neighbouring pulses in TESS are alike, so it is no contact binary of twice the period. Gaia's own light curves show the same delays, so the delays do not come from a neighbour in the coarse pixels of the other telescopes.

## Limits
- Fitted alone, pulses and sky differ for SB 796 in eccentricity (0.45 +- 0.06 or more, against 0.28 +- 0.07) and size (703 +- 22 against 586 +- 60 light-seconds). One orbit for both costs 10 in chi-squared for four shared numbers.
- A slow period change (0.09 +- 0.01 days per million years) is needed to join 2005 to 2010 to the later years.
- Gaia's velocities of SB 796 have errors of about 33 km/s each and cannot test the expected half range of 6.5 km/s.
- V1397 Cyg: the pulses alone were not used to find the period; the test is whether Gaia's orbit appears in them with the right size and sign.
