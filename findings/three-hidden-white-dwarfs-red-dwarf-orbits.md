---
id: three-hidden-white-dwarfs-red-dwarf-orbits
name: "Three hidden white dwarfs beside red dwarfs within 40 parsecs, in orbits of 8 to 28 hours"
short_description: "Gaia DR4 velocities reveal three unseen companions that cannot be normal stars; TESS, ZTF and positions agree"
claim: "Gaia DR4 velocities show three red dwarfs within 40 parsecs being swung around by unseen companions of at least 0.58, 0.65 and 0.37 solar masses. A normal star of that mass would give 14, 9 and 2 times the light of the whole system. The companions must therefore be dead stars, most likely white dwarfs. The brightness of the three red dwarfs repeats with the same periods of 1.175, 0.313 and 0.930 days in TESS and ZTF data. For J0037-1343, at 24.7 parsecs, Gaia's positions show the same orbit independently. None of the three is in the census of white dwarfs within 40 parsecs. Two were already listed as probable candidates because of their ultraviolet light."
claim_type: measurement
kind: white dwarf binaries
uat:
  - White dwarf stars
  - Compact binary stars
  - M dwarf stars
  - Spectroscopic binary stars
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-29"
viewer: data-plot
summary_rows:
  - label: Nearest of the three
    value: "J0037-1343"
    dim: "24.7 parsecs or 81 light-years away"
  - label: Companion masses
    value: "at least 0.58, 0.65 and 0.37"
    dim: "in units of the Sun's mass"
  - label: Orbital periods
    value: "28.2, 7.5 and 22.3 hours"
    dim: "seen in velocities and in brightness"
  - label: Light of a normal companion
    value: "14, 9 and 2 times"
    dim: "the light of the whole system"
viewer_data:
  plot:
    mode: scatter
    title: "Above 1, a normal companion would outshine the whole system"
    x_label: "Smallest possible companion mass (solar masses)"
    y_label: "Light of a normal star of that mass (whole system = 1)"
    series:
      - label: "New: hidden white dwarfs"
        points: [[0.58, 13.5], [0.65, 8.9], [0.37, 2.3]]
      - label: "Known pairs"
        points: [[0.48, 7.27], [0.37, 1.05], [0.88, 1.9]]
      - label: "Our earlier entry"
        points: [[0.45, 3.81], [0.61, 20.73], [0.53, 2.93]]
      - label: "Unclear: HIP 103287"
        points: [[1.13, 5.31]]
      - label: "Other orbits: a normal star fits"
        points: [[0.23, 0.78], [0.45, 0.03], [0.78, 0.07], [0.62, 0.49], [0.63, 0.02], [0.58, 0.05], [0.39, 0.13], [0.55, 0.05], [0.45, 0.04], [0.48, 0.03], [0.53, 0.04], [0.54, 0.06], [0.51, 0.03], [0.45, 0.04], [0.14, 0.46], [0.32, 0.78], [0.63, 0.01], [0.56, 0.02], [0.55, 0.02], [0.45, 0.04], [0.43, 0.07], [0.57, 0.07], [0.72, 0.02], [0.24, 0.27], [0.43, 0.08], [1.05, 0.25], [0.6, 0.2], [0.52, 0.05], [0.53, 0.05], [0.61, 0.02], [0.72, 0.23], [0.5, 0.29], [0.26, 0.11]]
reproduce:
  command: "python findings/code/three-hidden-white-dwarfs-red-dwarf-orbits/analyze.py"
  files:
    - path: findings/code/three-hidden-white-dwarfs-red-dwarf-orbits/analyze.py
      label: "Search, light test, periods, tide and temperature limits"
    - path: findings/code/three-hidden-white-dwarfs-red-dwarf-orbits/orbits_40pc.csv
      label: "The 44 velocity orbits within 40 parsecs"
    - path: findings/code/three-hidden-white-dwarfs-red-dwarf-orbits/three_stars.csv
      label: "Orbits and brightness of the three stars"
    - path: findings/code/three-hidden-white-dwarfs-red-dwarf-orbits/light_curves.csv
      label: "TESS brightness in one-hour steps and ZTF measurements"
  data_inputs: "Gaia DR4 gaia_source and nss_two_body_orbit; TESS sectors 3, 14, 20, 26, 30, 40, 47 and 53 (SPOC); ZTF via the SNAD viewer; GALEX GR6/7; 2MASS; main-sequence table of Pecaut & Mamajek"
credit:
  observed_by: "ESA Gaia, NASA TESS, ZTF, NASA GALEX, 2MASS"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance; orbits by the Gaia collaboration"
  found_by: "SputnikKaputtnik; J0037-1343 and J2150-1228 were first listed as dark companions by @wilsoncwfung"
data:
  survey: "Gaia, TESS, ZTF, GALEX, 2MASS"
  release: "Gaia DR4; TESS SPOC light curves; ZTF; GALEX GR6/7"
  usage_rules: "Public data; credit ESA/Gaia/DPAC, NASA/TESS and NASA/GALEX via MAST, ZTF/Caltech and SNAD, 2MASS."
known_check:
  date: "2026-12-29"
  sources: ["Skydex", "arXiv", "VizieR"]
  result: "Nayak (arXiv:2509.06910) lists J2150-1228 and J0925+8129 as probable white dwarf pairs and J0037-1343 as bright in the ultraviolet. J0037-1343 and J2150-1228 are in the Skydex list of 85 dark companions. Colman et al. 2024 give the TESS rotation period of J0037-1343. We found no earlier discussion of an orbit for J0925+8129."
reported_to: "not yet"
---

## Plain-language summary

Three small red stars near the Sun are whirled around once a day or faster by something we cannot see. If the partner were a normal star, it would outshine everything else. So it must be a dead star, most likely a white dwarf. That is the burnt-out core of a star like the Sun. The nearest of the three pairs is 81 light-years away.

## Introduction

The [census of white dwarfs within 40 parsecs](https://arxiv.org/abs/2312.02735) is nearly complete. [O'Brien et al. (2026)](https://arxiv.org/abs/2607.11320) name one missing piece: cool white dwarfs hidden in close pairs with brighter stars. Within 20 parsecs, they confirm four pairs with red dwarfs. Gaia DR4 now lists velocity orbits for many nearby stars, so we looked for more.

## Methods

**Search.** We took all 44 Gaia DR4 velocity orbits within 40 parsecs that need a heavy companion (mass function above 0.05 solar masses). The star's brightness gives its own mass. The orbit then gives the smallest possible mass of the companion.

**Light test.** We asked how bright a normal star of that mass would be. If it would outshine the whole system, the companion cannot be a normal star.

**Cross-checks.** We looked for the same periods in TESS and ZTF brightness data. We compared velocities with positions for J0037-1343. Ultraviolet light from GALEX limits the temperature of each white dwarf.

## Results

**Eleven orbits rule out a single normal star.** Three belong to known pairs and three to [our earlier entry](https://skydex.org/hidden-white-dwarfs-within-40-parsecs). One orbit must be false, because it would need 11 solar masses. HIP 103287 has a five-year orbit, where two smaller stars could hide. Three stars are left.

| Star | Distance (pc) | Period (hours) | Red dwarf (solar masses) | Companion, at least (solar masses) | White dwarf cooler than (K) |
|---|---|---|---|---|---|
| J0037-1343 | 24.7 | 28.2 | 0.26 | 0.58 (0.55 to 0.60) | 7,400 |
| J2150-1228 | 38.7 | 7.5 | 0.41 | 0.65 (0.60 to 0.69) | 6,800 |
| J0925+8129 | 38.1 | 22.3 | 0.27 | 0.37 (0.35 to 0.38) | 6,200 |

**J0037-1343.** Gaia measured this orbit twice, by velocity and by position. Both give a period of 1.1753 days, and the star's place on the orbit agrees within 2 degrees (positions alone leave a half-turn open). We see the orbit almost edge-on, so the companion really has about 0.58 solar masses. That is typical for a white dwarf. TESS shows the star turning once in 1.175 ± 0.001 days, in step with the orbit. Compared with its infrared light, it is 14 times brighter in the ultraviolet than the typical star among [371 red dwarfs](https://arxiv.org/abs/1801.06711). A white dwarf of about 7,200 K explains this.

**J2150-1228.** We searched the ZTF data without using Gaia's period and found the same one, 0.3133 days. The light also rises twice per orbit, as expected for a star stretched by a heavy companion. This double wave measures 2.6 ± 0.5 %, and tides should give up to 1.9 %. Its peaks come 4 to 23 degrees late, probably because of star spots.

**J0925+8129.** Six TESS sectors give 0.9298 ± 0.0003 days, the same as the velocities. By light alone, two smaller stars could replace the white dwarf here. All three stars would then have to share a 22-hour orbit. The [tightest triple star known](https://arxiv.org/abs/2410.01711) needs 24.5 days.

## Discussion

**What is new.** Two of the three were [already suspected](https://arxiv.org/abs/2509.06910) because of their ultraviolet light, but active red dwarfs can look the same. The orbits now rule out a normal companion.

**Limits.** Nobody has seen the white dwarfs directly yet. An ultraviolet spectrum from Hubble could do that. For J2150-1228 and J0925+8129, a neutron star remains possible if the orbit is tilted by less than 41 or 30 degrees. Gaia also lists a weak second orbit of 1.30 days for J0925+8129, which TESS does not support. Our test finds only two of the four known pairs within 20 parsecs, so more are probably hidden.

**Next step.** If the orbit of J2150-1228 is tilted by more than 78 degrees, the red dwarf hides the white dwarf for up to half an hour in every orbit. ZTF has too few points to tell. One long night with a small telescope and a blue filter could show it.
