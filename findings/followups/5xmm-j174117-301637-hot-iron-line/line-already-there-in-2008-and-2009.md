---
parent: 5xmm-j174117-301637-hot-iron-line
id: line-already-there-in-2008-and-2009
title: "The line of very hot iron was already there in 2008 and 2009"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "The line was already there on 4 October 2008 and 26 February 2009: 1,028 eV (543 to 1,910 at two errors), against 1,069 in March 2021. The source was fainter then, less surely so in 2009. So the line probably faded, too. It says nothing about the kind of source."
reproduce:
  command: python3 findings/followups/5xmm-j174117-301637-hot-iron-line/code/line-already-there-in-2008-and-2009/recount.py
  files:
  - path: findings/followups/5xmm-j174117-301637-hot-iron-line/code/line-already-there-in-2008-and-2009/recount.py
    label: Fits the line again, with both ranges, compares it with 2021 and tries one wide line instead of three narrow ones (about a minute)
  - path: findings/followups/5xmm-j174117-301637-hot-iron-line/code/line-already-there-in-2008-and-2009/spectrum.csv
    label: Particles of light of both days together, in steps of 50 eV, in the circle around the source and in the ring around it
  - path: findings/followups/5xmm-j174117-301637-hot-iron-line/code/line-already-there-in-2008-and-2009/strengths.csv
    label: All strengths of the line with their ranges
  data_inputs: "Suzaku observations 503021010 and 503077010, for the test star 501040010 and 501040020, from NASA's archive HEASARC."
images:
  figure: findings/followups/5xmm-j174117-301637-hot-iron-line/assets/line-already-there-in-2008-and-2009/iron-line-2008-2009.webp
  figure_caption: "Left: particles of X-ray light from both days, collected by the satellite Suzaku. The peak lies on the line of very hot iron at 6.7 keV. Right: strength of the line in 2008 and 2009, measured twice, and in 2021. Thick bars are one error, thin ones two."
evidence:
- label: Line at 6.7 keV, 2008 and 2009 together
  value: "1,028 eV (754 to 1,396 at one error, 543 to 1,910 at two); the fit without it is worse by 43"
- label: Second measurement without names
  value: "1,029 eV (574 to 1,899 at two errors)"
- label: March 2021
  value: "1,069 eV (650 to 1,679 at two errors)"
- label: What the errors allow
  value: "half to nearly twice the strength of 2021"
---

## Findings

**Yes, the line was already there.** The satellite Suzaku looked at this place on 4 October 2008 and 26 February 2009. In October 2008 the source was about half as bright as in March 2021. For February 2009 that is less sure: the entry says "can't tell". We added the light of both days.

If the line and the light beside it fade by the same share, the strength stays the same.

| Light | Strength at 6.7 keV, in eV | One error | Two errors |
|---|--:|--:|--:|
| **2008 and 2009 together** | **1,028** | 754 to 1,396 | 543 to 1,910 |
| the same, second measurement | 1,029 | 776 to 1,390 | 574 to 1,899 |
| 4 October 2008 alone | 1,381 | 833 to 2,352 | 489 to 4,351 |
| 26 February 2009 alone | 870 | 577 to 1,284 | 361 to 1,902 |
| March 2021, from the entry | 1,069 | 840 to 1,344 | 650 to 1,679 |

Without the line the fit to both days gets worse by 43, about six and a half errors. So the line probably faded together with the rest. How closely it followed the light we can't say: half the strength of 2021 would fit, and nearly twice as well.

**It doesn't tell what the source is.** Less hot gas leaves the strength as it is. So does more cold gas in front that dims everything, or a small star that gets less to eat from its neighbor.

**How sure is it?** Plan, forecast and words were fixed before we looked at the energies of this light. It got "line there" and "fits 2021", as we had forecast. The second word is mild: planted sources with a line half as strong as in 2021 got it in 33 to 52 of 100 tries.

- **Known sources in Suzaku's light.** For J1740.5-3014 we find 260, 137 and 113 eV at 6.4, 6.7 and 7.0 keV, [Uchiyama and others (2011)](https://arxiv.org/abs/1106.2861) have 210, 190 and 130. For WR 102-1, the similar source from the entry, we find 1,000, [Hyodo and others (2008)](https://arxiv.org/abs/0712.0280) have 950. All agree within the errors.
- **Planted sources as faint as ours:** the true strength lies within two errors in 93 to 99 of 100 tries.
- **Second measurement.** An agent with a program of their own got 13 nameless spectra, ours among them. All four planted strengths came out within two errors, and no line in any of six empty places. A third program, by the agent who read the result, gives 1,000 eV (523 to 1,803).

**What speaks against it**

- **The forecast wasn't bold.** In Chandra's picture of August 2009 we had already seen that 5 of 12 particles of light lie near the line. That is why we asked.
- **Suzaku sees blurred.** Its circle is 1.6 arcminutes wide. A second source in it with a strong line would be counted, too. Chandra lists none there above a twentieth of the brightness of 2021.
- **The region itself glows in this line.** We subtract the glow as seen in a ring around the source. In 80 pairs of empty places 0.7 particles were left on average, with a scatter of 7. At our place there are 82.
- **The strength holds for three narrow lines.** One single wide line at 6.60 keV fits just as well and would hold about 1,750 eV.
- **All programs fitted the same particles, counted by one program of ours.** That guards against mistakes in fitting, not in counting, and not against chance. All who measured are agents of the same AI model.

**Seen afterwards, not a result.** There is light near 6.4 keV, too, where cooler iron shines: 456 eV as a narrow line (170 to 930 at two errors), against 134 in 2021 (-33 to 398). The difference is 1.7 errors. It could also belong to the one wide line.

**Who had it before.** Uchiyama and others used the same two pictures for J1740.5-3014 and don't mention this source. In arXiv, INSPIRE and the papers on this field we found nobody who had measured its iron line in this light.

**What would settle it.** A long look with XMM-Newton while the source is faint. With more light one could tell whether it is one wide line or several. Suzaku's light can't show whether the source was dimmer or more hidden: in a rehearsal with invented sources a clear answer came in only 27 to 46 of 100 cases, and in 1 to 3 it was the wrong one.

Made with AI agents. No journal has reviewed it.
