---
parent: halo-dark-companions-five-gaia-dr4
id: masses-hold-a-speed-now-cannot-pick-the-orbit
title: "All five masses hold; for 3200647944384063616 a speed in early 2027 cannot tell the two possible orbits apart"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We fitted the raw Gaia passes again and get companions of 1.26 to 1.37 suns, as the entry does. Gaia spectra are too faint to confirm the speed swing of four stars. One star still has two speeds that disagree by 37 km/s."
reproduce:
  command: cd findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/run.sh
      label: "Runs every test"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/quad.py
      label: "Helper"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/getsp.py
      label: "Helper: raw Gaia spectra"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/both.py
      label: "Helper: orbit model"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/lit.py
      label: "Helper: table of normal stars"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/eem.py
      label: "Helper: table of normal stars"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/small.py
      label: "Helper: orbit from positions only"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/spec.py
      label: "Helper: spectra"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/swing.py
      label: "Helper: spectra"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/swing2.py
      label: "Helper: smooth template"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/hk.py
      label: "Helper: orbit shape and spectra"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/ht.py
      label: "Helper: fit of a fixed template"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/halo.py
      label: "Orbits and companion masses"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/halo.txt
      label: "Its output"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/final.py
      label: "Speed swing in the raw spectra, SDSS speeds, noise test"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/final_stars.txt
      label: "Its output: the five stars"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/final_noise.txt
      label: "Its output: bright star made noisy"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/smooth.py
      label: "Templates of different smoothness"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/smooth.txt
      label: "Its output"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/sdsslist.py
      label: "Fetches SDSS speeds of similar stars"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/match.py
      label: "Finds them in Gaia"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/cmp.py
      label: "Gaia against SDSS for similar stars"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/cmp.txt
      label: "Its output"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/next.py
      label: "Expected speeds on new dates"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/next.txt
      label: "Its output"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/pts_a.csv
      label: "Points of the plot, orbit A"
    - path: findings/followups/halo-dark-companions-five-gaia-dr4/code/masses-hold-a-speed-now-cannot-pick-the-orbit/pts_b.csv
      label: "Points of the plot, orbit B"
  data_inputs: "Gaia DR4 epoch astrometry, epoch spectra and source table; SDSS/SEGUE speeds (DR16); Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Days after 1 January 2027"
  y_label: "Expected speed (km/s)"
  series:
    - label: "Orbit A"
      color: "#2855A7"
      style: line
      points:
        - [-6.0, -15.13]
        - [4.0, -16.46]
        - [14.0, -17.58]
        - [24.0, -18.5]
        - [34.0, -19.23]
        - [44.0, -19.79]
        - [54.0, -20.19]
        - [64.0, -20.44]
        - [74.0, -20.56]
        - [84.0, -20.57]
        - [94.0, -20.48]
        - [104.0, -20.31]
        - [114.0, -20.07]
        - [124.0, -19.77]
        - [134.0, -19.42]
        - [144.0, -19.03]
        - [154.0, -18.6]
        - [164.0, -18.14]
        - [174.0, -17.65]
        - [184.0, -17.15]
        - [194.0, -16.63]
        - [204.0, -16.1]
        - [214.0, -15.55]
        - [224.0, -15.0]
        - [234.0, -14.45]
        - [244.0, -13.89]
        - [254.0, -13.32]
        - [264.0, -12.75]
        - [274.0, -12.19]
        - [284.0, -11.62]
        - [294.0, -11.05]
        - [304.0, -10.49]
        - [314.0, -9.92]
        - [324.0, -9.36]
        - [334.0, -8.8]
        - [344.0, -8.24]
        - [354.0, -7.69]
        - [364.0, -7.14]
        - [374.0, -6.59]
        - [384.0, -6.04]
        - [394.0, -5.5]
        - [404.0, -4.95]
        - [414.0, -4.42]
        - [424.0, -3.88]
        - [434.0, -3.35]
        - [444.0, -2.82]
        - [454.0, -2.29]
        - [464.0, -1.77]
        - [474.0, -1.25]
        - [484.0, -0.73]
        - [494.0, -0.22]
        - [504.0, 0.29]
        - [514.0, 0.8]
        - [524.0, 1.31]
        - [534.0, 1.81]
        - [544.0, 2.31]
        - [554.0, 2.81]
        - [564.0, 3.31]
        - [574.0, 3.8]
        - [584.0, 4.29]
        - [594.0, 4.78]
        - [604.0, 5.26]
        - [614.0, 5.74]
        - [624.0, 6.22]
        - [634.0, 6.7]
        - [644.0, 7.17]
        - [654.0, 7.63]
        - [664.0, 8.09]
        - [674.0, 8.55]
        - [684.0, 9.0]
    - label: "Orbit B"
      color: "#C2410C"
      style: line
      points:
        - [-6.0, -24.41]
        - [4.0, -23.08]
        - [14.0, -21.96]
        - [24.0, -21.04]
        - [34.0, -20.31]
        - [44.0, -19.75]
        - [54.0, -19.35]
        - [64.0, -19.1]
        - [74.0, -18.98]
        - [84.0, -18.97]
        - [94.0, -19.06]
        - [104.0, -19.23]
        - [114.0, -19.47]
        - [124.0, -19.77]
        - [134.0, -20.12]
        - [144.0, -20.51]
        - [154.0, -20.94]
        - [164.0, -21.4]
        - [174.0, -21.89]
        - [184.0, -22.39]
        - [194.0, -22.91]
        - [204.0, -23.44]
        - [214.0, -23.99]
        - [224.0, -24.54]
        - [234.0, -25.09]
        - [244.0, -25.65]
        - [254.0, -26.22]
        - [264.0, -26.79]
        - [274.0, -27.35]
        - [284.0, -27.92]
        - [294.0, -28.49]
        - [304.0, -29.05]
        - [314.0, -29.62]
        - [324.0, -30.18]
        - [334.0, -30.74]
        - [344.0, -31.3]
        - [354.0, -31.85]
        - [364.0, -32.4]
        - [374.0, -32.95]
        - [384.0, -33.5]
        - [394.0, -34.04]
        - [404.0, -34.59]
        - [414.0, -35.12]
        - [424.0, -35.66]
        - [434.0, -36.19]
        - [444.0, -36.72]
        - [454.0, -37.25]
        - [464.0, -37.77]
        - [474.0, -38.29]
        - [484.0, -38.81]
        - [494.0, -39.32]
        - [504.0, -39.83]
        - [514.0, -40.34]
        - [524.0, -40.85]
        - [534.0, -41.35]
        - [544.0, -41.85]
        - [554.0, -42.35]
        - [564.0, -42.85]
        - [574.0, -43.34]
        - [584.0, -43.83]
        - [594.0, -44.32]
        - [604.0, -44.8]
        - [614.0, -45.28]
        - [624.0, -45.76]
        - [634.0, -46.24]
        - [644.0, -46.71]
        - [654.0, -47.17]
        - [664.0, -47.63]
        - [674.0, -48.09]
        - [684.0, -48.54]
evidence:
  - label: "Companions, if dark"
    value: "1.26 to 1.37 suns; entry 1.22 to 1.35"
  - label: "Swing of J0152-2049 in raw spectra"
    value: "24 +- 2 km/s; expected 22.7"
  - label: "Swing of the four faint stars"
    value: "not confirmed"
  - label: "3200647944384063616, Gaia minus SDSS"
    value: "+37 km/s; orbit A expects +15, orbit B -15"
  - label: "Speed on 15 December 2027"
    value: "-8 (orbit A) or -31 km/s (orbit B)"
---

## Findings

The entry lists five halo stars with dark companions of about 1.3 suns. Their orbits come from Gaia positions only (J0152-2049 also has measured speeds). We checked the orbits again and looked for the speed swing in Gaia's raw spectra. We also looked closer at the one star where the entry sees a problem.

**1. All five orbits and masses hold.** We fitted the raw Gaia passes with our own code. We dropped no pass.

| Star (Gaia DR4) | Period (days) | Eccentricity | Companion, ours (68%) | Entry |
|---|---:|---:|---:|---:|
| 1523197786317099008 (ELG-24) | 2631 | 0.86 | 1.36 (1.29 to 1.42) | 1.35 |
| 3200647944384063616 | 1125 | 0.34 | 1.26 (1.21 to 1.31) | 1.22 |
| 5110226962947876096 | 1013 | 0.30 | 1.29 (1.24 to 1.37) | 1.27 |
| 3557553645007308800 | 1021 | 0.55 | 1.37 (1.33 to 1.42) | 1.32 |
| 5136025521527939072 (J0152-2049) | 537 | 0.66 | 1.28 (1.24 to 1.34) | 1.31 |

Masses are in suns. We used the entry's masses for the visible stars and a parallax correction of 0.050 mas. We agree with the entry that none of the five is shown to be above 1.38 suns.

**2. Gaia's spectra cannot confirm the swing of the four faint stars.** The method works on the bright one: it gives a swing of 23.8 and 24.0 km/s with two different templates. The orbit predicts 22.7. The other four are too faint.

| Star | Expected swing (km/s) | Found (km/s) | Shuffled dates do as well |
|---|---:|---:|---:|
| J0152-2049 (bright) | 22.7 | 24 +- 2 | 0 of 300 |
| 3557553645007308800 | 20.7 | 12 +- 7 | 18 to 27 of 300 |
| 3200647944384063616 | 17.8 | 9 +- 14 to 19 | about 110 of 300 |
| 5110226962947876096 | 18.1 | not measurable | 69 to 112 of 300 |
| ELG-24 | 15.7 | not measurable | 21 to 28 of 300 |

**3. The odd speed of 3200647944384063616 is still a problem.** SDSS measured -19.9 and -19.6 km/s in 2008. Gaia's mean speed is +17.5 +- 6.6 km/s, so Gaia is 37 km/s higher. An orbit measured only on the sky can run in two directions. We call them A and B.

| | Orbit A | Orbit B |
|---|---:|---:|
| Expected Gaia minus SDSS | +15 | -15 |
| Left unexplained | 24 | 55 |
| Similar stars at least that far off | 8 of 240 | 0 of 240 |

(km/s. Gaia reads 2.4 km/s low for these similar stars, and we corrected for that.)

So orbit B does not fit the speeds. Orbit A fits only if Gaia's mean speed is unusually wrong, which happens in about 3% of similar stars. The Gaia spectra also lean against orbit A, by 8 to 9 in chi2. A third body far out could explain it too. We cannot choose between these.

**4. When to observe matters.** The entry asks for one new speed now. In early 2027 both orbits expect the same speed as in 2008, near -20 km/s. So a spectrum now cannot tell A from B. It can test the problem itself:

| Date | Orbit A | Orbit B |
|---|---:|---:|
| 15 February 2027 | -20 | -20 |
| 15 September 2027 | -13 | -26 |
| 15 December 2027 | -8 | -31 |
| 15 March 2028 | -3 | -36 |
| 15 September 2028 | +6 | -46 |

(km/s, all +- 1 from the orbit, if the SDSS speeds are right and there is no third body.) The plot shows both curves. A speed far from -20 km/s in February 2027 would point to a third body or to a problem with the old speeds.

## How we did it

- We compared each raw Gaia spectrum with a fixed template. The templates are two bright stars of similar temperature and metal content: Gaia DR4 5871764831114179968 and 748099813094288896.
- The mean speed, the swing, the depth of the lines and the smooth level of each spectrum are free. The dates and the shape of the swing come from the orbit.
- For the similar stars we took 742 metal-poor dwarfs with SDSS and Gaia speeds. 240 of them have the same expected signal in Gaia as our star. Our star is not among them.

## Controls

- **Bright star made noisy.** We added noise to the spectra of J0152-2049 until they were as poor as those of 3200647944384063616. In 90 tries per template, the swing came out anywhere from about 5 to 47 km/s (68%). So this data cannot measure it.
- **Wrong direction.** In the 180 noisy tries, the spectra never leaned to the wrong direction by 7.5 or more. Our star leans against orbit A by about that much (8.8 and 7.6). So this is a real hint against A, but it rests on spectra that are too poor to measure the swing.
- **Shuffled dates.** See the table above.
- **A mistake we caught.** Our first templates had bad values just outside the ends of the spectrum. They gave 2 and 10 km/s for the bright star, and a false hint of a swing for the faint one. We now use only pixels that stay inside the template. The bright star then gives 24 km/s for every smoothness that we tried.

## Limits

- The visible star's mass comes from the entry. We did not measure it again.
- We did not test again whether the companions are dark.
- Some of the similar stars with large differences may be real binaries. Then Gaia errors this large are even rarer than 3%.
- The two SDSS speeds were taken 61 days apart, at almost the same point of the orbit. They act as one measurement.
- We did not fit a third body.

## Next steps

- Take one spectrum of 3200647944384063616 in January to March 2027. If it is near -20 km/s, the SDSS speeds hold.
- Take a second one from December 2027 to March 2028 to choose between A and B and to measure the swing.
