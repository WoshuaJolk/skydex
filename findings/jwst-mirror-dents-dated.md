---
id: jwst-mirror-dents-dated
name: 'Likely time of one dent in the Webb telescope''s main mirror and a possible time of a second, from flashes of light in its guide camera'
short_description: Flashes in Webb's guide camera give a likely time for one dent in its main mirror and a possible time for a second
claim: 'In two JWST visits a flash of light in the guide camera coincides, to within 3 s, with a lasting change of the guide star''s image: at 2025-08-25 23:25:12.8 and at 2026-08-02 22:22:01.4 UTC. Mirror maps taken before and after, 3.7 and 20.7 days apart, show a new dent on one segment, B3 and C6. We infer that the B3 dent was made at its flash. STScI''s view differs: its slide of December 2025 says of this hit "Analysis indicates it likely occurred outside MAZ", the zone within 75° of Webb''s direction of motion, and at our flash Webb pointed 13° from that direction. C6 is the weak half, only a possible match: mirror tilts may explain its image change, and the dent could have come at another time. STScI found the B3 dent and gave strong evidence that such flashes are micrometeoroid hits (Telfer et al. 2026). Its Rocky Worlds team reported the jump in background light at the second flash (Filippazzo & Bell 2026).'
claim_type: inferred times of two mirror strikes
kind: micrometeoroid impacts on a space telescope
uat:
- Micrometeoroids
- Space telescopes
- Astronomical instrumentation
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/jwst-mirror-dents-dated/figure.webp
  figure_caption: 'Top: B3 event. Bottom: C6 event. Left: extra light in the guider, middle value of the 64 pixels. Middle: shape of the guide star''s image in steps of 1.6 s, scaled so that 0 is the image at the start of the plot and 1 the image at its end. Right: mirror map after the flash minus map before, with piston and tilt of each segment removed, B1 at the top as in STScI''s figures. Colours saturate at 150 nm; the largest points are about 240 nm (B3) and 560 nm (C6).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- JWST programme 4818, observation 3 (HD 20329)
- JWST programme 12656, observation 4 (TOI-771)
summary_rows:
- label: Flash that goes with the B3 dent
  value: 2025-08-25 23:25:12.8 UTC
  dim: link inferred; mirror maps 3.7 days apart; STScI thought a hit at a different pointing likely
- label: Flash that goes with the C6 dent
  value: 2026-08-02 22:22:01.4 UTC
  dim: only a possible link, much less sure than for B3; mirror maps 20.7 days apart
- label: Chance of such a flash between the two maps
  value: about 6% (B3), 15 to 20% (C6)
  dim: from 9,400 hours of guider data; the date alone proves little, the image change at the flash carries the claim
- label: Change of the segment's shape
  value: B3 61 to 67 nm, C6 52 to 55 nm (rms)
  dim: range of three separate measurements, piston and tilt removed; usual change 6 nm; STScI's plot shows about 69 nm for B3
reproduce:
  command: 'cd findings/code/jwst-mirror-dents-dated/ && uv run --with numpy python check.py'
  files:
  - path: findings/code/jwst-mirror-dents-dated/README.md
    label: 'What each file is, all measured values, the tests that failed, what cannot be rebuilt from here'
  - path: findings/code/jwst-mirror-dents-dated/check.py
    label: 'Finds the flashes in both instruments and, without using their times, the lasting image changes'
  - path: findings/code/jwst-mirror-dents-dated/guide_b3.csv
    label: 'Guide star image every 1.6 s, 20 minutes around the B3 flash'
  - path: findings/code/jwst-mirror-dents-dated/guide_c6.csv
    label: 'The same for C6'
  - path: findings/code/jwst-mirror-dents-dated/miri_flash.csv
    label: 'Background in the raw MIRI data, row by row, as each flash begins'
  - path: findings/code/jwst-mirror-dents-dated/miri_b3.csv
    label: 'MIRI spectra of HD 20329, light profile per integration'
  - path: findings/code/jwst-mirror-dents-dated/segments.csv
    label: 'Change of all 18 segments across four dents'
  - path: findings/code/jwst-mirror-dents-dated/bright_flashes.csv
    label: 'The 12 brightest flashes and one with a jolt, with the most changed mirror segment around each'
  - path: findings/code/jwst-mirror-dents-dated/numbers.json
    label: 'Output of check.py'
  - path: findings/code/jwst-mirror-dents-dated/make_figure.py
    label: 'Draws the figure'
  repo: null
  data_inputs: 'Small tables cut from public JWST files are attached. The original files are named in the README.'
credit:
  observed_by: NASA/ESA/CSA James Webb Space Telescope (FGS, MIRI, NIRCam wavefront sensing)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'STScI: the B3 dent (R. Telfer, shown to the JWST Users Committee in December 2025; Telfer et al. 2026, with the date of its map) and the link between flashes, micrometeoroid hits and mirror damage. Ray et al. 2026 also show the B3 dent. Filippazzo & Bell 2026 (STScI, Rocky Worlds programme): the jump in the MIRI background of TOI-771 on 2 August 2026. Zhou et al. 2026: a flash at the moment of a lasting image change in another visit (21 March 2025). The times of the two flashes, the image changes and the C6 dent: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: JWST
  release: 'Public guide-star files (gs-fg), MIRI files and wavefront maps, read from the public STScI copy on Amazon in December 2026'
  usage_rules: 'Public data, credit required: NASA/ESA/CSA JWST, from the Mikulski Archive for Space Telescopes at STScI. Programmes 4818 (lead: M. Weiner Mansfield) and 12656 (lead: N. Espinoza).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries (copy of 2026-12-26) and pull requests by topic
  - ADS full text, arXiv, web search, GitHub, a local index of astronomy records on Zenodo
  - STScI memo JWST-STScI-009438 (Telfer et al. 2026), text and figures 12, 13 and 21
  - STScI slides for the JWST Users Committee, December 2025, May 2026 and December 2026
  - STScI Rocky Worlds reports on TOI-771 b, 23 November and 9 December 2026
  - Zhou et al. 2026 (AJ 172, 152) and Ray et al. 2026 (arXiv:2610.40187)
  result: 'We found no published time for the B3 dent and no mention of the C6 dent. STScI''s December 2025 slide says of the B3 hit "Analysis indicates it likely occurred outside MAZ", the zone within 75° of Webb''s direction of motion; our B3 time lies inside that zone. The B3 dent is known: STScI labels it 20250829_B3, the third largest hit on the main mirror. Its memo counts 314 flashes up to January 2026 without listing times, so the B3 flash may be among them. The Rocky Worlds report of 23 November 2026 plots a sharp jump of the MIRI background about halfway through the TOI-771 visit and names no cause; it is the second flash. STScI''s December 2026 slides plot a rise of the wavefront error between the two C6 maps and name no hit. The Skydex entry jwst-l2-micrometeoroid-impacts (Brian Jordan) lists six impacts found from pointing jolts; neither of these two is among them.'
reported_to: not yet
---

## Plain-language summary
Dust grains sometimes dent the Webb telescope's main mirror. A dent shows up at the next mirror check, often days later. For one dent, on segment B3, we probably found the moment; for a second, on C6, only a possible one. Each time the camera that watches a guide star saw a flash, and from then on the star's image was slightly different. STScI, which operates Webb, sees the B3 hit differently: a slide of theirs says it likely came while Webb pointed elsewhere than at our flash.

## Methods
The guider takes an 8 × 8 pixel image of one star every 0.064 s. At the same time Webb's infrared instrument MIRI was observing another star: HD 20329 at the B3 flash, TOI-771 at the C6 flash. We looked for frames in which all pixels brighten, and for lasting image changes. Public mirror maps show which segment changed. A second AI agent, given only the two visits, repeated this.

## Results
| | B3 | C6 |
| --- | --- | --- |
| Flash, guider (UTC) | 2025-08-25 23:25:12.78 | 2026-08-02 22:22:01.39 |
| Flash, MIRI | 23:25:12.78 | 22:22:01.39 |
| Mirror maps | 25 and 29 August 2025 | 14 July and 4 August 2026 |
| Change of the segment (rms) | 61 to 67 nm | 52 to 55 nm |

A search not told the flash time puts each lasting change within 3 s of the flash. The new image stays until the visit ends, over 2.5 hours later. The MIRI spectra of HD 20329 change for good within 6 s of the B3 flash.

**By chance?** In 9,400 hours of guider data, 7 flashes are at least as bright as B3's and 3 or 4 like C6's, these two included. So 3.7 days hold one like B3's by chance in about 6% of cases, and 20.7 days one like C6's in 15 to 20%: the dates alone prove little. The lasting change at the flash carries the claim. In 829 hours of other visits we count seven clear ones. The two strongest are mirror tilts already reported for WASP-39 (Alderson et al. 2023) and K2-18 (Hu et al. 2025); the rest are less clear than ours. The odds that one falls within 3 s of a given flash by chance are below 1 in 40,000.

**Other explanations**

| Explanation | Verdict |
| --- | --- |
| Cosmic ray | no: all pixels light up, and MIRI sees the flash too |
| Afterglow in the detector | no: the change does not fade |
| The guide star itself | no for B3: another star's spectra change too; unlikely for C6: it changes within 3 s of the flash |
| A mirror tilt without a dent, as Zhou et al. saw with a flash | unlikely for B3, whose tilts are small; open for C6 |

## Limits
- **STScI disagrees with our B3 time.** Its December 2025 slide says of this hit: "Analysis indicates it likely occurred outside MAZ", the zone within 75° of Webb's direction of motion. At the B3 flash Webb pointed 13° from it, well inside. The slide does not say what the analysis rests on. We keep our time because the star's image changed for good at the flash and only B3 changed unusually between the maps. But it is an inference: 35 of the 89 hours between the maps have no guider data.
- **C6 is the weak half.** Our optical model says that tilts of C6 and B1, seen in the same maps, explain most of the image change. The dent could have come at another time: we read guider data for only 111 of the 496 hours between the maps (no second clear flash). At the C6 flash Webb pointed 115° from its direction of motion, where STScI finds dents far rarer than near that direction (Telfer et al. 2026, figure 21).
- Of the 12 brightest flashes, nine go with no unusual change of a segment, three of them about as bright as C6's. One more (28 February 2025) goes with a 19 nm change of C3; we do not claim it.
- Two planned tests did not support us. The MIRI images of TOI-771 show no clear step at the flash. Of all 102 clear flashes only these two match a dent; chance alone gives one.
- JWST's clock was 0.12 ± 0.06 s off when tested on a star (Shaw et al. 2025).

## For users of these data
HD 20329: the flash begins in MIRI integration 1322; the background peaks in 1323 and is near normal by about 1330. The spectra differ afterwards. TOI-771: the flash begins in integration 214, the background peaks in 215, and a small lasting change of the image may follow.
