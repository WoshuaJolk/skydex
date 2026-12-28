---
parent: tic-154424475-eclipses
id: companion-seen-in-the-spectra
title: "TIC 154424475: the companion is in the spectra, and TESS saw five eclipses, not three"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Gaia raw spectra show the companion of TIC 154424475, with about 22% of the light. It pulled the listed Gaia velocities toward it. The stars have about 1.1 and 0.83 Suns, and 1.2 and 0.8 solar radii. TESS also caught two eclipses in 2024 that the entry missed."
reproduce:
  command: cd findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra && bash fetch.sh; python3 look.py | grep ^S; python3 orb.py; python3 phase2.py; python3 rvorb.py; python3 prof2.py; python3 templ.py; python3 tfit.py; for a in boot ctl fake null; do python3 tctl.py $a; done; python3 shape1.py; python3 extra.py; python3 plot.py
  files:
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/fetch.sh
      label: "TESS cutouts and Gaia spectra"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/bary.py
      label: "Light-travel correction for the star itself"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/look.py
      label: "Light curve of all sectors"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/sectors.txt
      label: "Which sectors hold an eclipse"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/orb.py
      label: "Single eclipse times and the period"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/times.csv
      label: "The eclipse times"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/orb.txt
      label: "Its output"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/phase2.py
      label: "Search for a second eclipse"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/phase2.txt
      label: "Its output"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/sload.py
      label: "Reads the Gaia spectra"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/rv_1984069870493477120.csv
      label: "Gaia single velocities"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/RvsEpochParametersDouble.csv
      label: "Gaia split velocities (none exist, header only)"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/rvorb.py
      label: "Orbit from the Gaia velocities"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/rvorb.txt
      label: "Its output"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/spec2.py
      label: "Two-star model of the raw spectra, line pattern free"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/prof2.py
      label: "Companion speed with a free line pattern"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/prof2.txt
      label: "Its output"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/templ.py
      label: "Line patterns of three solved binaries"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/templ.npz.txt
      label: "The line patterns as text"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/tfit.py
      label: "Two-star fit with a known line pattern"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/tfit.txt
      label: "Its output, three patterns and halves"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/tctl.py
      label: "Resampling, fakes, forced speeds"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/c_boot.txt
      label: "Result: resampled visits"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/c_ctl.txt
      label: "Result: forced speeds"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/c_fake.txt
      label: "Result: fakes with a companion"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/c_null.txt
      label: "Result: fakes without a companion"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/shape1.py
      label: "Radii and tilt from the eclipse shape"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/shape1.txt
      label: "Its output"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/extra.py
      label: "Brightness check, masses, next eclipses"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/extra.txt
      label: "Its output"
    - path: findings/followups/tic-154424475-eclipses/code/companion-seen-in-the-spectra/plot.py
      label: "Plot data"
  data_inputs: "TESS full-frame cutouts (TESScut) of all 8 sectors; 51 Gaia DR4 raw RVS spectra and velocities; Gaia DR3 parallax; 2MASS K; Gaia spectra of three other binaries as line patterns"
plot:
  mode: scatter
  x_label: "Hours from mid-eclipse"
  y_label: "Brightness (1 = normal)"
  series:
    - label: "Sector 56 (entry)"
      color: "#3aa0ff"
      style: points
      points:
        - [-4.0, 0.9995]
        - [-3.8, 0.9982]
        - [-3.6, 1.0013]
        - [-3.4, 1.0]
        - [-3.2, 1.0018]
        - [-3.0, 1.0015]
        - [-2.8, 1.0009]
        - [-2.6, 1.0015]
        - [-2.4, 0.9993]
        - [-2.2, 0.9939]
        - [-2.0, 0.9812]
        - [-1.8, 0.9578]
        - [-1.6, 0.9324]
        - [-1.4, 0.9017]
        - [-1.2, 0.8733]
        - [-1.0, 0.8358]
        - [-0.8, 0.811]
        - [-0.6, 0.7827]
        - [-0.4, 0.7631]
        - [-0.2, 0.7502]
        - [0.0, 0.746]
        - [0.2, 0.7483]
        - [0.4, 0.7643]
        - [0.6, 0.7834]
        - [0.8, 0.8098]
        - [1.0, 0.842]
        - [1.2, 0.8712]
        - [1.4, 0.9015]
        - [1.6, 0.9342]
        - [1.8, 0.9579]
        - [2.0, 0.9827]
        - [2.2, 0.9989]
        - [2.4, 1.0]
        - [2.6, 0.9994]
        - [2.8, 1.0001]
        - [3.0, 1.0009]
        - [3.2, 0.999]
        - [3.4, 0.9981]
        - [3.6, 0.9981]
        - [3.8, 0.9973]
        - [4.0, 0.9985]
    - label: "Sector 57 (entry)"
      color: "#7cc4ff"
      style: points
      points:
        - [-4.0, 0.9974]
        - [-3.8, 0.9998]
        - [-3.6, 1.0012]
        - [-3.4, 1.0015]
        - [-3.2, 0.9985]
        - [-3.0, 1.0009]
        - [-2.8, 0.999]
        - [-2.6, 1.002]
        - [-2.4, 1.0004]
        - [-2.2, 0.9952]
        - [-2.0, 0.9779]
        - [-1.8, 0.9582]
        - [-1.6, 0.926]
        - [-1.4, 0.8949]
        - [-1.2, 0.8649]
        - [-1.0, 0.8355]
        - [-0.8, 0.8049]
        - [-0.6, 0.7753]
        - [-0.4, 0.7543]
        - [-0.2, 0.7423]
        - [-0.0, 0.741]
        - [0.2, 0.7439]
        - [0.4, 0.7568]
        - [0.6, 0.776]
        - [0.8, 0.8035]
        - [1.0, 0.8324]
        - [1.2, 0.8669]
        - [1.4, 0.8994]
        - [1.6, 0.9286]
        - [1.8, 0.9583]
        - [2.0, 0.9788]
        - [2.2, 0.9944]
        - [2.4, 1.0001]
        - [2.6, 1.0001]
        - [2.8, 0.9994]
        - [3.0, 0.9986]
        - [3.2, 0.9998]
        - [3.4, 0.9991]
        - [3.6, 1.0018]
        - [3.8, 0.9979]
        - [4.0, 1.003]
    - label: "Sector 76 (new)"
      color: "#ff9f43"
      style: points
      points:
        - [-4.0, 1.0012]
        - [-3.8, 0.9978]
        - [-3.6, 0.9999]
        - [-3.4, 1.0001]
        - [-3.2, 0.9972]
        - [-3.0, 1.003]
        - [-2.8, 1.0049]
        - [-2.6, 1.0012]
        - [-2.4, 0.9993]
        - [-2.2, 0.9943]
        - [-2.0, 0.9815]
        - [-1.8, 0.9596]
        - [-1.6, 0.9283]
        - [-1.4, 0.8932]
        - [-1.2, 0.866]
        - [-1.0, 0.8302]
        - [-0.8, 0.8045]
        - [-0.6, 0.7731]
        - [-0.4, 0.749]
        - [-0.2, 0.7358]
        - [0.0, 0.7333]
        - [0.2, 0.7407]
        - [0.4, 0.7491]
        - [0.6, 0.7751]
        - [0.8, 0.8012]
        - [1.0, 0.832]
        - [1.2, 0.8618]
        - [1.4, 0.8931]
        - [1.6, 0.9284]
        - [1.8, 0.9539]
        - [2.0, 0.9769]
        - [2.2, 0.9928]
        - [2.4, 1.003]
        - [2.6, 0.9973]
        - [2.8, 0.9953]
        - [3.0, 0.999]
        - [3.2, 0.9998]
        - [3.4, 1.0032]
        - [3.6, 1.0001]
        - [3.8, 1.0017]
        - [4.0, 0.9986]
    - label: "Sector 77 (new)"
      color: "#ffc890"
      style: points
      points:
        - [-4.0, 0.9992]
        - [-3.8, 1.0023]
        - [-3.6, 1.0007]
        - [-3.4, 0.9983]
        - [-3.2, 0.9995]
        - [-3.0, 1.0002]
        - [-2.8, 1.0037]
        - [-2.6, 1.0033]
        - [-2.4, 1.0007]
        - [-2.2, 0.9958]
        - [-2.0, 0.9787]
        - [-1.8, 0.9579]
        - [-1.6, 0.9335]
        - [-1.4, 0.9053]
        - [-1.2, 0.8724]
        - [-1.0, 0.8407]
        - [-0.8, 0.8129]
        - [-0.6, 0.7863]
        - [-0.4, 0.7729]
        - [-0.2, 0.758]
        - [0.0, 0.7549]
        - [0.2, 0.7565]
        - [0.4, 0.7692]
        - [0.6, 0.7894]
        - [0.8, 0.8167]
        - [1.0, 0.842]
        - [1.2, 0.8741]
        - [1.4, 0.9024]
        - [1.6, 0.9304]
        - [1.8, 0.9603]
        - [2.0, 0.9817]
        - [2.2, 0.9949]
        - [2.4, 1.0005]
        - [2.6, 0.9962]
        - [2.8, 0.9998]
        - [3.0, 0.9993]
        - [3.2, 0.9995]
        - [3.4, 0.9979]
        - [3.6, 1.0006]
        - [3.8, 1.0036]
        - [4.0, 0.9984]
    - label: "Sector 84 (entry)"
      color: "#7bd88f"
      style: points
      points:
        - [-4.0, 1.0029]
        - [-3.8, 1.0014]
        - [-3.6, 1.0048]
        - [-3.4, 1.0018]
        - [-3.2, 0.9995]
        - [-3.0, 0.9974]
        - [-2.8, 1.0007]
        - [-2.6, 0.9988]
        - [-2.4, 0.9997]
        - [-2.2, 0.999]
        - [-2.0, 0.9771]
        - [-1.8, 0.9557]
        - [-1.6, 0.9256]
        - [-1.4, 0.8973]
        - [-1.2, 0.8605]
        - [-1.0, 0.8318]
        - [-0.8, 0.7978]
        - [-0.6, 0.7678]
        - [-0.4, 0.7498]
        - [-0.2, 0.7336]
        - [-0.0, 0.7333]
        - [0.2, 0.7395]
        - [0.4, 0.7509]
        - [0.6, 0.7704]
        - [0.8, 0.7966]
        - [1.0, 0.8286]
        - [1.2, 0.8634]
        - [1.4, 0.8949]
        - [1.6, 0.9261]
        - [1.8, 0.9527]
        - [2.0, 0.9769]
        - [2.2, 0.9934]
        - [2.4, 1.0016]
        - [2.6, 1.0019]
        - [2.8, 0.9986]
        - [3.0, 1.0007]
        - [3.2, 0.9975]
        - [3.4, 0.9972]
        - [3.6, 0.9979]
        - [3.8, 1.0017]
        - [4.0, 1.0013]
evidence:
  - label: "Eclipses in TESS"
    value: "5 (entry: 3); the new ones are in sectors 76 and 77"
  - label: "Period"
    value: "45.09434 +- 0.00001 days"
  - label: "Companion in the raw spectra"
    value: "fit better by 186; 20 fakes without one gain 0 to 9"
  - label: "Light share of the companion"
    value: "0.22 +- 0.01 (one line pattern; 0.21 to 0.23 over three)"
  - label: "Masses"
    value: "1.1 +- 0.3 and 0.83 +- 0.13 Suns"
  - label: "Radii"
    value: "1.23 +- 0.11 and 0.80 +- 0.10 Suns"
  - label: "Second eclipse"
    value: "none expected: the discs miss by about 1.5 times the sum of the radii"
---

The entry found three deep eclipses of this 45-day Gaia binary. It assumed a mass for the main star and got a companion of at least 0.7 to 0.8 Suns. We went back to the TESS images and to Gaia's raw spectra.

## Findings

**TESS saw five eclipses.** Two more are in sectors 76 and 77 (March and April 2024). They have the same depth and shape as the others (see the plot). All five keep one steady clock within 0.5 minutes. The period is 45.09434 ± 0.00001 days. The entry's 45.0943 days is right.

**The companion shines, and its lines are in the spectra.** Gaia lists one velocity per visit, as if there were one star. We fitted two moving stars to all 51 raw spectra. The fit improves by 186 over one star. The companion gives about 22% of the light.

| | Gaia's single velocities | Two stars in the raw spectra |
|---|---|---|
| Swing of the main star, km/s | 38.1 ± 0.9 | 41.3 ± 2.0 |
| Swing of the companion, km/s | not seen | 56 ± 8 |
| Eccentricity | 0.655 ± 0.013 | 0.641 ± 0.026 |

A single velocity mixes both stars, which move in opposite directions. So it makes the main star look slower than it is. The same raw spectra, fitted with one star only, give just 35 km/s. With the higher swing, the entry's own method gives a companion of 0.78 to 0.93 Suns instead of 0.68 to 0.82 (main star 1.0 to 1.4 Suns).

**Masses and sizes.** The eclipse shape gives the sizes. No stellar model is needed, only the total speed and the light share.

| | Main star | Companion |
|---|---|---|
| Mass, Suns | 1.1 ± 0.3 | 0.83 ± 0.13 |
| Radius, Suns | 1.23 ± 0.11 | 0.80 ± 0.10 |

This looks like a Sun-like star with an orange dwarf. The orbit is tilted by 88.2 degrees. The eclipse model fits well (chi2 35 for 42).

**Why there is no second eclipse.** The main eclipse happens near closest approach, where the stars are only 0.37 orbit sizes apart. At the other crossing, at phase 0.29 to 0.34, they are 1.4 orbit sizes apart. The small tilt is then enough for the discs to miss each other, by about 1.5 times the sum of their radii. TESS shows no dip deeper than 0.2% between phases 0.30 and 0.75.

## Controls

- **Fake spectra without a companion.** Twenty sets gain 0 to 9 when one is added. The real gain is 186.
- **Fake spectra with one.** Twenty sets return the right masses, 1.15 and 0.85 Suns, with a spread of 0.20 and 0.08.
- **Companion moving the wrong way.** Forced to move in step with the main star at 70 or 90 km/s, it gains less than 2. Slower wrong-way speeds (10 to 50 km/s) gain 65 to 120. A nearly still companion (10 km/s the right way) gains 147. So most of the gain shows that extra light is there, and about 40 of it shows that it moves as a companion should.
- **Halves.** Even and odd visits give a companion swing of 50 and 58 km/s, and 0.73 and 0.88 Suns.
- **Other line patterns.** We borrowed the pattern of lines from three binaries we solved before. The first fits best. The other two give swings of 60 and 53 km/s.
- **Brightness.** Stars of these sizes, at normal temperatures (about 6000 and 5200 K), should have an absolute K magnitude near 2.44. Gaia's distance (396 parsecs) and 2MASS give 2.55.

## Limits

- **The masses are loose.** The spectra are weak (signal about 6 times the noise). Our errors come from resampling the visits. The companion's speed has the largest error, and the mass of the main star depends on it most.
- Our first try left the line pattern free. It also found the companion (gain 407), but any swing between 20 and 57 km/s fitted almost equally well, and the two halves disagreed. We borrowed known patterns after seeing this.
- Both stars get the same line pattern. The companion is cooler, so its light share is approximate.
- The radii grow in step with the total speed: 5% more speed gives 5% larger stars. This sets most of their error.
- The TESS depth changes with the aperture (26% in the smallest, 21% in the largest), because fainter stars add light. We used the smallest.
- A faint third star is not excluded.

## Next steps

- **A few good spectra near closest approach** would give both masses to about 1%. From about half a day to four days after an eclipse, the two stars are more than 100 km/s apart, and the companion should be easy to see.
- **Next eclipses, as seen from Earth (UTC):** 6 January 2027 08:01, 20 February 10:21, 6 April 12:38, 21 May 14:52, 5 July 17:04, 19 August 19:16 and 3 October 21:30. The error is about 1 minute. The last one agrees with the entry's forecast.
