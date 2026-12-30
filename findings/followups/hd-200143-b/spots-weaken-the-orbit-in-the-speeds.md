---
parent: hd-200143-b
id: spots-weaken-the-orbit-in-the-speeds
title: "Spots on the star weaken the case for an orbit in the speeds, but do not remove it"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The speeds jump by 57 m/s in three days because of spots. With noise that follows the spin of the star, the preference for an orbit over a trend falls from 10.8 to 3.1. Spots alone rarely copy the signal, so the candidate stays open."
reproduce:
  command: cd findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/lst.py
      label: "Lists the HARPS spectra"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/lst.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/lst.csv
      label: "The list"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/orbit.py
      label: "Helper: Gaia visits and orbit columns"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/entry_check.txt
      label: "Output of the code of the entry"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/rvs.py
      label: "Speeds from the spectra"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/rvs.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/rvs.json
      label: "Our speeds"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/act.py
      label: "Activity of the star"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/act.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/gaia.py
      label: "Bend of the path in Gaia"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/gaia.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/spin.py
      label: "Spin of the star"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/spin.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/gp.py
      label: "Model comparison with spot noise"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/gp.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/sim.py
      label: "Fake speeds"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/sim.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/check16.py
      label: "Forecast for 2016"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/check16.txt
      label: "Its output"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/pts_a.csv
      label: "Points, 2004 and 2005"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/pts_b.csv
      label: "Points, 2006 and 2013"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/pts_c.csv
      label: "Point, 2016"
    - path: findings/followups/hd-200143-b/code/spots-weaken-the-orbit-in-the-speeds/pts_curve.csv
      label: "Curve of the plot"
  data_inputs: "31 public HARPS spectra of HD 200143 listed, 30 used (ESO archive); supplement of Mitra and Cao (Zenodo 25633601); Gaia DR4 epoch astrometry; TESS light curves (MAST)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Velocity (m/s)"
  series:
    - label: "Our speeds, 2004 and 2005"
      color: "#2855A7"
      style: points
      points:
        - [2004.386, 10.2]
        - [2004.394, 0.5]
        - [2004.397, 0.0]
        - [2004.405, -17.9]
        - [2004.408, -17.0]
        - [2004.419, 17.5]
        - [2004.421, 5.6]
        - [2004.536, 8.9]
        - [2004.539, 11.1]
        - [2004.544, -10.1]
        - [2004.55, -9.8]
        - [2004.612, 29.4]
        - [2004.706, 9.6]
        - [2004.708, 19.7]
        - [2004.713, 35.5]
        - [2004.716, 25.0]
        - [2004.719, -2.9]
        - [2004.722, -21.2]
        - [2004.727, -7.5]
        - [2004.73, 10.1]
        - [2004.733, 15.7]
        - [2004.735, -0.8]
        - [2004.927, 2.6]
        - [2004.932, -13.5]
        - [2005.273, -18.1]
        - [2005.492, 1.5]
    - label: "Our speeds, 2006 and 2013"
      color: "#C2410C"
      style: points
      points:
        - [2006.349, -42.1]
        - [2006.371, -33.6]
        - [2013.568, -10.0]
    - label: "2016, not used by the entry"
      color: "#7C3AED"
      style: points
      points:
        - [2016.383, -13.3]
    - label: "Best orbit of the entry"
      color: "#7C7C7C"
      style: line
      points:
        - [2004.0, -3.8]
        - [2004.08, -1.8]
        - [2004.17, 0.3]
        - [2004.25, 2.2]
        - [2004.33, 4.0]
        - [2004.42, 5.4]
        - [2004.5, 6.3]
        - [2004.58, 6.6]
        - [2004.67, 6.1]
        - [2004.75, 4.8]
        - [2004.83, 2.9]
        - [2004.92, 0.5]
        - [2005.0, -2.3]
        - [2005.08, -5.1]
        - [2005.17, -7.9]
        - [2005.25, -10.6]
        - [2005.33, -13.2]
        - [2005.42, -15.5]
        - [2005.5, -17.6]
        - [2005.58, -19.5]
        - [2005.67, -21.3]
        - [2005.75, -22.8]
        - [2005.83, -24.2]
        - [2005.92, -25.5]
        - [2006.0, -26.6]
        - [2006.08, -27.7]
        - [2006.17, -28.6]
        - [2006.25, -29.4]
        - [2006.33, -30.2]
        - [2006.42, -30.9]
        - [2006.5, -31.5]
        - [2006.58, -32.1]
        - [2006.67, -32.7]
        - [2006.75, -33.1]
        - [2006.83, -33.6]
        - [2006.92, -34.0]
        - [2007.0, -34.4]
        - [2007.08, -34.7]
        - [2007.17, -35.1]
        - [2007.25, -35.4]
        - [2007.33, -35.7]
        - [2007.42, -35.9]
        - [2007.5, -36.1]
        - [2007.58, -36.4]
        - [2007.67, -36.6]
        - [2007.75, -36.7]
        - [2007.83, -36.9]
        - [2007.92, -37.1]
        - [2008.0, -37.2]
        - [2008.08, -37.4]
        - [2008.17, -37.5]
        - [2008.25, -37.6]
        - [2008.33, -37.7]
        - [2008.42, -37.8]
        - [2008.5, -37.9]
        - [2008.58, -38.0]
        - [2008.67, -38.0]
        - [2008.75, -38.1]
        - [2008.83, -38.1]
        - [2008.92, -38.2]
        - [2009.0, -38.2]
        - [2009.08, -38.3]
        - [2009.17, -38.3]
        - [2009.25, -38.3]
        - [2009.33, -38.3]
        - [2009.42, -38.4]
        - [2009.5, -38.4]
        - [2009.58, -38.4]
        - [2009.67, -38.4]
        - [2009.75, -38.4]
        - [2009.83, -38.4]
        - [2009.92, -38.3]
        - [2010.0, -38.3]
        - [2010.08, -38.3]
        - [2010.17, -38.3]
        - [2010.25, -38.2]
        - [2010.33, -38.2]
        - [2010.42, -38.2]
        - [2010.5, -38.1]
        - [2010.58, -38.1]
        - [2010.67, -38.0]
        - [2010.75, -38.0]
        - [2010.83, -37.9]
        - [2010.92, -37.8]
        - [2011.0, -37.8]
        - [2011.08, -37.7]
        - [2011.17, -37.6]
        - [2011.25, -37.5]
        - [2011.33, -37.4]
        - [2011.42, -37.4]
        - [2011.5, -37.3]
        - [2011.58, -37.2]
        - [2011.67, -37.1]
        - [2011.75, -37.0]
        - [2011.83, -36.8]
        - [2011.92, -36.7]
        - [2012.0, -36.6]
        - [2012.08, -36.5]
        - [2012.17, -36.4]
        - [2012.25, -36.2]
        - [2012.33, -36.1]
        - [2012.42, -35.9]
        - [2012.5, -35.8]
        - [2012.58, -35.6]
        - [2012.67, -35.5]
        - [2012.75, -35.3]
        - [2012.83, -35.1]
        - [2012.92, -34.9]
        - [2013.0, -34.7]
        - [2013.08, -34.5]
        - [2013.17, -34.3]
        - [2013.25, -34.1]
        - [2013.33, -33.9]
        - [2013.42, -33.7]
        - [2013.5, -33.4]
        - [2013.58, -33.2]
        - [2013.67, -32.9]
        - [2013.75, -32.7]
        - [2013.83, -32.4]
        - [2013.92, -32.1]
        - [2014.0, -31.8]
        - [2014.08, -31.5]
        - [2014.17, -31.1]
        - [2014.25, -30.8]
        - [2014.33, -30.4]
        - [2014.42, -30.1]
        - [2014.5, -29.7]
        - [2014.58, -29.2]
        - [2014.67, -28.8]
        - [2014.75, -28.4]
        - [2014.83, -27.9]
        - [2014.92, -27.4]
        - [2015.0, -26.8]
        - [2015.08, -26.3]
        - [2015.17, -25.7]
        - [2015.25, -25.0]
        - [2015.33, -24.4]
        - [2015.42, -23.7]
        - [2015.5, -22.9]
        - [2015.58, -22.1]
        - [2015.67, -21.2]
        - [2015.75, -20.3]
        - [2015.83, -19.3]
        - [2015.92, -18.3]
        - [2016.0, -17.2]
        - [2016.08, -15.9]
        - [2016.17, -14.6]
        - [2016.25, -13.2]
        - [2016.33, -11.7]
        - [2016.42, -10.1]
        - [2016.5, -8.4]
        - [2016.58, -6.5]
        - [2016.67, -4.6]
        - [2016.75, -2.6]
        - [2016.83, -0.5]
        - [2016.92, 1.5]
        - [2017.0, 3.3]
evidence:
  - label: "Orbit against a trend, BIC difference"
    value: "10.8 with random noise (entry 10.9); 3.1 with noise that follows the spin"
  - label: "Orbit against no change in speed"
    value: "14.8 with random noise; 2.0 with noise that follows the spin"
  - label: "Without the two nights of 2006"
    value: "no preference (−0.6)"
  - label: "New 2016 spectrum"
    value: "−13 ± 15 m/s; a trend predicts −40, no change −4"
  - label: "Spots alone as high as the real star"
    value: "0.2% (6% if the spots are 1.5 times stronger)"
  - label: "Bend of the path in Gaia"
    value: "chi2 better by 46 for two numbers; holds"
  - label: "Mass, 95% range"
    value: "1.1 to 6.9 Jupiters; entry 1.1 to 4.7"
---

## Findings

**The bend in the sky path is real. The case for an orbit in the speeds is much weaker than the published number, but it is not gone.** The entry is careful: it calls the planet unconfirmed and says that the star is active. We checked how much the spots of the star matter. We also used one public spectrum from 2016 that the entry left out.

**1. The star's spots shake the speeds every few days.** We measured the speeds again from 30 public HARPS spectra. They agree with the entry's to 2.3 m/s. In September 2004 the speed fell from +36 to −21 m/s in only three days. A planet with a period of years cannot do this. TESS shows the spin: the corrected light changes with a period of 8.3 to 8.9 days in sectors 1, 28 and 68. Sector 27 gives no clear period, and sector 95 gives 7.6 days.

**2. The entry treats this shaking as random noise. It is not random.** Two nights that are close in time share the same spots. So 26 spectra from 2004 and 2005 count for less than 26 separate points. We kept the entry's own code and data, and changed only the noise: it may now follow the spin of the star.

| Test (positive = orbit preferred) | Random noise (as the entry) | Noise that follows the spin |
|---|---|---|
| Orbit against a straight trend in speed | 10.8 (entry 10.9) | **3.1** |
| Orbit against no change in speed at all | 14.8 | **2.0** |
| Orbit against a curved trend | 2.8 (entry 2.9) | 0.3 |

The numbers are differences in BIC. Above 10 is usually called strong, and 2 to 6 is weak. All three models include the bend that Gaia sees. With our own speeds the middle numbers are 3.4 and 2.2. The noise with the spin also describes the speeds better: −2 ln L falls by 13 to 14, for three more free numbers.

**3. The 2016 spectrum speaks against a straight trend.** The entry stopped before HARPS got new fibres in 2015. After a correction for the new fibres (+15 ± 5 m/s), the speed in May 2016 is −13 ± 15 m/s. A straight trend predicts −40, and a constant speed −4. The orbits of the entry allow anything from −40 to +33. With this point, the orbit gains about one more unit against a trend (4.2).

**4. All depends on two nights in 2006.** They lie 8 days apart, which is about one turn of the star. So the same spots may face us on both nights. Without them, nothing in the speeds asks for an orbit (−0.6 against a trend, −1.7 against no change).

## How often would spots alone do this?

We made 3000 sets of fake speeds for each case, on the real dates, and ran the same comparison. The real speeds give 2.5 in this shorter version of the test.

| Fake star | As high as the real star, noise that follows the spin |
|---|---|
| Spots only | 0.2% |
| Spots and a straight trend | 0.6% |
| Spots 1.5 times stronger | 6% |
| Spots and the planet of the entry | 50% |

So spots as strong as in 2004 rarely copy the signal. This is why we do not call the planet refuted. But the spots of 2006 may have been stronger than in 2004, and two nights cannot tell.

## The planet itself

The mass range hardly changes: 1.6 Jupiters, with a 95% range of 1.1 to 6.9 (entry 1.1 to 4.7). The period stays open, from 6 to 18 years. These ranges include the 2016 spectrum. The mass comes mostly from Gaia.

## How we did it

**Speeds.** Each piece of a spectrum was compared with a mean spectrum that does not contain the same exposure.

**Gaia.** With our own code for the 60 visits that pass our filter, a bend improves chi2 by 46 for two numbers. The entry has 47.4.

**Noise.** We used a Gaussian process, a common tool for spots. Its spin was free around 8.6 days and settled at 9.4 days. Spots lose their pattern after about two weeks.

**Orbits.** We used the 4000 orbits that the entry had drawn without speeds, weighted them with the speeds, and polished the best.

## Controls

- The entry's code gives the entry's numbers on our computer, all four lines.
- Colour of the speeds, calcium, H-alpha and line width do not follow the speeds clearly (chance 13% or more). So we cannot remove the spots with them.

## Limits

- Four free numbers describe the noise. We gave three of them (spin, life of the spots, and the random part) soft limits, with values that are usual for such stars.
- The correction for the new fibres is a typical value for Sun-like stars, not measured for this star.
- The 2016 spectrum is weak (signal to noise 23).
- A bent sky path alone does not say if the companion is a planet.

## Next steps

- Ten spectra spread over one turn of the star (nine days), repeated once a year, would average out the spots. Single visits cannot do it.
