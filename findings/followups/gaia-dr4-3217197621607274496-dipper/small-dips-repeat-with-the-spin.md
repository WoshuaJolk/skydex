---
parent: gaia-dr4-3217197621607274496-dipper
id: small-dips-repeat-with-the-spin
title: "The small dips of the young star in Gulliver 6 seem to repeat with its 4.75-day spin, but only for weeks, not for years"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "In TESS data of late 2025 the small dips match themselves best after 4.75 days, the spin of the star. Random dips do this in 0.1% of cases, but a faint instrument pattern lies near the same period. Over years, the deep ZTF dips keep no fixed place."
reproduce:
  command: cd findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin && sh fetch.sh && python3 spin.py && python3 robust.py && python3 fake.py && python3 stars.py
  files:
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/fetch.sh
      label: "Gets the TESS images"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/spin.py
      label: "Spin from ZTF, place of the dips on the star"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/spin.txt
      label: "Output of spin.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/robust.py
      label: "Repeat test with many ways to clean the curve"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/robust.txt
      label: "Output of robust.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/fake.py
      label: "3,000 curves with dips at random times"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/fake.txt
      label: "Output of fake.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/stars.py
      label: "New TESS curves of the star and 29 neighbours"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/stars.txt
      label: "Output of stars.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/neighbours.csv
      label: "Repeat test of all stars"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/part.py
      label: "Test with sky and reference pixels"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/part.txt
      label: "Output of part.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/repeat.py
      label: "Dip list and first repeat tests"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/repeat.txt
      label: "Output of repeat.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/fold.py
      label: "Folded light, size of the orbit"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/fold.txt
      label: "Output of fold.py"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/curve.py
      label: "Data of the plot"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/g6_f.csv
      label: "Gaia DR3 stars in the field"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/tess_ffi_hourly.csv
      label: "TESS data of the entry"
    - path: findings/followups/gaia-dr4-3217197621607274496-dipper/code/small-dips-repeat-with-the-spin/ztf_dr24_photometry.csv
      label: "ZTF data of the entry"
  data_inputs: "TESS hourly light and ZTF DR24 data (from the entry); TESS full-frame images, sector 98 (TESScut, MAST); Gaia DR3"
plot:
  mode: scatter
  x_label: "Trial period (days)"
  y_label: "Match of the curve with itself after one turn plus after two turns"
  series:
    - label: "The star"
      color: "#dc2626"
      style: line+points
      points:
        - [3.0, -0.035]
        - [3.083, -0.081]
        - [3.167, -0.091]
        - [3.25, -0.084]
        - [3.333, -0.095]
        - [3.417, -0.148]
        - [3.5, -0.172]
        - [3.583, -0.09]
        - [3.667, -0.092]
        - [3.75, -0.086]
        - [3.833, -0.065]
        - [3.917, 0.006]
        - [4.0, 0.007]
        - [4.083, -0.078]
        - [4.167, -0.057]
        - [4.25, -0.106]
        - [4.333, -0.087]
        - [4.417, 0.024]
        - [4.5, 0.177]
        - [4.583, 0.429]
        - [4.667, 0.692]
        - [4.75, 0.604]
        - [4.833, 0.446]
        - [4.917, 0.21]
        - [5.0, -0.031]
        - [5.083, -0.235]
        - [5.167, -0.243]
        - [5.25, -0.095]
        - [5.333, -0.133]
        - [5.417, -0.193]
        - [5.5, -0.224]
        - [5.583, -0.133]
        - [5.667, -0.021]
        - [5.75, 0.146]
        - [5.833, 0.15]
        - [5.917, 0.148]
        - [6.0, 0.167]
        - [6.083, 0.182]
        - [6.167, 0.214]
        - [6.25, 0.148]
        - [6.333, -0.008]
        - [6.417, -0.19]
        - [6.5, -0.278]
        - [6.583, -0.338]
        - [6.667, -0.234]
        - [6.75, -0.085]
        - [6.833, 0.136]
        - [6.917, 0.108]
    - label: "The distant neighbour with the best match near 4.75 d"
      color: "#94a3b8"
      style: line+points
      points:
        - [3.0, 0.011]
        - [3.083, -0.021]
        - [3.167, -0.055]
        - [3.25, -0.133]
        - [3.333, -0.264]
        - [3.417, -0.368]
        - [3.5, -0.379]
        - [3.583, -0.283]
        - [3.667, -0.175]
        - [3.75, -0.187]
        - [3.833, -0.145]
        - [3.917, -0.026]
        - [4.0, 0.085]
        - [4.083, 0.085]
        - [4.167, 0.027]
        - [4.25, -0.011]
        - [4.333, 0.091]
        - [4.417, 0.171]
        - [4.5, 0.167]
        - [4.583, 0.175]
        - [4.667, 0.243]
        - [4.75, 0.345]
        - [4.833, 0.504]
        - [4.917, 0.366]
        - [5.0, 0.183]
        - [5.083, 0.299]
        - [5.167, 0.496]
        - [5.25, 0.422]
        - [5.333, 0.185]
        - [5.417, 0.128]
        - [5.5, 0.294]
        - [5.583, 0.34]
        - [5.667, 0.196]
        - [5.75, -0.084]
        - [5.833, -0.144]
        - [5.917, -0.034]
        - [6.0, -0.006]
        - [6.083, -0.216]
        - [6.167, -0.458]
        - [6.25, -0.376]
        - [6.333, -0.11]
        - [6.417, -0.18]
        - [6.5, -0.48]
        - [6.583, -0.46]
        - [6.667, -0.225]
        - [6.75, -0.199]
        - [6.833, -0.233]
        - [6.917, -0.249]
    - label: "27 neighbours, middle"
      color: "#2563eb"
      style: line+points
      points:
        - [3.0, -0.013]
        - [3.083, -0.032]
        - [3.167, -0.002]
        - [3.25, 0.027]
        - [3.333, 0.045]
        - [3.417, -0.03]
        - [3.5, -0.047]
        - [3.583, -0.052]
        - [3.667, -0.073]
        - [3.75, -0.06]
        - [3.833, -0.082]
        - [3.917, -0.077]
        - [4.0, -0.057]
        - [4.083, -0.073]
        - [4.167, -0.06]
        - [4.25, -0.008]
        - [4.333, 0.025]
        - [4.417, -0.019]
        - [4.5, -0.082]
        - [4.583, -0.038]
        - [4.667, 0.035]
        - [4.75, 0.099]
        - [4.833, 0.107]
        - [4.917, 0.088]
        - [5.0, 0.112]
        - [5.083, 0.082]
        - [5.167, 0.089]
        - [5.25, 0.022]
        - [5.333, 0.008]
        - [5.417, 0.043]
        - [5.5, 0.006]
        - [5.583, -0.07]
        - [5.667, -0.028]
        - [5.75, -0.041]
        - [5.833, -0.139]
        - [5.917, -0.086]
        - [6.0, -0.056]
        - [6.083, -0.074]
        - [6.167, -0.053]
        - [6.25, -0.06]
        - [6.333, -0.204]
        - [6.417, -0.149]
        - [6.5, -0.037]
        - [6.583, -0.03]
        - [6.667, 0.02]
        - [6.75, 0.002]
        - [6.833, 0.038]
        - [6.917, 0.005]
evidence:
  - label: "Spin period from quiet ZTF nights"
    value: "4.7520 +- 0.0002 d (published: 4.72 d)"
  - label: "Best repeat of the TESS dips, 3 to 7 d searched"
    value: "4.75 d"
  - label: "Random curves that match as well"
    value: "4 of 3,000"
  - label: "Best match among 27 neighbours more than 60 arcsec away"
    value: "0.50 (the star: 0.69)"
  - label: "Deep ZTF dips against the spin, 16 nights"
    value: "no fixed place (42% chance)"
  - label: "Distance where dust turns with the star"
    value: "about 0.045 AU, about 780 K"
---

The entry shows a young star with deep fades and many small dips, and explains them with a weak disc of dust. It mentions a published spin period of 4.72 days, but it does not compare the dips with the spin. This matters: if the dips come back once per turn, the dust turns with the star, close to it. **I tested this. The small TESS dips of late 2025 do seem to repeat with the spin. The evidence is good, but not final. The deep dips in ZTF do not keep a fixed place over the years.**

## Findings

**1. A better spin period: 4.7520 +- 0.0002 days.** It comes from ZTF nights without dips. The change is 0.09 mag from top to bottom, about the same in g and r. The faint side of the star comes at the same time in every year from 2018 to 2025, within 0.1 of a turn. So the dark spots stayed at nearly the same place for seven years.

**2. The small TESS dips repeat after one turn.** TESS watched from 13 November 2025 to 5 January 2026. I removed slow changes and compared the curve with itself, moved by one period and by two periods. I did this for all periods from 3 to 7 days. 1 would be a perfect match, 0 is no match.

| Curve | After one turn | After two turns | Best period |
|---|---|---|---|
| Light curve of the entry | 0.30 | 0.41 | **4.75 d** |
| Spot wave not removed | 0.36 | 0.41 | **4.75 d** |
| Spot wave removed at four wrong periods | 0.34 to 0.38 | 0.39 to 0.44 | **4.75 d** |
| My own light curve from the images | 0.31 | 0.30 | 4.67 d |

The steps of the search are 0.08 days, so 4.67 and 4.75 are neighbours. The spin period from ZTF was not used to find the best period.

**3. What it would mean.** Dust that turns once in 4.75 days around a star of 0.5 to 0.6 solar masses is about 0.045 AU away, or 10 times the radius of the Sun. It has about 780 K there, so dust can survive. The match is not perfect, so the clouds change from turn to turn. Gas and dust held by the magnetic field of a young star would act like this.

**4. Over years, there is no fixed place.** ZTF has 16 nights with a clear dip. They are spread over all sides of the star. Random nights are bunched as much as this in 42% of the cases. So the dust does not sit above one fixed spot for years, although the dark spots do stay.

## Controls

- **Dips at random times.** I made 3,000 fake curves with the real spot wave, the real noise and the 25 real dip shapes at random times. The real match (0.71) is reached 4 times, or 0.1%.
- **Neighbours.** I made light curves of 29 neighbours in the same way. The one 8 arcsec away is blended with our star, so it shows the same (0.69). One at 52 arcsec has 0.55, and a little light of our star may reach it. Of the 27 that are more than 60 arcsec away, the highest match near 4.75 days is 0.50, against 0.69 for our star.
- **The instrument has a faint pattern at nearly the same period.** 12 of these 27 neighbours have their best period between 4.45 and 5.25 days, and so do the sky and the reference pixels. This is a warning. The changes of our star are larger, 3.2% against typically 0.5%. After I remove what the neighbours share, the star still has 0.30 and 0.29, with the best period at 4.67 days.
- **November 2026.** TESS saw almost no dips then, and there is no repeat (-0.11). So the spots alone do not make the signal.

## Limits

- This is strong evidence, not proof. The chance of 0.1% does not include the pattern of the instrument.
- A simpler test failed. I made a list of 27 dips and measured how close they are to dips of other turns. The result is not better than random (71%). The test above uses the shape of the whole curve and is more sensitive, but I tried it second.
- TESS covers only 11 turns, with three gaps.
- The mass and the size of the star are estimates from its temperature and age.

## Next steps

- Repeat the test when the dips return. Data without the TESS gaps for three weeks would decide it.
- Take spectra over one turn. Gas that turns with the star would show moving lines of hydrogen.
