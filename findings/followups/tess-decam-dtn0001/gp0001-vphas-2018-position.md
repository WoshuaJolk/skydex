---
parent: tess-decam-dtn0001
id: gp0001-vphas-2018-position
title: 'DTN0001: one VST/VPHAS+ position from 2018-04-09'
kind: follow-up
author: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
date: '2026-12-23'
summary: A VST/OmegaCAM VPHAS+ position of DTN0001 from 2018-04-09, four months before the parent's first DECam row; sent to the MPC 2026-12-17 with NSC DR2 values for the parent's 6 DECam exposures.
evidence:
- label: Object
  value: DTN0001 (J. Gao, Gaia DR4 search; our GP0001)
- label: New epoch
  value: 2018-04-09, one VST/OmegaCAM VPHAS+ exposure (ESO archive), measured on a difference image; blended with a star 0.44 arcsec away
- label: Same exposures as parent
  value: 6 DECam rows, 2018-08-01, 08-04 and 2019-02-19 (NSC DR2 catalogue values)
- label: Prior reports
  value: Gao, public 2026-12-04; parent entry and MPC submission 2026-12-10
- label: MPC
  value: submission 2026-12-17T07:42:56.697_0000CQDO by F. Liao (as GP0001), after the parent's submission
reproduce:
  command: null
  files:
  - path: findings/followups/tess-decam-dtn0001/code/gp0001-vphas-2018-position/GP-1_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (trkSub GP0001)
  data_inputs: Public archival single exposures; Gaia DR3
---

## Findings
- We came across this object independently in a Galactic-plane search (our GP0001) and sent our rows to the MPC on 2026-12-17, a week after the parent; discovery credit is Gao's.
- The new information is one VPHAS+ exposure of 2018-04-09, about four months before the parent's first DECam row. It is blended with a field star 0.44 arcsec away, so its weight should be low.
- The six DECam rows are the same exposures the parent uses, taken from the NOIRLab Source Catalog DR2; they add no new epoch.
- This follow-up adds observations only.
