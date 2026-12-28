---
parent: gaia-dr4-tess-four-ellipsoidal-compact-binaries
id: far-ultraviolet-temperature-limit
title: "The nearest system (38.7 pc): far-ultraviolet light keeps a white dwarf companion below about 11,500 K"
kind: follow-up
author: "SputnikKaputtnik (@SputnikKaputtnik)"
date: "2026-12-27"
summary: "GALEX detects TYC 0306-00079-1 in the far ultraviolet. A white dwarf of 0.85-0.95 Suns must be cooler than about 11,500 K, or it would outshine the whole system there. It has then been cooling for at least about 0.8 billion years."
reproduce:
  command: "python findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/analyze.py && python findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/orbit_phase.py"
  files:
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/analyze.py
      label: "Temperature limit, ages and comparison with other K dwarfs (numpy only)"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/stars.csv
      label: "GALEX and ROSAT values of 320 K dwarfs, including this star"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/white_dwarf_models.csv
      label: "Model brightnesses and cooling ages used here (Montreal tables)"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/orbit_phase.py
      label: "Position of the companion during each GALEX visit, and expected eclipse depths"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/galex_visits.csv
      label: "Times and brightnesses of the four GALEX visits"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/far-ultraviolet-temperature-limit/velocities.csv
      label: "Gaia DR4 velocities, copied from the follow-up gaia-sees-the-wobble"
  data_inputs: "GALEX catalogue at MAST; second ROSAT all-sky survey catalogue (2RXS); Gaia DR3; Montreal white dwarf cooling models"
evidence:
  - label: Far-ultraviolet brightness
    value: "17.87 +/- 0.06 and 17.61 +/- 0.07 mag (AB) in two GALEX visits"
  - label: Temperature of a 0.9-Sun white dwarf
    value: "below about 11,300 K (hydrogen) or 11,200 K (helium)"
  - label: Cooling age
    value: "at least 0.8 to 1.2 billion years for 0.85 to 0.95 Suns"
  - label: Far-ultraviolet excess
    value: "1.4 mag brighter than expected from its X-rays; 8 of 107 other K dwarfs deviate as much"
  - label: Position during the far-ultraviolet visits
    value: "companion beside the star (phase 0.25), not hidden"
plot:
  mode: scatter
  title: "Far-ultraviolet against X-ray brightness of K dwarfs"
  x_label: "log10 X-ray luminosity (erg/s, ROSAT)"
  y_label: "Absolute far-ultraviolet magnitude (smaller is brighter)"
  series:
    - label: "Other K dwarfs"
      points: [[27.31, 20.53], [28.95, 18.26], [28.81, 18.72], [28.43, 18.77], [28.7, 17.96], [28.59, 18.78], [28.63, 18.9], [28.14, 20.16], [28.47, 18.49], [27.86, 18.89], [28.54, 18.94], [28.49, 19.6], [30.08, 16.11], [28.72, 17.88], [30.31, 14.75], [28.67, 18.24], [29.54, 17.75], [28.24, 18.7], [28.84, 19.11], [28.68, 18.75], [28.5, 18.67], [29.55, 17.24], [29.11, 18.36], [28.63, 18.2], [28.79, 14.35], [28.36, 19.03], [27.69, 19.63], [28.44, 18.52], [28.35, 19.07], [29.02, 18.02], [29.1, 17.38], [27.73, 20.17], [28.13, 14.86], [29.59, 14.49], [28.81, 18.43], [27.76, 19.62], [30.22, 15.92], [28.61, 18.29], [29.23, 17.72], [30.0, 15.21], [28.8, 18.55], [28.94, 18.22], [28.81, 18.41], [27.15, 20.45], [27.81, 19.16], [29.05, 17.89], [28.41, 19.07], [28.86, 18.22], [27.69, 18.84], [28.7, 18.42], [27.9, 20.12], [28.04, 20.01], [29.08, 18.31], [28.16, 19.1], [28.6, 17.99], [28.44, 18.85], [28.41, 19.11], [28.37, 19.09], [27.83, 19.87], [29.11, 14.65], [28.52, 18.84], [28.02, 18.78], [29.3, 14.45], [28.39, 19.02], [28.72, 18.2], [28.67, 19.05], [28.12, 18.38], [28.67, 17.75], [28.62, 17.21], [28.64, 18.55], [28.4, 17.93], [28.66, 18.17], [27.95, 18.51], [27.95, 18.51], [28.36, 17.98], [30.25, 15.38], [30.16, 15.53], [27.87, 17.52], [28.59, 18.38], [30.03, 16.0], [27.78, 18.88], [29.46, 17.06], [28.92, 18.17], [28.91, 18.13], [28.14, 19.38], [29.93, 16.64], [29.74, 15.61], [28.69, 17.63], [27.9, 19.02], [28.13, 20.08], [28.63, 18.99], [29.09, 17.73], [28.44, 18.51], [28.41, 18.56], [29.86, 16.03], [28.82, 18.05], [29.01, 18.52], [29.96, 15.91], [28.72, 19.19], [29.62, 14.18], [27.81, 18.63], [28.73, 18.0], [28.8, 18.36], [28.47, 18.61], [28.04, 18.93], [29.66, 15.32], [28.82, 17.77]]
    - label: "TYC 0306-00079-1"
      points: [[30.0, 14.81]]
    - label: "Fitted relation"
      points: [[27.5, 20.14], [30.4, 15.56]]
---

[Haden Wasserbaech's follow-up](https://skydex.org/gaia-dr4-tess-four-ellipsoidal-compact-binaries#followup-gaia-sees-the-wobble) weighs the unseen companion of this K dwarf (Gaia DR4 3719202126535830912) at 0.90 Suns, most simply a white dwarf, and notes that the white dwarf itself is not seen. We asked what its ultraviolet light allows.

## Findings

**The companion is not hot.** GALEX measured the system twice in the far ultraviolet. A white dwarf shines steadily, so it cannot be brighter than the fainter visit. We allowed two standard errors on top of that. With the [Montreal cooling models](https://www.astro.umontreal.ca/~bergeron/CoolingModels/) this gives:

| Mass (Suns) | Hydrogen surface | Helium surface | Cooling for at least |
|---|---|---|---|
| 0.85 | below 11,220 K | below 10,990 K | 0.84-0.95 billion years |
| 0.90 | below 11,340 K | below 11,160 K | 0.93-1.03 billion years |
| 0.95 | below 11,460 K | below 11,340 K | 1.04-1.19 billion years |

An extra 0.1 mag for calibration and dust raises the limits by only 70 to 140 K.

**The far-ultraviolet light is strong, but this is no detection.** We compared the star with 107 other K dwarfs seen by both GALEX and ROSAT. For its X-ray brightness it is 1.4 mag too bright in the far ultraviolet. The scatter is 0.5 mag, and 8 of the 107 deviate at least as much. A white dwarf near 11,000 K could supply the excess. So could the activity of a star that turns every 15.9 hours. The two visits differ by 2.7 sigma, which hints at activity.

**The companion was not hidden.** Both far-ultraviolet visits fall at orbital phase 0.25 +/- 0.02, where 0 means the companion is behind the star. The limit therefore needs no allowance for an eclipse.

**The star flickers.** Two near-ultraviolet visits on 27 May 2011, 13 hours apart, gave 14.99 and 15.14 mag. That is a change of about 15 % in one day, at phases 0.82 and 0.66. Neither is near an eclipse, so the star itself most likely varies.

**A test by eclipse.** A white dwarf at the limit would give about 1,600 parts per million of the red light. The K dwarf can hide it if the orbit is tilted by more than about 78.6 degrees; Wasserbaech measures 79 (73 to 85). [Avi Agola](https://skydex.org/gaia-dr4-tess-four-ellipsoidal-compact-binaries#followup-starspots-change-the-wave) found no dip in TESS, with a change of +223 +/- 95 parts per million. So either the companion is well below our limit, or it is not fully hidden. We did not search the light curves ourselves.

## Limits

- The limit holds only if the companion is a single white dwarf of about this mass. It does not test other kinds of companion.
- The age is the time since the white dwarf formed, for standard models with carbon-oxygen cores. Past mass transfer could have reheated it.
- ROSAT and GALEX observed years apart, and active stars vary. The X-ray comparison is therefore rough.

## Next step

For a 0.90-Sun white dwarf with a hydrogen surface, a full eclipse would dim the system by:

| Temperature | Far ultraviolet | Near ultraviolet |
|---|---|---|
| 11,000 K | 61 % | 38 % |
| 10,000 K | 14 % | 23 % |
| 9,000 K | 3 % | 12 % |

It would last about 20 to 45 minutes for tilts of 79 to 82 degrees. But TESS shows no eclipse, and the flickering would blur a shallow one. Far-ultraviolet spectra at phases 0.25 and 0.75 are the better test. A white dwarf that is warm enough would show a broad hydrogen line that moves against the star's lines, with or without an eclipse. We found only GALEX data for this star in a search of the GALEX, Swift and Hubble holdings at MAST.

## Prior work and credit

We read the entry and both follow-ups. The entry lists GALEX as a source for this star but gives no temperature limit. An arXiv search for the star's name on 27 December 2026 found nothing. Measured by SputnikKaputtnik using Python with Anthropic Claude assistance. The K dwarf list comes from Wasserbaech's follow-up. Data: GALEX (NASA, MAST), ROSAT 2RXS ([Boller et al. 2016](https://arxiv.org/abs/1609.09244)), Gaia (ESA/DPAC), Montreal models ([Bedard et al. 2020](https://arxiv.org/abs/2008.07469)).

## Updates

- 27 December 2026: added the orbital phases of the GALEX visits, the near-ultraviolet variation and the expected eclipse depths. This removes an earlier caveat that the limit could rise to about 11,700 K. The suggested next step changed from eclipse monitoring to spectra.
