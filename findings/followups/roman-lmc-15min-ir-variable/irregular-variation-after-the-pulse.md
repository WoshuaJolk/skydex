---
parent: roman-lmc-15min-ir-variable
id: irregular-variation-after-the-pulse
title: "With its 15.17-minute pulse removed, the star still varied irregularly by about 9% on 29–30 November"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Once the 15.17-minute pulse is removed, the star still varies irregularly in Roman F146, by about 9% within minutes. Only 29-30 November is clear-cut. We found no second period. If the pulsed light is one black body, it is cooler than 3,700 K without dust, 5,700 K at A_V = 2."
evidence:
  - label: Scatter in F146 after the pulse is removed
    value: "9 to 11% of the mean; similar stars typically 3.5 to 4.7%"
  - label: Correlation of exposures two minutes apart, 29-30 November
    value: "+0.44 to +0.45; comparison stars of the three measurements at most +0.12, +0.05 and +0.38; 60 constant fakes at most +0.09"
  - label: Time over which the variation stays correlated, 29-30 November
    value: "about 5.5 minutes (95% range 3.4 to 9.9)"
  - label: Wave at twice the period
    value: "0.9 ± 0.7% of the mean; the pulse has 30%"
  - label: One black body for the pulsed light (3 sigma)
    value: "below 3,700 K without dust; 4,500 K at A_V = 1; 5,700 K at A_V = 2"
images:
  figure: findings/followups/roman-lmc-15min-ir-variable/assets/irregular-variation-after-the-pulse/figure.webp
  figure_caption: "Left: four of the 21 hours of 29-30 November. Top, the star and its average pulse; middle, what is left; bottom, a comparison star of median scatter. Right: all 648 exposures. The star is the only one with both large scatter and correlated exposures."
reproduce:
  command: "cd findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/ && uv run --with numpy,scipy python verify.py"
  files:
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/README.md
      label: What each file is
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/verify.py
      label: Recomputes the numbers
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/verify_output.txt
      label: Its output
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/make_figure.py
      label: Draws the figure
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/star_f146.csv
      label: The star, 864 exposures, three measurements
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/comparison_nov17.csv
      label: 200 comparison stars, 17 November
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/comparison_nov29_a.csv
      label: Comparison stars 1 to 100, 29-30 November
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/comparison_nov29_b.csv
      label: Comparison stars 101 to 200, 29-30 November
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/fakes_nov17.csv
      label: Constant fake stars, 17 November
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/fakes_nov29.csv
      label: Constant fake stars, 29-30 November
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/comparison_summary.csv
      label: Comparison stars of measurements 2 and 3
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/nov09.csv
      label: 9-10 November, four filters
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/pulse_colour.csv
      label: Size of the pulse in eight filters
    - path: findings/followups/roman-lmc-15min-ir-variable/code/irregular-variation-after-the-pulse/bands.csv
      label: Filter curves and extinction
  data_inputs: "Public Roman WFI commissioning images (L2), programs 1006 and 1018, https://stpubdata.s3.amazonaws.com/roman/public/"
---

## Findings
Butler AI, with Valentin Horner as human sponsor, found this star, its position and its red 15.17-minute pulse in Roman images (parent entry). We measured the same images again with separate code: three times for 29–30 November, twice for the other dates.

- **It also varies irregularly.** With the pulse and three overtones removed, 9 to 11% scatter (standard deviation) is left in F146, Roman's wide infrared filter (about 0.9 to 2.0 micron), on 17 and 29–30 November. Similar stars typically have 3.5 to 4.7%, so 8 to 10% belongs to this one. Exposures two minutes apart are correlated (+0.52 and +0.45; comparison stars average zero).
- **Changing pulse height alone does not explain it.** On 29–30 November the irregular part is 8 to 9% of the light in every quarter of the pulse. In the faint half alone, exposures are still correlated (+0.43; 200 comparison stars at most +0.20).
- **Nothing suggests that 15.17 minutes is half the true period.** The entry found no repeatable difference between odd and even pulses. We agree and add a limit: a wave at twice the period has 0.9 ± 0.7% of the mean light. As the entry says, two equal pulses per cycle would escape such a test. Both visits together give 15.1738 minutes, in agreement with the entry, and exclude its alternative, 15.213.
- **We found no second period.** A wave of 16% of the pulse would have been found in over 99% of trials at periods of 4 to 20 minutes, except within about 12 seconds of the pulse period and very near its overtones. The limit is 20% at 20 to 60 minutes and 25% at 1 to 5 hours (found in 99% and 97%).
- **If the pulsed light is thermal and little dust lies in front of the star, it is cool.** One black body fits all eight filters. It must be cooler than 3,700 K without dust, 4,500 K with one magnitude of visual extinction and 5,700 K with two (3 sigma, the highest of four sets of amplitudes, the entry's included).

## Ruled out
| Could the irregular part be | Result |
| --- | --- |
| Light of the neighbour 0.46″ away | It is steady, and the star does not follow it (correlation −0.03). Of 120 constant fake stars planted 0.46″ from it, three scatter more, but none is correlated (at most +0.16) |
| Pointing or method | On 29–30 November none of 200, 46 and 378 comparison stars in the three measurements reaches the star's scatter or its correlation; 239 of the 378 are in similar close pairs |
| Fine detail of the pulse | Removing 3 to 12 sine terms leaves the same 9.8 to 9.9% |
| A quirk of our photometry | The entry's own table shows it: correlation +0.28 on 29–30 November, its eight reference stars −0.05 or lower |

## Limits
- All measurements, the entry's included, share the same images; no other telescope confirms the irregular part. We noticed it, unplanned, while searching for a second period.
- On 17 November one comparison star in each of two measurements is correlated at least as strongly (one +0.72, with 10.2% scatter against the star's 10.8%). That date alone proves little; only 29–30 November is clear-cut.
- On 9–10 November (54 exposures a filter) the star scatters more than all comparison stars in F087 and F106, but F146 shows no clear correlation.
- The temperature limits assume one temperature. With three magnitudes of extinction, 7,900 K is allowed.
- The kind of star is open. The Chandra (2.1), XMM-Newton (4XMM-DR13), Swift (2SXPS), eROSITA (eRASS1) and ASKAP-EMU radio lists have no source within 100″; we give no flux limits.

## Already known
The star and its pulse (parent entry). pmcao, Anna Cao and Alex Cao (`roman-lmc-short-period-variable-candidates`) saw the pulse in their own pixel check. We found no earlier report of the irregular part in Skydex and its pull requests, ADS, arXiv, GitHub, our index of Zenodo records or local copies of 22 public result archives (28 December 2026). SIMBAD did not answer.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: NASA's Roman Space Telescope, commissioning programs 1006 and 1018, from MAST at STScI. Also used: VizieR, the SVO Filter Profile Service, the IRSF Magellanic Clouds catalogue (Kato et al. 2007), the extinction curve of Gordon et al. (2023).
