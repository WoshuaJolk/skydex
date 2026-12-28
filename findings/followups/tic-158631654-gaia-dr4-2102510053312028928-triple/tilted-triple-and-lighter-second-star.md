---
parent: tic-158631654-gaia-dr4-2102510053312028928-triple
id: tilted-triple-and-lighter-second-star
title: "The two orbits are strongly tilted, by about 78 or 102 degrees; second star near 1.0 sun"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The eclipse times fit only if the pair's orbit is strongly tilted against the outer orbit. This predicts a slow change of the eclipses, and TESS shows it. The third star gives about 1.5% of the light, as the entry says."
reproduce:
  command: cd findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star && python3 mass.py && python3 phys.py && python3 nbody.py
  files:
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/mass.py
      label: "Velocities and masses"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/mass.txt
      label: "Output of mass.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/ratio.py
      label: "Delay against the size of the Gaia orbit"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/ratio.txt
      label: "Output of ratio.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/phys.py
      label: "Eclipse times with the three-body effect, all tilts"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/phys.txt
      label: "Output of phys.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/nbody.py
      label: "Three-body simulation"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/nbody.txt
      label: "Output of nbody.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/nbody.json
      label: "Simulated change of the eclipses"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/light.py
      label: "Eclipse shapes"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/light.txt
      label: "Output of light.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/depth.py
      label: "Change of the eclipses with time (needs the TESS files)"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/depth.txt
      label: "Output of depth.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/qget.py
      label: "Download of the TESS files"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/asn.py
      label: "Eclipse depth in ASAS-SN"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/asn.txt
      label: "Output of asn.py"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/asn.csv
      label: "ASAS-SN brightness"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/rv.csv
      label: "Gaia single velocities"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/nss.csv
      label: "Gaia orbit solutions"
    - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/tilted-triple-and-lighter-second-star/all_10_sector_spoc_timings.csv
      label: "Eclipse times of the entry"
  data_inputs: "Eclipse times of the entry; Gaia DR4 epoch velocities and orbit solutions; TESS-SPOC light curves of 10 sectors; ASAS-SN Sky Patrol V3"
plot:
  mode: scatter
  x_label: "Time (BTJD, days)"
  y_label: "Impact parameter of the eclipse, minus its mean"
  series:
    - label: "Measured in TESS, one value per sector"
      color: "#dc2626"
      style: points
      points:
        - [1696.4, 0.0202]
        - [2404.9, 0.0072]
        - [2432.6, 0.0062]
        - [2757.0, 0.0034]
        - [2782.9, 0.0053]
        - [3326.0, -0.0017]
        - [3353.4, -0.0028]
        - [3493.0, -0.0107]
        - [3518.6, -0.0156]
        - [3546.0, -0.0115]
    - label: "Predicted from the eclipse times, tilt 102 degrees"
      color: "#2563eb"
      style: line
      points:
        - [1560.6, 0.02347]
        - [1582.0, 0.02331]
        - [1603.4, 0.02332]
        - [1624.9, 0.02342]
        - [1646.3, 0.02353]
        - [1667.8, 0.02354]
        - [1689.2, 0.02339]
        - [1710.7, 0.023]
        - [1732.1, 0.02234]
        - [1753.6, 0.02144]
        - [1775.0, 0.02049]
        - [1796.4, 0.01976]
        - [1817.9, 0.01953]
        - [1839.3, 0.01972]
        - [1860.8, 0.01986]
        - [1882.2, 0.0195]
        - [1903.7, 0.01866]
        - [1925.1, 0.01764]
        - [1946.6, 0.01676]
        - [1968.0, 0.01616]
        - [1989.4, 0.01584]
        - [2010.9, 0.01576]
        - [2032.3, 0.01582]
        - [2053.8, 0.01593]
        - [2075.2, 0.01601]
        - [2096.7, 0.01597]
        - [2118.1, 0.01573]
        - [2139.6, 0.01524]
        - [2161.0, 0.01448]
        - [2182.4, 0.01354]
        - [2203.9, 0.01263]
        - [2225.3, 0.01207]
        - [2246.8, 0.01203]
        - [2268.2, 0.01227]
        - [2289.7, 0.01225]
        - [2311.1, 0.01169]
        - [2332.6, 0.01074]
        - [2354.0, 0.00974]
        - [2375.4, 0.00896]
        - [2396.9, 0.00847]
        - [2418.3, 0.00825]
        - [2439.8, 0.00823]
        - [2461.2, 0.00832]
        - [2482.7, 0.00843]
        - [2504.1, 0.00847]
        - [2525.6, 0.00837]
        - [2547.0, 0.00804]
        - [2568.4, 0.00744]
        - [2589.9, 0.00659]
        - [2611.3, 0.00563]
        - [2632.8, 0.00482]
        - [2654.2, 0.00445]
        - [2675.7, 0.00457]
        - [2697.1, 0.00478]
        - [2718.6, 0.00456]
        - [2740.0, 0.00381]
        - [2761.4, 0.00281]
        - [2782.9, 0.00187]
        - [2804.3, 0.00119]
        - [2825.8, 0.00081]
        - [2847.2, 0.00068]
        - [2868.7, 0.00071]
        - [2890.1, 0.00082]
        - [2911.6, 0.00092]
        - [2933.0, 0.00091]
        - [2954.4, 0.00073]
        - [2975.9, 0.00031]
        - [2997.3, -0.00039]
        - [3018.8, -0.00131]
        - [3040.2, -0.00226]
        - [3061.7, -0.00293]
        - [3083.1, -0.00309]
        - [3104.6, -0.00287]
        - [3126.0, -0.00278]
        - [3147.4, -0.00321]
        - [3168.9, -0.0041]
        - [3190.3, -0.00511]
        - [3211.8, -0.00596]
        - [3233.2, -0.00653]
        - [3254.7, -0.00681]
        - [3276.1, -0.00687]
        - [3297.6, -0.00679]
        - [3319.0, -0.00668]
        - [3340.4, -0.00661]
        - [3361.9, -0.00667]
        - [3383.3, -0.00694]
        - [3404.8, -0.00747]
        - [3426.2, -0.00827]
        - [3447.7, -0.00922]
        - [3469.1, -0.0101]
        - [3490.6, -0.0106]
        - [3512.0, -0.01057]
        - [3533.4, -0.01034]
        - [3554.9, -0.01042]
        - [3576.3, -0.01105]
        - [3597.8, -0.01203]
    - label: "Predicted, tilt 63 degrees (too steep)"
      color: "#f59e0b"
      style: line
      points:
        - [1560.6, 0.04994]
        - [1582.0, 0.04883]
        - [1603.4, 0.04798]
        - [1624.9, 0.04742]
        - [1646.3, 0.04711]
        - [1667.8, 0.04699]
        - [1689.2, 0.04701]
        - [1710.7, 0.04704]
        - [1732.1, 0.04693]
        - [1753.6, 0.04646]
        - [1775.0, 0.04536]
        - [1796.4, 0.04352]
        - [1817.9, 0.04124]
        - [1839.3, 0.03937]
        - [1860.8, 0.03862]
        - [1882.2, 0.03865]
        - [1903.7, 0.03853]
        - [1925.1, 0.03779]
        - [1946.6, 0.03657]
        - [1968.0, 0.03521]
        - [1989.4, 0.03395]
        - [2010.9, 0.03294]
        - [2032.3, 0.0322]
        - [2053.8, 0.03173]
        - [2075.2, 0.03151]
        - [2096.7, 0.03145]
        - [2118.1, 0.03149]
        - [2139.6, 0.03149]
        - [2161.0, 0.03128]
        - [2182.4, 0.03059]
        - [2203.9, 0.02922]
        - [2225.3, 0.02714]
        - [2246.8, 0.0249]
        - [2268.2, 0.02341]
        - [2289.7, 0.02305]
        - [2311.1, 0.02313]
        - [2332.6, 0.02279]
        - [2354.0, 0.02183]
        - [2375.4, 0.02052]
        - [2396.9, 0.01917]
        - [2418.3, 0.018]
        - [2439.8, 0.01708]
        - [2461.2, 0.01645]
        - [2482.7, 0.01608]
        - [2504.1, 0.01593]
        - [2525.6, 0.01592]
        - [2547.0, 0.01597]
        - [2568.4, 0.01591]
        - [2589.9, 0.01555]
        - [2611.3, 0.01463]
        - [2632.8, 0.01296]
        - [2654.2, 0.01073]
        - [2675.7, 0.00867]
        - [2697.1, 0.00762]
        - [2718.6, 0.00755]
        - [2740.0, 0.00754]
        - [2761.4, 0.00696]
        - [2782.9, 0.00582]
        - [2804.3, 0.00446]
        - [2825.8, 0.00316]
        - [2847.2, 0.00208]
        - [2868.7, 0.00127]
        - [2890.1, 0.00074]
        - [2911.6, 0.00046]
        - [2933.0, 0.00037]
        - [2954.4, 0.0004]
        - [2975.9, 0.00043]
        - [2997.3, 0.00029]
        - [3018.8, -0.00026]
        - [3040.2, -0.00145]
        - [3061.7, -0.00338]
        - [3083.1, -0.00566]
        - [3104.6, -0.00741]
        - [3126.0, -0.00802]
        - [3147.4, -0.00795]
        - [3168.9, -0.00814]
        - [3190.3, -0.00896]
        - [3211.8, -0.01022]
        - [3233.2, -0.01159]
        - [3254.7, -0.01282]
        - [3276.1, -0.0138]
        - [3297.6, -0.0145]
        - [3319.0, -0.01494]
        - [3340.4, -0.01514]
        - [3361.9, -0.01517]
        - [3383.3, -0.01512]
        - [3404.8, -0.01514]
        - [3426.2, -0.0154]
        - [3447.7, -0.01616]
        - [3469.1, -0.01764]
        - [3490.6, -0.01978]
        - [3512.0, -0.02197]
        - [3533.4, -0.02332]
        - [3554.9, -0.02356]
        - [3576.3, -0.02349]
        - [3597.8, -0.02392]
evidence:
  - label: "Eclipse times (272), both orbits in nearly one plane"
    value: "chi2 483 in a three-body simulation"
  - label: "Eclipse times, tilt 78 or 102 degrees"
    value: "chi2 311 in the same simulation"
  - label: "Change of the eclipse geometry per year"
    value: "Impact parameter: -0.0060 +- 0.0004 measured, -0.0065 to -0.0069 predicted"
  - label: "Speed of the bright star around the pair"
    value: "93.7 +- 0.7 km/s (Gaia's fit without the outer orbit: 87.5)"
  - label: "Masses"
    value: "About 1.6, 1.02 and 1.26 suns, if the bright star has 1.6"
  - label: "Light of the third star"
    value: "1.5 +- 0.3% (entry: 1.6 +- 0.5%)"
---

The entry finds a third star of 1.19 to 1.24 suns around an eclipsing pair, with an orbit of 420.8 days. I tested the masses, the light of the third star and the shape of the system. The third star and its light are confirmed. But the pair and the outer orbit are far from one plane.

## Findings

**The third star is confirmed by velocities.** Gaia measured 27 single velocities of the bright star. A model with the eclipse period alone leaves a scatter of 9.0 km/s. With the outer orbit added, 1.1 km/s remains. The outer speed is 14.6 +- 0.8 km/s. The eclipse delays predict 14.4.

**The second star is lighter than "F2".** Gaia's own orbit for the pair leaves out the outer motion. It gives 87.5 km/s. With both motions I find 93.7 +- 0.7. I did not measure the mass of the bright star. If it is 1.6 suns:

| Bright star | Second star | Third star (at 76 degrees) |
|---|---|---|
| 1.4 | 0.95 | 1.18 |
| **1.6** | **1.02** | **1.26** |
| 1.8 | 1.09 | 1.33 |

The second star gives off only 0.37 times as much light per area in TESS. So it is a G star or cooler, not F2.

**The orbits are strongly tilted.** The entry notes a 25-second three-body effect. It uses free waves for it. But masses and geometry set its size. If both orbits lie in one plane, the waves at half the outer period must vanish. The data show 26 s. I computed the effect for all tilts, and checked it with a direct simulation of three bodies.

| Tilt between the orbits | chi2 of 272 times (simulation) |
|---|---|
| 7 degrees | 483 |
| 63 | 312 |
| 71 | 312 |
| 78 or 102 | 311 |
| 84 | 328 |
| 96 | 311 |
| 117 | 322 |

There is a second check. The waves also show where the two orbits cross: at 88 degrees along the outer orbit. The tilts of the orbits on the sky set this place too. They give 84 to 94 degrees for the tilts that fit.

With the tilt, the direction and date of the closest approach also agree with Gaia (63 degrees; within 1 day). For orbits in one plane they are off by 49 degrees and 46 days.

**The eclipses change, as they should.** A tilted outer star slowly turns the pair's orbit. The simulation used no eclipse depths. It predicts a change of the impact parameter by 0.0065 to 0.0069 per year for tilts of 78 and 102 degrees. I measured this in the TESS light of ten sectors, 2019 to 2024.

- One fixed shape for all sectors gives chi2 6,989 for 3,998 points.
- A slowly turning orbit gives 2,547. Extra light that differs by sector gives 2,767.
- The rate is -0.0060 +- 0.0004 per year. The eclipses get deeper by about 1% of their depth per year.
- After taking out the prediction for 102 degrees, the scatter between sectors drops from 0.0102 to 0.0031.

The sign was not predicted. Half of the possible places give a rise and half a fall.

**The light of the third star is as the entry says.** The entry compares the eclipse delay with the size of Gaia's light orbit. Gaia DR4 gives a parallax of 2.930 mas and lists an offset of -0.051 mas for this star. The corrected parallax is 2.980 mas, or 335.6 pc, the distance that the entry uses. A dark star would then give a delay of 258.5 +- 1.9 s. The delay is 270.5 s in the tilted model. The ratio is 1.046 +- 0.009, and the light is 1.5 +- 0.3%.

This does not decide what the third star is:

- One normal star of 1.26 suns would give roughly a third of all light. This is excluded, as the entry says.
- Two red dwarfs of 0.63 suns each would give about 1.3 to 1.7%.
- A white dwarf would give almost none. At 1.26 suns it would be close to the highest possible mass.

My value of 1.5% fits two red dwarfs best. A white dwarf without light is about 5 sigma off.

## Controls

- **Sectors left out.** In simpler fits with a free wave, no single sector changes the delay by more than about 1 s.
- **Simulation against formula.** For the tilts that fit, both give nearly the same chi2 (311 and 312 for 102 degrees).
- **Other light curves.** The same test gives -0.0053 per year with the corrected SPOC light, and -0.0111 with QLP light. The sign is the same, but the size is uncertain by almost a factor of 2.
- **ASAS-SN cannot decide.** From 2017 to 2026 the depth changes by +0.7 +- 0.9% per year. I expected +1%. One of its cameras gives +3.3 +- 0.8%, so there are errors that I do not understand.

## Limits

- The change of the eclipses alone does not prove a strong tilt. A tilt of about 15 degrees could give a similar rate. Only the eclipse times exclude it.
- Tilts from about 60 to 120 degrees all fit the times fairly well (chi2 311 to 328). The value of 78 or 102 depends on the rate, and so on the uncertain size above.
- I used the entry's eclipse times. I did not measure them again.
- The model has points of mass, a round inner orbit, and tilts on the sky fixed at 81 and 76 degrees. Tides and the shapes of the stars are left out.
- The light of the third star depends on Gaia's orbit size, with an error of 0.7%. It also depends on the parallax offset. Without the offset the light would be 0.9%, and a hidden error of about 5% in the size would be needed to reach zero.

## Next steps

- Measure the eclipse depth again in new TESS or ground data. It should keep growing by about 1% per year.
- Take spectra to see the lines of the second star. This gives real masses for all three.
- Look for two red dwarfs in the infrared, or for a hot white dwarf in the ultraviolet.

## Corrections

- 2026-12-27: The first version said that the third star gives only 0.9 +- 0.3% of the light, and that the entry's distance was wrong. This was my mistake. I had used the raw Gaia parallax without its offset. The entry's distance and its light estimate are right.
