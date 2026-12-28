---
parent: gaia-dr4-ucac4-424-054515
id: apogee-spectra-disfavour-a-hidden-pair-of-stars
title: "UCAC4 424-054515: APOGEE spectra speak against a hidden pair of ordinary stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry could not exclude two faint ordinary stars as the unseen 1.45-sun object. We searched the APOGEE spectra for them and found nothing. The pairs are unlikely, but not strictly excluded. A white dwarf with a faint star stays open."
reproduce:
  command: cd findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars && python3 lst.py; python3 fetch.py; python3 relv.py; python3 go.py; ABS=0 python3 pair.py; ABS=8 python3 pair.py; python3 vpair.py; python3 flags.py; python3 quiet.py
  files:
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/plan.txt
      label: "Rules fixed before looking at the targets"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/lst.py
      label: "Picks the target, similar stars and the companion patterns"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/list.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/fetch.py
      label: "Fetches the APOGEE spectra"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/so.py
      label: "Search for a second star in one spectrum"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/go.py
      label: "Runs it on every star"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/go_giant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/peaks_giant.csv
      label: "Strongest peak per star and companion type"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/relv.py
      label: "Speed of the unseen object on the APOGEE dates"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/relv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/pair.py
      label: "Fake companions in the combined spectrum"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/pair_0.csv
      label: "Results, simple test"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/pair_8.csv
      label: "Results, harsher test"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/vis.py
      label: "Search in the separate visits"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/vpair.py
      label: "Fake companions in the separate visits"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/vpair.csv
      label: "Results"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/vpair.txt
      label: "Shares used in the text"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/flags.py
      label: "Gaia DR3 signs of a binary in the similar stars"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/flags.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/quiet.py
      label: "Shares used in the tables"
    - path: findings/followups/gaia-dr4-ucac4-424-054515/code/apogee-spectra-disfavour-a-hidden-pair-of-stars/quiet.txt
      label: "Its output"
  data_inputs: "SDSS DR17 APOGEE spectra (aspcapStar and apStar files); 2MASS; the orbit in the entry"
plot:
  mode: scatter
  x_label: "Second star: share of the infrared light (%)"
  y_label: "Strength of the signal (sigma)"
  series:
    - label: "75 similar giants"
      color: "#8a94a6"
      style: points
      points:
        - [0.81, 6.4]
        - [0.19, 3.0]
        - [0.35, 4.2]
        - [0.34, 3.3]
        - [0.84, 8.7]
        - [0.11, 1.9]
        - [0.18, 2.6]
        - [-1.09, -5.1]
        - [0.05, 0.6]
        - [0.29, 4.9]
        - [0.76, 6.0]
        - [0.38, 5.2]
        - [0.97, 12.4]
        - [0.1, 2.1]
        - [0.66, 5.5]
        - [1.23, 13.3]
        - [0.31, 4.0]
        - [1.51, 11.5]
        - [0.12, 1.3]
        - [0.36, 3.3]
        - [0.13, 2.3]
        - [0.17, 2.6]
        - [0.55, 5.9]
        - [0.27, 3.8]
        - [0.38, 4.4]
        - [0.86, 8.2]
        - [0.02, 0.3]
        - [0.27, 2.8]
        - [1.16, 10.2]
        - [-0.11, -0.7]
        - [0.27, 3.7]
        - [0.45, 2.6]
        - [0.42, 3.7]
        - [0.3, 5.1]
        - [0.34, 5.0]
        - [0.37, 1.9]
        - [0.8, 10.0]
        - [0.28, 4.4]
        - [0.7, 7.7]
        - [0.14, 1.7]
        - [0.31, 4.7]
        - [0.46, 4.3]
        - [0.89, 5.6]
        - [0.12, 1.3]
        - [0.29, 4.4]
        - [0.85, 10.2]
        - [-0.54, -2.3]
        - [0.25, 4.9]
        - [0.1, 1.4]
        - [0.13, 2.6]
        - [0.91, 8.8]
        - [0.08, 1.2]
        - [-0.35, -1.4]
        - [0.44, 3.5]
        - [0.73, 6.4]
        - [0.62, 9.1]
        - [0.56, 7.2]
        - [0.33, 2.7]
        - [0.12, 0.6]
        - [0.92, 7.9]
        - [0.31, 3.7]
        - [0.65, 10.2]
        - [1.07, 12.9]
        - [0.56, 9.9]
        - [0.17, 2.2]
        - [0.16, 2.5]
        - [0.91, 8.1]
        - [0.86, 7.2]
        - [0.25, 3.0]
        - [0.75, 7.2]
        - [0.67, 3.5]
        - [0.29, 3.7]
        - [1.05, 11.2]
        - [0.39, 4.3]
        - [0.15, 2.3]
    - label: "UCAC4 424-054515"
      color: "#ff9f43"
      style: points
      points:
        - [0.85, 9.6]
    - label: "With 0.85 + 0.60 suns added"
      color: "#2ec27e"
      style: points
      points:
        - [3.61, 26.1]
        - [3.61, 29.0]
        - [3.61, 30.6]
        - [3.61, 32.5]
        - [3.61, 33.1]
        - [3.61, 37.0]
    - label: "With 0.725 + 0.725 suns added"
      color: "#3aa0ff"
      style: points
      points:
        - [4.0, 31.4]
        - [4.0, 34.1]
        - [4.0, 34.6]
        - [4.0, 35.9]
        - [4.0, 36.8]
        - [4.0, 38.9]
evidence:
  - label: "Strongest signal in the combined spectrum"
    value: "9.6 sigma, a common false signal in giants"
  - label: "Two 0.725-sun stars would look this quiet"
    value: "0% of cases (harsher test: 9%)"
  - label: "0.95 + 0.50 suns would look this quiet"
    value: "0% of cases (harsher test: 30%)"
  - label: "White dwarf with a 0.85-sun star"
    value: "0.6% of cases (harsher test: 42%)"
  - label: "Search in the five separate visits"
    value: "Typical: 19 of 40 similar giants show more"
---

This red giant circles an unseen object of about 1.45 suns every 8.7 years. The entry keeps several explanations open. One is a tight pair of faint ordinary stars. Another is a white dwarf with an ordinary star. Both would add some light, so we looked for it in the public APOGEE spectra.

## Findings

**We found no second star.** The strongest signal is 9.6 sigma, 17 km/s from the giant's own speed. That sounds strong, but it is not special: 10 of 75 similar giants show a stronger one. Models of giants leave such false signals close to the giant's own speed.

**A hidden pair of ordinary stars is unlikely.** We added fake companions to similar giants that are as quiet as the target by themselves (15 in the simple test, 13 in the harsher one). This is how often they still look as quiet afterwards:

| Hidden companion (suns) | Infrared light | Simple test | Harsher test |
|---|---|---|---|
| 0.95 + 0.50 | 4.3% | 0% | 30% |
| 0.85 + 0.60 | 3.6% | 0% | 23% |
| 0.725 + 0.725 | 4.0% | 0% | 9% |
| 0.675 + 0.675 | 3.0% | 0% | 21% |
| White dwarf 0.60 + star 0.85 | 2.7% | 0.6% | 42% |
| White dwarf 0.75 + star 0.70 | 1.8% | 5% | 44% |
| White dwarf 0.85 + star 0.60 | 0.9% | 18% | 83% |
| White dwarf 0.95 + star 0.50 | 0.5% | 59% | 90% |
| Nothing added | 0% | 100% | 100% |

A low number means that the companion would normally have been noticed.

- In the simple test, the pairs of ordinary stars are never this quiet.
- In the harsher test we also let the giant's own model change in eight ways. This can hide part of a companion. The truth lies somewhere between the two.
- So we call the ordinary pairs **unlikely, not excluded**.
- A white dwarf with a star below about 0.6 suns cannot be tested this way.

**The separate visits agree, but add little.** Stars in a tight pair move between visits, while the giant's lines stay in place. We subtracted visits from each other. This needs no model of the giant. The result is ordinary: 19 of 40 similar giants show more. With a pair of ordinary stars added, 16 to 30% of the giants that were this quiet would stay so.

## How we did it

- APOGEE saw the star five times from 2012 to 2013. The combined spectrum has a signal-to-noise of 280.
- We subtracted the best single-star model from SDSS DR17. We learned the usual leftovers from 75 similar giants and removed them.
- Then we fitted the pattern "companion minus giant" at every speed up to 250 km/s, for six kinds of companion.
- We rebuilt the orbit from the entry's numbers and the five APOGEE speeds. It tells us how fast the hidden object moved relative to the giant on each date: between -10 and +9 km/s.
- Fake pairs got random inner orbits of 1 to 500 days, seen on the five real dates. Their light comes from standard brightness tables, the 2MASS brightness and the entry's distance.

## Controls

- Every control giant went through the same steps, and each was left out when learning its own leftovers.
- With nothing added, about 80% of the 75 control giants are as quiet as the target. The share is the same for the 65 giants without any sign of a binary in Gaia DR3. So the target looks like an ordinary single giant.
- We also added the fakes to the target itself. Every pair of ordinary stars gave a stronger signal than the real spectrum, in both tests.

## Limits

- The hidden object moves at nearly the same speed as the giant on these dates. This is the hardest case for the search.
- We could not repeat SDSS's own model fit with the fakes added. The harsher test stands in for it.
- Our first plan was a fixed level of 6 sigma, or the strongest signal of clean giants. Giants show many false signals above 6 sigma, so we compare with the control giants directly instead.
- Pairs with long inner orbits are hardest to see. In the harsher test, up to 45% of them stay hidden when the inner orbit is longer than 20 days.
- We used the entry's mass and orbit and did not test them.

## Next steps

- **An infrared spectrum in 2028.** The entry predicts that the giant then moves at about 20 km/s, far from its average speed of 4. The hidden object would be about 30 km/s away from the giant, clear of the false signals. That is a much better test.
- **Infrared interferometry,** as the entry suggests, for the brighter pairs.
