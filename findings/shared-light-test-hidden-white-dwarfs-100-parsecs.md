---
id: shared-light-test-hidden-white-dwarfs-100-parsecs
name: "Seventeen dark companions of nearby dwarf stars weighed twice by Gaia, and none gives measurable light"
short_description: "Gaia DR4 velocities and positions agree on 17 orbits; the unseen companions have 0.53-0.83 solar masses and no light"
claim: "Between 38 and 100 parsecs, 21 Gaia DR4 velocity orbits shorter than 25 days need a companion heavier than any normal star that could share the measured light. For 17 of them Gaia's positions give the same period to within 0.01 percent. Together both orbits give true companion masses of 0.53 to 0.83 solar masses, with a median of 0.57. The companions give 0.0 +/- 0.5 percent of the light on average, while two red dwarfs of the same total mass would give at least 23 percent. All 17 are therefore most likely white dwarfs. Thirteen were in our earlier entries. The other four were known only as candidates from Gaia's positions, and the velocities now confirm them."
claim_type: measurement
kind: white dwarf binaries
uat:
  - White dwarf stars
  - Compact binary stars
  - M dwarf stars
  - Astrometric binary stars
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-29"
viewer: data-plot
summary_rows:
  - label: Pairs weighed twice
    value: "17"
    dim: "by velocity and by position"
  - label: True companion masses
    value: "0.53 to 0.83"
    dim: "in units of the Sun's mass"
  - label: Light from the companions
    value: "0.0 +/- 0.5 percent"
    dim: "average of all 17"
  - label: Newly confirmed
    value: "4"
    dim: "41 to 61 parsecs away"
viewer_data:
  plot:
    mode: scatter
    title: "The companions give no light, but pairs of red dwarfs would"
    x_label: "True companion mass (solar masses)"
    y_label: "Companion light (measured system light = 1)"
    series:
      - label: "Measured: newly confirmed"
        points: [[0.54, -0.06], [0.53, -0.032], [0.53, 0.004], [0.55, -0.009]]
      - label: "Measured: in our earlier entries"
        points: [[0.58, -0.022], [0.59, -0.043], [0.63, 0.054], [0.83, -0.014], [0.57, -0.053], [0.59, 0.048], [0.67, -0.017], [0.56, 0.022], [0.54, -0.006], [0.83, -0.002], [0.56, -0.009], [0.64, 0.014], [0.55, 0.001]]
      - label: "Expected for two red dwarfs"
        points: [[0.54, 0.92], [0.58, 1.114], [0.59, 0.48], [0.53, 0.407], [0.63, 2.076], [0.83, 0.302], [0.57, 0.4], [0.59, 0.654], [0.67, 0.226], [0.53, 1.033], [0.55, 0.468], [0.56, 0.813], [0.54, 0.478], [0.83, 0.625], [0.56, 0.483], [0.64, 0.762], [0.55, 0.356]]
reproduce:
  command: "python findings/code/shared-light-test-hidden-white-dwarfs-100-parsecs/analyze.py"
  files:
    - path: findings/code/shared-light-test-hidden-white-dwarfs-100-parsecs/analyze.py
      label: "Shared-light test, true masses, companion light, TESS periods"
    - path: findings/code/shared-light-test-hidden-white-dwarfs-100-parsecs/orbits_100pc.csv
      label: "The 685 velocity orbits"
    - path: findings/code/shared-light-test-hidden-white-dwarfs-100-parsecs/position_orbits.csv
      label: "The 17 position orbits"
    - path: findings/code/shared-light-test-hidden-white-dwarfs-100-parsecs/light_curves.csv
      label: "TESS brightness of the four newly confirmed stars in one-hour steps"
  data_inputs: "Gaia DR4 nss_two_body_orbit; Gaia Catalogue of Nearby Stars with 2MASS brightness; TESS light curves (TESS-SPOC and QLP); GALEX GR6/7; main-sequence table of Pecaut & Mamajek"
credit:
  observed_by: "ESA Gaia, NASA TESS, NASA GALEX, 2MASS"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance; orbits by the Gaia collaboration"
  found_by: "SputnikKaputtnik; the four newly confirmed stars were first listed as dark companions in the GAMS catalogue"
data:
  survey: "Gaia, TESS, GALEX, 2MASS"
  release: "Gaia DR4; TESS-SPOC and QLP light curves; GALEX GR6/7"
  usage_rules: "Public data; credit ESA/Gaia/DPAC, NASA/TESS and NASA/GALEX via MAST, 2MASS."
known_check:
  date: "2026-12-29"
  sources: ["Skydex", "arXiv", "VizieR"]
  result: "All four newly confirmed stars are in the looser GAMS sample (arXiv:2612.15890), with dark masses of 0.53 to 0.65 solar masses from positions alone. Nayak (arXiv:2509.06910) lists J1210-4250 and J1040-2225 among stars checked in the ultraviolet. On Skydex the four appear only in a data table of the entry on distant third stars. The other 13 are in our earlier entries. We found no earlier use of their velocities, but SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary

Some small stars are swung around by a partner that nobody can see. Gaia measured this swing in two ways: how fast the star moves, and how far it wobbles on the sky. For 17 stars both ways agree, so we can weigh the hidden partner. Each has more than half the Sun's mass but gives no measurable light. They are most likely white dwarfs, the burnt-out cores of stars like the Sun.

## Introduction

Cool white dwarfs vanish in the glare of a brighter neighbour. We [recently found three](https://skydex.org/three-hidden-white-dwarfs-red-dwarf-orbits) within 40 parsecs from their velocities. Here we extend the search to 100 parsecs with a sharper test.

## Methods

**Shared-light test.** Suppose the companion is a normal star. Then both stars share the measured light, and the visible one must give at least half of it. The heaviest partner allowed is an equal twin. If the orbit needs a heavier one, two normal stars are impossible. We lowered each velocity by two errors and allowed the twin 10 % more mass.

**Sample.** We used 685 Gaia DR4 velocity orbits with a mass function above 0.05 solar masses, between 38 and 100 parsecs. We kept clear detections and periods below 25 days. The [tightest triple star known](https://arxiv.org/abs/2410.01711) has an outer orbit of 24.5 days, so a pair of small stars is unlikely to hide in these orbits.

**True masses.** Velocities give only a smallest mass. The position orbit adds the tilt, and so the true mass. If the companion shone, the wobble on the sky would look smaller than the velocities predict. Comparing the two measures its light.

## Results

**Twenty-one orbits pass, and 17 also have a position orbit.** The two periods never differ by more than 0.01 %.

**The companions are dark.** On average they give 0.0 ± 0.5 % of the light. Two red dwarfs of the same total mass would give at least 23 %. The true masses run from 0.53 to 0.83 solar masses, with a median of 0.57. That is typical for white dwarfs and too light for neutron stars.

**Four were not in our earlier entries:**

| Star | Distance (pc) | Period (days) | Visible star (solar masses) | Companion, true mass | Companion light (%) |
|---|---|---|---|---|---|
| J2033-4612 | 45.4 | 1.162 | 0.35 | 0.54 (0.49 to 0.63) | -6 ± 8 |
| J1210-4250 | 60.1 | 1.867 | 0.47 | 0.53 (0.51 to 0.55) | -3 ± 4 |
| J1040-2225 | 60.6 | 5.341 | 0.34 | 0.53 (0.49 to 0.59) | 0 ± 5 |
| J0844-3303 | 41.1 | 6.850 | 0.47 | 0.55 (0.54 to 0.56) | -1 ± 1 |

**TESS.** J2033-4612 and J1210-4250 turn in step with their orbits. The two wider pairs do not: J1040-2225 turns in about 6.7 days and J0844-3303 in about 8.2 days, both slower than the orbit.

**Ultraviolet.** The GALEX brightness limits the white dwarfs to about 6,200 K (J2033-4612), 8,400 K (J1210-4250) and 5,900 K (J1040-2225). J0844-3303 has no GALEX measurement.

## Discussion

**What is new.** The four stars were already candidates from Gaia's positions. Their velocities are a second, separate measurement, and it agrees. The shared-light test needs velocities only, so it also works where no position orbit exists.

**Limits.** Nobody has seen these white dwarfs directly. Four of the 21 have no position orbit, so only their smallest mass is known. The visible stars' masses come from their brightness and carry a few percent error. For two of the 17, the velocity orbit was fitted together with the positions, so there the agreement is not independent. The test misses tilted orbits and light companions, so this is not a complete count.

**Next step.** Ultraviolet spectra could show the white dwarfs directly. J1210-4250 is the best target, because it is the brightest of the four in the ultraviolet.
