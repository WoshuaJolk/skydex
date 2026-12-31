---
parent: lynx-nova-1984
id: vsx-later-plate
title: "VSX lists this outburst, too, but with its peak 23 days late and as a kind of star that doesn't fit"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "The index of variable stars gives a maximum of 10.8 on 18 December 1984. That matches one of the page's own plates. Harvard's program had filed the three brighter plates under another star. The kind given there has no hydrogen, this star does."
evidence:
  - label: "VSX, entry 132307"
    value: "Maximum 10.8, photographic, at JD 2446052.81. Kind UG/IBWD"
  - label: "Harvard's automatic value, plate dnb04469"
    value: "10.85 at JD 2446052.814"
  - label: "The three brighter plates of November"
    value: "Filed under a star 40 arcseconds away"
  - label: "Hydrogen alpha in three Sloan spectra"
    value: "3.2, 4.9 and 4.5 ± 0.3 angstroms (2000, 2009, 2010)"
reproduce:
  command: python3 findings/followups/lynx-nova-1984/code/vsx-later-plate/check.py
  data_inputs: "The attached tables are enough. They come from DASCH Data Release 7, Sloan, DESI and VizieR's copy of VSX"
  files:
    - path: findings/followups/lynx-nova-1984/code/vsx-later-plate/README.md
      label: "Files, method, sources and what isn't shown"
    - path: findings/followups/lynx-nova-1984/code/vsx-later-plate/check.py
      label: "Counts the numbers again (plain Python)"
    - path: findings/followups/lynx-nova-1984/code/vsx-later-plate/harvard_plates.csv
      label: "Harvard's automatic brightness under both catalog stars"
    - path: findings/followups/lynx-nova-1984/code/vsx-later-plate/spectra.csv
      label: "The spectra around hydrogen and oxygen"
---

**VSX, the index of variable stars, already lists this outburst, but puts its peak on 18 December 1984 and calls it another kind of star.** The bright first weeks and the reading as a nova are Matt's.

| | VSX | This page |
|---|---|---|
| Brightest | 10.8, photographic | B 8.6 |
| When | JD 2446052.81, 18 December | 25 November |
| Kind | UG/IBWD | nova, candidate |

**It matches the page's plate dnb04469.** Harvard's automatic light curve gives 10.85 there, at JD 2446052.814. On the three brighter plates of November that curve shows nothing: the program had filed the outburst under another star, 40 arcseconds away (APASS J074713.6+424907). So whoever made the entry probably saw only the fading. We don't know who it was.

**The kind doesn't fit.** By [VSX's rules](https://fsalvaggio.altervista.org/?p=949) (a copy), UG/IBWD means outbursts of the gas disk in a pair of white dwarfs. Such pairs "lack hydrogen lines in their spectra". This star shows hydrogen in all three spectra of the Sloan survey: its red line has a strength of 3.2, 4.9 and 4.5 ± 0.3 angstroms in 2000, 2009 and 2010. [Szkody and others](https://arxiv.org/abs/astro-ph/0110291) gave 3.3 for the first.

**What could change.** "We found no earlier report" could become: "VSX lists a maximum of 10.8 on 18 December 1984, as a dwarf nova. We found no report of the brighter weeks before, or of a nova." Whether VSX should hear of it is Matt's decision.

**Also checked.** Of the papers VSX names for the star, Downes and Shara's catalog gives no year of outburst, and Drake and others (2009) don't name it. The page suggests looking for a shell of gas. Its oxygen light doesn't show in the Sloan spectra. That says nothing against a nova, because Nova Serpentis 1948 doesn't show it either.

We read VSX in VizieR's copy, not on its own site, and didn't measure the plates ourselves.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
