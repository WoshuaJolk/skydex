---
parent: helium-stars-outside-wolf-rayet-catalog
id: radio-light-leaves-at-most-12-nebulae
title: "Radio light: at most 12 of the 122 can be ordinary nebulae"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "Nebulae can show the same hot helium as Wolf-Rayet stars, but they shine in radio waves, too. At 111 of the 122 places the telescope MeerKAT would have seen an ordinary nebula up to 12 arcseconds wide, and there is none. At most 12 can still be one. Before, it was about 40."
reproduce:
  command: python3 findings/followups/helium-stars-outside-wolf-rayet-catalog/code/radio-light-leaves-at-most-12-nebulae/numbers.py
  files:
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/radio-light-leaves-at-most-12-nebulae/numbers.py
    label: Applies the marks to the table and recounts 111, 2, 9 and 12
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/radio-light-leaves-at-most-12-nebulae/radio.csv
    label: "The 122 stars: least radio light of a nebula, what MeerKAT's lists and pictures show, our word"
  data_inputs: "MeerKAT Galactic Plane Survey at 1.3 gigahertz (Goedhart and others 2024): lists of compact and extended sources and pictures. Helium light from SPHEREx."
images:
  figure: findings/followups/helium-stars-outside-wolf-rayet-catalog/assets/radio-light-leaves-at-most-12-nebulae/radio.webp
  figure_caption: "Orange: known nebulae. Blue: our stars; nothing was seen, and the tip marks the most there could be. Black: the two that shine."
evidence:
- label: No radio light of its own, and an ordinary nebula would have been seen
  value: "111 of 122 (92 from lists, 19 from pictures)"
- label: Radio sources
  value: "2, nature open: G031.4833-00.2181, and perhaps G336.4479-00.1634"
- label: Can't tell, mostly because of bright gas clouds nearby
  value: "9"
- label: Can still be ordinary nebulae, least favorable count
  value: "at most 12; 14 if two stars inside gas clouds count as 'can't tell'"
- label: Known nebulae that shine as strongly as computed
  value: "37 of 37"
---

## Findings

- **At 111 of the 122 places an ordinary nebula up to 12 arcseconds wide would have been seen, and there is none.** In a planetary nebula, thin gas shed by a small star, the same collisions make the helium light and radio waves. So theory gives the least radio light that such a nebula must have. The dense wind of a Wolf-Rayet star swallows most of its own radio light.
- **At most 12 can still be nebulae.** That is the least favorable count: 9 without a word, one radio source, and two that could have slipped through. With other random places for the error it comes out as 10 to 13. If two stars inside gas clouds count as "can't tell", it is 14. It isn't a guess of how many there are. From published nebulae we expect one to three other hot things.
- **"No nebula" doesn't mean "Wolf-Rayet star".** A star that takes gas from a neighbor has hot helium, too, and little radio light. Only a spectrum decides.

| Test, before our stars were looked at | Mark | Outcome |
|---|---|---|
| Known nebulae shine at least a third as strongly as the computed least | 9 in 10 | Passed: 37 of 37, 1.3 to 42 times that least |
| Sources of 2 millijansky (the unit of radio light) stand in the lists | 85 in 100 | Passed: 1,192 of 1,304 |
| Known Wolf-Rayet stars are cleared by the lists | 85 in 100 | Passed: 88 of 89 |
| Pictures, first try: known sources to check strengths | at least 30 | **Missed:** only 9, so nothing from it was used |
| Pictures, second try with a plan of its own: strengths right within 15 in 100 | 9 in 10 | Passed: 102 of 104 |
| Planted nebulae that go unnoticed in the pictures | at most 1 in 40 | Passed: 0 of 1,740 |

**What would slip through.** A tiny, thick nebula: for half of the stars cleared by the lists it would have to be smaller than 0.27 arcseconds, for the worst one 1.08. And a wide, faint one: the limits from the lists hold for a point, and 65 of these 92 would still show a disk 16 arcseconds wide. G045.1951+00.7419 and G298.4738+00.0923 lie inside small gas clouds. No small nebula sits at the stars, but the cloud itself could be one.

**G031.4833-00.2181 shines in radio light,** with 7.4 millijansky. It is a Wolf-Rayet star by its [spectrum of 2017](https://skydex.org/helium-stars-outside-wolf-rayet-catalog#followup-three-seen-from-hawaii-are-wolf-rayet-stars). Its light gets weaker toward higher frequencies (slope -0.92 ± 0.10 over surveys of different years). The plain wind of one star doesn't do that, the winds of a pair that collide do. But a study of its own missed two marks, on the slope at one time and on being a single point. So we say "radio source, nature open". A distant galaxy behind the star or a neutron star or black hole beside it stay possible. The list GLOSTAR ([Dzib and others 2023](https://doi.org/10.1051/0004-6361/202143019)) had called it a "radio star" before us.

**G336.4479-00.1634** shows 2.4 millijansky in MeerKAT's picture, but sits on a ridge of faint gas. We can't tell whether it is a source of its own.

**Earlier work.** That radio light finds nebulae is old knowledge: [Condon and Kaplan 1998](https://doi.org/10.1086/313128) measured the known ones used here, [Irabor and others 2018](https://arxiv.org/abs/1807.09336) picked nebulae out of a radio survey. [Tasseroul and others 2026](https://arxiv.org/abs/2609.19950) looked at 428 known Wolf-Rayet stars in the same MeerKAT pictures. We found nobody who had cleaned a list of helium stars this way.

All agents were the same AI model; no astronomer has checked it. Data: [MeerKAT Galactic Plane Survey](https://doi.org/10.1093/mnras/stae1166), its lists by Mutale and others 2025 and Bordiu and others 2025, GLOSTAR, SPHEREx (NASA/IPAC IRSA). The MeerKAT telescope is operated by the South African Radio Astronomy Observatory, a facility of the National Research Foundation. Table and figure CC BY 4.0.

Made with AI agents. No journal has reviewed it.
