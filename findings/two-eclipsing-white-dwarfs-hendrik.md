---
id: two-eclipsing-white-dwarfs-hendrik
name: 'Rubin 170028517884952738 and Gaia DR3 3835369167847252992: two white dwarfs eclipsed every 106 and 81 minutes'
short_description: Two very close pairs in a Rubin deep field, the companions may be brown dwarfs
claim: Rubin 170028517884952738 (g = 23.2) disappears for about 90 seconds every 105.77 minutes, with six eclipses in five nights and no flux left at mid-eclipse. A white dwarf with a dark companion of 0.03 to 0.13 solar radii fits. Gaia DR3 3835369167847252992 (g = 20.9) loses up to 95 percent of its light for almost 4 minutes every 81.11 minutes. DESI spectra show a white dwarf and a gas disk, so it is a cataclysmic variable near the minimum period. In both the companion may be a brown dwarf.
claim_type: new candidates
status: candidate
kind: eclipsing-binary-candidate
uat:
- Eclipsing binary stars
- White dwarf stars
- Brown dwarfs
- Cataclysmic variable stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-wd-rubin-field.webp
  cutouts:
  - src: findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-wd-rubin-field.webp
    label: Legacy Survey color image, 27 arcsec wide, north up, east left. The circle marks the star
  - src: findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-wd-rubin-normal.webp
    label: Rubin template image with the star at normal brightness
  - src: findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-wd-rubin-eclipsed.webp
    label: Rubin image taken during an eclipse
  cutout_label: Legacy Survey color image, 27 arcsec wide, north up, east left. The circle marks the star
  crosshair: false
  fov_arcsec: 27
  survey: auto
coords:
  ra_deg: 149.19906
  dec_deg: 3.44946
  epoch_mjd: 61090.22
identifiers:
- LSST diaObject 170028517884952738
- Gaia DR3 3835369167847252992
- LSST diaObject 170028512979189978
- DESI J151.6903+02.2261
- SDSS J100645.70+021334.0
summary_rows:
- label: Orbital period
  value: 105.77 minutes
  dim: blind search
- label: Eclipse
  value: total, about 90 seconds
  dim: 6 eclipses in 5 nights
- label: Brightness
  value: g = 23.2 mag
  dim: blue point source
- label: Companion
  value: unknown
  dim: possibly a brown dwarf
- label: Orbital period
  value: 81.11 minutes
  dim: blind search in Rubin data
- label: Eclipse
  value: almost 4 minutes, up to 95 percent deep
  dim: seen in 30 orbits
- label: Spectrum
  value: white dwarf plus gas disk
  dim: DESI DR1
- label: Companion
  value: unknown
  dim: possibly a brown dwarf
viewer_data:
  export_pill: Eclipse, all orbits folded
  plot:
    mode: scatter
    x_label: Minutes from mid-eclipse
    y_label: Relative flux
    series:
    - label: g
      color: '#3f8f5a'
      style: points
      points:
      - - 7.5
        - 0.956
      - - -7.52
        - 1.024
      - - -6.8
        - 1.028
      - - -6.13
        - 0.974
      - - -4.34
        - 0.991
    - label: r
      color: '#c8432b'
      style: points
      points:
      - - -0.37
        - 0.184
      - - 0.3
        - -0.031
      - - -7.42
        - 1.032
      - - -6.75
        - 1.066
      - - -6.08
        - 0.981
      - - -5.4
        - 0.915
      - - -4.73
        - 0.998
      - - -3.82
        - 1.07
      - - -3.15
        - 0.943
      - - -0.14
        - -0.048
    - label: i
      color: '#8a5fb0'
      style: points
      points:
      - - 7.17
        - 1.081
      - - 7.84
        - 1.043
      - - -4.14
        - 0.915
      - - -2.8
        - 1.249
      - - -2.13
        - 1.153
      - - -1.37
        - 0.785
      - - 0.64
        - 0.15
      - - 1.31
        - 0.86
      - - 2.66
        - 0.964
      - - 4.0
        - 1.006
      - - 4.66
        - 1.209
      - - -0.54
        - 0.031
      - - 0.13
        - 0.068
      - - 0.8
        - 0.464
      - - 2.14
        - 1.214
      - - 3.49
        - 0.971
      - - 4.16
        - 1.271
      - - 4.83
        - 1.004
      - - 5.5
        - 0.907
      - - 6.17
        - 1.033
      - - 6.84
        - 1.035
      - - 7.51
        - 0.931
    - label: z
      color: '#7a7a7a'
      style: points
      points:
      - - -0.18
        - -0.088
      - - 0.49
        - 0.076
      - - 1.17
        - 0.662
      - - 1.91
        - 1.115
      - - 3.27
        - 0.992
      - - 3.94
        - 1.108
      - - 4.64
        - 0.83
      - - 5.31
        - 1.287
      - - 6.04
        - 1.251
      - - 6.71
        - 1.037
      - - 7.58
        - 1.08
      - - -6.9
        - 1.085
      - - -5.56
        - 0.978
      - - -4.89
        - 1.559
      - - -4.22
        - 1.209
      - - -3.55
        - 1.492
      - - -2.88
        - 0.939
      - - -2.21
        - 0.834
      - - -1.54
        - 1.073
      - - -0.87
        - 0.435
      - - -0.19
        - -0.237
      - - 0.47
        - 0.253
      - - 1.24
        - 0.762
      - - 1.91
        - 1.222
      - - 2.58
        - 0.823
      - - 3.26
        - 0.84
      - - 3.93
        - 1.204
      - - 4.6
        - 1.034
      - - 5.27
        - 1.599
      - - 5.94
        - 1.082
      - - 6.62
        - 1.296
      - - 7.29
        - 1.211
      - - 7.96
        - 1.088
      - - -7.63
        - 1.301
      - - -6.28
        - 0.963
      - - -5.61
        - 0.869
reproduce:
  command: python3 findings/code/two-eclipsing-white-dwarfs-hendrik/analyze.py
  files:
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/README.md
    label: What each folder contains
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/eclipsing-wd-rubin/analyze.py
    label: 'eclipsing-wd-rubin: Blind period search and random test (needs numpy)'
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/eclipsing-wd-rubin/photometry.csv
    label: 'eclipsing-wd-rubin: Rubin photometry'
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min/analyze.py
    label: 'eclipsing-cv-81min: Period, depth, ZTF check, H-alpha (needs numpy)'
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min/rubin_photometry.csv
    label: 'eclipsing-cv-81min: Rubin photometry'
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min/ztf_photometry.csv
    label: 'eclipsing-cv-81min: ZTF photometry'
  - path: findings/code/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min/desi_spectrum.csv
    label: 'eclipsing-cv-81min: Mean DESI spectrum'
  repo: null
  data_inputs: Rubin alert and forced photometry from the public ALeRCE API, image cutouts from the public Fink API. Rubin photometry from the public ALeRCE API, images from the public Fink API, ZTF light curve from IRSA, DESI DR1 healpix coadds.
credit:
  observed_by: Vera C. Rubin Observatory
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in public Rubin alert data
data:
  survey: Rubin LSST alerts, DESI, ZTF
  release: public alerts via ALeRCE and Fink, February 2026; public alerts via ALeRCE and Fink, January 2026 onward; DESI DR1; ZTF public light curves
  usage_rules: public alert data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and arXiv
  - web search
  - OpenAlex, by designation and topic
  result: 'Rubin 170028517884952738: Nothing found. TNS and SIMBAD could not be queried directly. Gaia DR3 3835369167847252992: Nothing found on this star. TNS, SIMBAD and the current VSX could not be queried directly.'
reported_to: not yet
batch_count: 2
---

## Plain-language summary
Two small blue stars go almost dark once per orbit, one every 106 minutes, the other every 81. Both are probably white dwarfs, the burnt-out cores of stars like the Sun. What covers them is small and hardly shines, perhaps a brown dwarf. In the second pair the white dwarf pulls gas from its companion. Because of the eclipses, sizes and masses can be measured.

## Evidence

### Rubin 170028517884952738
A faint blue point source (g = 23.2) in public Rubin data of February 2026 disappears for about 90 seconds every 105.77 minutes. Six eclipses in five nights fit one period, and no flux is left at mid-eclipse. Color and duration point to a white dwarf with a dark companion of roughly 0.03 to 0.13 solar radii, possibly a brown dwarf. There is no spectrum.

- **Same period without a hint.** A blind search with all data points, outliers included, finds 105.77 minutes. None of 24 tests with randomly shifted nights comes close.
- **The course is resolved.** Several eclipses were seen in two or three images in a row, taken 40 seconds apart on different detectors. They show the star fading and coming back in steps.
- **Total.** At mid-eclipse the flux is zero within the errors, in r, i and z.

### Gaia DR3 3835369167847252992
This blue star (g = 20.9) in a Rubin deep field loses up to 95 percent of its light for almost 4 minutes in every orbit of 81.11 minutes. Two DESI spectra show the broad absorption lines of a white dwarf and double-peaked H-alpha emission from a gas disk. It is an eclipsing cataclysmic variable near the minimum period of such systems, where the companion has often become a brown dwarf.

- **Blind period.** A search without any starting value finds 81.11 minutes. A test with randomly shifted nights stays far below.
- **A second telescope.** ZTF data since 2018 have a clear gap at the predicted eclipse times.
- **Steps in the eclipse.** The light curve shows the white dwarf and a bright spot, where the gas stream hits the disk, leaving and returning one after the other.
- **Spectrum.** DESI shows wide hydrogen absorption and a double-peaked H-alpha line.

![Legacy Survey color image, 27 arcsec wide, north up, east left. The circle marks the star](findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min-field.webp)

![Rubin template image, star at normal brightness](findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min-normal.webp)

![Mean of two Rubin images taken during one eclipse](findings/assets/two-eclipsing-white-dwarfs-hendrik/eclipsing-cv-81min-eclipsed.webp)

## Limits

### Rubin 170028517884952738
- There is no spectrum, so the white dwarf is inferred from color and eclipse length only.
- Four single measurements at zero flux do not fit the period. The images 40 seconds before and after them are normal, so they are probably faulty measurements.
- All six eclipses lie within one week. The period is not precise enough to predict eclipses years ahead.
- The light curve rests on Rubin's forced photometry.

### Gaia DR3 3835369167847252992
- The companion itself is not seen. Its mass is inferred only from the period.
- The times rest on Rubin forced photometry with exposures of about 30 seconds. That is too coarse to fit masses.
- Seven single faint measurements lie outside the eclipse and are probably faulty.
- No outburst is known to us, and none was searched for beyond the data listed here.

## Confidence

### Rubin 170028517884952738
Judgment calls, not computed probabilities.
- **An eclipsing binary with this period:** very high.
- **A white dwarf:** high.
- **A brown dwarf as companion:** possible.

### Gaia DR3 3835369167847252992
Judgment calls, not computed probabilities.
- **Eclipsing cataclysmic variable with this period:** very high.
- **A brown dwarf as companion:** possible.

## What would help

### Rubin 170028517884952738
- **What is the companion?** Fast photometry over two orbits on a 4 to 8 meter telescope, then a spectrum, would settle it.

### Gaia DR3 3835369167847252992
- **How heavy is the companion?** Fast photometry over a few eclipses on a large telescope could tell.

## Reproduce
- `python3 findings/code/two-eclipsing-white-dwarfs-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
