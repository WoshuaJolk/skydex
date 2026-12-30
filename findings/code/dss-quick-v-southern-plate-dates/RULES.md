# 1. Is it the right day? Rules written before the main run of asteroid_test.py (28 December 2026)

**Question.** Are the dates and times right for the Palomar Quick V photos (Pal-QV, 613) and the UK Schmidt photos
(2,999) in STScI's SurveyPlateList.txt? No Skydex entry covers either block of that list.

**Seen before these rules were written.** The comparison of the UK Schmidt rows with the telescope's own log; the order of the
Quick V plate numbers; and two pilots, 26 Quick V and 44 southern photos (every 8th photo with an asteroid).
Pilot photos are left out of the main counts. In the pilots the listed time was the middle of the exposure.

**Independent witness.** Guide Star Catalog 1.2: objects measured on each photo. An asteroid is in it once, at the place where it
stood that night. Asteroid places: own integration from JPL orbits, checked against JPL Horizons (0.18" at worst).

**Test 1 (day).** For each photo and each day k = -3..+3 from the listed one, take all asteroids of V < 15.0 inside the
central 6.3 x 6.3 degrees at the listed clock time. A *hit* is an object of the same photo at most 1.5" across the track and,
along it, at most max(3", motion in half the exposure + 5 min); its catalogue brightness must lie between V-2.6 and V+1.8.
Exposure: 20 min for Quick V, the log's value for the south (60 min if missing).
- PASS: at least one hit on day 0, and more hits on day 0 than on any other day.
- SUSPECT: no hit on day 0 although an asteroid of V < 14.0 (Quick V) or V < 13.5 (south) should be inside the central 6.0 degrees.
- UNTESTED: everything else.
**Prediction:** at least 95 in 100 of the testable photos (PASS + SUSPECT) pass. If fewer do, the block is not clean.

**Control.** The same day-0 test with every predicted place moved by 0.15 degrees north, south, east and west.
The share of false hits must stay under 2 in 100, otherwise the test is not usable.

**Test 2 (known errors).** On the southern photos where list and log disagree by a day or more, the asteroid must stand at the
log's date and not at the list's. Search without telling the program the log's date: every day within 400 days (10 years for the three rows
whose own epoch column contradicts the date), clock free by 3 h, at least two asteroids agreeing on one clock time within 4 min.

**Test 3 (Quick V, corrections predicted from plate order and hour angle).** Written down before looking at any asteroid:
ST187 -> 1982-07-25T06:30 | ST195 -> 1982-07-25T10:26 | ST267 -> 1982-10-18T04:56 | ST357 -> 1982-12-17T09:22 |
ST534 -> 1983-06-14T09:03 | ST781 -> 1983-11-07T11:28 or 11:30 | ST789 -> 1984-01-08T11:28 or 11:30 | ST147 -> 1982-06-24T05:03 |
ST276 -> 1982-10-18T09:09 | ST584 -> date right, plate number wrong | placeholders ST48, ST109, ST144 -> 1982-02-26, 1982-05-21, 1982-06-23.
A correction counts as confirmed only if an asteroid hits at the new time and none at the listed one.

**What will be reported whatever comes out:** the number of photos that pass, fail and can't be tested, and every changed rule.

---

# 2. Added after that test: outcome, and what changed

- **Outcome of Test 1.** 481 photos without the pilots: 351 pass, 11 fail, 79 can't be tested, 40 aren't in the catalogue. So 97 in 100 of the testable ones pass. 660 asteroids stood in place on the listed day and one on the six days around it; the control gave 5 false hits at 3,720 displaced places. Of the 11 that fail, seven are corrected here, two are cleared by a fainter asteroid, and two (J3861 and V12057) by the images.
- **Fainter asteroids.** For the photos that failed Test 1 and for the corrected ones, all orbits with H < 14.2 were used, to V = 15.6. The counts of Test 1 keep the first set (H < 12.7, V < 15.0).
- **Test 2.** The blind search over 400 days found nothing usable: most of these photos hold one or two asteroids, and on long exposures the catalogue breaks the trails into pieces. We compared the two dates instead. Five of the 14 photos have an asteroid at the log's date and none at the list's; none shows the opposite; the others have no asteroid to judge by.
- **Test 3.** In the catalogue, asteroids confirm ST147, ST276, ST357 and ST789 and the listed date of ST584. The images (part 5) confirm ST144, ST187, ST195, ST267 and ST781 as predicted, too; for ST534 the Wide-Field Plate Database has the predicted date. ST48 and ST109 stay without a witness.
- **Found later.** ST31, ST154, ST298, ST535 and ST924 came from the spacing of the photos and their hour angle. ST172 to ST174, ST176, ST182, ST183, ST594, ST833 and ST854 came out of part 5: asteroids were missing at the listed time.
- **The current list.** The first comparison used the 2008 text file. The final one uses MAST's current list, which showed 14 rows changed since.
- **The pilots.** Two of the 44 southern pilot photos (J8152 and J8196) lack the bright asteroid that should be there; a fainter one stands in the right place on both.

---

# 3. Four minutes: rules written before the main run of trail_test.py (28 December 2026)

**Question.** On 1,178 photographs of five later UK Schmidt surveys (SERC-I, SERC-ER, AAO-SES, AAO-GR, SERC-SR) the listed time is 3 to 4 minutes
after the one that follows from the telescope's log. It happens exactly when Greenwich star time passes 0 h between midnight UT and the middle
of the exposure, and never on the other 797. Is the listed time wrong, or the log?

**Seen before.** The comparison with the log and with the list's own hour angle; a pilot of 6 photographs with the slip and 5 without. Pilot photographs aren't used again.

**Sample.** SERC-ER, AAO-SES and SERC-I photographs north of -45 degrees with an exposure of 50 to 100 minutes and an asteroid of V 11.5 to 15.0 less than
2.2 degrees from the centre in both directions that moves at least 20 arcsec per hour; the brightest such asteroid of each photograph. Order: sha256 of the plate ID.
The next 60 with the slip, and up to 60 without. A photograph counts only if the archive's server sends the image of that photograph.

**Measure.** A straight trail of the predicted direction and length is moved over the image; the best place gives the time of the middle of the exposure. No photograph is left out afterwards.

**Prediction if the log is right.** With the slip: middle of the trail 3.3 minutes before the listed time (median between -4.0 and -2.6), and at least 90 in 100 trails closer to
the log's time than to the listed one. In both groups: median within 0.7 minutes of the log's time.
**If the list is right:** median within 0.7 minutes of the listed time in both groups.

**Outcome.** With the slip (60 photographs): middle of the trail 3.25 minutes before the listed time, 0.01 before the log's; 55 of 60 nearer to the log's time.
Without (42; no more had a suitable asteroid): 0.80 minutes after the listed time, 0.00 from the log's. The prediction holds. The listed times are cut to whole minutes, hence 3.25 and 0.80 rather than 3.93 and 0.
Of the other five, I7751, I10965 and I16229 lie 2 to 5 minutes after the log's time, and OR14413 and OR17036 at the edge of the search range,
11 minutes away, like three of the 55 (OR15557, I6958 and I16270). On these last five photographs the log doesn't tell the whole story, either. That led to part 4.

---

# 4. When was the shutter open? Not planned, no rules written beforehand (trail_times.py)

The limits below were set while looking at the results. An independent check on 29 December showed that a first version missed short breaks: it would have replaced the right times of OR12144 and I11960 by wrong ones. The fit for breaks, the use of up to 40 asteroids and the third measure of the middle were added after that.

- **Images.** From STScI's server or, where it has no image of a photograph, from the scans made in Edinburgh (SuperCOSMOS Sky Survey); trail_times.csv says which. None of our asteroids crosses the 180 AAO-GR and SERC-SR photographs, so these could not be tested.
- **Search.** Every UK Schmidt photograph with an exposure of 20 minutes or more that has asteroids and an image. The image is straightened along each asteroid's predicted track, from 95 minutes before the log's beginning to 110 after its end. First come the 8 brightest asteroids near the centre, down to V = 19.2 (18.3 in the infrared). Where fewer than 3 of them show a trail, where they don't show the exposure as logged, or where its middle seems more than 3 minutes off, all others down to V = 20.0 (18.6) are used, too, up to 40. The median of the 16 best tracks shows when the shutter was open.
- **As logged:** beginning and end within 10 minutes of the log's. **Moved:** one exposure of the logged length, both ends more than 10 minutes off in the same direction, perhaps after short tries at the logged time. **Other length:** at least 3 asteroids, one end 10 to 25 minutes off. **Unclear:** everything else; on 75 photographs no trail can be seen at all.
- **Interrupted:** at least 2 asteroids, a break of 8 minutes or more in the median, pieces that add up to the logged length, an end that is later by about the length of the breaks. Shorter breaks come out of a fit to all tracks, with the blur of the star images: two pieces that are together as long as the log says, against one exposure of any length. It counts if there are at least 3 asteroids, if the exposure begins within 4 minutes of the log's time, if the break lasts 5 to 45 minutes, and if the same break comes out whichever asteroid is left out. Breaks under 5 minutes, and breaks on photographs with one or two asteroids, can still hide.
- **Minutes off.** Where the exposure looks as logged or a little longer or shorter, its middle is measured in three ways: from its two ends, from each track alone, and with an exposure of the logged length on all tracks together. The trails overrule the log if the middle one of the three values is off by more than 4 minutes and more than 1.5 arcsec along the track, if the three lie within 3 minutes of each other, and if the error is under 2 minutes. That is so on 8 photographs, and on J792 by eye. Smaller differences prove nothing: across the tracks, where time plays no part, the trails lie up to 1.0 arcsec beside the prediction on 99 in 100 photographs with at least 4 asteroids, and 1.3 at worst. On a slow asteroid that is a few minutes. The tables give both numbers.
- **One asteroid** is enough for "moved" only if a photograph of the same night or the next has the same shift. On its own it isn't: stars on the track can imitate a trail.
- **Control.** The same search with all tracks moved 40 arcsec sideways, and the search for breaks with the tracks backwards in time, see trail_control.txt.
- **Corrected time:** the middle of the exposure; if it was interrupted or begun again, the mean over all pieces, each counted by its length. The whole list of openings is in the table.
- **Looked at by eye:** every photograph that isn't "as logged". Stars on the tracks had imitated a shift or a break on OR13027, OR16164, I14187, I16159 and J3387, which went back to unclear, and on I6300, I9460 and OR15010, where the trail is unbroken. On I18716 stars lie on two of the four tracks, and a third shows no trail; the only clear trail fits the log. On I19342, OR14340, OR15295 and J792 the program's reading was wrong or incomplete, and the times are read off by eye.
- **Fading light.** On I15049 and OR12630 the trails fade long before the logged end, probably behind clouds. We keep the log's time there, with a note and a larger uncertainty.
- **One hour.** Five of the photographs that moved are off by 59.8 to 60.4 minutes: J4461, I6958, I12671, I15468 and I16270. One hour of star time is 59.8 minutes, so the hour was probably mistyped in the log.
- **The two mistakes in the log that don't come from trails.** I15061: star time 0309 would mean broad daylight, 2309 fits. OR14347: an exposure of 180 minutes, though the next plate began after 89; three asteroid trails are as long as the usual 60.

---

# 5. To the minute on the short exposures, not planned either (quick_v_images.py)

- The 8 brightest asteroids down to V = 19.2 on each Palomar Quick V photograph (17.5 on the four-minute exposures from the UK Schmidt), looked up on the image with a filter of the shape of the trail. *Found*, or in place: signal above 6 times the sky's grain, at most 8 minutes from the predicted time.
- **Control:** the same filter at six places 25 to 40 arcsec aside, see quick_v_control.txt.
- **Confirmed:** at least two asteroids at the corrected time and at most three in ten of the expected ones at the listed time; or one, if a photograph of the same night or the next has the same confirmed error; or a second record with the corrected time (ST534).
- **One asteroid alone is weak evidence,** in 54 of the 426 photographs that pass with an asteroid in place. The independent check looked at 15 of these and found a star at the place on 5. The entry counts only photographs with at least two.
- Entries more than 3 minutes off by at least two asteroids are in minutes_off.csv.

---

# 6. From star time to UT (star_time.py)

- The log gives the star time at the beginning of each exposure. 2,083 southern times come with seconds, in the list of 2008 always 00. All of them, to the minute, are what you get if you turn star time into UT, add 24 hours where the result is negative, and drop the seconds. A star day has only 23 h 56 min 4 s. The 1,268 that needed this step come out late, the other 815 do not. (For the 14 rows changed by the later update we took the time of 2008.)
- 880 southern times from the earlier surveys come without seconds. They fit another rule: the time since local midnight multiplied by 1.00274 where it should be divided. That makes them up to 3 minutes early in the evening and 2 late in the morning. 860 of them come out within a minute, and so do the 16 times of 1988 if the star time of the next day is taken. Four are left: J8970, J4584 and J8140, 2 minutes off, and J2236, 10.
- These errors are mostly inside our tolerance: 864 of the 880 pass, 381 of them more than a minute off. passed.csv gives the log's time for each.
- 17 rows with another day or hour than the log are left out here.

---

# 7. Three classes

- **The right time** is the log's, unless the trails overrule it (moved, interrupted or minutes off, part 4). The Quick V photographs have no log. There a corrected time comes from the order of the photographs and their hour angle, from the list's epoch column or from another database, and the asteroids test it; only for the six entries that are a few minutes off do the asteroids give the time itself.
- **corrections.csv:** missing, or more than 10 minutes off, rounded to the minute.
- **minutes_off.csv:** more than 3.5 minutes off, or more than 2 if the star time slip made the time late or the update changed it. On Quick V photographs more than 3, by at least two asteroids, or by a single clear trail (ST70 and ST686, provisional). *minutes_off* holds all errors together. J2532, J2693 and OR17339 lie within 0.1 minute of the lower limit, and OR15295 (10.0 minutes, a separate fit gives 11.3) on the upper one.
- **passed.csv:** the rest. *image* and *image_minus_listed_min* say what the asteroids on the image showed; where they are empty, no asteroid could be tested. On 7 photographs two errors nearly cancel out, on 5 others the trails overrule the log but the listed time is still right within 3.5 minutes; the notes say so.
- **uncertainty_min** is 2 minutes for the log's time, more where the trails lie further than that from it; 4 for exposures in several pieces; otherwise twice the error of the best measure, or the time in which the asteroids move as far as the trails lie beside the predicted tracks, whichever is more, at least 2.
- **Confirmed** means that the corrected time comes from the source itself or from a second witness: the telescope's own log, from which the list was computed, asteroids on the image, or another plate database. **Provisional** means one weak witness.

---

# 8. Compared with others, and what counts as new (reported.py)

*new_here* is "yes" where nobody had given the right time for this list, as far as we know. That holds for 52 entries of corrections.csv and 33 of minutes_off.csv. On 14 of these 85 Lyle gives the log's time, which is wrong, too. *reported_before* says who had what. Two entries on the same list came out on 29 December, while this one was being checked:

- **Wayde Lyle (skydex.org/stsci-dss2-ukst-timing-audit)** explains the late southern times in the same way as part 6. His list has 1,263 entries. They are exactly the ones that need the extra day here; he leaves out the 14 changed by the later update, five of which need it, too. verify.py compares the two lists if his is in the folder next to this one.
  - His corrected times are the log's. On 28 of the 1,263 the log is wrong, too. Seven of these he corrects himself, in his table of ten. Of the other 21, 19 of them by the trails, 11 are in corrections.csv, 3 in minutes_off.csv, and on 7 the listed time is right within 3.5 minutes because the two errors nearly cancel out (I11367, I11960, I15741, I17480, J792, OR12144, OR14340).
  - He found ten wrong times in the log with asteroid trails. Ours agree within 2 minutes on eight. I12247 and OR17036 were begun again: his time is the middle of the longest piece, ours the mean of all pieces, 7 and 9 minutes earlier.
  - His 21 differences between list and log are all here, with the same times. He calls ten of them provisional; asteroid trails confirm seven of these ten (not J6501, J6506 and J2236).
  - His other entry of that morning (skydex.org/gavo-usnob-945-misdated-plates) has our time for I15061, for another archive's list. For the 14 photographs changed by the update it has the changed times; on the nine that are more than 10 minutes off, the trails contradict them.
- **Anthony Keen (skydex.org/quick-v-plate-timestamp-corrections)** has ten of the 26 Quick V corrections, nine with the same time to the minute, ST144 three minutes later. He has the same time as ours for ST154, ST195 and ST534 and the same day for ST833, all four as open cases; they don't count as new here. He noticed ST31, ST48, ST109 and ST535 without giving a time, and tried eleven times for ST854, none of which fits. 15 photographs that pass his check of the metadata are changed here: ST31, ST172, ST173, ST174, ST176, ST182, ST183, ST535 and ST594 in corrections.csv, ST70, ST272, ST313, ST538, ST686 and ST878 in minutes_off.csv.

Earlier:

- **Justin Omps (October 2026) and Thomas Coffy (28 December 2026)** showed that the "minutes" of the Palomar photographs are hundredths of an hour, Omps in the image headers of the first survey, Coffy in this list for the second. MAST's current list has them converted. New here is that the conversion spoiled the 14 photographs of the second survey that were taken in Australia.
- **Joshua S. Bloom (2026)** names four of the southern corrections in his Table 3 and counts six differences of one month and three of one day without naming them. We have six and four of these kinds.
- **Owen Colegrove (28 December 2026)** worked out the right middle for photographs in Edinburgh's SuperCOSMOS archive from the same star times. By plate number and within 2 minutes, his siding-spring.csv has our time for 1,052 of the 1,235 late photographs and 21 of the 98 corrections, six of them new for this list, and for four of the 33 (I19086, I19328, I19331, I19348). For I19342 his source has star time 1120 where the log has 1104, which gives the same middle as the trails. He also saw that the log's hour can't be right for I15061.
