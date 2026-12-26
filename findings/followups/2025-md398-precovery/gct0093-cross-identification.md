---
parent: 2025-md398-precovery
id: gct0093-cross-identification
title: "2025 MD398: same object as GCT0093 in our archive search; independent DECam detections from 2026-11-11"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-15
summary: "My DECam archive search linked 2025 MD398 independently as GCT0093: 14 positions on 11 nights, 2014-2019. 2 are on exposures in this entry's file; all 30 rows fit one orbit at 0.046″. My record was timestamped in Bitcoin block 977531 (2026-11-25)."
reproduce:
  files:
    - path: findings/followups/2025-md398-precovery/code/gct0093-cross-identification/manifest_20261125_1506.sha256.ots
      label: "OpenTimestamps proof of the manifest (sha256 8d68126a…41b8db3) that lists GCT0093's two files; verify with `ots verify` or `ots info`"
  data_inputs: "Public DECam exposures (NSF NOIRLab Astro Data Archive), Gaia DR3; MPC observations of 2025 MD398; Find_Orb (DE440) and OrbitSift for the joint fit"
evidence:
  - label: "Same detections"
    value: "2 of the 6 rows here are exposures I also measured (2016-05-01 and 2017-04-06), 0.004″ and 0.016″ apart"
  - label: "Joint fit"
    value: "12 MPC rows + my 14 + the 4 other rows here = 30 rows: Find_Orb 30/30, rms 0.046″; largest residual of my rows 0.17″"
  - label: "My nights"
    value: "2014-03-27, 2014-04-28, 2014-04-29, 2014-05-02, 2015-05-20, 2016-05-01, 2017-03-12, 2017-03-13, 2017-04-06, 2019-05-16, 2019-06-06 (14 positions)"
  - label: "Timestamp"
    value: "GCT0093's files (sha256 cf7647005828c978707604ce4c19cd0ffb857824348f1e231180d0565593c609 and c2607dd342faa8186d3bdf9ac0f62e38e0310dc96f4700f25e0af3894eef1335) are listed in a manifest stamped with OpenTimestamps, attested in Bitcoin block 977531 (2026-11-25)"
---

## Findings

- **Same object.** My DECam archive search linked this body as GCT0093 and recorded it on 2026-11-11, without
  knowing of this entry; it was later matched to 2025 MD398. Two of the six exposures here are also in my set, at
  0.004″ and 0.016″. Nikhil Sharma's measurements are independent of mine and agree with them.
- **Independent detections.** 14 positions on 11 nights, 2014-03-27 to 2019-06-06. Four of the nights are in 2014
  and 2015, before this entry's earliest row; the other nights of this entry (2016-05-03, 2017-04-07, 2019-03-01)
  are not in my set.
- **Check.** The 12 MPC rows of 2025, my 14 and the four other rows here fit one orbit together: Find_Orb 30/30,
  rms 0.046″, non-zero residuals on every row (my rows 0.055″ median).
- **Timestamp.** My two files for GCT0093 (sha256 `cf7647005828c978707604ce4c19cd0ffb857824348f1e231180d0565593c609`
  and `c2607dd342faa8186d3bdf9ac0f62e38e0310dc96f4700f25e0af3894eef1335`) are listed in a manifest
  (sha256 `8d68126ad2ab6d1e694950a32f91aa2edaadd883cd2a8c4e334c729ae41b8db3`) whose OpenTimestamps proof is attached;
  it is attested in Bitcoin block 977531 (2026-11-25). The files have changed since only in band labels
  and magnitudes; the stamped versions are kept.
- My 14 rows have been submitted to the Minor Planet Center (updated on 2026-12-26). They are available for verification on request.
