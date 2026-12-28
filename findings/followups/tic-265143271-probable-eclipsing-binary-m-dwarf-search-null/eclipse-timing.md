---
parent: tic-265143271-probable-eclipsing-binary-m-dwarf-search-null
id: eclipse-timing
title: "TIC 265143271 has four stars, probably five: the companion on Gaia's 780-day orbit is an eclipsing pair"
kind: follow-up
author: "Maxim Brochin (@brochin5671)"
date: "2026-12-28"
summary: "The heavy companion on Gaia DR4's 780-day orbit of TIC 265143271 is two stars that eclipse each other every 1.58 days. That makes four stars, probably five. The eclipses in nine TESS sectors shift by up to 21 minutes, as that orbit predicts. This analysis is exploratory."
evidence:
  - label: "Timing test"
    value: "χ² for 15 degrees of freedom: 1,768 for a constant period, 45 for Gaia's position orbit and masses with nothing tuned, 31 with the orbit free inside Gaia's errors"
  - label: "Wide orbit"
    value: "The joint fit gives 781.6 ± 1.1 d. Gaia DR4 gives 779.9 ± 2.3 d from positions and 766.5 ± 6.9 d from speeds. The orbit from speeds fits badly with nothing tuned (χ² = 966)"
  - label: "Light travel time"
    value: "The eclipsing pair's wide orbit is 13.2 ± 0.4 light-minutes in radius. A full orbit moves the eclipses by about 26 minutes, and the nine sectors caught 21 of them"
  - label: "Masses"
    value: "Bright star plus its unseen partner 2.90 ± 0.22 Suns, the partner at least 0.90 ± 0.04, and the eclipsing pair 2.30 ± 0.18"
  - label: "Eclipse period"
    value: "1.578642 d, with the light travel time taken out"
  - label: "Clock check"
    value: "In the same sectors, J1918-7932 is steady to 0.31 min, and J2110-8225 to 0.03 min in the seven that saw it"
  - label: "ASAS-SN"
    value: "5,278 points between 2014 and 2026 show both eclipses, and alone give 1.0 ± 0.25 times the expected effect (χ² lower by 17 than without it)"
  - label: "Cross-check"
    value: "Separate code, written without use of this one, gives the same 18 times (χ² = 10.7) and the same orbit and masses within the errors"
  - label: "Fifth star"
    value: "Gaia DR4 6359847628997832832, G = 17.37, 2.6 arcsec away, with the same parallax and proper motion. Gaia lists the two as a resolved pair"
images:
  figure: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/assets/eclipse-timing/orbits.webp
  figure_caption: "Left: my eclipse times, and the curve expected from Gaia DR4's wide orbit and masses. Only the pair's period and its two eclipse dates are fitted. Right: Gaia DR4's speeds of the bright star on the 8.879 d orbit, with the wide orbit taken off."
reproduce:
  command: "uv run --with numpy==2.5.5 --with scipy==1.18.1 python findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/fit.py"
  data_inputs: "TESScut pixels (MAST), Gaia DR4 orbits, masses and epoch velocities, ASAS-SN Sky Patrol V3. The attached code gives the timing results and the figure. The light curve in the animation is the one in my first entry."
  files:
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/measure.py
      label: "Downloads the TESS pixels (2 GB) and measures the eclipse times"
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/times.csv
      label: "Eclipse times of the star and seven comparison binaries"
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/fit.py
      label: "Orbit test, masses, other causes and comparison binaries"
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/speeds.csv
      label: "Gaia DR4's 38 epoch velocities"
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/fit_output.txt
      label: "Output of fit.py"
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/asassn.py
      label: "ASAS-SN check"
    - path: findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/code/eclipse-timing/figure.py
      label: "Draws the figure (needs matplotlib and astropy)"
credit:
  observed_by: "NASA TESS; ESA Gaia; ASAS-SN (Shappee et al. 2014, Kochanek et al. 2017, Sky Patrol V3)"
  measured_by: "Maxim Brochin with Claude (Anthropic)"
  orbits_and_neighbour: "Both orbits, the masses used for the prediction and the neighbour's data are from Gaia DR4"
---

## The system

This began as a planet-like signal in my red dwarf search. The dips came from a brighter star 68 arcsec away, TIC 265143271. Gaia DR4 already gave that star an unseen partner on an 8.879 d orbit and one heavy companion about 780 days out. That companion was a puzzle, since it weighs about 2.3 Suns but gives only a fifth of the bright star's light.

The eclipse times now show that this companion is the eclipsing pair from my first entry. It is two stars, not one, so the system has four:

- **Pair 1:** the bright star and its unseen partner, every 8.879 days
- **Pair 2:** two stars that eclipse each other every 1.58 days
- **Wide orbit:** the two pairs circle each other in about 780 days

A small, faint neighbour moves with them and is probably a fifth star.

![Animation of the two pairs, beside the eclipsing pair and its TESS light curve. The light curve is real data. The stars are a sketch, with sizes, distances and colours not measured.](findings/followups/tic-265143271-probable-eclipsing-binary-m-dwarf-search-null/assets/eclipse-timing/system.webp)

## How the eclipses show it

The eclipses work like a clock. When the pair is on the far side of the wide orbit, its light needs longer to reach us and the eclipses run late. On the near side they run early. In nine sectors, 2019 to 2026, they do this as Gaia's orbit predicts.

## What this tells us

- **The heavy companion** is explained, since two stars of about 1.15 Suns each, if they are alike, are much fainter than one star of 2.3 Suns
- **The masses** of both pairs come from how the stars move, not from how bright they are
- **The next test** is open to anyone, with the eclipses expected to run earliest around December 2027 and latest around October 2028

## How sure is it

My earlier timing test, with rules set beforehand, ended undecided, since too few comparison stars could be timed well enough. This second analysis is exploratory. I chose its method after that result.

I timed deep and shallow eclipses separately, with times corrected for this star's own position. Both kinds move together (correlation 0.99). A slowly turning orbit would move them in opposite directions, and it fits badly (χ² = 1,378). Spots would not follow Gaia's orbit. No other count of eclipses comes close.

## Clock and method check

If TESS's clock or my method were wrong, other eclipsing stars would show the same shifts. I timed seven of them in the same sectors. Three are steady, so a clock error cannot explain the shifts. The other four drift by up to 12 minutes, each in its own way. For J2040-7925, J1913-7645 and J1915-7623, Gaia DR4 lists a wide orbit of their own, and those orbits explain most of the drift. J2008-8411 drifts by 6 minutes with no such orbit in Gaia, and I cannot explain it.

## Limits

- The times scatter a little more than their errors allow (probability 0.009).
- The partner on the 8.879 d orbit has not been seen, so its type is open.
- Nobody seems to have reported this system before, going by what I could check:
  - On 28 December 2026: VSX, the TESS EB catalogue and SIMBAD's Harvard mirror
  - For my first entry: ASAS-SN, Gaia DR3, ADS, OpenAlex, Zenodo and published lists of binaries, such as Birko et al. (2019) and Kostov et al. (2025)
  - Not found: Pawar et al. (2027), which the TESS EB catalogue cites and which may already give the eclipse period
