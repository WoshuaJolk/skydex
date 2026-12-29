---
id: gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik
name: Gamma-ray outburst J1444+7155 with an infrared counterpart, March to August 2026
short_description: Half a year of gamma rays from a place without a known source, with a red infrared source that appeared at the same time
claim: Fermi-LAT recorded gamma rays from RA 221.0, Dec +71.9 between March and August 2026, with a test statistic of about 300. No catalogued gamma-ray source is known there. SPHEREx shows an infrared source at RA 221.1320, Dec +71.9237 in April and May 2026, at the edge of the gamma-ray error circle (89 percent confidence level). It reached about 3 millijansky at 4 micron and was not detected in 2025. Deep images from before the outburst show nothing at this place, and neither does the VLASS radio survey. A flaring blazar is the most likely explanation. The FAVA monitoring pipeline lists an unassociated flare here. We found no description of it and no mention of the infrared source.
claim_type: archival candidate
status: candidate
kind: transient-candidate
uat:
- Gamma-ray transient sources
- Blazars
- Infrared sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/light_curves.webp
  cutouts:
  - src: findings/assets/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/light_curves.webp
    label: Gamma-ray photons and infrared light
  - src: findings/assets/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/spherex.webp
    label: SPHEREx before and during the outburst
  - src: findings/assets/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/field.webp
    label: Legacy Survey, years before the outburst, 1 arcmin wide
  cutout_label: Fermi-LAT and SPHEREx
  crosshair: false
  survey: auto
coords:
  ra_deg: 221.132
  dec_deg: 71.92373
  epoch_mjd: 61154.0
identifiers:
- J1444+7155
- FAVA 934_8
summary_rows:
- label: Gamma-ray outburst
  value: 3 March to 27 August 2026
  dim: test statistic 314 with the Fermi tools, photon index 2.3
- label: Gamma-ray position
  value: 220.997 +71.907
  dim: 95 percent radius 0.064 degrees
- label: Infrared peak
  value: about 3 mJy at 4 micron
  dim: 24 April 2026, SPHEREx
- label: Before the outburst
  value: g > 24.9, r > 24.2, z > 23.2
  dim: Legacy Surveys, 5 sigma, AB
- label: Radio
  value: nothing above about 0.4 mJy at 3 GHz
  dim: VLASS 2017 to September 2025
viewer_data:
  export_pill: Fermi-LAT and SPHEREx
  plot:
    mode: scatter
    x_label: MJD
    y_label: Photons above 1 GeV in 30 days, infrared flux at 4 micron in mJy
    series:
    - label: Gamma-ray photons in 30 days
      color: '#e08a3c'
      points:
      - - 60790.1
        - 1
      - - 60820.1
        - 0
      - - 60850.1
        - 3
      - - 60880.1
        - 3
      - - 60910.1
        - 2
      - - 60940.1
        - 1
      - - 60970.1
        - 2
      - - 61000.1
        - 1
      - - 61030.1
        - 2
      - - 61060.1
        - 1
      - - 61090.1
        - 3
      - - 61120.1
        - 6
      - - 61150.1
        - 10
      - - 61180.1
        - 9
      - - 61210.1
        - 14
      - - 61240.1
        - 5
      - - 61270.1
        - 6
      - - 61300.1
        - 3
      - - 61330.1
        - 3
      - - 61360.1
        - 2
      - - 61390.1
        - 1
    - label: Expected background
      color: '#8a8178'
      points:
      - - 60790.1
        - 2.18
      - - 60820.1
        - 1.75
      - - 60850.1
        - 1.86
      - - 60880.1
        - 1.75
      - - 60910.1
        - 1.59
      - - 60940.1
        - 1.69
      - - 60970.1
        - 2.11
      - - 61000.1
        - 2.12
      - - 61030.1
        - 1.51
      - - 61060.1
        - 2.05
      - - 61090.1
        - 1.88
      - - 61120.1
        - 1.91
      - - 61150.1
        - 1.77
      - - 61180.1
        - 2.05
      - - 61210.1
        - 2.57
      - - 61240.1
        - 1.74
      - - 61270.1
        - 1.8
      - - 61300.1
        - 1.96
      - - 61330.1
        - 2.08
      - - 61360.1
        - 2.06
      - - 61390.1
        - 1.32
    - label: Infrared flux (mJy, scaled to 4 micron)
      color: '#f2d48a'
      points:
      - - 61140.53
        - 1.06
      - - 61143.51
        - 1.55
      - - 61145.48
        - 1.36
      - - 61148.27
        - 0.84
      - - 61151.93
        - 1.1
      - - 61154.36
        - 2.37
      - - 61159.67
        - 1.54
      - - 61165.16
        - 0.87
      - - 61170.64
        - 0.54
reproduce:
  command: python3 findings/code/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/analyze.py
  files:
  - path: findings/code/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/analyze.py
    label: Photon counts and infrared fluxes
  - path: findings/code/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/photons.csv
    label: Fermi-LAT photons above 500 MeV within 7 degrees
  - path: findings/code/gamma-ray-outburst-j1444-infrared-counterpart-2026-hendrik/spherex.csv
    label: SPHEREx single exposures
  repo: null
  data_inputs: Public Fermi-LAT weekly photon files (source class, zenith angle below 90 degrees) and SPHEREx single exposures.
credit:
  observed_by: NASA Fermi-LAT, NASA SPHEREx
  measured_by: Hendrik (@Ginandstocks) with Claude, from public photon files and exposures
  found_by: Hendrik (@Ginandstocks) with Claude, by searching 18 years of Fermi photons for flares outside the catalogs
data:
  survey: Fermi-LAT, SPHEREx
  release: public archives
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - Fermi catalogs 4FGL-DR4 and FL16Y
  - FAVA flare list
  - GCN circulars
  - NED
  - OpenAlex full text, by names
  result: Only the unassociated FAVA flare 934_8 was found. Astronomer's Telegram and SIMBAD could not be checked, so a telegram about this flare may exist.
reported_to: not yet
---

## Plain-language summary
For half a year gamma rays came from a place where no gamma-ray source was known. At the same time an infrared source lit up there that had been invisible before. Most likely a distant black hole pointed a jet of particles at us. What makes it unusual is that nothing else was ever seen at this place, neither a galaxy nor a radio source.

## Evidence
- **Gamma rays.** Two methods agree, a likelihood code of our own (test statistic 300) and the official Fermi tools (314). A simple photon count shows the same outburst, see the output below.
- **Infrared.** The source is point-like and appears in all six SPHEREx detectors over 33 days. Neighboring stars stay constant.
- **Same place, same time.** It is the only object in the error circle that brightened strongly during the gamma-ray outburst. Four fields of equal size next to it show nothing similar.

Output of analyze.py:
- before: 18 photons above 1 GeV within 0.6 deg, 20.3 expected
- outburst: 51 photons above 1 GeV within 0.6 deg, 11.7 expected
- after: 9 photons above 1 GeV within 0.6 deg, 7.7 expected
- excess 11.5 sigma (simple), largest at 300 random places in the field 3.3
- SPHEREx April to November 2025, 0.7 to 1.7 um: median 1 +- 9 microjansky, 12 exposures
- SPHEREx April to November 2025, 1.7 to 2.6 um: median -28 +- 10 microjansky, 7 exposures
- SPHEREx April to November 2025, 2.6 to 4.0 um: median 11 +- 15 microjansky, 12 exposures
- SPHEREx April to November 2025, 4.0 to 5.0 um: median -4 +- 56 microjansky, 10 exposures
- SPHEREx 10 April to 12 May 2026, 0.7 to 1.7 um: median 476 +- 74 microjansky, 12 exposures
- SPHEREx 10 April to 12 May 2026, 1.7 to 2.6 um: median 565 +- 49 microjansky, 9 exposures
- SPHEREx 10 April to 12 May 2026, 4.0 to 5.0 um: median 1015 +- 175 microjansky, 13 exposures

## Limits
- The infrared source lies at the edge of the gamma-ray error circle.
- **Do both vary together?** A day-by-day likelihood test says yes (1 of 1500 shuffled series does as well). A simpler rank test gives only a hint (rank correlation 0.63, about 5 percent of shifted series do as well).
- SPHEREx did not observe the place between November 2025 and April 2026, so the start of the infrared outburst is unknown.
- In November and December 2026 the infrared source was gone at 1 to 2 micron. A remnant of about 0.1 millijansky at 4 micron is uncertain.
- There is no spectrum, no distance and no X-ray observation in the lists of Swift, NICER, NuSTAR, Chandra and XMM-Newton.
- A star torn apart by a black hole with a jet is possible. The irregular light curve speaks against it.

## Confidence
- **The gamma-ray outburst is real:** very high.
- **The infrared source is its counterpart:** very likely.
- **It is a blazar:** likely.

## What would help now
A deep image and a spectrum. The infrared source has faded, but a faint host galaxy may be visible. An X-ray or radio observation would show whether the jet is still active.
