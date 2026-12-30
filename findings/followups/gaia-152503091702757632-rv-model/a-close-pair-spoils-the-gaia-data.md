---
parent: gaia-152503091702757632-rv-model
id: a-close-pair-spoils-the-gaia-data
title: "Gaia DR4 152503091702757632 looks like a close pair, and the raw spectra do not support its 129 km/s orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The measured position of this star depends on the scan direction of Gaia. That is the sign of two close stars. The raw spectra do not support the swing of 129 km/s either, so there is no evidence for a heavy hidden companion."
reproduce:
  command: cd findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/quad.py
      label: "Helper"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/getsp.py
      label: "Helper: Gaia spectra"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/both.py
      label: "Helper: joint fit"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/spec.py
      label: "Helper: reads the spectra"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/swing.py
      label: "Helper: orbit shape"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/swing2.py
      label: "Helper: one spectrum for all visits"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/scan.py
      label: "Position against scan angle"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/scan.txt
      label: "Its output"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/search.py
      label: "Search for other orbits"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/search.txt
      label: "Its output"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/sptest.py
      label: "Published orbit against the raw spectra"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/sptest.txt
      label: "Its output"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/sky.py
      label: "Wobble that the orbit needs"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/sky.txt
      label: "Its output"
    - path: findings/followups/gaia-152503091702757632-rv-model/code/a-close-pair-spoils-the-gaia-data/pts_f.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, epoch spectra, source and orbit tables"
plot:
  mode: scatter
  x_label: "Speed swing (km/s)"
  y_label: "Chi2 above the best fit, 20 raw spectra"
  series:
    - label: "All valid spectra at once"
      color: "#2855A7"
      style: line
      points:
        - [-160.0, 132.0]
        - [-144.0, 116.0]
        - [-128.0, 106.0]
        - [-112.0, 84.0]
        - [-96.0, 57.0]
        - [-80.0, 41.0]
        - [-64.0, 27.0]
        - [-48.0, 13.0]
        - [-32.0, 0.0]
        - [-16.0, 12.0]
        - [0.0, 22.0]
        - [16.0, 27.0]
        - [32.0, 37.0]
        - [48.0, 34.0]
        - [64.0, 31.0]
        - [80.0, 14.0]
        - [96.0, 14.0]
        - [112.0, 21.0]
        - [128.0, 19.0]
        - [144.0, 26.0]
        - [160.0, 40.0]
evidence:
  - label: "Position, one star"
    value: "chi2 1292 for 48 passes"
  - label: "With one scan-angle term"
    value: "chi2 172; shuffled angles 713 at best"
  - label: "Gaia scan-angle amplitude"
    value: "2.69; quiet comparison star 0.04"
  - label: "Swing in 20 raw spectra"
    value: "-30 km/s at best; Gaia lists 129"
  - label: "Planted swing of 129"
    value: "Found 130, scatter 3"
  - label: "Heavy hidden companion"
    value: "No evidence"
---

Gaia lists a 20.6-day orbit for this star with a large speed swing of 129 km/s. That would mean a hidden companion of more than 5 suns. The entry showed that a ground spectrum from 2015 does not fit this orbit. It left the cause open. We looked for the cause in the raw Gaia data.

## Findings

**The star is most likely two close stars that Gaia half separates.** Its measured position depends on the direction in which Gaia scans it.

| Model for 48 position measurements | Chi2 |
| --- | ---: |
| One star | 1292 |
| One star plus a term with 3 times the scan angle | 172 |
| Same, plus a term with 5 times the scan angle | 120 |
| Best of 300 tries with shuffled angles, 3 terms | 713 |

A single star shows no such pattern. A pair closer than Gaia can separate does. Gaia's own fit quality also changes strongly with the scan direction: `ipd_gof_harmonic_amplitude` is 2.69. The other star that we tested has 0.04.

**The raw spectra do not support the swing of 129 km/s.** We fitted all 20 valid spectra at once, with the published period and shape.

- The best swing is −30 km/s. A swing of 129 km/s fits worse than that by 14 in chi2.
- A planted swing of 129 km/s came back as 130, with a scatter of 3.
- With all 22 spectra, the published swing fits worse than a constant speed by 30.

**So the orbit gives no evidence for a heavy hidden companion.** This agrees with the entry. Gaia's orbit uses only 13 of the 22 visits.

## How we did it

- We used the raw Gaia passes and fitted position, motion and parallax. Then we added terms that depend on the scan angle.
- We fitted one smooth spectrum to the untouched pixels of all visits, each visit moved by its own speed.

## Controls

- **Shuffled scan angles.** None of 300 tries came near the real result: 713 at best, against 114 with the same terms.
- **A real orbit instead.** Free orbits of 183, 92 and 32 days reach a chi2 of 134 to 200. The first two need an extreme shape, an eccentricity of 0.93, and 183 days is half a year. This is a known sign of a scan-angle effect.
- **A second star.** The same test on Gaia DR4 3427396997566485504 shows no scan-angle effect: 74 without the terms and 65 with them.
- **Planted zero swing.** It came back as 0 with a scatter of 3 km/s.

## Limits

- We did not measure the distance between the two stars or their brightness.
- We cannot say how the pair makes the false speeds. A second star shifts the light in Gaia's spectrograph and adds its own lines. Both can happen.
- Gaia's listed speeds do vary too much for a constant: chi2 342 for 20 visits. Scan-angle terms lower this to 123 with 5 numbers for 19 visits. That helps, but it does not explain everything.
- The positions cannot test the 20.6-day orbit itself. The scan-angle effect is larger than the wobble that the orbit needs (0.24 mas).

## Next steps

- One image with adaptive optics or speckle imaging could show the two stars.
- Orbits from Gaia speeds should be checked against `ipd_gof_harmonic_amplitude` before a heavy companion is claimed.
