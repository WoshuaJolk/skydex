# Search rules

These are the rules exactly as written during the search, with the changes made along the way. `NB_31` and `TB_84` are the two pilot fields used for tuning. The code is in `search/`; its checksums match the ones recorded here, except `run_link.py`, which gained a switch to link fields with a failed image at the end of the run.

## Frozen search rules, 2026-12-26T19:02:41Z, written before any main-run link was computed or viewed
Tuning used only: synthetic objects, stationary stars, and pilot fields NB_31, TB_84.
1. Detection: matched filter >=4 sigma, S/N>4.2; CCD astrometry tied to Gaia DR3 with rms <0.12".
2. Static veto: drop anything within 0.45" of a detection from any other night of any year.
3. Tracklet: >=3 detections in one night, linear motion, chi2/dof<4, motion >=5 sigma, 0.6-7"/h, rate allowed for a bound orbit at 25-200 AU.
4. Link: tracklets on >=2 nights within 60 d, joint bound-orbit fit chi2/dof<3, distance 24-220 AU, magnitude difference <1.9.
5. Control: the same steps with mirrored parallax, all fields. S/N cut = lowest integer >=5 at which the control gives <=1 link in the whole run; chosen from the control alone.
6. Colour sanity: 0.2<g-i<2.3, 0.0<g-r<1.5, same band |dm|<0.6.
7. Every survivor: look at pixels on all epochs; check MPC distant list, SkyBoT, ITF, Skydex, published AI/archival lists.
8. Completeness: 40 synthetic objects per field injected into the pixels before detection.
Code sha256:
63ad879a3bbc0f1fec71b25846bb79cc1af8501938abfa1e8452efd5a85193cd  src/cfx.py
76c1f0ea080b01b10adbe3403035cb7d5199015eab1fa423354ac625426abec0  src/trk.py
980293f2ae39664b39414ca6737f8439d1f4dfbbb5dc0cfeccdd7c77da5156c4  src/link2.py
0618ea2ef5d04859c4e2e158aa4a1dba2442524240149b6f39db0b10aef4245c  src/run_link.py

Amendment 2026-12-26T19:07:07Z, still before any main-run link was computed or viewed. Reason: 2002 TX300 (pilot) lost to a chip gap in 1 of 3 images.
4b. A night with 2 detections (both S/N>=7, |dm|<0.35, motion >=5 sigma) may link to a night with >=3 detections and S/N>=8. This "3+2" class has its own control-set S/N cut (>=7).
sha256: 98ab9114ea6137b61719f1e6ec02f73e13f150910ff232f49dd8c31a0e529a36  src/trk.py 7bc6e0d7f8fc1166ba88a0220007dd66337740f781e286477f58cddd404d7491  src/link2.py 0618ea2ef5d04859c4e2e158aa4a1dba2442524240149b6f39db0b10aef4245c  src/run_link.py e4f0e2a0e44d2e989fe3b16ace72796033741844cebb7dc6e36ad999ba687db1  src/collect.py 

Amendment 2, 2026-12-26T21:27:30Z, written after opening 41 fields and before opening any of the others. Reason: mirrored control in 80_115_2008 and 77_123_2004 gave many false links, all with night gaps of weeks and mostly uneven shape or brightness.
5b. A link must have night-median concentration 0.385-0.60 and night magnitude scatter <=0.30.
5c. S/N cuts are set separately for gaps <=10 d and >10 d, each just above the strongest control link of that class over all fields (minimum 5.0).
For the 41 opened fields this split is post hoc; those objects need an independent third night to count as confirmed.
sha256: 36c0b60b2801c42808789c10dfed56e3a380bcea78538568b56e2b6735ea6ef4  src/grade.py

Note 2026-12-27T02:01:44Z: images 1119111-1119113 (field 65_159_2009) had a real pointing error of ~80", beyond the 60" search window; those three alone were reprocessed with a 130" window (a copy of cfx.py with that one number changed). Detection code otherwise unchanged. No link in that field had been seen.
