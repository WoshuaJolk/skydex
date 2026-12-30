---
id: xray-pulsar-ngc-3109-june-2025-hendrik
name: X-ray pulsar with a period of 46.67 s in the galaxy NGC 3109
short_description: Transient source, bright in June 2025, almost absent in 2022 to 2024
claim: The X-ray source at 150.7612 -26.1430 in the direction of the nearby galaxy NGC 3109 pulsates with a period of 46.67 seconds in XMM-Newton observation 0904550101 of 12 June 2025. The period is seen in all three cameras and in every third of the 90,000 second observation. In December 2022 the source was hardly detectable for XMM-Newton, and six Chandra observations between December 2022 and May 2024 show almost nothing. At the distance of the galaxy, 1.3 Mpc, the luminosity in June 2025 was about 2e38 erg/s. This fits an accreting neutron star in outburst, probably with a massive companion star.
claim_type: archival candidate
status: candidate
kind: transient-candidate
uat:
- X-ray transient sources
- High mass x-ray binary stars
- Neutron stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/xray-pulsar-ngc-3109-june-2025-hendrik/pulsar.webp
  cutouts:
  - src: findings/assets/xray-pulsar-ngc-3109-june-2025-hendrik/pulsar.webp
    label: X-ray images from 2022 and 2025 and the folded light curve, XMM-Newton
  - src: findings/assets/xray-pulsar-ngc-3109-june-2025-hendrik/optical.webp
    label: Visible light, Legacy Survey, 24 arcsec wide
  - src: findings/assets/xray-pulsar-ngc-3109-june-2025-hendrik/field.webp
    label: NGC 3109, Legacy Survey, 17 arcmin wide, north up
  cutout_label: XMM-Newton 2022 and 2025
  crosshair: false
  survey: auto
coords:
  ra_deg: 150.7612
  dec_deg: -26.143
  epoch_mjd: 60838.7
identifiers:
- XMM-Newton ObsID 0904550101
summary_rows:
- label: Position
  value: 150.7612 -26.1430
  dim: about 1 to 2 arcsec
- label: Period
  value: 46.665 s
  dim: two maxima per rotation
- label: Photons
  value: 18,299 in 90,000 s
  dim: 0.3 to 9 keV, within 18 arcsec
- label: Significance
  value: Z2 with two harmonics about 870
  dim: noise gives about 4
- label: December 2022 to May 2024
  value: almost no X-rays
  dim: XMM-Newton and six Chandra observations
- label: Luminosity
  value: about 2e38 erg/s
  dim: rough, at 1.3 Mpc
viewer_data:
  export_pill: XMM-Newton
  plot:
    mode: scatter
    x_label: Seconds within two rotations
    y_label: X-rays (mean = 1)
    series:
    - label: All cameras, 0.3 to 9 keV
      color: '#d9a441'
      style: line
      points:
      - - 1.17
        - 0.578
      - - 3.5
        - 0.717
      - - 5.83
        - 1.057
      - - 8.17
        - 1.251
      - - 10.5
        - 1.275
      - - 12.83
        - 1.222
      - - 15.17
        - 1.134
      - - 17.5
        - 0.991
      - - 19.83
        - 0.934
      - - 22.17
        - 0.818
      - - 24.5
        - 0.717
      - - 26.83
        - 0.922
      - - 29.17
        - 1.288
      - - 31.5
        - 1.222
      - - 33.84
        - 1.245
      - - 36.17
        - 1.188
      - - 38.5
        - 1.009
      - - 40.84
        - 1.034
      - - 43.17
        - 0.785
      - - 45.5
        - 0.612
      - - 47.84
        - 0.578
      - - 50.17
        - 0.717
      - - 52.5
        - 1.057
      - - 54.84
        - 1.251
      - - 57.17
        - 1.275
      - - 59.5
        - 1.222
      - - 61.84
        - 1.134
      - - 64.17
        - 0.991
      - - 66.5
        - 0.934
      - - 68.84
        - 0.818
      - - 71.17
        - 0.717
      - - 73.5
        - 0.922
      - - 75.84
        - 1.288
      - - 78.17
        - 1.222
      - - 80.5
        - 1.245
      - - 82.84
        - 1.188
      - - 85.17
        - 1.009
      - - 87.5
        - 1.034
      - - 89.84
        - 0.785
      - - 92.17
        - 0.612
reproduce:
  command: python3 findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/analyze.py
  files:
  - path: findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/analyze.py
    label: Period search and Chandra counts
  - path: findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/arrival_times_mos1.txt
    label: Photon arrival times, camera mos1
  - path: findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/arrival_times_mos2.txt
    label: Photon arrival times, camera mos2
  - path: findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/arrival_times_pn.txt
    label: Photon arrival times, camera pn
  - path: findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/chandra_counts.csv
    label: Photons in six earlier Chandra observations
  - path: findings/code/xray-pulsar-ngc-3109-june-2025-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: XMM-Newton pipeline event lists of ObsID 0904550101 and 0914390201, Chandra level 2 event lists of ObsID 27110, 27111, 26679, 29282, 29236 and 29235, Legacy Survey images.
credit:
  observed_by: ESA XMM-Newton, NASA Chandra X-ray Observatory, DESI Legacy Imaging Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching public XMM-Newton observations for periodic sources
data:
  survey: XMM-Newton
  release: ObsID 0904550101, public pipeline products
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main, by position and galaxy name
  - arXiv
  - OpenAlex
  - Zenodo
  - Web search
  result: We found no report of this source, its outburst or its period. The target of the observation was eRASSt J1003-2607, 3.7 arcmin away and unrelated. SIMBAD could not be reached and the Astronomer's Telegram archive could not be searched directly.
reported_to: not yet
---

## Plain-language summary
NGC 3109 is a small galaxy about 4.2 million light-years away. In June 2025 an X-ray source lit up there that had been almost invisible before. Its light pulses every 46.67 seconds. Only a rotating neutron star, the remnant of an exploded star, is that bright and that regular. It probably pulls gas from a large companion star.

## Evidence
- **Very clear period.** The signal repeats over more than 1,900 rotations and is strong in each camera on its own.
- **Two methods agree.** A separate analysis of the raw events gives the same period.
- **Real change in brightness.** The same telescope saw hardly anything there in December 2022, and Chandra saw almost nothing until May 2024.
- **Right place.** The source lies 1.4 arcmin from the center of NGC 3109, in a region with many blue, massive stars.

Output of the script:
- All cameras: 18299 photons in 89712 s, period 46.668 s, Z2 with two harmonics 866, 1922 rotations
- mos1 alone: 3634 photons, period 46.67 s, Z2 152
- mos2 alone: 3847 photons, period 46.67 s, Z2 223
- pn alone: 10818 photons, period 46.67 s, Z2 500
- Part 1 of 3: 5980 photons, Z2 at the same period 258
- Part 2 of 3: 6220 photons, Z2 at the same period 290
- Part 3 of 3: 6098 photons, Z2 at the same period 330
- Power at the full period 63, at half the period 803
- Chandra 2022 to 2024: 4 photons in 100487 s, 1.7 expected from the background

## Limits
- The luminosity assumes the distance of NGC 3109. A source in the Milky Way in front of the galaxy is unlikely but not excluded.
- The arrival times are not corrected to the center of the solar system, so the period should not be used beyond about 0.01 s.
- The strongest signal is at half the period, 23.33 s. The two maxima differ clearly in depth and shape, so we take 46.67 s as the rotation period.
- The companion star is not identified. Several blue stars lie close to the position.

## Confidence
- **The pulsation is real:** very high.
- **Neutron star in NGC 3109:** high.
- **Massive companion star:** likely.

## What would help now
A short X-ray observation would show whether the pulsar is still active and whether its period has changed. A spectrum of the blue stars at the position could identify the companion.

## Corrections

- **2026-12-30:** Corrected to the center of the solar system the period is 46.6654 s. An independent check confirms 46.67 and not 23.33 s, because the two maxima differ clearly.
- **2026-12-30:** 25 Swift observations of 2014 to 2022, together 28,000 s, show no source at this place (4 photons). At the brightness of 2025 several hundred would be expected.
