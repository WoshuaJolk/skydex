# J1112+0908: files

Star A is the red dwarf (Gaia DR4 3867046926772461312). Star B is the K star 3.34 arcseconds away (Gaia DR4 3867046926772461440), 1,170 astronomical units on the sky at its distance. Parallaxes 2.99 ± 0.07 and 2.853 ± 0.012 mas; the motions on the sky differ by 0.66 mas a year.

| file | what it is |
|---|---|
| `measure.py` | reads the tables, prints every number of the page, writes `numbers.json`, `colour.csv` and `velocity_scan.csv` (under a minute) |
| `make_figure.py` | draws the figure from the tables |
| `prepare.py` | how the tables were made from the public files (not needed to repeat the numbers) |
| `gaia_visits.csv` | Gaia DR4 G flux of both stars on every visit; times are Gaia's (TCB, BJD - 2455197.5); `clean` = no bad flag |
| `gaia_spectra.csv` | Gaia DR4 per-visit BP and RP spectra of both stars, moved to whole sample numbers, with errors |
| `wavelengths.csv` | wavelength of each sample, from the DR4 table in GaiaXPy 3.0.0 |
| `colour.csv` | faint spectrum, added light, their ratio, and the same for star B |
| `comparison_stars.csv`, `comparison_curves.csv` | 19 other red variable stars from our own list of Gaia periods, chosen by colour (BP-RP 1.8 to 2.7), absolute brightness, period (0.12 to 0.30 days) and swing (0.30 to 0.75 mag) |
| `tess.csv` | TESS sectors 45, 46 and 72, stars A and B together, in 10-minute steps |
| `sdss_exposures.csv`, `sdss_wide.csv` | the two SDSS exposures (file spec-101436-60703-63050395171621811), seven red dwarfs moved to rest with their Gaia velocities, a K3 dwarf (spec-020957-59706-27021598160604552) and the night sky |
| `templates.csv` | the seven red dwarfs |

How the colour is measured: at each wavelength a straight line of the flux against Gaia's G flux of the same visit. The value at G 17.66 is the faint spectrum, the slope is the added light for each doubling of G. No period is used. The ratio of the two peaks at 681 nm (1.74 ± 0.12), dips at 760 nm (0.65 ± 0.05), peaks at 860 nm (1.07 ± 0.04) and falls to 0.21 ± 0.17 at 1,010 nm. The added light itself, corrected for the instrument with star B as a 4,900 K body, peaks at 854 ± 6, 695 ± 4 and 590 ± 5 nm (other analyses: 850 to 854, 693 to 697, 585). The peak near 585 to 590 nm is the least certain: it lies near the red end of the BP instrument, and the added light at 565 to 590 nm is only 0.7 times the error above that at 600 to 630 nm. The rise from 530 nm is 4.7 times its error. The drop from 695 to 760 nm is 2.6 times its error (2.3 or 2.8 with star B at 4,500 or 5,300 K).

Controls
- Star B on the same visits: change of 0.5 % for each doubling of A (typical error 1.5 %, largest 4.1 %).
- 100 stand-ins whose added light is a true copy, with the real residuals dealt out again: misfit 58 typically, 165 at most; the star has 633.
- Spread of the ratio between 650 and 1,000 nm: 1.22 for J1112+0908, 0.14 to 0.58 for the 19 comparison stars.
- Each hump alone, and the visits split by the direction of Gaia's scan, show the two red peaks and the dip.
- Velocities: templates measured against each other miss by 5.4 km/s; six night-sky lines move by at most 1.0 km/s between the exposures. Single wavelength regions scatter by about 25 km/s in the first exposure and 10 in the second, so the masses use 10 km/s of extra error in each.

Further limits
- SDSS DR20 gives these velocities for the two exposures added together: -110.3 ± 7.7 km/s (`XCSAO_RV` in the spectrum file), -99 ± 5 from the redshift fit (`Z`), and -52.6 ± 8.9 from the BOSS-Net method (`bn_v_r` in table `boss_net_boss_visit`, which carries a warning flag). SDSS took a third exposure of this field that night, 380459, but its plan had no fibre on this star.
- Four analyses of the same two exposures: first exposure -46, -56, -61 and -68 km/s; second -176 to -177. Difference 109 to 131.
- Partner in suns for a red dwarf of 0.30 / 0.35 / 0.42 suns, edge-on orbit, middle and 95 % range. From the change alone: 0.55 (0.34 to 0.84), 0.59 (0.37 to 0.89), 0.64 (0.41 to 0.95). From the second exposure against star B: 0.52 (0.43 to 0.63), 0.56 (0.46 to 0.67), 0.61 (0.50 to 0.72). With the first velocities of the other analyses, the lowest limit from the change alone falls from 0.34 to 0.29, 0.27 and 0.23. From both against star B: 0.82 (0.59 to 1.13), 0.86 (0.62 to 1.19), 0.92 (0.67 to 1.26); two other analyses give 0.70 to 0.81.
- An ordinary star of 0.45 suns would give 1.32 times the infrared (K band) light of the whole pair with star A's parallax, 1.20 times with star B's better one. Two ordinary stars of 0.30 and 0.43 suns, the lowest limit if the pair moves with star B, would give 1.56 times that light with star B's parallax; stars of 0.30 and 0.34 suns 1.23 or 1.12 times. The velocity change alone also allows a smaller partner, which this test does not exclude. Relation of mass and light: Mann et al. 2019.
- If all the infrared light (UKIDSS K 13.864) is the red dwarf's, it has 0.40 suns (Mann et al. 2019); the calibration carries a few per cent of error, so 0.42 is used as the upper end.
- A test for the bands in the SDSS spectra themselves (second exposure = grey copy of the first + light of star B + the light Gaia sees) finds them with the right sign (misfit 155 to 127 for 122 steps) but at 0.27 of the expected size; another analysis found 0.31 to 0.39. The two exposures also differ by an unexplained grey factor of 1.19. SDSS marks the quality of this field as bad (`FIELDQUALITY`), and each of the two exposures as excellent.
- Two Chandra observations point near the star, but its place was outside the part of the detector that was read out, or on its very edge. They set no limit.
- GALEX lists a faint ultraviolet source (NUV 20.74 ± 0.24) 0.6 arcseconds from star A. How much of it is star B's light was not worked out.
- The faintest visits near phase 0.19 to 0.24, where the velocities put the red dwarf in front (0.23, range 0.20 to 0.25), have G 17.64 to 17.67, except one at 17.53. The star is just as faint half a cycle later.
