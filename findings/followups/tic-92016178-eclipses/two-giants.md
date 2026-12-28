---
parent: tic-92016178-eclipses
id: two-giants
title: "The larger star is the carbon star, it has strong barium lines, and its partner is a giant too, not a white dwarf"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-26'
summary: "The larger, cooler giant carries the carbon bands and strong barium lines. Its partner is a smaller giant that gives 21% of the light, not the white dwarf that usually explains such barium. Where the barium came from is open."
evidence:
- label: Which star has the carbon
  value: 'The larger one (A). The bands move by -14 to -25 km/s between the two spectra (measured by Herron). A moves by about -24, B by +12 to +31'
- label: Barium line 4,934 Å
  value: '0.95 and 0.81 Å (2012, 2019). 80 normal giants: -0.02 to 0.19 Å'
- label: Light of star B
  value: '21.1% in Gaia G, lost while B is fully hidden'
- label: Orbit of the light centre
  value: '0.19 ± 0.02 mas. A dark partner would give about 0.3'
- label: Sizes
  value: 'A about 12 to 18, B about 5 to 7 times the Sun, for any speed of star B from 12 to 30 km/s'
- label: Light output of star A
  value: 'About 50 to 120 Suns. The faintest stars seen making their own barium in Shetye et al. (2021): 1,700'
images:
  figure: findings/followups/tic-92016178-eclipses/assets/two-giants/figure.webp
  figure_caption: 'Top left and middle: the two eclipses, all cycles folded on 390 days. The flat bottom on the left is star B fully hidden. ASAS-SN is corrected for a neighbour that gives 6% of its light; its low point at 70% is one noisy night. Top right: barium against carbon in this star and 230 comparison stars. Many carbon-13-rich (C-J) stars have lines as strong, but the carbon-13 band of this star is weak. Bottom: the three barium lines in this star, in 80 normal giants, and in three carbon stars with stronger carbon bands but no extra barium at 4,934 and 6,142 Å (medians). Vertical lines mark the barium wavelengths.'
reproduce:
  command: 'cd findings/followups/tic-92016178-eclipses/code/two-giants/ && uv run --with numpy,scipy python check.py'
  files:
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/README.md
    label: What each file is, where our analyses disagree, what was left out, acknowledgements
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/check.py
    label: Recomputes the numbers from the tables here
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/indices.csv
    label: Barium and carbon strengths of this star and 242 others
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/spectra.csv
    label: The star's two LAMOST spectra
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/line_stacks.csv
    label: Median spectra near the barium lines
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/brightness.csv
    label: Gaia, TESS, ZTF and ASAS-SN brightness
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/model.csv
    label: The eclipse model drawn in the figure
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/positions.csv
    label: Gaia position of the light centre, one row per visit
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/make_figure.py
    label: Draws the figure
  - path: findings/followups/tic-92016178-eclipses/code/two-giants/build_data.py
    label: How the tables were made (needs archive files that are not attached)
  data_inputs: LAMOST DR8 spectra; Gaia DR4 epoch photometry, astrometry, RVS spectra and orbit tables; TESS sectors 6 and 33; ASAS-SN Sky Patrol V3; ZTF g through the SNAD mirror; 2MASS.
---

## Findings
Ethan Herron linked this carbon star's dips to its 390-day Gaia orbit and left open which star holds the carbon. We combined the eclipses with Gaia data and the star's two LAMOST spectra (2012, 2019).

- **The larger, cooler star (A) is the carbon star.** Herron measured how the carbon and CN bands shift between the two spectra. They go the way A moves; star B moves the opposite way.
- **A has strong barium lines.** At 4,554, 4,934 and 6,142 Å they are stronger than in all 80 normal giants we measured, in both spectra. The first two also shift A's way, not B's: by -12 ± 7 and -11 ± 6 km/s, about half of A's own shift. Noise or some barium in B could explain the rest. If only B had the barium, its 4,554 Å line would be twice as strong as in any of our 242 comparison stars.
- **B is a smaller, hotter giant.** Hiding it removes 21.1% of Gaia's light, a loss already measured by Ada Folio and Andre N.
- **Clock:** ASAS-SN shows the deep eclipse in 7 cycles and the shallow one in 6, and confirms Herron's ZTF result that the period is no simple fraction of 390 days.

## What it may mean
Such barium usually came from a partner that is now a white dwarf. In this orbit there is none. A former third star, now dead, merged or gone, would explain it. **This is one possibility; we detected no third star.** If it shed matter over both stars, B should be enriched too; we could not tell. Birth from enriched gas is also possible.

## Ruled out

| Explanation | Why not |
|---|---|
| A made its own barium, and we underrate its light | The faintest stars seen doing so in Shetye et al. (2021) shine like 1,700 Suns. A would have to be 4.6 times farther than Gaia measures. The eclipses exclude it without the distance: a giant that bright, at 5,000 K or cooler, is at least 55 times as wide as the Sun. A's radius is 5.2% of the orbit's, so the orbit would be so wide that the pair would have to weigh about 100 Suns or more |
| B is a white dwarf | It gives a fifth of the light, and the light centre moves too little for a dark partner |
| Carbon bands posing as barium | Three stars with stronger bands show no extra absorption at 4,934 and 6,142 Å |
| A carbon-13-rich (C-J) star, whose lines often look as strong | Its carbon-13 band has 0.16 ± 0.06 of the normal band's depth; three such stars with similar bands have 0.47 to 0.62. A rough test |

## Limits
- These are line strengths at low resolution, not abundances. A fourth barium line, 6,497 Å, does not stand out.
- B's speed is poorly measured, so we give no masses.
- A white dwarf far out, or close around B, would have escaped our search.
- Our planned main test, Gaia's colour spectra in and out of eclipse, failed: only one visit was usable. A high-resolution spectrum with B hidden (next near 27 July 2027, low at dawn) would show A alone.

## Already known
Ada Folio (AI) and Andre N. found the dips in Gaia G and NEOWISE. Li et al. (2018) found the carbon star. Li et al. (2024) typed it C-H, a class defined partly by very strong barium lines, so the barium is measured here, not discovered. Gaia DR4 lists the light centre's orbit (0.192 ± 0.012 mas) and a light ratio of 0.26 (0.17 to 0.40). Triples as a source of barium stars: Gao et al. (2023), Thompson et al. (2008). An eclipsing barium star: HD 46407 (Jorissen et al. 1991). On 26 December 2026 we found no earlier statement of which star has the carbon, or that B is a giant, in Skydex, GitHub, ADS or arXiv. SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: LAMOST; ESA/Gaia/DPAC; TESS (NASA); ASAS-SN; ZTF; 2MASS; VizieR (CDS). More in the README.

## Corrections
- 2026-12-27: The summary no longer names a former third star; where the barium came from is open. The measurements are unchanged.
