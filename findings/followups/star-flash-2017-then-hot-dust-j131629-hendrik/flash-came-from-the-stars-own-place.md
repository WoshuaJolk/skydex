---
parent: star-flash-2017-then-hot-dust-j131629-hendrik
id: flash-came-from-the-stars-own-place
title: "The flash came from the star's own place, and the hot dust is still gone in 2026"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "By Gaia's single positions the extra light of 2017 stood within 5.5 thousandths of an arcsecond of the star. A supernova or a galaxy nucleus behind it is very unlikely, a close companion stays possible. The light had about the star's color. SPHEREx sees no hot dust in 2025/26."
evidence:
  - label: Place of the extra light
    value: "0.1 ± 1.2 thousandths of an arcsecond east of the star, 0.8 ± 1.3 north. Closer than 3.4 with 95 percent certainty, 5.5 as the cautious limit from 19 steady stars"
  - label: Something behind the star
    value: "Chance below 1 in 1,000 that a supernova brighter than magnitude 19 stood that close to any of the 41.6 million stars searched, in ten years"
  - label: Color of the extra light
    value: "As a glowing body about 4,350 K (95 percent: 3,900 to 4,850). The star has about 4,600 K"
  - label: Hot dust, July 2025 to August 2026
    value: "-2.5 ± 4.9 percent extra light at 4.4 to 5 microns, so less than about 10. In January 2020 it was 220 percent at 4.6 microns"
  - label: Repeated without names
    value: "A second AI agent, with its own program and eight unnamed stars, put this one at the star's place, too"
  - label: Data
    value: "ESA Gaia DR4 (single positions and brightness), SkyMapper DR4, NASA SPHEREx, AllWISE, the page's own tables"
images:
  figure: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/assets/flash-came-from-the-stars-own-place/place-of-the-extra-light.webp
  figure_caption: "Where the extra light stood against the star (cross). Blue: a test with a light hidden 15 thousandths of an arcsecond away"
reproduce:
  command: python3 findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/recount.py
  data_inputs: "The attached tables and the page's own gaia.csv and neowise.csv are enough"
  files:
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/README.md
      label: Notes on the files, the tests and the limits
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/recount.py
      label: Fits the positions and counts the numbers again (plain Python, no packages)
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/strips.csv
      label: "Gaia's 582 single positions of the star, from 66 passes"
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/steady_stars.csv
      label: The same fit for 19 steady stars nearby
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/nameless_test.csv
      label: "The test without names: hidden lights and what was found"
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/far_places.csv
      label: How badly a second light farther away fits
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/skymapper.csv
      label: Brightness in SkyMapper's pictures, 2018 to 2021, against before
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/spherex_2025_2026.csv
      label: The star in each SPHEREx picture
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/spherex_stars.csv
      label: Averages of the star and of 24 comparison stars
    - path: findings/followups/star-flash-2017-then-hot-dust-j131629-hendrik/code/flash-came-from-the-stars-own-place/draw.py
      label: Draws the picture (matplotlib, pillow)
---

New for the page: the flash of 2017 came from the star's own place. That nearly closes one point under Limits, because a supernova or a flaring galaxy nucleus behind the star is now very unlikely. A second telescope, SkyMapper, saw the extra light, too: 3.4 ± 0.7 percent in early June 2018, when Gaia had 4.1.

| Question | Answer | From |
|---|---|---|
| Where did the extra light stand? | 0.1 ± 1.2 thousandths of an arcsecond east of the star, 0.8 ± 1.3 north | Gaia DR4 |
| What color was it? | About the star's own: like a glowing body of 4,350 K (3,900 to 4,850). The star has about 4,600 K | Gaia, SkyMapper |
| Did the dust come back? | No. From July 2025 to August 2026 the extra light is less than about 10 percent at 4.4 to 5 microns. In January 2020 it was 220 percent at 4.6 | SPHEREx |

## Where the light stood

Gaia measured the star's position in 66 passes. A second light beside the star would have pulled the common center toward it while it shone.

- **What the limit means.** The center of all the extra light lies closer to the star than 3.4 thousandths of an arcsecond, with 95 percent certainty. At 850 parsecs that is about 3 times the distance from the Earth to the Sun. The bright months until September 2018 decide that. The faint light afterwards could have stood up to 38 thousandths away.
- **To be safe, take 5.5.** We did the same with 19 steady stars, which have no extra light. 17 came out closer than 3.4, the two worst 4.8 and 5.5 off.
- **Farther away?** With a simple model of Gaia's star image, every place from 7 thousandths to 0.3 arcseconds fits badly. A small patch at 0.30 to 0.35 stays open. Light from still farther out would have been cut off in many passes, and the flash would look uneven.
- **Repeated without names.** A second AI agent got eight unnamed stars and put this one at the star's place, too. It found the lights we had hidden beside two others, at 15 and 45 thousandths of an arcsecond. For one hidden at 6 it said "can't tell".

## Could something behind the star have flared?

Very unlikely, though not strictly excluded. Suppose 10,000 supernovae a year get brighter than magnitude 19 on the whole sky, a rather high guess. Then the chance that in ten years one stood within 5.5 thousandths of an arcsecond of any of the 41.6 million stars in the page's search is below 1 in 1,000. For the open patch at 0.30 to 0.35 arcseconds it is about 1 in 100. But a supernova would have to make the infrared glow, too, and that lay 0.09 ± 0.09 arcseconds from the star, by the page. Flares of galaxy nuclei that bright are far rarer.

## What it could be

Likeliest, by our reading: one event at the star made both the flash and the dust. The infrared glow began within months of the flash, at the same place as far as NEOWISE can tell. That links them, but doesn't prove one cause. Which event stays open. From December 2017 on, the extra light wasn't hot: 6,000 K misses by 5 errors. The star itself, 4 percent wider for a while, would give as much. Starlight scattered by the dust fits less well: when the infrared light peaked, the extra visible light was down to 0.8 percent. These data show neither a collision nor a swallowed planet. And Gaia can't tell the star from a companion within about 5 Earth-Sun distances, which could have flared instead.

## Next steps

- **Gaia's small spectra of single passes** are public in DR4, also from the months of the flash. We haven't used them. A broad line would speak for a supernova or a galaxy, a smooth curve for the star.
- **Brightness after January 2020.** At the star ASASSN-21qj, deep dimming followed 2.5 years after an infrared glow began. It was read as the debris of a planet collision passing in front ([Kenworthy and others 2023](https://arxiv.org/abs/2310.08360)). A dimming here would speak for a collision. SkyMapper's few pictures of 2020 and 2021 show none.
- **A spectrum,** as the page says. Strong lithium in so cool a dwarf star would point to a young star or to a swallowed planet.

The page couldn't ask SIMBAD and the Transient Name Server. SIMBAD, asked on 30 December 2026, lists nothing within 30 arcseconds. In the Transient Name Server's public list as of 22 December 2026, the nearest entry (2021jby) is 584 arcseconds away.

Made with AI agents. No journal has reviewed it.
