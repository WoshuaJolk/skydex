---
id: old-novae-line-near-4-5-microns
name: "About one infrared-bright nova in four still shows a narrow line near 4.5 µm, 2 to 12 years after its explosion"
short_description: "11 to 14 of 50 known novae still glow in one narrow infrared line, 2 to 12 years after they exploded."
claim: "Of 50 known novae of 2014 to 2024 that were bright in the infrared (4.6 µm magnitude 8.5 or brighter in WISE), 11 pass a rule fixed on half of them for a narrow line near 4.5 µm in SPHEREx data, 2 to 9 years after the explosion (22%, 95% range 12 to 35%). A second measurement without names finds the same 11 and 3 more, one of them after 10 to 12 years (28%, 17 to 41%), a third program 13. It is a lower limit, because the second measurement could not decide 10 of the 50 and weak lines are lost. The line stands near 4.49 µm, where we can't tell between magnesium and aluminum, or near 4.53 µm, where argon [Ar VI] is expected. None of 12 other eruptions passes the rule (upper limit 19%). Karambelkar et al. (2026) saw the feature first, in three novae and a fourth star, and gave no count."
claim_type: measurement
kind: nova-emission-line-rate
uat:
- Classical novae
- Infrared astronomy
- Spectroscopy
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/old-novae-line-near-4-5-microns/lines.webp
  figure_caption: "Eight novae years after the explosion. Dots: single SPHEREx pictures, smooth light taken off. Dashed: magnesium's place, with aluminum's too close beside it to tell apart. Dotted: argon's place."
identifiers:
- V906 Car
- V6620 Sgr
- V606 Vul
- V1391 Cas
- V2891 Cyg
- V659 Sct
- Nova Sct 2023
- FM Cir
- V549 Vel
- V612 Sct
- V1717 Sco
- V5667 Sgr
- PGIR22akgylf
- ZTF23aagmerr
- Gaia22alz
- WTP24abacpo
summary_rows:
- label: Our rule
  value: "11 of 50 novae"
  dim: "22%, 95% range 12 to 35%"
- label: Measured again without names
  value: "14 of 50"
  dim: "the same 11 and three more; 10 of the 50 can't be decided"
- label: First seen less than 4 years after
  value: "4 of 8 by our rule, 6 of 8 without names"
  dim: "4 to 10 years after: 7 of 38 for both"
- label: Where the line stands
  value: "near 4.49 or near 4.53 µm"
  dim: "at 4.49 we can't tell between magnesium [Mg IV] and aluminum (Al IX), at 4.53 argon [Ar VI] fits the place"
- label: Eruptions that are no novae
  value: "0 of 12"
  dim: "up to 19% could still show it"
- label: Seen first by
  value: "Karambelkar and others 2026"
  dim: "in three novae and a fourth star; they gave no count"
reproduce:
  command: python3 findings/code/old-novae-line-near-4-5-microns/numbers.py
  files:
  - path: findings/code/old-novae-line-near-4-5-microns/numbers.py
    label: Applies our rule to the light of all 50 novae again, fits both lines, gives every share and range
  - path: findings/code/old-novae-line-near-4-5-microns/novae-light.csv
    label: "3,904 measurements: the light of each nova in every single picture"
  - path: findings/code/old-novae-line-near-4-5-microns/strengths.csv
    label: Strength of both lines and years since the explosion, all 52 stars
  - path: findings/code/old-novae-line-near-4-5-microns/blind-answers.csv
    label: The 121 answers of the measurement without names
  - path: findings/code/old-novae-line-near-4-5-microns/blind-program.py
    label: The program of that measurement
  - path: findings/code/old-novae-line-near-4-5-microns/second-look.csv
    label: The same program on 15 unlisted eruptions and 15 empty places
  - path: findings/code/old-novae-line-near-4-5-microns/README.md
    label: Columns, and what the program does not recalculate
  repo: null
  data_inputs: "SPHEREx pictures of detectors 5 and 6, 4.2 to 4.9 µm, first and quick release until November 2026 (public store at Amazon, lists from IRSA); NEOWISE single measurements for the choice of the novae; ordinary stars from AllWISE."
credit:
  observed_by: "SPHEREx (NASA/JPL-Caltech); WISE and NEOWISE (NASA)"
  found_by: "The feature near 4.5 µm: Karambelkar and others 2026. The count and the two places: @emrgnt-cmplxty. J1746-2803, probably a nova with a bump near 4.5 µm: Derek Gathright (@derek), before us"
data:
  survey: "SPHEREx; NEOWISE"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each mission. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Karambelkar et al. 2026 (arXiv 2602.07129)"
  - "Evans & Gehrz 2012 (arXiv 1209.3193), tables of infrared lines"
  - "Evans et al. 2014 (arXiv 1407.5570), a WISE view of novae"
  - "Taft et al. 2026 (arXiv 2610.33376), V5668 Sgr years after its explosion"
  - "Frostig et al. 2026 (arXiv 2612.13832), the recurrent nova AT 2026lck"
  - "Skydex, titles, summaries and the entries on SPHEREx and novae, 27 December 2026"
  - "Added on 30 December 2026: Derek Gathright's note on J1746-2803 (github.com/derek/starlord/blob/main/erupt/04-sagittarius-hidden-nova.md)"
  result: "The feature is known from three novae and a fourth star. One of the three, there called PGIR22agyklf, is very probably PGIR22akgylf, one of our 11. That nova has a Skydex entry on its radio light (at2022sfe-late-ghz-radio-detection). We found no count of how many novae show it, or for how long. Frostig et al. announce a paper with SPHEREx light of one nova 11 to 21 days after its eruption (Cuevas et al., in preparation). It was not out. The unlisted eruption J1746-2803 was in Derek Gathright's public notes before us, on 24 December 2026, as probably a nova with a bump near 4.5 µm."
reported_to: "not yet"
---

## Plain-language summary

A nova is an explosion on the surface of a burnt-out star, a white dwarf. The star survives, and the gas it threw off thins out and keeps glowing. Of 50 known novae that were bright in the infrared, 11 to 14 still send out one narrow line of infrared light near 4.5 micrometers (µm), 2 to 12 years later. That is about one in four. A line is light of one exact color, and each kind of atom has its own.

What speaks against it most: these are few stars, all chosen because they were bright in the infrared, and 10 of the 50 couldn't be decided. So the share is a lower limit for such novae and says little about faint ones. Others saw this feature first. No astronomer has checked our count.

**What it is good for.** Many novae are missed because dust hides them. This line gets through dust and can still give one away years later. Now one can say how often to expect it in novae as bright as these. In crowded fields it mostly gets lost, as our own try below shows. A star without the line can still be a nova.

## Results

| Who measured | Novae with the line | Share | 95% range |
|---|--:|--:|---|
| Our rule, half of the novae used to make the rule | 6 of 25 | 24% | 11 to 43% |
| **Our rule, the other half, never measured by us before** | **5 of 25** | **20%** | 8 to 38% |
| Our rule, all | 11 of 50 | 22% | 12 to 35% |
| A second agent, without names | 14 of 50 | 28% | 17 to 41% |
| A third program | 13 of 50 | 26% | 15 to 39% |

**How long does it last?** The youngest show it most often. The numbers are small.

| Years from the explosion to SPHEREx's first look | Our rule | Without names |
|---|--:|--:|
| less than 4 | 4 of 8 | 6 of 8 |
| 4 to 10 | 7 of 38 | 7 of 38 |
| more than 10 | 0 of 4 | 1 of 4 |

**The line stands at one of two places.** After the count we fitted both at once. Strengths are in millijanskys (mJy), a unit for faint light. **Bold** means at least four times the error.

| Nova | Erupted | Years after | Near 4.487 µm, magnesium or aluminum | Near 4.53 µm, where argon is | Without names |
|---|--:|--:|--:|--:|---|
| WTP24abacpo | 2024 | 1 to 2 | **0.93 ± 0.13** | **0.61 ± 0.13** | practice star |
| V6620 Sgr | 2024 | 2 to 3 | **63 ± 11** | 25 ± 10 | line at 4.495 |
| Nova Scuti 2023 | 2023 | 2 to 3 | **3.4 ± 0.3** | 1.15 ± 0.30 | line at 4.490 |
| V1717 Sco | 2023 | 2 to 3 | 16.7 ± 7.9 | -2.8 ± 7.2 | line at 4.480 |
| PGIR22akgylf | 2022 | 2 to 4, from its brightest day | 4.2 ± 1.8 | **33 ± 3** | line at 4.525 |
| ZTF23aagmerr | 2023 | 2 to 3 | 1.5 ± 1.4 | 0.9 ± 1.4 | line at 4.490 |
| Gaia22alz | 2022 | 3 to 4 | 0.02 ± 0.16 | **3.9 ± 0.2** | practice star |
| V606 Vul | 2021 | 4 to 5 | **1.28 ± 0.09** | -0.01 ± 0.08 | line at 4.485 |
| V1391 Cas | 2020 | 5 to 6 | **0.75 ± 0.14** | 0.09 ± 0.13 | line at 4.490 |
| V2891 Cyg | 2019 | 6 to 7 | **0.42 ± 0.06** | 0.17 ± 0.05 | line at 4.490 |
| V659 Sct | 2019 | 6 to 7 | **1.74 ± 0.39** | -0.2 ± 0.5 | line at 4.485 |
| V906 Car | 2018 | 7 to 8 | **219 ± 13** | 30 ± 9 | line at 4.505 |
| FM Cir | 2018 | 8 to 9 | **1.59 ± 0.20** | -0.33 ± 0.16 | line at 4.485 |
| V549 Vel | 2017 | 8 to 9 | 0.23 ± 0.11 | **3.0 ± 0.2** | line at 4.530 |
| V612 Sct | 2017 | 8 to 9 | -0.3 ± 0.8 | **13.2 ± 0.7** | line at 4.525 |
| V5667 Sgr | 2015 | 10 to 12 | 1.7 ± 0.6 | -0.0 ± 0.5 | line at 4.485 |

- WTP24abacpo and Gaia22alz are from the paper that saw the feature first. They served as a test and don't count among the 50. The other two novae of that paper stand there under the names of a survey. PGIR22agyklf is very probably our PGIR22akgylf: same days, same fading, same strength of the line. It does count among the 50, so others saw its line first. PGIR19aetsqr is very probably V1405 Cas, which isn't among the 50. WTP24abacpo, which that paper takes for a missed nova, is the only one that clearly has both lines.
- V1717 Sco, ZTF23aagmerr and V5667 Sgr have the line only in the measurement without names. The third program sees V1717 Sco and V5667 Sgr, too. ZTF23aagmerr rests on one program alone.
- PGIR22akgylf was found in August 2022 and was brightest at the end of December 2022 ([its radio light](https://skydex.org/at2022sfe-late-ghz-radio-detection)). V606 Vul was first seen after 3.6 years, so it counts as "less than 4".
- For V906 Car the second program threw out the brightest pictures. So its color of 4.505 is a little off.

**Which atoms?** [Evans and Gehrz 2012](https://arxiv.org/abs/1209.3193) list the lines to be expected in novae. Magnesium that has lost three electrons shines at 4.487 µm, argon that has lost five at 4.530. Both need hot gas or hard radiation. The names fit the places, but SPHEREx splits light only coarsely, about 0.035 µm for each step. For argon, more lines of one eruption [speak for it](https://skydex.org/eleven-nova-like-eruptions-2007-2021). For the line near 4.49 the first paper names aluminum that has lost eight electrons (4.480), carbon (4.499) and magnesium that has lost one (4.525). We tested them later with [eight novae together](https://skydex.org/old-novae-line-near-4-5-microns#followup-magnesium-or-aluminum-eight-novae): carbon and that magnesium are ruled out there, but we can't tell between magnesium and aluminum at 4.487 and 4.480. The line leans to magnesium, less clearly than we had asked for.

**More bumps in some novae.** V6620 Sgr has a second one near 4.685 µm, about twice as strong as its line at 4.49, in all three visits and in three programs. Evans and Gehrz list a line of sodium there. It is one star in a crowded field and we didn't test it. FM Cir has weaker bumps near 4.31 and 4.66.

## What was known before

- [Karambelkar and others 2026](https://arxiv.org/abs/2602.07129) saw the strong feature near 4.5 µm first, in three known novae and a fourth star. One of the three is very probably PGIR22akgylf, one of our 11. They write that air blocks this color on the ground and that they know of no earlier report. They give no count.
- [Evans and others 2014](https://arxiv.org/abs/1407.5570) looked at old novae with WISE and pointed out that such lines can brighten its two short bands.
- We found no count of how many novae show the line, or for how long (Skydex, arXiv, Crossref and web searches, 27 December 2026).

## Methods

- **The novae.** 50 known ones of 2014 to 2024. Each reached magnitude 8.5 or brighter at 4.6 µm in the data of the satellite WISE, with nothing nearly as bright at the place before. They are the ones of our list of 93 novae that pass this rule, not all the bright ones: V1405 Cas and V1709 Sco, for example, were not on that list. For one, V2029 Aql, our list had a place 4 arcseconds off. We measured it again at the right one, and it has no line there either.
- **The light.** NASA's satellite SPHEREx has photographed the whole sky in many narrow colors since May 2025. In every picture from 4.2 to 4.9 µm we fitted the shape of a star and a tilted sky to 9 by 9 pixels (one is 6 arcseconds wide). That makes 3,904 measurements for 52 stars.
- **The rule.** Between 4.25 and 4.85 µm we fit a tilted straight line, a level for each visit and one bump at 4.49 µm (Gaussian, width 0.03). The height must be at least 3 times its error, also without the highest single point, and above zero in every visit with at least two points on the bump.
- **How the rule was made.** A lot split the novae into two halves of 25. On the first half we tried 108 settings. For 1 false line in 100, a limit of 2.5 would have done. We took 3.0.
- **Order.** First half, rule, the two stars of the paper, second half and other eruptions. Each step was registered before the next.

## Tests

| Test | Mark set before | Outcome |
|---|---|---|
| The two stars of the first paper whose places we could find | both | Passed: both |
| First half: novae with the line | at least 4 of 25 | Passed: 6 |
| Empty places in the fields of the second half that seem to have it | at most 2% | Passed: 0 of 298 |
| Ordinary stars there | at most 2% | Passed: 0 of 121 |
| Eruptions that are no novae (merged stars, young stars) | at most 1 of 13 | Passed: 0 of 12. One, V838 Mon, was too bright to measure |
| Without names: empty places and ordinary stars called a line | at most 2 of 70 | Passed: 0. For 19 of the 70 it couldn't tell |
| Without names: how many of our 11 are found again | at least 9 | Passed: 11, one of them (V1391 Cas) only by eye |
| Both places fitted at once in 1,072 comparison places | none, made after the count | None stands out at 4 errors |

**False lines.** Over all fields, the first half included, 4 of 969 empty places and 0 of 395 ordinary stars pass. That makes about 0.2 false lines among 50 novae.

**The measurement without names.** A second agent got 121 places as bare numbers: the 50 novae, 40 empty places, 30 ordinary stars and one unlisted eruption. It knew only the two practice stars. It wrote its own program, fixed it before the first run and handed in its answers before the names were opened. Its program separates a star from its neighbors better than ours. It also planted lines: of 81, it called 39 a line and 5 "cannot tell", and none of 40 planted 1 to 2 pixels beside the place.

## Used once on eruptions of unknown kind

We then looked at 16 bright eruptions toward the inner Milky Way that we had found in no list. Two of them turned out later to stand in published lists.

- **None passes our rule. That says little.** Neighbors add four times as much scatter there as at the known novae. Even if all were novae, only 0.7 lines were to be expected.
- **One has the argon line:** J1548-5359, [very probably a nova](https://skydex.org/eleven-nova-like-eruptions-2007-2021). Its line stands a little beside the place of our rule.
- **One stays open:** J1746-2803 (17:46:52.02 -28:03:43.5). [Derek Gathright's notes](https://github.com/derek/starlord/blob/main/erupt/04-sagittarius-hidden-nova.md) had this light in public before us, on 24 December 2026, as probably a nova. They see a bump near 4.5 µm on all three visits of SPHEREx, in the same data as ours. The program of the second agent, run on the other 15 and on 15 empty places, calls a line there and at no empty place (for 11 of these 15 it couldn't tell). In a separate test with another program it reached 3.1 where we had asked for 5.0. **Missed**, so the line isn't shown. A real line that strong would have passed in only about one try in three.
- For 10 of these 15 it couldn't tell, and in 4 it saw no line.

## What speaks against it, and what we don't know

- **Bright novae only.** All 50 were bright in the infrared. For others the share may differ.
- **"No line" means none strong enough.** At a typical nova our rule loses anything below about 2 mJy, and a line at 4.53 must be stronger to pass, because the rule stands at 4.49.
- **The other eruptions are few.** With 0 of 12, up to one in five could still show the line. So the line alone doesn't prove a nova.
- **The first half is a little too friendly,** because the setting was chosen on it. The second half alone gives 20%.
- **Why most novae don't show it** is open: too weak, over, or never there. Also open is what decides whether the line at 4.49 shines or the one at 4.53. Magnesium and argon need nearly the same energy (80 and 75 electronvolts), aluminum that has lost eight electrons far more (285).
- **All who measured are AI agents of the same model.** They can share a mistake.

A spectrum with finer colors, from the Webb telescope for example, would settle the names of the atoms. Later visits of SPHEREx will show how fast the line fades.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-30: Derek Gathright had J1746-2803 in public notes before us, on 24 December 2026, as probably a nova.
- 2026-12-30: The line near 4.49 µm is no longer given to magnesium alone, because a test with eight novae can't tell between magnesium and aluminum.
