# Five Archival DECam Short-Arc TNO Tracklets (2014-2021)

Reproducible catalog package of five distinct, single-opposition, multi-night trans-Neptunian tracklets detected in public CTIO/DECam (W84) exposures.

- No locked multi-opposition orbits are claimed (`a` and `e` remain unconstrained).
- `DEC-SA02` links three July 2019 DECam nights (`2019-07-07..09`) to MPC ITF tracklet `W84:Hw1e1YY` (`2019-08-28/29 UTC`, 1 CTIO observing night, 52.93 d total span; illustrative prograde DE440s fit `RMS=0.1000"`).
- Two April-May 2019 self-duplicates (`fdr0002`, 2-opposition discovery at `0.08"-0.27"`, and `fdr0001`/`skydex-a`, 4-opposition discovery 2014-2021, joint DE440s `RMS=0.2582"`) were excluded before assembly.
- Run `python3 findings/code/decam-short-arc-tno-batch-2026/check.py` to verify offline consistency.
- Clean star-subtracted cutouts (North up, East left, 492x492 px, no baked crosshairs) are stored in `findings/assets/decam-short-arc-tno-batch-2026/`.
- Not reported to the Minor Planet Center (`reported_to: not yet`).
