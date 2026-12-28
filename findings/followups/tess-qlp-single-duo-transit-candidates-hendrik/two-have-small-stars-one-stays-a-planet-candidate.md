---
parent: tess-qlp-single-duo-transit-candidates-hendrik
id: two-have-small-stars-one-stays-a-planet-candidate
title: "Gaia velocities sort the three candidates: two companions are small stars, the third dips again on time and stays a planet candidate"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "TIC 435235950 is an eclipsing pair of stars (36.275 d), with a 17% eclipse the entry missed. TIC 60649942 has a companion of about 0.13 Suns. TIC 91638966 dipped again on time in TESS sector 107, and its companion is below 0.053 Suns."
reproduce:
  command: cd findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate && sh fetch.sh && python3 g.py && python3 free.py && python3 phase.py && python3 ecl.py && python3 first.py && python3 a435.py && python3 a609.py && python3 a916.py && python3 plot.py
  files:
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/fetch.sh
      label: "Downloads the public data"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/ep.py
      label: "Reads Gaia DR4 visits"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/rv.py
      label: "Reads Gaia DR4 velocities"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/quad.py
      label: "Helper for ep.py and rv.py"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/rv_1768638601593132032.csv
      label: "Velocities of TIC 60649942"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/rv_2813440493572665088.csv
      label: "Velocities of TIC 435235950"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/rv_4953642797616088192.csv
      label: "Velocities of TIC 91638966"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/rvfit.py
      label: "Reads the velocity files"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/kep.py
      label: "Orbit fits at given dip clocks"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/free.py
      label: "Velocity period of TIC 435235950 without the dip clock"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/phase.py
      label: "Where the dips of TIC 435235950 fall on the orbit"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/ecl.py
      label: "Folded ASAS-SN light"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/first.py
      label: "First day of TESS sector 56"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/a435.py
      label: "Final numbers for TIC 435235950"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/a609.py
      label: "Final numbers for TIC 60649942"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/a916.py
      label: "Final numbers for TIC 91638966"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/g.py
      label: "Gaia visits near the dips"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/g.txt
      label: "Output of g.py"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/a435.txt
      label: "Output of a435.py"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/a609.txt
      label: "Output of a609.py"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/a916.txt
      label: "Output of a916.py"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/tget.py
      label: "TESS cutouts"
    - path: findings/followups/tess-qlp-single-duo-transit-candidates-hendrik/code/two-have-small-stars-one-stays-a-planet-candidate/plot.py
      label: "Plot data"
  data_inputs: "Gaia DR4 epoch photometry and epoch velocities, TESS full-frame cutouts (sectors 3, 30, 56, 83, 104, 107), ASAS-SN V3 light curves, TESS Input Catalog masses and sizes"
plot:
  mode: scatter
  x_label: "Orbit phase after the companion passes in front"
  y_label: "Velocity of the star (km/s, mean removed)"
  series:
    - label: "TIC 435235950, 36.275 d"
      color: "#c2513f"
      style: points
      points:
        - [0.033, -6.1]
        - [0.151, -8.5]
        - [0.268, -15.1]
        - [0.432, -8.6]
        - [0.444, -6.4]
        - [0.491, -13.5]
        - [0.519, -3.5]
        - [0.52, -2.8]
        - [0.521, 1.3]
        - [0.525, -7.7]
        - [0.545, -8.4]
        - [0.556, -5.0]
        - [0.557, -3.6]
        - [0.558, -9.6]
        - [0.574, -2.6]
        - [0.61, -12.5]
        - [0.612, 0.7]
        - [0.614, -4.5]
        - [0.716, 10.5]
        - [0.723, 4.5]
        - [0.725, 7.2]
        - [0.732, 10.5]
        - [0.826, 24.4]
        - [0.828, 26.0]
        - [0.833, 19.0]
        - [0.848, 22.5]
        - [0.889, 12.8]
        - [0.912, 11.3]
        - [0.954, 14.7]
        - [0.988, 8.9]
        - [0.99, 5.8]
    - label: "TIC 60649942, 20.371 d"
      color: "#3b6ea5"
      style: points
      points:
        - [0.001, -3.9]
        - [0.03, -12.5]
        - [0.082, -16.1]
        - [0.125, -9.2]
        - [0.188, -13.7]
        - [0.228, -3.3]
        - [0.237, -6.8]
        - [0.24, -3.2]
        - [0.256, -5.5]
        - [0.26, -0.2]
        - [0.268, -7.9]
        - [0.272, -8.2]
        - [0.28, -2.7]
        - [0.331, -4.2]
        - [0.382, 3.4]
        - [0.477, 7.5]
        - [0.562, 4.8]
        - [0.581, 3.6]
        - [0.585, 3.8]
        - [0.592, 4.3]
        - [0.616, 4.1]
        - [0.62, 2.3]
        - [0.647, 5.9]
        - [0.719, 12.1]
        - [0.736, 9.3]
        - [0.74, 5.2]
        - [0.741, 7.4]
        - [0.745, 5.4]
        - [0.768, 3.8]
        - [0.783, 3.0]
        - [0.814, 7.8]
        - [0.818, 0.8]
        - [0.847, 5.1]
        - [0.87, 1.3]
        - [0.879, 12.1]
        - [0.884, 1.9]
        - [0.939, 2.5]
        - [0.997, -3.0]
evidence:
  - label: "TIC 435235950"
    value: "two stars; period 36.27487 d; 17.5% eclipse on 3 Sep 2022, 8.5 hours after the start of TESS sector 56"
  - label: "TIC 435235950, companion"
    value: "about 0.24 Suns; it shines with at least 2.6% of the light"
  - label: "TIC 60649942"
    value: "20.37 d confirmed by two Gaia visits in a dip and by ASAS-SN"
  - label: "TIC 60649942, companion"
    value: "about 0.13 Suns (0.11 to 0.14): a small red star"
  - label: "TIC 91638966"
    value: "new dip in sector 107, 0.44 +- 0.06% deep, 0.2 hours from the predicted time"
  - label: "TIC 91638966, companion"
    value: "below 0.053 Suns (3 sigma, circular orbit)"
---

The entry found three stars with a few planet-like dips and asked two things. Are the companions planets or stars? And what is the period of TIC 435235950? Gaia DR4 now gives single velocities and brightness values for all three stars.

| Star | Result | Companion |
|---|---|---|
| TIC 435235950 | **two stars that eclipse each other**, 36.275 days | about 0.24 Suns |
| TIC 60649942 | 20.37 days confirmed, **companion is a small star** | about 0.13 Suns |
| TIC 91638966 | period confirmed by a new dip, **still a planet candidate** | below 0.053 Suns |

## TIC 435235950: a pair of stars

**1. Period.** 31 Gaia velocities show a clear wave near 36.3 days without any help from the dips. Of the 28 periods that the entry allows, only 725.5 / 20 = 36.275 days fits (chi2 26 for a circular orbit; the next best has 69).

**2. The dips come when the companion is behind the star.** So the companion shines, and the 2.6% dips are the moments when its light is hidden. A planet cannot do that here. The orbit then asks for a second, deeper eclipse about 11 days after each small one.

**3. The deeper eclipse is there.**

| Data | Depth | When |
|---|---|---|
| TESS sector 56 | 17.5 +- 0.2% | BTJD 2825.621 (3 Sep 2022), 8.5 hours after the sector starts |
| ASAS-SN | 16 to 19% | at the same phase (0.312), in 8 different orbits |

The entry looked for a second eclipse only half an orbit away from the dips. This orbit is not round, so the second eclipse is at 0.31.

**4. Gaia saw the small eclipse too.** On 6 August 2014, the star was 1.5% fainter than five hours before the eclipse. That is 82 orbits before the first TESS dip.

**5. Numbers.** Period 36.27487 days, e about 0.32, velocity swing 16.6 +- 1.5 km/s. For a star of 0.73 Suns, the companion has 0.24 Suns (0.21 to 0.27). From the depth it has about 0.4 times the radius of the star. This is a normal red dwarf.

## TIC 60649942: the companion is a small star

**1. The clock is right.** On 22 October 2018, Gaia measured the star twice within two hours, both times inside a predicted dip: 1.16% and 1.25% fainter. TESS gave 1.1 to 1.2%. ASAS-SN shows 0.7 +- 0.2% at the dips. None of 3000 random phases is this low.

**2. The star moves too much for a planet.** I fitted 38 Gaia velocities with the dip clock:

| Orbit | Misfit (chi2) | Velocity swing | Companion (star of 1.1 Suns) |
|---|---|---|---|
| No motion | 80.7 | | |
| Circular | 31.5 | 6.1 +- 0.9 km/s | 0.09 Suns |
| Long, e about 0.46 | **14.6** | 10.5 +- 1.3 km/s | **0.14 Suns** |

For a star of 1.0 to 1.2 Suns the 95% range of the long orbit is 0.11 to 0.15 Suns. A planet of 13 Jupiters would give only about 1 km/s. The size also fits: 0.165 Suns, as the entry's depth and radius give, is normal for a small red star.

## TIC 91638966: still a planet candidate

**1. A new dip came on time.** TESS looked again in sector 107, after the data used in the entry. The clock of the entry predicts a dip at BTJD 4285.253. I find one at 4285.260 +- 0.005, with a depth of 0.44 +- 0.06% and a length of 4.7 hours. No other time in this sector gives such a deep dip (0 of 199). So the period of 32.227 days no longer rests on the weak dip in sector 3.

**2. The companion is not a normal star.** 53 Gaia velocities show no motion. The limit is 3.2 km/s, or 0.053 Suns, for a circular orbit (3 sigma). For e up to 0.4 it is 0.062 Suns. A planet or a brown dwarf is possible.

## Controls

- **Shuffled velocities (TIC 60649942).** 20,000 shuffles never gave such a strong wave (highest 5.2 sigma, real 7.0).
- **Free period (TIC 60649942).** I searched circular orbits from 3 to 200 days with one dip time fixed. The best is 20.39 days. So the velocities alone find the dip period.
- **Free period (TIC 435235950).** The wave has power 0.80. Shuffled velocities stay below 0.69 in 99% of the cases.
- **Random phases (TIC 435235950).** The lowest of 20,000 random phases in ASAS-SN is 4.5% deep. The eclipse is 16% deep.
- **Sky places (TIC 91638966).** Four places near the star show 0.06% or less at the time of the new dip.

## Limits

- One Gaia velocity has an error of 3 to 6 km/s. The masses come from many of them together.
- The masses of the visible stars are assumed: 0.73, 1.0 to 1.2 and 1.12 Suns, from the sizes and gravities in the TESS Input Catalog.
- For TIC 60649942, a circular orbit gives 0.07 to 0.10 Suns. That is at the border between stars and brown dwarfs, but this orbit fits clearly worse.
- For TIC 91638966, a very long orbit (e = 0.6) would allow up to 0.09 Suns. A faint eclipsing pair very close to the star is not excluded either.
- Two of the 33 velocities of TIC 435235950 are marked as not valid by Gaia. I left them out.

## Next steps

- **TIC 91638966** is the one to follow: next dips on 8 January 2027 15:55, 9 February 21:20 and 14 March 02:50 UTC. Precise velocities would weigh the companion.
- **TIC 435235950**: next deep eclipses on 16 January 2027 05:10, 21 February 11:45 and 29 March 18:20 UTC. At 17% they are easy for small telescopes. The pair can give exact masses and sizes for a red dwarf.
- **TIC 60649942**: a few spectra would fix the shape of the orbit. Small stars with a well-known mass and size are rare and useful.
- The first two should not stay on lists of planet candidates.
