---
parent: ztf-white-dwarf-eclipse-survey
id: wdj0002p5221-confirmed-in-gaia
title: 'Gaia confirms the dip of WDJ0002+5221, one of the unresolved stars'
kind: follow-up
author: Paul Friend (@paulamihc)
date: '2026-12-31'
summary: 'WDJ000210.16+522147.54, unresolved in this survey''s second list, is a real eclipsing system. Gaia DR4 shows the dip at the ZTF period, 4.265786 hours, and phase. The companion is probably larger than Earth.'
images:
  figure: findings/followups/ztf-white-dwarf-eclipse-survey/assets/wdj0002p5221-confirmed-in-gaia/fold.webp
  figure_caption: 'ZTF (circles) and Gaia DR4 (diamonds) brightness on the 4.265786-hour period. The line is a simple curve fitted to both, not a physical model.'
reproduce:
  command: python3 findings/followups/ztf-white-dwarf-eclipse-survey/code/wdj0002p5221-confirmed-in-gaia/check.py
  files:
  - {path: findings/followups/ztf-white-dwarf-eclipse-survey/code/wdj0002p5221-confirmed-in-gaia/check.py, label: Folds the points and lists the faintest Gaia visits}
  - {path: findings/followups/ztf-white-dwarf-eclipse-survey/code/wdj0002p5221-confirmed-in-gaia/points.csv, label: ZTF and Gaia points used}
  data_inputs: ZTF public data release 24 light curves and images; Gaia DR4 epoch photometry
evidence:
- {label: Star, value: 'Gaia DR3 395727055315141376, G 19.9, RA 0.54237, Dec +52.36319'}
- {label: Period, value: '0.17774110 +/- 0.00000002 d (4.265786 h)'}
- {label: Mid-dip, value: 'heliocentric MJD 59400.1674 +/- 0.0001 (UTC)'}
- {label: Dip, value: 'about 45% deep in the middle, 1.8 +/- 0.1 minutes wide at half depth'}
- {label: Gaia, value: '3 of 140 visits fall within 1.6 minutes of mid-dip, and they are the 3 faintest'}
- {label: Other light changes, value: 'Gaia: none on the period, 0.0 +/- 0.4%'}
---

## Findings

- Josh Ludan's survey listed this star at the right period, on its second list, as "unresolved: dip-like, weak". ATLAS didn't confirm it, which may be down to its faintness (G 19.9) and a brighter star 4.5 arcsec away. I found the same period with a separate search of ZTF for short dips.
- **Gaia sees it too.** Of 140 Gaia DR4 visits between 2014 and 2020, three fall within 1.6 minutes of mid-dip. They are the three faintest of all, at 76, 82 and 91% of normal. By chance that would happen about once in 450,000 times. ZTF set the period first; the times quoted here use both.
- **It isn't a camera fault.** Neighbouring stars stay steady in 11 of the ZTF dip exposures. My own measurement of the ZTF images makes the star 34% fainter in seven dip images than in twelve others. The star falls on different pixels each time.
- **What the companion could be.** The dip is V-shaped, which fits a larger body clipping the white dwarf rather than a small one crossing the middle. If the white dwarf's radius is 0.0115 to 0.018 times the Sun's, the companion is about 3 to 15 Earth radii. That covers a brown dwarf, a very small star or a giant planet. An Earth-sized body fits much worse (chi-squared higher by about 50 or more for 279 points). A second white dwarf of normal size is also disfavoured.

## Limits

- The white dwarf's own size is assumed, not measured. I found no spectrum of it.
- Only a few points lie inside the dip, and most of the Gaia ones are on its edges. The size range depends on lining up the two telescopes' clocks; moving Gaia by 15 seconds either way doesn't change the conclusion.
- I can't test for extra infrared light, because of the brighter star nearby.
- The green and red depths agree within the errors, but the errors are large.

Fast images through one full dip would settle the shape, and a spectrum would give the white dwarf's temperature and size.

The star and its period were first listed by Josh Ludan. Data: ZTF, and ESA's Gaia mission (DPAC). Analysis was done with assistance from Claude (Anthropic).
