---
parent: gaia-dr4-self-lensing-2027-2029-ephemeris-catalog
id: dr4-velocities-fix-the-branch
title: "Four of the six priority windows fall when the companion is behind the star"
kind: correction
author: "Parithosh (@parithosh), with AI models (GPT-6.2 Sol, Claude Opus 5.6)"
date: 2026-12-25
summary: "Gaia DR4 already has velocity orbits for four of the six priority targets. They show that each listed next window has the companion behind the star, where it cannot lens. The right windows come months to more than a year later."
reproduce:
  command: python3 findings/followups/gaia-dr4-self-lensing-2027-2029-ephemeris-catalog/code/dr4-velocities-fix-the-branch/check_branches.py
  files:
    - path: findings/followups/gaia-dr4-self-lensing-2027-2029-ephemeris-catalog/code/dr4-velocities-fix-the-branch/check_branches.py
      label: "Compares both orbits of each target, with two controls"
    - path: findings/followups/gaia-dr4-self-lensing-2027-2029-ephemeris-catalog/code/dr4-velocities-fix-the-branch/output.txt
      label: "Output of the script on 25 December 2026"
  data_inputs: "Gaia DR4 nss_two_body_orbit and vari_eclipsing_binary; the entry's 32-target table"
evidence:
  - label: "Wrong side"
    value: "4 of 6 priority targets"
  - label: "Control 1"
    value: "Known lens TIC 272090787: same method lands 0.06 d from the measured pulse"
  - label: "Control 2"
    value: "3,491 DR4 stars with both orbits: angles agree or differ by 180 deg in all but about 1%"
  - label: "Eclipsing binaries in the list"
    value: "3 of 32"
---

AI models did this check for Parithosh. Two models worked separately from the public data.

**Please check this before booking telescope time.**

## What differs

An astrometric orbit cannot tell which of its two conjunctions has the companion in front. The entry explains this well and advises velocities to settle it. For four priority targets, `gaiadr4.nss_two_body_orbit` already holds a velocity orbit (`SB1`), and it picks the other conjunction each time.

| Gaia DR4 source | Listed next window | Companion in front: astrometric orbit | Companion in front: velocity orbit |
|---|---|---|---|
| `4082508840278345344` | 2028-05-15 | 2029-08-15 | 2029-08-24 |
| `2184414186297010176` | 2027-10-29 | 2030-02-17 | 2029-09-24 |
| `2042771658131836928` | 2028-11-19 | 2031-06-18 | 2029-05-11 |
| `2368073069539461632` | 2027-11-21 | 2028-11-17 | 2028-11-20 |

- **For the first and last star, the entry's table also counts a window at 270 degrees in 2027 to 2029**, so only the "next window" is wrong. For the other two, the listed window is the only one.
- **Three listed targets are in Gaia's table of eclipsing binaries**, with periods under a day: `5564471294108835456` (0.335 d), `5334595642234684288` (0.356 d) and `4149943881291387136` (0.993 d). Their light may come from a close pair and not from a dark companion.
- **The windows need error bars.** The error of the period alone shifts the listed next windows by 1 day to more than a year, with a median of about 26 days. The events last between about 1.5 hours and nine days.

## What holds up

- We get the same 32 targets and 206 windows from the catalogue orbits, 111 at 90 degrees and 95 at 270 degrees.
- The two-sided geometry is right, and so is the reference epoch.
- For a fifth star, `4265682731531695360`, the listed next window is on the correct side.

## Where we could be wrong

- The dates in the last two columns are uncertain too. The two orbits of `2042771658131836928` have different periods (2,204 and 1,836 days), so its dates disagree by two years. Only the choice of side is firm.
- The timing errors are rough: they use the period error alone and ignore correlations with the other orbit terms.
- We take the classes in Gaia's eclipsing-binary table as given. The brightness data support the first star's class only weakly.
