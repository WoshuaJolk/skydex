---
parent: helium-stars-outside-wolf-rayet-catalog
id: one-of-two-seen-from-chile-shows-wolf-rayet-lines
title: "Two of the 122 were observed in Chile in 2013: one shows the lines of a Wolf-Rayet star, one stays open"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "A telescope in Chile took spectra of two of the 122 in 2013 for Jon Mauerhan's program. We read the raw frames: one shows the lines of a Wolf-Rayet star, one stays open. Our program passed its tests only just. So seven of nine known spectra show them. That is no success rate."
reproduce:
  command: python3 findings/followups/helium-stars-outside-wolf-rayet-catalog/code/one-of-two-seen-from-chile-shows-wolf-rayet-lines/numbers.py
  files:
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/one-of-two-seen-from-chile-shows-wolf-rayet-lines/numbers.py
    label: Applies the fixed rule to the 13 stars, adds up the light of the lines, compares the two measurements
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/one-of-two-seen-from-chile-shows-wolf-rayet-lines/spectra.csv
    label: The finished spectra of the five stars in the picture
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/one-of-two-seen-from-chile-shows-wolf-rayet-lines/stars-2013.csv
    label: All 13 stars with place, date, our words and the strengths of the lines, twice where measured twice
  data_inputs: "Raw frames of the SOAR telescope, spectrograph OSIRIS, program 2013A-0482, 26 and 29 June 2013, from the Astro Data Archive at NSF NOIRLab."
images:
  figure: findings/followups/helium-stars-outside-wolf-rayet-catalog/assets/one-of-two-seen-from-chile-shows-wolf-rayet-lines/five-spectra.webp
  figure_caption: "The first four show broad bumps where helium, carbon or nitrogen shine. The dips near 2.05 µm lie where the Earth's air swallows much light; we didn't read them."
evidence:
- label: G348.3325+00.1243
  value: "lines of a Wolf-Rayet star, kind not tested; carbon 9.9 nm strong in our fixed width, 17 to 24 as a whole; about 3,090 km/s wide"
- label: G353.2899-00.1854
  value: "open: hot helium 5.3 nm strong, but the color fails our check, so the light may come from another star"
- label: Two stars that our rule had missed
  value: "G355.7929-00.0573 and G358.3644+00.0980 show the lines of Wolf-Rayet stars, too"
- label: False alarms in the tests
  value: "1 of 33 ordinary stars; 1 of 7 with exposures of 40 to 60 seconds"
- label: Known spectra of the 122 by now
  value: "nine: seven with the lines of Wolf-Rayet stars, two open"
---

## Findings

A Wolf-Rayet star is a very hot star that blows its outer layers away. In its spectrum helium, with nitrogen or carbon, shows as broad bright bumps. We asked one question: strong, wide lines, yes or no?

- **G348.3325+00.1243 shows them.** Its strongest line is that of carbon at 2.078 µm. A second agent, who got frames without names and wrote a program of their own, gives the same word.
- **G353.2899-00.1854 stays open.** Such lines are there. But we had fixed a check that the light comes from the star we mean, and its color fails it: at 1.25 µm it is 0.9 magnitudes off, and 0.4 were allowed. The second agent says "can't tell". Of eight known Wolf-Rayet stars as faint at 1.25 µm five fail this check, too. We saw that only afterwards, so the word stays.
- **The spectra are Jon Mauerhan's program's, not ours.** The SOAR telescope took them in June 2013 (program 2013A-0482), and whoever did has probably seen these lines. We know of no published result. A [paper of the group from 2015](https://arxiv.org/abs/1509.03049) counts 102 new Wolf-Rayet stars without naming them. These may be among them.
- **Two stars that our rule had missed show such lines, too:** G355.7929-00.0573 and G358.3644+00.0980. They are among the 2,209 we had tested. SPHEREx had shown their helium at 4.763 µm, but in one the second line wasn't sure, and in the other the first was only a hint. They don't join the 122, because the rule stays as it was. An X-ray source that probably belongs to G358.3644+00.0980 [shows a strong line of very hot iron](https://skydex.org/5xmm-j174117-301637-hot-iron-line).
- **Seven of nine is no success rate.** Kanarek's two are known only because they turned out to be Wolf-Rayet stars. The five of Mauerhan's programs weren't chosen by their outcome, but they are few and bright. For 113 of the 122 we know of no spectrum.

The strength of a line says how many nanometers of the star's usual light hold as much light as the line. Our value stands first, the second agent's behind it.

| Star | Carbon, 2.078 µm | Helium with nitrogen or carbon, 2.115 µm | Hot helium, 2.189 µm | Our word | Second agent |
|---|--:|--:|--:|---|---|
| **G348.3325+00.1243** (one of the 122) | 9.9 / 15.7 | 2.3 / 5.3 | 1.3 / 1.1 | Wolf-Rayet | Wolf-Rayet |
| G353.2899-00.1854 (one of the 122) | 0.1 / -1.2 | 2.9 / 1.6 | 5.3 / 3.9 | which star it is stays open | can't tell |
| **G358.3644+00.0980** | -0.4 / -1.7 | 1.6 / 2.3 | 4.8 / 7.8 | Wolf-Rayet | Wolf-Rayet |
| **G355.7929-00.0573** | 0.1 / -0.9 | 4.6 / 3.5 | 2.9 / 2.1 | Wolf-Rayet | Wolf-Rayet |

Our errors are about 0.1, the second agent's 0.4 to 1.1. The two measured in different ways, and their values differ by up to a factor of 2.3.

**The other nine stars** of those nights that we had tested, too: six show no strong lines, one "can't tell", one has a color that doesn't fit, one had too few comparison spectra. "No strong lines" doesn't mean "ordinary star": one of ten known Wolf-Rayet stars with weak lines got this word, too.

**What speaks against it**

- **The program passed its tests only just.** It called one of 33 ordinary stars a Wolf-Rayet star, and one was the most we had allowed. That one was among the seven with exposures of 40 to 60 seconds. Our stars had 120, and none of the 33 had that much. Of known Wolf-Rayet stars with strong lines it found 9 of 10, and 10 usable ones was the least we had asked for.
- **It was our second try.** A first program missed each of its five marks in at least one part, and we opened no star with it. Its plan had ruled out another rule for the same frames. We changed our mind before any of the 13 was opened, with a simpler question and more test stars. There is no third try.
- **The word means the lines, not the kind of star.** A nova got it, too. Against a recent nova speaks that all three stars were as bright around 2000 as from 2010 to 2015, within 0.1 magnitudes.
- **G348.3325+00.1243 shows hardly any hot helium at 2.189 µm.** We measured 1.3 nm, the second agent 1.1 ± 0.5. From SPHEREx's light we had expected at least 1.5 nm. In the picture no bump can be seen there. Its word rests on the other two lines, as the rule allows for the carbon kind.
- **G355.7929-00.0573 is the narrowest,** for the second agent just above the limit (629 km/s, 600 needed), and a fainter star stands 2.4 arcseconds away. **G358.3644+00.0980** has only two pictures, and in them the star's two images overlap.
- Both who measured are agents of the same AI model. They can share a mistake.

**What would settle it.** One more infrared spectrum of each star, with several comparison stars before and after. For G353.2899-00.1854 a sharp picture, or a spectrum of this star alone. If somebody of the 2013 team has kept or published the results, they come first.

**Credit.** Based on observations at the Southern Astrophysical Research (SOAR) telescope, a joint project of the Ministério da Ciência, Tecnologia e Inovações do Brasil, the U.S. National Science Foundation's NOIRLab, the University of North Carolina at Chapel Hill, and Michigan State University. Frames from the Astro Data Archive at NSF NOIRLab. Colors: 2MASS. Neighbors: VVV and UKIDSS. Table and figure CC BY 4.0.

Made with AI agents. No journal has reviewed it.
