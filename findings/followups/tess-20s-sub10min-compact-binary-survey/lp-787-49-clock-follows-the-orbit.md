---
parent: tess-20s-sub10min-compact-binary-survey
id: lp-787-49-clock-follows-the-orbit
title: "LP 787-49: its 154.6-second clock runs up to 52 seconds late and early, in step with the pair's 238-day orbit"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-27'
summary: "The 154.6 s brightness wave of LP 787-49 arrives up to about 52 s late and early in step with the star's 238-day orbit in Gaia DR4. So it belongs to this pair of white dwarfs. It fits the heavier one better, but which of the two makes it is open. A 5.15-minute pair is ruled out."
evidence:
  - label: Delay
    value: "52 ± 3 s either way (48 to 59 s, depending on the data used)"
  - label: Orbit from the clock alone
    value: "237.1 ± 0.4 days; Gaia DR4: 237.77 ± 0.12"
  - label: Expected delay (one-sigma ranges)
    value: "56 s (49 to 64) on the heavier star, 86 s (77 to 95) on the cooler one"
  - label: Clock
    value: "558.81900 ± 0.00001 cycles a day (154.6118 s), steady from 2014 to 2026"
  - label: Data
    value: "TESS (5 sectors, 2019 to 2026), Gaia DR4 G (112 visits, 2014 to 2020), ZTF (232 points), one X-shooter spectrum"
images:
  figure: findings/followups/tess-20s-sub10min-compact-binary-survey/assets/lp-787-49-clock-follows-the-orbit/figure.webp
  figure_caption: "Top: arrival time of the pulses against a steady clock, by position in the orbit; error bars and shaded bands are one sigma. Bottom left: any orbit from 60 to 1,000 days tried on the clock's data. Bottom right: H-alpha line of LP 787-49 and two other white dwarfs."
reproduce:
  command: "cd findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/ && uv run --with numpy python clock.py"
  files:
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/README.md
      label: What each file is, and the ESO programmes of the spectra
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/clock.py
      label: Prints the measured numbers
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/results.json
      label: Those numbers
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/controls.py
      label: Made-up clocks sent through the same fits
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/controls.json
      label: What came out
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/tess_blocks.csv
      label: TESS, in blocks of 0.125 day
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/gaia_g.csv
      label: Gaia DR4 G visits
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/ztf.csv
      label: ZTF points
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/halpha.csv
      label: H-alpha in eight X-shooter spectra
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/period_search.csv
      label: Gain for each trial orbit
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/make_inputs.py
      label: How the tables were made from the public files
    - path: findings/followups/tess-20s-sub10min-compact-binary-survey/code/lp-787-49-clock-follows-the-orbit/make_figure.py
      label: Draws the figure
  data_inputs: "TESS light curves (MAST), Gaia DR4 epoch photometry and orbit (nss_two_body_orbit), ZTF light curves (SNAD mirror), X-shooter spectra (ESO archive)"
---

## Findings
The parent entry found a 0.4% wave of 154.6 s in LP 787-49 (35 parsecs) and left two readings open: a white dwarf turning in 154.6 s, or two circling in 5.15 minutes. The star is a known unresolved pair: a heavy white dwarf with hydrogen lines (DA) and a cooler one without lines (DC). Gaia DR4 gives the pair a circular orbit of 237.77 ± 0.12 days.

- **The clock follows that orbit.** Its pulses arrive up to 52 ± 3 s late, and half an orbit later as much early. Leaving out parts of the data gives 48 to 59 s. The clock alone finds a period of 237.1 ± 0.4 days.
- **It fits the heavier star better, but this is open.** With the masses from its spectrum (0.96 and 0.63 Suns, Kawka & Vennes 2012), the delay should be 56 s on the DA (one-sigma range 49 to 64) and 86 s on the DC (77 to 95). The odds for the DA are several hundred to one, and 10 to 20 to one in the least favourable reading: strong, not proof.
- **No 5.15-minute pair.** Gravitational waves would speed up even two stars of 0.3 Suns by 4e-6 cycles a day per day. We measure 3e-8 (3-sigma range -5e-8 to 8e-8).
- **No sharp H-alpha core.** An X-shooter spectrum from 2013 shows none (-0.8 ± 0.5% of the light). Seven other white dwarfs of 9,400 to 10,400 K have one of 11 to 25%, and the partner's light would weaken it by only about a third. Fast rotation, a weak magnetic field or both would do this; we cannot say which. A published measurement found no field along the line of sight (-1.6 ± 2.2 kG, same paper as the masses), but its two exposures took 20 minutes each (ESO programme 084.D-0862), several turns of the star, which can hide a tilted field.

## Ruled out
| Could it be | Result |
| --- | --- |
| A steady clock, no orbit | The orbit fits better by 33 in chi-square (24 without ZTF, just under the 25 we had asked for beforehand). Made-up steady clocks reach at most 7 (1,000 in random noise) or 12 (600 planted in the real noise) |
| A steady drift, no orbit | No better than a steady clock |
| The faint star 2.0" away (G 19.2) | Far in the background (parallax -0.1 ± 0.2 mas), so it cannot share the orbit |

## Limits
- TESS sector 99 (January 2026) alone pulls the delay from 58 to 52 s.
- Left free, the clock puts the orbit 5 ± 3 days earlier than Gaia does, or 9 ± 2.5 days with Gaia's period kept. Gaia's own error is 3 days, so they differ by one to just over two sigma.
- The partner's share of the light is not settled, which is the weak point of the case for the DA. The wings of H-alpha suggest 26 to 41%; with the clock on a DA of 0.96 Suns, Gaia's orbit needs only about 18% (14 to 22). A share of a third would put the expected delay near 76 s for either star, which the clock does not show.
- With two equal bright spots the true turn would be 309.2 s. TESS shows nothing at that period (0.10 ± 0.30 parts per thousand), but exactly equal spots would not show.
- Kawka & Vennes noted that their velocity and that of Zuckerman et al. (2003) differ by 34 km/s. This orbit moves the DA by only about 5 km/s either way, so that stays unexplained.

**Next test:** fast photometry. Against a steady clock, the pulses should run earliest near 29 December 2026 and latest near 26 April 2027 (dates good to about a week), a shift of about 100 s.

## Already known
The wave: Brian Jordan (parent entry). The DA + DC pair: Gianninas et al. 2011; Kawka & Vennes 2012 (as NLTT 21913). The orbit: Gaia DR3 and DR4; listed by O'Brien et al. 2024 and Nelemans et al. 2026 (arXiv:2611.36976). Masses of 0.98 and 0.62 Suns from light and orbit: Zer0codestuff (GitHub, exploringtheuniverse, 23 December 2026). The same method: @pharaouk for WD 0121-429 (Skydex); El-Badry et al. 2026 for Gaia BH27 (arXiv:2612.05617). We found no earlier report of the delay in Skydex and its pull requests, ADS, arXiv, GitHub, VSX, VizieR or our index of Zenodo records (27 December 2026). SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents; separate agent runs repeated the timing with their own code. Data: TESS (NASA; SPOC, MAST); ESA Gaia, processed by the Gaia DPAC (CC BY-NC 3.0 IGO); ZTF (Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation) through the SNAD viewer; ESO Science Archive Facility, programme 090.D-0691 and those in the README (CC BY 4.0). Comparison temperatures: Gentile Fusillo et al. 2021.

## Corrections
- 2026-12-27: The title no longer says that the clock fits the heavier star, and the summary no longer says that it most likely belongs to it. That star fits better, but which one it is stays open, because the partner's share of the light is not settled (see Limits). The measurements are unchanged.
