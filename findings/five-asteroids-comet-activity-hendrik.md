---
id: five-asteroids-comet-activity-hendrik
name: 'Five asteroids that behave like comets: 2022 AB8, 2017 EM4, 2010 CA54, 2020 SO28 and 2013 BU1'
short_description: Tails or one-sided glow in archival CFHT and ZTF images, four of them also brightened near the Sun
claim: Five objects listed as asteroids show light on one side of the core in public archival images, in the direction expected for dust. 2022 AB8 and 2017 EM4 have tails in CFHT images of 2022 and 2017. 2010 CA54, 2020 SO28 and 2013 BU1 show a one-sided excess in stacked ZTF images, 2013 BU1 at 10.6 sigma. Corrected for distance and phase angle, all but 2017 EM4 also brightened around perihelion, 2013 BU1 by about 3 mag in 2013 and 2.5 mag in 2026. All five are very probably comets.
claim_type: new discovery
status: candidate
kind: cometary-activity-candidate
uat:
- Comets
- Asteroids
- Comet tails
moving: true
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2022ab8_object.webp
  cutouts:
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2022ab8_object.webp
    label: 2022 AB8, 2 CFHT images, 28 Feb 2022, stacked, 29 arcsec wide (N up, E left)
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2022ab8_stars.webp
    label: Stars from the same images as 2022 AB8, same scale
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2017em4_object.webp
    label: 2017 EM4, 12 CFHT images, Mar-May 2017, stacked, 29 arcsec wide (N up, E left)
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2017em4_stars.webp
    label: Stars from the same images as 2017 EM4, same scale
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2010ca54_object.webp
    label: 2010 CA54, 13 ZTF images, Apr-May 2025, stacked, 29 arcsec wide (N up, E left)
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2010ca54_stars.webp
    label: Stars from the same images as 2010 CA54, same scale
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2020so28_object.webp
    label: 2020 SO28, 22 ZTF images, Jan-Mar 2021, stacked, 29 arcsec wide (N up, E left)
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comets-four-2020so28_stars.webp
    label: Stars from the same images as 2020 SO28, same scale
  - src: findings/assets/five-asteroids-comet-activity-hendrik/comet-2013bu1-stack_object.webp
    label: 2013 BU1, 54 ZTF images stacked, 29 arcsec wide (N up, E left)
  cutout_label: 2022 AB8, 2 CFHT images, 28 Feb 2022, stacked, 29 arcsec wide (N up, E left)
  crosshair: false
  fov_arcsec: 29
  survey: auto
coords:
  ra_deg: 72.155786
  dec_deg: -15.120345
  epoch_mjd: 59638.24
identifiers:
- 2022 AB8
- 2017 EM4
- 2010 CA54
- 2020 SO28
- 2024 XC46
- 2013 BU1
summary_rows:
- label: 2022 AB8
  value: tail at position angle 71 ± 8 deg
  dim: 2 CFHT images; dust 15 to 30 days old expected at 66 to 73 deg
- label: 2017 EM4
  value: tail at 45 ± 12 deg, 5.0 sigma
  dim: 12 CFHT images; dust 60 to 150 days old expected at 40 to 86 deg
- label: 2010 CA54
  value: light at 86 ± 14 deg, 4.4 sigma
  dim: 13 ZTF images; dust 30 to 60 days old expected at 83 to 99 deg
- label: 2020 SO28
  value: light at 68 ± 9 deg, 3.9 sigma
  dim: 22 ZTF images; dust 15 to 30 days old expected at 57 to 66 deg
- label: brightening 2010 CA54
  value: H 17.2 to 15.8
  dim: station G96, 93 days before to 13 days after perihelion
- label: brightening 2020 SO28
  value: H 17.6 to 15.8
  dim: station G96, 82 days before to 21 days after perihelion
- label: orbits
  value: Tisserand parameter 0.47, 0.38, 2.82, 2.67
  dim: with respect to Jupiter, same order as the name
- label: not done
  value: no spectrum, no new images
  dim: not reported to the MPC
- label: light beside the core
  value: 0.43 ± 0.07 of the core flux
  dim: 3 to 9 arcsec, 54 ZTF images, Mar-May 2026
- label: direction of the tail
  value: position angle 126 ± 8 deg
  dim: 'expected for dust weeks to 100 days old: 110 to 160 deg'
- label: brightening 2013
  value: H 18.2 to 14.8
  dim: Catalina G96, V band, same telescope
- label: brightening 2026
  value: H 17.9 to 15.3
  dim: F51 and G96; G96 alone 17.1 to 15.3
viewer_data:
  export_pill: Brightness around perihelion
  plot:
    mode: scatter
    x_label: Days from perihelion
    y_label: Absolute magnitude H
    invert_y: true
    highlight_x: 0
    series:
    - label: 2022 AB8
      color: '#b8862b'
      style: points
      points:
      - - -175
        - 17.09
      - - -135
        - 16.98
      - - -135
        - 17.0
      - - -135
        - 17.08
      - - -135
        - 17.3
      - - -134
        - 16.95
      - - -134
        - 17.57
      - - -133
        - 17.17
      - - -133
        - 17.26
      - - -132
        - 16.25
      - - -132
        - 16.3
      - - -132
        - 16.4
      - - -132
        - 16.79
      - - -132
        - 17.24
      - - -130
        - 17.13
      - - -128
        - 16.3
      - - -125
        - 16.71
      - - -124
        - 16.64
      - - -122
        - 16.97
      - - -122
        - 17.08
      - - -120
        - 16.49
      - - -119
        - 18.17
      - - -109
        - 16.8
      - - -44
        - 15.91
      - - -43
        - 15.96
      - - -41
        - 14.97
      - - -31
        - 14.8
      - - 3
        - 14.73
      - - 9
        - 14.6
      - - 36
        - 14.21
    - label: 2017 EM4
      color: '#c2513f'
      style: points
      points:
      - - 34
        - 15.57
      - - 34
        - 15.72
      - - 34
        - 15.87
      - - 35
        - 16.17
      - - 36
        - 15.72
      - - 36
        - 15.82
      - - 38
        - 15.97
      - - 48
        - 15.68
      - - 56
        - 16.68
      - - 60
        - 15.85
      - - 78
        - 17.07
      - - 143
        - 17.4
    - label: 2010 CA54
      color: '#4f7f5f'
      style: points
      points:
      - - -153
        - 17.06
      - - -124
        - 17.36
      - - -121
        - 17.37
      - - -121
        - 17.42
      - - -119
        - 17.37
      - - -119
        - 17.39
      - - -107
        - 17.3
      - - -98
        - 16.91
      - - -93
        - 17.2
      - - -92
        - 17.14
      - - -80
        - 17.14
      - - -80
        - 17.22
      - - -79
        - 17.11
      - - -79
        - 17.14
      - - -79
        - 17.33
      - - -78
        - 17.07
      - - -78
        - 17.12
      - - -76
        - 17.13
      - - -76
        - 17.29
      - - -75
        - 17.06
      - - -75
        - 17.16
      - - -74
        - 17.11
      - - -74
        - 17.17
      - - -72
        - 17.08
      - - -72
        - 17.08
      - - -71
        - 17.02
      - - -69
        - 17.03
      - - -69
        - 17.1
      - - -67
        - 17.06
      - - -66
        - 16.8
      - - -65
        - 17.13
      - - -64
        - 17.09
      - - -64
        - 17.13
      - - -63
        - 17.12
      - - -62
        - 17.05
      - - -62
        - 17.11
      - - -47
        - 16.74
      - - -44
        - 16.91
      - - -41
        - 16.85
      - - -36
        - 16.88
      - - -13
        - 16.12
      - - 13
        - 15.38
      - - 13
        - 15.81
      - - 17
        - 15.98
      - - 21
        - 15.19
    - label: 2020 SO28
      color: '#7a5a9a'
      style: points
      points:
      - - -119
        - 17.91
      - - -99
        - 17.74
      - - -97
        - 17.91
      - - -93
        - 17.58
      - - -87
        - 17.55
      - - -86
        - 17.59
      - - -85
        - 17.73
      - - -84
        - 17.42
      - - -84
        - 17.73
      - - -82
        - 17.57
      - - -70
        - 17.57
      - - -69
        - 17.31
      - - -69
        - 17.41
      - - -68
        - 17.45
      - - -67
        - 17.47
      - - -66
        - 17.57
      - - -66
        - 17.61
      - - -63
        - 17.54
      - - -62
        - 17.55
      - - -60
        - 17.28
      - - -56
        - 17.49
      - - -55
        - 17.54
      - - -47
        - 17.38
      - - -45
        - 17.34
      - - -45
        - 17.36
      - - -44
        - 17.33
      - - -43
        - 17.24
      - - -43
        - 17.26
      - - -43
        - 17.29
      - - -43
        - 17.34
      - - -43
        - 17.41
      - - -41
        - 17.43
      - - -40
        - 17.33
      - - -38
        - 17.36
      - - -38
        - 17.45
      - - -37
        - 17.25
      - - -37
        - 17.41
      - - -37
        - 17.42
      - - -34
        - 17.05
      - - -32
        - 17.15
      - - -29
        - 17.27
      - - -14
        - 17.03
      - - -14
        - 17.25
      - - -12
        - 16.92
      - - -12
        - 17.09
      - - -12
        - 17.35
      - - -11
        - 16.44
      - - -9
        - 17.19
      - - -6
        - 17.07
      - - -3
        - 17.36
      - - 19
        - 16.42
      - - 21
        - 15.82
      - - 23
        - 15.77
      - - 28
        - 16.01
      - - 37
        - 16.0
    - label: 2013 BU1, 2013 passage
      color: '#8a8a3a'
      style: points
      points:
      - - -121
        - 18.02
      - - -97
        - 18.19
      - - -95
        - 17.98
      - - -81
        - 18.22
      - - -67
        - 17.73
      - - -13
        - 15.77
      - - 27
        - 14.81
      - - 47
        - 14.92
    - label: 2013 BU1, 2026 passage
      color: '#a0603a'
      style: points
      points:
      - - -90
        - 17.33
      - - -90
        - 17.87
      - - -90
        - 17.94
      - - -86
        - 17.74
      - - -85
        - 17.47
      - - -85
        - 17.67
      - - -84
        - 17.9
      - - -83
        - 17.63
      - - -82
        - 17.8
      - - -81
        - 17.85
      - - -80
        - 17.82
      - - -75
        - 17.63
      - - -75
        - 17.68
      - - -74
        - 17.9
      - - -62
        - 17.08
      - - -60
        - 17.69
      - - -56
        - 17.06
      - - -53
        - 16.98
      - - -49
        - 16.92
      - - -49
        - 17.29
      - - -48
        - 16.13
      - - -46
        - 16.56
      - - -43
        - 16.85
      - - -31
        - 16.92
      - - -31
        - 16.97
      - - -31
        - 17.05
      - - -30
        - 16.42
      - - -30
        - 16.95
      - - -27
        - 16.21
      - - -26
        - 16.08
      - - -26
        - 16.8
      - - -26
        - 16.82
      - - 6
        - 15.55
      - - 32
        - 15.27
      - - 56
        - 16.0
reproduce:
  command: python3 findings/code/five-asteroids-comet-activity-hendrik/analyze.py
  files:
  - path: findings/code/five-asteroids-comet-activity-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/five-asteroids-comet-activity-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/five-asteroids-comet-activity-hendrik/README.md
    label: What each folder contains
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/analyze.py
    label: 'comets-four: Brightness change and tail measurement'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/mpc_brightness.py
    label: 'comets-four: Reduces the MPC measurements'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/mpc_brightness.csv
    label: 'comets-four: Output of mpc_brightness.py'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/tail_test.py
    label: 'comets-four: Stacks the images and measures the light beside the core'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/images.csv
    label: 'comets-four: List of the images'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/tail_result.csv
    label: 'comets-four: Output of tail_test.py'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/dust_directions.py
    label: 'comets-four: Expected directions of dust'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comets-four/pipeline/dust_directions.txt
    label: 'comets-four: Output of dust_directions.py'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/analyze.py
    label: 'comet-2013bu1: Brightness change and tail measurement'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/mpc_brightness.py
    label: 'comet-2013bu1: Reduces the MPC measurements'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/mpc_brightness.csv
    label: 'comet-2013bu1: Output of mpc_brightness.py'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/tail_stack.py
    label: 'comet-2013bu1: Stacks the ZTF images and measures the tail'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/ztf_images.csv
    label: 'comet-2013bu1: List of the ZTF images'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/tail_result.csv
    label: 'comet-2013bu1: Output of tail_stack.py'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/dust_directions.py
    label: 'comet-2013bu1: Expected directions of dust'
  - path: findings/code/five-asteroids-comet-activity-hendrik/comet-2013bu1/pipeline/dust_directions.txt
    label: 'comet-2013bu1: Output of dust_directions.py'
  repo: null
  data_inputs: MPC observation API, JPL Horizons, CFHT MegaCam images (CADC), ZTF single-exposure science images (IRSA). MPC observation API, JPL Horizons, ZTF single-exposure science images (IRSA).
credit:
  observed_by: CFHT, ZTF, Catalina, Pan-STARRS and the other observers in the MPC files
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude (activity); objects discovered earlier by others
data:
  survey: CFHT MegaCam; ZTF; MPC, ZTF; MPC
  release: public archive images 2017 to 2025; MPC observations as of 26 December 2026; ZTF public images March to May 2026; MPC observations as of 25 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests (designations)
  - Minor Planet Center observation files
  - JPL Small-Body Database
  - BAA Comet Section lists of possible comets
  - arXiv and web search
  - Skydex main and pull requests (designation)
  - Minor Planet Center observation file and object type
  result: 'Four asteroids that behave like comets: MPC and JPL list all four without comet status. No report of activity was found. 2022 AB8 and 2017 EM4 were targeted with CFHT, so the observers may know about the tails. 2013 BU1: MPC and JPL list the object without comet status. No report of activity was found.'
reported_to: not yet
batch_count: 5
---

## Plain-language summary
These five objects are listed as asteroids. In old images they have a faint tail or a faint glow on one side. Four of them also became much brighter near the Sun than distance and viewing angle explain. Comets do this when their ice evaporates and carries dust away.

## Evidence

### Four asteroids that behave like comets
Four objects listed as asteroids show light on one side of the core in public archival images, in the direction expected for dust. 2022 AB8 (period about 700 years) and 2017 EM4 (188 years, inclination 84 degrees) have tails in CFHT images from February 2022 and from March to May 2017. 2010 CA54 and 2020 SO28 show a faint one-sided excess in stacked ZTF images, and corrected for distance and phase angle they brightened by 1.4 to 1.8 mag around perihelion in 2025 and 2021. 2022 AB8 brightened as well. All four are very probably comets.

- **Light on one side only.** Each object was compared with stars in the same images. The strongest of eight directions is:

| Object | Images used | Position angle | Strongest sector | Opposite sector |
|---|---|---|---|---|
| 2022 AB8 | 2 (CFHT) | 71 ± 8° | 3.4 sigma | -0.4 sigma |
| 2017 EM4 | 12 (CFHT) | 45 ± 12° | 5.0 sigma | -1.6 sigma |
| 2010 CA54 | 13 (ZTF) | 86 ± 14° | 4.4 sigma | 0.3 sigma |
| 2020 SO28 | 22 (ZTF) | 68 ± 9° | 3.9 sigma | 0.4 sigma |

- **A second analysis agrees.** Separate programs gave 15.5 sigma for 2022 AB8 (four images from two nights, errors from empty sky), 6.4 sigma for 2017 EM4, 3.6 sigma for 2010 CA54 and 3.6 sigma for 2020 SO28, in similar directions.
- **The direction fits dust.** Computed for dust released at rest:

| Object | Away from the Sun | Expected direction | Age of the dust |
|---|---|---|---|
| 2022 AB8 | 82° | 66 to 73° | 15 to 30 days |
| 2017 EM4 | 142° (March), 110° (May) | 40 to 86° | 60 to 150 days |
| 2010 CA54 | 108° | 83 to 99° | 30 to 60 days |
| 2020 SO28 | 72° | 57 to 66° | 15 to 30 days |

- **Three brightened near the Sun.** 2010 CA54 went from H = 17.2 to 15.8 and 2020 SO28 from 17.6 to 15.8, each at the same station (G96). 2022 AB8 went from about 17 to 14.2, mostly measured at small telescopes. 2017 EM4 shows no clear brightening.

### 2013 BU1
2013 BU1, listed as an asteroid (a = 5.59 au, e = 0.62, q = 2.14 au, Jupiter Tisserand parameter 2.55), is very probably a comet. A stack of 54 public ZTF images from March to May 2026 shows light on one side of the core only, at position angle 126 ± 8 degrees and 10.6 sigma in the strongest sector. Dust released over the previous weeks to about 100 days should lie at 110 to 160 degrees. After correction for distance and phase angle, the object also brightened by about 3 mag around perihelion in 2013 and by about 2.5 mag in 2026.

- **Light on one side only.** Compared with stars in the same images, there is extra light to the southeast and none to the northwest.
- **It repeats.** The excess appears in March and in April, in g, r and i, and in both halves of the data:

| Sample | Images | Light beside the core | Position angle | Strongest sector |
|---|---|---|---|---|
| all | 54 | 0.43 ± 0.07 | 126 ± 8° | 10.6 sigma |
| March 2026 | 37 | 0.45 ± 0.08 | 117 ± 10° | 8.0 sigma |
| April 2026 | 16 | 0.47 ± 0.11 | 142 ± 6° | 6.7 sigma |
| g | 10 | 0.42 ± 0.16 | 128 ± 28° | 2.5 sigma |
| r | 23 | 0.52 ± 0.09 | 121 ± 10° | 9.0 sigma |
| i | 21 | 0.31 ± 0.11 | 139 ± 8° | 4.9 sigma |

- **The direction fits dust.** Sunlight pushes fresh dust towards 108 to 113°. Dust about 60 to 100 days old lies between 114 and 161° in April (133 to 220° in March).
- **It brightened twice.** Catalina (G96, V band) measured H = 18.2 at 81 days before perihelion in 2013 and 14.8 at 27 days after. In 2026 H went from 17.9 (F51, 90 days before) to 15.3 (G96, 32 days after).

![2013 BU1, 54 ZTF images stacked, 29 arcsec wide (N up, E left)](findings/assets/five-asteroids-comet-activity-hendrik/comet-2013bu1-stack_object.webp)

![Stars from the same images, same scale](findings/assets/five-asteroids-comet-activity-hendrik/comet-2013bu1-stack_stars.webp)

![Difference: light beside the core, same scale](findings/assets/five-asteroids-comet-activity-hendrik/comet-2013bu1-stack_difference.webp)

## Limits

### Four asteroids that behave like comets
- For 2022 AB8, a background source lies in the tail on 25 February 2022. The table uses only the two images of 28 February.
- For 2010 CA54 and 2020 SO28 the light is only visible in the stack, and only one telescope was used.
- H uses a standard phase law and fixed colour shifts. Phase angles reach 33°, so single values may be off by a few tenths.
- Both analyses use the same images.

### 2013 BU1
- H uses a standard phase law and fixed colour shifts. Phase angles reach 28°, so single values may be off by a few tenths. The change is far larger.
- A second, separate analysis of ZTF images gave the same one-sided light. Both use the same telescope.
- The quoted errors come from random stars in the same images and from resampling the images.

## Confidence

### Four asteroids that behave like comets
Judgment calls, not computed probabilities.
- **2022 AB8 and 2017 EM4 have tails:** high.
- **2010 CA54 and 2020 SO28 brightened:** high. **Their dust is real:** medium to high.
- **Not reported before:** medium.

### 2013 BU1
Judgment calls, not computed probabilities.
- **The brightening is real:** high.
- **The tail is real:** high.
- **Not reported before:** medium.

## What would help

### Four asteroids that behave like comets
- **DECam images** of 2010 CA54 from 15 to 19 May 2025 exist and could show the dust directly.
- **2020 SO28** returns to perihelion in December 2027.

### 2013 BU1
- **A deep image** from another telescope would show the tail directly.
- **Archive images of 2013** near perihelion may show it as well.

## Reproduce
- `python3 findings/code/five-asteroids-comet-activity-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
