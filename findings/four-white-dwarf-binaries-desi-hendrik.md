---
id: four-white-dwarf-binaries-desi-hendrik
name: 'Four close pairs with a white dwarf in DESI spectra: two massive ones and two that heat their companion'
short_description: Two stars circle a heavy white dwarf within a day, and two hot white dwarfs make their companions glow
claim: Repeated DESI spectra reveal four close pairs. J0833+0017 (18.64 hours, companion at least 0.96 solar masses) and J2230+3013 (9.79 hours, at least 0.79) circle something faint, most likely a massive white dwarf. WD J0825+7411 (2.3687 hours) and WD J0700+6054 show narrow calcium and hydrogen lines from the heated side of a cool companion. In WD J0825+7411 the lines are strong near maximum light and weak when the heated side faces away.
claim_type: new discovery
status: candidate
kind: white-dwarf-candidate
uat:
- White dwarf stars
- Close binary stars
- Radial velocity
- Emission line stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions-j0833.webp
  cutouts:
  - src: findings/assets/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions-j0833.webp
    label: J0833+0017 at the centre, optical colour image, north up
  - src: findings/assets/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions-j2230.webp
    label: J2230+3013 at the centre, optical colour image, north up
  cutout_label: J0833+0017 at the centre, optical colour image, north up
  crosshair: false
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 128.41944
  dec_deg: 0.2926
  epoch_mjd: null
identifiers:
- Gaia DR3 3076790673933684608
- Gaia DR3 1900525884638089984
- Gaia DR3 1123527439924409600
- Gaia DR3 1003061024679407872
summary_rows:
- label: J0833+0017
  value: 18.64 hours, 150.1 ± 1.0 km/s
  dim: G 16.46, about 1300 pc, 9 exposures
- label: its companion
  value: at least 0.96 solar masses
  dim: for a visible star of 0.85 solar masses
- label: J2230+3013
  value: 9.79 hours, 183.6 ± 1.0 km/s
  dim: G 17.13, 515 pc, 14 exposures
- label: its companion
  value: at least 0.79 solar masses
  dim: for a visible star of 0.58 solar masses
- label: ultraviolet
  value: FUV 19.8 and 18.4
  dim: GALEX, far too bright for the visible stars
- label: WD J0825+7411
  value: period 2.3687 hours
  dim: G 18.23, 395 pc
- label: half range
  value: 18 mmag in r, 7 mmag in g
  dim: ZTF
- label: strong lines
  value: phase 0.88, heated side towards us
  dim: DESI 2021-10-28
- label: weak lines
  value: phase 0.67, heated side turned away
  dim: DESI 2021-10-23
- label: WD J0700+6054
  value: lines move by about 160 km/s in 40 minutes
  dim: G 18.94, 419 pc; period between 2 and 11 hours
viewer_data:
  export_pill: Two orbits from DESI exposures
  plot:
    mode: phase
    x_label: Orbital phase (two cycles shown)
    y_label: Velocity (km/s)
    x_min: 0
    x_max: 2
    series:
    - label: J0833+0017, 18.64 h
      color: '#c8432b'
      style: points
      points:
      - - 0.201
        - 145.6
        - 2.1
      - - 0.209
        - 143.6
        - 2.0
      - - 0.447
        - 49.2
        - 2.0
      - - 0.596
        - -86.7
        - 2.0
      - - 0.64
        - -114.9
        - 2.1
      - - 0.831
        - -129.2
        - 2.0
      - - 0.844
        - -124.5
        - 2.0
      - - 0.94
        - -55.5
        - 2.1
      - - 0.947
        - -51.4
        - 2.1
      - - 1.201
        - 145.6
        - 2.1
      - - 1.209
        - 143.6
        - 2.0
      - - 1.447
        - 49.2
        - 2.0
      - - 1.596
        - -86.7
        - 2.0
      - - 1.64
        - -114.9
        - 2.1
      - - 1.831
        - -129.2
        - 2.0
      - - 1.844
        - -124.5
        - 2.0
      - - 1.94
        - -55.5
        - 2.1
      - - 1.947
        - -51.4
        - 2.1
    - label: J2230+3013, 9.79 h
      color: '#7a5fc0'
      style: points
      points:
      - - 0.002
        - 9.1
        - 4.0
      - - 0.041
        - 46.9
        - 2.2
      - - 0.055
        - 55.9
        - 4.0
      - - 0.108
        - 117.3
        - 4.1
      - - 0.213
        - 177.3
        - 2.2
      - - 0.367
        - 134.2
        - 2.2
      - - 0.461
        - 47.1
        - 2.3
      - - 0.519
        - -19.2
        - 2.2
      - - 0.702
        - -180.3
        - 2.4
      - - 0.744
        - -185.5
        - 2.2
      - - 0.798
        - -171.1
        - 2.3
      - - 0.941
        - -70.5
        - 2.2
      - - 0.952
        - -53.3
        - 2.2
      - - 0.994
        - -3.9
        - 2.3
      - - 1.002
        - 9.1
        - 4.0
      - - 1.041
        - 46.9
        - 2.2
      - - 1.055
        - 55.9
        - 4.0
      - - 1.108
        - 117.3
        - 4.1
      - - 1.213
        - 177.3
        - 2.2
      - - 1.367
        - 134.2
        - 2.2
      - - 1.461
        - 47.1
        - 2.3
      - - 1.519
        - -19.2
        - 2.2
      - - 1.702
        - -180.3
        - 2.4
      - - 1.744
        - -185.5
        - 2.2
      - - 1.798
        - -171.1
        - 2.3
      - - 1.941
        - -70.5
        - 2.2
      - - 1.952
        - -53.3
        - 2.2
      - - 1.994
        - -3.9
        - 2.3
reproduce:
  command: python3 findings/code/four-white-dwarf-binaries-desi-hendrik/analyze.py
  files:
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/README.md
    label: What each folder contains
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions/analyze.py
    label: 'massive-wd-companions: Orbit fit and minimum companion mass (needs numpy)'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions/velocities.csv
    label: 'massive-wd-companions: Velocities of the single exposures'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions/catalog.csv
    label: 'massive-wd-companions: Machine-readable list of both stars'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions/pipeline/desi_exposures.py
    label: 'massive-wd-companions: Reads single exposures from the public DESI files'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/massive-wd-companions/pipeline/velocities.py
    label: 'massive-wd-companions: Measures the velocities'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/irradiated-wd/analyze.py
    label: 'irradiated-wd: Period, phases and line strengths (needs numpy)'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/irradiated-wd/spectra.csv
    label: 'irradiated-wd: DESI spectra around the Ca II triplet'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/irradiated-wd/ztf_J0825.csv
    label: 'irradiated-wd: ZTF points of WD J0825+7411'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/irradiated-wd/catalog.csv
    label: 'irradiated-wd: Machine-readable list of both stars'
  - path: findings/code/four-white-dwarf-binaries-desi-hendrik/irradiated-wd/pipeline/desi_lines.py
    label: 'irradiated-wd: Measures the lines in the public DESI files'
  repo: null
  data_inputs: DESI DR1 single-exposure spectra, TESS sector 88, ZTF, GALEX. DESI DR1 co-added spectra, ZTF light curves (IRSA).
credit:
  observed_by: DESI, TESS, ZTF, GALEX and Gaia teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: DESI; TESS; ZTF; GALEX; Gaia, DESI; ZTF; Gaia
  release: DESI DR1; TESS sector 88; ZTF public light curves; Gaia DR3; DESI DR1; ZTF public light curves; Gaia DR3
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - Gaia DR4 binary lists
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex by Gaia number
  - Rebassa-Mansergas 2013
  - Chen 2020
  - Skydex main and pull requests
  - DESI white dwarf papers
  - web search
  result: 'Two stars orbiting a massive white dwarf within a day: No orbit found for either star. J0833+0017 is listed as variable (RS) without a period. J2230+3013 is a known candidate for a white dwarf plus red dwarf pair and a known variable with this period. New are both orbits and the companion masses. SIMBAD could not be reached. Two white dwarfs that heat a close companion: No entry found for either star. SIMBAD could not be reached.'
reported_to: not yet
batch_count: 4
---

## Plain-language summary
Many stars circle a white dwarf, the burnt-out core of an earlier star. Often it is too faint to notice. In two pairs we see only the normal star, and its speed tells that the partner must be heavy. Heavy pairs like this are discussed as origins of supernovae. In the other two the white dwarf is so hot that the near side of its companion glows.

## Evidence

### Two stars orbiting a massive white dwarf within a day
Two dwarf stars in DESI DR1 move around a companion that is dark or faint in visible light. J0833+0017 has a period of 18.64 hours and a velocity half range of 150 km/s, so its companion has at least 0.96 solar masses. J2230+3013 has 9.79 hours and 184 km/s, companion at least 0.79 solar masses. Strong ultraviolet light, no second set of lines and light curves with the same periods point to massive white dwarfs.

- **Measured twice.** Two separate analyses of the DESI exposures give the same orbits. All camera arms agree.
- **Same rhythm in the light.** TESS shows 0.7753 ± 0.0003 days for J0833+0017. ZTF, Gaia and TESS show the orbital period of J2230+3013.
- **Hot companion.** Both are far too bright in the ultraviolet for the visible star alone.
- **No second star.** J0833+0017 shows no second set of lines. A normal star of one solar mass would outshine it.

### Two white dwarfs that heat a close companion
Two white dwarfs show narrow Ca II triplet and H-alpha emission from the heated side of a close, cool companion. WD J0825+7411 varies with 2.3687 hours in ZTF, almost three times stronger in r than in g. Its Ca II lines are strong in a DESI spectrum near maximum light and weak in one taken five days earlier with the heated side turned away. In WD J0700+6054 the lines move by about 160 km/s within 40 minutes.

- **Same star, two spectra.** DESI observed WD J0825+7411 twice, five days apart. The ZTF period puts the strong lines at phase 0.88 and the weak ones at 0.67, where 0 is maximum light.
- **Colour of the variation.** The light changes almost three times more in r than in g, as expected for a cool heated surface.
- **Motion.** In WD J0700+6054 calcium and H-alpha move together by about 160 km/s across four exposures in 40 minutes.

![WD J0825+7411 at the centre, optical colour image, north up](findings/assets/four-white-dwarf-binaries-desi-hendrik/irradiated-wd-j0825.webp)

![WD J0700+6054 at the centre, optical colour image, north up](findings/assets/four-white-dwarf-binaries-desi-hendrik/irradiated-wd-j0700.webp)

## Limits

### Two stars orbiting a massive white dwarf within a day
- The nights are few: 6 for J0833+0017 (one of them from SDSS-V, not in the table) and 7 for J2230+3013.
- The inclinations are unknown, so the masses are lower limits.
- The ultraviolet light alone would favour a somewhat lower white dwarf mass in both.

### Two white dwarfs that heat a close companion
- The period of WD J0825+7411 is the strongest peak. The daily aliases at 2.63 and 2.16 hours are weaker, not excluded.
- The bright-time spectrum of WD J0825+7411 has a detector artefact near 8556 Angstrom that spoils the 8542 line. The plot leaves it out.
- WD J0700+6054 has no measured period, only a range of about 2 to 11 hours.

## Confidence

### Two stars orbiting a massive white dwarf within a day
Judgment calls, not computed probabilities.
- **The orbits are real:** very high.
- **The companions are white dwarfs:** high.
- **The one in J0833+0017 is heavier than 0.9 solar masses:** high.

### Two white dwarfs that heat a close companion
Judgment calls, not computed probabilities.
- **The emission is real and comes from a heated companion:** very high.
- **The 2.3687 hour period:** high.

## What would help

### Two stars orbiting a massive white dwarf within a day
- **An ultraviolet spectrum** would show the white dwarf in J0833+0017 directly.
- **A precise light curve** could give the inclination.

### Two white dwarfs that heat a close companion
- **A few hours of spectra** would give velocities and masses.
- **Infrared spectra** would tell a red dwarf from a brown dwarf.

## Reproduce
- `python3 findings/code/four-white-dwarf-binaries-desi-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
