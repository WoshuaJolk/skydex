---
parent: aw-tno-001
id: paul-friend-independent-link
title: The same nine-tracklet link, found independently
kind: follow-up
author: Paul Friend (@paulamihc)
date: '2026-12-26'
summary: I linked the same nine Subaru tracklets independently and sent them to the Minor Planet Center on 25th December
  2026. My orbit agrees with this one, and the object shows in HSC-SSP images on three nights.
images:
  cutouts:
  - {src: findings/followups/aw-tno-001/assets/paul-friend-independent-link/2019-10-23.webp, label: Subaru HSC ·
      23rd Oct 2019 · night stack}
  - {src: findings/followups/aw-tno-001/assets/paul-friend-independent-link/2019-10-27.webp, label: Subaru HSC ·
      27th Oct 2019 · night stack}
  - {src: findings/followups/aw-tno-001/assets/paul-friend-independent-link/2019-10-31.webp, label: Subaru HSC ·
      31st Oct 2019 · night stack}
  crosshair: false
  fov_arcsec: 10.2
  scale_label: 10 arcsec across · ring marks the recorded place
reproduce:
  command: python3 findings/followups/aw-tno-001/code/paul-friend-independent-link/orbit_check.py findings/followups/aw-tno-001/code/paul-friend-independent-link/observations.txt
    findings/followups/aw-tno-001/code/paul-friend-independent-link/orbits.csv
  files:
  - {path: findings/followups/aw-tno-001/code/paul-friend-independent-link/orbit_check.py, label: Two-body refit
      and leave-one-night-out test}
  - {path: findings/followups/aw-tno-001/code/paul-friend-independent-link/observations.txt, label: The nine tracklets
      as held in the MPC file}
  - {path: findings/followups/aw-tno-001/code/paul-friend-independent-link/orbits.csv, label: Fitted orbit}
evidence:
- {label: Same tracklets, value: 'All nine, 36 positions on 8 nights'}
- {label: Orbit, value: 'a 40.3 au, e 0.14, i 17.5 degrees; radial rms 0.20 arcsec'}
- {label: Images, value: 'Seen on 23rd, 27th and 31st October 2019 in HSC-SSP PDR3'}
- {label: Sent to MPC, value: '25th December 2026, 07:46 UTC, receipt acknowledged'}
---

## Findings

- I found this link separately from Andy Ward, from the same file of unmatched sightings, and only saw this page afterwards. I sent it to the Minor Planet Center on 25th December 2026 at 07:46 UTC. I don't know which of our submissions arrived first, and I'm not claiming priority.
- My fit agrees with the 2019 orbit here: a 40.3 au, e 0.14, i 17.5 degrees, 45.5 au from the Sun, with a radial rms of 0.20 arcsec.
- When each night is predicted from the other seven, the miss is 0.04 to 0.18 arcsec, and 0.64 arcsec for 29th September.
- The object shows at the recorded places in stacked HSC-SSP images from 23rd, 27th and 31st October 2019. Its 27th October position is empty on other nights.
- I haven't tested the 2014 to 2018 images described on this page.

All nine tracklets were found and measured in Subaru images by volunteers of COIAS (Come On! Impacting ASteroids), a citizen science project, who reported them to the Minor Planet Center. Thank you to them, and to the Subaru observers whose images they used. Analysis was done with assistance from Claude (Anthropic).

2026-12-27 · Added the credit to the COIAS volunteers, which was missing when this was first posted.
