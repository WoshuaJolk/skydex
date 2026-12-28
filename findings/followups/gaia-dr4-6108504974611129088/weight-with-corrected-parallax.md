---
parent: gaia-dr4-6108504974611129088
id: weight-with-corrected-parallax
title: "Mass-gap candidate Gaia DR4 6108504974611129088: with the parallax offset the companion has 1.8 Suns, not 2.84"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry used the raw Gaia parallax. With the offset that Gaia DR4 lists for this star, the unseen side has about 1.8 Suns (1.43 to 2.28), not 2.84. That is below the mass gap. Two hidden normal stars of about 0.9 Suns fit, so no neutron star or black hole is needed."
reproduce:
  command: cd findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax && python3 fit.py 6108 a && python3 fit.py 6108 b && python3 fit.py 6108 c && python3 sim.py 2.84 -.0632 && python3 sim.py 1.77 -.0632
  files:
    - path: findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax/fit.py
      label: "Joint fit of passes and speeds for each weight"
    - path: findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax/fit6108.txt
      label: "Output of fit.py 6108 with a, b and c"
    - path: findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax/sim.py
      label: "Made-up data for a true weight"
    - path: findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax/sim.txt
      label: "Output of sim.py for 2.84 and 1.77 Suns"
    - path: findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax/nss_masses.csv
      label: "Gaia DR4 mass table rows"
    - path: findings/followups/gaia-dr4-6108504974611129088/code/weight-with-corrected-parallax/plot.json
      label: "Plot data"
  data_inputs: "epoch_al.csv and epoch_rv.csv of the entry (61 Gaia DR4 passes, 12 speeds); Gaia DR4 gaia_source (tentative_parallax_bias), nss_two_body_orbit, nss_masses"
plot:
  mode: scatter
  x_label: "Weight of the unseen side (Suns)"
  y_label: "Cost in chi2 (0 = best fit)"
  series:
    - label: "With the Gaia DR4 parallax offset"
      color: "#dc2626"
      style: line
      points:
        - [1.0, 32.9]
        - [1.2, 13.8]
        - [1.4, 4.6]
        - [1.55, 1.3]
        - [1.7, 0.0]
        - [1.85, 0.0]
        - [2.0, 0.8]
        - [2.13, 2.0]
        - [2.3, 4.0]
        - [2.5, 6.8]
        - [2.84, 11.3]
        - [3.2, 14.3]
        - [3.7, 17.7]
        - [4.5, 22.1]
    - label: "Raw parallax, as in the entry"
      color: "#9ca3af"
      style: line
      points:
        - [1.0, 81.0]
        - [1.2, 49.9]
        - [1.4, 30.9]
        - [1.55, 21.5]
        - [1.7, 14.8]
        - [1.85, 9.9]
        - [2.0, 6.5]
        - [2.13, 4.3]
        - [2.3, 2.3]
        - [2.5, 0.9]
        - [2.84, 0.0]
        - [3.2, 0.4]
        - [3.7, 2.1]
        - [4.5, 6.0]
evidence:
  - label: "Weight of the unseen side, raw parallax"
    value: "2.84 Suns (2.17 to 4.04); entry: 2.84"
  - label: "With the Gaia DR4 offset"
    value: "About 1.8 Suns (95%: 1.43 to 2.28)"
  - label: "Cost of 2.84 Suns with the offset"
    value: "11.3 in chi2; 0 of 120 simulations reach this"
  - label: "Gaia DR4 mass table"
    value: "1.68 to 2.34 Suns, light of the companion 0 to 2%"
  - label: "Test of the offset with 157 other binaries"
    value: "Ratio 1.156 with the raw parallax, 1.002 with the offset (1 is right)"
---

The entry says that a red giant circles an unseen body of 2.84 Suns (at least 2.13). This is the gap between neutron stars and black holes. I fitted the entry's own data with my own program, and I checked the parallax.

## Findings

**The weight depends strongly on the parallax.** The orbit on the sky is an angle. Its true size needs the distance, and the weight grows with the third power of the size. Gaia parallaxes have a small known offset, and Gaia DR4 lists it for each star (`tentative_parallax_bias`). For this star the parallax is 0.212 mas and the offset is -0.063 mas. So the true parallax is about 0.275 mas. The star is at about 3.6 kpc, not 4.7.

I fitted one orbit to the 61 Gaia passes and 12 speeds, for each weight of a dark unseen side. The giant has 0.92 Suns, as in the entry.

| Parallax used | Best weight (Suns) | 95% range | Cost of 2.84 Suns in chi2 |
|---|---|---|---|
| Raw | 2.84 | 2.17 to 4.04 | 0 |
| **With the Gaia DR4 offset** | **1.8** | **1.43 to 2.28** | **11.3** |

With the raw parallax I get exactly the value of the entry. So the entry most likely left the offset out. With the offset, 2.84 Suns no longer fits well.

**Gaia's own table agrees.** The Gaia DR4 mass table lists 1.68 to 2.34 Suns for this companion, for a giant of 1.04 to 1.28 Suns. For these giants my 95% range is 1.52 to 2.57 Suns.

**Two normal stars can explain it.** A pair of 0.9 Suns each has 1.8 Suns together. I estimate that it gives 4 to 5% of the light of the giant. If I allow for this light, the orbit gives 1.64 to 2.57 Suns, so the pair still fits. The entry compares the colours with 40 similar giants. I estimate that such a pair would change B-V by only about 0.02 mag. The scatter of the entry's giants is 0.04 mag, so the comparison cannot exclude the pair. The entry has no ultraviolet data for this star.

A massive white dwarf with a small star, or a light neutron star, is also possible. But nothing in the data requires it.

## Controls

- **Is the offset real?** I tested it before with 973 other Gaia DR4 binaries (see my follow-up on Gaia DR4 5597869062894792192). For 157 of them with small parallaxes, orbits from the raw parallax are 16% too large. With the offset they agree with the speeds to 0.5%. Among the 54 faintest ones (G from 12.5, parallax below 1.2 mas), the ratio goes from 1.105 to 0.992.
- **Simulations.** I made 120 data sets with a true weight of 2.84 Suns and the right offset. The cost of the truth was below 2.6 in 95% of them, and never as large as 11.3. For a true weight of 1.77 Suns, the fit gives back 1.77 Suns (1.55 to 2.00).
- **Other assumptions.** All rows use the offset, unless noted.

| Change | 95% range (Suns) | Cost of 2.84 Suns |
|---|---|---|
| Giant of 0.80 Suns | 1.36 to 2.16 | 12.5 |
| Giant of 1.04 Suns | 1.52 to 2.37 | 10.4 |
| Giant of 1.28 Suns | 1.67 to 2.57 | 7.2 |
| Giant of 1.37 Suns | 1.72 to 2.64 | 6.2 |
| Speeds not used | 1.43 to 2.28 | 9.8 |
| Extra error of 0.03 mas for each pass | 1.39 to 2.37 | 8.9 |
| Offset of -0.03 mas only | 1.75 to 2.99 | 2.6 |

- **The speeds do not help here.** Their errors are 7 to 20 km/s, and the giant moves by only about 13 km/s. The result comes from the sky orbit alone.

## Limits

- The offset is an average for stars of this kind. For one star it can differ. With only half of the offset, 2.84 Suns would still be possible.
- The Gaia DR4 mass table allows only 0 to 2% of light for the companion. I do not know how this limit was made. If it holds, a normal pair must be fainter: about 0.8 Suns each, or 1.6 together. This is still inside my range.
- Most of my test binaries are brighter than this star (G = 14.2).
- I kept the entry's weight for the giant. It was made with an older parallax, so it may change a little too.
- I took the single passes from the entry. The Gaia server for single passes did not answer.

## Next steps

- Measure the speed of the giant to 0.5 km/s or better at a few dates over the 4.4 years. This gives the size of the orbit without the parallax. A dark body of 2.84 Suns needs a swing of about 16 km/s to each side, and 1.8 Suns needs about 13.
- Take a blue spectrum and look for lines of a second and third star.
