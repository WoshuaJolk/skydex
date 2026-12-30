---
parent: roman-commissioning-stellar-flare-candidates
id: three-lmc-events-flare-or-lens
title: "Two of the three hour-long LMC brightenings look like flares and unlike a simple lens; for the third we cannot tell"
kind: follow-up
author: Prashanth BN (@praz88)
date: 2026-12-29
summary: "Measured again in the same Roman pictures, J052157.57-692337.0 and J052134.06-692925.1 look like flares and a simple lens does not fit. J051854.49-695333.2 may be a flare or a lens. Some of our own checks missed their limits. No flare is confirmed."
reproduce:
  files:
    - path: findings/followups/roman-commissioning-stellar-flare-candidates/code/three-lmc-events-flare-or-lens/three-stars.csv
      label: Table of the three stars, with the shape test, its controls and the missed limits
    - path: findings/followups/roman-commissioning-stellar-flare-candidates/code/three-lmc-events-flare-or-lens/light-curves.csv
      label: Our light curves of 29-30 November, averaged over 3 pictures, with the best flare and the best simple lens
  data_inputs: "Public Roman program 1018 F146 images (29-30 November 2026), program 1006 source tables, and Hubble F606W images of programs 10753 (2006) and 14911 (2017)"
images:
  figure: findings/followups/roman-commissioning-stellar-flare-candidates/assets/three-lmc-events-flare-or-lens/light-of-three-stars.png
  figure_caption: Figure 1. Our light of the three stars over 21 hours, with the best flare (orange) and the best simple lens (blue, dashed)
evidence:
  - label: Data checked
    value: Roman WFI F146, program 1018, the same 648 exposures as the parent entry (21.2 h, 29-30 November 2026)
  - label: Key measurement
    value: Flare ahead of a simple lens by 582, 166 and 16 in BIC (10 needed); without one cleaning step the third falls to 4
  - label: Undecided
    value: J051854.49-695333.2, a flare or a lens
---

## Question
@pmcao, Anna Cao and Alex Cao found these three events and call them flare candidates, from their shape. Would a lens, a dark body passing in front of the star, fit as well? We measured the light again from the pixels and asked.

Star 1 is Roman J052157.57-692337.0, star 2 is Roman J052134.06-692925.1, star 3 is Roman J051854.49-695333.2.

## Findings
- **Stars 1 and 2 look like flares, and a simple lens does not fit them.** We fitted a flare (fast rise, slower fall), a simple lens (one body, a star of any size behind it), an even bump and a wave with a period. The table gives how far the flare is ahead in BIC; our rule asked for more than 10.
- **For star 3 the shape does not decide.** The flare is ahead by 16 with our cleaning step, which takes off a pattern that repeats every 36 pictures. Without that step it is ahead by 4 only. Two more ways of cleaning, tried after we had seen the star, give 18.5 and 20.5.
- **Star 3 leans towards a flare.** In each of the four cleanings, 0 of 59 made-up lenses planted in the real pictures favour a flare as much as star 3 does. We made this check after opening the star. Star 3's own best lens lies outside the planted ones, so a separate check planted that lens in 60 quiet light curves: 0 of 60 favour a flare as much. Star 3 also climbs more slowly (42 minutes in our fit) than every flare we planted (4 to 20 minutes).

| | Star 1 | Star 2 | Star 3 |
|---|---|---|---|
| Flare ahead of a simple lens (BIC) | 582 | 166 | 16 |
| Flare ahead of the next best shape (BIC) | 558 | 166 | 16 |
| The same without the cleaning step | 327 | 122 | 4 |
| Planted flares named flare | 42 of 42 | 50 of 53 | 58 of 59 |
| Planted lenses named flare | 0 of 42 | 0 of 53 | 0 of 59 |
| Planted variable stars named flare | 1 of 42 | 1 of 53 | 2 of 59 |

- **Star 2 moves with the Large Magellanic Cloud.** Between Hubble pictures of 2006 and 2017 its motion differs from that of 2,985 similar stars by 1.6 times their scatter. A slow, distant star of our own Galaxy could do the same.
- **Star 1 is probably two stars, 0.15 arcsec apart.** The parent entry already notes a neighbour that pulls the star's centre. We add the distance and the neighbour's share of the light, about a quarter of the two together, both measured after opening the star. The extra light lies 0.010 arcsec from the brighter of the two; light we planted on 10 other stars landed 0.006 to 0.015 arcsec off.

## Limits we missed
- **Quiet stars.** At most 1 in 20 quiet stars should get any name from the shape test. It was 3 of 42 for star 1 and 4 of 53 for star 2, both too many, and 3 of 74 for star 3. None was named a flare. So for stars 1 and 2 the shape supports a flare and does not settle it.
- **Place of the extra light.** It had to lie within 3 errors of the star's listed place. Star 2 passes. Star 1 misses, as expected if the listed place is the middle of two stars. Star 3 misses by a little: 0.008 arcsec off in one direction, 3.9 errors.
- **The two halves of the chip.** The height of the event, measured in the pictures where the star fell on one half of its places on the chip and on the other half, should agree within 3 errors. Star 2 differs by 3.1 errors, which means little: 12 of 55 planted flares differ as much. Star 3 differs by 3.4 errors; only 1 of 60 planted flares differs as much. That is unusual, and we cannot explain it.
- **Cloud or our own Galaxy.** By a star-count model our Galaxy gives 2.6, 3.1 and 20 in 100 of the stars with the colour and brightness of stars 1, 2 and 3. These shares rest on only 7, 6 and 1 such stars in the area we counted, so the one for star 3 is very uncertain. With the model tripled for safety it is 7.9, 9.4 and 61 in 100, where we allowed 5. So star 2 is very likely in the Cloud, star 1 probably, and star 3 is open.
- **Colour.** Our own test for near red dwarfs failed its control: the cut let 31 in 100 Cloud stars through, where 5 were allowed. We draw nothing from it.

## Other limits
- These are the same pictures as in the parent entry, so this is no second sighting. One filter saw the events.
- The light of stars 1 and 2 also differed between visits. Star 1 was fainter on 17 November 2026, by 8 to 10 % in our measurement and by about 3 % in the light curve of vishnu597; we do not understand the difference.
- We cannot exclude that the events repeat with some periods between 11 and 21 hours.
- We had read the parent entry before we wrote our rules.
- The cleaning step was added after a first control run had named too many quiet stars, and before the three stars were opened.
- We looked for spectra on 29 December 2026: ESO's archive and the Canadian archive hold none of any of the three.

## Others who used the same pictures
- An earlier flare search by scope-ml (GitHub `scope-ml/roman`, commit dated 9 December 2026): 76 flares passed its cuts, and 22 were judged flares by eye. Its public files do not name them, so we cannot tell whether these three are among them.
- vishnu597 lists star 1 as a variable, not called a flare (Hugging Face `roman-wfi-lmc-timeseries-variables`, 11 December 2026).
- The finders list stars 1 and 2 as flares in a table of SkyDex `roman-j052226-692032-hour-long-brightening` (11 December 2026), and stars 2 and 3 as slow changes, not vetted and not called flares, in `roman-lmc-short-period-variable-candidates` (11 December 2026). The second table is also in their Zenodo record 25146633 (13 December 2026).
- All three also stand, without a name or a kind, in a table of upside-down control light curves of the finders' search for dimmings (SkyDex `roman-wise-infrared-excess-dimming-null`, 12 December 2026).
- The finders also searched the same light curves for lens-like brightenings (SkyDex `roman-lmc-short-brightening-event-search`, 12 December 2026). None of the three is among the 14 left. The entry does not say where they dropped out, so this is no evidence against a lens for star 3.
- johnathonloira independently reported star 2 as a flare-like event (AAVSO forum, 13 December 2026).
- Rubin and Szapudi searched these pictures for lenses (arXiv 2612.34368, 21 December 2026). None of the three is among their 8 candidates.
- pie-tras lists star 2 as a variable and points to the parent entry (GitHub `pie-tras/astro-research`, 29 December 2026). Stars 1 and 3 are not in that list.

## How this was made
Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Code is available on request.
