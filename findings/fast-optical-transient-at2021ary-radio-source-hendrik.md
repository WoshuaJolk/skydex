---
id: fast-optical-transient-at2021ary-radio-source-hendrik
name: Fast optical flash AT 2021ary with a lasting radio source
short_description: A flash that faded within hours in January 2021, followed by a radio source seen from 2022 to 2025
claim: The optical transient AT 2021ary (Gaia21ahd) at 343.0422 -45.1029 appeared within 4.2 hours on 14 January 2021 at magnitude 17.1 and faded by 0.9 magnitudes in the next 14 hours. A radio source of 2 to 3 mJy is at the same position in 13 ASKAP catalogs from 2022 to 2025. It is absent in ASKAP images of 2019 and of 23 January 2021. No gamma-ray burst was reported for this time and place. The flash may be the afterglow of a gamma-ray burst that nobody saw.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Transient sources
- Radio transient sources
- Gamma-ray bursts
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/fast-optical-transient-at2021ary-radio-source-hendrik/lightcurves.webp
  cutouts:
  - src: findings/assets/fast-optical-transient-at2021ary-radio-source-hendrik/lightcurves.webp
    label: Optical flash from Gaia and radio measurements from ASKAP
  - src: findings/assets/fast-optical-transient-at2021ary-radio-source-hendrik/host.webp
    label: Host galaxy in the circle, Legacy Survey, 30 arcsec wide
  - src: findings/assets/fast-optical-transient-at2021ary-radio-source-hendrik/field.webp
    label: Legacy Survey, 2 arcmin wide, north up
  cutout_label: Gaia and ASKAP
  crosshair: false
  survey: auto
coords:
  ra_deg: 343.04223
  dec_deg: -45.10288
  epoch_mjd: 59228.5
identifiers:
- AT 2021ary
- Gaia21ahd
- DES J225210.10-450610.4
summary_rows:
- label: Position
  value: 343.0422 -45.1029
  dim: 0.3 arcsec from a faint galaxy
- label: Peak seen by Gaia
  value: 17.08 mag
  dim: 14 January 2021, 12:17 UTC
- label: Rise
  value: under 4.2 hours
  dim: no source at 08:03 UTC
- label: Fading
  value: 0.91 mag in 13.8 hours
  dim: ''
- label: Host galaxy
  value: r = 24.2 mag
  dim: from the Dark Energy Survey, distance unknown
- label: Radio
  value: 1.9 to 3.2 mJy
  dim: 888 MHz, 2022 to 2025
viewer_data:
  export_pill: ASKAP
  plot:
    mode: scatter
    x_label: Year
    y_label: Radio peak brightness (mJy)
    series:
    - label: ASKAP, 888 MHz
      color: '#d9a441'
      points:
      - - 2022.3
        - 2.5
      - - 2023.503
        - 1.92
      - - 2023.508
        - 2.37
      - - 2023.661
        - 2.12
      - - 2023.825
        - 3.2
      - - 2024.303
        - 2.01
      - - 2024.458
        - 3.0
      - - 2024.619
        - 3.04
      - - 2024.789
        - 2.7
      - - 2024.969
        - 3.13
      - - 2025.143
        - 2.46
      - - 2025.308
        - 2.06
reproduce:
  command: python3 findings/code/fast-optical-transient-at2021ary-radio-source-hendrik/analyze.py
  files:
  - path: findings/code/fast-optical-transient-at2021ary-radio-source-hendrik/analyze.py
    label: Fading rate and radio summary
  - path: findings/code/fast-optical-transient-at2021ary-radio-source-hendrik/optical.csv
    label: Gaia measurements
  - path: findings/code/fast-optical-transient-at2021ary-radio-source-hendrik/radio.csv
    label: ASKAP measurements
  - path: findings/code/fast-optical-transient-at2021ary-radio-source-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Gaia Alerts photometry, RACS and VAST catalogs from CASDA, RACS images from CDS, Dark Energy Survey catalog.
credit:
  observed_by: ESA Gaia, CSIRO ASKAP (RACS and VAST), Dark Energy Survey
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: 'The flash: Gaia Photometric Science Alerts. The radio source as its counterpart: Hendrik (@Ginandstocks) with Claude'
data:
  survey: Gaia Alerts, RACS, VAST
  release: VAST extragalactic data release 1, RACS-low2, RACS-high
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position and name
  - GCN archive
  - Fermi GBM trigger and subthreshold lists
  - Interplanetary Network list
  - OpenAlex
  - Zenodo
  result: The flash is public as AT 2021ary, without a classification. We found no report of the radio source as its counterpart. No gamma-ray burst is listed between 08:03 and 12:17 UTC. TNS and SIMBAD could not be checked. VSX lists Gaia21ahd as a dwarf nova.
reported_to: not yet
---

## Plain-language summary
A bright point of light showed up in a very faint, distant galaxy within four hours. Half a day later it had lost more than half of its brightness. Supernovae change far more slowly. The afterglow of a gamma-ray burst fades this fast. Such a burst happens when a massive star collapses and shoots out a narrow jet. We found no burst in the lists. Either no satellite was watching, or the jet pointed slightly past us. A radio source then appeared at the same place and was still there in 2025.

## Evidence
- **It was new.** Gaia had passed over this position 138 times since 2014 without seeing anything.
- **It was fast.** The rise took less than 4.2 hours, and the fading is clear in all six measurements.
- **The radio source is new too.** ASKAP saw nothing in 2019 and nothing nine days after the flash.
- **The radio source is real.** It is in 13 separate catalogs from three surveys, within about 2 arcsec of the flash.

Output of the script:
- Last visit without a source: 2021-01-14 08:03:34, first detection 4.2 hours later at 17.08 mag
- Fading: 0.91 mag in 13.8 hours
- If it began 0.0 hours after the last empty visit, brightness falls as time to the power -0.60
- If it began 2.1 hours after the last empty visit, brightness falls as time to the power -0.43
- If it began 3.7 hours after the last empty visit, brightness falls as time to the power -0.26
- Radio: 13 catalog detections, 1.9 to 3.2 mJy
- RACS-low image 2019-04: nothing above 0.6 mJy (three times the noise)
- RACS-mid image 2021-01-23: nothing above 0.4 mJy (three times the noise)

## Limits
- The radio brightness has stayed about the same for more than three years. A normal afterglow should fade in that time.
- A flare in the jet of a distant black hole could also explain the flash and the radio source. Gaia published no measurements after 15 January 2021 that would show later flares.
- There is no spectrum, so the distance and the true brightness are unknown.
- The missing Gaia measurement at 08:03 UTC is not a measured limit.
- We could not check whether a gamma-ray satellite had this position in view at the time.

## Confidence
- **Fast flash in a distant galaxy:** very high.
- **Radio source belongs to it:** very likely.
- **Afterglow of a missed gamma-ray burst:** possible, a flaring black hole is the main alternative.
- **Radio source not reported before:** likely, with the gaps named above.

## What would help now
The radio source was still there in April 2025. A radio spectrum and a new measurement would show whether it fades. A spectrum of the host galaxy would give the distance.

## Corrections

- **2026-12-30:** The variable star index VSX lists the flash (Gaia21ahd) as a dwarf nova, type UG. The radio source is not mentioned there. No other explanation has been published as far as I found.
