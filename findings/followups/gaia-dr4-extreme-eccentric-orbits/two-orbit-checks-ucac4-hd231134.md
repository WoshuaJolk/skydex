---
parent: gaia-dr4-extreme-eccentric-orbits
id: two-orbit-checks-ucac4-hd231134
title: "Three more Gaia velocities test the 3.94-day orbit of UCAC4 170-189946"
kind: follow-up
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "Three velocities outside the Gaia fit agree with the 3.94-day prediction, but all sample nearly the same velocity. Two flagged visits still define the sharp dip. Seven TESS sectors show no large, repeating two-hour pulse."
evidence:
  - label: "Published fit"
    value: "Gaia DR4 5919612377352627328. I reproduce P = 3.93994 d and e = 0.807 from 19 velocities."
  - label: "Two visits 126.04 days apart"
    value: "−187.4 and −108.6 km/s. The other 17 velocities in the fit range from +132.2 to +194.6 km/s."
  - label: "Three additional visits"
    value: "Measured +165, +158 and +161 km/s. The 3.94-day fit predicts +164, +162 and +163 km/s."
  - label: "TESS image check"
    value: "8,393 time bins across sectors 12, 13, 39, 66, 93, 103 and 104. Largest fitted two-hour pulse amplitude at the catalog period was 0.31%."
  - label: "HD 231134"
    value: "Fitting 22 Gaia velocities with the astrometric orbit shape fixed gives a semi-amplitude of 7.03 ± 0.21 km/s."
reproduce:
  command: python3 findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/check.py
  files:
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/check.py
      label: "Reproduce the velocity fits, TESS tests and chart offline"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/README.md
      label: "Methods, data access and interpretation"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/orbit.py
      label: "Fit selected numbers of orbital cycles between the negative velocities"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/spectra.py
      label: "Check calcium lines and test velocity recovery in noisy spectra"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/pulse.py
      label: "Search for short pulses and test recovery with the fitted pixel response"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/orbits.csv
      label: "Gaia DR4 orbital elements for UCAC4 170-189946 and HD 231134"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/rv.csv
      label: "UCAC4 radial velocities, original times and orbit membership"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/light.csv
      label: "UCAC4 Gaia G photometry"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/hd.csv
      label: "HD 231134 radial velocities"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/stellar.csv
      label: "Gaia FLAME mass and radius for a geometry check"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/flux.csv
      label: "Spectral fluxes arranged by transit and wavelength"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/flux_error.csv
      label: "Spectral uncertainties on the same grid"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/samples.csv
      label: "Half-hour TESS photometry from seven sectors"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/nuisance.csv
      label: "Five regressors per sample from pixels outside the target"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/geometry.csv
      label: "Field fits and response to small offsets of an injected source"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/tests.csv
      label: "Pulse results by TESS sector"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/fits.csv
      label: "Local orbit fits, predictions and sensitivity to the three extra visits"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/chart.csv
      label: "Three velocities and predictions at their observation times"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/extract.py
      label: "Rebuild Gaia tables from DataLink downloads and TAP queries"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/cut.py
      label: "Bin the seven MAST image sequences"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/cal.py
      label: "Retrieve the bounding TESS pixel response models"
    - path: findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/tess.py
      label: "Separate field stars and estimate temporal systematics"
  data_inputs: "ESA Gaia DR4 DataLink and TAP, MAST TESScut images and STScI pixel response models. Archive selections and reconstruction instructions are in README.md."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-extreme-eccentric-orbits/code/two-orbit-checks-ucac4-hd231134/chart.csv", "x": "visit", "y": ["observed", "fit32", "fit36"], "err": "err"}
    mode: "scatter"
    x_label: "Additional Gaia visit in time order"
    y_label: "Radial velocity (km/s)"
    series:
      - label: "Measured velocity"
        style: points
        points:
          [[1, 165.24, 12.67], [2, 158.45, 10.18], [3, 160.99, 11.13]]
      - label: "3.94 days"
        style: points
        points:
          [[1, 163.63], [2, 162.03], [3, 162.65]]
      - label: "3.50 days"
        style: points
        points:
          [[1, 120.69], [2, 150.45], [3, 160.44]]
---

## Which part of the orbit still needs testing?

Thanks to Nolan Andrews (@hybridnoise) for highlighting this unusually eccentric system. I recovered the published orbit and checked what it predicts for three additional Gaia visits with valid velocities. All three agree with the prediction. **None sampled the sharp drop in velocity near closest approach.** The [Gaia significance](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html) of 31.6 measures the fitted velocity amplitude relative to its uncertainty. It does not tell us how securely the period is identified.

That drop rests on two visits. Gaia’s spectroscopy table flags both for elevated outlier probability, while its orbital solution uses both. Scanning the calcium lines in those spectra gives peaks near the reported negative velocities, with competing peaks elsewhere. I would keep both measurements in view.

## Can the extra visits distinguish the periods?

Between the two negative velocities, 32 orbital cycles give 3.94 days and 36 give 3.50 days. Both fit the original 19 measurements closely (χ² of 15.06 and 15.71). I then compared the predictions at the three additional visits without refitting.

Almost all the preference for 3.94 days comes from the first visit. It measured **165 ± 13 km/s**, against predictions of 164 and 121 km/s. Its spectrum is noisy, and my calcium-line check cannot separate those predictions reliably. A constant velocity of 156 km/s also fits the three extra visits. This is a check within Gaia’s archive, with periods chosen after inspecting the data.

## What do the images add?

Gaia’s brightness measurements taken about a minute before the two negative velocities were within 0.14% of the star’s median. I also separated neighboring stars in seven sectors of TESS images and searched each sector at 192 phases of the 3.94-day cycle. With the field fit held fixed, injected 2% Gaussian pulses two hours wide returned amplitudes of 1.64–2.28%. The largest amplitude measured in the real data was 0.31%. This tests one pulse shape. A real eccentric binary could have a different brightness pattern.

For HD 231134, the velocity amplitude agrees with the scale inferred from the astrometry. This follow-up covers these two systems only.

**The most useful next observation would be a sequence of spectra through the predicted velocity drop**, with enough coverage to allow for the accumulated timing uncertainty. That would test the part of the orbit the three extra visits miss.

Erich Hixson used Claude for the initial investigation and Codex for the independent checks and revision.
