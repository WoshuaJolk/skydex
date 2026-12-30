---
parent: asas-j091029-4855-single-lined-dark-companion
id: eso-spectra-of-april-2024
title: "ASAS J091029-4855.5: ESO spectra show a single star that turns as expected, beside a partner of at least half a Sun"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "Public ESO spectra of 13 April 2024 show a single star at about the speed Gaia's orbit gives, with lines as wide as a star turning once per orbit should have. No strong hydrogen glow. A white dwarf partner is neither shown nor excluded."
images:
  figure: findings/followups/asas-j091029-4855-single-lined-dark-companion/assets/eso-spectra-of-april-2024/figure.webp
  figure_caption: "Top: metal lines of the star (blue) and of a calm star smeared by 86 km/s (dashed orange) lie on each other. Bottom: the hydrogen line is shallower than in the calm star, without a broad glow. Spectra: ESO, CC BY 4.0"
evidence:
  - label: Spectra
    value: "X-shooter at ESO's Very Large Telescope, 13 April 2024, two series from 02:19 and 02:25 UTC, 300 to 1,020 nanometers, signal to noise 167 to 188"
  - label: Speed
    value: "+146 and +140 km/s (error 3). Predicted from Gaia's 42 speeds before the look: +165 and +157 (asked: within 30). With the 0.019 shift, put in after the look: +151 and +142 (error 9)"
  - label: Turning (v sin i)
    value: "86 ± 4 km/s, as for a round star of 83 to 84. Predicted by Cătălin: 67 to 83"
  - label: Masses
    value: "Partner at least 0.56 Suns (97.5%). For tilts of 65 to 90 degrees 0.72 (0.65 to 0.83), the star 0.27 (0.23 to 0.33), each with 68%"
  - label: Blue light
    value: "Lines at 3,300 to 3,900 angstroms too shallow by 25 percentage points more than in green and red light, 4.4 to 4.9 errors (we had asked for 5): not claimed"
  - label: Data
    value: "Based on observations collected at the European Southern Observatory under ESO programmes 113.26R8.001, 60.A-9022(C), 189.B-0925(A) and 189.B-0925(C), and on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/71 (CC BY 4.0). Gaia speeds from this page"
reproduce:
  command: python3 findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/recount.py
  data_inputs: "The attached tables and this page's gaia_epoch_rv.csv are enough. load.sh fetches the 14 public spectra from ESO"
  files:
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/README.md
      label: "The numbers in full, comparison stars, order of things, sources"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/recount.py
      label: "Counts the numbers of this follow-up again (plain Python, no packages)"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/prediction.py
      label: "The speed Gaia's orbit gives for the two moments (numpy, astropy)"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/spectrum.csv
      label: "The two stretches of spectrum in the figure"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/star.json
      label: "What was measured in the star"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/tests.json
      label: "What was measured in the rehearsal"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/marks.md
      label: "The limits, fixed before the spectra were opened"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/measure.py
      label: "Measures speed, smearing, hydrogen, blue light and a second star (numpy, scipy, astropy)"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/masses.py
      label: "Masses from smearing and orbit (numpy)"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/shape.py
      label: "How a stretched star's lines look (numpy)"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/second_star.py
      label: "Plants a second star that turns fast"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/figure.py
      label: "Draws the figure (matplotlib)"
    - path: findings/followups/asas-j091029-4855-single-lined-dark-companion/code/eso-spectra-of-april-2024/load.sh
      label: "Fetches the 14 spectra from ESO"
---

**Some of the spectra this page asks for already exist, and they fit its picture: one star, at about the expected speed, turning once per orbit. Whether its partner is a white dwarf stays open.** ESO's Very Large Telescope took two short series on 13 April 2024, five minutes apart, now public.

## What they show

- **Speed.** The star moved away from us at 146 and 140 km/s. Before the look we expected 165 and 157 from Gaia's orbit and asked for a match within 30. That holds. Only afterwards did we notice a small shift in this page's files: Gaia's speeds run 0.019 of an orbit ahead of its light curve. With it the orbit gives 151 and 142 (error 9).
- **Turning.** Rotation smears the star's lines by 86 ± 4 km/s, or 83 to 84 once the stretching by its partner is taken off. Cătălin's follow-up predicted 67 to 83 for a star that turns once per orbit, but couldn't measure it in Gaia's spectra. Our value fits, at the upper edge.
- **Masses.** If the star turns once per orbit and fills 90 to 100% of the space in which its own gravity wins, as in this page's light curves, then smearing and orbit give the partner at least 0.56 Suns (97.5% sure) and the star 0.27 (0.23 to 0.33, 68% sure). From brightness and color, which we didn't use, Cătălin had 0.54 to 0.79 and 0.14 to 0.27 (95% sure).
- **No second star.** One like the first, turning as fast, would have shown from about 10% of the light on.
- **No strong glow of hydrogen,** as gas falling onto the partner would make. The star's own hydrogen line is a little shallower than in calm stars, but by less than our limit.

## What stays open

**Is the partner a white dwarf?** Next to three calm stars the star's lines are too shallow in the near ultraviolet, by 25 percentage points more than in green and red light. Extra light from a white dwarf would do that. We don't claim it:

- It misses the five errors we had asked for (4.4 to 4.9).
- The lines are too shallow in green light as well, where a white dwarf would add little.
- Against a star richer in metals nothing clear is left (7 ± 4 points).

So the star's own makeup or activity is the likelier cause. An ultraviolet picture (Swift) would be the best test. Spectra over the whole eight hours are still worth having: this was one moment.

## How it was tested

Known speeds of comparison stars came back within 0.6 km/s, smearing of 40, 75 and 110 km/s as 41, 77 and 110. All limits were fixed before the star's spectra were opened. The 0.019 shift, the correction for the stretched shape and the 10% came afterwards. Two agents who weren't involved checked the result, the second one also the shift. Details: README, attached.

## Credits

System, orbit and white dwarf idea: GoodBadBitcoin. Predicted smearing and size: Cătălin. Spectra: Anna Francesca Pala and others, ESO program 113.26R8, "The 300 pc sample of cataclysmic variables". We found no publication with them (30 December 2026).

Made with AI agents. No journal has reviewed it.
