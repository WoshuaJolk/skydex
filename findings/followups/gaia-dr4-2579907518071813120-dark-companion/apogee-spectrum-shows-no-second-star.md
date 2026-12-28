---
parent: gaia-dr4-2579907518071813120-dark-companion
id: apogee-spectrum-shows-no-second-star
title: "TYC 616-898-1: the APOGEE spectrum shows no second star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry left one test open: a second set of lines in the APOGEE spectrum. We searched and found none. Any ordinary star above about 0.45 suns would show. That removes a pair of K dwarfs and a white dwarf with a 0.5-sun star."
reproduce:
  command: cd findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star && python3 lst.py; python3 fetch.py; python3 go.py; python3 inj.py; python3 lim.py; python3 mass.py; python3 gaia.py
  files:
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/plan.txt
      label: "Rules fixed before looking at the star"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/lst.py
      label: "Picks the star, 60 similar stars and the companion patterns"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/list.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/fetch.py
      label: "Fetches the APOGEE spectra"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/so.py
      label: "Search for a second star in one spectrum"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/go.py
      label: "Runs it on every star"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/go.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/peaks.csv
      label: "Strongest peak per star and companion type"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/inj.py
      label: "Fake companions"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/inj.csv
      label: "Their results"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/lim.py
      label: "Share of fakes found"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/lim.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/limA.txt
      label: "Share of fakes found in the harsher test (ABS=8 python3 inj.py)"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/mass.py
      label: "Light share to stellar mass"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/gaia.py
      label: "Gaia DR3 signs of duplicity"
    - path: findings/followups/gaia-dr4-2579907518071813120-dark-companion/code/apogee-spectrum-shows-no-second-star/gaia.csv
      label: "Their results"
  data_inputs: "SDSS DR17 APOGEE spectra (aspcapStar files); 2MASS; Gaia DR3"
plot:
  mode: scatter
  x_label: "Strongest second star: share of the infrared light (%)"
  y_label: "Strength of the signal (sigma)"
  series:
    - label: "60 similar stars"
      color: "#8a94a6"
      style: points
      points:
        - [1.69, 4.1]
        - [0.25, 1.8]
        - [1.25, 7.3]
        - [0.98, 3.2]
        - [0.77, 4.8]
        - [0.36, 2.4]
        - [0.37, 2.1]
        - [0.54, 3.0]
        - [0.64, 4.0]
        - [1.15, 5.3]
        - [0.83, 3.9]
        - [0.51, 3.0]
        - [0.82, 4.9]
        - [0.66, 4.5]
        - [9.84, 44.3]
        - [7.15, 35.0]
        - [0.67, 4.4]
        - [0.67, 3.1]
        - [0.49, 4.2]
        - [0.62, 3.3]
        - [0.69, 4.8]
        - [0.83, 3.1]
        - [0.96, 4.8]
        - [4.1, 26.3]
        - [0.67, 2.9]
        - [0.78, 3.0]
        - [0.79, 2.0]
        - [0.59, 2.9]
        - [9.42, 35.2]
        - [3.38, 15.2]
        - [0.61, 3.4]
        - [1.74, 8.9]
        - [6.33, 38.0]
        - [7.31, 34.3]
        - [6.96, 38.6]
        - [0.9, 3.8]
        - [0.54, 3.5]
        - [1.12, 3.6]
        - [0.76, 2.9]
        - [9.06, 51.2]
        - [2.21, 6.7]
        - [0.44, 2.4]
        - [0.63, 3.3]
        - [5.72, 28.1]
        - [1.02, 6.3]
        - [5.98, 36.1]
        - [1.14, 4.7]
        - [0.97, 4.5]
        - [0.6, 3.1]
        - [0.61, 3.2]
        - [5.71, 22.4]
        - [0.96, 5.1]
        - [0.35, 2.4]
        - [0.96, 4.5]
        - [4.48, 14.8]
        - [2.83, 13.2]
        - [0.7, 3.3]
        - [0.77, 4.4]
        - [0.77, 3.2]
        - [7.38, 48.8]
    - label: "TYC 616-898-1"
      color: "#ff9f43"
      style: points
      points:
        - [0.48, 2.6]
    - label: "Detection level"
      color: "#3aa0ff"
      style: line
      points:
        - [0, 6]
        - [11, 6]
evidence:
  - label: "Strongest signal of a second star"
    value: "2.6 sigma (typical for a single star)"
  - label: "Fake companions with 5% of the light"
    value: "95 to 99% found"
  - label: "Fake companions with 3% of the light"
    value: "84 to 92% found"
  - label: "Ordinary star ruled out above"
    value: "0.45 suns (0.36 for the 3% level)"
  - label: "Two equal K dwarfs would give"
    value: "over 20% of the light each"
  - label: "Real binaries found among 60 similar stars"
    value: "15 strong ones; Gaia sees signs in 12"
---

This star swings around an unseen object of about 1.45 suns. The entry says: "I did not search the APOGEE spectrum for a second set of lines". We did that search.

## Findings

**There is no second star in the spectrum.** We looked for five kinds of companion, from 3700 to 5200 K, at speeds up to 200 km/s from the visible star. The strongest signal is 2.6 sigma. Of 60 similar stars, 54 have a stronger one.

**The search would have seen it.** We added fake companions to the spectrum and searched again:

| Share of the infrared light | Fakes found | Harsher test | An ordinary star with this share |
|---|---|---|---|
| 1% | 9% | 6% | about 0.2 suns |
| 2% | 69% | 51% | 0.30 suns |
| 3% | 92% | 84% | 0.36 suns |
| 5% | 99% | 95% | 0.45 suns |

*Added later on 28 December 2026: the harsher test.* SDSS fits its model without knowing about a companion, so the model can hide part of one. In the harsher test the star's own model may also change in eight ways. The strongest signal in the real spectrum stays low, at 2.7 sigma, and the conclusions do not change.

**What this rules out:**

| Companion | Entry | With the APOGEE spectrum |
|---|---|---|
| Two equal ordinary stars | Excluded by the wobble | Excluded again, on separate data. Each would give over 20% of the light |
| Dark object with a 0.5-sun star | Fits as well as one dark object | Excluded. The star would give 6.7% |
| White dwarf with a star below about 0.36 suns | Possible | Still possible |
| Two white dwarfs, or one near the mass limit | Possible | Still possible |
| Neutron star | Possible | Still possible |

So the case for a compact object is stronger, but the choice between white dwarf and neutron star is still open. If a white dwarf has a faint red dwarf beside it, the white dwarf itself must be heavy, about 1.0 to 1.1 suns or more.

**The entry's own fit reproduces.** We ran its script again and got the same orbit (12.3 years) and the same mass (1.45, 1.39 to 1.51).

## How we did it

- We took the APOGEE spectrum (one visit, signal-to-noise 116) and its best single-star model from SDSS DR17.
- We subtracted the model. What is left should be noise, plus a second star if there is one.
- Such models leave similar errors in similar stars. We learned those errors from 60 stars of the same type and removed them.
- Then we fitted the pattern "companion minus star" at every speed. Patterns come from APOGEE models of real dwarfs.
- We turned light shares into masses with the 2MASS brightness, the entry's distance of 331 pc and the relation of Mann et al. (2019).

## Controls

- **Real binaries.** 15 of the 60 similar stars show a second star at more than 13 sigma, with up to 10% of the light. Nine of these are listed as binaries in Gaia DR3. Three more have changing Gaia velocities or a poor Gaia position fit. Of the 41 stars without a signal, two are listed.
- **Fakes in other stars.** The same fakes in eight other stars are found a little less often: 88% at 3% of the light and 96% at 5%.
- **Fast rotation.** The numbers above include fakes blurred by 15 and 30 km/s, as expected for a star in a tight pair.

## Limits

- **We changed one rule.** Before looking we set the detection level at the strongest signal of the similar stars. That made no sense once we saw that many of them are real binaries. We then chose 6 sigma. The star lies far below either level.
- We planned six companion types, but the archive gave no star for the coolest one (3400 K). Red dwarfs below about 0.4 suns are that cool, so the 0.36-sun limit is less sure than the 0.45 one.
- A companion with the same speed as the visible star is harder to see. At 5% of the light we still find 13 of 15 such fakes. The two missed ones are the warmest types with fast rotation.
- We could not redo SDSS's own model fit with the fakes added. The harsher test stands in for it. For companions within 20 km/s of the star's own speed it finds 80% at 5% of the light and 58% at 3%.
- The spectrum is one visit from December 2020.

## Next steps

- **Velocities from mid-2027 to mid-2028,** as the entry says. They fix the orbit and the companion mass.
- **A better mass for the visible star.** The white dwarf option lives or dies with it.
- **A deeper infrared spectrum.** It could reach fainter red dwarfs.
