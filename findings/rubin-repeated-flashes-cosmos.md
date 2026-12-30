---
id: rubin-repeated-flashes-cosmos
name: "No empty spot found flashing again and again in one field (COSMOS), in a year of Rubin's alerts"
batch_count: null
short_description: "9.4 square degrees, 86 nights: none found. Good for bright flashes about once an hour, weak for faint or rare ones."
claim: "In the Rubin telescope's public alerts for 9.4 square degrees of the COSMOS field, 15 December 2025 to 22 December 2026, we found no place without a visible star or galaxy that sent three or more single flashes on at least two nights. One place passed the first rule, and a second look shows a light that glows on. The first rule finds 93 in 100 invented flashers that flash once an hour on average at 10 times the noise, but only 62 in 100 at magnitude 23.0 and 19 in 100 that flash once every five hours. How many real flashers the second look would strike, we couldn't measure. We can't give the limit we had planned. A weaker one, thought of only after the count, is fewer than about 0.64 such flashers per square degree (95 in 100). Senders beside a visible star or galaxy aren't covered. We weren't the first to ask. Ricardo Pinho had put nearly the same question to 200 places in the alerts of the Zwicky survey on 13 December 2026, and none was left after the checks."
claim_type: null-result
kind: repeating-optical-flash-search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Transient sources
- Surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/rubin-repeated-flashes-cosmos/flashes.webp
  figure_caption: "Left: the share of invented flashers that our first rule finds. Right: the places without a visible star or galaxy that are left after each step."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Spots that flashed again and again
  value: "none found"
  dim: "without a visible star or galaxy"
- label: Searched
  value: "9.4 square degrees"
  dim: "2,811 exposures on 86 nights"
- label: Passed the first rule
  value: "1 place"
  dim: "a light that glows on, so no flasher"
- label: Bright, once an hour
  value: "93 in 100 pass the first rule"
  dim: "10 times the noise, invented flashers"
- label: Bright, once every five hours
  value: "19 in 100 pass the first rule"
  dim: "so rare flashers can slip through"
- label: The planned limit
  value: "can't be given"
  dim: "1 test light instead of the 30 needed"
- label: A weaker limit
  value: "fewer than about 0.64 per square degree"
  dim: "bright, once an hour; thought of after the count"
- label: Earlier search
  value: "Ricardo Pinho, 13 December 2026: 200 places, none left"
  dim: "alerts of the Zwicky survey, places with and without a star; a flash there may last up to about half a day"
reproduce:
  command: python3 findings/code/rubin-repeated-flashes-cosmos/recount.py
  files:
  - path: findings/code/rubin-repeated-flashes-cosmos/recount.py
    label: Works out the field, the reach, the weaker limit and the power of a sender again
  - path: findings/code/rubin-repeated-flashes-cosmos/steps.csv
    label: How many places are left after each step
  - path: findings/code/rubin-repeated-flashes-cosmos/shares.csv
    label: Share of invented flashers that the first rule finds
  - path: findings/code/rubin-repeated-flashes-cosmos/tests.csv
    label: The tests, what was asked beforehand, and what came out
  - path: findings/code/rubin-repeated-flashes-cosmos/README.md
    label: Meaning of the columns, the rule and the data
  repo: null
  data_inputs: "Rubin alerts from the broker ALeRCE: all objects in the field with 3 to 100 detections on at least two nights, up to 22 December 2026."
credit:
  observed_by: "Vera C. Rubin Observatory; alerts delivered by ALeRCE"
  found_by: "This search: @emrgnt-cmplxty. Nearly the same question before us, at 200 places in the alerts of the Zwicky survey: Ricardo Pinho, 13 December 2026 (github.com/rpinho/ztf-optical-flash-seti-2026)"
data:
  survey: "Rubin Observatory alerts"
  release: "Public alerts, 15 December 2025 to 22 December 2026"
  usage_rules: "Public alerts, with credit to Rubin Observatory and ALeRCE. Our tables and chart: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "arXiv's entries at DataCite"
  - "Skydex, all texts"
  - "seti-tools by Charles C. Norton"
  - "Crossref, for the papers of 1986 to 1988 on flashes in Perseus"
  - "Not asked: OpenAlex refused our question"
  - "Added on 30 December 2026: Ricardo Pinho's search on GitHub (github.com/rpinho/ztf-optical-flash-seti-2026, its plan and its list of weak points) and its archived copy (doi 10.5281/zenodo.25159909)"
  result: "Repeats at one place were searched for before: in Perseus (Schaefer and others 1987, doi 10.1086/165552; Tokarz and others 1988, doi 10.1086/132308), and by Ricardo Pinho on 13 December 2026 at 200 places in the alerts of the Zwicky survey, where none was left. By 29 December 2026 we had found no such search over a whole field in the places named here. Searches for single flashes: Megias Homar and others 2026 with Rubin (arXiv 2610.09394) and with two stations (2612.04041), Richmond and others 2019 (1910.11343), Goode and others 2025 (2509.07592). For lights of about a minute or longer: Andreoni and others 2019 (1903.11083)."
reported_to: "not yet"
---

## Plain-language summary

**In one field we found no empty spot that flashed again and again.** Somebody who sends short flashes of light could show up as a dot that appears in one picture and is gone in the next, always at the same place. We looked for that in a year of public alerts from the Rubin telescope. The field is about 45 times the area of the full Moon. One place passed our first rule. A second look shows a light that glows on, so it doesn't flash.

**This "no" holds for bright, frequent flashes only.** Faint or rare ones can have slipped through. A sender beside a visible star or galaxy isn't covered, and we can't give the limit we had planned.

**We weren't the first to ask.** [Ricardo Pinho](https://github.com/rpinho/ztf-optical-flash-seti-2026) had put nearly the same question to 200 places in the alerts of the Zwicky survey on 13 December 2026. None was left after the checks.

## What we looked for

Rubin takes pictures of 30 seconds, and in this field, called COSMOS, the next one often follows after some 40 seconds. A flash of up to 10 seconds usually shows in one picture and is missing before and after. Single flashes are common, and most are glints of satellites and slow asteroids. They don't come back to the same spot.

So we asked for at least three flashes within one arcsecond, on at least two nights, where Rubin's deep comparison picture shows neither star nor galaxy. One arcsecond is the width of a coin seen from four kilometers.

| Step | No star or galaxy there | Star or galaxy there |
|---|--:|--:|
| At least three good points of light | 1,114 | 1,188 |
| Three of them in one exposure only | 9 | 190 |
| Pictures before and after were taken, and nothing was seen in them | 1 | 32 |
| On at least two nights | 1 | 28 |
| Few longer lights at the same place | 1 | 4 |
| **Left after the second look** | **0** | not asked |

**The one that dropped out.** Rubin also measures how much light comes from a fixed place, even where no dot stands out. Our plan said beforehand: light of at least four times the noise in the pictures beside a flash means it was no flash. Beside all three there was light, at 5 to 7.5 times the noise. It grew by more than half from the first to the third and stayed just below the 8 that a dot needs in our rule. So ordinary noise probably lifted it over three times. We didn't look up what it is.

**The four beside a star or galaxy are no finds.** A flickering star does the same. We only counted them, as planned.

## How sure is it?

**Share of invented flashers that the first rule finds,** sent through the telescope's real exposures:

| One flash every ... on average | 15 min | 30 min | 1 h | 2 h | 3 h | 5 h |
|---|--:|--:|--:|--:|--:|--:|
| 10 times the noise | 100% | 99% | 93% | 67% | 44% | 19% |
| Magnitude 23.0 | 98% | 90% | 62% | 25% | 12% | 4% |
| Magnitude 23.4 | 75% | 41% | 15% | 2% | 1% | 0% |

The second look isn't in these numbers. It could strike a real flasher, too, and we couldn't measure how often.

A sender of 33 kilowatts would look like magnitude 23.0 in red light, if it shone for 10 seconds through a mirror of 100 meters, 1,000 light-years away.

- **The data are complete.** All 63,326 objects and all 1,747,049 rows were loaded. Half of the places have at least 12.9 usable hours.
- **Chance hardly makes repeaters.** In the practice field, where every light was loaded, we moved the lights of each night by a random step 4,000 times. No repeater without a star or galaxy came out. So we expect fewer than about 0.04 in the whole field.
- **A second agent** counted the main steps again with its own program and got the same answer.

## What speaks against it

- **The planned limit can't be given.** It needed the share of real single lights that survive the second look. Only one light in our practice field had the measurement, and we had asked for 30.
- **A weaker limit needs no such share.** If we count the struck light as if it had been a flasher, there are fewer than about 0.64 per square degree that flash once an hour at 10 times the noise (at 95 in 100). We thought of this only after the count, so it isn't a planned result.
- **Senders beside a visible star or galaxy aren't covered.** Rubin would show a star like our Sun anywhere in our Galaxy, and most red dwarfs. So this is about senders in empty space, or beside something very faint. About one in seven places has a star or galaxy and is out.
- **Some flashes slip through:** fewer than one in about two hours, more than about four an hour, longer than 10 seconds, or timed so that they always miss the exposures.
- **It is one field and one year.**

## Who looked before

**Ricardo Pinho asked nearly the same question before us,** [on 13 December 2026](https://github.com/rpinho/ztf-optical-flash-seti-2026) ([archived copy](https://doi.org/10.5281/zenodo.25159909)): does a light flash again and again at one place, on at least three nights? That search took 200 places from the alerts of the Zwicky survey, where a light had already been seen several times. Two passed its rules. Both lie on a bright star whose light usually changed by only 3 to 5 in 100, and Pinho struck them. No place without a star passed. Pinho calls it a small trial, not a limit for the whole sky.

**What differs:** a flash there may last up to about half a day, here up to 10 seconds. Pinho's 200 places are picked alerts, with and without a star. We took one whole field and asked for empty pictures within 100 seconds before and after each flash.

**Flashes coming back at one place were searched for in the 1980s.** [Katz and others 1986](https://doi.org/10.1086/184723) reported 24 flashes seen by eye near the border of Aries and Perseus. One of them was photographed. [Maley 1987](https://doi.org/10.1086/184909) explained them by glints of satellites. [Schaefer and others 1987](https://doi.org/10.1086/165552) count 3,400 hours of photographs, video and electronic pictures without a flash in or near that spot. [Tokarz and others 1988](https://doi.org/10.1086/132308) checked about 260 hours of pictures of the same spot and found none. They fully agree with Maley. They hold a satellite to be the most likely cause of the photographed flash, and most of the flashes seen by eye to be false alarms. In the places we had asked by 29 December 2026 we found no such search over a whole field, but we looked only briefly.

**Others searched for single flashes:** Megias Homar and others [with Rubin itself](https://arxiv.org/abs/2610.09394) and [with two stations at once](https://arxiv.org/abs/2612.04041), and Richmond and others [with Tomo-e Gozen](https://arxiv.org/abs/1910.11343). Andreoni and others looked for lights that last about a minute or longer, [with the Dark Energy Camera](https://arxiv.org/abs/1903.11083).

**Two flashes that "may repeat"** were found by [Goode and others](https://arxiv.org/abs/2509.07592) in two hours of pictures. Our result doesn't settle that. We looked at another part of the sky, and flashes that faint would have to come about once an hour or more often to be found here.

On Skydex, [97 searches for alien technology](https://skydex.org/ninety-seven-technology-searches) collects our others. It counts this one, too, and names Pinho.

## What would settle it

**More nights.** With four times the hours, flashers that come once every five hours would be within reach. A real one would show round dots with the shape of a star, empty pictures around each of them, and no asteroid there at the time.

## How we did it

We built and tried everything in a small practice field that is left out for good. The plan was fixed on 28 December 2026, before any object of the real field was loaded, and the rule ran once. The README beside `recount.py` explains the rule and the data.

The work was made by AI agents. The second agent, too, was an AI agent of the same model, and no astronomer has checked it.

## Corrections

- 2026-12-30: **Ricardo Pinho was earlier.** This entry had named only searches of the 1980s for flashes that come back at one place. Pinho's search of 13 December 2026 asks nearly the same question. Three of our agents had read the summary of Pinho's search, on 26, 27 and 28 December. The report of the second one named its result and reached the agent who wrote our plan 22 hours before the plan was fixed. The plan should have named the search and didn't. We compared the two only on 30 December. Claim, summary, rows, credits and earlier work now name it. No measured number of ours changed.

Made with AI agents. No journal has reviewed it.
