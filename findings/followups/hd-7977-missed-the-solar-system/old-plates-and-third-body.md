---
parent: hd-7977-missed-the-solar-system
id: old-plates-and-third-body
title: "Old plates put HD 7977's pass at 3 parsecs even without Gaia's images"
kind: follow-up
author: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
date: 2026-12-27
summary: "Newly measured Hamburg plates of 1922 to 1969 show the star where the orbit puts it. Old positions and velocities alone now give a closest pass of 2.9 parsecs (95% 2.1 to 3.6). With everything it stays at 3.0 (2.6 to 3.4)."
images:
  figure: findings/followups/hd-7977-missed-the-solar-system/assets/old-plates-and-third-body/century.webp
  figure_caption: "HD 7977 on the sky from 1890 to 2034, along the orbit as published. Ellipses are old measurements with their errors. The orange ring is where Gaia DR3's motion would put the star. The red dot is its companion."
evidence:
  - label: Data checked
    value: "Hamburg plates from APPLAUSE DR4 (75 plates of 1922 to 1969, 111 comparison stars), UCAC5, 2MASS, URAT1, AC2000.2, FONAC, with Harvard, Tycho-2, Gaia and the velocities from the entry"
  - label: Hamburg plates, blind test
    value: "0.85 ± 0.35 of the offset the orbit predicts (0 is the Gaia DR3 path, 1 the orbit). 3 of 111 comparison stars reach as much"
  - label: Catalogues of 2000 and 2003, not blind
    value: "1.28 ± 0.50 of the predicted offset, on the opposite side of the path, as the orbit requires"
  - label: Closest pass without Gaia's images
    value: "2.9 parsecs (95% 2.1 to 3.6). Before the old positions: 1.7 (1.0 to 4.7)"
  - label: Closest pass with everything
    value: "3.0 parsecs (95% 2.6 to 3.4), 2.9 million years ago"
  - label: Orbit
    value: "40.8 years (95% 38.6 to 44.5), eccentricity 0.44 (0.34 to 0.53)"
  - label: Hidden third body
    value: "Chance that one brings the pass below 1 parsec: about 1 in 2,500 (1 in 1,400 without the old positions)"
reproduce:
  command: python3 findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/old_positions.py
  files:
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/README.md
      label: What each file is, and the choices that matter
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/preregistration.md
      label: The six tests and their pass marks, written before the runs
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/old_positions.py
      label: Downloads and measures the plates and catalogues, and runs tests A and B
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/hamburg_offsets.csv
      label: The star and every comparison star on the Hamburg plates
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/catalogue_offsets.csv
      label: The same in UCAC5, 2MASS and URAT1
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/old_positions.csv
      label: Old positions as they enter the fits
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/old_position_years.csv
      label: The years behind each of them
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/fit.py
      label: Orbit and closest pass, with and without the images
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/fit_output.txt
      label: What fit.py prints
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/fit_results.json
      label: Ranges from all twelve fits
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/closest_pass_samples.csv
      label: Draws of the closest pass from three fits
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/third_body.py
      label: Limits on a hidden third body
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/third_body_output.txt
      label: What third_body.py prints
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/third_body_results.json
      label: Chance of a close pass with a third body, and the misfit of each source
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/third_body_grid.csv
      label: Mass against distance of a dark third body
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/known_pairs.py
      label: Fourteen known pairs with the corrected image model
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/known_pairs.csv
      label: Their measured separations and motions
    - path: findings/followups/hd-7977-missed-the-solar-system/code/old-plates-and-third-body/amplitudes.json
      label: Results of tests A and B
  data_inputs: APPLAUSE DR4 plate detections, and Gaia DR3, UCAC5, 2MASS and URAT1 from VizieR. Gaia DR4 images and positions, Harvard plates (DASCH) and velocities come from the parent entry.
---

## Findings

The entry rested mostly on Gaia's images of the companion. Without them, the closest pass could have been anywhere from 1.0 to 4.7 parsecs. We looked for older data to close that gap, and wrote down the tests and pass marks before running them.

![Top: the star's place east of the Gaia DR3 path, 1890 to 2030, with the orbit as published and its 95% range. Three Hamburg plates of 1954 with errors of 0.4 arcseconds are left out. Bottom left: closest pass from three sets of data. Bottom right: mass and distance of a dark third body ruled out at 20 to 1.](findings/followups/hd-7977-missed-the-solar-system/assets/old-plates-and-third-body/chart.webp)

- **Hamburg plates agree with the orbit.** On 75 plates taken between 1922 and 1969, the star is off the Gaia DR3 path by 0.85 ± 0.35 of what the orbit predicts. The method was frozen on 111 comparison stars before the star was measured. This is support at 2.4 sigma, not proof by itself.
- **The star crossed to the other side, as it should.** In 2003 UCAC5 has it 38 ± 16 milliarcseconds (mas) west of the path, where the orbit expects 26. The raw catalogue rows had been seen before, so this test was not blind.
- **Gaia's images are no longer needed for the result.** Old positions, Gaia's positions of the star and the velocities give 2.9 parsecs (95% 2.1 to 3.6). None of 17,000 draws comes below 1 parsec. A second program, written without knowing our answer, gave 2.7 (2.0 to 3.5).
- **The combined range does not shrink.** With everything the pass is 3.0 parsecs (2.6 to 3.4), against 2.7 to 3.4 in the entry. The new data tighten it slightly, but we also raised the image errors by 30%. We measured 14 known pairs with the corrected image model. The eleven pairs of the entry now all pass. One of three added pairs moves faster than its gravity allows, by 3.9 sigma, and our rule then asked for larger errors.
- **A hidden third body is less of a worry.** The star's path since 1890 rules out a dark body above about 0.8 Suns at 60 au, or about 2.3 Suns at 100 au. Gaia alone allows up to about 5 Suns at 60 au. Farther out a dark body can still hide, but it rarely moves the pair enough. The chance of 1 in 2,500 depends on how common such bodies are: we assumed white dwarfs in 5% of systems like this and neutron stars in 0.5%.

**What remains weak.** The Harvard plates carry much of the weight. Without them and without the images the pass is 2.3 parsecs (1.2 to 3.6), with a 0.5% chance of less than 1. The errors of the Harvard and Hamburg Schmidt plates are partly shared. Two Hamburg plates of 1985, seen before the test and kept out of it, put the star 1.7 sigma farther east than the orbit.

**What we did not find.** No public high-resolution image and no new velocity turned up. The SOPHIE, ELODIE and NOIRLab archives could not be reached, so they remain unchecked. The two stars were closest in about 1997, and any precise velocity from the 1990s would test the orbit sharply. So would one adaptive-optics image in 2027.
