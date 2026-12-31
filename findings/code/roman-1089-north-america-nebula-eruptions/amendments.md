# Amendments to prereg.md (times: see the commit that adds each)

A1. Before any UKIDSS data beyond the calibration detector were read. Reason: gaps in the rules found while writing the code, not a result.
- "Appeared" also needs: no UKIDSS K source within 2.5 arcsec that is as bright as the Roman source plus 1 mag or brighter (UKIDSS may have merged two stars into one, half way between them);
  at least 3 UKIDSS K sources of that epoch in each quadrant within 25 arcsec (this is what "UKIDSS covered the place" means).
- An exposure in which Roman has no PSF measurement, or a fit quality number above 1,000, is left out if another exposure is good; if none is good the source is not used.
- Halo limits: for each 2MASS K range, the largest distance at which stars more than 60 arcsec from listed young stars still show more than 3 times the change rate of places far from bright stars
  (and more than 0.2%). Set by `select_k.py halo`, stored in halo.json, committed before the list is opened.
- G2 fails if fewer than 20,000 ordinary stars are available.

A2. Before any UKIDSS data beyond the calibration detector were read, and before any gate was run. Reason: terms the pre-registration uses without defining them, and faults found by testing
the code on the calibration detector (already seen) with planted movers and planted changes. New thresholds: `RULES_A2.json` and the keys "group" and "crosstalk" of `RULES.json`; no old key was changed.
The outputs of the tests named here are in `a2_tests.txt`.

Selection
- Movers. The pre-registration excludes fast movers from "a change"; the gate code did not, and the list code missed those that had moved by 1.1 to 2.5 arcsec. A star that moved by about 1 arcsec (53 mas/yr over 20 years)
  already looks like a fade of 1 mag. Now: a faded source is a mover if a Roman source within 0.5 mag of its UKIDSS K lies within 4 arcsec and has itself no UKIDSS K source of that epoch within 0.6 arcsec; a brightened one is a mover
  if such a mover lies within 4 arcsec and matches it in brightness; and any source within 1 arcsec of a Gaia DR4 star above 100 mas/yr, taken back to the UKIDSS year. Movers are counted apart, in the gate too.
  Gaia stars of 65 to 180 mas/yr are the control: how many are still left as a change is printed.
- Group. The K light of everything within 3 arcsec must have changed in the same direction by 0.5 to 2 times the change claimed for the source (UKIDSS sum within one frame set). This removes wrong splitting of blends by UKIDSS. It applies to tiers A and B.
- Second detection. A faded source must also be detected by UKIDSS in J, in H or in the other K epoch. K-only single detections are not counted.
- Crosstalk. The UKIDSS camera leaves false images at steps of 51.2 arcsec from bright stars, along the rows and columns. Which steps (1 to 8) from which stars (2MASS K classes) are masked is set from ordinary stars more than
  60 arcsec from listed young stars: the share of UKIDSS sources without their light in Roman at that step is more than 3 times the share half-way between steps (and than the overall share), with at least 3 cases.
  Set by `select_k.py xtalk`, stored in xtalk.json, committed before the list is opened. An image cannot show this fault: the false star is really in the UKIDSS image.

Classes (`classes.py`)
- Inside the cloud: at least 10 listed young stars within 8 arcmin.
- "In a published list of young stars" means Guieu+2009, Rebull+2011 (complete list and table 8), Fang+2020 table 4, Kuhn+2020 tables 2 and 7, within 1 arcsec. The list is named for each object; most are candidate lists, not members with a spectrum.
  Objects of Fang+2020 table 6 (infrared excess, not members) are never "likely young".
- Infrared excess, Spitzer: the K, [3.6], [4.5] rule of Gutermuth et al. (2009, appendix A.2) with their dereddening, [3.6] brighter than 14.5; magnitudes from GLIMPSE360, else from the Spitzer SEIP list. K is the UKIDSS epoch that gives the smaller excess.
- Infrared excess, WISE: W1-W2 above 0.5 and dereddened K-W2 above 0.5, no artefact flag in W1 or W2.
- WISE is used only if the other UKIDSS K sources within 6 arcsec together have less than half the K light of the source, and the WISE position is within 1.5 arcsec.
- Regular period: a sinusoid of 80 to 1,000 days on a straight line takes away at least 70% of the scatter of at least 15 points, half amplitude at least 0.15 mag, reached by at most 1% of 200 shuffled light curves; ZTF (nightly medians) or WISE visits.
  The WISE visits are half a year apart: a period below a year found from them alone is not quoted, only "regular".
- Long change in WISE (words "long eruption candidate", "long fade"): every visit from some date to the last one, at least 2 years, is brighter (or fainter) by 0.7 mag or more than the median of all earlier visits, of which there are at least 3.

Images
- One control per candidate: a tier A star without a change, within 0.06 degree of it, close to its old or new brightness. The reviewer sees the UKIDSS K image of the epoch of the change, the Roman image blurred to the same sharpness and the Roman image as taken,
  the first two on one brightness scale set by the zero points; numbers only, order at random. Question for each: is the star in the circle brighter, fainter, the same, or cannot tell.
- More than 60 candidates: tier A first, then tier B in order of the size of the change, up to 60; the rest is listed as "not looked at".

A3. Before any UKIDSS data beyond the calibration detector were read, and before any gate was run. Reason: faults of the class rules found by running the class code on known objects: the variables of Lucas+2017
(their published K values, invented Roman values; `mock_list.py`, `per_look.py`), Miras, long-period variables and ordinary stars of the field (`ztf_test.py`, `classes.py wisetest`, `wise_step.py`); and one source of data named wrongly in A2.
All outputs are in `a3_tests.txt`. The limits were set on these test stars, so the test numbers are not an independent measure of the error rate.
- Regular period. WISE visits come every half year, so any slow change is also fitted by a period near 180 days: UGPS J205009.39+442652.5, a listed young star that has faded in WISE from W1 = 9.2 (2010) to 13.0 (2024), came out as "regular" and so as a "likely giant".
  Now the sinusoid of 80 to 1,000 days must also take away at least 0.1 more of the scatter than the best sinusoid of 1,000 to 10,000 days does, and than the best single jump does (WISE: jump together with an offset between spring and autumn visits,
  because the light of a blend is split differently in the two scan directions). Keys "slow_days", "slow_margin" of `RULES_A2.json`. Tests, WISE: regular are 14 of 45 Miras, 2 of 40 other long-period variables, 0 of 96 ordinary stars, and
  2 of 51 known variables (both are giants). ZTF: 11 of 12 Miras, 0 of the 18 known variables. Cost: most Miras cannot be recognised from WISE alone, so "likely young" without a ZTF light curve does not exclude a giant.
- Long change in WISE. Saturated stars jump between the visits of 2010 and those from 2013 on (median -0.95 mag for W1 brighter than 5, -0.34 for W1 6 to 7, +0.01 for 7 to 8; -1.24 for W2 brighter than 4, -0.04 for 6 to 7), which made five Miras and one other
  long-period variable look like long eruptions. Now the fainter of the two levels must be fainter than W1 = 7.0 or W2 = 6.0 (key "faint_level_min"). After that: brighter for long 0 Miras, 0 other long-period variables, 0 ordinary stars; the known eruption HBC 722 is still found.
- Gaia. The stars with a large proper motion come from Gaia DR3 at IRSA (`gaia_irsa.py`), not DR4 as A2 says: the DR4 service at ESA was overloaded, and the VizieR copy in Cape Town (`gaia_pm.py`) stopped answering for the northern boxes.
  The stars Cape Town had delivered are all in the IRSA list, with the same motions (`a3_tests.txt`). The limits are unchanged.

A4. After the UKIDSS table was downloaded, before it was compared with Roman anywhere outside the calibration detector, and before any gate was run. Reason: the dates of the UKIDSS K epochs, which the pre-registration gives wrongly
("epoch 1 in 2005-2007, epoch 2 in 2010-2012"), were read from the archive (`getkdates.py`: date of each K image).
- The K images are of 2005.8 to 2006.6 and of 2010.5 to 2012.8. Of 265 frame sets, 243 have both epochs, 22 only one; in 53 of them the archive's "epoch 1" is the later one. "Epoch 1" and "epoch 2" in the code are only names.
- The selection treats each epoch by itself, so it does not change. Two steps used fixed years and now use the real date: the place of a fast Gaia star (`select_k.py`), and the choice of the UKIDSS image shown to the reviewer (`images.py`). Every date on the page comes from this table.
- UKIDSS table used: DR11PLUS gpsSource from the Edinburgh archive, all boxes delivered; the Cape Town copy was not needed.

A5. After Roman and UKIDSS were matched, before any gate was run and before the halo and crosstalk limits were fixed. Seen before writing this: grouped counts of sources more than 60 arcsec from every listed young star
(`halo_look.py`, `rate_look.py`, outputs in `a5_tests.txt`). No single object, and nothing within 60 arcsec of a listed young star, was looked at.
- Galaxies looked like fades. Of 3060 changes among these sources away from bright stars (each UKIDSS epoch counted by itself, here and below), 3013 were fades, red (median H-K 0.95), and in 2406 the other UKIDSS epoch agreed within 0.3 mag. They are extended: 1914 of 8917 sources that both surveys call extended "changed",
  against 298 of 911047 that both call stars (48 of 655389 in tier A). The Roman point-source flux leaves out most of a galaxy's light. G2 would not have shown this, because its stars have H-K below 0.6.
  Now a fade must also hold for the light within 0.8 arcsec (aper08_flux on the scale of stars, column a8 of `match.py`). Extended sources are not thrown out: a young star with a nebula is still used, but its light must really be gone. In G3 the light around the star stays when a change is planted.
- A UKIDSS detection classed as noise (class 0) is not used: 133 of 3541 "changed".
- Halo limits. A1 measures them from the change rate by distance. The first run gave 60 arcsec for every class from K 5 to 11 and left 229089 of 798568 stars, because the camera crosstalk of A2 (51.2 arcsec) falls in that ring.
  Now places where crosstalk may fall (all 8 steps of every star with K below 11) are left out when the halo is measured, and "change" is the change of the rules, not the bare difference in magnitude. The thresholds of A1 (3 times the rate far away, more than 0.2%) stay.
- Planted changes on the calibration detector (DR11, every copy of the star changed): 0.91 to 1.00 found for K 12.6 to 15.4; fades 0.94 to 1.00 over the whole range; none is lost to the 0.8 arcsec rule.
- Also printed at the gate, not required: the change rate of red sources (H-K 0.6 or more) more than 60 arcsec from listed young stars, because the candidates are red and G2 does not cover them.

A6. After the match was repeated for A5, before any gate was run and before the halo and crosstalk limits were fixed. Seen before writing this: grouped counts of sources more than 60 arcsec from every listed young star
(`halo_rings.py`, `rest_look.py`, outputs in `a6_tests.txt`; each UKIDSS epoch counted by itself). No single object, and nothing within 60 arcsec of a listed young star, was looked at.
- Halo limits. With A5 the rule gave 150 arcsec for every class and left 766 of 708086 sources, because the rings around faint stars are full of the halos of brighter ones. Now each class is measured outside the halos of all the other classes (first guess 150, 100, 60, 45, 30, 25, 15, 12 arcsec,
  repeated until nothing changes), with rings out to 300 arcsec. The thresholds of A1 stay.
- Seen once. Of the 187 changes left in tier A after A5, 137 were detected by UKIDSS in K at one epoch only and 148 have no Roman source within 0.6 arcsec; the median fade was 5.36 mag. Where both UKIDSS epochs agree, 7 of 716157 changed.
  A source that UKIDSS saw in K only once and Roman does not see at all is most likely a fault of the UKIDSS image. The pre-registration counts "no Roman source at all" as a fade; now that holds only if both UKIDSS epochs saw it. The others are listed apart ("seen once", list_once.csv), with their number on the page, and are not counted.
  This can hide a star that really disappeared after one detection.
- One bad Roman exposure. In tier B 218 of 429 changes had the same K in both UKIDSS epochs. Now a change must hold in every usable Roman exposure, not only in their median.
- Left after this, outside halos: 276 of 1083733 source-epochs (before: 616); star-like in both surveys and tier A: 17 of 653310. The planted changes on the calibration detector are found exactly as often as before.
- The rules were adjusted on these counts, so G2 is not an independent measure for them; it is reported as pre-registered. No further change of the selection is made before the gates.

A7. THE FIRST FULL RUN OF THE GATES FAILED AT G3; this is the one documented repair the pre-registration allows. The list has not been opened. Outputs: `gate_run2.txt` (the failed run; run 1 had stopped at a cut-off code line in G3, repaired in the commit before it without a change of any rule), `a7_tests.txt`.
- Result: G1 passed (12 of 15 found, 13 covered), G2 passed (4 of 727897), G3 failed: of changes of 1.5 mag planted at 1751 young stars 61% were found, 70% are required (48% of the brighter, 74% of the fainter ones).
- Cause: 551 of the 1751 planted brightenings end above the Roman bright limit, K = 12.0. That limit was set from a look at one detector. Aperture magnitudes do go wrong for brighter stars (last column of `a7_tests.txt`), but the selection uses the point-source fit.
- Test (`bright_look.py`): 2MASS stars more than 60 arcsec from listed young stars against the Roman value, every third exposure. Usable values are within 0.3 mag of 2MASS for 99.1% of the stars of K 11.5 to 12.0 and 99.5% of K 11.0 to 11.5 (98.7% for K 12.0 to 12.5, inside the old limit);
  too bright by more than 0.3 mag: 0.00% and 0.00%. A usable value exists for 94% and 86% (95%); it falls to 64% for K 10.5 to 11.0.
- Repair: the Roman bright limit is K = 11.0. "Appeared" sources keep K = 12.0 (new key "appeared_min_k"), because UKIDSS itself has no good values for stars brighter than about 11.5 to 12.
- The requirement of G3 stays, and the planted stars that stay above the limit still count as not found. G3 becomes stricter in one point: a planted brightening counts only by the share of real stars of its new brightness that have a usable Roman value, relative to its old one (`bright_usable.json`), because a planted flux does not saturate.
- A star called brighter whose Roman value is brighter than K = 12.0 is marked on the page as measured in the range opened by this repair. If the gates fail again, the run stops and the owner is told.

A8. AFTER THE LIST WAS OPENED (once, after gate run 3: 622 stars, `list_opened.csv`, kept unchanged). This cut was made with the list in view; that is said here and on the page.
- "Appeared" (a Roman source without a UKIDSS K source of one epoch at its place) was not covered by any gate, and 262 stars had that label. For 231 of them the star is in UKIDSS K at its other epoch or in another frame set, or in 2MASS, within 1 mag of the Roman value
  (`appeared.py`: UKIDSS only 130, UKIDSS and 2MASS 94, 2MASS only 7). These stars did not appear; one epoch of the UKIDSS catalogue lacks them. They are set apart (`gaps.csv`, `mainlist.py`) and not counted.
  A real star that was faint only at that one epoch would be lost here; this was not followed up.
- The other 31 "appeared" sources and all 360 brighter and fainter ones stay: 391 stars go on to the classes and the images. None of the 262 is within 1 arcsec of a listed young star.

A9. After the list was opened, before any image was seen. Classes used here are preliminary (young star lists, Spitzer and WISE colours, SIMBAD; no light curves yet).
- The remaining 31 "appeared" sources were looked up in Roman's F184 and F106 catalogues (`other_filters.py`): 31 are in all three filters, so they are real sources and not faults of the F213 images.
- Fault in the code, not a new rule: the pre-registration excludes stars with a Gaia motion above 100 mas/yr, but the code tested only the UKIDSS places, not the Roman place of "appeared" sources. The rule is now applied at Roman's date and at both UKIDSS dates to all 391 stars (`image_order.py`).
  It removes 8, all "appeared", K 12.2 to 13.3, moving 140.5 to 279.0 mas/yr (`movers.csv`): stars that moved, not eruptions. 383 stars are left.
- Order of the images. A2 allows 60 and says tier A first, but tier A alone has more than 60 stars and A2 gives no order within it. The claim is about likely young stars, so they come first, both tiers (45); then "appeared" sources that are point-like in at least half of their Roman exposures, brightest first (15): 60 in all.
  The other 323 are listed as "not looked at" and are in no claim. Light curves can only move a star from "likely young" to "likely giant", so they cannot add a star that was left out here.

A10. After the list was opened, before any candidate's panel was seen (two control panels were looked at) and before the reviewer started.
- UKIDSS cut-outs. The archive's image search answers 404, so the cut-out program behind it is asked directly by file name and pixels. Two faults were found and repaired before any use: it sends its first picture again unless every request has its own name,
  and it counts the detectors 1 to 4 where the catalogue counts 2 to 5. The date, the size and the place of every reply are now checked (`images.py ukidss`).
- Panels. The core of a star too bright for Roman has no value; the code had filled it with background, so an unchanged control looked 1 mag fainter. Such pixels are now drawn in blue and, in the blurred image, take the largest value within 0.5 arcsec. The star shown is then at least that bright.
- Trial on the 49 controls that had arrived: brightness change measured on the images themselves within 0.2 mag of zero for 48; the other has a missing core.

A11. After the blind review (60 controls, share called "same" or "cannot tell" 1.000: valid; 41 of 60 candidates kept, 38 of them likely young, 32 of those not in the lists of known variables).
- One star that the catalogue called fainter was called brighter by the reviewer: 2MASS J20570733+4337043. Its core has no value in the Roman F213 image because the star is too bright for the detector; the catalogue value there is wrong and far too faint.
  The pre-registration says that stars beyond the bright limit are listed apart and never counted. That stays: it is in no count. It is reported as a separate object, found by the image check and not by the pre-registered selection. Its Roman K value is a limit ("at least this bright").
- Because the selection cannot find such stars, the whole field was searched for them once (`too_bright.py`): UKIDSS stars of K 11.5 to 16.5 without a valid F213 value that are brighter by 1 mag or more in Roman F184 than their UKIDSS H and K predict.
  Of 893725 stars, 286 qualify; with both UKIDSS epochs free of any error bit, outside the halos and saturated in F184, 1 is left: the same star. This search was designed after that star was seen, so it shows only that there is no second one like it.
- The three "appeared" sources that the reviewer kept have no UKIDSS star at their place and are in no list of young stars. They stay "unclassified" under the rules and in no count of young stars; they are described one by one.
- SPHEREx (2025-2026), allowed by the pre-registration for dating, is now read for these four objects and for control stars near each of them. Nothing of it had been looked at when this was written.

A12. After SPHEREx was read (after A11).
- SPHEREx was read only for 2MASS J20570733+4337043, not for the three "appeared" sources that A11 also names: at K near 15.5 to 15.8 they are too faint and too crowded for its 6 arcsec pixels.
  Method (`spherex_k.py`): star and 2MASS neighbours fitted together in each exposure, scale from the neighbours. The K step was written and run first; H and J were added afterwards to test whether thinning dust explains the rise.
  K 9.64 (18 exposures, controls {10.03: -0.04, 12.19: -0.18}), H 11.99 (9 exposures, control {11.33: 0.22}), J 15.24 (25 exposures, scatter 0.53, no control star: weak). The controls are listed as {2MASS magnitude: change}.
- Dust test (`dust_test.py`): since 2006 the star rose by 4.49, 3.53 and 2.49 mag in J, H and K. Dust alone would give 6.23 in J and 3.86 in H (Indebetouw+ 2005) or 7.52 in J and 4.31 in H (Nishiyama+ 2006) for that rise in K. So thinning dust alone does not fit, but scattered light could weaken the test. The page says that the cause is not known.
- The source at 315.94865 +45.19844, one of the three "appeared" sources kept by the reviewer, is not new: ZTF shows it steady from 2018 to 2025 and WISE had it in 2010. Why both UKIDSS K images lack it is not known. It is taken out of the description of new sources.

A13. After the full prior-claim check (31 December 2026), before the page was written.
- Credits. The lists of known variables used so far lacked the published WISE variability tables. `prior_lists.py` now matches the stars by position with VarWISE (Paz+ 2026) and Petrosky+ 2021 (both WISE), Chen+ 2020 (ZTF), VSX, Gaia DR3 variables, ATLAS and KELT besides the earlier lists.
  Of the 37 likely young stars kept by the review, 6 were in the earlier lists; of the other 31, 21 are in at least one of these tables and 10 in none. The page calls only these 10 "not found in the lists checked". The numbers "32" in A11 and "31" elsewhere meant the earlier lists only.
- 2MASS J20570733+4337043 is a published WISE variable (VarWISE J205707.32+433704.4, W1 amplitude 0.55). No earlier report of its brightening in K was found. It is in Rebull+ 2011 and not in the table of Guieu+ 2009.
- Its label. It does NOT meet the words "long eruption candidate". A2 asks that every WISE visit from some date to the last is brighter by 0.7 mag than the median of all earlier visits; the best start, 2016.9, gives 0.44 mag in W1 (`wise_rule.py`), because the rise was gradual:
  against 2010 alone every visit since 2016.9 is brighter by at least 0.97 mag. The rule stays as it is and the words are not used for this star. By the pre-registered order of claims the counted sample would then lead the page; the owner asked for this star to lead (before this check of the label). Both facts are said on the page.
- Is it the same star, and is the SPHEREx light its own (`lead_neighbours.py`)? In all three Roman filters a source lies within 0.17 arcsec of the UKIDSS star; UKIDSS has 1 other source within 9 arcsec, of K 16.33.
- Correction to A12: the SPHEREx magnitudes use SPHEREx's own flux scale and the 2MASS zero points; the neighbours are fitted with the star but do not set the scale. The check is the steady neighbour of K 10.03, measured at 9.98 (scatter 0.06, 23 exposures).
- The source at 312.70728 +44.39449 is a known embedded source (Pelican IRS 17 of Bally+ 2014), so it is not a new star. For the one at 312.56598 +44.92769 nothing was found.
- Magnitudes on the page. For some stars in nebula light the catalogue values exaggerate the change (`image_vs_cat.py`), so the page quotes the change measured on the images. There 30 of the 37 likely young stars reach 1 mag; the smallest is 0.87.
- Fault repaired: the star table had positions rounded to 0.001 degrees (`page_table.py`). It was used for no result before this amendment.

A14. After the first red team (verdict REJECT, 31 December 2026), before the SPHEREx spectrum of any star was extracted. Seen so far of SPHEREx: the J, H and K windows of A12 for the star of the page.
- Not logged until now: the page quotes K 9.54 for 2025-2026 and A12 quotes 9.64. Both come from the same 18 exposures. 9.64 is the plain median over 2.02 to 2.31 micron; the star's brightness changes with wavelength inside that range,
  so `lead_star.py` fits a straight line and takes the value at 2.16 micron, the wavelength of the 2MASS K band. The change was made before the page was written, after 9.64 was known.
- The red team points out that the SPHEREx images are themselves a spectrum (0.75 to 5 micron, resolution 40 to 130) and that arXiv 2602.07129 recognises FU Ori outbursts in such spectra by water-vapour absorption. The spectrum is now extracted (`spherex_spec.py`, detectors 2 to 6).
  The rule for reading it, fixed here (`water.py`): depth of the bands at 1.36-1.46 and 1.80-1.98 micron below a straight line in ln(flux) against wavelength^-1.6 between neighbouring windows; pure reddening is a straight line there. "Present" = at least 10 per cent and at least 5 times its error.
  Positive control: HBC 722 (2MASS J20581702+4353433), an FU Ori outburst in the same cluster, detectors 2 and 3, same code. Negative control: a steady neighbour of the star, fitted in the same images.
- What will be said. If HBC 722 does not show both bands, or the steady neighbour shows both: the spectrum decides nothing, and the page says so. If the control works and the star shows both: "its SPHEREx spectrum shows water-vapour absorption, as FU Ori outbursts do; cool giants show it too".
  If it shows neither: "no strong water-vapour absorption, unlike HBC 722". Otherwise: "undecided". The words "FU Ori star", "EX Lup star" and "confirmed" stay unused in every case.
- Ice at 3.05 and 4.25 micron is measured by the same rule and reported as a sign of dense cold dust in front of the star; it decides nothing about an eruption.
- The dust test is repeated with one convention: brightness in 2025-2026 read from the spectrum at the wavelengths of the UKIDSS J, H, K and WISE W1, W2 bands. This also checks W1 and W2 near saturation. The statement on the page follows the numbers, whichever way they fall.

A15. Results of A14 and corrections after the first red team, 31 December 2026, before the final review.
- Order of reading. A14 meant the star and its control to be read together. A wait command stopped too early, at a failed request in the log, so `water.py` and `dust_spec.py` ran when the spectrum of HBC 722 still lacked detector 2. The star's result was therefore seen before the control was complete. Rule, scripts and wording were fixed before and are unchanged.
- Water vapour in the star: 1.36-1.46 micron 0.208 +- 0.042 (4.9 sigma), not "present" because 5 sigma were asked for; 1.80-1.98 micron 0.147 +- 0.014 (10.4 sigma), "present". Its steady neighbour: 0.081 +- 0.025 (3.3 sigma) and -0.061 +- 0.016 (-3.8 sigma), neither present.
  HBC 722, the positive control, is too bright: 0 of 108 measurements in detector 3 (1.63 to 2.42 micron) are usable, so its 1.9 micron band cannot be measured (detector 2: 0 of 74 usable; 1.4 micron band: too few usable values).
  By A14 the spectrum decides nothing. Taken alone the star would be "undecided". No other control star was tried after this was known.
- Ice in the star: 3.05 micron too few usable values; 4.25 micron 0.641 +- 0.111 (5.8 sigma). Said on the page only as a sign of cold dust in front of the star.
- Dust test (`dust_spec.py`, committed as a85c68160 before the spectrum was read). Brightness now: J 15.07, H 11.62, K 9.37 (at 2.201 micron), W2 6.68. Rise: J 4.66, H 3.90, K 2.76 since 2006; W2 0.28 since 2010 (WISE itself, 2018 to 2024: 0.36). In W1 the star is too bright for SPHEREx; WISE gives a rise of 1.31.
  Dust alone would give J 6.91, H 4.28, W1 1.41, W2 1.08 (Indebetouw+ 2005) or J 8.34, H 4.78, W1 1.26, W2 0.98 (Nishiyama+ 2009, 3.6 and 4.5 micron standing for W1 and W2). W1 agrees, H falls a little short, J and W2 fall far short.
  The steady neighbour read in the same way is off by -0.00 (J), -0.09 (H), -0.04 (K), -0.06 (W1) and +0.17 (W2).
  This replaces the dust numbers of A12 (`dust_test.py`), which were plain medians over wide windows; the statement that dust misses the rise in H by "0.3 mag at least" is withdrawn.
- Corrections on the page: the sentence "we know of no spectrum" is gone; SPHEREx is no longer said to show no cycle in K, because its few visits cannot test one; the fainter K comparison star (K 12.19) and the difference between the fit and the plain sum of the light beyond 2.14 micron are given; in F213 the star is found at its place in one exposure of three.

A16. Corrections after the first round of the final review (verdict REJECT), 31 December 2026.
- A15 calls HBC 722 "too bright". More exactly: the images do hold values, but SPHEREx flags all 182 measurements (172 OVERFLOW, 10 only SUR_ERROR), and `spherex_spec.py` leaves such values out. That choice was in the code before any spectrum was read; we had not foreseen that it removes the whole control.
  In the star of the page the values flagged OVERFLOW agree with the others: +0.045 mag at 2.15-2.3 micron, -0.058 mag at 3.8-4.2 micron.
- Seen afterwards. With the values flagged OVERFLOW kept (`spherex_spec.py`, option keep-overflow, all else the same; 30000 resamples): HBC 722 0.262 +- 0.029 (9.1 sigma) at 1.4 micron and 0.282 +- 0.036 (7.8 sigma) at 1.9 micron, both "present"; the star 0.208 +- 0.039 (5.3 sigma) and 0.155 +- 0.014 (11.0 sigma), both "present"; its steady neighbour 0.081 +- 0.024 (3.4 sigma) and -0.061 +- 0.016 (-3.9 sigma), neither.
  With that choice made beforehand, A14 would have led to "its SPHEREx spectrum shows water-vapour absorption, as FU Ori outbursts do; cool giants show it too". It was made after the result of the star was known, so the outcome of the plan stays ("the spectrum decides nothing"), the claim does not change, and the page reports the rest as seen afterwards.
- The error of the band at 1.4 micron. `water.py` as fixed draws 500 resamples and gives 0.208 +- 0.042 (4.9 sigma); 30000 give 0.208 +- 0.039 (5.3 sigma). The words 'not "present"' in A15 were therefore an accident of the random draws. The band lies at the limit of the rule, and the page gives both numbers.
- Left out of A15: the steady neighbour of the star also shows dips at the ices, 0.271 +- 0.017 (16.3 sigma) at 3.05 micron and 0.238 +- 0.062 (3.9 sigma) at 4.25 micron. The page now says so beside the ice of the star.
- W1 from SPHEREx with the overflow values kept: 8.01, against 8.03 from WISE (2018 to 2024). The page uses the WISE value.
- One of the ten stars in no variability list, J205658.47+434311.1, lies 4.9 arcsec from VarWISE J205658.78+434307.6, too close for WISE to separate them (`near_wise.py`). It stays among the ten, with that note.
