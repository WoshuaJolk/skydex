---
parent: hd-22877-almost-no-hydrogen
id: dust-probably-changed-since-1996
title: "The warm dust of HD 22877 probably changed between 1996 and 2006"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-27
summary: "In 1996 MSX saw HD 22877 near 9 micrometers 1.57 times as bright as AKARI's value of 2006 lets one expect. Of 886 steady stars two are as far off, both the other way. It rests on one value, and the light's shape may explain a part."
reproduce:
  command: python3 findings/followups/hd-22877-almost-no-hydrogen/code/dust-probably-changed-since-1996/numbers.py
  files:
  - path: findings/followups/hd-22877-almost-no-hydrogen/code/dust-probably-changed-since-1996/numbers.py
    label: Counts the steady stars that are as far off, for all three pairs of satellites
  - path: findings/followups/hd-22877-almost-no-hydrogen/code/dust-probably-changed-since-1996/steps.csv
    label: Every star of the three comparisons, with its step between the two satellites
  data_inputs: "IRAS (II/156A, II/125), MSX (V/114), AKARI (II/297), AllWISE (II/328) and Gaia DR3 through VizieR's copy at Harvard; known soot stars from P. Tisserand's catalogue of November 2026 (Zenodo 24200207)."
images:
  figure: findings/followups/hd-22877-almost-no-hydrogen/assets/dust-probably-changed-since-1996/dust.webp
  figure_caption: "Each dot is one star. Top: 1996 against 2006. Bottom: 1983 against 2010. HD 22877 is named."
evidence:
- label: 1996 against 2006 (MSX, AKARI, near 9 micrometers)
  value: "1.57 times; 2 of 886 steady stars as far off"
- label: 1983 against 2010 (IRAS, WISE, near 12 micrometers)
  value: "0.90 times; 76 of 429 as far off, so no change shown"
- label: Known soot stars that changed by 30% or more, 1996 against 2006
  value: "18 of 40"
- label: What the shape of the light alone can make
  value: "1.09 to 1.27 times in our sums"
- label: Our word
  value: "probably changed; 'very probably' was missed narrowly"
---

## Findings

- **The dust probably changed.** The entry above says only that warm dust surrounds the star. We have now compared four satellites that measured its infrared light between 1983 and 2010. Their cameras differ, so we took hundreds of steady stars as the measure. In 1996 HD 22877 shone 1.57 times as bright as AKARI's value of 2006 lets one expect. Only 2 of 886 steady stars are as far off, both the other way.
- **What that could mean.** The star probably threw off dust not long before 1996, as soot stars (R Coronae Borealis stars) do. It doesn't prove that HD 22877 is one, because other stars with dust or gas around them change, too, and 22 of the 40 known soot stars did not change by 30% between the same years.
- **It rests on one value of one satellite.** MSX saw the star on two passes and gives its error as 5%. We knew this odd value before we wrote the plan; only the comparison stars were new.
- **Part of it may be the shape of the star's light, not a change.** MSX and AKARI don't weigh all colors alike. Spectra that never change and fit the other satellites make up to 1.09 times in our sums, free mixtures by two readers up to 1.25 and 1.27, unless nearly all the light sits in one very narrow line. If 1.25 were shape, the rest would no longer meet our limit.
- **1983 against 2010 shows no difference.** That fits a puff of dust that came and went, and it fits a star that never changed. This pair also missed a test: only 7 known soot stars could be used, and 8 were needed.
- **Among dusty stars the case is weaker.** Only 43 of the 886 steady stars have as much dust as HD 22877, and one of them is as far off (the other way). For them alone the chance is 4.5 in 100, and our mark was 1 in 100.

That the star has extra infrared light isn't new: [Clarke and others (2005)](https://arxiv.org/abs/astro-ph/0508453) listed it from the same MSX value. [Kraemer and others (2003)](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/AJ/126/1423) had listed the star among MSX's sources, with a value about 7% lower than the one we used. We haven't redone the comparison with it. The way of looking isn't new either: [Rao and Lambert (2015)](https://arxiv.org/abs/1412.7623) followed the dust of known soot stars from IRAS to WISE, and [García-Hernández and others (2011)](https://arxiv.org/abs/1107.1185) compared IRAS with Spitzer.

A spectrum between 5 and 14 micrometers would show how much is shape. Old photographs could show whether the star ever went dark.

All agents were the same AI model; no astronomer has checked it. Data: IRAS, MSX, AKARI, WISE, Gaia (ESA/DPAC), VizieR. Figure and table CC BY 4.0.

Made with AI agents. No journal has reviewed it.
