---
id: tyc-3997-1056-1-circumbinary
name: "TYC 3997-1056-1, planet candidate around both stars"
short_description: "Possible planet of two Jupiter masses around both stars of a close red-dwarf pair, from Gaia positions"
claim: "The close pair TYC 3997-1056-1 (two red dwarf stars, 23.9-day orbit) makes a second, slower wobble of 73 microarcseconds every 989 days (68% range 957 to 1029) in the positions Gaia measured on 90 visits. The simplest explanation is a planet of 2.0 (1.7 to 2.4) Jupiter masses that circles both stars at 2.0 au. Only Gaia has seen it, and it is not confirmed."
claim_type: candidate detection
kind: exoplanet-candidate
uat:
- Astrometry
- Exoplanets
- M dwarf stars
- Binary stars
moving: false
discoverer: "Nickolas Oberg (@obergnick)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 344.057445
  dec_deg: 59.319625
  epoch_mjd: null
identifiers:
- TYC 3997-1056-1
- TIC 367763409
- 2MASS J22561349+5919087
- Gaia DR4 2013517334513395072
- WDS J22562+5919 A
summary_rows:
- label: period
  value: "989 d"
  dim: "68% range 957 to 1029 d"
- label: mass
  value: "about 2.0 Jupiter masses"
  dim: "68% range 1.7 to 2.4, if the body gives no light"
- label: distance from the pair
  value: "2.0 au"
  dim: "3.0 times wider than the narrowest stable orbit"
- label: light received
  value: "0.04 of Earth's"
  dim: "a cold planet, far outside the habitable zone"
- label: evidence
  value: "90 Gaia visits over 5.4 years"
  dim: "positions only; one instrument"
- label: distance
  value: "46.6 pc (about 150 light-years)"
  dim: "Gaia DR4 parallax"
viewer_data:
  plot:
    mode: phase
    x_label: Phase of the outer orbit (P = 985 d, best fit)
    y_label: Shift of the pair (microarcseconds)
    series:
    - label: East, Gaia visits in ten parts of the orbit
      points:
      - [0.048, -5.9, 17.2]
      - [0.184, -70.5, 51.8]
      - [0.255, -60.2, 23.3]
      - [0.345, -33.4, 20.8]
      - [0.445, -29.1, 17.4]
      - [0.555, -0.2, 18.3]
      - [0.655, 33.3, 18.6]
      - [0.744, 41.7, 14.0]
      - [0.846, 54.2, 23.1]
      - [0.952, 23.9, 15.2]
    - label: North, Gaia visits in ten parts of the orbit
      points:
      - [0.048, 22.6, 13.5]
      - [0.184, 87.7, 59.7]
      - [0.255, 62.5, 21.3]
      - [0.345, 19.5, 22.4]
      - [0.445, -7.1, 14.6]
      - [0.555, -35.7, 17.2]
      - [0.655, -60.5, 16.9]
      - [0.744, -55.8, 16.5]
      - [0.846, -66.4, 19.0]
      - [0.952, 9.9, 19.5]
    - label: Best orbit, east
      points:
      - [0.000, 8.0]
      - [0.025, -0.8]
      - [0.050, -9.7]
      - [0.075, -18.2]
      - [0.100, -26.0]
      - [0.125, -33.0]
      - [0.150, -38.9]
      - [0.175, -43.7]
      - [0.200, -47.2]
      - [0.225, -49.5]
      - [0.250, -50.6]
      - [0.275, -50.5]
      - [0.300, -49.2]
      - [0.325, -46.9]
      - [0.350, -43.7]
      - [0.375, -39.6]
      - [0.400, -34.8]
      - [0.425, -29.4]
      - [0.450, -23.4]
      - [0.475, -17.1]
      - [0.500, -10.4]
      - [0.525, -3.6]
      - [0.550, 3.3]
      - [0.575, 10.1]
      - [0.600, 16.7]
      - [0.625, 23.1]
      - [0.650, 29.0]
      - [0.675, 34.4]
      - [0.700, 39.0]
      - [0.725, 42.9]
      - [0.750, 45.8]
      - [0.775, 47.6]
      - [0.800, 48.3]
      - [0.825, 47.6]
      - [0.850, 45.6]
      - [0.875, 42.3]
      - [0.900, 37.6]
      - [0.925, 31.6]
      - [0.950, 24.6]
      - [0.975, 16.6]
      - [1.000, 8.0]
    - label: Best orbit, north
      points:
      - [0.000, 18.9]
      - [0.025, 29.2]
      - [0.050, 38.5]
      - [0.075, 46.3]
      - [0.100, 52.6]
      - [0.125, 57.1]
      - [0.150, 59.7]
      - [0.175, 60.6]
      - [0.200, 59.8]
      - [0.225, 57.4]
      - [0.250, 53.5]
      - [0.275, 48.4]
      - [0.300, 42.2]
      - [0.325, 35.2]
      - [0.350, 27.4]
      - [0.375, 19.1]
      - [0.400, 10.4]
      - [0.425, 1.6]
      - [0.450, -7.3]
      - [0.475, -16.0]
      - [0.500, -24.5]
      - [0.525, -32.6]
      - [0.550, -40.1]
      - [0.575, -46.9]
      - [0.600, -52.8]
      - [0.625, -57.9]
      - [0.650, -61.8]
      - [0.675, -64.6]
      - [0.700, -66.0]
      - [0.725, -66.1]
      - [0.750, -64.7]
      - [0.775, -61.8]
      - [0.800, -57.4]
      - [0.825, -51.4]
      - [0.850, -44.0]
      - [0.875, -35.3]
      - [0.900, -25.4]
      - [0.925, -14.7]
      - [0.950, -3.5]
      - [0.975, 7.8]
      - [1.000, 18.9]
reproduce:
  command: python3 findings/code/tyc-3997-1056-1-circumbinary/analyze.py
  files:
  - path: findings/code/tyc-3997-1056-1-circumbinary/analyze.py
    label: Rebuilds every number about this star from the files below (not the counts for the whole search)
  - path: findings/code/tyc-3997-1056-1-circumbinary/gaia_positions.csv
    label: Gaia's position readings of the star, one per detector strip and visit
  - path: findings/code/tyc-3997-1056-1-circumbinary/gaia_speeds.csv
    label: Gaia's speeds of the brighter star, visit by visit
  - path: findings/code/tyc-3997-1056-1-circumbinary/neighbours.csv
    label: The same positions, averaged per visit, for 36 ordinary stars nearby
  - path: findings/code/tyc-3997-1056-1-circumbinary/star.json
    label: Inner orbit from Gaia DR4 and the adopted masses
  - path: findings/code/tyc-3997-1056-1-circumbinary/outer_orbit.csv
    label: Points and model of the graph
  - path: findings/code/tyc-3997-1056-1-circumbinary/results.json
    label: Fitted values and ranges
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry and epoch radial velocities, and the DR4 table nss_two_body_orbit (ESA Gaia archive)"
credit:
  observed_by: "ESA Gaia mission"
  measured_by: Nickolas Oberg with an AI-assisted search pipeline (Claude Code)
  found_by: Nickolas Oberg
data:
  survey: "Gaia"
  release: "Gaia DR4, public per-visit data"
  usage_rules: "Public ESA data. Credit: ESA/Gaia/DPAC"
known_check:
  date: "2026-12-27"
  sources:
  - Gaia DR4 tables of two-body orbits, planet candidates, two-companion systems and accelerating stars
  - Gaia DR4 planet paper (arXiv:2612.15775)
  - NASA Exoplanet Archive, TOI and community TOI lists
  - SkyDex, all reports and open pull requests
  - Zenodo, by star name
  - Papers that name the star, through OpenAlex
  - Washington Double Star Catalog and Multiple Star Catalog
  - AAVSO VSX
  - Web search
  result: "The inner 24-day pair is known from Gaia (DR3 and DR4) and is in the Multiple Star Catalog. No outer body is listed anywhere. VSX lists the star as a rotation variable. SIMBAD could not be checked because of an outage, and the full texts in ADS were not searched."
reported_to: "not yet"
---

## Plain-language summary
TYC 3997-1056-1 is a pair of red dwarf stars that circle each other every 23.9 days. The Gaia spacecraft measured where they stand on the sky 90 times in five years. Besides their own dance, the two make a slower loop together, about once in 2.7 years, as if a cold planet of about 2 Jupiter masses circles them both.

## Introduction
Gaia's fourth data release gives orbits for many close pairs of stars and, for the first time, the position of each visit. Baycroft, Triaud and Sahlmann (arXiv:2603.02198) predicted that this can reveal planets around both stars. The release itself lists dozens of such candidates; this one is not among them. We searched 23,997 pairs for an outer orbit the release does not list. They were chosen for the best chance of a new planet among pairs with an inner period below 300 days, brighter than G = 13.2 and nearer than about 450 pc. A fainter red dwarf moves along with the pair about 7,100 au away (Kervella et al. 2022), so this is a planet candidate in a triple system.

## Methods
We averaged the detector readings of each visit (at least three, without those more than 4 robust sigma off) and fitted place, motion, parallax and the inner orbit together. Then we looked for one more orbit at every period between the shortest stable one (190 days; Holman and Wiegert 1999) and 3,000 days. The strength of a signal, its "gain", is n ln(chi² without / with the extra orbit). The limit of 35 was set after a trial on the first 1,879 pairs, before the full search.

This signal had a gain of 57 in that search. After seeing the list we added more tests: a freer inner orbit, separate parts of the data, neighbouring stars, and a hidden second pair. We also replaced a per-star chance estimate, which was too optimistic, by the counts below. The star moved from fifth to first of the seven small signals we examined closely. The numbers below come from a second, separate analysis (analyze.py).

## Results
| Quantity | Middle value (68% range) |
|---|---|
| Period | 989 (957 to 1029) d |
| Mass | 2.0 (1.7 to 2.4) Jupiter masses |
| Distance from the pair | 2.04 (1.96 to 2.13) au |
| Eccentricity | 0.20 (0.06 to 0.45), poorly known |
| Wobble, half axis | 73 (61 to 85) µas |
| Angle between the orbits (two solutions) | 11 (5 to 18)° or 152 (144 to 158)° |
| Expected pull on the pair | 37 (30 to 45) m/s |

- **Strength.** The gain is 55; the strongest of 1,000 shuffled copies reaches 30. With a freer inner orbit it is 53. The unexplained scatter per visit drops from 35 to 18 µas.
- **Prediction.** We left out each tenth of the visits in turn. The orbit fitted to the rest predicted them better than no orbit in 8 of 10 cases, with periods of 960 to 1005 days.
- **Parts of the data.** Both telescopes show it (1.07 ± 0.16 and 0.91 ± 0.18 of the full size), and so do both halves of the visits (0.88 ± 0.17 and 1.12 ± 0.18).
- **Neighbours.** Gaia saw 36 ordinary stars of similar brightness, within one degree, in the same scans. None of the 36 shows it: their strongest gain at this period is 10, against 50 for this star in the same simple test.
- **Other causes.** A steady or changing acceleration, or an error that follows the scan direction, fits clearly worse. A third star instead of a planet would swing Gaia's speeds by about 9 km/s; they show 0.79 ± 0.36 (a planet would cause 0.04, so this is probably noise).
- **Hidden second pair.** A faint pair in the same image could imitate a planet, but its light would also shift the positions differently for each scan direction (Lindegren 2022). We see no such pattern. Beyond 0.09 arcsec an ordinary pair would be too faint to make this wobble. Closer in, it would have to lie almost in line with the star (at most 1% of directions), because the path shows no curvature.

## Discussion
This is a candidate, seen by one instrument. At periods where no stable orbit can exist, the same search still finds signals. From these we expect 0.8 false signals (at most 3.8) between 600 and 2,500 days with a gain above 46 and shifts up to 121 µas, against 11 found, so one or more of the eleven may be false. Small false signals of unknown cause also gather near 90 days; once the outer orbit is fitted, none is left here. A weaker peak in the search lies at 119 days. The mass assumes a dark planet and stars of 0.69 and 0.47 solar masses (±10%).

The decisive test is the pull on the pair: its mean speed should swing by about 37 m/s to either side over the 989 days, on top of the inner orbit. That needs a stable spectrograph. The star is on the target list of the HADES planet search with HARPS-N, with no observations listed (arXiv:1610.08698), and it was part of a flare study with CHEOPS and TESS (arXiv:2403.17065).
