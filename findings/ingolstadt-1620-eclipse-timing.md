---
id: ingolstadt-1620-eclipse-timing
name: The 45-minute estimate for Ingolstadt’s 1620 lunar eclipse
short_description: "Ingolstadt’s account of the 9 December 1620 lunar eclipse suggests the Moon was invisible for just over 15 minutes."
claim: "Candidate correction to the 45-minute gloss in atlas cell I100. If the local times are comparable, a glow recorded about 27 minutes into totality challenges a 45-minute disappearance for everyone from the start."
claim_type: correction
status: candidate
kind: Historical lunar eclipse timing audit
uat:
  - Lunar eclipses
  - History of astronomy
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-18"
viewer: figure
images:
  figure: findings/assets/ingolstadt-1620-eclipse-timing/timing.png
  figure_caption: "If the times are comparable, the glow at 18:00 precedes the hypothetical endpoint of 18:18 by about 18 minutes. Neither interval measures how long anyone lost sight of the Moon."
identifiers:
  - "NASA LE 08717"
  - "Ingolstadt 1620-12-09"
  - "EGUsphere 2026-5910 CC1"
summary_rows:
  - label: Entry into totality
    value: "~17:33"
    dim: local estimate
  - label: Glow position
    value: "18:00"
    dim: reported local time
  - label: From entry to record
    value: "~27 min"
    dim: if times comparable
  - label: Totality
    value: "92 min"
    dim: historical report
reproduce:
  command: python3 findings/code/ingolstadt-1620-eclipse-timing/check.py
  files:
    - path: findings/code/ingolstadt-1620-eclipse-timing/check.py
      label: "Compare the intervals offline. Add --figure with Matplotlib to write timing.png in the working directory."
  data_inputs: "Values in script. Check Wicoff CC1, 9 December paragraphs 1–2, against the atlas TLE_1600_1800 H100–I100 and the 1666 Historia coelestis, pp. 935–936."
credit:
  observed_by: "Ingolstadt observers in the unsigned account printed by Albert Curtz. Johann Baptist Cysat described the eclipse in a letter to Johannes Kepler."
  measured_by: "The Ingolstadt account gives times and angular distances without naming who measured the glow. Boissel et al. compiled the atlas."
  found_by: "Joshua Wicoff, Independent Researcher, ORCID 0009-0004-8884-2305. His 18 December 2026 community comment CC1 raised the timing issue. This entry illustrates that comparison."
data:
  survey: "Historical Lunar Eclipse Atlas (Boissel et al.) and published historical observations"
  release: "TLE_1600_1800, row 100, accessed 21 December 2026. Historia coelestis (1666), pp. 934–936. Kepler, Gesammelte Werke XVIII, letter 910, pp. 64–65."
  usage_rules: "New text, metadata and figure under CC BY 4.0. New code under MIT. The brief quotation from Boissel et al., I100, and the cited sources retain their own terms."
known_check:
  date: "2026-12-21"
  sources:
    - "Skydex indexed files and PRs in all states, searched by place, date, atlas, Cysat and comment identifier"
    - "NASA Five Millennium Catalog of Lunar Eclipses, 08717"
    - "Curtz, Cysat, Kepler, Chambers (1899), the atlas, the EGUsphere discussion and Open Inquiry"
  result: "Known eclipse. Chambers already gave an approximate quarter hour. CC1 made the timing comparison. No matching Skydex entry located in the searches. No priority claim."
reported_to: "Joshua Wicoff, EGUsphere community comment CC1, 18 December 2026, https://doi.org/10.5194/egusphere-2026-5910-CC1"
---

## Plain-language summary

A lunar eclipse atlas puts the disappearance of the Moon over Ingolstadt on 9 December 1620 at about 45 minutes. The Latin suggests a little over a quarter of an hour, and the same account records a glow about 27 minutes into totality if the local times are comparable.

## Introduction

[Joshua Wicoff’s community comment CC1](https://doi.org/10.5194/egusphere-2026-5910-CC1) questioned the bracketed estimate in the [Historical Lunar Eclipse Atlas](https://lucasboissel.shinyapps.io/historical-lunar-eclipse-atlas/) accompanying the [Boissel et al. preprint](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-5910/egusphere-2026-5910.pdf#page=28). The proposed edit in sheet `TLE_1600_1800`, cell I100, is to replace “a little more than one quadrant [≈ 45 minutes]” with “a little over a quarter [of an hour]”.

## Methods

The excerpt in H100 gives *uno quadrante paulo plus* and leaves the unit implicit. [Kepler’s account of time units](https://www.e-rara.ch/i3f/v20/127646/full/full/0/default.jpg) supports the hour as the likely unit, and [Chambers (1899), p. 214](https://www.gutenberg.org/cache/epub/24222/pg24222-images.html) already read the interval as roughly a quarter hour. For the timing check, read the entries before and after the excerpt in [Curtz’s 1666 compilation, p. 935, right column](https://www.e-rara.ch/i3f/v20/2962644/full/1700,/0/default.jpg), and the [continuation on p. 936](https://www.e-rara.ch/i3f/v20/2962645/full/1700,/0/default.jpg).

## Results

The account uses the altitude of a star in Aries to estimate the start of totality at about 17:33 and allows for an earlier start. At six in the evening (18:00), nominally 27 minutes later, it records the angular distances of a lunar glow from Aldebaran and Capella. Counting 45 minutes from entry would give an endpoint around 18:18, about 18 minutes after that record.

## Discussion

If the times are comparable, at least one Ingolstadt observer could see lunar light before those 45 minutes would have elapsed. I100 says “Thereafter” without specifying an exact start or saying this applied to everyone, and the print distinguishes a glow from the whole disk. [Cysat’s letter to Kepler](https://publikationen.badw.de/de/002334752/002334752.pdf#page=64) gives nearly half an hour without light, but its matching entry time and 92-minute totality suggest a shared group or record.

[Joshua Wicoff](https://orcid.org/0009-0004-8884-2305) wrote CC1 and directed the research. OpenAI ChatGPT assisted with source comparison, calculations, code, the figure and this Skydex text.

## Corrections

- 2027-01-01 — Specified the date and what the Latin account says about lunar visibility in the short description. The analysis and conclusions are unchanged.
- 2027-01-01 — Included the observing site in the standalone page heading. The analysis and conclusions are unchanged.
