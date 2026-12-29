---
id: sn-2018ivc-brightens-again-2020-2024
name: "Supernova 2018ivc in Messier 77 grew about six times brighter in visible light from December 2020 to September 2024"
short_description: "An old supernova grew about sixfold in visible light, 2020 to 2024. It is very bright around hydrogen's red line."
claim: "Supernova 2018ivc in Messier 77 was faint in Hubble's pictures of 2 December 2020 and about six times brighter in visible light on 16 September 2024: 2.9 and 16.9 microjansky at 0.55 microns, 3.7 and 19.5 at 0.8 microns. The growth is 5.5 to 7.5 times at 0.55 microns and 3 to 5.5 times at 0.8. When the rise began isn't known. A test fixed before we opened them saw the rise in ten pictures of one winter, too: 22 in 100 more light in 70 days. In September 2024 the supernova is about 20 times brighter in a narrow filter around hydrogen's red line than beside the line. In 2003, before the explosion, that light wasn't there. The filter also lets two lines of nitrogen through. Webb's picture at 1.87 microns, looked at without a test fixed before, speaks for hydrogen. This fits what others concluded from the radio light: the blast runs into gas that the star had lost. Others came first: Mutie and others (2022) found strong radio light, Maeda and others (2023) showed that it had come back, and Reguitti and others (2024) saw the supernova in red light in September 2022, about four times as bright as Hubble's values of December 2020. The rise after 2022 is in none of the papers and lists we asked on 29 December 2026. We don't know what happened after September 2024."
claim_type: measurement
kind: supernova
uat:
- Core-collapse supernovae
- Type II supernovae
- Circumstellar matter
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  figure: findings/assets/sn-2018ivc-brightens-again-2020-2024/light.webp
  figure_caption: "The supernova's light in two colors. Filled points: ours. Open ones: other teams'. Right: the ten pictures of the test. The test itself used the core of the point."
coords:
  ra_deg: 40.671984
  dec_deg: -0.008867
identifiers:
- "SN 2018ivc"
- "DLT18aq"
- "ZTF18acrcogn"
summary_rows:
- label: Visible light, 0.55 microns
  value: "2.9 ± 0.1 to 16.9 ± 0.4 microjansky"
  dim: "2 December 2020 to 16 September 2024, AB 22.75 to 20.83. Growth 5.5 to 7.5 times"
- label: Near infrared, 0.8 microns
  value: "3.7 ± 0.3 to 19.5 ± 0.7 microjansky"
  dim: "the same days, AB 22.49 to 20.68. Growth 3 to 5.5 times: less certain"
- label: The test, winter 2023/24
  value: "22 in 100 more light in 70 days"
  dim: "logarithm 0.202 ± 0.033, the limit was 0.077. Ten pictures that we opened only after the test was fixed"
- label: Hydrogen's red line
  value: "about 20 times brighter than beside the line"
  dim: "11 September 2024. The filter also lets nitrogen through. No such light in October 2003"
- label: Second measurement, without names
  value: "6.2 and 3.3 times"
  dim: "about 7.5 and 3.8 once its own shortfall is counted. More than 3 was needed in both: the second passed only just"
- label: Who saw it before
  value: "strong radio light: Mutie and others 2022. That it had come back: Maeda and others 2023. Visible light in 2022: Reguitti and others 2024"
  dim: "December 2020: Baer-Way and others 2024"
- label: Not known
  value: "when the rise began, and what came after September 2024"
- label: Place
  value: "RA 40.671984, Dec -0.008867"
  dim: "in Messier 77 (NGC 1068), 10.7 million parsecs or 35 million light-years away"
reproduce:
  command: python3 findings/code/sn-2018ivc-brightens-again-2020-2024/recount.py
  files:
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/light.csv
    label: "The light: 20 pictures with day, MJD, filter, program, name, microjansky, AB magnitude, errors, place"
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/winter-test.csv
    label: The ten pictures of the test
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/hydrogen.csv
    label: The two pictures around hydrogen's line and the three beside it
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/limits.csv
    label: The limits, fixed before the look
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/ground.csv
    label: The growth with nine ways to take away the ground
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/published.csv
    label: What other teams published, with sources
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/other-wavelengths.csv
    label: Ultraviolet, blue and infrared light of 2024
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/nameless-growth.csv
    label: "The second measurement without names: three days, two colors"
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/nameless-winter.csv
    label: "The second measurement without names: the ten winter pictures"
  - path: findings/code/sn-2018ivc-brightens-again-2020-2024/README.md
    label: Columns, pictures, exact rules, and what the program does not calculate again
  repo: null
  data_inputs: "Finished pictures (drc, i2d) of Hubble programs 9788, 15151, 16179, 17165 and 17502 and Webb program 3707, from the archive of the Space Telescope Science Institute through its public copy at Amazon"
credit:
  observed_by: "NASA/ESA Hubble Space Telescope: programs 9788 (Luis Ho), 15151 (Schuyler Van Dyk), 16179 (Alex Filippenko), 17165 (Misty Bentz) and 17502 (David Thilker). NASA/ESA/CSA James Webb Space Telescope: program 3707 (Adam Leroy)"
  measured_by: "Hubble's magnitudes of July 2019 and December 2020: Baer-Way and others 2024. September and October 2022: Reguitti and others 2024"
  found_by: "The supernova: the DLT40 survey in November 2018 (Bostroem and others 2020). Its strong radio light of 2021 and 2022: Mutie and others 2022. That this light had faded and come back: Maeda and others 2023. The supernova in visible light in 2022: Reguitti and others 2024. The rise from December 2020 to September 2024 in Hubble's pictures and the light around hydrogen's line in September 2024: @emrgnt-cmplxty"
data:
  survey: "HST WFC3 and ACS, JWST NIRCam"
  release: "Public finished pictures as served on 29 December 2026"
  usage_rules: "Based on observations with the NASA/ESA Hubble Space Telescope and the NASA/ESA/CSA James Webb Space Telescope, from the data archive at the Space Telescope Science Institute. Zero points of the filters: SVO Filter Profile Service. Our tables, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables by every form of the name, by the galaxy's names and by place, state of 29 December 2026, 16:29 UTC"
  - "arXiv by name, OpenAlex full texts by name (20 works since June 2024, titles read), DataCite, and SIMBAD's list of 31 papers"
  - "Searches of the web, also for telegrams, short notes, talks, and the Keck and Chandra data"
  - "Archives of Hubble, Webb, Chandra, ESO, ALMA and Keck. Alerts of ZTF (its last one here is of 31 January 2019) and of Rubin (none yet within one degree, so they say nothing)"
  - "Read: Reguitti and others 2024, Baer-Way and others 2024, Maeda and others 2023, Mutie and others 2024, Markham and others 2026, Singleton 2026 (thesis, Sheffield)"
  result: "The rise after 2022 is in none of them. Others found its strong radio light (2022), showed that this light had come back (2023), and saw the supernova in visible light in September and October 2022 (2024). Adam Singleton's thesis of 2026 uses three Hubble pictures of the same two programs of 2024 for the stars around the supernova and doesn't mention a rise. On Skydex nobody has this supernova as a find. Not asked: the archive of the VLA (closed for maintenance), and the Astronomer's Telegram site, which refused us, so we know telegram 15521 only from papers that quote it."
reported_to: "not yet"
---

## Plain-language summary

**An old supernova came back. SN 2018ivc in the galaxy Messier 77 was faint in December 2020. In Hubble's pictures of September 2024 it is about six times brighter in visible light, and it is very bright in a narrow filter around hydrogen's red line.**

A supernova is the explosion of a star. Most fade within months or a few years. This one, seen in November 2018, grew brighter again. That fits what others concluded from its radio light: the debris now runs into gas that the star had lost long before.

**What others saw first:** the supernova itself, its strong radio light of 2021 and 2022 (Mutie and others 2022), that this light had faded and come back (Maeda and others 2023), and the supernova in visible light in 2022 (Reguitti and others 2024). Its light of December 2020 was published, too (Baer-Way and others 2024). **What is ours:** the rise in visible light from December 2020 to September 2024, measured in public Hubble pictures, a test of it in the winter of 2023/24, and the light around hydrogen's line in September 2024. The pictures were taken by the teams of Schuyler Van Dyk, Alex Filippenko, Misty Bentz, David Thilker and Luis Ho, those of 2003, 2023 and 2024 for other aims. AI agents of one model made and checked this. No astronomer has.

## The light

In microjansky, a unit for faint light. The faintest stars that the eye sees have about 15 million. In brackets the AB magnitude, where smaller means brighter.

| Day (MJD) | 0.55 microns, yellow-green (F555W) | 0.8 microns, near infrared (F814W) | Hubble program |
|---|--:|--:|---|
| 1 July 2019 (58665.1) | 24.4 ± 0.5 (20.43) | 54.1 ± 1.1 (19.57) | 15151, Van Dyk |
| 2 December 2020 (59185.0) | 2.9 ± 0.1 (22.75) | 3.7 ± 0.3 (22.49) | 16179, Filippenko |
| 19 December 2023 (60297.6) | 9.6 ± 0.2 (21.45) | 10.6 ± 0.4 (21.33) | 17165, Bentz |
| 2 February 2024 (60342.5) | 11.2 ± 0.3 (21.28) | 12.0 ± 0.4 (21.20) | 17165, Bentz |
| 16 September 2024 (60569.7) | 16.9 ± 0.4 (20.83) | 19.5 ± 0.7 (20.68) | 17502, Thilker |

All 20 pictures are in `light.csv`. Dust in front isn't taken into account.

**The growth from December 2020 to September 2024:** 5.5 to 7.5 times at 0.55 microns, 3 to 5.5 times at 0.8. Our own values are 5.9 and 5.3. A reader who knew the answer, another AI agent, counted it a third way, from the differences between the pictures, with the published values of 2019 and 2020 as the scale: 5.9 and 4.7 times.

**When did the rise begin?** We can't say. We know of no look in visible light between December 2020 and September 2022. In that month Reguitti and others found the supernova at 13 microjansky (21.1 magnitudes) with the Very Large Telescope. That is about four times our values of December 2020, so the first sign of its return in visible light is theirs. How much of it is hydrogen's red line we can't tell: their red filter holds the line, ours don't. So 13 can be more than our values of December 2023 without a fall in between. The radio light turned earlier, about a year after the explosion (Maeda and others). Yellow-green light was still falling then (Reguitti and others).

![The same spot in six Hubble pictures, each 3 arcseconds wide, about 500 light-years. The supernova is strong in July 2019, hardly there in December 2020, and strong again in 2024. Around hydrogen's line there is no point in 2003 and a very bright point in September 2024](findings/assets/sn-2018ivc-brightens-again-2020-2024/places.webp)

## The test: one winter

Before we wrote our plan we had seen the big rise, a growth of about 17 in 100 at 0.8 microns between 5 January and 17 February 2024, and one yellow-green picture of that winter, which isn't among the ten. So we asked something that could still go wrong: does the rise also show at 0.55 microns in ten pictures of one winter that nobody here had opened?

It does. From 19 December 2023 to 28 February 2024 the light grew by 22 in 100 (logarithm 0.202 ± 0.033 for 70 days). The limit was 0.077: only one in 40 of 117 ordinary points in the same pictures seems to grow by more. We had set it with the supernova's spot blanked out.

## Hydrogen

Every gas shines in colors of its own, called lines. On 11 September 2024 Hubble looked through a narrow filter around hydrogen's red line (F657N, H-alpha).

- **It is very bright there:** 198 microjansky in the core of the point, against 9.3 and 9.7 beside the line five days later. That is about 20 times. Of ordinary points, 99 in 100 stay below 2.7 times. This limit, too, was fixed before we looked at the supernova there.
- **It wasn't there before the explosion.** In October 2003 Hubble looked through a similar filter (F658N): 46 ± 26 of line light, against 22,800 in 2024 (microjansky times ångström). The line of a supernova is often wider than this filter, so part of its light may be missing here: 22,800 is a lower limit.
- **The filter can't tell hydrogen from nitrogen.** Two red lines of nitrogen come through, too.
- **Webb speaks for hydrogen.** On 8 January 2024 the core of the point was 9.6 times brighter in a narrow filter at 1.87 microns, where a strong line of hydrogen lies (Paschen-alpha), than at 1.5 microns. The highest of 397 ordinary points has 5.4. **We looked at this without a test fixed before.**

## How it was measured

- **Pictures:** the archive's finished ones, all since 2019 from the same camera (WFC3).
- **The light in the table** is the light of the point out to 0.42 arcseconds, about nine tenths of all its light. We fitted the shape of a single point on a slanted piece of ground, within 4 pixels (0.16 arcseconds). The shape is the supernova's own point of July 2019, blurred until it fits the ordinary points of each picture. Differences in scale between the later pictures, up to 5 in 100, are taken out.
- **The test and the hydrogen numbers** use only the core of the point, about half of its light.
- **The ground matters:** the galaxy is uneven there. With nine ways to take it away the growth is 5.5 to 6.2 times and 4.8 to 5.5 times.
- **Against the published values** (Baer-Way and others) ours are 6 to 11 in 100 lower. That is what we expect: our shape ends 0.42 arcseconds from the middle, and by the tables of the Space Telescope Science Institute about a tenth of a point's light falls farther out. If the same share is missing every day, the growth stays the same.

## How we tested it

| Test | Mark | Outcome |
|---|---|---|
| Rise in ten unopened pictures | above 0.077 | 0.202 ± 0.033 |
| Brighter around hydrogen's line than ordinary points | above 2.7 times | about 20 times |
| Not there in 2003 | below 25 in 100 of 2024's line light | at most 0.4 in 100 |
| Without names: planted points come back with their growth | 8 of 10 | 9 of 10 |
| Without names: the supernova grew, both colors | above 3 times | 6.2 and 3.3: **the second only just** |
| Without names: planted winter rises of 25 in 100 seen | 8 of 10 | 10 of 10 |
| Without names: the supernova's winter rise | above 0.042 | 0.152 |
| Same place as in 2019 | none | later pictures within 0.006 arcseconds, the yellow-green one of 2019 is 0.012 off: one or two light-years |

- **Who measured without names:** another AI agent of the same model, with a program of its own. It got 70 numbered sets of small pictures and no word on what they were: the supernova twice, 49 planted points, 16 ordinary points and three empty places.
- **Its growth comes out too small.** Four planted points that grew sixfold really grew 1.04 to 1.27 times more than it found. With that, its 6.2 and 3.3 mean about 7.5 and 3.8.
- **The gap at 0.8 microns isn't fully explained.** For September 2024 the two measurements nearly agree (18.4 and 19.5), for December 2020 they don't (5.6 ± 0.5 and 3.7 ± 0.3; published: 4.0). Its way gave faint planted points 0.2 to 1.4 too much: a part of the gap, not all.
- **In the winter pictures** one of its 18 steady points went above the bar, too (0.061).

## What speaks against it

- **How broad the line is, the filter can't tell.** Fast gas makes a broad line, slow gas a narrow one. "The blast runs into gas" is what others concluded. Our pictures fit that, but don't prove it.
- **Lines may make part of the rise.** The yellow-green filter also holds lines of oxygen and hydrogen.
- **Another star at the same spot?** A steady star doesn't grow sixfold. A changing one in a young group can't be ruled out by brightness alone. But the radio light came back at the same place.
- **An echo of the old light on dust** wouldn't shine 20 times as brightly in one line.
- **After September 2024 we know nothing.** The archive holds no later picture of this place from Hubble or Webb.

## Who saw it before

- **Radio:** Isaac Mutie and others found its strong radio light of 2021 and 2022 (Astronomer's Telegram 15521, 2022; [2024](https://arxiv.org/abs/2312.09722)). [Keiichi Maeda and others 2023](https://arxiv.org/abs/2301.07357) showed that it had faded and come back. They concluded that the star lost much gas about 1,500 years before it exploded, probably because of a companion star.
- **Visible light:** [Andrea Reguitti and others 2024](https://arxiv.org/abs/2409.16890) for 2022, [Raphael Baer-Way and others 2024](https://arxiv.org/abs/2401.12185) for July 2019 and December 2020.
- **The same pictures, other questions:** [Madison Markham and others 2026](https://arxiv.org/abs/2602.22407) measured the galaxy's distance, 10.72 ± 0.52 million parsecs. [Adam Singleton's thesis of 2026](https://etheses.whiterose.ac.uk/id/eprint/39373/) studied the stars around the supernova. Neither mentions a rise.
- **Others are on it.** Keck took spectra on 29 October 2022 (program of Dan Kasen) and 21 July 2023 (Stefano Valenti). The X-ray telescope Chandra looked on 16 November 2025 (Poonam Chandra). We found nothing published from them.
- **Other supernovae that met old gas late:** [SN 2014C](https://arxiv.org/abs/1511.01907), [SN 2004dk](https://arxiv.org/abs/1803.07051), [SN 1996cr](https://arxiv.org/abs/0804.3597). On Skydex: [five with late light](https://skydex.org/five-supernovae-late-light-hendrik) by Hendrik, [three that changed late](https://skydex.org/supernovae-that-changed-late) by Josh Ludan, and [warm dust at two old ones](https://skydex.org/warm-dust-sn-1979c-sn-2009hd-webb), ours.

## What would settle it

- **Keck's raw spectra** of 2022 and 2023 are public. They can show how fast the gas moves.
- **A new picture:** does it still grow? The end of the rise would tell how much gas there is.

Made with AI agents. No journal has reviewed it.
