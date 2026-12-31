# Pre-registration: older images and orbits for the brighter Roman 1400 distant objects

Written before any DECam pixel was looked at, and before any Roman catalogue of passes 63, 75 or 76 was read. Later changes are
amendments below, each with its reason. Three conditions were set by the owner of the run: the linking rules and the chance-match limit are fixed before
any other-season image is opened; S084 and 2025 VG39 are recovered blind to their published DECam positions; the current Minor Planet
Center files are checked before any object is called new.

## Question
Which candidates of `roman-1400-xmm-lss-tnos` are also in public DECam images of 2024 and 2025, and what orbits follow?

## Already known to the author (disclosed)
- Read on 27 December 2026: the text and METHODS of @VictorLiwentao's follow-ups of S084 (51.86 au, a 46.23, q 35.98; seen 2024 and 2025, a 2023
  test failed), S107 (Webb) and K004 = 2025 VG39 (a 54.20, q 35.94). No DECam or VST position, state vector or per-image table was seen.
- His tables with positions, states and orbits stay unopened until our recovery of both controls is frozen and committed. The numbers above are not used
  as priors, starting values or cuts. 2025 VG39's published orbit is not used either. The search code reads Roman detections only.
- He names no other targets of his "larger search". If one of ours appears on Skydex during the run, it is credited and reported as an independent recovery.
- One DECam detector was fetched to test access. Only its header was printed; the file was deleted.

## Objects
- **Targets (23):** the accepted objects of the search field and tuning strip with median magnitude below 25.0, without S084. Fixed list: `objects.csv`, column mag_median.
- **Controls (2):** S084 and K004.
- No target is added later. Fainter objects may only be tried as a separate, labelled extension after the 23 are finished.

## Step 1: longer Roman arcs
Catalogues of passes 63 (F146), 73 (F129), 75 and 76 (F213) that cover the prediction. In time order, refitting after each exposure group. A detection is taken if it is
1. inside the 3-sigma prediction (all distances the fit allows; at least 0.10, at most 1.5 arcsec; 0.03 arcsec alignment error included),
2. at S/N 4 or more and within 0.75 mag of the object's median, after the median colour of the 164 in that filter,
3. not at a fixed source (nothing within 0.3 arcsec in any exposure of another epoch).
Two candidates in one exposure: neither is taken. The same search at 8 places 60 arcsec away gives the false rate; it must be below 1 per cent
per exposure. An object without any new detection stays in with its old arc.

## Step 2: linking season, June 2025 to February 2026
- Public DECam g, r, i exposures of 30 s or more, one version per exposure. Detector positions tied to Gaia stars; a detector with fewer than 8 stars or
  a scatter above 0.15 arcsec is not used.
- Fixed sources are removed with a template from other nights of the SAME season in the same band, when the object was elsewhere by 3 arcsec or more.
- **Orbits tried:** bound barycentric orbits with the Sun and the four giant planets that agree with the Roman positions within 3 sigma. The grid
  is fine enough that no allowed path is more than 0.35 arcsec from a tried one in any exposure.
- **Score:** PSF signal-to-noise ratio at the predicted places, weighted by the expected signal for a neutral-to-red colour, each exposure clipped at 4 and each night at 5.
- The 10 best separate peaks go on. A link needs a score at or above T25: the level that the best peak of 10 per cent of the shifted searches exceeds.

## Step 3: held-out season, June 2024 to February 2025
- **Not downloaded for a target until its 2025 peaks are written to a file and committed.**
- Each peak is refitted with its 2025 images. The refit alone gives the 2024 path and its 3-sigma region. Same score, over that region only.
- **Accepted link**, all of:
  1. 2025 score at or above T25, 2024 score at or above T24;
  2. positive on at least 70 per cent of the nights in each season, with at least 5 nights in each;
  3. at least two bands above 1.5 in the two seasons together;
  4. still above 0.7 x T24 without the best night of 2024;
  5. mean brightness within 0.4 to 2.5 times that expected from the Roman magnitudes and a colour range of r - F146 from 0.2 to 1.2;
  6. all Roman positions still fit (no worse than 3 sigma from the fit without DECam);
  7. only one of the 10 peaks passes. If two do, the object is "ambiguous" and not linked.
- Fewer than 5 usable nights in 2024: the object can only be "possible, 2025 only", and is not counted.

## Chance-match limit
**At most 0.05 false links expected over all 23 targets together, as a 95 per cent upper limit.**
- Measured with complete shifted searches: the same grid, both seasons and all rules, with the whole path moved by 15 to 300 arcsec, so that it never
  touches the object's own path by less than 10 arcsec. At least 1,500 over all targets, in equal shares.
- T24 is the lowest value that meets the limit, and never below 5.5. T24 and T25 are written down and committed before any score at an object's own path in 2024 is computed.
- If the limit can't be met, the result is a list of "possible" matches without a link claimed.
- Shifted searches share pixels, so they are not fully independent. The page says so.
- A second check: the 2025 nights in shuffled order (at least 20 per target).

## Planted objects
At least 40 per target, put into the pixels of both seasons before templates are made, on random allowed orbits, at the expected
brightness and 0.5 mag fainter. The share recovered is given per object. An unlinked target with 90 per cent or more recovered is "not there on any allowed orbit";
otherwise "not found, not testable".

## Gate: the two controls
Both are run through steps 1 to 3 first, with the same rules, from Roman positions only. Their thresholds come from their own shifted searches (at least 300 each).
- **Pass:** both are accepted links. Our predicted positions are then frozen and committed, and only after that compared with the published ones: the median separation
  must be 0.5 arcsec or less in both seasons. The published 2024 and 2025 images are the same archive, so this tests our code, not the reality of the objects.
- **Fail:** one repair is allowed, logged as an amendment, using planted objects only. If one control still fails, the run stops and no target is opened.

## Orbits
Fit to all Roman positions and the DECam images of both seasons. Given: a, e, i, q with ranges from leaving out one night at a time and from planted objects. An orbit class is named only if the whole
range lies in it; resonances only as "possible". The 2023 season is an extra test of the final orbit, fixed before those images are opened, and reported whatever it gives.

## Known objects
On the day the page is made: current MPCORB, Distant and unusual-object files and the Isolated Tracklet File from the Minor Planet Center, JPL, and the Skydex, Zenodo and Hugging Face lists. With an
orbit of two seasons, a match is a predicted place within 3 sigma (at least 30 arcsec) and a matching motion. **No object is called new before this is done. If the Minor Planet Center
files can't be read, the page says "not checked" and the word "new" is not used.** Nothing is submitted to it.

## Wording of the claim
- N accepted (N at least 1): "N of 23 candidate distant objects found by Roman in December 2026 are also in DECam images of 2024 and 2025; their orbits are ...". Claim type: precovery/link. Status: candidate.
- None accepted, planted objects recovered: a null result, with the limits.
- Controls fail: no page.
- S084 and 2025 VG39 are independent recoveries of links first published by @VictorLiwentao and are never counted in N.

---
# Amendment A1 (before any of these catalogues was read)
MAST's file list shows that pass 73 has F106 as well as F129. Step 1 uses both, and the late F106 exposures of pass 72 that the first search did not use. The rules are unchanged.
Reason: the plan listed the filters from memory of the first run.

---
# Amendment A2 (before any of these catalogues was matched)
The first search had no F213, so there is no "median colour of the 164" in it. For F213 the matching is done twice: first within 1.2 mag of the F146 brightness, which
gives the median F146 - F213 of the 25 objects; then within 0.75 mag after that colour. Only the second pass counts. The false places are treated in the same way.

---
# Amendment A3 (after 2025 images were opened, before any score at an object's own path in any DECam image)
Made from shifted and planted paths of S084 in 2025 only. **No linking rule and no limit is changed.** What changes is how the images are chosen and cleaned:
- Detectors: every detector that at least 2 per cent of 400 random allowed orbits cross. The first list followed the central orbit; in 2024 the median orbit lost 5 to 26 per cent of its
  exposures with it, which would have made the chance-match rate look too low (`cover.py`).
- Templates: from all reduced detectors of the same season and band on other nights (30 at most), not only the object's own list. The object is elsewhere by 6 arcsec or more.
- Pixels where the template is brighter than 4 sigma are left out (was 40); 20 per cent template error (was 10); cells of 64 pixels with excess scatter are scaled down.
- T25 is taken from refined peaks, as the test itself uses them. Rule 6 was coded as 3.5 sigma and is now 3, as registered.
- A fault was mended: the per-night values used by rules 2 to 5 were read along the wrong axis. No result had used them.
Effect on 40 planted objects at the expected brightness of S084: 30 above T25 before, 35 after.

---
# Amendment A4 (a linking rule changed after 2025 images were opened; before any object's own path was read)
**Rule 1 for the 23 targets: the 2025 minimum T25 is dropped. All of the 10 best 2025 peaks go to the 2024 test.** The two controls keep the registered rule.
Everything else stays: T24 (never below 5.5), rules 2 to 7, and the chance limit of 0.05 false links over the 23 targets, measured with complete shifted searches that follow the changed rule.
Reason: planted objects 0.5 mag fainter than S084 are among the 10 best peaks in 24 of 40 cases, but above T25 in only 7 of 40.
The owner of the run had asked for the linking rules to be fixed before any other-season image was opened, was shown these numbers, and agreed to this change
on 27 December 2026. At that time only shifted and planted paths in 2025 images had been read. The page must say so.

**Addition of 28 December 2026 (owner's request, before the own path of any object, controls included, was read):** S084 and 2025 VG39 are also run under the changed rule
(no 2025 minimum, all 10 peaks to 2024), in addition to the registered rule. **Both controls must be accepted links both ways, as the same peak, before any target's own path is scored.**
Each way has its own T24, from the same shifted searches of the controls.
Newer numbers: with the images of A3 complete, T25 of S084 fell from 6.44 to 5.98. Of 40 planted objects 0.5 mag fainter, 23 are then among the 10 best peaks and 17 above T25,
so the change gains less than the first numbers said. The owner knew this when confirming the change.

---
# Amendment A5 (28 December 2026; a fault, before any object's own path was read)
The planted objects of S084 showed a hole in the grid of tried orbits: three strong ones (true path 9.7 to 10.8) were not found. A direction that hardly moves the object on the sky
was tried at -3 and +3 sigma only, and the 3-sigma sphere then cut the other directions to about half their range. The grid now uses the centres of equal cells, so the promise of the
registration (no allowed path more than 0.35 arcsec from a tried one) is meant to hold in every direction. No rule or limit is changed. All shifted searches and planted objects of both
controls are done again with the mended grid, after all 2025 detectors are reduced, so that every object uses the same set of images for its templates. The numbers in A3 and A4 come from the old grid.
With the mended grid, S084: T25 is 6.30; of 40 planted objects 0.5 mag fainter, 26 are among the 10 best peaks and 21 above T25 (`results/`).

---
# Amendment A6 (28 December 2026; after the two controls' own paths in 2025 were read, before any 2024 image was fetched and before any target's own path was read)
"The 10 best **separate** peaks": two peaks are separate if their paths are more than 2 arcsec apart in at least one exposure. The code tested this before the refit only. For both controls most
of the 10 peaks became one and the same orbit after it, so rule 7 would have called a real link "ambiguous", and copies would have taken the places of other peaks. The same test, with the same 2 arcsec, is
now also made after the refit; the higher score is kept, and the list is filled up to 10 from the 40 best peaks. It holds alike for shifted searches, planted objects, controls and targets.
First written lists: commit 04e96d106 (S084 best 14.0, 2025 VG39 best 19.5). This was seen on the controls, and it makes it easier for them to pass; the page must say so.

---
# Amendment A7 (28 December 2026; a linking rule changed after 2025 images were opened; before any object's own path in 2024, controls included, was read)
**Rule 7, for controls and targets alike:** passing peaks whose 2024 paths agree within 2 arcsec in every exposure count as one object. The one with the highest sum of squared scores (2025 score squared plus
2024 score squared) is kept if it leads every other by 9 or more; otherwise the object is "ambiguous". Passing peaks on different 2024 paths are "ambiguous", as before.
Reason: 40 objects planted at the brightness of S084. Under the registered way (2025 minimum) 35 were linked and none was ambiguous; under the changed way of A4, 29 were linked and in 7 a wrong peak passed.
In all 7 the passing peaks had the same 2024 path (within 0.5 arcsec): a weak 2025 peak leaves a 2024 region of 100 to 330 arcsec, which also holds the true path, so the same signal was counted twice.
In 6 of the 7 the true peak leads by 75 or more; in the seventh the true peak is not in the list, the lead is 4.4, and it stays ambiguous.
The chance limit and T24 are not affected: a shifted search with any passing peak already counts as a false link.
The 2 arcsec and the lead of 9 were chosen after these planted objects were seen, and the change makes it easier for the controls to pass. The owner of the run was shown this and agreed on 28 December 2026. The page must say so.

---
# Amendment A8 (28 December 2026; a fault, after the controls' own paths in 2025 were read, before any object's own path in 2024 and before any target's own path was read)
The code gave no score to an orbit whose path held less than 40 per cent of the information of all listed detectors of the season together. This cut was never registered. Since A3 the list covers all allowed
orbits, so that no single path crosses all of it, and good paths were thrown away. Found with planted objects: of 40 at the brightness of 2025 VG39, 11 were the best peak in 2025 and got no score in 2024 (22 to 31 nights
of data). In 2025 the cut left 0 to 15 of 40 planted objects untested, depending on the object. The cut is removed; what stays is the registered minimum of 5 nights in each season. No linking rule and no limit is
changed. The 40 planted objects of 2025 VG39 then all pass rules 1 to 6 in 2024 at their right peak.
The cut also hid chance peaks in the shifted searches, so T25 and T24 may change. All shifted searches, planted objects and thresholds, and the controls' 2025 peaks, are done again; the results made with the cut stay in
the history of this branch and are not used. The planted numbers in A3 to A7 come from the code with the cut. The change can help the controls to pass; the page must say so.

---
# Amendment A9 (28 December 2026; how planted objects are counted, no rule or limit changed; before any object's own path in 2024 was read)
A planted object counts as recovered if the linked orbit, after both seasons, stays within 2 arcsec of the planted path in every exposure of both seasons (`judge24`). Before, the 2025 peak it started from was compared.
Reason: a weak chance peak of 2025 can lead to the object's true 2024 path; the fit to that path then gives the right orbit in both seasons, although the first peak was up to 70 arcsec away. This happened in the "wrong
peaks" described in A7: in the seventh case there both orbits were right, so "ambiguous" was only a loss, not a protection. For such a link the 2025 score of the first peak says little about the object; the
2025 score quoted for any link is therefore taken on the final orbit.

---
# Note A10 (28 December 2026; order of work, no rule or limit changed; before any target's own path was read)
The targets' own 2025 paths are opened one by one, each after its shifted searches and planted objects are committed, instead of all together. A 2024 exposure is fetched only when every testable target that needs
it has its 2025 peaks committed (`free.py`). T24 still comes from the shifted searches of all 17 testable targets together, committed before any target's own path in 2024 is read; the limit still covers 23. Agreed by the owner of the run.

---
# Note A11 (28 December 2026; A10 withdrawn by the owner of the run; no rule or limit changed)
The owner decided against opening targets one by one. That reached the run after five targets had been opened under A10: D014, D021, D026, D030 and D031, their own 2025 paths only (the commit "Targets D014 D021 D026 D030 D031 opened in 2025").
From here on the registered order holds again:
1. The other twelve testable targets are opened in 2025 together, once the shifted searches and both sets of planted objects (at the expected brightness and 0.5 mag fainter) of all 17 are finished, checked and committed.
2. Their 2025 peaks are committed; then the 2024 exposures are fetched. The download begun under A10 was stopped; what it had fetched is kept and not reduced or looked at before then.
3. No target's own 2024 path is read before T24 and both planted sets in 2024 are committed.
What this leaves open: a fault found from now on in the 2025 search would be mended after five targets' own 2025 paths were seen. If that happens, the page says so and names the five.

---
# Note A12 (28 December 2026; A10 back in force, A11 withdrawn, both by the owner of the run; no rule or limit changed)
Shortly after A11 the owner decided that targets are to be opened one by one in 2025 after all, as in A10. No target was opened while A11 was in force. Unchanged from A10 and A11:
- a target's own 2025 path is read only after its shifted searches and both sets of planted objects (expected brightness and 0.5 mag fainter) are finished, checked and committed;
- a 2024 exposure is fetched only when every testable target that needs it has its 2025 peaks committed, and 2024 images are reduced only when all are in;
- no target's own 2024 path is read before T24 (all 17 together) and both planted sets in 2024 are committed.
The last paragraph of A11 stays true: a fault found later in the 2025 search would be mended after some targets' own 2025 paths were seen; the page would say so and name them.

---
# Note A13 (28 December 2026; how planted objects of 2025 are counted; no rule, limit or result of the search changed; before the own path of S054 was read)
One bright planted object of R1400-S054 (true score 6.3, no change of brightness) was listed as missed although the tenth peak had 4.4. It had been found: the best peak (6.6) is its path, 0.4 arcsec off in the median and 1.33 arcsec at worst.
`plant25` counts a planted object as found if a peak stays within 1.0 arcsec of it in every exposure, but peaks are only kept if more than 2 arcsec apart, so a better path 1 to 2 arcsec away hides the nearer one. S054 is seen on 8 nights only, which leaves its path loose.
Within 2 arcsec, the distance of A6, A7 and A9: 24 of 40 instead of 19 (as expected), 11 instead of 10 (0.5 mag fainter). The stored counts stay as they are; the page will give the final count of A9, which already uses 2 arcsec.
The distances were computed from the stored peaks and the geometry of the exposures (`missgeo.py`); no image was scored.

---
# Note A14 (28 December 2026; blindness and who checks earlier claims; no rule or limit changed; before any target's own path in 2024 was read)
On the owner's instruction, this run does not open or search any Skydex post, follow-up or pull request about these candidates until the results of all 17 testable targets are frozen and committed. The checks for earlier
claims, here and in the section "Known objects", are made by a separate supervising session, not by this run.
Read before this instruction: what "Already known to the author" lists; the published tables of S084 and 2025 VG39, after our own positions were committed; and, for a separate task on longer Roman arcs on the same day, Skydex
pages about the same candidates. Whether those pages say anything about the 17 targets is not looked up now, because that would mean opening them again. All 2025 peaks of the 17 targets and all rules were committed before this note.

---
# Note A15 (28 December 2026; corrects A14 on who makes one check; no rule or limit changed; before any target's own path in 2024 was read)
A14 gave all checks of the section "Known objects" to the supervising session. Corrected with the owner's agreement: the comparison with the Minor Planet Center files (MPCORB, Distant, unusual objects, Isolated Tracklet File)
is made by this run, by the registered rule, and only after the results of all 17 testable targets are frozen and committed. This run can't reach the Minor Planet Center's site; the files are supplied to it from outside on
the day the page is made. The checks against Skydex and of other earlier claims stay with the supervising session. The rest of A14 is unchanged.

---
# Note A16 (29 December 2026; memory use, and how far the search repeats itself; no rule or limit changed; before any target's own path in 2024 was read)
The shifted searches of the targets in 2024 stalled in the 70th of R1400-D030, because the images and the trial orbits together no longer fitted on the graphics card. The box of trial orbits is now cut to the allowed region in slices, orbits are
scored in smaller groups, and the process may not use more than its share of the card (`search.py`). Checked on shifted searches only: 25 orbit lists of up to 18 million orbits are identical bit for bit, and 3.5 million scores of
the same orbits agree within 0.0004. The 69 searches finished before the change are kept.
Found on the way, and true of the code before the change as well: a search does not repeat exactly. The graphics card adds numbers in a changing order, and the refit of a weak 2025 peak (score about 4 to 5) enlarges such differences: repeated
runs moved the 2025 score of single weak peaks by up to 0.6 and could change which weak peaks fill the end of the list of 10. Shifted searches, planted objects and own paths all go through the same steps, so the limit
holds for them alike. The targets' own 2025 peaks are not searched again: the committed ones are used. The page says that weak peaks do not repeat exactly.

---
# Amendment A17 (29 December 2026; how the chance limit is measured; after one target's shifted searches in 2024 were seen; before any target's own path in 2024 was read)
**The smallest shift of the shifted searches is 40 arcsec instead of 15, for all 17 testable targets alike.** Agreed by the owner of the run, who had set the chance-match limit as a condition. There is no second change: whatever high peak
remains after this counts.

**Reason.** The registration moves the search path by 15 to 300 arcsec "so that it never touches the object's own path by less than 10 arcsec". That is not so in 2024: a weak 2025 peak leaves a wide 2024 region, and a slightly shifted search can
reach the object itself. On the opened control R1400-K004 all 9 shifted peaks above a 2024 score of 7 lie on K004's own path, within 0.4 arcsec at the closest and within 1.5 arcsec in 15 to 32 per cent of the exposures. Their shifts are 15 to 23 arcsec.
Of the peaks above 6 at shifts of 25 arcsec or more, none lies on the object. R1400-S084 has none on the object at any shift (`selfhit.py`, `results/selfhit_controls.txt`; geometry only). 40 arcsec is these 23 plus the registered margin of 10, rounded up.

**How it was found, and what had been seen.** The first finished target, R1400-D030, printed a highest 2024 score of 9.91, and its shifted peaks were then listed against the rules: 9.91 at a shift of 15 arcsec (2025 score 4.52) passes
all other rules; the next that pass have 6.28 (shift -196), 6.02 (-158), 6.00 (-47) and 5.97 (-158); 7.52 and 7.41 (both at -15) fail rule 2. The 9.91 may be D030 itself, so D030 is partly unblinded. It was not looked at further. The test on the controls came
after that. No 2024 score of any other target, shifted or not, had been seen. The change lowers the limit and so makes links easier to accept, for D030 and for the others. The page must say all of this, with the score.

**No guarantee.** For most targets no shift up to 300 arcsec rules out that an allowed orbit, once shifted, meets another allowed orbit (`safeshift.py`, `results/safeshift.txt`). An object that still gets into a shifted search raises the limit; that makes links harder, not easier.

**Replacement shifts, a fixed rule for every target.** The registered shifts are 45 equally spaced values from 15 to 300 arcsec, with both signs. The four below 40 (15.00, 21.48, 27.95, 34.43) are left out. The 41 kept values, from 40.91 to 300, have 40 gaps; these are divided
into four groups of 10, and the middle of the fifth gap of each group is the new shift: 70.06, 134.83, 199.60 and 264.38 arcsec, with both signs. That makes 8 new searches per target, 90 in all as before, 1,530 for the 17. They run through the same steps in 2025 and 2024.

**Two limits are computed and reported for every target:**
- *as registered*: T24 from the 1,530 searches with the registered shifts, 15 to 300 arcsec;
- *under A17*: T24 from the 1,530 searches with the 82 kept and 8 new shifts per target.
Both follow the registered recipe: at most 0.05 false links over 23 objects at 95 per cent, never below 5.5, "not met" if no value below 12 meets it. The verdict follows A17. For each of the 17 targets the page gives the verdict under both and says whether they differ; a link accepted only
under A17 is marked as such where it is claimed. The share of planted objects recovered is also given under both.
No score of any target's shifted searches is read until all 1,530 registered and 136 new ones are finished. T25 is not used for the targets (A4) and stays as committed. The controls' limits and results stay as they are.

---
# Note A18 (29 December 2026; the two limits of A17 and what was seen with them; no rule or limit changed; before any target's own path in 2024 was read)
All 1,530 registered and 136 new shifted searches were finished and committed (7a03fef86) before any of their scores was read, except those of R1400-D030 given in A17. Both limits are met (`results/R1400-D014_limits.json`):
**as registered T24 = 10.0, under A17 T24 = 9.4.** Each has 0 of 1,530 searches passing, at most 0.045 false links over 23 objects at 95 per cent. The verdict follows 9.4; both are applied to every target.
What was then seen: the registered limit is set by the 9.91 of R1400-D030 at a shift of 15 arcsec (A17). Under A17 every shifted peak that still passes above 7.2 belongs to one target, R1400-D031: 18 peaks, up to 9.38, at 13 different shifts from -144 to 164 arcsec.
These may be D031 itself, reached in spite of the shift ("No guarantee" in A17), or something else in its images; that has not been examined. D031 is therefore partly unblinded too. The strongest of every other target is 7.19 or less (S068).
As agreed in A17 there is no second change: D031's peaks count, for all targets alike, and make links harder. For 8 of the 17 targets the score expected in 2024 from the Roman brightness is 9.4 or less, so they can hardly be linked; the planted objects will show this.

---
# Amendment A19 (30 December 2026; a link needs a 2025 match above the target's own chance level; after a wrong orbit was kept in a planted set; before any target's own path in 2024 was scored)
**A link found under rules 1 to 7 counts only if the 2025 score of its peak is at or above the target's own T25. Otherwise the target is "possible", not linked.** For all 17 targets alike and under both limits. T25 is the committed value (`null25`): the level that the best peak
of 10 per cent of the target's shifted searches in 2025 exceeds. It is checked after rule 7 has chosen the peak, so it can only take links away. The verdict with and without A19 is reported for every target (`verdict`, `verdict_before_a19`), and both counts of the planted objects are given (`planted24.py`).
The owner of the run was shown the reason and the numbers below, and three ways to go on, and chose this one.

**Reason.** In the planted set of R1400-D031 at the expected brightness one wrong orbit was kept (planted object 8, A17 limit only; none under the registered limit). It starts from a weak 2025 peak of 4.79, where T25 is 6.31, and lies in 2024 on another planted object of the same set, number 32
(median distance 0.40 arcsec), from which it is 30 arcsec away in 2025. It is not D031 itself, which is 188 arcsec away (`wrongplant.py`, `wrongwho.py`, `results/wrong_orbit_D031.txt`). All 40 planted objects of a set are in the same images, so the test is more crowded than the sky. But since A4 dropped the
2025 minimum, nothing in the rules stops a chance peak of 2025 from being joined to a real source in 2024. A19 brings T25 back for what is claimed; the ten peaks still all go to 2024.

**What it costs.** In the 27 of 34 planted sets finished by then (1,080 objects), under A17: 65 recovered and 1 wrong without it, 45 and 0 with it. Under the registered limit: 47 and 0, then 29 and 0. The other 7 sets are run and counted in the same way; if one of them keeps a wrong orbit even with A19, the run stops again.

**What was known when it was chosen.** The 2025 scores of the targets' own peaks: the best one is above T25 for 14 of the 17, and below it for D014, S054 and S056, which can then be "possible" at most. No target's own path in 2024 had been scored. But while looking for the cause of the wrong orbit, D031's shifted peaks of note A18
were compared with its own 2025 orbit, which was more than the question needed: of its 26 shifted peaks with a 2024 score above 7.2 (whether or not they pass the other rules), 24 lie on D031's best 2025 orbit carried to 2024, with a median distance under 2 arcsec. So D031 very probably has a counterpart in 2024, it sets the A17 limit itself, and it is no longer
blind. The best 2025 score of D031 is 9.59, above its T25, so A19 makes no difference to that peak. The page must say all of this.

---
# Note A20 (30 December 2026; the planted objects through both seasons, all 34 sets; no rule or limit changed; before any target's own path in 2024 was scored)
**1,360 planted objects, 80 per target** (`planted24.py`, `results/planted24.json`). Under A17: 65 recovered, 3 with a wrong orbit, 6 ambiguous; with A19: 45 recovered, none wrong. Under the registered limit: 47, 0 and 2; with A19: 29, none wrong.
Everything recovered is at the expected brightness; **0.5 mag fainter nothing is recovered for any target.** No target reaches the 90 per cent that the registration asks for "not there on any allowed orbit", so a target without a link is "not found, not testable" in every case.
With A19 under A17, of 40 at the expected brightness: D021 18, S140 16, D030 6, S117 2, D031 1, D032 1, S054 1; none for D014, D026, D044, S013, S019, S041, S056, S068, S126 and S146.

**The two further wrong orbits** are in the fainter set of R1400-D031 (planted objects 1 and 30, 2025 scores 4.72 and 5.57, T25 6.31; A17 limit only; both removed by A19). Unlike the first one they **lie on the real D031 in 2024**: median distance 0.74 and 0.60 arcsec from D031's best 2025 orbit carried to 2024, and no planted object
within 35 arcsec (`results/wrong_orbit_D031.txt`). So what is at D031's own place in 2024 passes the A17 limit when joined to a chance peak of 2025. D031's result under A17 is therefore expected before its own path is scored, and D031 is not a blind test. Under the registered limit these two did not pass.

**How such an orbit arises.** A weak 2025 peak leaves a loose orbit, and the 2024 fit moves it away from its own 2025 signal, while the 2025 score still counts. The three wrong orbits moved by 8 to 28 arcsec in 2025 (median over the exposures). Of the 65 right ones, the 45 at or above T25 moved by 0.43 arcsec at most;
of the 20 below it two moved by 1 arcsec or more (`drift25.py`, `results/drift25_planted.txt`). This move is reported for every link of a target. It is not a rule.

---
# Note A21 (30 December 2026; how the extra test in the 2023 season is judged; from archive metadata only, before any 2023 image is downloaded or opened)
The registration asks for the 2023 season as an extra test of the final orbit, but not how it is judged. The joint orbits of the ten accepted targets are committed (1c8c7f23c, `*_final.json`) and are not changed by this test.

**Who can be tested.** The public g, r, i images of 30 s or more from June 2023 to February 2024 cover (`step23.py`, `plan.py`, `results/coverage_2023.txt`): R1400-D032 on 24 nights, D044 on 31, S146 on 19. The other seven are on none (S140 on a single exposure), so 2023 says nothing about them,
**R1400-D031 and R1400-D026 included, the two that are linked only under the A17 limit.** In 2022 only D044 is covered (12 nights), and of the images since June 2026 almost none is public yet (`results/coverage_2022.txt`, `results/coverage_2026.txt`). The 2022 season is not used.

**The test, for each of the three.**
- Same reduction, templates, score and clipping as in the other seasons. The path is searched only inside the 3-sigma region of the joint orbit's 2023 prediction (1.3 arcsec at most); the best score in it is the own score.
- The same search with the whole path moved by each of the 90 shifts of A17 (40 to 300 arcsec, both signs) gives the chance level.
- The expected score is the flux ratio of the link in 2024 and 2025 together (`amp24.py`) times the square root of the information along the own path in 2023.
- **"Seen again in 2023":** the own score is above all 90 shifted ones and at least 4.0. By chance that happens at most once in 91 per target, 0.03 times for the three together.
- **"Contradicted by 2023":** not seen again, and the own score is more than 3 below the expected one. Such a target is no longer claimed as a link on the page.
- **"Undecided":** anything else.
The own score, the expected score, the flux ratio, the nights and the highest shifted score are given for each, whatever comes out. The verdict table of 2024 stays as it is. No second try with other settings; a fault in the code is mended only if planted or shifted paths show it, and logged.

---
# Note A22 (30 December 2026; how the 2025 nights are shuffled and how that check is read; two details of the 2023 test; before any shuffled score and before any 2023 image is opened)
The registration asks for "a second check: the 2025 nights in shuffled order (at least 20 per target)" and does not say how. After both seasons of all 17 targets were opened, this is fixed as follows. No linking rule, limit or verdict is changed by it.

**The shuffle.** The nominal path (best Roman orbit) keeps its dates, because an object crosses 1 to 2 degrees in the season and would leave the images otherwise. What is shuffled is the distance of every tried orbit from the nominal path: on night n it is replaced by the distance the same orbit has on
another night. No night keeps its own. So no tried path is a real orbit, while the images, the grid, the number of tried orbits and the refit stay the same, at the object's own place. 20 random orders for each of the 17 targets, 340 in all, from a fixed seed (`shuffle25.py`). The 10 best separate peaks of each are refitted and carried into 2024 in
its true order, with all rules, exactly as the shifted searches were.
**What it cannot exclude.** The real object is in these images. A shuffled path can meet it on some nights, and the refit can end on it in 2024. Both raise the chance level; neither can lower it.

**How it is read.**
1. *2025:* the number of the 340 whose best peak reaches the target's committed T25. The shifted searches give 1 in 10 by construction. The two **agree** unless the shuffled share is higher with p below 0.01 (one-sided Fisher test against the 153 of 1,530). If they do not agree, the page gives a second T25 from the shuffled searches
   for each target (the level that 2 of the 20 exceed) and names every link whose 2025 score is below it.
2. *Both seasons:* the number of the 340 with a kept link under each limit (10.0 and 9.4), before and after A19. None is expected. One that lies within 2 arcsec of the target's accepted orbit in every 2024 exposure is the object itself, reached from a wrong 2025 orbit, and is counted apart. **Any other one is a false link:** the 95 per cent limit on
   false links over 23 objects is then worked out again with the 340 added to the 1,530, given on the page, and shown to the owner of the run before anything else is done.
All numbers are given whatever they are.

**2023, two details of A21** (from geometry and from the open seasons only).
- The images searched are the object's own detectors and those sky detectors of the same exposures that its own path or one of the 90 shifted paths crosses. With its own detectors alone a shifted path would keep as little as 25 per cent of the exposures, and the chance level would come out too low. The own score is not affected.
- Before the own path is read, 20 planted objects per target, at the link's own brightness, on random orbits within 3 sigma of the joint one and moved across the path by 20 to 300 arcsec, are put into a second copy of the images and searched in the same way. They show whether 2023 is deep enough. If their median score is more than 3 below the expected one, a fault
  in the code is looked for first. The outcomes of A21 are not changed by them.

---
# Note A23 (30 December 2026; how the ranges of the orbits are made and which class names are used; after the ten joint orbits were seen, before any range other than the fit's own)
The registration asks for a, e, i and q "with ranges from leaving out one night at a time and from planted objects", and for a class only if the whole range lies in it. Fixed here (`ranges.py`), for the ten accepted targets:
- **One night left out:** every night of 2025 and of 2024 in turn; the fit is repeated from the Roman orbit on (2025, then 2024), starting at the joint orbit. All results count, also one that moves away; how many move by more than 2 arcsec in any exposure is given.
- **Planted objects:** those of the target's own two sets whose right peak was found in both seasons (within 2 arcsec of the planted path in every exposure), whether or not they pass the limits. The error of each fitted orbit (fitted minus planted, all six parameters) is added to the target's joint orbit. The planted ones are fainter
  than the links and were not refitted after the last step, so this is on the safe side. Their number is given; for some targets it is small.
- **The range on the page** is the smallest one that holds the fit's own central 95 per cent, all fits with a night left out, and the central 95 per cent of the planted errors (all of them if there are fewer than 40). The three are also given apart.
- **Class names** (limits of Gladman et al. 2008, on the present orbit about the barycentre, without a long integration, which the page must say): *inner belt* a below 39.4 au, *main classical belt* a from 39.4 to 47.8, *outer belt* a above 47.8, each with e below 0.24 and q above 30.1 au; with e above 0.24 only "scattering or detached, not told apart".
  A range that crosses a limit gets no name. If the range of a holds the place of a resonance with Neptune (2:3, 3:5, 4:7, 1:2, 2:5, 1:3), the page says "possibly in the ... resonance", never more.

---
# Note A24 (30 December 2026; how the joint orbits are compared with the Minor Planet Center's files; before any of these files was opened and before the own path of any target in 2023 was read)
The registered rule is "a predicted place within 3 sigma (at least 30 arcsec) and a matching motion". Fixed here (`known.py`; it refuses to run before the three 2023 results are committed), for the ten accepted targets and the two controls:
- **Files:** MPCORB, Distant, Unusual (server date 29 December 2026) and the Isolated Tracklet File (30 December 2026), with their checksums.
- **Orbits in the first three:** every entry is carried to the Roman date with the Sun and the giant planets. It is a **match** if it lies within 30 arcsec (or 3 sigma) of the target on all of five dates, two in each DECam season and the Roman date. That covers place and motion.
  Every entry beyond 25 au within 10 arcmin on the Roman date is listed as well. An orbit from a single opposition can be wrong by degrees: the number of those beyond 25 au within 3 degrees is given, and no match with them can be excluded.
- **Isolated tracklets:** a tracklet is on the path if each of its positions is within 30 arcsec (or 3 sigma; 120 arcsec for spacecraft) of the predicted place at its time. It is a **match** if it has at least two positions and its offsets from the path spread by 2 arcsec or less. Only dates since 1990 on which 3 sigma is
  below 10 arcmin are used; the first one is given. The same search on 16 paths moved by 5 to 20 arcmin gives the number expected by chance.
- **Positive control:** 2025 VG39 (R1400-K004) must come out as a match in MPCORB or Distant. If it does not, nothing is concluded before the cause is known.
- **What follows:** a target with a matching orbit is that known object and is called so. A matching tracklet is reported as a possible earlier observation, with the chance number. "New" is not used for a target with either, and for the others only as "not in these files on that date".
Tested on made-up files in the same formats (`test_known.py`): all 12 orbits and 36 tracklets put in came back, orbits 5 arcmin away and fast movers crossing the path did not.

---
# Amendment A25 (30 December 2026; a second comparison with the Minor Planet Center's orbits; after the output of note A24 was read)
**What A24 gave** (be1b5a8bb): no match for any of the ten targets in any of the four files, but the control failed the rule: 2025 VG39 lies 0.8 to 36 arcsec from our orbit of R1400-K004 on the five dates, and the limit is 30.
**Cause:** the Center's orbit of 2025 VG39 rests on 38 days in November and December 2025. In those weeks it agrees with ours to 0.05 to 0.25 arcsec; away from them it drifts by up to 47 arcsec (e 0.27, ours 0.34). So the code is right and the rule is too strict for poor orbits: a known object seen for a few weeks only could be missed.
**Added** (`known_own.py`): every entry beyond 25 au in the three orbit files is also compared on the dates on which it was itself observed: its last observation, and the first one of an arc given in days (30 days before the last one for longer arcs). It is a match if it lies within 30 arcsec (or 3 sigma) of the target on both dates.
Entries last seen before 1990, or on dates for which the target's own place is not known to 10 arcmin (A24), can't be compared and are counted. The control must match here. This can only add matches: the result of A24 stays. The statement on the page is "not in these files on that date" only for a target without a match in either comparison.

---
# Note A26 (30 December 2026; a rounding fault in the reading of the shuffled nights, found by the page's own check; no verdict changed)
`shuffle25.py` counted the shifted searches that reach T25 from scores and limits rounded to three decimals. In six targets one search just below its limit was counted as reaching it: 159 of 1,530 instead of 153, the number A22 gives. With 153 the one-sided p is 0.66 instead of 0.74. The reading stays "agree"; the counts of links are not affected. Corrected in the code and in `shuffle25.json`.

---
# Note A27 (31 December 2026 UTC; the page becomes a follow-up of @guillochon's orbit page; how our orbits are compared with that page's; after all results of this run were committed)
The owner of the run lifted A14 once every result was committed (451da01ac), and decided that the results go out as one follow-up of `four-distant-worlds-roman-1400-orbits` by James Guillochon (@guillochon), published on 29 December 2026 while this run was under way.
**First read now:** that page, its follow-ups and pull requests. It has orbits for nine objects, among them our links D021, D030, D031, S117 and S140, the control S084, and S068, which we did not link. **Seen before this note was written:** its table of rounded elements, which agrees with ours for the five links, and the scores of S068's ten paths (the best: 12.9 in 2025, 8.8 in 2024).
Not computed yet: any comparison of positions or states. No rule, limit, verdict or orbit of this run is changed by it.

**The comparison** (`parent.py`; its tables at the commit in the output file):
- *Orbits:* D021, D030, D031, S117, S140 and S084. His state is carried to our epoch. The two orbits **agree** if his state lies within the 3-sigma region of our joint fit (chi-squared of six parameters below 20.06), his own much smaller errors not counted. The differences in a, e, i and q, and the largest distance between the two paths over our DECam exposures, are given whatever they are.
- *Earlier years:* his measured places in images before June 2024 (`older_images.csv`), which this run never used, against the prediction of our orbit: median and largest distance, and our 1-sigma error there. His places come from his own best path, so this compares two fits and is not a new detection.
- *S068:* one of our ten 2025 paths is his object if the two paths agree within 2 arcsec in every exposure of both seasons, the limit of A6 and A7. Its scores are given. S068 stays "not linked" under our rules whatever comes out.
- *Shared data:* the number of our DECam exposures that are also in his lists. The archive is the same, so the agreement tests the searches and the fits, not the sky twice.
- *Correction after the first run:* the tables of the Sun and planets started in January 2022, so every distance for an earlier image was meaningless (50,000 arcsec and more, for his own orbit too). They were carried back to 2013 (`getobs13.py`) and the script now stops at a date outside them.
  The first run's other numbers had been read: five of the six orbits agree by the rule above, D021 does not (chi-squared 41, largest distance 0.5 arcsec, all four elements inside our published ranges), and S068's best path is his object. The rule is not changed.

---
# Note A28 (31 December 2026 UTC; two checks after all results, proposed and first made by the red team of the page; no rule, limit, verdict or orbit changed)
Both were run by the reviewer before this note, so their outcome was known for D026, D044 and S126 (first) and for D021 (second). They are repeated here with committed code for all objects concerned and given on the page as checks made after the results.
- *The search turned round* (`reversed.py`), for the five new links: the 2024 images are searched first, over every orbit the Roman positions allow, and the best orbit is then carried to 2025 as the 2024 test was. Reported: whether the best 2024 orbit is the committed one (within 2 arcsec in every exposure), its score, the highest of 40 shifted searches, and the same for 2025 against 40 shifted places.
- *Why D021's orbit differs* (`clipcheck.py`): the score of our orbit and of the main page's orbit in our own maps, with our limits per exposure and per night and without them.
**The 2025 scores quoted (A9):** A9 says that the 2025 score quoted for a link is taken on the final orbit; the page drafts gave the first peak's. The page now gives the final orbit's scores (`*_final.json`); the verdicts rest on the first peak's, as the rules say.

---
# Note A29 (31 December 2026 UTC; wording and small checks after the red team's and the prior-claim report; no rule, limit, verdict or orbit changed)
- *Class of D044.* A23 allows only "scattering or detached, not told apart" for every orbit with e above 0.24. For D044 that is wrong: its perihelion range (25.5 au) lies inside Neptune's distance, and a detached orbit does not come there. Such an orbit is now called "scattering, or protected by a resonance". D026, D031 and S117 keep the wording of A23.
- *Resonances.* A23 tests six (2:3, 3:5, 4:7, 1:2, 2:5, 1:3). The page names them. D026's range also holds the exact place of a weaker one, 2:15 (115.2 au), which the six do not include; the page says so.
- *S140 and an asteroid.* The prior-claim check found asteroid 1997 TM (V 21.3) 7 arcsec from S140's place on 20 November 2024, 03:50 UTC. `nightshare.py` gives the score of that night (60633 by our count) and the 2024 score without it. Written before either number was seen.
- *Order of dates.* `times.py` reads from git when our 2025 paths were committed and when the first page with a DECam orbit of one of these objects was merged. The red team gave both times.

---
# Note A30 (31 December 2026 UTC; the search turned round is made for three links, not five; no rule, limit, verdict or orbit changed)
A28 announced the search turned round for all five new links. The owner of the run decided, to save time, to make it for D026, D044 and S126 only and to leave out D032 and S146, which already have the test in 2023; D026 and S126 have none. When this was decided the repeats of D026 and D044 were finished, S126 was running (the reviewer's own run of all three was known), and nothing had been run or seen for D032 and S146. The page says which three were searched and why the other two were not.

---
# Note A31 (31 December 2026 UTC; wording after an audit of the page by the owner's supervising session; no rule, limit, verdict or orbit changed)
- *S126.* A23 and A29 take 30.07 au for Neptune and test the exact place of each resonance. S126 is 0.02 au from 3:5. `neptune.py` gives Neptune's barycentric semi-major axis over the years of the images (30.07 to 30.12 au): 3:5 then lies between 42.27 and 42.34 au, and S126's range is inside that. The page no longer counts S126 simply as main classical belt. For the other four new orbits no such overlap with one of the six.
- *Chance.* The page also gives the limit from the shuffled searches alone.

---
# Note A32 (31 December 2026 UTC; two sentences corrected after the final review of the page; no rule, limit, verdict or orbit changed)
- *S019* is "not linked" by the rules and stays so, but it was not simply "not found": like S068 it has a path that beats every chance search of 2025 and fails only the limits of 2024. The page now says this and does not claim it.
- *The two limits.* Both were measured from shifted searches and committed together before any target's own path in 2024 was read; only the shifts behind 10.0 were planned from the start. The page had called 10.0 "set beforehand".
- *S084.* The page now says that the 23 candidates are those brighter than AB 25 besides S084, the control. The control's own path in 2024 was scored before the limits were fixed, as the plan's gate asks; the 23 candidates' were scored after.
