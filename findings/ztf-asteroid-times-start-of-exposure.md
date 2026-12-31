---
id: ztf-asteroid-times-start-of-exposure
name: "ZTF's asteroid positions until 2020 are listed with the start of the exposure, not its middle"
short_description: "Until December 2020 the times of ZTF's asteroid positions are usually 15 seconds early. Since 2021 this is gone"
claim: "By our reading, the Minor Planet Center's archive gives asteroid positions of the sky survey ZTF (station I41) the time at which the exposure started until 22 December 2020 (all 48 nights tested, 8,496 of 8,508 positions). Since 1 January 2021 it gives the middle of the exposure (all 43 nights, 9,957 of 9,990). For the usual exposure of 30 seconds that is 15 seconds. On the sky, 5,758 other asteroids show the same jump, 15.4 ± 0.2 seconds. An earlier test on the sky had missed its mark, about one second stays unexplained, and a few asteroids are exceptions. We can't tell whether the survey or the archive's file used the start."
claim_type: correction
kind: correction
uat:
- Asteroids
- Astrometry
- Astronomy databases
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/ztf-asteroid-times-start-of-exposure/start-and-middle.webp
  figure_caption: "How early the listed times are. Above: ZTF's own list of exposures, one dot for each night, for an exposure of 30 seconds. Below: measured with asteroids, one dot for each year. Blue is ZTF, gray are five other telescopes. The errors are at most 0.3 seconds, smaller than the blue dots. The dashed line is New Year 2021. Nights of 2025 fit as well, but lie outside the picture."
identifiers:
- "Observatory code I41 (ZTF, Palomar Mountain)"
- "Minor Planet Center, observations database"
summary_rows:
- label: Until 22 December 2020
  value: "start of the exposure"
  dim: "48 of 48 nights, 8,496 of 8,508 positions within 1 second"
- label: Since 1 January 2021
  value: "middle of the exposure"
  dim: "43 of 43 nights, 9,957 of 9,990 positions within 1 second"
- label: Usual difference
  value: "15 seconds"
  dim: "half of a 30-second exposure. In a 90-second one it is 45 seconds"
- label: Jump on the sky
  value: "15.4 ± 0.2 seconds"
  dim: "5,758 other asteroids. Three more programs give 15.2, 15.0 and 15.0"
- label: Shift of an asteroid
  value: "about 0.13 arcseconds"
  dim: "typical, always forward along its path. ZTF's usual error is about 0.09"
- label: Not explained
  value: "about 1 second"
  dim: "ZTF is about 16 seconds early before the change and 1 second after it. From 2018 to 2020 five other telescopes fit an earlier table to within 0.3 seconds"
reproduce:
  command: python3 findings/code/ztf-asteroid-times-start-of-exposure/check.py
  files:
  - path: findings/code/ztf-asteroid-times-start-of-exposure/check.py
    label: "Repeats the list test on 2,797 positions and adds up the rest (plain Python, no packages)"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/README.md
    label: "Columns, rules, all marks with those that were missed or changed, and how to test more nights"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/nights.csv
    label: "The full count for each of the 94 nights"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/positions.csv
    label: "Up to 30 positions from each night, drawn by lot, with their listed times"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/exposures.csv
    label: "ZTF's exposures around these positions: start, length and place"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/pauses.csv
    label: "Exposures of different length, one after the other. They show that ZTF's list gives the start"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/sky.csv
    label: "Seconds measured on the sky for six telescopes, by four programs"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/sky_by_year.csv
    label: "The same for each year, as in the picture"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/sky_nights.csv
    label: "ZTF's seconds in 494 single nights"
  - path: findings/code/ztf-asteroid-times-start-of-exposure/chart.py
    label: Draws the picture (matplotlib, pillow)
  repo: null
  data_inputs: "Asteroid positions with their times from the Minor Planet Center (get-obs service, 30 and 31 December 2026); ZTF's list of exposures at IRSA (table ztf.ztf_current_meta_sci, 30 December 2026); orbits from Gaia's fourth release."
credit:
  observed_by: "Zwicky Transient Facility (I41). For comparison: ATLAS (T05, T08), Mt. Lemmon Survey (G96), Pan-STARRS (F51, F52)"
  measured_by: "Positions: the surveys, archived by the IAU Minor Planet Center. Orbits: ESA Gaia. Comparison of the times: @emrgnt-cmplxty"
  found_by: "The jump: @emrgnt-cmplxty. Asteroids as clocks for an archive's times: Maxime Alay-Eddine. Clock errors from the shift along the path: Peter Vereš and others. Clock errors of the other telescopes: Wentao Li, Samir Mohammad, Mithil Salunkhe"
data:
  survey: "Minor Planet Center observations; ZTF exposure list (NASA/IPAC Infrared Science Archive); Gaia"
  release: "Positions loaded on 30 and 31 December 2026; exposure list of 30 December 2026; Gaia DR4"
  usage_rules: "Public data. Credit: the IAU Minor Planet Center; ZTF (Caltech and partners, supported by the US National Science Foundation); the NASA/IPAC Infrared Science Archive; ESA/Gaia/DPAC. Our tables, picture and text: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex: the live list and all texts, asked for ZTF, I41, start and middle of the exposure. ZTF is missing among the 153 stations of asteroid-station-time-offsets"
  - "GitHub, three searches. SkyPortal's change 7194 of November 2026 names the trap for new messages to the Minor Planet Center"
  - "ZTF's handbook (version 5.0, 2020); the timing campaigns of Farnocchia and others 2022 and 2023 (of the second only the summary); Vereš and others 2017"
  - "The Minor Planet Center's talk of 6 October 2025 and the Berkeley project of 2023: wrong times of TESS and of the Dark Energy Camera, no word on ZTF"
  - "Fourteen web searches, 31 December 2026"
  result: "We found no note on the jump. That ZTF's files carry the start is well known. The times became right at a turn of the year, so somebody at the survey or at the Minor Planet Center may well know about it."
reported_to: "not yet"
---

## Plain-language summary

**Until 22 December 2020 the world's archive of asteroid positions gives those of the sky survey ZTF the time at which the exposure started. Since 1 January 2021 it gives the middle, as it should.** That is our reading of 91 nights. The usual exposure lasts 30 seconds, so the older times are 15 seconds early. The asteroids on the sky show the same jump. Somebody at the survey or at the archive may well know about it. We can't tell which of the two used the start.

ZTF is a camera in California that photographs the sky every clear night. The archive belongs to the Minor Planet Center, which collects the measured places of all asteroids. Orbits are calculated from them. An asteroid moves while the shutter is open, and its measured place fits the middle of that time.

In 15 seconds a typical asteroid of ZTF moves by 0.13 arcseconds. (One arcsecond is 1/3600 of a degree.) That is about one and a half times ZTF's usual measuring error. The shift always points forward along the path, so more pictures from the same weeks don't shrink it. Over three years about half of it cancels, because asteroids turn round in our sky. We didn't test what it does to an orbit.

## In the list

ZTF publishes when each exposure began and how long it lasted. We looked up which exposure belongs to each position.

| Nights | Listed time | Positions within 1 second of it |
|---|---|---|
| 48, up to 22 December 2020 | start of the exposure | 8,496 of 8,508 |
| 43, from 1 January 2021 | middle of the exposure | 9,957 of 9,990 |

In a 90-second exposure 45 seconds are missing, so it is really the start. What counts is the day of observing: 63 of the older positions were published late, and they carry the start, too. For the days between 22 December and 1 January we have no positions.

**Did ZTF's list change instead?** No. Between two exposures the camera needs about 10 seconds. That fits before and after New Year only if the list always gives the start.

## On the sky

If a listed time is too early, the asteroid stands ahead of its calculated place, the more the faster it moves. We measured this for 5,758 other asteroids with orbits from the Gaia satellite.

| Program | Before | After | Jump |
|---|---|---|---|
| First | 16.3 s early | 0.9 s early | **15.4 ± 0.2 s** |
| By an agent who saw no names or dates | 16.1 | 0.9 | 15.2 ± 0.2 |
| Two that compare only asteroids of the same exposure | 16.1 and 16.1 | 1.0 and 1.0 | 15.0 ± 0.3 and 15.0 ± 0.2 |

Five other telescopes don't jump like this. The largest step is 0.6 seconds, at Mt. Lemmon. Even single nights show the change. The 273 best measured ones before it are 10 to 21 seconds early, the 221 best ones after it lie between -4 and 8.

## What went wrong on the way

- **A first test on the sky missed its mark.** With 1,919 asteroids we asked every half year to fit within one second. Most didn't, and two of seven other telescopes failed, too. Star lists that stand still in 2015 explain part of it.
- **We chose the jump as the main question after reading those numbers.** The second test used new asteroids, with marks written down before. The jump passed.
- **The level passed by a hair.** The mark was 15 seconds before and 0 after, within 2 seconds including the error. We got 1.99 and 1.60. The mark had been 1 second at first, without the error. We widened it to 2 seconds with the error counted, after practice and before the look. By the old mark the value before the change would have missed, and the one after it would just have passed.

## What speaks against it

- **About one second is unexplained.** ZTF is 16 seconds early before the change, not 15, and 1 second after it, not 0. We first blamed our method, because the Pan-STARRS telescopes come out half a second early. But they really are, by the table of Li and others below. From 2018 to 2020 our values for all five telescopes fit that table to within 0.3 seconds, as we saw after the result. So the rest probably belongs to ZTF.
- **It is a sample.** The list test covers 48 of about 740 nights before the change. The sky test covers 599 of them.
- **There are exceptions.** Five fast asteroids found by their trails have the right time to within 2 seconds. So do some positions of 2020 SQ and of Gault from 2020. Asteroid 21088 has eleven with the start after the change.
- **No advice to change orbits.** ZTF's light curves aren't touched. We have written to nobody.

## Who knew what before

- **Maxime Alay-Eddine** used asteroids as clocks for the times in this archive: [908 positions from 1860 to 1992](https://skydex.org/asteroid-positions-wrong-times) fit once their times are changed. Errors below ten minutes can't be seen that way.
- **The trap is known.** ZTF's [handbook](https://irsa.ipac.caltech.edu/data/ZTF/docs/ztf_explanatory_supplement.pdf) says that its files carry the start. In November 2026 the program SkyPortal was [changed](https://github.com/skyportal/skyportal/pull/7194) to send the middle for ZTF, because the start "is 15 seconds early". That is about new messages, not about the older rows.
- **[Li, Mohammad and Salunkhe](https://skydex.org/asteroid-station-time-offsets)** measured clock errors with asteroids that flew past Earth. Their table has 153 stations. ZTF isn't among them. Their page says that the archive has changed some times itself.
- **The method** is that of [Vereš and others 2017](https://arxiv.org/abs/1703.03479). [Farnocchia and others 2022](https://doi.org/10.3847/PSJ/ac7224) call the start instead of the middle a common mistake.

## What would settle it

ZTF or the Minor Planet Center can look up when the time in the messages changed, and where.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
