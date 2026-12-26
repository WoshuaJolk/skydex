# Files

| File | Content |
| --- | --- |
| `check.py` | finds the flash times in both instruments and, without being given them, the lasting image changes; follows the change through the whole visit; prints the segment table, the chance of a flash between two maps and where Webb pointed at each flash; writes `numbers.json` |
| `make_figure.py` | draws the figure |
| `flash_b3.csv`, `flash_c6.csv` | guider frames (0.064 s) around each flash: light above the frames before, middle value and spread of the 64 pixels, number of brighter pixels. UTC of the middle of the frame, counted from DATE-BEG |
| `guide_b3.csv`, `guide_c6.csv` | guide star image as means of 25 frames (1.6 s), 10 minutes before to 10 minutes after. `pYX`: share of the light in row Y, column X, in millionths. Frames more than 10% off in total light are left out |
| `visit_b3.csv`, `visit_c6.csv` | the same in blocks of two minutes over the visit |
| `miri_flash.csv` | raw MIRI data of the integration with the flash minus the one before: step of the background between neighbouring reads, row by row, with the UTC at which the row was read |
| `miri_b3.csv` | MIRI prism spectra of HD 20329: share of the light in 23 columns across the spectrum, in three wavelength groups (a, b, c), in millionths; start and end of each integration in UTC |
| `segments.csv` | change of each of the 18 mirror segments across four dents, with the usual change of that segment between neighbouring maps |
| `bright_flashes.csv` | the 12 brightest flashes in 9,406 hours of guider data and one weaker flash with a jolt: time, strength, the maps around it and the segment that changed most (piston and tilt removed) |
| `map_B3.csv`, `map_C6.csv` | map after minus map before in nm (every second pixel), piston and tilt of each segment removed; `nan` = not used. Row 0 is the bottom (B4), the last row the top (B1) |

Made from these public files (`stpubdata` on Amazon, `jwst/public/`):
- guider: `jw04818003001_gs-fg_2025238024126-seg001` to `seg003_cal.fits`, `jw12656004001_gs-fg_2026215010517-seg002` to `seg005_cal.fits`
- MIRI: `jw04818003001_04103_00001-seg001` and `seg002`, `jw12656004001_03101_00001-seg002` to `seg007` (`_mirimage_rateints.fits`), and the raw ramps (`_uncal.fits`) of `seg001` and `seg004` with the flashes
- maps: `O2025082501`, `O2025082901`, `O2026071501`, `O2026080401` (`-NRCA1_FP6-1.fits`), and all neighbours since July 2022

**Not rebuilt by this package**, because the inputs are too large: the search over all flashes (102 flashes, 637 map pairs), the map changes in `segments.csv` and `bright_flashes.csv`, the control visits, the optical model, the hours spent at each pointing, and the test on the MIRI images of TOI-771.

# Times

| | B3 | C6 |
| --- | --- | --- |
| Guider, middle of the brightest frame | 23:25:12.784 | 22:22:01.389 |
| MIRI, first brighter row | 23:25:12.780 | 22:22:01.391 |

MIRI reads its rows one after another, so the first brighter row gives the time. Row times come from the table INT_TIMES in the MIRI files. Do not count MIRI frames from DATE-BEG: in these two files it lies 0.33 and 0.44 s after the start of the first integration in INT_TIMES, and the frame time in the header is rounded. An earlier draft of ours did that and found a false difference of 0.26 s between the instruments.

Both instruments take their time from the same spacecraft, so their agreement says nothing about the absolute time. Shaw et al. (2025) measured that with NIRCam and an eclipsing double star: 0.12 ± 0.06 s off on average.

**Time of the lasting change.** The search starts from the middle of whatever stretch it is given and moves to the step it finds. With the flash away from the middle, the step falls within 3 s of the flash, at 155 and 139 sigma (B3) and 367 and 336 sigma (C6). The same search without the flash gives 6 to 9 sigma. The referee searched the whole visits (about 3.5 hours each): 1.0 s (B3) and 0.7 s (C6) before the flash, in steps of 1.6 s, 44 and 41 sigma.

# The mirror maps, four measurements

"First" is the analysis that found the events (used in `segments.csv` and the maps). "Blind" is an AI agent given only the two visits. "Referee" is an AI agent asked to refute the result. Each drew its own outlines of the segments.

| rms change, nm | B3 | C6 |
| --- | --- | --- |
| First, piston and tilt removed | 61.2 | 55.3 |
| First, focus removed too | 56.6 | 55.2 |
| Blind, piston and tilt removed | 66.6 | 52.4 |
| Repeat of 26 December, own outlines, piston and tilt removed (used in `bright_flashes.csv`) | 64.2 | 54.0 |
| Referee, focus removed too, narrower outline | 41.8 | 54.0 |
| STScI memo, read by us from the plot in figure 12 | about 69 | after the memo |

The usual change of these two segments between neighbouring maps is 6 nm. The memo has further hits above 20 nm: B2 in January 2025 (about 88 nm; we get 87) and one in August 2023 (about 37 nm; we get 34 on A3). For the count of dents see the memo, not us.

# Did the dents change the star's image, or did tilts?

Zhou et al. (2026) show a flash with a lasting image change in which a wing of the mirror tilted and no segment was dented. So this needs a check. The referee's optical model of the telescope gives the image change that a mirror change would cause; the table lists its correlation with the observed change.

| Mirror change put into the model | B3 | C6 |
| --- | --- | --- |
| All changes in the maps | 0.78 | 0.85 |
| Only the shape of the dented segment | 0.70 | 0.53 |
| Only piston and tilt of all segments | 0.24 | 0.77 |
| The other event's maps | 0.13 | -0.02 |
| 30 ordinary map changes, largest | 0.32 | 0.62 |

- **B3:** the dent explains the change, tilts do not.
- **C6:** tilts of B1 (36 nm) and C6 (29 nm) predict most of the change. The dent's shape alone predicts 0.06%, against 0.30% observed.
- **Which segment?** With the tilts kept and the dent's shape moved to each of the 18 segments in turn (rule fixed before the run), the true segment fits best both times: 0.86 for C6 (next best 0.82, no dent 0.77) and 0.78 for B3 (next best 0.77, no dent 0.24). The fitted size is 1.13 and 0.89 of the mapped one. The margins are small.

Three cautions. The model does not know how the guider is turned; we took the best of 8 orientations, chosen with these same two events. The blind agent's own, simpler model gave 0.85 for C6 but only 0.36 for B3. And the maps cannot say when, between them, a tilt or a dent happened. We therefore do not use the model in the entry as evidence for the link, only as a caution for C6.

# How often would this happen by chance?

- **A flash between two maps.** 102 clear flashes (at least 3,000 counts per second) in 9,406 hours of guider data are one per 92 hours. So a gap between two maps often holds a flash: 62% of gaps of 3.7 days, nearly every gap of 20.7 days. Flashes at least as bright as B3's came 7 times (one per 56 days), at least as bright as C6's 3 times, and a fourth was 6% weaker. A gap of 3.7 days then holds one like B3's in 6% of cases, a gap of 20.7 days one like C6's in 15 to 20%. These counts are small, so the percentages are rough.
- **How much of the gaps we saw.** For the B3 gap guider data exist for 54 of 89 hours, and they hold no second flash. For the C6 gap we could read 111 of 496 hours (the rest is not in the public Amazon copy or was not guided). They hold no second clear flash, only a weak one of 1.8 thousand counts per second on 14 July 2026. The split test described below was run on the 175 exposures in that gap that are long enough (81 hours, rule fixed before the files were fetched): the only lasting change is the one at the C6 flash. In the other 385 hours a second flash is likely.
- **A lasting image change.** On 26 December 2026 we ran a separate split test (one minute of images before against one minute after, at every possible time) over the two visits and over 250 other visits without a listed flash, chosen at random. In 207 of these (706 hours) the star stayed within 0.1 pixel. The test finds both flash visits, within 5 s of the flash. We set its threshold so that both pass (strength at least 4 times the next best time in the visit, still there at the end). One of the 207 passes too: programme 3838, observation 2, at about 20:55 UTC on 23 February 2024; no single segment was dented in the maps around it, so it may be a tilt. Changes in the first or last minutes of a visit do not count in this test.
- **A fuller count of lasting changes.** The split test misses others, because a short disturbance elsewhere in the visit can be as large as the step, and it read only the first eight files of each visit. So we counted again over all files of the same 207 visits (829 hours): 5 minutes before against 5 minutes after, change sharp, flat on both sides, still there at the end. The rule was written before this run, but after we had seen most of these cases. It finds both flash visits and 12 others. By eye, seven of the 12 are clear steps (table) and five are slow drifts or wobbles. The two strongest are mirror tilts already in the literature. With all 12, a match within 3 s of a given flash by chance has odds of about one in 40,000.

| Programme, observation | Time of the change (UTC) | Summed change of the pixels' shares of the light | Strength (at least 5 to count) |
| --- | --- | --- | --- |
| 2372, 1 (K2-18; tilt reported by Hu et al. 2025) | 2024-01-18 10:35 | 10.0% | 2409 |
| 1366, 3 (WASP-39; tilt reported by Alderson et al. 2023) | 2022-07-31 02:52 | 7.4% | 500 |
| *C6 flash visit* | 2026-08-02 22:22 | 1.7% | 427 |
| *B3 flash visit* | 2025-08-25 23:25 | 1.0% | 191 |
| 3838, 2 | 2024-02-23 20:55 | 0.9% | 52 |
| 1981, 51 | 2023-12-11 07:41 | 1.2% | 23 |
| 3860, 1 | 2024-05-02 03:17 | 0.4% | 17 |
| 3171, 14 | 2024-03-03 03:39 | 0.2% | 12 |
| 2420, 1 | 2022-07-11 20:04 | 0.5% | 10 |

# Tests that failed or found nothing

- **All flashes against all dents** (rule fixed before opening the other maps, but after seeing these two): 102 flashes of at least 3,000 counts per second, 637 map pairs, 2 flashes between maps with a dent, 1.0 expected, chance 0.25. Without the two events: none. The first run gave 4 against 4.2 expected; then we found our segment outlines 6 pixels off, corrected them and ran it again. The conclusion is the same.
- **C6 in the MIRI images** (rule fixed in advance): the best step lies 147 s from the flash and is not larger than elsewhere. Afterwards: the star's position jumps by 0.59 thousandths of an arcsecond at the flash, and the blind agent found a small change of the image at the same integration.
- **B3 in the guide star alone**: a first, simple comparison of the image before and after was not decisive (7.5% of random times gave as large a change). The step search in `check.py` is.
- **STScI's flash of 2025-05-14** (programme 5311, observation 3), which STScI ties to mirror damage, was meant to come back in our comparison of maps. It did not (largest change 1.0 times usual). The comparison misses small dents.
- **Our own search for dents** missed A3 in August 2023, because a second spot appeared on C3 in the same maps. The referee found it. STScI marks the C3 spot as a hit on the secondary mirror.
- **B2 and A3** are not timed to the second here. We found no strong flash in the 68 of 97 hours with guiding between the two B2 maps. For A3 we hold guider data for 11 of 48 hours and know of no flash.

# The other bright flashes

`bright_flashes.csv` lists the 12 flashes above 40,000 counts per second in the 9,406 hours and one weaker flash with a jolt (2025-02-16). Nine of the 12, and the one with the jolt, go with no segment that changed by more than 1.3 times the usual amount. This says nothing about dents much smaller than 10 nm.

- **As bright as C6's (853 thousand counts per second in the table, B3: 91), but no dent:** 2023-11-07 23:17:41 (914), 2024-06-23 05:36:00 (865) and 2023-01-21 00:25:06 UTC (807). All of these except B3 may be saturated.
- **A third possible pair:** 2025-02-28 11:45:08 UTC (79). Between the maps of 2025-02-28 02:18 and 2025-03-04 08:07 the edge of segment C3 changed by 19 nm (2.9 times usual; 10 nm with narrower outlines and focus removed), and the change is still there in all ten later maps we compared. The guide star's image also changes within about 15 s of the flash, but that exposure ends 86 s after it, so we cannot say that it lasts. We saw this after the fact and do not claim it.

Two brighter-than-40,000 flashes that STScI names (2022-12-22 and 2023-10-28) came back in extra files we fetched for that purpose; they are not in the 9,406 hours. STScI ties the second one to a small strike.

`check.py` measures the strength against the frames just before the flash and gives 838 and 90; the table uses a slightly different background.

# B2 and the impact of 2 January 2025

The Skydex entry `jwst-l2-micrometeoroid-impacts` asks whether its event of 2025-01-02 could be the B2 strike. In the maps the B2 dent appears between 2025-01-24 05:41 and 2025-01-28 07:08 UTC, so it is a different event.

# Where Webb was pointing

Angle between the telescope's axis and its direction of motion around the Sun, from the pointing and velocity in the headers of the guider files (`check.py` prints it): 12.6° at the B3 flash, 114.5° at the C6 flash. The guide star's position and the Earth's velocity give 12.6° and 114.2°.

STScI's slide of December 2025 says of the B3 hit "Analysis indicates it likely occurred outside MAZ". The MAZ is the zone within 75° of the direction of motion (memo, sections 2 and 5). Our time disagrees. The slide does not say what the analysis rests on; the later memo says of such hits in general that the pointing is typically not known (section 5).

- **B3 gap.** Webb was guiding for 54 of 89 hours, 5.2 of them inside the zone, 4.6 of those in programme 4818, the visit with the flash. If STScI's statement rests on how the time was spent, this may explain it, but we do not know. Weighted with STScI's hit rates by angle (memo, figure 21), the visit with the flash holds one third (bars, read by eye) to two thirds (fitted curve) of the dents expected in the guided hours.
- **C6 gap.** The list of guider files covers 351 of 496 hours, 101 of them inside the zone. With the same weights, the 5 hours of the TOI-771 visit hold only about 0.3% of the expected dents. So the pointing speaks against C6, and only the flash and the image change speak for it.

# Names of the segments

The maps carry no names. We inferred them from published hits on C3 and B4; four dated hits in Ray et al. (2026), on C1, A6, B1 and B5, fall on the segments we name so. The B3 dent lies at the same outer corner as STScI's `250829_B3` (memo, figure 13).

# Sources

- Telfer et al. 2026, OTE Science Performance Memo 8, JWST-STScI-009438
- STScI slides for the JWST Users Committee, December 2025 (T. Brown, slide by R. Telfer): "3rd most significant micrometeoroid strike", labelled Aug. 2025 (B3)
- Filippazzo & Bell 2026, Rocky Worlds DDT data analysis report for TOI-771 b, eclipse 4, 23 November 2026, figure 3: sharp jump of the MIRI background, no cause given. The report of 9 December 2026 (Lothringer et al.) calls it a "flare-like event"
- Zhou et al. 2026, AJ 172, 152, doi:10.3847/1538-3881/ae8bab (appendix A, figures 17 and 18)
- Ray et al. 2026, arXiv:2610.40187
- Shaw et al. 2025, AJ 169, 21, arXiv:2411.02238
- Alderson et al. 2023, Nature 614, 664, arXiv:2211.10488 (mirror tilt during the WASP-39 visit of 30-31 July 2022)
- Hu et al. 2025, arXiv:2507.12622 (mirror tilt near the end of the K2-18 visit of 18 January 2024)
- Brian Jordan, Skydex entry `jwst-l2-micrometeoroid-impacts`
