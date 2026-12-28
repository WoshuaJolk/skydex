---
id: four-red-dwarf-flares-rubin-hendrik
name: Four large flares on faint red dwarfs, one of them about 80 to 120 times brighter in the i band
batch_count: 4
short_description: Four very cool stars flared by 2 to 5 magnitudes in the i band in Rubin alerts between April and November 2026
claim: Rubin caught four flares on faint, very red stars. The strongest one, L1, rose from i = 22.6 to 23.1 at rest to 17.86 on 7 April 2026 and was still at g = 21.8 after 35 minutes, against g > 27 at rest. The colors point to a star near type M7. L2, L3 and L4 brightened by 1.9 to 2.7 magnitudes in i. L3 reached 5 magnitudes in g. All four sit exactly on the cataloged stars.
claim_type: new candidates
status: candidate
kind: stellar-flares
uat:
- Stellar flares
- M dwarf stars
- Low mass stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/four-red-dwarf-flares-rubin-hendrik/field.webp
  cutouts:
  - src: findings/assets/four-red-dwarf-flares-rubin-hendrik/field.webp
    label: Star L1 in the Legacy Surveys, 65 arcsec wide, north up, east left
  - src: findings/assets/four-red-dwarf-flares-rubin-hendrik/i-quiet.webp
    label: L1, Rubin i band template, 6 arcsec wide, quiet
  - src: findings/assets/four-red-dwarf-flares-rubin-hendrik/i-flare.webp
    label: L1, i band, 7 April 2026 03:27 UTC, shown with a 4 times wider brightness range
  - src: findings/assets/four-red-dwarf-flares-rubin-hendrik/g-quiet.webp
    label: L1, g band template, quiet
  - src: findings/assets/four-red-dwarf-flares-rubin-hendrik/g-flare.webp
    label: L1, g band, 35 minutes after the i band exposure
  cutout_label: Star L1 in the Legacy Surveys, 65 arcsec wide, north up, east left
  crosshair: true
  fov_arcsec: 65
  survey: auto
coords:
  ra_deg: 149.58213
  dec_deg: 1.34461
  epoch_mjd: 61137.14
identifiers:
- Rubin DiaObject 170235217096736782
- Rubin DiaObject 170631094439248578
- Rubin DiaObject 170472689015193761
- Rubin DiaObject 171189567571361855
summary_rows:
- label: L1 (149.58213 +1.34461)
  value: i 22.6 to 17.86
  dim: MJD 61137.144, g 21.8 after 35 minutes
- label: L2 (296.88499 -27.84655)
  value: i 20.3 to 17.63
  dim: MJD 61227.279, i 17.84 after 2.8 minutes
- label: L3 (148.55274 +2.27251)
  value: i 22.2 to 20.20
  dim: MJD 61190.974, g 26.0 to 21.03
- label: L4 (335.75257 -13.67753)
  value: i 22.4 to 20.48
  dim: MJD 61354.028, r 24.6 to 21.61 after 17 minutes
viewer_data:
  export_pill: Flare amplitudes in Rubin exposures
  plot:
    mode: scatter
    x_label: Minutes since first exposure of the flare
    y_label: Brighter than at rest (magnitudes, same band)
    series:
    - label: L1
      color: '#c98a1b'
      style: points
      points:
      - - 0.0
        - 4.77
      - - 34.91
        - 6.89
      - - 35.58
        - 6.92
    - label: L2
      color: '#c8432b'
      style: points
      points:
      - - 0.0
        - 2.66
      - - 2.84
        - 2.45
    - label: L3
      color: '#3f8f5a'
      style: points
      points:
      - - 0.0
        - 1.99
      - - 0.69
        - 1.9
      - - 4.42
        - 4.99
    - label: L4
      color: '#8a6bbf'
      style: points
      points:
      - - 0.0
        - 1.9
      - - 17.28
        - 3.01
reproduce:
  command: python3 findings/code/four-red-dwarf-flares-rubin-hendrik/analyze.py
  files:
  - path: findings/code/four-red-dwarf-flares-rubin-hendrik/analyze.py
    label: Flare amplitudes (standard library only)
  - path: findings/code/four-red-dwarf-flares-rubin-hendrik/flares.csv
    label: Rubin fluxes and quiet magnitudes
  - path: findings/code/four-red-dwarf-flares-rubin-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Rubin alerts from ALeRCE and Fink, Legacy Surveys DR10 photometry.
credit:
  observed_by: Vera C. Rubin Observatory, Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search of 1.55 million Rubin objects that earlier searches had missed
data:
  survey: Rubin Observatory alerts
  release: public alerts up to December 2026
  usage_rules: public alert data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - ZTF via ALeRCE
  - Gaia DR3
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex
  result: No earlier report of the four flares found. TNS and SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Red dwarfs are small, cool stars. Their magnetic fields can suddenly release stored energy, and then the star flares up for minutes to hours. Rubin caught four such flares by chance. The strongest one made a hardly visible star about 80 to 120 times brighter in deep red light. Flares of this size on such cool stars are rare and help to judge how rough the surroundings of small stars can be for planets.

## Evidence
- **Same place.** Each flare lies on a very red star in the Legacy Surveys within 0.3 arcsec.
- **Several exposures.** Every flare appears in two or three exposures. For L1 they come from two detectors.
- **Own photometry.** For L1, aperture fluxes on the image cutouts agree with the alert values.
- **Fading.** L2 lost 18% within 2.8 minutes.

## Limits
- The peak of L1 is covered by a single exposure. Duration and energy are therefore open.
- The rest brightness of L1 in i is 22.6 in the Legacy Surveys and 23.1 in the Rubin template, because the filters differ for such red stars. The factor is 80 or 120 accordingly.
- Spectral types come from colors only.
- L4 is the weakest case.
- L1 is hardly detected in g at rest, so its factor in g is only a rough lower limit near 100.

## Confidence
- **L1, L2 and L3 are real flares:** very high.
- **L4 is a real flare:** high.
- **Type near M7 for L1:** likely.

## What would help
A spectrum of L1 would fix the type and the distance, and with them the energy of the flare.
