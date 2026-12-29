---
id: hidden-companions-eclipses-hendrik
name: '4 stars with hidden companions (lead: triple system TIC 73630660)'
batch_count: 4
short_description: 'Eclipses in TESS data match Gaia DR4 orbits: three triple systems and one red dwarf with a dim companion'
claim: 'Candidates: three hierarchical triple systems and one red dwarf with a dim companion. In TESS data each star shows repeated eclipses, and each also has an outer or matching orbit in Gaia DR4. In the lead TIC 73630660 (RA 155.23900, Dec -37.09081) eclipses recur every 13.314 d, but their times shift by about 50 minutes either way, in step with a 1001.5-day Gaia orbit. In TIC 30738202, four eclipses fit a 73.344-day period and Gaia measures 73.44 +- 0.16 d; the companion is a brown dwarf or a second red dwarf. No earlier report of the eclipses was found.'
claim_type: new discovery
status: candidate
kind: hidden-companions
uat:
- Eclipsing binary stars
- Trinary stars
- Brown dwarfs
- Transit photometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  survey: auto
coords:
  ra_deg: 155.238998
  dec_deg: -37.090811
  epoch_mjd: null
identifiers:
- TIC 73630660
- Gaia DR3 5445079277818511872
- TIC 30738202
- Gaia DR3 5330408392662508928
- TIC 178148775
- Gaia DR3 3060862392584047232
- TIC 4933150
- Gaia DR3 3107705367506061696
summary_rows:
- label: 'lead: TIC 73630660'
  value: eclipse times shift by -53 to +49 minutes
  dim: 16 eclipses in 8 TESS sectors, 1.3 to 2.1% deep; Gaia DR4 orbit 1001.5 d
- label: TIC 30738202
  value: four eclipses, P = 73.344 d; Gaia DR4 73.44 ± 0.16 d
  dim: M4 dwarf; sectors 9, 36, 63 and 110; companion type open
- label: TIC 178148775
  value: P = 1.8684 d, depth 0.9%
  dim: sector shifts of +11.3, -1.5 and +7.1 min match the light travel time of the Gaia orbit
- label: TIC 4933150
  value: P = 1.5313 d or 3.0625 d, depth 1.0%
  dim: red dwarfs at about 58 pc; Gaia DR4 orbit 149.69 d
- label: not done
  value: no radial-velocity follow-up
  dim: ''
viewer_data:
  export_pill: 4 hidden companions · lead TIC 73630660 (triple system)
  plot:
    mode: timeseries
    x_label: Year
    y_label: Eclipse time minus linear prediction (minutes)
    y_ref: 0
    legend_pos: bottom-left
    series:
    - label: TIC 73630660, P = 13.314 d
      color: '#c8432b'
      style: points
      points:
      - - 2019.18
        - 26.8
        - 3.7
      - - 2019.216
        - 23.1
        - 2.7
      - - 2021.185
        - -52.5
        - 3.4
      - - 2021.221
        - -50.5
        - 4.2
      - - 2025.122
        - 23.9
        - 5.2
      - - 2025.158
        - 25.8
        - 6.6
      - - 2025.194
        - 26.0
        - 3.9
      - - 2025.267
        - 29.6
        - 13.8
      - - 2026.033
        - -12.2
        - 4.3
      - - 2026.069
        - -4.4
        - 3.9
      - - 2026.106
        - -14.8
        - 2.8
      - - 2026.142
        - -15.9
        - 7.4
      - - 2026.835
        - -9.3
        - 10.2
      - - 2026.871
        - 18.0
        - 9.2
      - - 2026.908
        - 33.9
        - 4.5
      - - 2026.944
        - 49.1
        - 3.9
    - label: TIC 30738202, P = 73.344 d
      color: '#2b6cc8'
      style: points
      points:
      - - 2019.213
        - -3.6
        - 2.9
      - - 2021.221
        - -2.0
        - 1.6
      - - 2023.229
        - -2.4
        - 2.6
      - - 2026.844
        - -3.4
        - 3.5
    - label: TIC 178148775, P = 1.868 d
      color: '#2f8f5b'
      style: points
      points:
      - - 2019.054
        - 11.3
        - 2.0
      - - 2021.073
        - -1.5
        - 1.6
      - - 2026.927
        - 7.1
        - 3.9
reproduce:
  command: python3 findings/code/hidden-companions-eclipses-hendrik/analyze.py
  files:
  - path: findings/code/hidden-companions-eclipses-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/hidden-companions-eclipses-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/hidden-companions-eclipses-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/hidden-companions-eclipses-hendrik/eclipse_lightcurves.csv
    label: TESS flux around each eclipse
  - path: findings/code/hidden-companions-eclipses-hendrik/eclipse_fit.py
    label: Eclipse timing fit
  - path: findings/code/hidden-companions-eclipses-hendrik/eclipse_times.csv
    label: Output of the timing fit
  - path: findings/code/hidden-companions-eclipses-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: TESS full-frame image cubes (MAST, public S3), sectors 7 to 111; Gaia DR4 non-single-star orbits and radial velocities.
credit:
  observed_by: TESS and Gaia teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: TESS full-frame images; Gaia DR4
  release: public products as of 24 December 2026
  usage_rules: public archive data; derived measurements only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (positions, TIC and Gaia numbers)
  - TESS objects of interest and community objects
  - NASA Exoplanet Archive
  - TESS eclipsing binary catalogue (Prsa et al. 2022)
  - AAVSO VSX
  - SIMBAD (mirror, 24 December)
  - NED
  - TESS eclipsing binaries of Kostov et al. 2025 (ApJS 279, 50), checked on 2026-12-29
  result: The eclipses of TIC 178148775 are listed by Kostov et al. 2025 with a period of 3.736736 d, twice ours. No entry for the eclipses of the other three. The outer orbits themselves are listed in Gaia DR4. TIC 4933150 is known as the proper-motion star 1RXS J070933.6-033809. The red-dwarf binaries of arXiv 2508.13941 were not compared in full.
reported_to: not yet
---

## Evidence
- **Two independent satellites.** TESS sees the eclipses, Gaia measures an orbit of the same star.
- **Refit.** The eclipses of TIC 73630660 and TIC 30738202 were measured again from the TESS image cubes on 2026-12-25. For TIC 30738202 the four mid-times agree with a constant period within 2 minutes.
- **TIC 73630660.** A straight-line timetable fails (chi-square 870 for 13 degrees of freedom). With the Gaia orbit it drops to 7 to 9 for 10 degrees of freedom.
- **TIC 178148775.** The light travel time of the Gaia orbit predicts the shifts without free orbital parameters (chi-square 0.6; 18.6 without it).
- **Null control.** The single-event search finds more upward than downward events for red dwarfs, so a single dip proves nothing. Repetition in other sectors and pixel tests decided.

## Measured
| Star | RA, Dec (ICRS) | Eclipse period | Depth | Gaia DR4 orbit | Reading |
|---|---|---|---|---|---|
| TIC 73630660 | 155.23900 -37.09081 | 13.314 d | 1.8% | 1001.5 d | triple system; pair of M dwarfs of about 0.5 solar masses each fits; period could be 26.63 d |
| TIC 30738202 | 134.53027 -46.23475 | 73.3438 d | 3.5% | 73.44 d | companion of an M4 dwarf; brown dwarf or second red dwarf |
| TIC 178148775 | 113.57506 -2.80112 | 1.8683893 d | 0.9% | 1101.8 d | triple system; only three timing points; published period 3.736736 d with two similar minima (Kostov et al. 2025) |
| TIC 4933150 | 107.38769 -3.63458 | 1.53127 d | 1.0% | 149.69 d | triple system of red dwarfs; period probably 3.0625 d; timing not yet modelled |

Depths are as observed. TESS pixels cover 21 arcsec, so light of neighbours makes eclipses look shallower; for TIC 30738202 the true depth is about 8 to 9%.

## Inferred
- **TIC 73630660.** The visible star is orbited by a pair of red dwarfs that eclipse each other. Their combined mass is about 1.03 solar masses, with only 8% of the light. The pull of the visible star shifts the eclipse times.
- **TIC 178148775.** The same picture: about 1.15 solar masses with about 10% of the light. The two minima are 1.0% and 0.9% deep and half an orbit apart (Kostov et al. 2025), so the inner pair takes 3.7367 d, not 1.8684 d.
- **TIC 4933150.** Gaia gives 0.35 and 0.41 solar masses for the outer orbit. The times shift by up to 15 minutes, more than light travel time alone explains.
- **TIC 30738202.** A dark companion would have about 45 Jupiter masses. The star is 0.7 to 0.8 mag too bright for its colour, which speaks for two similar red dwarfs and a grazing eclipse. Both remain possible.

## Confidence
Judgment calls, not computed probabilities.
- **Eclipses and orbits are real:** high for all four.
- **Triple systems:** high for three.
- **Brown dwarf in TIC 30738202:** possible, not more.

## Left out
- TIC 172733960 and TIC 33935195, planet candidates in tight star pairs where TESS cannot tell which star is eclipsed.
- Four long-period eclipsing pairs and candidates with fewer supporting data.

## Open questions
- **TIC 30738202:** a few radial velocities would decide. About 3 km/s means a brown dwarf, well above 10 km/s a star.
- **TIC 73630660:** its eclipse times are changing fast at the end of 2026, so new times now are most useful.
- **TIC 4933150** needs a dynamical model of three bodies.

## Reproduce
- `python3 findings/code/hidden-companions-eclipses-hendrik/analyze.py` prints the range of the timing shifts.
- `python3 findings/code/hidden-companions-eclipses-hendrik/eclipse_fit.py findings/code/hidden-companions-eclipses-hendrik/eclipse_lightcurves.csv` measures all mid-times again (needs numpy and scipy).

## Corrections
- 2026-12-29: the eclipses of TIC 178148775 were already published by Kostov et al. 2025 (ApJS 279, 50, table 3) with a period of 3.736736 d. Our 1.8683893 d is half of that. The outer orbit and the reading as a triple system are unchanged.
