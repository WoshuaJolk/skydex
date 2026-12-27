---
parent: gaia-dr4-5601383548728752128-black-hole-candidate
id: separate-positions-one-body-or-two
title: "Black hole candidate stays heavy with other positions (5.4 to 17 Suns), but two neutron stars are not fully excluded"
kind: follow-up
author: "Cătălin (@carpati360), with Claude (Anthropic)"
date: 2026-12-27
summary: "One orbit for the single Gaia passes and speeds, two 1999 sky surveys and Harvard's own plate positions gives one hidden body of 5.4 to 17 Suns (99.7%). No position comes from the entry. Two neutron stars on separate orbits fit worse, but survive if the errors are doubled."
evidence:
  - label: "Weight, everything together"
    value: "6.1 to 11.4 Suns (95%), 5.4 to 16.8 (99.7%); up to 20.4 if one odd Gaia pass is kept"
  - label: "All old position errors doubled"
    value: "4.3 to 13.9 (95%), 3.2 to 21.5 (99.7%)"
  - label: "Gaia and the 1999 surveys, no photographic plates"
    value: "2.4 to 10.1 (95%), at least 2.1 (99.7%); 1.4 Suns costs 42 in chi2"
  - label: "Star in UCAC4 (about 1999)"
    value: "104 +/- 14 mas south of its straight Gaia DR3 path; none of 165 comparison stars is as far off"
  - label: "Two white dwarfs (1.4 + 1.4 Suns) instead of one body"
    value: "chi2 worse by 75; by 16 with doubled errors"
  - label: "Two heavy neutron stars (2.3 + 2.3 Suns) instead"
    value: "chi2 worse by 17; by 1 with doubled errors or without the 24-inch plates"
  - label: "Speed in January 2027"
    value: "42 to 49 km/s (95%); every weight from 2.8 to 17 Suns allows values near 43"
images:
  figure: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/assets/separate-positions-one-body-or-two/figure.webp
  figure_caption: "Left: distance north of the straight Gaia DR3 path, with the best orbits for three weights (lines). The entry's Palomar and UK photographs (triangles) were not used in the fit. Right: weights allowed by Gaia with each set of older positions; dotted and dashed lines mark 1.4 and 2.3 Suns, about the heaviest white dwarf and neutron star."
reproduce:
  command: cd findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two && python3 positions.py && python3 orbit.py && python3 two_bodies.py && python3 figure.py
  files:
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/positions.py
      label: Older positions of the star from the plates and the surveys
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/orbit.py
      label: Orbit fit for each weight (numpy, scipy; about 5 minutes)
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/two_bodies.py
      label: Fit with two hidden bodies (needs gcc; about 15 minutes)
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/two_bodies.c
      label: Search program used by two_bodies.py
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/figure.py
      label: Figure
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/fetch_gaia.py
      label: Makes the two Gaia tables from the archive (needs astropy)
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/gaia_passes.csv
      label: 125 Gaia DR4 passes
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/gaia_speeds.csv
      label: 57 Gaia DR4 speeds
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/survey_field_stars.csv
      label: Star (first row) and 520 field stars, Gaia DR3 place and motion, 2MASS (S1), UCAC4 (S2), GSC 2.3 (S3, not used)
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/old_positions.csv
      label: Output of positions.py
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/starts.csv
      label: Starting orbits
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/results.json
      label: Output of orbit.py
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/curves.json
      label: Best orbits drawn in the figure
    - path: findings/followups/gaia-dr4-5601383548728752128-black-hole-candidate/code/separate-positions-one-body-or-two/two_bodies.json
      label: Output of two_bodies.py
  data_inputs: "Gaia DR4 epoch astrometry and epoch radial velocities; Gaia DR3; 2MASS and UCAC4 (copies in the Gaia archive); DASCH plate positions from the follow-up harvard-pipeline-positions by Avi Agola"
---

## What this adds

The discovery is Danielius Stasiulis's (@xndanius). Avi Agola (@Phytonking) then showed, with positions from Harvard's own pipeline, that the shift on the old plates is real. He listed three things he could not do: give an upper limit, test the single Gaia speeds, and test two bodies against one. This follow-up does these three, and adds two sky surveys. **None of the positions in our fit were measured by the entry.**

## The older positions

- **Harvard plates.** Avi Agola's published offsets, averaged again with separate code. The errors are the scatter of the comparison stars.
- **2MASS and UCAC4, about 1999.** The catalogues, corrected with Gaia stars around the target. The star is 104 +/- 14 mas south of its straight Gaia path in UCAC4 and 127 +/- 40 mas in 2MASS. None and 2 of 165 comparison stars are as far off.

The entry already used 2MASS and a later version of UCAC. Our calibration is separate.

## One hidden body

| Data | 95% (Suns) | 99.7% (Suns) | chi2 cost of 1.4 / 2.3 Suns |
| --- | --- | --- | --- |
| Gaia alone | 0.9 to 6.6 | 0.7 to 18.5 | 0 / 0 |
| Gaia and the 1999 surveys | 2.4 to 10.1 | 2.1 to 20.7 | 42 / 5 |
| Gaia and Harvard 8- and 10-inch | 4.0 to 18.4 | 2.6 to 26.7 | 18 / 10 |
| Gaia and Harvard 24-inch | 5.9 to 11.1 | 5.2 to 16.5 | 96 / 56 |
| **All** | **6.1 to 11.4** | **5.4 to 16.8** | **162 / 74** |
| All, errors of the old positions doubled | 4.3 to 13.9 | 3.2 to 21.5 | 38 / 17 |

- **A white dwarf is excluded without any photographic plate.** The 1999 surveys are enough.
- **There is an upper limit.** The single Gaia passes give it. One pass (2018.88) is 8 sigma off and is left out. With it, the range is 5.8 to 20.4 Suns.
- **The single Gaia speeds agree.** Without them the range is 5.8 to 15.3.
- **Star of 0.85 or 1.05 Suns:** the limits move by less than 0.2.
- **An unknown common error of 100 mas in the 24-inch plates:** 4.7 to 19.6 Suns.

**A check on photographs we did not use.** The 8-Sun orbit puts the star at +157 / -577 mas (east / north) in 1956. The entry measured +190 / -527 on the Palomar plates. For 1979-80 the north value agrees (-311 against -315), but the entry's east value is 2.4 sigma larger (+180 against +51).

## One body or two?

We fitted two dark bodies on separate orbits, with a stability rule for three-body systems (Mardling and Aarseth). This model has more free numbers than one body, so it should fit better, not worse.

| Two bodies | All data | Errors doubled | Without the 24-inch plates |
| --- | --- | --- | --- |
| 1.4 + 1.4 Suns | 75 worse | 16 worse | 28 worse |
| 2.3 + 2.3 Suns | 17 worse | 1 worse | 1 worse |

**Two white dwarfs do not work.** Two of the heaviest neutron stars fit clearly worse with all data, but only the 24-inch plates show it, and doubled errors remove the difference. The entry excludes them with its own plate measurements, which have smaller errors. So this last step to a black hole still rests on one set of plates.

A tight pair of dark bodies would act like one body here. With normal errors it would need at least 5.4 Suns together, more than two neutron stars of 2.3.

## The January 2027 speed

We expect 42 to 49 km/s, or 39 to 49 with the odd pass (the entry: 37 to 45.5). But bodies of 2.8, 5, 8, 10, 14 and 17 Suns all allow a speed near 43. **One spectrum can test the orbit, but it cannot tell a black hole from a lighter body.** A speed well below 37 km/s would count against one heavy body.

## Limits

- The 24-inch plates are the same glass the entry used. A flaw in the plates would affect all three studies.
- UCAC4 does not list the exact date of its exposure. We used 1999.2. Dates from 1998.0 to 2000.5 change the limits by less than 0.4 Suns.
- We took the listed Gaia parallax offset (-0.064 mas) into account. The raw parallax gives 5.7 to 18.0 Suns.
- We did not test for light from the hidden body.
- Two other AI models checked our orbit code, the surveys and the two-body test on anonymous data and agreed. That version used the entry's photographs. They have not checked this final fit, and no outside astronomer has.

## Next steps

- Measure the 24-inch plates again with other software. They decide between one black hole and two neutron stars.
- Take spectra over several years, not only one.
