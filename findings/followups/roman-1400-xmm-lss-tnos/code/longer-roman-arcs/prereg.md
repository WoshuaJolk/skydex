# Pre-registration: later Roman passes for all 178 distant candidates of `roman-1400-xmm-lss-tnos`

Written before any catalogue is fetched or read for this work, except as disclosed below. Asked for by the owner of the run on 28 December 2026. Later changes are amendments, each with its reason.

## Question
Are the 164 accepted and 14 provisional objects of the search field where their published detections put them in the later Roman passes, and how far away are they with the longer arc?

## Data
Roman program 1400 source catalogues at MAST that were not used to link the objects: late F106 of pass 72, passes 73, 63, 75, 76, and any newer pass in MAST's list on the day of the download. The list is made once and kept.

## Already seen by the author
- The held-out test of the first page (pass 73 and late F106 of pass 72): most of the objects it covers were found again; those with 3 or 4 epochs did worse (6 of 16 not found) than those with 5 or 6 (7 of 82).
- Step 1 of `roman-1400-tno-decam-orbits`: 25 objects brighter than magnitude 25, some of them among the 164, with these same passes and the code reused here (73 per cent of the covering exposures gave a match; 1 false match in 2,896).
  That result stays frozen; the DECam run does not use anything from here.
- @WoshuaJolk's page `98au-object` on S059 (R1400-S059): seven later detections, 98.5 au. Its text was read, its table of positions was not.

## Matching
In time order, refitting after each exposure group (3 hours of one pass and filter). A detection is taken if it is
1. inside the 3-sigma prediction with all distances the fit allows (at least 0.10, at most 1.5 arcsec, 0.03 arcsec alignment error included),
2. at S/N 4 or more and within 0.75 mag of the object's median, after the median colour of the objects in that filter (F213: colour from a first pass within 1.2 mag, as in the earlier run),
3. not at a fixed source (nothing within 0.3 arcsec in any exposure of another epoch).
Two candidates in one exposure: neither is taken. Exposures with a fixed source within 0.3 arcsec of the predicted place do not count as covering.
**False rate:** the same search at 8 places 60 arcsec away for every object and exposure, in bins of magnitude (below 25, 25 to 26, above 26).

## Seen again
An object is **seen again** if its matches come from at least 2 exposure groups and the chance to get that many false matches in its covering exposures (binomial, 95 per cent upper limit of the false rate of its bin) is below 1 in 10,000.
Over 178 objects this allows at most 0.02 false ones. A bin whose false rate is above 3 per cent per exposure is reported without this verdict.

## Not seen again
The chance to detect an object in an exposure is measured, not assumed: the share of fixed point-like sources of the same magnitude and filter, known from other epochs, that the exposure's catalogue has under the same cuts.
The object's flux is taken as 0.75 of its catalogue flux, because fluxes near the limit run bright (measured at 0.65 to 0.85 on the first page). An object is **not confirmed** if at least 3 detections are expected and the chance of
seeing as few as were seen is below 1 per cent. These are named on the page and leave the count. All others that are not seen again are "not testable". Provisional objects are counted apart and are not promoted.

## Distances
Fit to all positions with the Sun and the four giant planets and a weak bound-orbit prior. Given: best distance, formal 95 per cent range, and the range when any one pass is left out. The larger of the two is the quoted range.
No semimajor axis, class or resonance is given: 4.4 days cannot carry them. A perihelion limit is given only for objects beyond 60 au, with its range when any one pass is left out.

## Controls, before the 178 are opened
1. The known objects of the first page (true distances from JPL) go through the same code: each distance within 3 sigma and within 2 per cent; all with 3 or more expected detections seen again.
2. The 25 objects of the earlier run give the same matches with the new code (it reads the sky in tiles; nothing else may change).
A control that fails stops the work until the cause is found and logged.

## Known objects and earlier claims
On the day the page is made: JPL, SkyBoT, the Skydex entries and open pull requests, Zenodo, arXiv; Minor Planet Center files if they can be read, otherwise "not checked". S059's later detections were first published by @WoshuaJolk and are credited. Nothing is submitted anywhere.

## Wording
- "Later Roman images show N of 164 distant candidates where their first detections predict; the arc grows from 1.8 to 4.4 days and the typical distance error falls from X to Y au." Claim type: confirmation of our own page. Status: candidates.
- The not-confirmed objects are named in the summary, whatever their number.

---
# Amendment A1 (28 December 2026; before any catalogue is fetched or opened for this work)
Read since the plan was written: the text of @WoshuaJolk's page `98au-object` (not its table of positions), and on our own page the note that @VictorLiwentao reports longer arcs for R1400-S084, R1400-S107 and 2025 VG39 (no positions read here).
MAST's list was taken on 28 December: no exposure of this field later than 27 December 20:26 UTC (passes 140 and 142 point elsewhere).

**Added: whole shifted paths.** For every object the first detections are moved by 60 arcsec in 8 directions and the complete procedure is run on them, refits and verdict included. This catches false matches that come in groups, which a rate per exposure
does not. If more than 1 per cent of the shifted paths in a magnitude bin are "seen again", that bin is reported without the verdict. The number is given on the page in any case.

**Made exact, where the plan left room:**
1. False places count under the same conditions as real ones: inside the detector, no fixed source within 0.3 arcsec, exactly one candidate.
2. An exposure with a fixed source within 0.3 arcsec of the predicted place counts neither as covering nor as a match in the verdicts. If it does hold a matching detection outside 0.3 arcsec of any fixed source, that position is still used in the fit,
   as in the earlier run.
3. Chance to detect an object in an exposure: fixed sources seen in at least 2 exposures of other passes in the same filter, not flagged extended in at least half of them, nothing else within 0.4 arcsec, mean magnitude within 0.25 of the object's
   (its flux times 0.75; widened to 0.5 and 0.75 if fewer than 30); the share of them that this catalogue shows within 0.1 arcsec at S/N 4 or more and within 0.75 mag of the object's catalogue magnitude. With fewer than 10 such sources the chance is set to 0,
   which makes "not confirmed" harder to reach, not easier.
4. "The chance of seeing as few as were seen" uses these chances exposure by exposure (independent trials).
5. Leaving out a pass: all positions of that pass number, early or late, are removed and the orbit is fitted again.
6. The sky is read in pieces around each object's path (75 arcsec to each side), not all at once.

**S059.** After our own matches are committed, they are compared with @WoshuaJolk's published later positions (his table is opened only then): the median separation in common exposures should be below 0.05 arcsec, since both read the same catalogues. The result is given whatever it is.

**Order.** Controls (the 7 known objects and the 25 of the earlier run) are run and committed first; then the 164 and the 14 are opened, together and once.
The owner sees the results before any page is written.

---
# Note N1 (28 December 2026; controls, before any of the 178 is opened)
- **Known objects:** pass (`results/controls.json`): all 7 seen again; the 6 with an orbit lie within 3 sigma and within 0.4 per cent of its distance.
- **The 25 of the earlier run:** the first comparison did not agree: R1400-S056 had one match more (`r0140001073001001023_0002_wfi12_f129`). Cause: MAST answered 404 for that one catalogue on 27 December and serves it now. On exactly the files the
  earlier run had, all 263 matches are the same, at the same positions (`results/controls_oldfiles.json`). The code passes; the new catalogue is kept here, and the frozen step 1 of the other run is not touched.
- Whole shifted paths: 0 of 248 seen again (31 objects, R1400-K004 being in both sets) in the controls, all brighter than magnitude 25, so this says nothing yet about the faint ones.
- For the 25, 263 matches were found where 221 were expected with the flux factor 0.75: for bright objects the expected number is on the low side, as intended.

---
# Note N2 (28 December 2026; before any of the 178 is opened)
- The list of planned catalogues held five late arrivals of passes the plan does not name (pass 62 F087 and F146, pass 72 F129; one each for R1400-P010, S060, S063, S129, S163). They are left out: only late F106 of pass 72 and passes 73, 63, 75 and 76 are used. No control used any of them.
- MAST may refuse or lack single catalogues. They are listed by the program and count as not covering; nothing else changes.

---
# Note N3 (28 December 2026; after the opening, so nothing here changes a verdict)
- The 178 were opened once (`results/arcs_178.json`). Two of the 3,111 planned catalogues were refused by MAST (`results/refused.json`) and count as not covering.
- **A weakness of the "not confirmed" test, found afterwards.** The chance to detect an object is measured on fixed sources with nothing within 0.4 arcsec, so it does not know about bright neighbours; and misses of one pass are not independent, because
  the object hardly moves between them. R1400-S035 (all six misses) and R1400-S060 (three misses) lie 1.2 to 1.5 arcsec from sources some hundred times brighter; where the sky is free, both are at the predicted place with the right magnitude.
- **R1400-S049** lies just outside the 3-sigma search: a source of its magnitude keeps the same offset in three exposures of pass 73 (0.36 arcsec) and in all three of pass 63 (1.5 arcsec). At places 60 arcsec away no such chain was found (0 of 200, `posthoc/diag4.txt`).
- **R1400-S120** has two matches in pass 63 and is missed elsewhere, mostly near other sources. **R1400-S104, S125 and P007** show nothing; for S125 half of the exposures lie near a bright source.
- The registered verdicts stay (6 accepted and 1 provisional object not confirmed) and would be given as registered, with these findings beside them, marked as made after the opening.

---
# Note N4 (28 December 2026; after the opening and after the owner had seen the results; nothing here changes a verdict)
Asked for by the owner for the page: the count from the images never used before given apart, the registered verdicts first and later explanations marked as such, the failures expected by chance, the poor fits explained.
- **Images never used before** (`after.py`): passes 63, 75 and 76, with the first page's definition (covered at least twice, found at least once). 15 accepted objects had been looked at in these passes in step 1 of `roman-1400-tno-decam-orbits`; the count is also given without them.
- **Failures by chance** (`after.py`): 152 accepted objects have 3 or more expected detections, so at most 1.5 would fail by chance at the 1 per cent limit. Six objects that were seen again fall below that limit too: the test is harsher than its nominal rate, for the reasons in N3.
- **Bright neighbours, now by one rule** (`after2.py`): a source at least 3 mag brighter within 2 arcsec in any later catalogue. This gives 1.17 to 1.40 arcsec for S035 and 1.31 to 1.44 for S060, and replaces the loose wording of N3 ("some hundred times brighter").
- **R1400-S049:** its first detection of pass 72 (MJD 61398.922369) does not fit the others together with the later chain. Without it: 42.4 au, chi-square 19.8 for 16.
- **Poor fits:** chi-square per degree of freedom above 2 or one position beyond 4 sigma; the worst position is left out until neither holds, at most three times. Six objects, seven positions.
- **Ranges:** the first page gave 3-sigma ranges, this plan 95 per cent ones. The comparison on the new page uses the 95 per cent range of the same fit to the first detections alone.
- **Known objects:** JPL and SkyBoT asked again with the new orbits (`bodies.py`): no match among the 178; the three known ones they hold are returned. Minor Planet Center files were not read.
- **Wording:** as planned; the six not confirmed are named in the summary, the provisional one (P007) in the evidence table.

---
# Note N5 (28 December 2026; after a first independent review of the page; nothing here changes a verdict)
The reviewer repeated the matching with own code from the raw catalogues and got the same verdicts for all 145 (1,014 of 1,018 matches identical). It rejected the text of the page for the points below. Each was checked again here (`after3.py`, `results/after3.json`).
- **Catalogues already on disk.** The first line of this plan says "before any catalogue is fetched or read for this work, except as disclosed below". 1,139 of the 3,106 catalogues in the named passes were on disk already, from the first page's test and from step 1 of the other run; 490 of them are of passes 63, 75 and 76. The page now says so.
- **R1400-S104.** Three of its nine exposures are those of the first page's image test, which left it undecided (5 arcsec from a very bright star that no catalogue lists). Without them 3.0 detections are expected and the chance of none is 1.3 per cent.
- **R1400-P007.** The search circle ends at 1.5 arcsec, as planned, but the allowed region is larger in pass 63. With that counted the chance of no match is 2.0 per cent instead of 0.1 (the reviewer's own estimate: 0.7).
- **Poor fits.** Six of the seven positions left out lie along the motion, and so do 14 of the 15 positions beyond 3.5 sigma. The likely cause is the effective time of a catalogue position within its exposure. Not tested on images. This replaces the first explanation (speed alone), which does not hold: two other fast objects fit well.
- **Known objects.** The plan says "true distances from JPL". Only three have a JPL orbit; for the other three the distance on their Skydex pages was used, which is rounded to 0.1 au. For 2025 VG39 JPL's orbit rests on 38 days; @VictorLiwentao's orbit from 4,391 days gives 39.85 au from the Sun at MJD 61400, ours 39.86.
- **Groups.** The 3-hour bins are fixed in time and can split one visit. The matches of R1400-S034 (4) and R1400-S047 (4) all fall within 2 hours, in two filters. In the reviewer's own shifted paths at 15 to 120 arcsec, 1 of 5,648 passed, two matches of one visit split in this way.

---
# Note N6 (28 December 2026; after a second independent review of the page; nothing here changes a verdict)
The second reviewer got the same counts, distances and ranges with own code, and rejected the text again. Checked here (`after4.py`, `results/after4.json`):
- **What a brighter neighbour costs** was assumed (every miss within 2 arcsec of one was set aside), now it is measured: the density of catalogue sources of the object's magnitude at that distance from sources like the neighbour, over the density 3 to 5 arcsec away.
  R1400-S035: 0.9 detections expected at its six misses instead of 5.8 (chance of none 31 per cent). R1400-S060: 0.9 at its four misses instead of 3.6 (22 per cent). **R1400-S125: still 3.2 expected instead of 5.7, chance of none 0.8 per cent** (the reviewer: 2.9 and 1.3).
  So S125 was tested, and the page no longer says "hardly tested". R1400-S120: 4.2 instead of 4.6 expected at its seven misses.
- **Failures by chance:** 0.6 expected among 152 accepted objects from the actual chances; 1.5 is only the ceiling. The page gives both.
- **Along the motion:** N5 used two rules. With one (more along than across the motion) it is 7 of 7 positions left out and 14 of 15 beyond 3.5 sigma; one of the seven (R1400-S156, second) is almost diagonal.
- **R1400-S049:** the source beside its path is seen in 3 of 6 exposures of pass 73 and in 3 of 3 of pass 63.
- None of the later matches was looked at in the images. The page says so.
- **Shortened:** the lists of objects not testable, the detail on 2025 VG39 (N5) and on S049 (N4) are here and in the tables, not on the page.

---
# Note N7 (28 December 2026; after a third independent review of the page; nothing here changes a verdict)
The third reviewer confirmed counts, distances and ranges with own code and a search of the raw catalogues for 24 random candidates. Corrected on the page: S157 and S164 lie just outside the first page's 3-sigma ranges (cut by mistake in the shortening); errors of one sigma are labelled, S049's is given at 95 per cent;
S059 was reported to the Minor Planet Center by @WoshuaJolk; S104 is covered by 16 exposures, 9 of them deep enough to show it. New from the reviewer: outliers of fixed sources show no preference for the direction of motion, so an error fixed on the sky does not explain the poor fits; two of the seven offsets are half of the motion in one exposure or a little more, the most that timing can explain, so the page says "may".

---
# Note N8 (28 December 2026; after the fourth and last independent review of the page; nothing here changes a verdict)
**N7 is wrong about R1400-S157 and R1400-S164.** The first page's distances and ranges are from Roman, those of this run from the Sun, 0.44 to 0.50 au more. Compared in the same way (`after5.py`: from Roman, at the mean time of the first detections) all 145, and the 8 provisional objects seen again, lie inside the first page's 3-sigma ranges;
the closest is R1400-S157, 37.15 au against 35.32-37.48. The error was in the comparison only, not in any distance. The columns of `objects.csv`, the tables and the page now say from where each distance is measured, and `verify.py` makes the comparison from Roman.
