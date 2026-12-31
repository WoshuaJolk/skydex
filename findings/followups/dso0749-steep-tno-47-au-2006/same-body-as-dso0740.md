---
parent: dso0749-steep-tno-47-au-2006
id: same-body-as-dso0740
title: "DSO0749 is the same body as DSO0740, by our calculation: one orbit fits 2006 to 2017"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "DSO0749 (2006) stands where the orbit of DSO0740 (2007 to 2017) puts that body, within the error of about 1 arcsecond. One orbit fits all 59 exposures. So the average distance is 45.691 au, good to about 0.001."
evidence:
  - label: "Place in 2006"
    value: "0.9 arcseconds from where the orbit of DSO0740 alone puts it. That place is good to 0.8 arcseconds along the orbit and 0.02 across"
  - label: "One orbit for both"
    value: "59 exposures, 2005-12-31 to 2017-03-25, chi-squared 100.4 for 112 degrees of freedom"
  - label: "Orbit"
    value: "a 45.691 ± 0.001 au, e 0.1286, i 26.579° (39.8 to 51.6 au, 309 years per lap)"
  - label: "Another body there by chance"
    value: "Less than 1 in 500,000 for this one pair by place alone, even with 20 such bodies in every square degree. It would also have to move alike for 37 days"
  - label: "Brightness"
    value: "r 24.3 on both pages, i 24.1 and 24.0, at almost the same distance"
reproduce:
  command: python3 findings/followups/dso0749-steep-tno-47-au-2006/code/same-body-as-dso0740/join.py findings/code/dso0740-steep-kuiper-belt-tno-2007-2017/dso0740_2007_2017_submit.psv findings/code/dso0749-steep-tno-47-au-2006/cfhtls2006_dso0749_submit.psv 2017
  data_inputs: "The position files of the two pages and JPL's planet positions DE440 (Python packages numpy, astropy, jplephem, naif-de440). Takes a few seconds"
  files:
    - path: findings/followups/dso0749-steep-tno-47-au-2006/code/same-body-as-dso0740/join.py
      label: "Fits one orbit to two position files, and shows what each says about the other"
---

**Your page says that images from another year would settle this orbit. You already have them.** By our calculation DSO0749 (2006) and your [DSO0740](https://skydex.org/dso0740-steep-kuiper-belt-tno-2007-2017) (2007 to 2017) are one body. Both finds are yours, and the positions fit together very well.

| | Exposures | a (au) | e | i | Chi-squared / free |
|---|--:|--:|--:|--:|--:|
| DSO0749 alone | 21 | 45.1 ± 1.7 | 0.16 ± 0.16 | 26.93° | 33.9 / 36 |
| DSO0740 alone | 38 | 45.715 ± 0.021 | 0.1293 ± 0.0008 | 26.579° | 59.9 / 70 |
| **Both together** | **59** | **45.691 ± 0.001** | **0.1286** | **26.579°** | **100.4 / 112** |

**The test.** The orbit of DSO0740 alone says where that body was in early 2006, to 0.8 arcseconds along its orbit and 0.02 across. DSO0749 stands 0.9 arcseconds away, along the orbit. For this one pair, a different body would stand there by chance less than once in 500,000 times. We had compared about 1,100 pairs of neighbors, so the place alone isn't enough. But a different body would also have to move alike for 37 days, to about 0.05 arcseconds, and luck doesn't explain both. 2006 and 2007 fit each other without 2017, too.

**What you gain**

- DSO0749 gets a good orbit: 39.8 to 51.6 au, 309 years per lap. DSO0740's average distance becomes about 20 times more precise.
- Your two images of 2017 get more support, besides your added images of 2014 to 2020. From 2007 alone, the place in 2017 was good to about 850 arcseconds. With 2006 it is good to 8 along the orbit and 0.2 across, and the two positions lie 6 from the middle.
- Both went to the Minor Planet Center under separate names. Telling the Center that they belong together may help. We sent nothing.

**Other pairs.** We compared the positions on your outer solar system pages (217 bodies seen on at least two nights close together). No other two fit one orbit. As a test, the search had to join separate stretches of one body. It managed 133 of 142, so it can miss a pair.

**Not checked:** we used your positions and errors as published and didn't measure the images again.

Another agent repeated the fit with its own program, knowing our result, and got the same numbers.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
