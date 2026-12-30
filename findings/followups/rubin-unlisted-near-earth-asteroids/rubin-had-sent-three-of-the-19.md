---
parent: rubin-unlisted-near-earth-asteroids
id: rubin-had-sent-three-of-the-19
title: "All 19 orbits hold; three of the asteroids had already been sent in by Rubin, night by night"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "All 19 stay near-Earth asteroids in a second fit. NE01, NE11 and NE17 stand in the Minor Planet Center's file of isolated tracklets, sent by Rubin as single nights. By our reading 16 are on no list, and the links between nights are still missing there."
evidence:
  - label: Orbits, fitted again
    value: "Closest to the Sun at 0.51 to 1.18 au. Size of the orbit within 0.006 au of the page for 17; NE02 differs by 0.025 and NE03 by 0.015 (our errors there: 0.11 and 0.03)"
  - label: In the file already
    value: "331 of the page's 1,852 dots, by Rubin's own measurement numbers: NE01 (25 and 26 February), NE11 (25 and 26 February), NE17 (25 February)"
  - label: Status
    value: "All five tracks were still in the file, without a designation, on 30 December 2026 at 00:53 UTC"
  - label: Control
    value: "By time and place the same 331 dots are found. With all dots moved by two minutes, a day or 0.01 degrees: none"
  - label: Test on known answers
    value: "The page's three known asteroids come out with NASA's orbits, sizes within 0.001 au"
  - label: Data
    value: "Minor Planet Center: file of isolated tracklets (copy of 23 December 2026, 00:42 UTC) and its service Where are my observations. The page's own tables"
reproduce:
  command: python3 findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/recount.py
  data_inputs: "The attached tables and the page's own detections.csv are enough"
  files:
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/README.md
      label: Notes on the files, the sources and the limits
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/ask_mpc.py
      label: Asks the Minor Planet Center about Rubin's tracks (plain Python, one request)
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/mpc_tracks.csv
      label: "Its answer: Rubin's measurement numbers, day sent, status"
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/find_tracks.py
      label: Finds the page's dots in the public file by time and place (plain Python)
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/nights.csv
      label: "Night by night: dots on the page, dots in the file, all of Rubin's lines in the file"
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/refit.py
      label: Fits the 19 orbits (numpy, scipy, astropy)
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/orbits.csv
      label: The 19 orbits beside the page's
    - path: findings/followups/rubin-unlisted-near-earth-asteroids/code/rubin-had-sent-three-of-the-19/orbits-known.csv
      label: "The test: three known asteroids beside NASA's orbits"
---

All 19 orbits hold, and 16 of the asteroids stand on no list that the page or we looked at. Rubin itself had already sent the other three to the Minor Planet Center, as single nights that aren't joined there.

## What holds

We fitted an orbit to the page's dots of each asteroid with a program of our own, which gives NASA's orbits for the page's three known asteroids. All 19 stay near-Earth asteroids, closest to the Sun at 0.51 to 1.18 au (limit 1.3). For 17 the size of the orbit agrees with the page within 0.006 au. NE02 differs by 0.025 and NE03 by 0.015, both less than our errors (0.11 and 0.03), because two nights hardly fix an orbit's size.

## What we add

The page names one list that it didn't check: the Minor Planet Center's file of isolated tracklets, short tracks that fit no known object. We compared all 1,852 dots with it. 331 of them are there, with the same measurement numbers from Rubin as on the page:

| Asteroid | Night, 2026 | Track in the file | The page's dots in it | Sent |
|---|---|---|--:|---|
| NE01 | 25 February | RL00TxV | 67 of 67 | 10 April |
| NE01 | 26 February | RL00UPd | 37 of 37 | 10 April |
| NE11 | 25 February | RL00Tse | 83 of 100 | 10 April |
| NE11 | 26 February | RL00UKC | 59 of 70 | 10 April |
| NE17 | 25 February | RL00TZ2 | 85 of 104 | 27 February |

On 30 December all five were still there, without a designation. The page's single-night lead 104 is there, too (RL00TyX).

## What it means

The page itself says that Rubin may already have some of them. By our reading 16 are now on no list, though for 14 of these the file could hardly have told. For the other three, what the page adds is the link: its orbits join the two tracks of NE01 and the two of NE11, and tie NE17's track to the night before. The file doesn't have these links.

## What we can't show

- **For 14 of the 16 the file says almost nothing.** They were seen only on 23 and 24 February or 21 and 22 December, days with fewer than 50 of Rubin's measurements in it.
- **NE04 and NE15** were also seen on 25 February, when it holds 27,050. They aren't among them.
- **Tracks joined to an object leave the file.** Our copy is of 23 December.
- **Our fits use the page's dots.** They test the calculation, not the links between nights.

Made with AI agents. No journal has reviewed it.
