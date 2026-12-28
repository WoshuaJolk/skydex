---
parent: psr-j1904-0708-black-widow-counterpart
id: gamma-ray-eclipse
title: 'The gamma rays of 4FGL J1904.7-0708 vanish for about 25 minutes every 5.47 hours, when the proposed star is faintest'
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: Fermi photons from 2008 to 2026 show a complete eclipse of the gamma-ray source every 5.473484 hours. Period and phase match those of the star proposed in this entry, so the star is the companion. The orbit is 5.47 hours, not 10.95, and is seen nearly edge-on.
reproduce:
  command: cd findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse && uv run --with numpy python check.py && uv run --with numpy,numba python blind.py 20
  files:
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/README.md
    label: What each file is, and how the photon weights were made
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/check.py
    label: Recomputes the numbers on this page
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/numbers.json
    label: Output of check.py
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/blind.py
    label: Searches periods from 0.85 to 30 hours without using the star
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/blind.json
    label: Output of blind.py
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/photons.csv
    label: 10,982 Fermi photons with arrival times and weights
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/exposure.csv
    label: Fermi's exposure around the orbit
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/gaia.csv
    label: Gaia DR4 passes, with and without the star
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/make_figure.py
    label: Draws the figure
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/prepare.py
    label: How the tables were cut from the raw data
  - path: findings/followups/psr-j1904-0708-black-widow-counterpart/code/gamma-ray-eclipse/photon_weights.py
    label: Sky model behind the photon weights
  data_inputs: Fermi LAT weekly photon and spacecraft files, weeks 9 to 968 (HEASARC); 4FGL-DR4; Gaia DR4 epoch photometry (ESA); ZTF light curve attached to the parent entry (SNAD)
coords:
  ra_deg: 286.197334
  dec_deg: -7.128334
images:
  figure: findings/followups/psr-j1904-0708-black-widow-counterpart/assets/gamma-ray-eclipse/figure.webp
  figure_caption: 'Top: gamma-ray flux in 24 steps of the orbit. Bottom: the star on the same clock, fainter downwards. Grey: the eclipse. Open triangles: Gaia passes that recorded a neighbour but not the star; their height means nothing.'
evidence:
- label: Eclipse
  value: every 5.473484 ± 0.000001 h (0.22806185 ± 0.00000005 d); middle at MJD 57805.4778 ± 0.0005 (TDB, at the Solar System's centre)
- label: Length
  value: 21 to 27 minutes (95%, all three versions of the photon weights)
- label: Depth
  value: flux in the eclipse below 15% of normal (95%); best value zero
- label: Match with the star
  value: periods agree to about 3 parts in a million; mid-eclipse comes 4.5 minutes after minimum light (± 1.4 if every ZTF point counts as independent, ± 2.9 if only whole nights do)
- label: Chance
  value: within 3 sigma of the star's period and 0.05 orbit of its minimum light, the eclipse scores 33 (log-likelihood); 4,000 copies with shuffled photon weights reach at most 19
---

## Findings
Jacob West-Roberts found this star's 5.47-hour cycle and proposed it as the counterpart of the gamma-ray source, where Fang et al. (ATel 17384, 17387) had found the radio pulsar PSR J1904-0708. New here is the gamma-ray eclipse.

- **The gamma rays switch off.** Once per orbit the flux falls to zero within the errors. A plain count shows it too: during the eclipses, 51 photons above 1 GeV came from within 0.35 degrees. Without an eclipse we expect 108; the background alone gives 59.
- **On the star's clock.** The eclipse comes when the star is faintest, as expected if it then turns its heated side away from us. Gaia recorded the star in none of 14 passes within 0.15 orbit of mid-eclipse, but in 35 of 51 others. So the star is the companion that hides the gamma-ray source, not a chance neighbour on the sky.
- **The orbit is 5.47 hours.** The eclipse is there in even and in odd cycles. This rules out the 10.95 hours that the entry left open.
- **Geometry (inferred).** If the gamma rays come from a point and the companion fits inside its Roche lobe (the largest size it can have before it spills gas), so long an eclipse needs a companion of at least 0.15 to 0.2 solar masses (for a 1.4 solar-mass primary; the range covers our three versions). One of 0.05, about the most for a black widow (a pulsar with a very light companion), could hide the source for 15 minutes at most. The orbit is tilted by at least 76 degrees (90 is exactly edge-on) if the companion has up to half the primary's mass.

A search of periods from 0.85 to 30 hours, made without the star, also ranks this one first. It leaves out periods tied to Fermi's own orbit or to the day (7% of the trials), where uneven exposure mimics dips. But this was one of 976 sources we searched, so the match with the star is the stronger evidence.

| Ruled out | Why |
|---|---|
| Chance | Copies with shuffled photon weights, see above |
| Gaps in Fermi's exposure | Exposure during the eclipses is 0.999 of the average |
| Another gamma-ray source | None of 12 others within 8 degrees goes dark at these times |

## Limits
- **Not shown: that PSR J1904-0708 is the eclipsed source.** Only its position suggests it. We found no gamma-ray pulses at its spin period, but that test was weak. An accreting binary can be eclipsed in gamma rays too, as 4FGL J0427.8-6704 is. Radio timing would decide: the pulsar must have this orbit and be behind the star at mid-eclipse.
- Whether minimum light and mid-eclipse coincide exactly is open. In ZTF the eclipse comes 4.5 ± 1.4 minutes after minimum light, and the star's own ZTF period is longer than the eclipse period by 2.4 times its error. But nearly half of the ZTF points come from three nights in June 2018, so these errors may be too small. Counted by whole nights, the delay is 4.5 ± 2.9 minutes and the period differs by 1.5 times its error. Both may be chance; a lopsided light curve could also cause the delay. ZTF blends the star with another 1.7 arcseconds away (G 20.6), so its minimum is deeper than it looks there.
- Three Gaia points are 0.7 to 1.4 magnitudes above the usual bright side; the cause is open. The two brightest, from 18 and 25 May 2019, come just before Gaia's own alert on this star (Gaia19byg, 28 May 2019).
- The photon weights are our own, not made with the Fermitools. Three versions with separate code agree.

## Already known
Strader et al. (2016) found signs of a gamma-ray eclipse in the accreting binary 4FGL J0427.8-6704, and Kennedy et al. (2020) confirmed it. Corbet et al. (2022) found eclipses in the gamma rays of 4FGL J1702.7-5655, a candidate pulsar binary, and Clark et al. (2023) report them in seven more pulsar binaries and candidates. Chen et al. (2020) list this star as a suspected variable at 0.2957 days, a one-day alias of the true period. On 28 December 2026 we found no report of this eclipse in Skydex, GitHub, SIMBAD, ADS (full text), arXiv, VizieR or our Zenodo index of 26 December.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: Fermi LAT (Atwood et al. 2009) and 4FGL-DR4 (Ballet et al. 2023), from the Fermi Science Support Center and HEASARC; Gaia DR4 (ESA/Gaia/DPAC); ZTF (Bellm et al. 2019) via SNAD (Malanchev et al. 2023).
