---
parent: hd-181327-astrometric-planet-candidate
id: line-shape-boost-in-the-speeds-does-not-hold
title: "HD 181327: the HARPS speeds stay neutral, and their line-shape boost does not hold"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "A line-shape correction lifts the HARPS odds for the planet to 2.4 (log), and few shuffled nights match that. But it needs a slope of about -0.4, and single nights show -0.12. With that slope the odds are near 0.6."
reproduce:
  command: cd findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/orbit.py
      label: "Reads the Gaia tables"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/red.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/post.py
      label: "Orbits allowed by Gaia, with or without the 1991 position"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/post.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/dace.py
      label: "Reads the DACE speeds"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/odds.py
      label: "Odds of the orbit from the speeds, nights left out"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/odds.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/ctl.py
      label: "Shuffled nights and planted planets"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/ctl3.py
      label: "The same without the 2003 nights"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/many.py
      label: "Six possible corrections"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/sum.py
      label: "Summary of the controls"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/sum.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/slope.py
      label: "Slope of the correction inside and between nights"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/slope.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/dilute.py
      label: "Effect of noise on that slope"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/dilute.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/rv.py
      label: "Same odds with the RVBank speeds"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/rv.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/fut.py
      label: "What more nights would give"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/fut.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/pts.py
      label: "Points of the plot"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/pts.txt
      label: "Its output"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/pts_all.csv
      label: "Odds, all nights"
    - path: findings/followups/hd-181327-astrometric-planet-candidate/code/line-shape-boost-in-the-speeds-does-not-hold/pts_no3.csv
      label: "Odds, without 2003"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); Hipparcos 2007 position; 66 HARPS speeds with line shapes (DACE); RVBank speeds (VizieR J/A+A/636/A74); ESO archive listings"
plot:
  mode: scatter
  x_label: "Slope of the line-shape correction"
  y_label: "Log odds of the planet from the speeds"
  series:
    - label: "All 28 nights"
      color: "#2855A7"
      style: line
      points:
        - [-0.75, 1.727]
        - [-0.7, 1.936]
        - [-0.65, 2.124]
        - [-0.6, 2.279]
        - [-0.55, 2.387]
        - [-0.5, 2.433]
        - [-0.45, 2.405]
        - [-0.4, 2.294]
        - [-0.35, 2.1]
        - [-0.3, 1.832]
        - [-0.25, 1.51]
        - [-0.2, 1.163]
        - [-0.15, 0.823]
        - [-0.1, 0.515]
        - [-0.05, 0.255]
        - [0.0, 0.045]
        - [0.05, -0.119]
        - [0.1, -0.245]
        - [0.15, -0.341]
        - [0.2, -0.412]
    - label: "Without the two 2003 nights"
      color: "#C2410C"
      style: line
      points:
        - [-0.75, 0.577]
        - [-0.7, 0.669]
        - [-0.65, 0.752]
        - [-0.6, 0.818]
        - [-0.55, 0.865]
        - [-0.5, 0.886]
        - [-0.45, 0.881]
        - [-0.4, 0.847]
        - [-0.35, 0.787]
        - [-0.3, 0.706]
        - [-0.25, 0.609]
        - [-0.2, 0.503]
        - [-0.15, 0.394]
        - [-0.1, 0.286]
        - [-0.05, 0.183]
        - [0.0, 0.088]
        - [0.05, 0.003]
        - [0.1, -0.071]
        - [0.15, -0.135]
        - [0.2, -0.19]
evidence:
  - label: "Our orbit from Gaia and the 1991 position"
    value: "5.0 years (4.3 to 6.1), 2.0 Jupiters (1.7 to 2.5); entry 4.8 years, 1.9"
  - label: "Log odds from the speeds, no correction"
    value: "0.1 to 0.2 (entry 0.2)"
  - label: "Log odds with the line-shape correction"
    value: "2.1 to 2.5 (entry 1.4 to 4.3, depending on the data used)"
  - label: "Without the two nights of 2003"
    value: "0.8 to 1.0"
  - label: "Slope the odds ask for"
    value: "about -0.4 to -0.5"
  - label: "Slope inside single nights"
    value: "-0.09 ± 0.09, or -0.12 after allowing for noise"
  - label: "Planted planets, no correction"
    value: "2.6 typical, but 26% give no more than the real nights"
---

## Findings

**The entry is right to call the HARPS speeds neutral. Its own table holds a stronger number, up to 4.3 in favour of the planet, that the text does not discuss. We tested that number, and it does not hold.** It comes from correcting the speeds for changes in the shape of the spectral lines. The correction that gives the high odds is much stronger than the one the star shows inside single nights.

All odds here are natural logarithms: 0 is neutral, 3 is 20 to 1 for the planet, and −3 is 20 to 1 against it.

**1. The orbit from Gaia.** With our own code we find the same orbit as the entry. With the 1991 Hipparcos position, moved by the offset of the entry, we get 5.0 years (4.3 to 6.1) and 2.0 Jupiter masses (1.7 to 2.5). The entry has 4.8 years and 1.9.

**2. What the speeds say.** We asked if this orbit helps to explain the 66 HARPS speeds, taken on 28 nights from 2003 to 2017.

| Speeds | Gaia only | Gaia and 1991 position |
|---|---|---|
| No correction | 0.2 | 0.1 |
| Line-shape correction, slope free | **2.1** | **2.5** |
| The same, without the two nights of 2003 | 0.8 | 1.0 |
| The same, without one night of July 2015 | −0.2 | 0.2 |

The entry has 0.2 and 2.4 for the case in the first column, so we agree on the numbers.

**3. Is the 2.5 luck?** Not in a simple way. We shuffled the nights 450 times, and only 3 gave odds as high. We also tried five corrections (line shape, width, depth, and two activity signs) and no correction. The best of these six was as good as the real one in 3 of 390 shuffles. Planets planted in shuffled nights typically give 3.2 with this correction. So the number deserved a closer look.

**4. The correction is too strong.** Several speeds were often taken in one night. A planet with a period of years cannot move the star in that time, so these changes show what the star itself does.

| Slope (m/s of speed per m/s of line shape) | Value |
|---|---|
| Inside single nights, 61 speeds in 23 nights | −0.09 ± 0.09 |
| The same, after allowing for noise in the line shapes | −0.12 |
| Between nights, no planet | −0.28 ± 0.12 |
| Slope with the highest odds for the planet | −0.4 to −0.5 |

If the true slope were −0.4, we should have measured −0.30 inside the nights. Our value is 2.3 sigma away from that. A slope of −0.45 also makes the nights noisier, not quieter: the scatter grows from 15.7 to 16.9 m/s. With a slope of −0.12, the odds are only about 0.6.

**So the speeds neither support nor exclude the planet.**

## What "neutral" means here

| Test, no correction, Gaia and 1991 position | Middle | 16% to 84% |
|---|---|---|
| Shuffled nights, no planet | −1.4 | −2.0 to −0.4 |
| Planted planets | 2.6 | −0.9 to 7.2 |
| **Real nights** | **0.1** | |

The real value lies between the two. About 10% of the shuffles without a planet do as well, and 26% of the planted planets do no better. The two are about equally likely to give a value like ours.

## Controls

- **Other speeds.** The RVBank speeds of the same spectra, on 26 nights without 2003, give −0.4 to 0.4 without a correction and −0.2 to 0.5 with one.
- **The 2003 nights.** They are real spectra of this star, from an early HARPS programme, with the same line width. The second is a single exposure of 82 seconds. Its line shape is −134 ± 49 m/s, while all other nights lie between about −70 and +10. We thought that this point alone made the high odds. It does not: without it the odds are still 1.6 to 2.0.
- **Correction by other signs.** Line width, line depth, the hydrogen line and the calcium lines all give odds between 0.0 and 0.2.

## Limits

- The slope inside a night and the slope between nights need not be the same. Spots that turn with the star could act differently from changes over hours. The test makes the strong correction unlikely, but it does not exclude it.
- With the free correction, the odds rest on only 25 to 42 effective orbits out of 20,000. They can be off by a few tenths.
- We did not test the Gaia signal itself for false alarms again. The entry did that with 3,000 quiet stars.
- We used the offset of the entry for the 1991 position.

## Next steps

- **More nights on HARPS.** The star changes by about 16 m/s from night to night, so nights count, not exposures. We simulated 20 new nights in 2027 and 2028. A real planet would then typically give odds of 6.7, and above 3 in 69% of cases. To speak against the planet takes longer: even 60 nights over three years give odds below −3 in only 43% of cases without a planet.
- **FEROS.** The ESO archive holds 21 reduced FEROS spectra from 2017 and 2018, which the entry does not mention. In a simulation, they would raise the typical odds of a real planet from 2.7 to 4.0. This assumes that the drift of FEROS can be removed to about 12 m/s, which is not sure for lines this broad.
- **Report the slope.** Future fits should fix the slope of the correction from changes inside single nights, or state which slope the fit chose.
