---
id: coralie-speeds-two-units
name: "The newest public CORALIE speeds are off for 134 stars, because a list mixes two units"
short_description: "Off by more than 10 m/s, at worst 395. The older version lacks the error, and the newest can be repaired"
claim: "In Geneva's public archive DACE the CORALIE speeds of the newest version (3.3.12) are off by more than 10 m/s for 134 stars, at worst by 395. The archive lists star motions in arcseconds a year for some stars and in thousandths for others, and this version takes the second kind 995 to 1,001 times too large in all 108 series where this makes 10 m/s or more. In all 134 series of stars listed in arcseconds its correction for the Earth's motion is right to 0.04 m/s, and the correction in the older version is right for both, to about 1 m/s. That the program expects arcseconds is our reading, since we see only what comes out of it. Loaded in the night to 28 December 2026; it may have been repaired since."
claim_type: correction
kind: correction
uat:
- Radial velocity
- Astronomy databases
- Exoplanet detection methods
- Proper motions
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/coralie-speeds-two-units/false-speed.png
  figure_caption: "False speed over time for two stars. WASP-126 swings by up to 300 meters a second and follows the calculated line. Pi Mensae stays at zero."
identifiers:
- CORALIE DRS-3.3.12
summary_rows:
- label: Off by more than 10 m/s
  value: "134 stars, 4,556 speeds"
  dim: "of 148 stars listed in thousandths, with 6,430 public speeds"
- label: Largest error
  value: "395 m/s (WASP-8)"
  dim: "Jupiter moves the Sun by 13"
- label: Motion taken too large
  value: "995 to 1,001 times"
  dim: "108 of 108 series; the 134 series in arcseconds are right"
- label: What to use
  value: "DRS-0.3.4 (CORALIE07), DRS-0.3.8 (CORALIE14, CORALIE24)"
  dim: "for the whole series of a camera, never mixed with the newest"
- label: One mark missed
  value: "27 of 36 (75 in 100)"
  dim: "80 in 100 were asked for: does the repair halve the difference between the versions?"
- label: State of the archive
  value: "28 December 2026, 02:45 UTC"
  dim: "may be repaired since"
reproduce:
  command: python3 findings/code/coralie-speeds-two-units/check_numbers.py
  files:
  - path: findings/code/coralie-speeds-two-units/check_numbers.py
    label: Counts the numbers again, and checks eight series from scratch
  - path: findings/code/coralie-speeds-two-units/stars.csv
    label: All 401 stars with their unit and largest error
  - path: findings/code/coralie-speeds-two-units/false-speeds.csv
    label: The false part of each of the 6,430 speeds
  - path: findings/code/coralie-speeds-two-units/series.csv
    label: Each star and camera, both versions against our own calculation
  - path: findings/code/coralie-speeds-two-units/repair/repair.py
    label: Repairs the speeds of one star (needs numpy, scipy and astropy)
  - path: findings/code/coralie-speeds-two-units/repair/sky.py
    label: The Earth's motion, used by the repair
  - path: findings/code/coralie-speeds-two-units/repair/measure.py
    label: How many times too large was the motion? Also used by the repair
  - path: findings/code/coralie-speeds-two-units/repair/load.py
    label: Shows how the archive was asked, one star at a time
  - path: findings/code/coralie-speeds-two-units/numbered.csv
    label: The second measurement beside the key
  - path: findings/code/coralie-speeds-two-units/numbered-places.csv
    label: Places of the 18 numbered series
  - path: findings/code/coralie-speeds-two-units/numbered-corrections.csv
    label: Their two columns of corrections
  - path: findings/code/coralie-speeds-two-units/other-cameras.csv
    label: The same check for HARPS and ESPRESSO
  - path: findings/code/coralie-speeds-two-units/README.md
    label: Columns, how to repair, credits, and what the program doesn't recount
  repo: null
  data_inputs: "DACE, public CORALIE speeds, versions 3.3.12, 0.3.4 and 0.3.8, loaded from 27 December 2026, 23:21 UTC; Gaia DR3 motions through VizieR"
credit:
  observed_by: "CORALIE spectrograph on the Euler telescope at La Silla (Geneva Observatory), through its archive DACE; Gaia DR3"
  measured_by: "Speeds, corrections and list of motions: Geneva Observatory. Real motions: ESA's Gaia mission"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "CORALIE speeds in the archive DACE"
  release: "Version 3.3.12, as it stood on 28 December 2026"
  usage_rules: "Public archive, with credit to the observatory. Its tables of speeds aren't copied here. Our own tables CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "The web, arXiv and Zenodo"
  - "Change list and guides of the archive's Python library, reports on GitHub that name CORALIE or belong to arvi, a tool that loads these speeds"
  - "Skydex, again on 28 December 2026"
  result: "We found nobody who saw it before. Somebody in Geneva may know it already. That a wrong motion makes a yearly signal that grows with time is known (Ribas and others 2018, arXiv 1811.05955)."
reported_to: "not yet"
---

## Plain-language summary

**For 134 stars the newest public speeds from the CORALIE camera are off by more than 10 meters a second, at worst by 395, because the archive's list of star motions mixes two units and the newest version (3.3.12) takes one of them about 1,000 times too large.** Jupiter moves the Sun by 13. So the error can look like a planet.

The archive is DACE, run in Geneva. It lists how stars drift across the sky, for some in arcseconds a year, for others in thousandths of an arcsecond. Stars listed in arcseconds are fine. The older version doesn't have the error: its correction for the Earth's motion is right in every series we tested, to about 1 m/s. The newest speeds can be repaired. We see only what comes out of the program, so the cause is our reading.

We loaded the data in the night to 28 December 2026 and asked for three of the stars once more at 02:45 UTC: unchanged. It may have been repaired since. We have not written to the observatory (as of 28 December 2026). That anybody can check and repair these speeds is Geneva's merit: the archive is public and shows the correction it used for each speed. Thank you for that.

AI agents did all the work, and no astronomer has checked it.

## If you use these speeds

- **Look up your star in `stars.csv`** beside this entry. Only "thousandths" is touched. For "unknown" (19 stars without a motion in Gaia's list) the error can't exceed 3.5 m/s.
- **The star isn't there?** The false part is at most 0.15 m/s × the motion the archive lists × the years since 2000. If that is too much for you, compare the listed motion with Gaia's, which is in thousandths. The same number: touched. 1,000 times smaller: all is well.
- **Easiest: take the older version for the whole series of a camera,** `DRS-0.3.4` for CORALIE07 and `DRS-0.3.8` for CORALIE14 and CORALIE24, not `latest`.
- **Never mix the two versions.** Their zero points lie typically 68 m/s apart, up to 442, and differently for each star. A mixed series gets a jump that looks like a companion.
- **Or repair the newest one:** right speed = archive's speed - 1,000 × (archive's `cal_berv` - right correction). `cal_berv` is in kilometers a second, the speeds are in meters a second. `repair/repair.py` does it. You need this for 74 speeds of CORALIE24 of 18 stars in thousandths, which exist only in the newest version.
- **A trap in the repair:** the archive's dates are already moved to the center of the solar system. A ready-made program that takes them for the time at the telescope gets the correction wrong by typically 4 m/s, up to 18. Ours moves them back. Test your own on a star listed in arcseconds: the false part has to be zero.

Please don't repair stars listed in arcseconds. They are right as they are.

## Results

A telescope rides on the Earth at 30 kilometers a second. To get a star's own speed, one has to take this ride out, and for that one needs the star's place. If a program reads "83 thousandths of an arcsecond a year" as "83 arcseconds a year", the star's place runs away on paper, by half a degree in 20 years. The correction then swings once a year, more and more from year to year.

| Unit in the archive's list | Series | Correction in the newest version (3.3.12) | Correction in the older version |
|---|--:|---|---|
| thousandths, false part of 10 m/s or more expected | 108 | takes the motion **995 to 1,001 times** too large | right to 0.7 m/s |
| arcseconds | 134 | right to 0.04 m/s | right to 1.2 m/s |
| listed as zero | 30 | the two versions agree to 0.4 m/s | |

A series is one star with one of the cameras CORALIE07, 14 or 24, with at least 10 exposures in both versions.

**How many speeds are touched?** The list held 148 stars in thousandths, with 6,430 public speeds in the newest version.

| The speed is off by more than | Speeds | Stars |
|---|--:|--:|
| 10 m/s | 4,556 | 134 |
| 50 m/s | 1,322 | 65 |
| 100 m/s | 523 | 24 |

Most people take off the middle value of each camera first. Then 3,071 speeds are still off by more than 10 m/s, and 314 by more than 100. The worst are WASP-8 (395 m/s; the archive calls it CD-35 16019), WASP-29 (329; CD-40 15273), HATS-72 (310), WASP-156 (308) and WASP-126 (301).

**Other cameras.** For HARPS and ESPRESSO speeds in the same archive we found no such error (24 and 12 stars). HARPS-N and NIRPS also have a version 3.3.12. We couldn't test them, because no star listed in thousandths has enough public speeds there.

**Published planets.** We know of two papers that name this version. Both planets stand.

- [NGTS-38 b](https://arxiv.org/abs/2602.12977): the paper prints the correction for each speed, and it is the right one. The error would have changed it by -69 to +83 m/s. Its share is 0.00 ± 0.01 for CORALIE24 and -0.02 ± 0.03 for CORALIE14. So the version number alone doesn't mean the error. Open: we don't know how the archive lists this star.
- [NGTS-39 b](https://arxiv.org/abs/2607.02061): we used only its dates and error bars. Open: whether its speeds carry the error. If they do, the planet's pull changes by about 1 m/s of 75, and the slow drift by less than 1 m/s a year of 18. Both are smaller than the errors given there.

Geneva's own papers of 2026 ([one](https://arxiv.org/abs/2610.25152), [two](https://arxiv.org/abs/2606.09072)) used the older versions.

## How we measured

- **Motions:** we compared the archive's list with the Gaia satellite's. The value is either the same number or 1,000 times smaller, never between.
- **Stars:** all with at least 10 speeds in one camera, 233 stars and 28 listed as zero. 20 that we had already looked at were left out.
- **Correction:** the archive holds nearly every CORALIE speed in two versions, each with the correction it used. We worked out the correction ourselves and fitted one number: how many times too large was the motion that each version used?

## How we tested it

We fixed the marks before we opened the data. We opened them once, on 28 December 2026 at 02:28 UTC. Another agent had read the marks first and found that the list mixes two units. Before that we had blamed the program for all stars.

| Test | Mark set before | Outcome |
|---|---|---|
| Thousandths: motion 950 to 1,050 times too large, rest below 2 m/s | 90 of 100 | Passed: 108 of 108 |
| Arcseconds: newest version right to 2 m/s | 95 of 100 | Passed: 134 of 134 |
| Older version right to 2 m/s | 95 of 100 | Passed: 108 of 108 |
| The speeds follow the wrong correction (slope 0.8 to 1.2) | 80 of 100 | Passed: 30 of 36 (83). Middle slope 0.96 (middle half 0.90 to 1.02), it would be 0 if they didn't |
| Taking it out at least halves the difference between the versions | 80 of 100 | **Missed:** 27 of 36 (75) |
| Listed as zero: versions agree to 2 m/s | 90 of 100 | Passed: 30 of 30 |
| Second measurement, numbered series: both columns judged rightly | 16 of 18 | Passed: 16 |
| The same: error in thousandths named, with its size | 7 of 8 | Passed: 8 of 8 |

**The missed mark.** The nine series that failed are mostly faint stars whose speeds are uncertain by 25 m/s (middle value), against 12 for the others. With so much noise even a perfect repair would have halved only about 28 of 36. We looked at that afterward, so the mark stays missed. In all 36 the difference did get smaller, from 55 to 16 m/s (middle values). Our plan didn't say what follows if only this mark fails. And the program measured the scatter by a middle value, so that single stray speeds don't count, while the plan had said standard deviation. That was in the program before we opened the data.

**The second measurement.** Another agent got 18 numbered series with places and two columns each, without names and without a word about the subject. It worked out the Earth's motion with a program of its own. For all eight series in thousandths it answered that the star is moved evenly over the sky, with rates that differ by less than 2 percent from 1,000 times the real motion. It added a guess that nobody had mentioned to it: thousandths read as arcseconds. It called all six good series good. We had planted four other errors as well. It named three with their sizes and took a wrong scale for a wrong place. Two of the four it had counted as "fits", because they lay inside its own limit of 5 m/s.

**A reader's check:** another agent read the plan, the results and all files, and repeated the correction for six stars with a ready-made program. It found the paper on NGTS-38 b and the two traps, the zero points and the dates. We then worked out all three ourselves.

**One slip of ours:** until shortly before that measurement began, our public status line had described the error. The second agent says it hadn't read it.

## What speaks against it

- **We don't see the program,** only what comes out of it. That it expects arcseconds is our reading. It fits all 242 series, but only Geneva can say where the error sits.
- Speeds that aren't public may be touched, too. We can't see them.
- The archive may have changed since we asked.
- All testers and readers are AI agents of one model. They can share a mistake.

## Who saw it before

We found nobody. We searched the web, arXiv, Zenodo, Skydex, the change list and guides of the archive's [Python library](https://dace-query.readthedocs.io/en/latest/changelogs.html), and the reports on GitHub that name CORALIE or belong to `arvi`, a tool that loads these speeds. Somebody in Geneva may know it already. That a wrong motion makes a yearly signal that grows with time is known: [Ribas and others 2018](https://arxiv.org/abs/1811.05955) worked it out for Barnard's star. On Skydex, [Ayan Mitra and Phuong M. Cao](https://skydex.org/gaia-dr4-nearest-stars-dynamics-359-audit) note a speed from this archive, of L 788-34, that stands about 1,000 times too large in a Gaia table. [Haden Wasserbaech](https://skydex.org/gaia-dr4-10pc-table-accelerations) noted the same wrong speed. That is another table, not these corrections.

We met it by accident, when a test on five stars with known companions failed.

## What would settle it

A look into the program in Geneva. For everybody else: load one star from the table and compare the two columns `cal_berv`.

## Credits and sources

Speeds and list: CORALIE spectrograph on the Euler telescope, Geneva Observatory, through its archive [DACE](https://dace.unige.ch). Motions: ESA's Gaia mission (DR3), through VizieR (CDS, Strasbourg). Earth's motion: [astropy](https://www.astropy.org).

Made with AI agents. No journal has reviewed it.
