# Notes: methods, checks and limits

`python3 check.py` rebuilds the main numbers from the tables here (needs numpy, takes seconds), first for the frozen test and then with corrected distances. It starts from nightly magnitudes: the star
catalogues and images behind them are public but not attached. Numbers marked * come from runs on those files and cannot be rebuilt here.

## Data

| Telescope | Nightly means | Dates | Source |
|---|---:|---|---|
| Gaia, G | 64 | October 2014 to December 2019 | Data Release 4, Solar System observations |
| Palomar 48-inch, R | 62 | May 2009 to June 2014 | Palomar Transient Factory star catalogues, NASA/IPAC Infrared Science Archive |
| Pan-STARRS 1, g r i z y | 29 | January 2010 to February 2014 | Detections table, MAST |
| CFHT MegaCam, r | 3 | 1, 22 and 23 June 2014 | Programme 13BC01 (PI W. Fraser), Canadian Astronomy Data Centre |

These are 158 nightly means per telescope, band and detector, on 126 different UTC dates. Ten Palomar frames in g were not used. One Gaia pass,
10 May 2015, was left out before the test: it is 12% too faint, twice what MK2 and its shadow can take. Haden Wasserbaech noted it first
(skydex.org/makemake-moon-mass). It falls 2.8 h after the predicted middle of a passage. Including it would have raised the result.

## Orbit and predicted dip

Wentao Li's eleven Hubble positions of 2018 to 2026 (skydex.org/makemake-mk2-orbit) were fitted again with separate code. The result is his: 18.04318 ± 0.00025 days,
23,084 km, pole at RA 275.44°, Dec −10.90°. **The events use a second fit** that adds his position of 27 April 2015: 18.04311 ± 0.00024 days, 23,105 km, pole at
RA 275.46°, Dec −10.95°. The eleven-position fit puts the six events 19 to 26 minutes earlier and gives 0.86 ± 0.18 (4.7σ), and 2.4σ for the new events. The predicted dip of a night is an average over 60 orbits that fit within the errors, with diameters of
175 to 250 km for MK2, seen from Earth (disk) and from the Sun (shadow). Makemake's radius is 715 km. Times of mid-event are good to about 1 to 1.5 h.
`predicted_events.csv` lists the 149 passages of 2009 to 2018 with at least a 2% chance that the disk or the shadow touches, for a diameter of 175 km. In 113 of them the disk or the
shadow has a chance of at least one half.

## What was fixed beforehand, and what was not

- The method was settled on nights already seen, among them three events: 29 March 2012, 25 March 2013 and 1 June 2014. `plan.md` was then frozen,
  before the last 58 Palomar catalogues were downloaded. They hold three more events and one passage behind Makemake.
- Two of the three first events had their own frozen tests. Both ended inconclusive*: CFHT 33.8 ± 11.8 mmag (2.9σ, 3 needed), Palomar 2013
  46 ± 17 mmag (its error was above the limit set). In the joint fit they are 31 and 23 mmag.
- We fixed two bugs after a run on field stars only, before Makemake was measured in the new frames (see `plan.md`). The code without the fixes gives 4.8σ and 2.9σ*.
- The plan forbids adding nights after the result. A known night with MK2 behind (Isaac Newton Telescope, 26 January 2012) had been overlooked and stays out.
- Not planned: the trial of other periods, the older orbit, and the ZTF and Gaia controls below.
- The program that checked the calibration on field stars also read Makemake's own values in the 58 new files, and threw them away without printing them.
  So nobody saw them, but the code was not strictly blind. This is now separated.

## Correction after the test

An audit on 31 December 2026 found that the table of distances ended on 1 January 2019. For the 19 Gaia rows of 2019 the last distance was used again, which put
them off by −34 to +25 mmag. No event lies there, but they affect the fit of Makemake's normal brightness, and through it every event. Corrected values against the frozen test:

| | Frozen test | Corrected |
|---|---:|---:|
| All events | 0.84 ± 0.18 (4.6σ) | 0.85 ± 0.18 (4.6σ) |
| Three new events alone | 0.90 ± 0.39 (2.3σ) | 0.96 ± 0.39 (2.5σ) |
| MK2 behind Makemake | 0.34 ± 0.30 (1.1σ) | 0.31 ± 0.30 (1.0σ) |
| Strongest dip with MK2 placed wrongly, 49 ways | 2.3σ | 2.5σ |
| Scatter of the Gaia rows | 13.4 mmag | 7.4 mmag |

The spin period fitted to Gaia and Pan-STARRS is 11.4131 h with the right distances, against the 11.4132 h used. The correction is not a second test.

## Limits of the result

- Only the three new events are new evidence, and even they are compared with a normal brightness fitted partly to the older nights. Without 16 March 2011 they give 1.9σ, without 14 May 2014 2.0σ (1.97),
  without 21 January 2011 2.2σ. In the frozen version these are 1.8, 1.9 and 2.0.
- They give 2.2σ if Palomar gets its own spin, 2.0σ with its own phase slope, and 1.6σ with both.
- All events together fall just below 4σ (3.95) without 29 March 2012. Palomar alone, with all its events, gives 3.1σ*.
- Aperture radii of 8 and 10 pixels give 0.87 and 0.86 in place of 0.84*. At 10 pixels the control behind Makemake reaches 2.0σ, the limit set for it*.
- **30 April 2013** is 35 ± 13 mmag fainter than a fit to all other nights predicts (47 mmag against the fit that includes it), with only 2.5 mmag predicted. It lies about 3.4 h before mid-event, so an event may have begun if the
  orbit runs early, but this was not predicted. The fit counts it with its small predicted dip.
- Rotation is modelled as one brightness wave of 11.4132 h. A fit with two waves gives 0.82*.
- Images of the six frames of the new events, and of the three frames of March 2013, show no star, trail or bad column on Makemake*.
  The CFHT frames are clean too.
- Pan-STARRS, 29 March 2012: images inspected after the test*. Exposures of 08:26 and 08:44 UTC are usable; at 08:30 and 08:48 Makemake falls in a detector gap.
  In the usable ones it is one source as sharp as the stars (0.80″), the leftover after subtracting the star shape is no larger than for 16 field stars, and brightness
  measured from the pixels (16.889 and 16.886 within 2″) agrees with the catalogue values used in the fit (16.896 and 16.887). Makemake lies 5.6″ from a gap in both.
  Stars 3 to 8″ from a gap are off by +4.5 ± 3.1 and −5.0 ± 3.1 mmag in the two exposures, so gaps do not explain a dip of 40 mmag. An i = 21.3 source 7″ away is outside the aperture.
- Error bars in the chart cover only the scatter of frames and nights. The error of the six-night average, 30.8 ± 7.5 mmag, also covers the fit of the normal brightness and the offset
  that nights on one detector share.
- MK2's disk and shadow cannot be told apart: they start and end at most about 1.3 h apart.
- The simulations assume random (Gaussian) noise. They do not test calibration errors or the choice of model.
- Every event time rests on one orbit solution.

## Controls

- MK2 behind Makemake, two nights: a dip of 0.31 ± 0.30 of the predicted depth for an event in front, 1.0σ.
- MK2 placed wrongly on its orbit, 49 ways: no dip stronger than 2.5σ.
- After 2016 the disks no longer touch. ZTF alerts of 2019 to 2026 within 12 h of the same place in front: 2.7 ± 10.5 mmag fainter, behind: 5.8 ± 10.8 mmag brighter*.
  Gaia behind: 1.4 ± 3.8 mmag brighter*. Gaia in front: 13.6 ± 4.9 mmag brighter, from three points, too weak to count*.

## Periods

For each trial period from 17.94 to 18.12 days, MK2 was placed where Bamberger's 2018 and 2019 positions put it, on the tilt and size of Li's orbit.
The dip is clearest at 18.0425 days (4.5σ). `periods.csv` holds the curve. At many periods no night falls in an event, and the value is then 0.
Under Bamberger's own 18.023 ± 0.017 days (arXiv:2509.05880), the six event nights lie 1.6 to 2.9 days before an event. His error grows to about two days by 2012,
so this shows his period is rough, not that his work is wrong.

## Dynamical class

Makemake's position and speed from JPL Horizons (solution 130, JD 2461000.5) and ten copies with slightly different speeds were integrated for 10 Myr with the
giant planets. The copies span a = 45.490 to 45.507 au, far more than its error of 0.0001 au. None of them stays in a resonance with Neptune (checked up to 12th order).
a stays at 45.46 to 45.53 au and i at 25.9° to 29.3°. Controls: the starting a matches Horizons to 0.00001 au, and Pluto stays in 3:2.
"Hot" means an inclination above 5°, a common convention.

## Searched without finding another event

ESO, NOIRLab, Keck, Las Cumbres, Subaru, the Isaac Newton Group, Calar Alto, TNG (by object name only), ATLAS, Spacewatch and the Canadian archive's image list. Not checked: the Catalina Sky
Survey (its server stopped answering) and the Nordic Optical Telescope (query refused).
