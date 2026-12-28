# (6562) Takoyaki: details behind the post

**Data used in the fit.** TESS 2018 and 2020 and five seasons of ZTF. The model is two spheres with equal surfaces on a circular orbit, using the real directions of the Sun and Earth. Gaia's period was not used.

**The timing test (`check_dips.py`).** The orbit was fixed first, then compared with 3,606 readings from Gaia and the Minor Planet Center. The Center's copies of TESS and ZTF were left out. 956 readings fall inside a predicted dip. As a control, the prediction was moved round the orbit in steps of 0.2 hours, leaving out the hour either side of the right time. None of those 145 timings did as well.

| Unused readings | Number | In a dip | Dip strength (1 = as predicted) | Timing offset |
|---|---|---|---|---|
| Before 2018, back to 2000 | 1,062 | 263 | 0.82 +/- 0.05 | 0.0 h |
| Gaia DR4, 2017-2020 | 41 | 15 | 0.64 +/- 0.15 | -0.2 h |
| 2018 to April 2026 | 2,503 | 678 | 0.90 +/- 0.02 | 0.0 h |

Real asteroids are not spheres, which may be why the dips are a little shallower than predicted. Gaia's value rests on only 15 readings in dips. Four Gaia readings on 28 March 2019 are faint when no dip is due, and we cannot explain them.

**The 2.28-hour signal (`check_spin.py`).** It is there in two separate reductions of the TESS 2018 images, and none of 1,000 shuffles of 3-hour blocks came close in either. TESS took one image every half hour, which is often enough: planted signals of the same size were found 100 times out of 100. In the noisier 2020 data the signal is not detected, but only 10 of 100 planted signals were found there, so that says little. The script covers the first 2018 reduction and its shuffles. The second reduction, the 2020 data and the planted signals were tested separately and are not in these files.

**One turn or two?** We see two humps every 2.28 hours. Most asteroids show two per turn, so 2.28 is probably one full turn. A 4.55-hour spin would need four humps, and there is only a weak hint of that, which chance would match about 5% of the time.

**Density.** The dips need the two centres 4.1 to 4.7 primary radii apart, which gives 0.7 to 1.1 g/cm3. A loose rubble pile spinning in 2.28 hours would need about 2 to hold together. So either the spin is 4.55 hours, or the simple model is off.

**Why the dips are unequal.** When the companion is in front, it hides one part of the primary while its shadow darkens another. Near the middle of the TESS 2018 run, each takes about 19% of the light in the model, and together 27%. They overlap less at other viewing angles, and the dip is then deeper. When it is behind, the most that can be lost is its own light, about 18%.

**How deep is the deep dip?** Two ways of processing the same TESS images give 0.42 and 0.31 mag. The model's deep dip changes from 0.51 to 0.33 mag as the viewing angle shifts during that month, and averages 0.39. Its shallow dip stays at 0.22, and was measured at 0.21 both ways. The second version has few points at the bottom of the dip, which explains part of the difference. The timing of the two agrees to about 0.25 hours.

**Between the dips** the light is not perfectly flat. It rises and falls gently by about 0.02 mag, which can be seen in the figure. A slightly stretched companion that keeps one face towards the larger body could do this, but we have not tested that.

**Why not one rock?** The deep dip lasts 3.7 hours from start to finish, averaged over the TESS 2018 run. A smooth single rock turning in 31.2 hours would take about 15.6 (the dashed line in the figure). For any shape without hollows, if brightness follows the area we see, the shortest possible dip is 7.2 hours for a 25% loss and 8.2 hours for 32%. Deep hollows that cast shadows could make it shorter. Two touching lobes would overlap from our view nearly all the time, and would show no separate fast signal.

**Sizes.** NEOWISE measured 3.8 +/- 0.2 km for both together. With equal surfaces that makes them about 3.5 and 1.6 km across.

**One in seven.** Pravec & Harris (2007, Icarus 190, 250) give about 15% for asteroids near Earth. Pravec & Scheirich (2012, "Small binary asteroids and prospects for their observations with Gaia") say the fraction is similar for main-belt asteroids 3 to 8 km across, citing Pravec et al. (2011).
