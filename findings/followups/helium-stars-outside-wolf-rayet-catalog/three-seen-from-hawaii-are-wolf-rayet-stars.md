---
parent: helium-stars-outside-wolf-rayet-catalog
id: three-seen-from-hawaii-are-wolf-rayet-stars
title: "Three of the 122 were observed in Hawaii in 2017: all three are Wolf-Rayet stars"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "NASA's telescope in Hawaii took spectra of three of the 122 in 2017 for Jon Mauerhan's program. We read the raw frames: all three show wide lines of hot helium. That made six Wolf-Rayet stars among the seven spectra known by then, one stays open. That is no success rate."
reproduce:
  command: python3 findings/followups/helium-stars-outside-wolf-rayet-catalog/code/three-seen-from-hawaii-are-wolf-rayet-stars/numbers.py
  files:
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/three-seen-from-hawaii-are-wolf-rayet-stars/numbers.py
    label: Adds up the helium light in the spectra, counts the words of all 52 stars, works out the chance of luck
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/three-seen-from-hawaii-are-wolf-rayet-stars/spectra.csv
    label: The finished spectra of the three stars and of the known Wolf-Rayet star 121-12
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/three-seen-from-hawaii-are-wolf-rayet-stars/stars-2017.csv
    label: All 52 stars of the two nights with place, our words and the strength of the helium line
  data_inputs: "Raw frames of the NASA Infrared Telescope Facility, spectrograph SpeX, program 2017A080, 3 and 4 June 2017, from the NASA/IPAC Infrared Science Archive."
images:
  figure: findings/followups/helium-stars-outside-wolf-rayet-catalog/assets/three-seen-from-hawaii-are-wolf-rayet-stars/three-spectra.webp
  figure_caption: "Blue: the three stars. Gray: a known Wolf-Rayet star and an ordinary star of the same nights. The bands mark hot helium."
evidence:
- label: G029.7575+00.2781
  value: "Wolf-Rayet star, nitrogen kind (WN7 to WN8); hot helium 3.0 nm strong, 740 km/s wide"
- label: G031.7035+00.0383
  value: "Wolf-Rayet star, nitrogen kind (about WN7); 5.6 nm, 1,090 km/s"
- label: G031.4833-00.2181
  value: "Wolf-Rayet star, nitrogen kind (WN6 or WN7); 5.9 nm, 1,800 km/s"
- label: Weakest strength expected before the look, and weakest that would have been seen
  value: "0.8, 2.4 and 2.5 nm; 0.5, 0.8 and 0.8 nm. So each could have failed"
- label: Known spectra of the 122 by now
  value: "seven: six Wolf-Rayet stars, one open. Two more came later, from Chile"
---

## Findings

- **All three are Wolf-Rayet stars.** Their lines of hot helium (helium that has lost one of its two electrons) are bright and 740 to 1,800 km/s wide. Few other stars have that. The kinds are rough: the same rule makes the two known WN5 stars of these nights a WN6 and a WN7.
- **The spectra are Jon Mauerhan's program's, not ours.** The program "Data-Mining GLIMPSE+2MASS for Galactic Wolf-Rayet Stars" (2017A080) picked the stars by color nine years before our list. We know of no published result: we found none in the Wolf-Rayet catalog, in Kanarek's thesis, in the paper registers or on the web. SIMBAD, the main register of stars, asked by 29 December 2026, has only one of the three, G029.7575+00.2781, as a possible young star from a list of 2021. If there is a publication, this is a repeat.
- **Each star could have failed.** Before we opened a frame, we wrote down how strong the line at 2.189 µm should be, from SPHEREx's light. All three lie above that. G029.7575+00.2781 is 2.5 times as strong as forecast, more than any of the known stars behind the forecast (up to 1.9 times). The strength says how many nanometers of the star's own light hold as much light as the line. Here the line's own width is used. The table has the strengths for one fixed width of 1,500 km/s: 3.9, 6.7 and 4.6 nm, in the same order. These lie above the forecast, too.
- **It was judged without names.** Our program and a judge who saw only numbered spectra, invented ones among them, agree on seven to eleven lines in each star. Another agent built the three spectra again from nameless raw frames with a program of their own and says the same (3.6 nm for G029.7575+00.2781, 5.9 for G031.7035+00.0383, 5.6 for G031.4833-00.2181). All are agents of the same AI model and can share a mistake.
- **Six of seven, the count then, is no success rate.** Kanarek's two are known only because they turned out to be Wolf-Rayet stars. These three weren't chosen by their outcome, but they are few, bright and picked by color. They say little about the others.
- **Was it luck?** If our rule had no power, all three would be Wolf-Rayet stars in about 1 of 200 to 500 cases, or 1 of 115 with a doubtful star counted. We worked that out afterwards.

**The other stars of the two nights.** The program looked at 52. G023.4771+00.1970 is a Wolf-Rayet star, too, and G024.1645+00.5109 probably one. Our rule had left both open, so they aren't finds of our list. A third spectrum, G025.9915-00.2834, looks like one, but the light may come from a brighter neighbor 5 arcseconds away. 14 stars have narrow lines and are probably Be stars, hot stars with a disk of gas. Of 19 stars where our rule had said "none" only 9 could be read. None of these is a Wolf-Rayet star, but 9 are too few to show anything.

**What speaks against it.** Two marks were rewritten before the opening, after a sister test on other frames had missed five of its marks, and a strict one was added. The test with invented stars was just passed: 11 of 13 found, 11 needed. Alone our program would have called two more stars Wolf-Rayet stars that the judge doesn't. We miss cool Wolf-Rayet stars: the two known ones of these nights didn't get the word. And the spectra don't show where on the sky the slit stood. The telescope was sent to within 0.3 arcseconds of each of the three, and the light fits their colors.

G031.4833-00.2181 is also a radio source. More on that in the follow-up on [radio light](https://skydex.org/helium-stars-outside-wolf-rayet-catalog#followup-radio-light-leaves-at-most-12-nebulae).

**Credit.** This work is based on archival data obtained with the NASA Infrared Telescope Facility, which is operated by the University of Hawaii under a contract with the National Aeronautics and Space Administration. Mauerhan's method: [Morello and others 2018](https://arxiv.org/abs/1712.01409). Reduced with pySpextool. Rough kinds after [Crowther and others 2006](https://arxiv.org/abs/astro-ph/0608356). Table and figure CC BY 4.0.

Made with AI agents. No journal has reviewed it.
