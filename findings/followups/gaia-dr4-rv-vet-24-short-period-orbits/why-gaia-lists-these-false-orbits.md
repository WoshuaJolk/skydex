---
parent: gaia-dr4-rv-vet-24-short-period-orbits
id: why-gaia-lists-these-false-orbits
title: "Why Gaia lists these false short orbits: 20 of 31 look like noise, and slow motion explains others"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry shows that these short orbits are false. We looked for the cause in the Gaia positions. For 20 of the 31 stars, a single star with noise gives as good a period. In six, a slow curve does it. HIP 15255 has a real, slow companion."
reproduce:
  command: cd findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/ea.sh
      label: "Gets the Gaia positions of one star"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/ids.txt
      label: "The 31 stars"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/orbit.py
      label: "Orbit tools"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/scan.py
      label: "Shared functions and first look"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/eso.py
      label: "Search of the ESO archive"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/eso.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/grd.py
      label: "Speeds from spectrum headers"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/grd.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/cause.py
      label: "Single-star simulations and rival models"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/cause.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/cause.csv
      label: "The same as a table"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/long.py
      label: "Best short and long orbits"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/long.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/alias.py
      label: "False periods from a slow curve"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/alias.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/rvs.py
      label: "Gaia, CORALIE and Hipparcos checks"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/rvs.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/coralie.csv
      label: "CORALIE speeds, usual jump removed"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/pts.py
      label: "Groups and plot points"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/pts.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/pts_noise.csv
      label: "Noise group"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/pts_curve.csv
      label: "Slow curve group"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/pts_open.csv
      label: "Open group"
    - path: findings/followups/gaia-dr4-rv-vet-24-short-period-orbits/code/why-gaia-lists-these-false-orbits/pts_line.csv
      label: "Level of single stars"
  data_inputs: "Gaia DR4 epoch astrometry, orbit table and epoch speeds (ESA archive, and the files of the entry); Hipparcos-Gaia catalog of accelerations (VizieR J/ApJS/254/42); public CORALIE spectra (ESO archive)"
plot:
  mode: scatter
  x_label: "Published period, days"
  y_label: "Gain in chi-square at that period"
  series:
    - label: "Noise alone does as well"
      color: "#7C7C7C"
      style: points
      points:
        - [1.577, 14.3]
        - [4.546, 7.17]
        - [4.963, 9.422]
        - [7.219, 21.459]
        - [7.355, 24.74]
        - [7.528, 20.839]
        - [7.548, 16.175]
        - [8.817, 15.376]
        - [9.437, 18.446]
        - [9.545, 21.025]
        - [11.196, 22.062]
        - [12.324, 21.24]
        - [14.066, 17.048]
        - [14.679, 17.657]
        - [14.952, 20.722]
        - [16.274, 16.725]
        - [17.203, 14.306]
        - [17.241, 11.161]
        - [17.946, 18.533]
        - [24.848, 15.031]
    - label: "Slow curve"
      color: "#C2410C"
      style: points
      points:
        - [12.504, 18.492]
        - [14.043, 15.408]
        - [29.217, 29.627]
        - [51.316, 23.54]
        - [52.29, 35.755]
        - [91.066, 51.379]
    - label: "Not explained"
      color: "#2855A7"
      style: points
      points:
        - [9.953, 29.462]
        - [18.092, 40.561]
        - [52.443, 39.897]
        - [90.277, 50.631]
        - [91.694, 43.721]
    - label: "Typical best period of a single star"
      color: "#111111"
      style: line
      points:
        - [0.0, 17.583]
        - [95.0, 17.583]
evidence:
  - label: "Stars where noise alone does as well"
    value: "20 of 31 (by chance in 13 to 99.8% of simulations)"
  - label: "Stars with a slow curve in the positions"
    value: "6, four of them strong"
  - label: "HIP 15255: gain at the false 91-day period"
    value: "191 in the star; 134 from a slow curve alone; 7 without it"
  - label: "HIP 14614: period that a slow curve alone gives"
    value: "29.17 days; Gaia lists 29.22"
  - label: "HIP 15255: change of motion since Hipparcos"
    value: "1.85 mas per year, in the direction of the Gaia curve (118 and 124 degrees)"
  - label: "Not explained"
    value: "5 stars, two of them near 91 days"
  - label: "CORALIE speeds not used by the entry"
    value: "HD 31560 below 32 m/s, HD 9540 below 101 m/s; the orbits need 6552 and 7215"
---

## Findings

**The entry shows that these short Gaia orbits are false. We looked for the reason, and found three.** We used the single Gaia position measurements of all 31 stars that the entry flags (24 of them firmly).

| Group | Stars | What makes the orbit |
|---|---|---|
| Noise | 20 | A search over many periods always finds something |
| Slow curve | 6 | Slow motion over years looks like a short period on the dates of Gaia |
| Not explained | 5 | The signal is real in the data, but we do not know its cause |

**1. Noise.** For each star we simulated 400 single stars, with the real dates and the real noise. Then we searched all periods from 1.2 to 200 days, and kept the best. Single stars reach a gain in chi-square of 15 to 19. In 20 of the 31 stars, the published period does not do better than that: 13% to 99.8% of the simulated single stars have a period at least as good. In 15 of these 20, the published period is not even the best short period in our own search. HD 9540 (gain 7) and HD 31560 (gain 14), the two lead cases of the entry, are in this group.

**2. A slow curve.** In six stars, the positions prefer a simple curve, a steady change of motion, over the published orbit. This is what a companion with a period of many years gives.

| Star | False period (days) | Gain of the curve | Gain of the published orbit | BIC, orbit minus curve |
|---|---|---|---|---|
| HIP 15255 | 91.07 | 105 | 87 | 40 |
| BD+12 168B | 52.29 | 48 | 53 | 15 |
| TOI-1416 | 12.50 | 46 | 22 | 47 |
| HIP 14614 | 29.22 | 29 | 36 | 15 |
| HIP 4801 | 51.32 | 15 | 31 | 5 |
| HIP 113161 | 14.04 | 13 | 18 | 17 |

(The curve has 2 free numbers and the orbit 7. A positive BIC difference is for the curve.)

Can a slow curve make a false short period? We simulated stars with **only** the curve, on the real Gaia dates:

| Star | Gain at the published period: real star | Curve alone | No curve | Curve alone gives the published period as the best one | No curve |
|---|---|---|---|---|---|
| HIP 15255 | 191 | 134 | 7 | 33% | 0.2% |
| BD+12 168B | 73 | 58 | 6 | 20% | 1.2% |
| HIP 14614 | 39 | 31 | 6 | 11% | 1.0% |
| TOI-1416 | 25 | 19 | 7 | 1.4% | 1.0% |
| HIP 4801 | 35 | 19 | 6 | 4.8% | 0.2% |
| HIP 113161 | 19 | 10 | 6 | 0.2% | 0.4% |

So in the first four stars the curve makes 70 to 80% of the signal at the false period. In the last two it makes about half, and for TOI-1416 and HIP 113161 the curve does not single out the published period. For HIP 14614, the curve without any noise gives 29.17 days as the best short period. Gaia lists 29.22.

**3. HIP 15255 has a real companion, but a slow one.** Hipparcos gives an outside check. The motion of this star today differs from its mean motion since 1991 by 1.85 mas per year (chi-square 2849 in the catalog of accelerations). The change points to 118 degrees, and the curve in the Gaia data to 124 degrees. Gaia sees a faint neighbour at 3.6 arcseconds with the same distance. This is not the cause: it stands in another direction (358 degrees), and its pull is about 40 times too weak. A body of one solar mass would have to be within about 55 au, or 1 arcsecond. A lighter one must be closer.

**4. HIP 113161 may be similar.** Its motion also changed since Hipparcos (chi-square 21.7), in the direction 256 degrees. The curve points to 238 degrees.

**5. HIP 14614.** The entry left a slow drift in the HARPS speeds open (4 to 6 m/s per year). The curve in the Gaia positions is a change of about 8 m/s per year across the sky, so the two have a similar size. One companion could cause both. But Hipparcos sees no change (chi-square 1.3), so the motion must turn within about 25 years. This is a hint, not a detection.

## Speeds from the ground

The ESO archive holds public CORALIE spectra of two stars that the entry does not use. We tried every phase within the period errors.

| Star | CORALIE speeds | Years | Largest wobble allowed (3 sigma) | Published orbit needs |
|---|---|---|---|---|
| HD 31560 | 16 | 2000–2021 | 32 m/s | 6552 m/s |
| HD 9540 | 16 | 1998–2024 | 101 m/s | 7215 m/s |

Both agree with the entry. We found no other useful public spectra for the rest. HIP 4801 has only the two HARPS spectra that the entry names, so it stays without a check from the ground.

## Not explained

| Gaia DR4 source | Period (days) | Remark |
|---|---|---|
| 1408047170490549888 | 90.28 | Also depends strongly on the scan direction |
| 1630671234001136128 | 91.69 | |
| 3804464717784239488 | 52.44 | Depends on the scan direction. An orbit of 459 days fits as well as our best short one |
| 6055291188816721024 | 18.09 | |
| 5619019783959059584 | 9.95 | Weakest: 0.7% of single stars do as well |

Two of them, and HIP 15255, lie near a quarter of a year (91.3 days). A dependence on the scan direction is typical for close double stars that Gaia does not separate. We did not prove this here.

## Limits

- Our noise test looks at one star at a time. Gaia searched a very large number of stars, so even a chance of 0.7% is not rare in the full catalog.
- We added extra noise to each star until a single star fits. This makes the test a little too kind to the noise. Five stars in the noise group have a gain above 21 and are closer to the border.
- HIP 4801, HIP 113161 and TOI-1416 also pass the noise test. We put them into the curve group because the curve fits better. For HIP 4801 the curve is weak, and its direction (344 degrees) does not agree with the change since Hipparcos (237 degrees).
- TOI-1416 has a clear curve, but Hipparcos sees no change (chi-square 0.8). It can be a companion with a period below about 25 years, or an error in the Gaia positions.
- BD+12 168B has a neighbour at 5.7 arcseconds with the same distance. Its pull is about five times too weak for the curve.
- We removed the usual jump of 47.5 m/s of CORALIE in 2007, and left another offset free.

## Next steps

- **Fit the curve first.** A short orbit from Gaia should be compared with a slow curve, not only with a single star. In five of our six cases the curve wins clearly (BIC difference of 15 or more).
- **Look at HIP 15255.** Sharp images could show the inner companion within 1 arcsecond.
- **Two spectra of HIP 4801**, about 25 days apart, would settle its 51-day orbit. The orbit needs a swing of kilometres per second.
