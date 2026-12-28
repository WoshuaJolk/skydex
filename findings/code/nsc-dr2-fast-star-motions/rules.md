# nsc-motion-audit: rules
Frozen 2026-12-26, before any outcome of any star in `sample.csv` was looked at.

These are the working notes, with every later change listed under Amendments. For publication (2026-12-27) only the wording about internal files and helpers was replaced; no rule, number, date or decision was changed. Several scripts and files named here are not attached.

## Question
**Did the new grouping in the NOIRLab Source Catalog DR2 make it give correct proper motions for fast stars, and up to what speed?** "Yes, up to X arcsec/yr" and "no" are equally reportable.

Known before this work:
- DR1 grouped within 0.5 arcsec, and its authors state that motions are effectively limited to about 200 mas/yr, depending on cadence (Nidever et al. 2018, arXiv:1801.01885, section 3.3.2). The flaw itself is theirs.
- Pan-STARRS1 split stars above about 200 mas/yr in the same way (Best et al. 2018, arXiv:1701.00490).
- DR2 replaced the grouping (Nidever et al. 2021, arXiv:2011.08868, section 3.3.2). Its remark that failures are "rare" and "mostly" in very crowded regions is about measurements lost or doubled at the borders between sky pixels (77,273 missing, 9,345 doubled). It is not a statement about fast stars. The paper checks motions only for stars that have a good NSC motion, so its check cannot see lost ones.
- Independent counts: Bihain (2023, arXiv:2308.00104, section 3.1) found 27 fast sources with separate "trailing point" entries in NSC among 2,102 matched Gaia sources. Fasbender & Nidever (2021, arXiv:2109.00088, section 3.4) note that grouping within 0.5 arcsec does not allow for fast motion (Solar System objects).
- Our own earlier test: no correct motion for 68 of 126 stars above 0.6 arcsec/yr and 29 of 30 brown dwarfs. This is why we look. Those objects are excluded here (311 Gaia stars and 153 brown dwarfs fetched).

## 1. Sample
Scripts: `gaia_pool.py`, `candidates.py`, `bd.py`. No query in them returns an NSC object identifier, an object's motion or a number of entries.
- Truth: Gaia DR3 from Data Lab. G 15-20.7, 10 or more visibility periods, at most 10 % multi-peak images, motion error at most 1 mas/yr, not a duplicated source. Above 0.1 arcsec/yr also parallax over 5 sigma and motion over 50 sigma.
- Speed bins (arcsec/yr): 0-0.02, 0.02-0.05, 0.05-0.1, 0.1-0.2, 0.2-0.3, 0.3-0.4, 0.4-0.5, 0.5-0.6, 0.6-0.8, 0.8-1.2, 1.2-2, over 2.
- Above 0.5: every star. 0.1-0.5: 250 eligible per bin. 0.02-0.1: 150 per bin, from the fields of faster stars. Order: sha256 of the Gaia identifier.
- Removed: every star for which the earlier test fetched NSC data, and everything inside its nine sky regions. Stars it listed but never fetched stay in, and the result is repeated without them.
- `main` has RUWE below 1.4. `ruwe` (1.4 or more, above 0.5 arcsec/yr) holds probable binaries and is exploratory.
- Brown dwarfs, separate: Best et al. 2020 and Kirkpatrick et al. 2021, 0.1 arcsec/yr or more, error at most 10 mas/yr, minus the 153 of the earlier test.

## 2. Eligibility, from single measurements and the exposure table
A detection lies within 0.5 arcsec of the Gaia path (motion and parallax) at its own date, one per exposure, within 0.7 mag of the star's median in that band. Brown dwarfs: 1.0 arcsec, because their published positions are poorer.
A star counts if it has at least 6 detections on 3 nights over 365 days, those dates and errors allow a motion error of at most 10 mas/yr, its median magnitude is 15 or fainter (saturated detections are already absent from NSC), and it is at least 0.5 mag brighter than the median depth of its exposures.

## 3. Outcomes
Code: `grouping.py`, `classify()`. An entry belongs to the star if it holds at least one of its detections. The classes are tested in this order, so each star gets one.
1. **Not in the catalogue**: no entry. The measurement table can only be reached through the entries, so an eligible star cannot fall here. This class is measured apart: stars with at least 10 exposures over a year whose r, i, z, Y or VR depth is a magnitude fainter than Gaia G, and no detection on the path.
2. **Correct**: some entry with at least 3 detections, at least half of them the star's, has a motion whose vector error is at most min( max(3 sigma, 10 % of the speed), max(20 % of the speed, 50 mas/yr) ). Sigma adds the NSC errors, the Gaia errors and 5 mas/yr per axis.
3. **Split**: not correct, and the largest entry holds under 80 % of the star's detections.
4. **No motion**: not correct, and the largest entry has no motion.
5. **Wrong motion**: not correct, and the largest entry has a motion.

**Lost** means not correct. This favours the catalogue: one good fragment is enough. Reported beside it: the share of stars with two or more entries of at least 2 detections each, whatever the class, and the share where the largest entry is the correct one.
- Chance neighbours: stars with a Gaia source less than 3 mag fainter within 1.5 arcsec of the path at any NSC date are marked `blend` and kept out of the primary result.
- Sensitivity, not primary: path radius 0.3 and 0.8 arcsec; plain 20 % agreement as the earlier test used.

## 4. Controls
- **Slow control.** Each eligible star above 0.1 arcsec/yr gets one star below 0.02 from the same field (0.2 degrees, within 0.3 mag, detections within a factor 2). Same code. This gives the failure rate unrelated to speed. 2 stars found no control (35 before amendment 2); they count in the rates, not in the differences.
- **Shifted path.** Each path moved 10 arcsec in four directions, same code. This gives the rate at which strangers pass as the star. If over 2 % of shifted paths reach 6 detections, the affected bins are reported as contaminated.

## 5. Prediction, frozen in `sample.csv`
Grouping as in the public code (`astro-datalab/nsc`, `python/nsc_instcal_combine_cluster.py`): DBSCAN with 3 points and eps = 0.4 arcsec, the average the paper gives for max(3 x median position error, 0.3 arcsec), then one pass that matches leftovers to the centres. Input: the Gaia path at the star's real detection dates and errors, 25 noise draws. The true eps varies by sky pixel: measured round 40 of these stars it is 0.42, 10-90 % range 0.30-0.50 (`eps_check.py`). `p_e3` and `p_e5` repeat the prediction at 0.3 and 0.5.
- `p_lost` is the share of draws classed lost. Predicted lost if 0.5 or more, at eps 0.4 only. `v_split` and `v_lost` are the speeds at which this star, seen on the same dates, would first split or be lost.
- What drives it is the gap between visits, not the total time span: visits closer than eps / speed chain together.
- **Code version.** The two grouping functions did not change between 2020-05-20 and the last commit to that file before the paper (2020-07-11), and today's `combine.py` does the same steps. No tag or version is recorded in the catalogue tables, so we cannot tell whether DR2 was built with exactly this code.
- **Possible defect in that code.** Labels of the second pass are shifted by max+1, so a leftover that matches an existing centre seems to become a separate entry instead of joining it. The prediction follows the code. `p_joined` follows the paper's description. Which fits better is exploratory.
- **Test.** Among unblended main stars above 0.3 arcsec/yr: balanced accuracy of predicted against observed loss, with interval. The explanation is supported if the lower limit is above 0.65 and, within speed bins, the Mantel-Haenszel odds ratio has a lower limit above 2. It is refuted if the balanced accuracy has an upper limit below 0.6.

## 6. Repair
- Rule: the plain linking rule of the earlier test, with CatWISE agreement, unchanged. It covers 0.5-6 arcsec/yr only, so it cannot repair slower losses, and we say so.
- Recovery: share of lost stars above 0.5 arcsec/yr for which it returns a motion within 20 % and a position within 1 arcsec at 2016.0.
- Wrong joins: accepted tracks that use a detection of the star but give a motion off by more than 20 %, or include an entry that mostly belongs to something else.
- False tracks: 40 tiles of 0.7 x 0.7 degrees at random NSC pointings with at least 15 exposures, none within 1 degree of a region of the earlier test: 14 above galactic latitude 40, 14 at 15-40, 12 below 15. Every accepted track without a Gaia star of that motion counts as false. CatWISE shifted by 60-90 arcsec in 8 directions gives the chance part.
- Accidental agreement: Nosirov et al. (2026, arXiv:2611.35343, section 4) warn that a wrong NSC motion can agree with CatWISE2020 by chance, and the rule relies on that agreement. Measured three ways: how often the rule returns a fast motion for a slow control; how often an entry motion that disagrees with Gaia agrees with CatWISE; and how often tracks at true positions agree with the CatWISE motion reversed.
- No star or tile here has been seen by the rule. **Held out:** `sealed` = 1 in `sample.csv`, about a quarter of the sky in cells of 15 degrees in right ascension by 1/6 in sin(dec). The repair is not run there. It is kept for a revised rule.

## 7. Statistics
Primary: `main`, unblended stars.
- **Main number: X**, the top of the highest speed bin such that in it and in every bin from 0.1 upward the 95 % upper limit of (loss minus loss of its own controls) is under 10 percentage points.
- "The upgrade works up to X" if X exists. "It fails above X" if in two neighbouring bins the 95 % lower limit is above 10 points. Otherwise "not resolved between". If no bin up to 1.2 fails, the answer is **no flaw**.
- Beside it: loss rate above 0.5 arcsec/yr with its controls, and the speed where a fitted curve (constant control rate plus a cumulative normal in log speed) reaches 10 % and 50 % excess.
- Intervals: Wilson for rates; for differences and the curve, 10,000 bootstrap draws of whole 15-degree sky cells with matched pairs kept together. Bins with under 20 stars are shown and never decide.
- Crowding, secondary: `dense` = 30 or more Gaia sources within 60 arcsec, or within 6 degrees of the LMC, 3 of the SMC, 12 of the galactic centre. Loss dense against sparse within speed bins, Mantel-Haenszel. "Crowding is the main cause" needs an excess in dense fields and none in sparse ones.
- After the main result: our split share in Bihain's speed range against his 27. His sources were not used to choose anything here.
- Exploratory: brown dwarfs, `ruwe`, blended stars, camera, magnitude, number of visits, the label defect.
- Rates hold for stars NSC observed often enough, not for the whole sky.

## 8. Stop
- Fewer than 200 eligible `main` stars above 0.5 arcsec/yr: stop before measuring.
- Slow controls lost in over 20 %: the test or the criterion is broken. Stop and look at controls only.
- Loss above 0.5 not above its controls (95 % lower limit of the difference at or below 0): report "no flaw" and do not run the repair.
- Over 2 % failed queries after retries: finish them first.
- First 100 controls are run alone, to check code and units, before any star above 0.1 arcsec/yr is classified.

## Amendments
### 1. 2026-12-27, no outcome seen: grouping length per star
Reason: at 0.4-0.5 arcsec/yr the predicted loss is 44 % for eps 0.3 and 11 % for eps 0.5, so one average value makes the prediction weak. `eps_star.py` asks the server for the median position error of all measurements within 0.02 degrees of each star above 0.1 arcsec/yr. `predict2.py` then repeats the prediction with each star's own eps. The 0.4 version in `sample.csv` stays unchanged beside it. Stars with fewer than 100 measurements keep 0.4 and are counted.
Order of events: `eps_star.py` was first run (48 stars, then the rest) before this text was committed. `predict2.py` had not been run at the time of this commit.

### 2. 2026-12-27, no outcome seen: changes after a second check of the design
Where this differs from the text above, this holds. Committed before the sample is rebuilt or any new prediction is computed.

**Wording.** We measure a *clustering speed limit*, not a "flaw". What the authors wrote:
- DR1 paper, section 3.3.2: motions are "effectively limited to <~200 mas/yr (although this depends on the cadence)".
- DR2 paper, section 3.3.2, on the DR1 method: it "did not allow [...] the ability to detect fast-moving objects. In NSC DR2, we employed a hybrid spatial clustering algorithm".
- Data Lab page for NSC: the grouping "was substantially upgraded in DR2 to better handle faster moving stars and more robustly measure proper motions".
- DR2 paper, section 6.4: NSC "measures motions many times smaller than this [150-200 mas/yr] at high significance"; its two example stars move at 270 and 205 mas/yr. No upper speed is given.
- "Rare" (section 4, Caveats) is about measurements missing or doubled where sky pixels meet. The authors did not say that losing fast stars is rare.

**Scope.** Holds for stars of G 15-20.7, mostly red dwarfs near G 17, observed often enough. Not shown for the 21-23 mag objects people often search for.

**Eligibility** (`eligible2.py`, `calibrate_depth.py`, `sample2.py`). Section 2 used NSC's own detections and errors, which removes badly scattered stars and hides failures. Now only exposure dates, pointings and depths count: at least 6 expected detections, 3 nights, 365 days, and an expected motion error of at most 10 mas/yr with 30 mas per detection. The chance of a detection in an exposure was measured on stars slower than 0.02 arcsec/yr. Every star tried before is judged again; controls are chosen again by the same rule, without looking at their detections. Stars left out at the first coverage cut (fewer than 6 pointings within 0.9 degrees) are not reconsidered.

**Outcomes** (`outcome2.py`). Classes, tested in this order: absent (no detection on the path); correct; too few detections (1-5); split; no motion; wrong motion. All but "correct" are lost. The separate count of absent stars in section 3 is dropped, because absent stars are now in the sample.
**Correct**, one tolerance: vector error at most max(15 % of the speed, 30 mas/yr), and an error per axis of at most max(speed / 5, 20 mas/yr), so that the motion would be significant at 5 sigma. A control is judged with the speed of its fast partner in both limits, so both face the same absolute test. Slow stars without a partner use their own speed.
Three senses, all primary and always reported together:
- *any*: some entry that is at least half the star's passes. What careful work could still recover.
- *largest*: the entry with most of the star's detections passes.
- *nearest*: the entry nearest to the star's Gaia position at 2016.0 passes, whoever it belongs to. What a user meets.
The classes use *any*. Sensitivity: the first tolerance rule.

**Controls.** A pair is dropped if either star is blended. Colour is not matched: the fast stars are much redder (BP-RP about 2.6 against 1.1). Number of visits and gaps match only roughly.

**Main number** (`curve.py`). X is the speed at which a smooth curve fitted to the pairs reaches 10 points of loss above the controls, with a 95 % bootstrap interval over sky cells (10,000 draws). One X per sense. The bins stay as a table and decide nothing. Control loss is also reported per speed bin, because the curve fits one constant c. If the control bins disagree with a constant (chi-square over the seven bins from 0.1 to 1.2, p below 0.01), the per-bin difference is shown beside the fit, and X is fitted once more with each bin's own control loss held fixed. The frozen fit with one c stays the main number, and any difference between the two is stated. The condition on neighbouring bins in section 7 is dropped. The stop rule stays: if the loss above 0.5 arcsec/yr is not above its controls in any sense, report no limit found and do not run the repair.

**What will be reported for each X.** If the interval crosses a border, both statements are given.
- Below 0.2: the DR2 grouping does not carry motions beyond the limit the authors gave for DR1.
- 0.2-0.4: the upgrade helps somewhat; motions are dependable up to X, at most twice the DR1 figure. A search above X must not rely on the motion column alone.
- 0.4-0.6: the upgrade works for all but the fastest stars; two to three times the DR1 figure.
- Above 0.6, or not reached by 1.2: the upgrade works at nearly all speeds. The earlier test's result then came from its sample or its criterion, and we say so.
If the three senses fall in different regions, each is stated, *nearest* first.

**Prediction** (`predict3.py`). As in amendment 1, under the three senses, for stars with at least 6 detections, since grouping acts only on what was detected. The test in section 5 uses *any* and is repeated for the other two. The first prediction (eps 0.4) is kept in `sample.csv` and as `p_any04`.
Blank-prediction stars (<6 detections) stay in X and all loss rates, and are excluded only from section 5. Unpaired stars (2) enter raw rates only.

**Brown dwarfs.** Also removed: those the earlier test fetched under a Gaia identifier, and those already in the Gaia sample. Their expected magnitudes come from J and spectral type, so their eligibility is rougher.

**Power** is recomputed by `power2.py`. `power.py` and the prediction in `predict.log` belong to the first version.

### 3. 2026-12-27, no outcome seen: a baseline for the predicted X
`predict3.py` gave a predicted X (0.20 any, 0.18 largest, 0.14 nearest) that assumed controls are never lost. Some stars miss the tolerance through measurement noise alone, and the controls will too. `predict_base.py` computes that share with grouping switched off and subtracts it. No star's prediction changes. Written before it was run.
Disclosed: the first version of `predict3.log` printed how many stars per speed bin have 6 or more detections. Those numbers were not read; the total over all speeds (1,493 of 1,592 unblended stars) was seen. The blank predictions in `sample2.csv` show which stars have fewer.

Added 2026-12-27 to amendment 2, before any outcome, after that check: the two sentences on blank predictions and unpaired stars, the number of unpaired stars in section 4, and the rule for control loss per bin.

### 4. 2026-12-27, no outcome seen: how the measurement is run
`measure.py` downloads, then classifies; `analyse.py` prints every number. Both were tested on stars outside the sample and on mock outcomes, and committed before the download started. Order: download everything; classify the first 100 controls (hash order) alone; stop if over 20 % are lost; then classify the rest once.
Released now: the 1,616 `main` stars above 0.1 arcsec/yr and their controls. Not run now: stars at 0.02-0.1, `ruwe`, brown dwarfs, repair.
Look by eye: ten lost stars and five lost controls (sense *any*, unblended), the first in the order of sha256("eye" + identifier).
Shifted path: 10 arcsec in four directions on the same downloads.

### 5. 2026-12-27, AFTER the outcomes: notes
No rule and no measurement or analysis code changed after the first outcome was seen.
- The sensitivity line "plain 20 % rule" is meaningless against controls: 20 % of a slow star's motion is far below the measurement error, so controls fail it by construction. Only its raw loss for fast stars is usable.
- `why_wrong.py` was written after the outcomes and is exploratory.
- X lies at the lower edge of the sampled speeds (0.1). The slow bins 0.02-0.1 in `sample2.csv` were not run.

### 6. 2026-12-27, AFTER the outcomes and after a separate recalculation of the result: extra tests
Everything here was decided after the main result was known. The meaning of each outcome is fixed now, before these numbers exist. Already seen at that point: in 60 pairs matched from the frozen controls, a difference of -2 / +3 points (any / nearest) at 0.1-0.2.

**Is the loss at 0.1-0.2 caused by speed?** The frozen controls are bluer than the fast stars.
- `match2.py` draws a new slow control (under 0.02 arcsec/yr) for every unblended fast star: BP-RP within 0.3, G within 0.4, expected detections within a factor 1.5, time span within a factor 1.25, nearest on the sky. It comes from the cached field lists; about half share the star's field. Selection gave 1,388 pairs, 235 at 0.1-0.2 and 245 at 0.2-0.3. No detection of these controls was looked at. Pairs with a blended control are dropped. Tolerance as before: the partner's speed.
- Decision for 0.1-0.2, for each sense separately: if the difference is under 5 points, or its 95 % interval includes 0, the text says that no loss due to speed is shown below 0.2, and X becomes a footnote. Otherwise the loss at 0.1-0.2 is due to speed and not colour, and X stays as a secondary number. Either way the matched table is the main table for all bins, with the frozen one beside it.
- The 300 frozen stars at 0.02-0.1 are measured with their own speed in the tolerance (30 and 20 mas/yr), against the frozen control of their parent star under the same limits. A difference whose interval excludes 0 means the loss starts below 0.1 or has another cause than grouping. Otherwise they serve as the still end of the table.

**The public code** (`code_test.py`). `seqclusterpm` was added to the public code in May 2024, long after DR2, so it does not bear on DR2. The line in question is in `hybridcluster()`, `labels[bdb] = labels2+np.max(labels)+1`, at commit 78b3141, the last before the DR2 paper. The original functions are run with the line as it stands and with `labels[bdb] = labels2`.
- If the changed line brings back under 5 % of the lost stars, the line does not matter for fast stars, and we say so.
- Did DR2 behave like the line as it stands? Count what the catalogue did with leftovers that the code matches to a centre and that lie over 0.6 arcsec from all its members. 80 % or more in a separate entry: DR2 behaves like the public line. 80 % or more joined: like the changed line. Between: not established.
- Wording: "in the public code we find".

**Repairs.** Ties for *largest* (same on-path and total number of detections): the entry nearer the 2016.0 position. Absent stars fail in every sense, even if a neighbour's entry is near and happens to have the right motion. "Wrong" stars with some detections in another entry are listed as *minor split*; "wrong" keeps those with one entry. No loss rate depends on that label.

**Relinking** (`nsc_mover_relink.py`, tested by `relink_test.py`). For lost stars, how many get a motion within the audit's tolerance? Tested with the Gaia motion as input, with an input 20 % off in a random direction (the fair test, since the first selects points near the true path), and on a path moved 10 arcsec, where nothing should be found. The method is recommended only if the fair test brings back at least half of the stars lost in the sense *any* and the empty path gives a motion in under 5 % of cases.

### 7. 2026-12-27, results of amendment 6: notes
- `code_test.py` was changed three times before it produced a result, only to make 2020 code run with today's numpy: dlnpyutils of July 2020, a one-element radius passed as a number, and eight one-element assignments written with `[0]`. The tests and their meaning did not change.
- Matched pairs: all three senses show loss due to speed at 0.1-0.2, so X stays as a secondary number (matched: 0.183 / 0.165 / 0.128). The matched table is the main table.
- Relinking met both of its marks.

### 8. 2026-12-27, after the draft: a warning in the tool
The check of the draft led to a warning when the fitted path misses the expected position by more than 0.12 arcsec. On the 555 lost stars it caught 14 of 23 wrong results and flagged 21 of 469 right ones, but the limit was chosen on those. `warn_test.py` runs it once on cases not used for the choice: the 1,037 stars with a right catalogue motion (start 20 % off) and the lost stars with a start 35 % off, in new random directions. Those numbers are the ones reported, whatever they are. The limit is not changed afterwards.
Result: 15 of 24 wrong results warned and 21 of 469 right ones flagged (lost stars); 3 of 6 and 3 of 1,020 (stars already right). Correction: the DR1 sentence quoted in this file is in section 3.4 of that paper, not 3.3.2.
