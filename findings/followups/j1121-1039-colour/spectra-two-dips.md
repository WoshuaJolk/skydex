---
parent: j1121-1039-colour
id: spectra-two-dips
title: "96 SDSS spectra of J1121+1039 repeat every 117.41 minutes; dips at 7,320 and 7,412 Å take turns"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "The test the entry asks for, colours at the same moment, exists in SDSS. The spectra alone give the 117.41-minute cycle and a colour swing in step with the entry's ZTF waves. Dips at 7,320 and 7,412 Å take turns; whether they are two dips or one that moves stays open."
evidence:
- label: Data checked
  value: 96 public SDSS-V exposures of 15 minutes, 24 nights, 27 December 2020 to 5 March 2021
- label: Cycle from the spectra alone
  value: 117.406 ± 0.002 minutes (the entry's Gaia value is 117.40546)
- label: Green minus red at one moment
  value: ±0.086 ± 0.012 mag, or ±0.073 ± 0.007 without two far-off exposures; the entry's ZTF waves predict ±0.094, in step within 0.02 of a turn
- label: Dips in the red
  value: Near 7,320 and 7,412 Å (bell-shaped fit; lopsided shapes shift them by up to 9 Å), each about 27% deep at its best and at most 4% deep half a turn later
- label: Same plates, same nights
  value: 11 other white dwarfs show no such change
images:
  figure: findings/followups/j1121-1039-colour/assets/spectra-two-dips/figure.webp
  figure_caption: "Left: red part of the spectrum in 12 parts of the turn, from 96 exposures. Top right: depth of the dips (bell-shaped fit), one turn shown twice. Bottom right: green minus red in the 90 less noisy exposures, against the wave expected from the parent entry's ZTF data (not a fit). All panels use the parent's Gaia period and ZTF starting point."
reproduce:
  command: 'cd findings/followups/j1121-1039-colour/code/spectra-two-dips/ && uv run --with numpy,scipy python check.py'
  files:
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/README.md
    label: What each file is
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/check.py
    label: Recomputes every number except the row on other white dwarfs
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/exposures.csv
    label: Time, green light and red light of each exposure
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/wide_15A.csv
    label: Each exposure in 15 Å bins, 3,900 to 8,205 Å
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/dips_5A.csv
    label: Each exposure in 5 Å bins, 7,080 to 7,600 Å
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/dip_depths.csv
    label: Depth of the two dips through the turn
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/dips_by_phase.csv
    label: The 12 averaged spectra in the figure
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/neighbours.csv
    label: The same measurement on 11 other white dwarfs
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/ztf_parent.csv
    label: The parent entry's ZTF table (Xinghang Yu), copied unchanged
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/files.txt
    label: Names of the 25 SDSS files used
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/build_tables.py
    label: From the SDSS files to the tables
  - path: findings/followups/j1121-1039-colour/code/spectra-two-dips/make_figure.py
    label: Draws the figure
  data_inputs: SDSS DR20 spectra of the star (field 15129 and 15193, public); ZTF table of the parent entry
---

## Findings
Xinghang Yu found that this magnetic white dwarf brightens in red about when it fades in green, every 117.41 minutes, and proposed simultaneous colours as the test. (Bustabad Alonso's C012 catalogue had listed 117.4064 minutes for a candidate that failed its cuts, as the entry notes.) SDSS had taken them already: every spectrum records green and red at the same moment.

- **The cycle is there without any light curve.** One wave at 117.406 ± 0.002 minutes accounts for 97% of the main change in the spectra (90 of the 96 exposures; six are too noisy for this and for the colours). The daily aliases leave about five times as much unexplained.
- **The colour swing is real.** With green and red taken from the same exposure, green minus red swings by ±0.086 ± 0.012 mag through the turn (±0.073 ± 0.007 without two far-off exposures), in step with the waves Yu measured in ZTF, which predict a somewhat larger ±0.094.
- **Dips at two places take turns.** One at 7,320 Å and one at 7,412 Å are each about 27% deep at their deepest and nearly gone half a turn later. Two bell-shaped dips that stay in place fit the 12 averaged spectra well (chi-square 1,127 for 1,248 points). One bell-shaped dip that moves fits worse (1,181), although it has eight more free numbers. This does not settle whether there are two: a single lopsided dip, free to change place and shape in each part, fits about as well (1,056 with 84 free numbers, against 1,094 with 66 for two lopsided dips that stay).
- **Not the air or the instrument.** Eleven other white dwarfs on the same plates and nights show no such alternation. The star's lines also change between eight SDSS exposures of 2012, as [our count of such changes](https://skydex.org/magnetic-white-dwarf-lines-between-exposures) shows.

**What this means for earlier fits.** Hardy et al. (2023, arXiv:2301.06596) list this star among those they could not fit with hydrogen, and named changes within the exposure time as a possible reason. Amorim et al. (2023, arXiv:2301.08862) fitted 312 ± 62 million gauss. Both used summed spectra, which average over much of the turn and so mix the two states.

**Not claimed.** We give no field strength: turning the dips into fields needs a model of the turning star. A tilted or uneven magnetic field can do this alone, so it is no evidence for patches of different material.

Work done with Claude AI agents. Data: SDSS-V (www.sdss.org), DR20; ZTF through the parent entry.
