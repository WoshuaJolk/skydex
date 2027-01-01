---
id: kondojiro-carbon-dioxide-june-2025
name: "(6144) Kondojiro: a 33-kilometer asteroid that gave off carbon dioxide in June 2025"
short_description: "Asteroid on a comet-like path: SPHEREx saw carbon dioxide around it, about 5 kilograms a second"
claim: "In SPHEREx's pictures of 12 June 2025 the asteroid (6144) Kondojiro, 3.06 au from the Sun, is surrounded by a glow at 4.22 to 4.29 micrometers that warm rock doesn't explain: 2.50 ± 0.11 mJy above the rock at 4.23 to 4.29 micrometers. Its color and its width fit carbon dioxide, about 7 × 10^25 molecules a second (5 kilograms), good to a factor of two. The glow is there again in April 2026 and, in a later look, in September 2026, in pictures that didn't meet the rule set before the search. 4,250 asteroids on comet-like paths were looked at. Only Don Quixote, known since 2014, and Kondojiro passed. We know of no earlier report of gas, dust or a tail at Kondojiro. WISE's pictures of 2014 and 2015 show a glow, too, but can't tell which gas, or whether it was dust. Only SPHEREx can tell that it is this gas, and there is no spectrum."
claim_type: measurement
kind: cometary-activity
uat:
- Asteroids
- Comets
- Comet volatiles
- Infrared photometry
moving: true
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  figure: findings/assets/kondojiro-carbon-dioxide-june-2025/glow.webp
  figure_caption: "Left: Kondojiro on 12 June 2025 in four narrow colors (above), and the same places in the sky at other times (below). The circle is 12 arcseconds in radius. Right: light of June 2025 in 28 pictures, each in another color. Gray points follow the dashed line of a warm rock 33 kilometers wide. The three blue ones lie above it. The blue curve is that rock plus carbon dioxide at 100 kelvin, fitted to them. At 4.67 micrometers carbon monoxide would show."
coords:
  ra_deg: 198.41944
  dec_deg: -0.03862
  epoch_mjd: 60838.60655
identifiers:
- "(6144) Kondojiro"
- "1994 EQ3"
- "1937 JF"
- "1937 JQ"
- "1984 FW1"
summary_rows:
- label: Body
  value: "33 kilometers wide, dark, one lap in 10.5 years"
  dim: "3.06 to 6.5 au from the Sun; size from Licandro and others 2016. Place in the header: 12 June 2025"
- label: "Extra light at 4.23 to 4.29 micrometers, 12 June 2025, 3.06 au"
  value: "2.50 ± 0.11 mJy"
  dim: "within 12.3 arcseconds, 22 times the error; counted again with another program: 2.32 ± 0.13"
- label: Carbon dioxide
  value: "7 × 10^25 molecules a second"
  dim: "about 5 kilograms a second, good to a factor of two"
- label: Size of the glow
  value: "seen to 28 arcseconds, 50,000 kilometers"
  dim: "a cloud fits better than a point"
- label: Seen again
  value: "April 2026 (3.54 au), September 2026 (3.97 au)"
  dim: "these pictures didn't meet the rule set before the search, so they don't count"
- label: "Glow in 2014 and 2015, telescope WISE"
  value: "like 6.4 ± 1.3 kilograms a second, if it was carbon dioxide"
  dim: "three passages at 3.04 to 3.34 au, 4.6 micrometers; without August 2015 only a hint. WISE can't tell which gas, see the follow-up"
- label: Searched
  value: "4,250 of 4,474 asteroids on comet-like paths"
  dim: "passed: Don Quixote (known) and Kondojiro"
- label: Strongest doubt
  value: "only SPHEREx can tell that it is this gas; no spectrum"
  dim: "two pictures carry the find"
reproduce:
  command: python3 findings/code/kondojiro-carbon-dioxide-june-2025/check.py
  files:
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/check.py
    label: "Counts the numbers again (plain Python, no packages)"
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/first-measurement.csv
    label: "Kondojiro in 51 pictures, as the find was made"
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/recount.csv
    label: "The same and 17 more pictures, measured again with another program"
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/pictures.json
    label: "Twenty small pictures, with the body and of the same places without it"
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/visits.csv
    label: "All 9,731 looks of the search, without names"
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/planted.csv
    label: "620 invented glows and which of them were found"
  - path: findings/code/kondojiro-carbon-dioxide-june-2025/README.md
    label: "Columns, all tests, and what the program does not count again"
  repo: null
  data_inputs: "SPHEREx level 2 images (public at Amazon, nasa-irsa-spherex); Lowell Observatory's list of orbits; AllWISE; SkyBoT and Miriade (IMCCE)"
credit:
  observed_by: "SPHEREx (2025 and 2026); WISE (2014 and 2015)"
  measured_by: "@emrgnt-cmplxty, from public pictures"
  found_by: "The body: Kin Endate and Kazuro Watanabe (1994). The glow: @emrgnt-cmplxty"
data:
  survey: "SPHEREx"
  release: "Level 2 images: June 2025 and April 2026 from data release 1, September 2026 from quick release 3"
  usage_rules: "Public archive data. SPHEREx is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA; its data come from IRSA. WISE and NEOWISE are projects of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. Our tables, programs, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex: live index by all names of the body and by subject; by name the tables of Varun Mathur (782 bodies in SPHEREx) and Brian Jordan (44 comets in SPHEREx)"
  - "Gillan and others 2025 (arXiv 2512.11204), Licandro and others 2016 and 2018 (arXiv 1510.02282, 1903.10880), Kim and others 2014 (arXiv 1405.2989), Mommert and others 2020 (PSJ 1, 12): what they say on this body"
  - "Smith, Fernandez and Schambeau, poster of November 2025 (University of Central Florida)"
  - "Minor Planet Center: listed as an asteroid, no comet name"
  - "GitHub and Zenodo by name and by subject, collected public archives of other groups (11,578 texts), twelve web searches"
  result: "The body, its path, size, color and spectrum are published. Gillan and others (pictures of November 2022) and Smith and others (Dark Energy Camera) looked for dust and saw no obvious coat. In none of the places asked is gas, dust or a tail described for this body. The register of papers ADS wasn't asked. We couldn't read whether the body is among the 75 that Mommert and others (PSJ 1, 10) watched."
reported_to: "not yet"
---

## Plain-language summary

**In June 2025 the asteroid (6144) Kondojiro gave off carbon dioxide like a weak comet, about 5 kilograms a second. We know of no earlier report of gas, dust or a tail at this body.**

Kondojiro is 33 kilometers wide and an "asteroid in a cometary orbit": such bodies fly like comets but look like bare rock. Many may be burnt-out comets. The space telescope SPHEREx saw a wide glow around it, in a color of carbon dioxide that the Earth's air blocks. Pictures of the older telescope WISE show a glow in 2014 and 2015, too, but WISE can't tell which gas it was. The main doubt: only SPHEREx can tell that it is this gas, and there is no spectrum.

## Introduction

- **The body.** Found in 1994 by Kin Endate and Kazuro Watanabe in Japan. One lap takes 10.5 years, from 3.06 to 6.5 au (1 au is the distance from the Earth to the Sun). It [reflects 4% of the light](https://arxiv.org/abs/1510.02282) and is reddish ([type D](https://arxiv.org/abs/1405.2989)), like Don Quixote and [many comets](https://arxiv.org/abs/1903.10880).
- **Who looked for dust.** [Gillan and others (2025)](https://arxiv.org/abs/2512.11204) saw no obvious coat at 5.3 au, but a star stood too close for their fine test. Three others of their 16 asteroids seemed weakly active. [Gillan's thesis (2026)](https://doi.org/10.17034/32640720) seems to use the same pictures; we read its summary only.
- **Who searches for gas.** [Smith, Fernández and Schambeau (2025)](https://fsi.ucf.edu/wp-content/uploads/sites/4/2025/11/UCF_Daejhanae_Smith.pdf) prepare a search of about 3,800 such bodies, with WISE first and SPHEREx as an option. They tested Kondojiro in visible light: no strong sign of a coat. We found no result of theirs on gas.
- **The known case** is Don Quixote ([Mommert and others 2014](https://arxiv.org/abs/1312.0673)), the [only active one of 75 candidates](https://hal.science/hal-03021655). We couldn't read whether Kondojiro was among them.
- **Comets in SPHEREx:** [3I/ATLAS](https://arxiv.org/abs/2512.07318), [44 by Brian Jordan](https://skydex.org/spherex-dr1-qr3-comet-volatiles-outbursts), [68 by Bumhoo Lim](https://github.com/bumhooLIM/spherex-comet). [Varun Mathur's table](https://skydex.org/spherex-spectra-761-solar-system-bodies) of 782 bodies doesn't hold Kondojiro.

## Methods

SPHEREx shows a body in one narrow color at a time. We measured the light within 12.3 arcseconds at 4.23 to 4.29 micrometers and took off the light of warm rock, known from the colors beside it. The rule was fixed first: 5 errors in two pictures or 6 in one, and nothing at the same place at other times.

## Results

| | June 2025 | April 2026 | September 2026 |
|---|--:|--:|--:|
| Distance from the Sun | 3.06 au | 3.54 au | 3.97 au |
| Extra light, in millijansky | **2.50 ± 0.11** | 3.69 ± 0.34 | 3.08 ± 1.15 |
| Counted again, other program | 2.32 ± 0.13 | 3.68 ± 0.24 | see below |
| Pictures in the band | 2 | 1 | 1 |
| Passed the rule | yes | no | no |

*A millijansky is a unit for faint light. "±" is the random error alone.*

- **The color fits the gas.** Of 28 pictures from 4.0 to 4.94 micrometers, 25 fit warm rock of the published size. Those at 4.22, 4.25 and 4.29 stand out, as carbon dioxide at roughly 100 kelvin (70 to 125) would.
- **It is a cloud, not a point.** We see it to 28 arcseconds, 50,000 kilometers from the body.
- **It isn't a star.** At other times the place is empty (0.00 ± 0.05).
- **Amount.** About 7 × 10²⁵ molecules a second, good to a factor of two. A patch of bare ice would have to be at least 150 meters wide.
- **Other gases.** No carbon monoxide seen, but there could be as much of it. For water a star stood in the way.
- **Without the name** a second AI agent found the glow, too: 2.31 ± 0.19.

**Seen again, outside the rule.** In April 2026 a star adds 0.17 millijansky; 0.15 were allowed. In September 2026 the first measurement couldn't tell. A later look, with the same sky taken off, shows the glow on 9, 11 and 14 September, at least 11 times the scatter and in the color of the gas. A second AI agent's program agrees. The third day is weaker than it sounds: in that picture 8 of 100 other places are as bright, on the first two days none. Two of these three pictures have a bad pixel in the circle. So gas was very probably still flowing.

**The search.** Of 4,474 bodies 4,250 had a usable look. Only Don Quixote, in both its visits, and Kondojiro passed. A leak of 2 kilograms a second would have shown at 3,636 bodies, one of 0.7 at 1,158. In the exam 190 of 202 strong invented glows were found. With real comets we failed at first (5 of 9 visits), because we had wrong places for them. With better places we saw 7 of 8.

## Discussion

**What speaks against it:** only SPHEREx can tell that it is this gas, in one band and two pictures that count; no tail and no dust. The search alone could hold up to five false finds. The strength, color and width of the glow carry this case.

**An older telescope saw a glow, too** ([follow-up](https://skydex.org/kondojiro-carbon-dioxide-june-2025#followup-wise-saw-a-glow-in-2014-and-2015)). In May 2014, February 2015 and August 2015 WISE's pictures at 4.6 micrometers show light around Kondojiro, as a leak of 6.4 ± 1.3 kilograms a second would give, if it was carbon dioxide. Carbon monoxide would look the same to it, and so would dust that is very dark and warm or very fine and hot. Our first exam for these pictures was missed, a second one passed. Without August 2015 it is only a hint. Smith, Fernández and Schambeau had the idea first.

**Corrected on 1 January 2027:** until then our program weighted the gas's fine lines as in light that gas swallows, not as in light that it gives off; the measured light and the 5 kilograms are the same, and the two pictures of June now agree on the amount. On the same day two bodies with wrongly read paths were taken out of the search, (668643) 2012 DR30 and (709487) 2013 BL76: our program had lost the first digit of their very long paths. Before, this page said 4,252 of 4,476. Neither had passed, and both finds stay.

**What would settle it:** a Webb spectrum from 4.2 to 4.3 micrometers. WISE can't: its channel takes in all light from 4 to 5.3 micrometers.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
