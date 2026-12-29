---
parent: ten-nuclei-glowing-iron-hendrik
id: visible-flare-of-j0905-in-2016
title: J0905-0156 also flared in visible light in 2016, before its infrared peak
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-29'
summary: 'Gaia DR4 shows the nucleus of J0905-0156 six times as bright as normal on 12 October 2016, months before its infrared peak of 2017. DECam images show the rise too. A line at the place of H-alpha grew as well. The cause is open; the nucleus was probably active before the flare.'
evidence:
  - label: Visible light, Gaia G
    value: "19.94 when quiet, 17.98 on 12 October 2016 (6.1 times as bright)"
  - label: Time in high state
    value: "13 passes in 8 visits, 9 June 2016 to 14 May 2017"
  - label: DECam z, 26 March 2017
    value: "48% brighter than on 1 March 2016, 40% brighter than on 24 February 2018"
  - label: Infrared (WISE)
    value: "highest visits 21 April 2017 (3.4 µm) and 11 November 2017 (4.6 µm), 6.6 to 6.9 times the quiet level without the star next door (with it 5.0 at 4.6 µm, as in Hendrik's entry)"
  - label: Line at 759 nm (H-alpha)
    value: "16 sigma in March to May 2017, 5 sigma in October to December 2018"
images:
  figure: findings/followups/ten-nuclei-glowing-iron-hendrik/assets/visible-flare-of-j0905-in-2016/figure.webp
  figure_caption: "Top: brightness of the nucleus in visible light (Gaia) and infrared (WISE, star next door split off). Bottom left: extra visible light and the emission line. Bottom right: DECam images before and during the flare, and their difference. The white spot is what the subtraction leaves of the star: 1% of its light in sum, 9% of its peak at the worst pixel. Against the image of February 2018 it is 2% at the worst pixel, and the nucleus stands out the same way."
reproduce:
  command: cd findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/ && uv run --with numpy python check.py
  files:
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/README.md
      label: "What each file is, and how to start from the public images"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/check.py
      label: "Prints the measured numbers of this page"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/gaia_passes.csv
      label: "Gaia brightness, nucleus and star next door"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/gaia_positions.csv
      label: "Gaia positions along the scan"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/gaia_red_spectra.csv
      label: "Gaia red spectra, one per pass"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/gaia_red_scale.csv
      label: "Wavelength scale of these spectra"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/wise.csv
      label: "WISE and NEOWISE brightness"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/images.csv
      label: "Changes between DECam and KiDS images, with field objects"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/images.py
      label: "Image subtraction"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/gaia_field.csv
      label: "Gaia stars of the field, input of the subtraction"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/other_galaxies.csv
      label: "338 other galaxies under the same Gaia rule"
    - path: findings/followups/ten-nuclei-glowing-iron-hendrik/code/visible-flare-of-j0905-in-2016/make_figure.py
      label: "Draws the figure"
  data_inputs: "Gaia DR4 epoch photometry, astrometry and RP spectra; DECam z images (NOIRLab); KiDS i images (ESO); unTimely and NEOWISE; 5XMM"
---

## Findings
Hendrik's entry shows glowing iron lines and an infrared flare in 2017 for this galaxy nucleus (redshift 0.155). We looked for the flare in visible light. Majumdar, Wyrzykowski and Gromadzki 2026 (arXiv:2612.10806) did this with Gaia DR4 for 319 other nuclei and found 21 flares.

- **Gaia saw it.** The nucleus rose from G 19.94 to 17.98 on 12 October 2016. By June 2019 it was back. The star 4.6 arcsec away scatters by only 0.7%. Gaia did not look for three to four months at a time around then, so the true peak may be missed. The extra light reached absolute magnitude -21 or so, not corrected for dust.
- **It came from the centre:** within about 15 milliarcseconds (40 parsecs) of the centre of the galaxy's quiet light.
- **Other telescopes agree.** In DECam z images the nucleus is 48% brighter on 26 March 2017 than on 1 March 2016. Field objects change by 3% or less. A KiDS i image of February 2018 still shows it 10 to 16% above 2012.
- **The infrared followed.** Its highest visits came about 190 days (3.4 µm) and 395 days (4.6 µm) after Gaia's; WISE looks only about every six months, so these delays are rough. The colour of the extra infrared light fits warm dust that cooled from 1,500-1,700 K in November 2016 to 550-730 K in late 2020.
- **An emission line grew too.** Gaia's red spectra show it near 759 nm, where H-alpha belongs (758 nm). In late 2018 it still had 30 to 45% of its highest strength, the extra visible light only about 4%.

## Limits
- **The cause is open:** a star torn apart by the black hole, or an outburst of a nucleus that was probably active before: Assef et al. 2018 (ApJS 234, 23) list it as a candidate active nucleus for its infrared colour in 2010 (W1-W2 = 0.7), Ryzhov et al. 2025 (ApJS 276, 55) class it as active from the emission lines of a GAMA survey spectrum taken before 2015, and XMM-Newton saw X-rays 3 arcsec away in October 2010.
- "Six times" holds for Gaia's small window. The whole galaxy changed less.
- Gaia can mimic flares in galaxies when its window turns. Of 338 similar galaxies one passes our brightness rule, but its high visits alternate with quiet ones, unlike here (a check added after seeing the data).

**Next test:** that GAMA spectrum (G09_Y4_226_070) can show whether the iron lines are older than the flare.

## Already known
Gaia DR4 marks the source as variable, without a type; Gaia DR3 already had it among its quasar candidates, from data that include the flare. We found no earlier report of the visible flare in Skydex and its pull requests, ADS, arXiv, GitHub or our index of Zenodo records (29 December 2026). It is also not among the 482 flare candidates that Kostrzewa-Rutkowska et al. 2018 (MNRAS 481, 307) found in Gaia data for galaxy nuclei that peaked between July 2016 and June 2017. VizieR's tables of the main journals (A&A, AJ, ApJ, MNRAS, PASP) name the galaxy, but in no list of flares. SIMBAD's list of papers on it was not checked.

Measured by Haden Wasserbaech, working with Claude AI agents; separate agent runs repeated the main measurements. Data: ESA/Gaia/DPAC; DECam (DECaLS, program 2014B-0404), NOIRLab Astro Data Archive; KiDS, ESO programme 177.A-3016; WISE and NEOWISE (NASA/JPL-Caltech), unTimely (Meisner et al. 2023); ESA XMM-Newton, 5XMM; GAMA (Baldry et al. 2018); VizieR (CDS).
