---
parent: j2309-0004-heavy-companion
id: swing-holds-soar-speeds-have-a-star-only-error
title: "The fast swing holds, and the SOAR speeds that disagree have an error of their own"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "K2 light alone gives a swing of 218 to 242 ± 35 km/s (entry 200 ± 10). The wave is not a spacecraft effect. We reduced the raw SOAR frames again: the 27-minute delay is gone, but their mean speed is 45 km/s off although the wavelengths are right."
reproduce:
  command: cd findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/run.sh
      label: "Runs every test"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/noir.py
      label: "Lists the raw SOAR frames"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/reduce.py
      label: "Raw SOAR frames to spectra"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/reduce.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/soar_frames.csv
      label: "Times, light and lamp shifts of the frames"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/zero.py
      label: "Wavelength scale against moonlight"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/zero.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/soarv.py
      label: "Speeds from the SOAR spectra"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/soarv.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/soar_v.csv
      label: "New SOAR speeds"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/orbit2.py
      label: "Orbit fits"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/orbit2.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/joint2.py
      label: "SDSS and SOAR together"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/joint2.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/nights.py
      label: "Each SOAR night alone"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/nights.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/slit.py
      label: "Star drifting off the slit"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/slit.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/moon.py
      label: "Moonlight left in"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/moon.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/light.py
      label: "Waves in four K2 light curves"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/light.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/ground.py
      label: "Waves in ZTF and Gaia"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/ground.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/getk2.py
      label: "Fetches neighbour stars"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/ctl.py
      label: "Neighbour stars and the pointing"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/ctl.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/ctl_k2.csv
      label: "Waves of the neighbour stars"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/beam.py
      label: "Doppler factor from the spectrum"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/beam.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/speed.py
      label: "Swing from Doppler brightening"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/speed.txt
      label: "Its output"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/pts_curve.csv
      label: "Curve of the plot"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/pts_sdss.csv
      label: "Points, SDSS"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/pts_new.csv
      label: "Points, SOAR new"
    - path: findings/followups/j2309-0004-heavy-companion/code/swing-holds-soar-speeds-have-a-star-only-error/pts_pub.csv
      label: "Points, SOAR published"
  data_inputs: "Raw SOAR/Goodman frames of programme SO2018B-002 (NOIRLab archive); K2 campaign 12 light curves (MAST); SDSS DR17 spectrum; Gaia DR4 epoch photometry; ZTF and SDSS tables of the entry; Kitt Peak solar atlas (Kurucz)"
plot:
  mode: scatter
  x_label: "Phase (0 = fastest approach)"
  y_label: "Velocity (km/s)"
  series:
    - label: "SDSS (entry)"
      color: "#2855A7"
      style: points
      points:
        - [0.249, -69.9, 9.5]
        - [0.2737, -40.9, 10.6]
        - [0.2982, -7.6, 9.3]
        - [0.3237, 20.0, 9.2]
        - [0.56, 113.7, 9.3]
        - [0.7078, -9.9, 29.0]
        - [0.9955, -277.4, 8.6]
    - label: "SOAR, our new reduction"
      color: "#C2410C"
      style: points
      points:
        - [0.9303, -261.4, 20.1]
        - [0.9761, -263.1, 10.9]
        - [0.0211, -265.9, 8.1]
        - [0.0662, -265.3, 5.8]
        - [0.1115, -243.0, 5.9]
        - [0.1566, -200.5, 6.7]
        - [0.1885, -172.1, 6.4]
        - [0.2271, -140.4, 11.3]
        - [0.2656, -101.3, 10.3]
        - [0.3041, -79.3, 17.4]
        - [0.3426, -15.6, 22.9]
        - [0.3816, 5.1, 27.5]
    - label: "SOAR, published 2022"
      color: "#7C7C7C"
      style: points
      points:
        - [0.9303, -158.5, 14.4]
        - [0.9761, -215.1, 15.6]
        - [0.0211, -241.9, 12.4]
        - [0.0662, -233.9, 7.7]
        - [0.1115, -218.5, 6.2]
        - [0.1566, -176.2, 5.7]
        - [0.1885, -143.4, 7.6]
        - [0.2271, -109.2, 7.3]
        - [0.2656, -61.8, 8.0]
        - [0.3041, -32.8, 11.2]
        - [0.3426, 40.7, 16.0]
        - [0.3816, 29.8, 16.4]
    - label: "Orbit from SDSS"
      color: "#2855A7"
      style: line
      points:
        - [0.0, -275.2]
        - [0.0167, -274.0836]
        - [0.0333, -270.7465]
        - [0.05, -265.2253]
        - [0.0667, -257.5806]
        - [0.0833, -247.896]
        - [0.1, -236.2777]
        - [0.1167, -222.8529]
        - [0.1333, -207.7688]
        - [0.15, -191.1906]
        - [0.1667, -173.3]
        - [0.1833, -154.2929]
        - [0.2, -134.3777]
        - [0.2167, -113.7724]
        - [0.2333, -92.7029]
        - [0.25, -71.4]
        - [0.2667, -50.0971]
        - [0.2833, -29.0276]
        - [0.3, -8.4223]
        - [0.3167, 11.4929]
        - [0.3333, 30.5]
        - [0.35, 48.3906]
        - [0.3667, 64.9688]
        - [0.3833, 80.0529]
        - [0.4, 93.4777]
        - [0.4167, 105.096]
        - [0.4333, 114.7806]
        - [0.45, 122.4253]
        - [0.4667, 127.9465]
        - [0.4833, 131.2836]
        - [0.5, 132.4]
        - [0.5167, 131.2836]
        - [0.5333, 127.9465]
        - [0.55, 122.4253]
        - [0.5667, 114.7806]
        - [0.5833, 105.096]
        - [0.6, 93.4777]
        - [0.6167, 80.0529]
        - [0.6333, 64.9688]
        - [0.65, 48.3906]
        - [0.6667, 30.5]
        - [0.6833, 11.4929]
        - [0.7, -8.4223]
        - [0.7167, -29.0276]
        - [0.7333, -50.0971]
        - [0.75, -71.4]
        - [0.7667, -92.7029]
        - [0.7833, -113.7724]
        - [0.8, -134.3777]
        - [0.8167, -154.2929]
        - [0.8333, -173.3]
        - [0.85, -191.1906]
        - [0.8667, -207.7688]
        - [0.8833, -222.8529]
        - [0.9, -236.2777]
        - [0.9167, -247.896]
        - [0.9333, -257.5806]
        - [0.95, -265.2253]
        - [0.9667, -270.7465]
        - [0.9833, -274.0836]
        - [1.0, -275.2]
evidence:
  - label: "Swing from Doppler brightening in K2 light"
    value: "242 ± 36 (EVEREST), 218 ± 33 km/s (K2SFF); entry 200 ± 10"
  - label: "Same wave in 33 neighbour stars"
    value: "none; largest 0.4 against 4.3 thousandths"
  - label: "Delay of the SOAR speeds"
    value: "+5 ± 7 minutes after a new reduction; +27 ± 6 as published"
  - label: "Mean speed, SOAR re-reduced against SDSS"
    value: "−116 ± 5 against −71 ± 4 km/s"
  - label: "SOAR wavelength scale, from moonlight"
    value: "0.3 km/s, scatter 3.7"
  - label: "Swing from SOAR alone, re-reduced"
    value: "158 ± 7 km/s; still low, cause not proven"
---

## Findings

**The entry holds.** EPIC 246429212 is a stripped star with an unseen partner. The entry finds an orbit of 11.735 hours and a swing of K = 200 ± 10 km/s from seven SDSS exposures. Twelve SOAR speeds published in 2022 give only 162 ± 6 km/s, which the entry could not explain. We tested the swing in a way that needs no spectra of the orbit, and we reduced the raw SOAR frames again.

**The light alone favours the fast swing.** A star looks slightly brighter when it moves towards us. In the K2 data this wave gives the speed directly.

| Source of the swing | K (km/s) |
|---|---|
| Entry, SDSS spectra | 200 ± 10 |
| **K2 light, EVEREST** | **242 ± 36** |
| **K2 light, K2SFF** | **218 ± 33** |
| SOAR, published | 162 ± 6 |
| SOAR, our new reduction | 158 ± 7 |

The two K2 values come from the same images, so they are not two independent tests. A swing of 162 is 1.7 to 2.2 errors below them. That is support for the entry, not proof.

**The SOAR speeds have an error that touches only the star.** Our new reduction changes three things:

| | Published | New reduction |
|---|---|---|
| Delay against the entry's orbit | 27 ± 6 minutes | 5 ± 7 minutes |
| chi2 on the entry's clock (12 speeds) | 37.2 | 4.9 |
| Mean speed of the pair (SDSS: −71 ± 4) | −82 ± 4 | −116 ± 5 |

So the delay that puzzled the entry is gone. The low swing is not. But the new mean speed is 45 km/s away from the SDSS value, and a pair of stars has only one mean speed. The wavelength scale is not the reason: the moonlit sky in the same frames has the right speed to within 0.3 km/s (scatter 3.7). Something shifts the star and not the sky.

**This matters for the swing.** SOAR never saw the star when it recedes fastest, so its swing depends on the mean speed. With the SDSS mean speed held, the August night gives K = 212 ± 4 and the September night 205 ± 14 (formal errors). Without it, they give the low value. We would not use the SOAR data to argue for a lighter partner.

## How we did it

**Doppler brightening.** We fitted waves with one and two maxima per orbit, on the entry's clock. The first one is 1.53 ± 0.20 (EVEREST) and 1.38 ± 0.19 (K2SFF) thousandths, in step with the approach. To turn this into a speed we need the colour of the star. Its SDSS spectrum and SDSS colours give a factor of 1.84 and 1.97; we used 1.90 ± 0.12.

**SOAR.** We used the 12 raw frames and 14 lamp frames from the NOIRLab archive. The lamp lines fit to 1.6 km/s. The speeds come from six hydrogen lines, with one shape per line for all frames. Our mid-exposure times agree with the published ones.

## Controls

**Is the K2 wave made by the spacecraft?** The entry does not discuss this. K2 fired its thrusters about every 5.9 hours, and half of this orbit is 5.87 hours. In the pointing record of this star the strongest cycle is 4.088 per day; the star's wave has 4.090. K2 cannot tell these two apart. So we measured 33 neighbour stars in the same way.

| | Once per orbit | Twice per orbit |
|---|---|---|
| This star (EVEREST, thousandths) | 1.55 | 4.32 |
| Neighbours, middle value | 0.02 | 0.02 |
| Neighbours, largest | 0.30 | 0.39 |

None shows it, and K2SFF gives the same answer. ZTF, from the ground, also sees the wave of two maxima: 4.7 ± 1.3 in green and 5.8 ± 1.3 in red. The wave belongs to the star.

**Is it moonlight?** The SOAR frames were taken near full moon. We put part of the moonlight back into our spectra. This does not turn our speeds into the published ones.

**Does the star drift off the slit?** Its light changes about sixfold in each night, while the sky stays constant. A star at the edge of a 1-arcsecond slit can get a false speed of about 35 to 45 km/s. That is close to what September needs. But this idea does not pass our tests. The August speeds match the SDSS orbit better without it (chi2 16 against 28). If we shuffle the light values, 60 of 200 shuffles fit as well. So it is possible, not shown.

**The entry's own code** gives the entry's numbers again.

## Limits

- We do not know what shifts the SOAR star light. If each night may have its own shift, SOAR still prefers 154 ± 12.
- The SDSS result rests on seven exposures. We did not measure them again with a new method; the entry reports four.
- The error of the K2 swing includes the noise at nearby frequencies and the colour factor, but not a possible spot on the star.
- Gaia DR4 brightness is too noisy for the smaller wave. DESI DR1 has no spectrum of this star.

## Next steps

- One night of spectra around the fastest recession (phase 0.5) would settle the swing. SDSS predicts +132 km/s there. Our SOAR fit predicts +42.
