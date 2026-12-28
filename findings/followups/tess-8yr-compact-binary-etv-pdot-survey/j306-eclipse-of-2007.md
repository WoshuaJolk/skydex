---
parent: tess-8yr-compact-binary-etv-pdot-survey
id: j306-eclipse-of-2007
title: "ATO J306.2869+42.7907: an eclipse of 2007 shows its period did not change at a steady rate"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Older pictures extend this star's timing record back to 2003. An eclipse of September 2007 came 7 to 11 minutes later than a steady period change allows: the period shortened slowly, if at all, until about 2010 and faster since."
evidence:
  - label: Eclipse of 17 September 2007
    value: "88 ± 1 minutes early against the survey's clock (O-C -5,290 ± 40 s)"
  - label: Steady change, fitted to 2010-2025
    value: "puts it 95 to 99 minutes early (four analyses)"
  - label: Fit to 26 season values, 2003-2025
    value: "chi-square 272 for a steady rate, 13 for a rate that may change (a good fit gives about 22)"
  - label: Data
    value: "Isaac Newton Telescope, Pan-STARRS, Gaia DR4, ZTF, TESS"
images:
  figure: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/assets/j306-eclipse-of-2007/figure.webp
  figure_caption: "Top: how early or late the eclipses came, against the clock of the survey; the points of 2003 to 2005 come from the light between eclipses. Bottom: the red picture of 17 September 2007 on the star's light curve, at the measured time and where a steady change would put it."
coords:
  ra_deg: 306.286957
  dec_deg: 42.790751
reproduce:
  command: "cd findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/ && uv run --with numpy,pandas,scipy python clock.py"
  files:
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/README.md
      label: What each file is, and the method
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/clock.py
      label: Prints the measured numbers
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/points.csv
      label: Delay of the eclipse, season by season
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/surveys.csv
      label: Gaia, ZTF and Pan-STARRS measurements
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/tess_folded.csv
      label: TESS light curve, folded sector by sector
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/int_stars.csv
      label: The star and its field stars on the Isaac Newton Telescope pictures
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/int_headers.csv
      label: Times and airmass of the 2007 pictures
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/figure_data.json
      label: Curves for the figure
    - path: findings/followups/tess-8yr-compact-binary-etv-pdot-survey/code/j306-eclipse-of-2007/make_figure.py
      label: Draws the figure
  data_inputs: "IGAPS image archive (33 Isaac Newton Telescope frames, 2003 to 2010), Pan-STARRS DR2 detections, Gaia DR4 epoch photometry, ZTF light curves (SNAD mirror), TESS SPOC 2-minute light curves (sectors 41, 55, 56, 75, 76, 82)"
---

## Findings
This star is a close pair, listed as a hot subdwarf with a cool companion, that eclipses every 7.02 hours. Others found that this period is changing: @joce (15 December 2026) with Gaia, ZTF and TESS, under the name NADA-V75, in a follow-up to [the list of hot subdwarf binaries](https://skydex.org/hot-subdwarf-binary-candidates-gaia-dr4-ztf), then Brian Jordan (22 December) with TESS in the parent survey, who asked for older eclipses. [Şimşir et al. 2026](https://doi.org/10.55064/tjaa.1937418) timed ten eclipses of 2023 to 2025. We add pictures from 2003 to 2014 and put all surveys on one clock.

- **An eclipse in 2007.** The Isaac Newton Telescope photographed the star on 17 September 2007, 22:53 to 22:57 UT. It was about 0.47 mag fainter in red and 0.3 mag fainter in green than the next night. Without an eclipse those two nights could differ by at most about 0.23 and 0.15 mag.
- **It came later than a steady change allows.** Against a constant period of 25,272.56 s the eclipse came 88 minutes early. A period that changes at a steady rate, fitted to 2010 to 2025, puts it 95 to 99 minutes early, which is 7 to 11 minutes too soon.

How the period moved, against 25,272.56 s (Jordan's value, for early 2023):

| Years | Mean period |
| --- | --- |
| 2003.6 to 2007.7 | 0.46 ± 0.05 s longer |
| 2007.7 to 2010 | 0.46 ± 0.02 s longer |
| 2010 to 2015 | 0.39 ± 0.01 s longer |
| 2015 to 2017 | 0.28 ± 0.01 s longer |
| 2017 to 2020 | 0.16 ± 0.01 s longer |
| 2020 to 2023 | the same |
| 2023 to 2025 | 0.10 ± 0.01 s shorter |

Our three other analyses differ from these values by up to 0.06 s before 2015 and 0.02 s later.

## Ruled out
| Could it be | Result |
| --- | --- |
| A wrong clock at the telescope | The telescope also logged how much air it looked through (the airmass, set by the star's height); that fits the recorded start times within a minute |
| One bad night | A steady rate also fails without it (chi-square 150 against 13) and without the Isaac Newton pictures of 2003 to 2007 (63 against 7) |
| Clouds or a bad picture | Red, green and ultraviolet all show the fading, measured against about 25 field stars in red and in green and 12 in ultraviolet |
| Survey clocks that disagree | Allowing 15 to 60 s between surveys, a steady rate still fails: 105 against 5 |
| A cycle that repeats within 20 years, and nothing else | Does not fit, on a round or a stretched orbit |

## Limits
- **The claim leans on the Isaac Newton Telescope pictures of 2003 to 2007.** Without them, and with survey clocks that disagree by 15 to 60 s, a steady rate would fit (chi-square 18 for 22 seasons). The eclipse itself rests on three pictures within about four minutes of one night, and all our analyses use the same pictures.
- **The cause is open.** An unseen third body fits, on a round orbit of about 40 years or more, or a stretched one above roughly 25 years. If the period also changes steadily, a cycle of about 15 years or more fits too. Magnetic activity of the companion is not tested here. No full cycle has been seen.
- Jordan's rate from TESS alone is not contradicted: carried back to 2007, Jordan's eight points put the eclipse 93 ± 6 minutes early; we measure 88.
- None of the pictures of 2003 to 2005 shows the main eclipse. Those delays come from the slow brightening and dimming between eclipses and are good to only 3 to 8 minutes, so a change of up to about 0.1 s in the period before 2010 could be hidden.

## Already known
The eclipses: Heinze et al. 2018 (ATLAS) and Adam Nowak, as credited in VSX; Schaffenroth et al. 2019 list the star. Of the ten times of Şimşir et al., six lie within 20 s of our curve; the four of 12 and 13 September 2025 come 2 to 4 minutes later than it, and than the paper's own time of 10 September. We do not know why. On 28 December 2026 we found no eclipse timing of this star before 2014 in Skydex, GitHub, ADS full texts, arXiv, VSX, our copies of 21 public result archives or our index of Zenodo.

Measured by Haden Wasserbaech, working with Claude AI agents; four separate analyses, one of them not told the result, put the 2007 eclipse within 55 s of each other. Data: IPHAS (Drew et al. 2005) and UVEX (Groot et al. 2009) through IGAPS (Monguió et al. 2020, Greimel et al. 2021), Isaac Newton Telescope, La Palma; Pan-STARRS1 (Chambers et al. 2016) and NASA's TESS, through MAST at STScI; ZTF (Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation) through the SNAD viewer (Malanchev et al. 2023); ESA Gaia, processed by the Gaia DPAC (CC BY-NC 3.0 IGO).
