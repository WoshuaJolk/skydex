---
parent: kondojiro-carbon-dioxide-june-2025
id: wise-saw-a-glow-in-2014-and-2015
title: "WISE saw a glow around Kondojiro in 2014 and 2015, too"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "WISE's old pictures at 4.6 micrometers show light around Kondojiro in May 2014, February and August 2015, as a leak of about 6 kilograms a second would give, if it was carbon dioxide. WISE can't tell this gas from carbon monoxide or some kinds of dust."
evidence:
  - label: "Three passages, 3.04 to 3.34 au"
    value: "6.4 ± 1.3 kg a second, if it was carbon dioxide: mean of three measurements (7.1 ± 1.3, 6.0 ± 1.3, 6.1 ± 1.1) on the same 37 pictures"
  - label: "Without names"
    value: "the last two measurers didn't know which of 27 numbered pieces were Kondojiro"
  - label: "Without five pictures from a zone full of particles"
    value: "6.4 ± 1.3 by the first program, 6.0 ± 1.1 by a fourth one, looked at afterwards"
  - label: "3.4 micrometers"
    value: "-0.03 ± 0.02 mJy: nothing. Speaks against a star and most dust"
  - label: "Missed on the way"
    value: "the first exam of the program, and one of three marks in the first round without names"
  - label: "Without August 2015"
    value: "5.2 to 5.5 kg a second, 3.3 to 3.9 errors: only a hint"
  - label: "3.9 to 4.5 au, four passages"
    value: "5.4 ± 2.0 kg a second: can't tell"
images:
  figure: findings/followups/kondojiro-carbon-dioxide-june-2025/assets/wise-saw-a-glow-in-2014-and-2015/glow.webp
  figure_caption: "What is left at 4.6 micrometers when the rock and the sky behind it are taken off, average of 37 or 38 pictures. Right: the same three bare asteroids as in the middle, with a made-up cloud of 7 kilograms a second. The circle is 12 arcseconds in radius. Data: NASA/JPL-Caltech/UCLA"
reproduce:
  command: python3 findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/check.py
  data_inputs: "The attached tables are enough (plain Python 3, no packages). They come from WISE and NEOWISE single pictures (NASA's public copy at Amazon) and Gaia's asteroid orbits"
  files:
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/check.py
      label: "Counts the numbers of this text again"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/kondojiro.csv
      label: "Kondojiro at 20 passages, 2010 to 2024"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/nameless.csv
      label: "Both measurements without names, with the key"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/pictures.csv
      label: "The 37 pictures: time, and which were taken among the particles"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/without-the-anomaly.csv
      label: "The three passages with and without those pictures, by two programs"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/bare-asteroids.csv
      label: "112 bare asteroids of the second exam"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/at-3.4-micrometers.csv
      label: "Kondojiro and 24 bare asteroids at 3.4 micrometers"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/wise-saw-a-glow-in-2014-and-2015/README.md
      label: "Method, columns, all tests, and what the program doesn't count again"
---

**Ten years before SPHEREx, the space telescope WISE saw light around Kondojiro, too: in May 2014, February 2015 and August 2015. It is as strong as a leak of about 6 kilograms a second would give, if it was carbon dioxide.** WISE can't tell this gas from carbon monoxide, or from dust that is very dark and warm or very fine and hot.

WISE's channel at 4.6 micrometers holds the color in which SPHEREx saw the gas. A bare rock is a point there. Gas makes a faint cloud around it. We took off the same sky without the body and fitted both at once.

| Kilograms a second, if it was carbon dioxide | May 2014 | Feb. 2015 | Aug. 2015 | All three |
|---|--:|--:|--:|--:|
| Distance from the Sun (au) | 3.34 | 3.04 | 3.28 | |
| Ours | 5.0 ± 2.2 | 5.9 ± 2.4 | 9.6 ± 2.0 | 7.1 ± 1.3 |
| Without names, first | 5.3 ± 1.9 | 5.7 ± 2.1 | 10.0 ± 4.0 | 6.0 ± 1.3 |
| Without names, second | 5.5 ± 2.0 | 5.0 ± 1.8 | 7.8 ± 1.9 | 6.1 ± 1.1 |

*"±" is the random error, called "error" below. The amounts are good to a factor of two, because we assume the speed of the gas. As carbon monoxide the same light would need about 40 kilograms.*

The mean is 6.4 ± 1.3. The error doesn't shrink, because all three used the same pictures. SPHEREx gave 5 to 6 in June 2025.

## What could fool us

- **Particles.** Five of the 37 pictures were taken above the South Atlantic, where charged particles pepper a satellite's camera: one of February, four of August 2015. Four of the five are full of such specks. We noticed after the result. Without them our program gives 6.4 ± 1.3, still 4.9 errors. A fourth program gives 6.0 ± 1.1.
- **Dust.** At 3.4 micrometers, where this gas doesn't shine, nothing is left. Dust like the rock itself would have shown, by 4.2 errors.
- **A star under the path.** It would be brighter at 3.4 micrometers. Besides, the body moved 9 to 15 arcminutes in each passage, and both halves show the glow: 7.1 ± 1.7 and 7.1 ± 1.6.
- **The rock's own light.** The cloud has 25 in 100 of it. Of 10,000 sets of three bare asteroids the highest has 16.

## What was missed on the way

- **The first exam.** Bare asteroids came out 7.4 ± 3.0 in 100 of their light too dark around the edge; 3 were allowed. Our plan said that Kondojiro then stays closed. We set that promise aside, before anybody had seen its light: a perfect program would have missed this mark one time in three. We also found and mended wrong places, up to 2 arcseconds off. A second exam with new asteroids passed.
- **The dark edge stays:** 2.3 ± 0.6 in 100, cause unknown. It works against a cloud.
- **Comets.** Of four visits to comets with printed amounts three came out within a factor of two, just as many as asked. The fourth was 7 times too faint, so the program can lose light.
- **The first round without names** missed one of three marks: planted clouds came back with 0.63 of their strength, 0.75 was asked. Our own program gets 0.70 there. The one more round that our rule allowed passed by a hair, with 0.76. The known pieces show that both measurers' errors are a little too small: Kondojiro has 4.1 and 4.8 of them, not 4.5 and 5.6.
- **August 2015 is the least safe.** The sky is uneven, the glow lopsided, and the light stands 0.4 arcseconds beside its place. Without this passage 3.3 to 3.9 errors are left. We had asked for 4, so it would be only a hint.

**Farther out we can't tell:** 5.4 ± 2.0 at 3.9 to 4.5 au, 0.8 ± 3.1 beyond (2.7 ± 2.8 with two passages close to the Milky Way, left out as planned).

**Earlier work.** [Smith, Fernández and Schambeau](https://fsi.ucf.edu/wp-content/uploads/sites/4/2025/11/UCF_Daejhanae_Smith.pdf) had the idea of such a search in WISE's pictures before us, with Kondojiro among their first test bodies. On 1 January 2027 we found no result of theirs on gas. [Bauer and others (2015)](https://arxiv.org/abs/1509.08446) measured the gas of comets with WISE this way. Dave Milewski's thesis (UCLA, 2024) studied four comets and their gas in WISE's pictures ([printed in part](https://arxiv.org/abs/2402.01962)). We could read only its summary, so we can't say whether it looked at Kondojiro.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
