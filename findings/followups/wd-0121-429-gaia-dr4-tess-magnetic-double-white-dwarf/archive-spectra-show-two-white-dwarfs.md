---
parent: wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf
id: archive-spectra-show-two-white-dwarfs
title: "Archive spectra from the VLT show the lines of two white dwarfs"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry asked for spectra on two nights at opposite ends of the 12.6-day orbit. They exist. On 27 October 2025 the hydrogen line is split in two, on 19 October it is one deeper line. SOAR data of 2011 show the same. The companion is a second white dwarf."
reproduce:
  command: cd findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/fetch.sh
      label: "Fetches the raw frames"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/run.sh
      label: "Runs every test"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/list.py
      label: "Lists the raw frames in both archives"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/reduce.py
      label: "SOAR frames to spectra"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/reduce.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/frames_ha.csv
      label: "SOAR exposures"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/tell.py
      label: "Air lines, SOAR"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/tell.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/spin.py
      label: "Speeds per exposure and spin, SOAR"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/spin.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/speeds.csv
      label: "SOAR speeds"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/vlt.py
      label: "VLT frames to spectra"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/vlt.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/vlt_frames.csv
      label: "VLT exposures"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/vltv.py
      label: "Air lines and speeds, VLT"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/vltv.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/vlt_v.csv
      label: "VLT speeds"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/stack.py
      label: "Mean line of each night"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/two.py
      label: "Night phases and errors, first two-star fit"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/two.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/variants.py
      label: "Two-star fits with several line shapes"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/variants.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/checks.py
      label: "Beams, halves, spin quarters, speeds held"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/checks.txt
      label: "Its output"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/pts_a.csv
      label: "Line of 8 Oct 2024"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/pts_b.csv
      label: "Line of 19 Oct 2025"
    - path: findings/followups/wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf/code/archive-spectra-show-two-white-dwarfs/pts_c.csv
      label: "Line of 27 Oct 2025"
  data_inputs: "VLT/FORS2 raw frames of programmes 114.2713 and 116.2921 (ESO archive); SOAR/Goodman raw frames of programme 2011B-0100 and of 13 November 2011 (NOIRLab archive); Gaia DR4 orbit as given in the entry"
plot:
  mode: scatter
  x_label: "Speed from the hydrogen line H-alpha (km/s)"
  y_label: "Light (1 = no line)"
  series:
    - label: "8 Oct 2024, orbit phase 0.11"
      color: "#0F766E"
      style: line
      points:
        - [-655.0, 0.9716]
        - [-625.0, 0.9711]
        - [-595.0, 0.971]
        - [-565.0, 0.9741]
        - [-535.0, 0.9644]
        - [-505.0, 0.9629]
        - [-475.0, 0.9595]
        - [-445.0, 0.9588]
        - [-415.0, 0.952]
        - [-385.0, 0.9446]
        - [-355.0, 0.9399]
        - [-325.0, 0.9316]
        - [-295.0, 0.9253]
        - [-265.0, 0.9118]
        - [-235.0, 0.9]
        - [-205.0, 0.8786]
        - [-175.0, 0.8596]
        - [-145.0, 0.8373]
        - [-115.0, 0.814]
        - [-85.0, 0.801]
        - [-55.0, 0.7989]
        - [-25.0, 0.8113]
        - [5.0, 0.8361]
        - [35.0, 0.871]
        - [65.0, 0.893]
        - [95.0, 0.9109]
        - [125.0, 0.922]
        - [155.0, 0.9294]
        - [185.0, 0.9396]
        - [215.0, 0.949]
        - [245.0, 0.9581]
        - [275.0, 0.9535]
        - [305.0, 0.9561]
        - [335.0, 0.9634]
        - [365.0, 0.9638]
        - [395.0, 0.9716]
        - [425.0, 0.9743]
        - [455.0, 0.9676]
        - [485.0, 0.9769]
        - [515.0, 0.9762]
        - [545.0, 0.9763]
        - [575.0, 0.9859]
        - [605.0, 0.988]
        - [635.0, 0.9907]
    - label: "19 Oct 2025, phase 0.90"
      color: "#2855A7"
      style: line
      points:
        - [-655.0, 0.9742]
        - [-625.0, 0.9756]
        - [-595.0, 0.9771]
        - [-565.0, 0.9701]
        - [-535.0, 0.9676]
        - [-505.0, 0.9656]
        - [-475.0, 0.9606]
        - [-445.0, 0.9608]
        - [-415.0, 0.9538]
        - [-385.0, 0.9476]
        - [-355.0, 0.9429]
        - [-325.0, 0.9368]
        - [-295.0, 0.9239]
        - [-265.0, 0.9177]
        - [-235.0, 0.9013]
        - [-205.0, 0.8767]
        - [-175.0, 0.8489]
        - [-145.0, 0.8317]
        - [-115.0, 0.8122]
        - [-85.0, 0.7971]
        - [-55.0, 0.8059]
        - [-25.0, 0.8183]
        - [5.0, 0.8491]
        - [35.0, 0.871]
        - [65.0, 0.9]
        - [95.0, 0.9126]
        - [125.0, 0.9248]
        - [155.0, 0.9331]
        - [185.0, 0.9375]
        - [215.0, 0.9472]
        - [245.0, 0.9555]
        - [275.0, 0.9634]
        - [305.0, 0.9651]
        - [335.0, 0.9676]
        - [365.0, 0.9687]
        - [395.0, 0.9707]
        - [425.0, 0.977]
        - [455.0, 0.9786]
        - [485.0, 0.973]
        - [515.0, 0.9785]
        - [545.0, 0.9805]
        - [575.0, 0.9779]
        - [605.0, 0.9875]
        - [635.0, 0.9864]
    - label: "27 Oct 2025, phase 0.55"
      color: "#C2410C"
      style: line
      points:
        - [-655.0, 0.9758]
        - [-625.0, 0.9795]
        - [-595.0, 0.9728]
        - [-565.0, 0.9687]
        - [-535.0, 0.9678]
        - [-505.0, 0.9644]
        - [-475.0, 0.9587]
        - [-445.0, 0.9553]
        - [-415.0, 0.9555]
        - [-385.0, 0.9459]
        - [-355.0, 0.9376]
        - [-325.0, 0.929]
        - [-295.0, 0.9181]
        - [-265.0, 0.9033]
        - [-235.0, 0.8822]
        - [-205.0, 0.8568]
        - [-175.0, 0.8399]
        - [-145.0, 0.8336]
        - [-115.0, 0.828]
        - [-85.0, 0.8457]
        - [-55.0, 0.8601]
        - [-25.0, 0.8712]
        - [5.0, 0.8765]
        - [35.0, 0.8833]
        - [65.0, 0.8952]
        - [95.0, 0.8954]
        - [125.0, 0.9132]
        - [155.0, 0.9143]
        - [185.0, 0.9274]
        - [215.0, 0.9375]
        - [245.0, 0.9456]
        - [275.0, 0.9497]
        - [305.0, 0.954]
        - [335.0, 0.9589]
        - [365.0, 0.9629]
        - [395.0, 0.9627]
        - [425.0, 0.9747]
        - [455.0, 0.969]
        - [485.0, 0.974]
        - [515.0, 0.9752]
        - [545.0, 0.9771]
        - [575.0, 0.9813]
        - [605.0, 0.9855]
        - [635.0, 0.9875]
evidence:
  - label: "Hydrogen line at one end of the orbit (3 nights)"
    value: "one line; VLT centre depth 19.7 and 19.5%"
  - label: "At the other end (2 nights)"
    value: "two lines; VLT centre depth 14.5%"
  - label: "Fit with no motion, VLT nights"
    value: "chi2 1559"
  - label: "Speeds of the entry (30 km/s each), clock of Gaia"
    value: "chi2 499"
  - label: "Dark brown dwarf (1.9 km/s)"
    value: "chi2 1499, ruled out"
  - label: "Masses"
    value: "not measured; the speeds depend on the line shape"
---

## Findings

**The entry is right: WD 0121-429 is a pair of white dwarfs.** The entry finds an orbit of 12.6 days in Gaia data and argues that the companion is a second white dwarf, not a dark brown dwarf. It asks for spectra on two nights at opposite ends of the orbit as the deciding test. Such spectra already exist in public archives. We found five nights and reduced the raw frames.

**On one side of the orbit the hydrogen line is split in two.** The table shows the central part of the H-alpha line.

| Night | Telescope | Orbit phase (Gaia clock) | The line |
|---|---|---|---|
| 8 Oct 2024 | VLT | 0.11 | one line, 19.7% deep |
| 19 Oct 2025 | VLT | 0.90 | one line, 19.5% deep |
| **27 Oct 2025** | VLT | **0.55** | **two lines, 14.5% deep at the old centre** |
| 6 Nov 2011 | SOAR | 0.94 | one line |
| **13 Nov 2011** | SOAR | **0.52** | **broader, with a shoulder on the red side** |

Phase 0 and phase 0.5 are the two ends of the orbit. Near phase 0 the two stars' lines fall on top of each other. Near phase 0.5 they move apart. Both stars show hydrogen, so both are white dwarfs, and both give a good share of the light.

**The entry's own numbers predict this.** We held the clock of Gaia and the speeds fixed, and fitted only the line shapes to the three VLT nights.

| Speed of the two stars | chi2 (about 220 independent points) |
|---|---|
| No motion | 1559 |
| White dwarf with a dark brown dwarf (1.9 km/s) | 1499 |
| **Two white dwarfs, 30 km/s each (entry)** | **499** |
| Best fit, speeds free | 365 |

The dark brown dwarf is ruled out. The clock also holds: the 2011 and the 2025 nights are 14 years apart and show the same pattern.

**We cannot give the masses yet.** The best fits want higher speeds than the entry. In seven of eight line shapes the star with the narrow line has 47 to 51 km/s and the other 62 to 99. The eighth gives 28 and 82. Taken at face value, that needs a total mass of 1.4 suns or more, and an orbit that we see almost from the side. Gaia says that the orbit is tilted by 37 to 43 degrees. We think that our line shapes are too simple. One star is magnetic, and its line changes as it spins.

## How we did it

**VLT.** 60 exposures with FORS2 and the red 1200R grism, each with two beams. **SOAR.** 9 exposures on 6 November and 28 on 13 November 2011, with the same grating and slit. The lamp lines fit to 0.5 to 0.8 km/s.

**Zero point.** A star that is not centred in the slit gets a false speed. So we used lines that the Earth's air puts into the light of the star itself (6867 to 6944 Å). For the VLT we corrected each spectrum with them. For SOAR the two nights agree to about 2 km/s.

**A simple check with one line.** If we fit only one line, it still moves: −24 ± 3 km/s from 19 to 27 October 2025 (VLT), and −38 ± 7 km/s from 6 to 13 November 2011 (SOAR). These numbers are smaller than the real motion, because the two stars move in opposite directions.

## Controls

**Is it the spin of the magnetic star?** The star turns once in 12.7 minutes, and this changes the line a little. Each night covers about four to six turns. On 27 October 2025 the depth at the old centre is 13.5 to 15.6% in every quarter of the spin. On 19 October it is 18.9 to 20.4%. The two ranges do not touch.

**Is it a fault in the data?** The two beams of the VLT agree (14.4 and 14.6% on 27 October). So do the first and the second half of the night (14.4 and 14.6%).

**One star with a moving line?** This fits much worse than two lines: chi2 1322 against 355 for the VLT, and 516 against 442 for SOAR.

## Limits

- All nights are close to one of the two ends of the orbit. So we test the clock and the motion, not the full speed curve.
- The spectra alone do not prove the period of 12.6 days. It comes from Gaia, and all five nights agree with it.
- The two-star fit is not perfect (chi2 of 355 for about 220 points). The speeds change with the line shape.
- We did not test the entry's light travel time from TESS.

## Next steps

- Spectra at phases 0.25 and 0.75, where both stars move sideways, would fix the position of each line and then the speeds.
- A model with the magnetic field of the star would give both masses. The VLT data were taken to measure polarization, so they can also show which star is magnetic.
