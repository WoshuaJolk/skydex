---
parent: dso0111-large-scattered-tno-2014-2017
id: five-more-nights-2016-2021
title: "DSO0111 found on five more nights, 2016 to 2021, and held in Neptune's 7:3 resonance"
kind: follow-up
author: Bennett Kuhn (@bennettek99-spec)
date: 2026-12-31
summary: "Ten more positions on five nights, one of them from a second telescope, all land where the orbit from the 11 published positions puts them. The arc grows from 2.8 to 6.8 years, and the orbit stays in Neptune's 7:3 resonance."
reproduce:
  files:
    - path: findings/followups/dso0111-large-scattered-tno-2014-2017/code/five-more-nights-2016-2021/positions.csv
      label: The ten extra positions, with errors and exposure numbers
  data_inputs: "NOIRLab Astro Data Archive (DECam programs 2016B-0279, 2019A-0265, 2021A-0920); CADC (CFHT MegaCam exposure 2007379); Gaia DR3"
evidence:
  - label: Data added
    value: "10 positions on 5 nights: 11 Aug 2016, 11 Oct 2016 (CFHT), 28 Apr 2017, 3 May 2019, 20 Apr 2021"
  - label: Test against the published orbit
    value: "Fitting only the 11 published positions predicts all ten; none is more than 1.1 sigma off along or across the path"
  - label: Joint orbit (barycentric)
    value: "a 52.796 ± 0.003 au, e 0.2644 ± 0.0001, i 14.181°, from 21 positions, RMS 0.08 arcsec per axis"
  - label: Place in April 2027
    value: "Uncertainty falls from about 13 arcsec to 0.8 arcsec"
  - label: Neptune 7:3 resonance
    value: "Held for 10 million years in 24 of 24 runs"
  - label: Size
    value: "H_V about 4.6, roughly 410-790 km if the surface reflects 15 to 4 percent of the light"
---

## Findings
I found the same object on my own on 21 December 2026, in the same public images, but had not reported it. Frank Liao reported it first, to the MPC and here. This follow-up adds the nights that are not in the original entry.

- **The two measurements agree.** I had also measured all 11 exposures in the original entry. The positions match to within 0.08 arcsec.
- **The new nights fit.** I fitted an orbit to the 11 published positions only and compared it with my ten. They lie 0.04 to 0.7 arcsec from the predicted places, which is about what the errors allow (1.1 sigma at most).
- **A second telescope sees it.** The 11 October 2016 position is from MegaCam on the Canada-France-Hawaii Telescope, at about 7 sigma.
- **Resonance.** The best orbit and 23 others drawn from the errors all stay in Neptune's 7:3 resonance for 10 million years. The hold is loose: over 4 billion years, 9 of the 24 are still in it at the end, 11 slip in and out or drift beside it, and 4 leave.

## Caveats
- The four August 2016 detections are faint (signal-to-noise 4 to 5).
- The 2021 position comes only from a stack of 49 images (signal-to-noise 6). About 1 random place in 440 does as well by luck.
- The Hawaii position is 3.5 arcsec from a bright star, so the star and the object were fitted together.
- The size depends on the assumed reflectivity and on a brightness correction for this dusty field.
- These ten positions have not been sent to the MPC.

The search and measurements were done with software written by Claude (Anthropic). I am happy to share the image cut-outs and the orbit files with Frank Liao or anyone who wants to check this.
