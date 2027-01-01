# Notes: method, checks and limits

`python3 check.py` rebuilds the orbits, masses and chart values from `positions.csv` in a few seconds (needs numpy and scipy). The script starts from measured positions. Image processing, dynamical integrations and predictions for other dates require separate calculations. An asterisk marks results from those calculations.

## Images

WFC3/UVIS, all public. Each visit has 8 or 12 exposures of 70 s in F350LP. Visits of 3 October, 18 October and 5 December 2017, 24 July and
12 August 2019 add four of 130 s in F606W; 11 October 2017 and 30 July 2019 add four of 250 s in F814W. One pixel is 40 mas, about 2,500 km.

## Method

- Gonggong is removed from each exposure with patterns learned from the other visits, separately for each filter, with Xiangliu masked.
- Xiangliu is fitted with images of Gonggong itself as the star image, all exposures of a visit together, one position and one brightness per filter.
- Errors: 40 artificial companions per visit, as bright and as far out as Xiangliu, at other position angles. Their mean shift was 4.4 mas at most*.
- Light travel time is taken off, so that `mjd_light_left` is the time at Gonggong.

## Checks

- Eris and Dysnomia, same code, seven visits of 2018: 37,128 ± 150 km*. Holler et al. (2021) have 37,273 ± 64 km.
- Without 2009 and 2010: 2.12 ± 0.05. With 2009, 2010 and 2017 only: 2.17 ± 0.09.
- Five other ways to remove Gonggong or fit Xiangliu: 2.10 to 2.12*. Each half of the exposures alone: 2.09 and 2.23*.
- [Kiss et al. (2019)](https://arxiv.org/abs/1903.05439) describe F350LP exposures alongside F606W and F814W. Table 1 lists F606W or F814W for 2017. We cannot establish from that table alone which exposures contributed to the astrometry.
- For the prograde fit we compute unweighted RMS offsets separately in east and north. For each visit we divide the residual along each error axis by its uncertainty and take the length of that two-dimensional vector. The maximum is 1.69 on 24 July 2019.
- Markers sit 0.14 to either side of each visit number for readability. Both bars show the same measurement error because both residuals use the same position. These bars give the root mean square of the two coordinate errors for each visit. They exclude uncertainty in the predicted orbit. The chart compares the fixed 2019 prograde orbit with a fit to all nine visits (11 degrees of freedom).

## Picture with both orbits

Eight or twelve F350LP exposures a night, combined by median and smoothed by 20 mas. Gonggong is removed as for the measurement. A grey disc of 150 mas covers what is
left at its place, marked by the white cross. Both orbits are prograde and are drawn as seen on that date. Each circle is the place at the time of the exposures and not an error.
The first picture is of 12 August 2019 because the two orbits differ most there (66 mas). Our fit includes its position, so the match with our orbit is not an independent test.

The other six nights are drawn the same way, all at one brightness scale. They follow the 25.2-day orbit, counted from 3 October 2017, so nights of 2017 and 2019 alternate.
Every frame is a real picture, and none is interpolated.

## Limits

- The adopted systematic allowance of 0.10 × 10²¹ kg is a judgment. Dividing the mass difference by the quadrature sum of the quoted errors gives 4.1, or 2.7 with that allowance. Both calculations ignore covariance. The studies share the 2009 and 2010 positions and use overlapping 2017 imaging, so neither ratio establishes a statistical significance.
- Both filter fits retain the two published positions. The filter selection applies only to 2017 and 2019.
- **Filters:** F350LP 2.15 ± 0.06 against F606W with F814W 1.92 ± 0.09. In three of the seven visits they disagree by 1.6 to 2.6σ on the distance from Gonggong.
- **Brightness:** Xiangliu is fainter than in the paper by 0.25 (3 October 2017), 0.41 (18 October), 0.42 (5 December) and 0.75 mag (11 October, F814W).
  The same exposures gave both values, so Xiangliu itself cannot have changed. Twelve artificial companions per visit, with 0.85% of Gonggong's light, show that our
  fit loses up to 0.33 mag*. (An earlier version said 0.25 mag, from brighter companions.) Magnitudes fainter than Gonggong:

  | Visit, filter | Kiss et al. (2019) | Our fit* | Corrected for the loss* | Aperture of 2 pixels* |
  |---|---:|---:|---:|---:|
  | 3 October 2017, F606W | 4.93 ± 0.30 | 5.18 | 5.15 ± 0.33 | 4.79 ± 0.26 |
  | 18 October 2017, F606W | 4.65 ± 0.15 | 5.06 | 4.84 ± 0.14 | 5.15 ± 0.24 |
  | 5 December 2017, F606W | 4.64 ± 0.17 | 5.06 | 5.01 ± 0.17 | 4.93 ± 0.13 |
  | 11 October 2017, F814W | 5.01 ± 0.15 | 5.76 | 5.43 ± 0.30 | 5.32 ± 0.16 |

  Gonggong's own halo may explain part of the rest. Left in, it would bring the apertures of the last three rows to 4.90, 4.74 and 5.13*. We have not repeated the
  subtraction of Kiss et al., so this is a possibility and not a finding.
- **Detector:** WFC3 loses and smears some light of faint sources as it is read out. The files are corrected for it, and nothing beyond that was tested.
- **Shape of Gonggong:** the fit is a plain ellipse. Proudfoot et al. (2024, arXiv:2403.12783) needed a strongly flattened Gonggong to fit the six older
  positions, and suspected that this was not real. The nine positions need no such term.
- **Direction:** prograde is better by 2.9 in χ², which chance gives easily. In 2027 the two differ by 23 mas at most.
- **Density** scales the published 1.74 g/cm³ with the mass. Its error is mostly that of the diameter.

## Class

Gonggong and ten test orbits, with a spread over a wider range than its formal error (0.005 au against 0.002), were integrated for 10 Myr with the four giant
planets*. All eleven keep the 10:3 angle librating throughout, with half-amplitudes of 42 to 52°. Pluto stays in 3:2 as a control.

## Earlier work

[Kiss et al., EPSC2026-1136](https://scixplorer.org/abs/2026epsc.conf.1136K/abstract) report new Hubble astrometry and an updated orbit. They mention eccentricity near 0.29 as background without identifying it as the revised value. The abstract gives no revised mass, semimajor axis or observation dates. We could not verify the numerical results of the presentation.

## What other data could say

- In late July 2027 the 2019 and refitted prograde orbits predict positions up to 72 mas apart*. This comparison tests the full orbit. Refitting at fixed mass shrinks the gap.

- **Webb, 4 November 2022** (programme 1191, NIRSpec): the published orbit and ours differ by 48 mas there. In trials with 48 artificial companions as faint as
  Xiangliu, 62% were found, with errors of about 40 mas*. We had asked for 80% and 20 mas beforehand, so Xiangliu itself was not measured.
- **Mass against orbit:** with the mass held at 1.75 × 10²¹ kg and the orbit refitted to all nine positions, χ² is 61* and the place differs from ours by 25 mas
  on the Webb date and by at most about 30 mas in 2027*.
