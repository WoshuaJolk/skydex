---
id: xray-flash-eridanus-august-2025-hendrik
name: Bright X-ray flash from an empty spot in Eridanus on 18 August 2025
short_description: Dark for seven hours, then a strong X-ray source within minutes, no star at the position
claim: During XMM-Newton observation 0971810401 a strong X-ray source appeared at 57.3304 -1.3780 on 18 August 2025 around 03:03 UTC. For the seven hours before it nothing was there. It reached its maximum within roughly ten minutes and was still fading when the observation ended about 2.7 hours later. All three cameras show it, with about 870 photons in total. No star is visible at the position in the Legacy Survey, only two faint galaxies about 2 arcsec away. It behaves like the fast X-ray transients that are linked to collapsing massive stars, merging neutron stars or disrupted stars.
claim_type: new discovery
status: candidate
kind: transient-candidate
uat:
- X-ray transient sources
- High energy astrophysics
- Transient sources
- Gamma-ray bursts
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/xray-flash-eridanus-august-2025-hendrik/flash.webp
  cutouts:
  - src: findings/assets/xray-flash-eridanus-august-2025-hendrik/before.webp
    label: X-rays, 2.4 hours before the flash, 4 arcmin wide
  - src: findings/assets/xray-flash-eridanus-august-2025-hendrik/flash.webp
    label: X-rays, 2.4 hours after the start, same scale
  - src: findings/assets/xray-flash-eridanus-august-2025-hendrik/optical.webp
    label: Visible light, Legacy Survey, enlarged
  - src: findings/assets/xray-flash-eridanus-august-2025-hendrik/field.webp
    label: Legacy Survey, 2 arcmin wide, north up
  cutout_label: X-rays during the flash, XMM-Newton
  crosshair: false
  survey: auto
coords:
  ra_deg: 57.33037
  dec_deg: -1.37803
  epoch_mjd: 60905.127
identifiers:
- XMM-Newton 0971810401
summary_rows:
- label: Position
  value: 57.33037 -1.37803
  dim: about 1.2 arcsec, 90 percent
- label: Start
  value: 18 August 2025, about 03:03 UTC
  dim: maximum within roughly ten minutes
- label: Photons
  value: about 870 net, 0.3 to 8 keV
  dim: MOS1, MOS2 and PN together
- label: Spectrum
  value: power law, photon index 1.87 ± 0.05
  dim: softer towards the end
- label: Peak flux
  value: about 1.5e-12 erg/cm2/s
  dim: 0.3 to 10 keV, brightest half hour
- label: Visible light
  value: ZTF g fainter than 21.45
  dim: 8.8 hours after the start
viewer_data:
  export_pill: XMM-Newton
  plot:
    mode: scatter
    x_label: Hours since the start
    y_label: Net photons per 1000 s
    series:
    - label: 0.3 to 8 keV, all cameras
      color: '#d9a441'
      style: points
      points:
      - - -6.74
        - 4.0
      - - -6.6
        - 4.0
      - - -6.46
        - -3.0
      - - -6.32
        - -2.0
      - - -6.18
        - 1.0
      - - -6.04
        - -2.0
      - - -5.9
        - 6.0
      - - -5.76
        - 3.0
      - - -5.62
        - 1.0
      - - -5.49
        - 6.0
      - - -5.35
        - -4.0
      - - -5.21
        - -2.0
      - - -5.07
        - 7.0
      - - -4.93
        - 3.0
      - - -4.79
        - 0.0
      - - -4.65
        - -2.0
      - - -4.51
        - 4.0
      - - -4.38
        - 2.0
      - - -4.24
        - -0.0
      - - -4.1
        - -1.0
      - - -3.96
        - 1.0
      - - -3.82
        - -3.0
      - - -3.68
        - 1.0
      - - -3.54
        - -1.0
      - - -3.4
        - -3.0
      - - -3.26
        - 1.0
      - - -3.12
        - -3.0
      - - -2.99
        - -4.0
      - - -2.85
        - -2.0
      - - -2.71
        - -3.0
      - - -2.57
        - -1.0
      - - -2.43
        - 1.0
      - - -2.29
        - -3.0
      - - -2.15
        - 6.0
      - - -2.01
        - 2.0
      - - -1.88
        - 1.0
      - - -1.74
        - 6.0
      - - -1.6
        - 3.0
      - - -1.46
        - 4.0
      - - -1.32
        - -2.0
      - - -1.18
        - 1.0
      - - -1.04
        - 3.0
      - - -0.9
        - -4.0
      - - -0.76
        - 1.0
      - - -0.62
        - 1.0
      - - -0.49
        - 2.0
      - - -0.35
        - -1.0
      - - -0.21
        - -1.0
      - - -0.07
        - 9.0
      - - 0.07
        - 138.0
      - - 0.21
        - 171.0
      - - 0.35
        - 183.0
      - - 0.49
        - 149.0
      - - 0.62
        - 114.0
      - - 0.76
        - 101.0
      - - 0.9
        - 93.0
      - - 1.04
        - 109.0
      - - 1.18
        - 77.0
      - - 1.32
        - 55.0
      - - 1.46
        - 75.0
      - - 1.6
        - 64.0
      - - 1.74
        - 67.0
      - - 1.88
        - 90.0
      - - 2.01
        - 72.0
      - - 2.15
        - 57.0
      - - 2.29
        - 22.0
      - - 2.43
        - 28.0
      - - 2.57
        - 33.0
reproduce:
  command: python3 findings/code/xray-flash-eridanus-august-2025-hendrik/analyze.py
  files:
  - path: findings/code/xray-flash-eridanus-august-2025-hendrik/analyze.py
    label: Numbers used in the entry
  - path: findings/code/xray-flash-eridanus-august-2025-hendrik/events.csv
    label: Photon list of source and background
  - path: findings/code/xray-flash-eridanus-august-2025-hendrik/start.csv
    label: First event of each camera
  - path: findings/code/xray-flash-eridanus-august-2025-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: XMM-Newton pipeline products of observation 0971810401 from the public HEASARC bucket, Legacy Survey images, ZTF.
credit:
  observed_by: ESA XMM-Newton, DESI Legacy Surveys, ZTF
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching XMM-Newton observations for sources that appear while the telescope is watching
data:
  survey: XMM-Newton
  release: Observation 0971810401, public pipeline products
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position
  - SIMBAD
  - GCN circulars up to 46606
  - AAVSO VSX (mirror copy, not up to date)
  - arXiv
  - OpenAlex
  - Zenodo
  result: Nothing found at this position. The nearest gamma-ray burst of that night, GRB 250818B, lies about 11 degrees away and came 26 minutes later, so it is unrelated. SIMBAD lists no object within 30 arcsec. The Transient Name Server could not be queried.
reported_to: not yet
---

## Plain-language summary
The space telescope XMM-Newton had been looking at this part of the sky for seven hours when a new X-ray source lit up. It went from nothing to full brightness within about ten minutes and then faded slowly until the observation ended. There is no star at the spot. Flashes like this are probably made when a very massive star collapses, when two neutron stars merge, or when a black hole tears a star apart. Only a few dozen were known before the Einstein Probe mission started finding more of them in 2024.

## Evidence
- **Three cameras.** MOS1, MOS2 and PN record the same flash at the same time.
- **A real point source.** In the images the light has the shape of a point source at one fixed position. Other sources in the field stay constant.
- **Dark before.** In the seven hours before the start the number of photons matches the background.
- **Softer with time.** The X-rays get softer while the source fades, as in the known events of this kind.
- **No star.** The Legacy Survey shows nothing at the position. A flaring dwarf star would have had to emit more than a hundred times as much in X-rays as in visible light.

Output of the script:
- M1: before 10 photons, 20 expected from the background; after the onset 142 +- 12 net photons
- M2: before 22 photons, 20 expected from the background; after the onset 197 +- 14 net photons
- PN: before 72 photons, 53 expected from the background; after the onset 528 +- 24 net photons
- all cameras after the onset: 867 +- 30 net photons, 0.3 to 8 keV
- 0 to 500 s after the onset: 138 net photons per 1000 s, hardness ratio -0.10 +- 0.12
- 500 to 1500 s after the onset: 177 net photons per 1000 s, hardness ratio -0.03 +- 0.08
- 1500 to 3000 s after the onset: 121 net photons per 1000 s, hardness ratio -0.04 +- 0.07
- 3000 to 6000 s after the onset: 79 net photons per 1000 s, hardness ratio -0.14 +- 0.06
- 6000 to 10000 s after the onset: 49 net photons per 1000 s, hardness ratio -0.36 +- 0.07

## Limits
- The distance is unknown. The two faint galaxies, r about 21.9 and 22.8, lie 2.3 and 1.5 to 2.0 arcsec away. Either could be the host, neither is proven.
- The spectral fit uses a simplified energy response, not a full XSPEC analysis.
- The observation ended while the source was still visible, so the total duration is unknown.
- The Einstein Probe team does not publish all of its detections as circulars.

## Confidence
- **The flash is real:** very high.
- **Outside the Milky Way:** likely.
- **Which kind of event:** open.

## What would help now
A full spectral analysis, and a deep image to find the host galaxy and measure its distance.
