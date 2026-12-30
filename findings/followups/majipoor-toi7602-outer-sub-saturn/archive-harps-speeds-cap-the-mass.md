---
parent: majipoor-toi7602-outer-sub-saturn
id: archive-harps-speeds-cap-the-mass
title: "TOI-7602: 35 public HARPS speeds show the outer object has the mass of a planet"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry asks for precise speeds. 35 HARPS spectra are already public. They cap the outer object below a Jupiter mass at all 18 periods, and near 75 Earths at 106 to 148 days. The transit lasts 8.2 hours, not 9.3, which favors 53 to 106 days."
reproduce:
  command: cd findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/run.sh
      label: "Runs every test"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/lst.sh
      label: "Lists the public spectra"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/sp.csv
      label: "The list"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/anc.sh
      label: "Gets one HARPS pipeline package"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/mast.py
      label: "Lists the TESS light curves"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/mast.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/spd.py
      label: "Reads the HARPS speeds"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/spd.csv
      label: "The 35 speeds"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/spd.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/lcs.py
      label: "Dips at every period, inner planet"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/lcs.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/gls.py
      label: "Period search in the speeds"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/gls.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/wob.py
      label: "Wobble at every allowed period"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/wob.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/ctl.py
      label: "Controls"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/c_ecc.txt
      label: "Orbits that are not round"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/c_plant.txt
      label: "Planted planets"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/c_phase.txt
      label: "Wrong transit times"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/c_fap.txt
      label: "Other periods"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/dur.py
      label: "Length of each transit"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/dur.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/shape.py
      label: "Shape of the transit"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/shp2.py
      label: "Weight of each period"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/shape.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/pts.py
      label: "Points of the plot, next transits"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/pts.txt
      label: "Its output"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/pts_round.csv
      label: "Mass limit, round orbit"
    - path: findings/followups/majipoor-toi7602-outer-sub-saturn/code/archive-harps-speeds-cap-the-mass/pts_ecc.csv
      label: "Mass limit, worst orbit"
  data_inputs: "Public HARPS spectra of programme 112.261U with their pipeline speeds (ESO archive); TESS QLP and SPOC light curves of sectors 6, 7, 33, 34, 61, 87 and 88 (MAST)"
plot:
  mode: scatter
  x_label: "Period, days"
  y_label: "Largest mass allowed (3 sigma), Earths"
  series:
    - label: "Round orbit"
      color: "#2855A7"
      style: points
      points:
        - [41.062, 51.2]
        - [43.478, 49.4]
        - [46.195, 52.1]
        - [49.275, 51.9]
        - [52.794, 87.3]
        - [56.856, 54.1]
        - [61.594, 83.4]
        - [67.193, 56.1]
        - [73.912, 91.2]
        - [82.125, 64.7]
        - [92.39, 89.9]
        - [105.589, 73.7]
        - [123.187, 76.2]
        - [147.825, 72.8]
        - [184.781, 77.4]
        - [246.374, 81.9]
        - [369.561, 106.3]
        - [739.123, 217.6]
    - label: "Worst orbit, eccentricity up to 0.6"
      color: "#C2410C"
      style: points
      points:
        - [41.062, 54.0]
        - [43.478, 54.4]
        - [46.195, 62.9]
        - [49.275, 76.7]
        - [52.794, 91.9]
        - [56.856, 88.9]
        - [61.594, 162.3]
        - [67.193, 78.1]
        - [73.912, 115.0]
        - [82.125, 75.4]
        - [92.39, 106.7]
        - [105.589, 95.4]
        - [123.187, 166.9]
        - [147.825, 156.1]
        - [184.781, 167.7]
        - [246.374, 183.3]
        - [369.561, 198.6]
        - [739.123, 280.0]
evidence:
  - label: "Public HARPS spectra, November 2023 to March 2025"
    value: "35; the entry mentions none"
  - label: "Mass limit, round orbit, 3 sigma"
    value: "49 to 106 Earths at 41 to 370 days; 218 at 739 days"
  - label: "Worst limit, eccentricity up to 0.6"
    value: "199 Earths, or 280 at 739 days (Jupiter: 318)"
  - label: "Allowed periods"
    value: "the same 18 as the entry, 41 to 739 days"
  - label: "Length of the transit"
    value: "8.0 to 8.4 hours (entry 9.27)"
  - label: "Weight of 53 to 106 days"
    value: "72%; the 106 to 148 days of the entry get 12 to 16%"
  - label: "Inner planet, wobble"
    value: "5.9 ± 2.0 m/s, about 22 ± 8 Earths; a hint, not a detection"
---

## Findings

**The outer object of TOI-7602 has the mass of a planet at every allowed period.** The entry leaves this open and asks for precise speeds. These speeds already exist: the ESO archive holds 35 public HARPS spectra of this star, taken from November 2023 to March 2025 (programme 112.261U). The entry does not mention them, and we found no paper that uses them. We thank the team that took them.

**1. The transits hold.** We see the dips of 2018, 2021 and 2025 at the times of the entry, within 7 minutes, and the end of the one in 2023. We also checked each possible period against all seven TESS sectors. The same 18 periods as in the entry are left, from 41.06 to 739.12 days. All shorter ones down to 18.5 days, where our check stopped, are excluded. The radius is 5.7 ± 0.1 Earths, for the star radius of the TESS catalog.

**2. The mass.** The transits tell us when the object stands in front of the star. For a round orbit this fixes the wobble in time, and only its size is free. No period shows a clear wobble. The best is 2.4 sigma, at 61.6 days.

| Period (days) | Wobble (m/s) | Mass limit, round orbit (Earths) | Worst limit, eccentricity up to 0.6 |
|---|---|---|---|
| 41.1–49.3 (four periods) | −4.6 to 0.8, each ± 2.5 to 2.8 | 49–52 | 77 |
| 52.8 | 5.3 ± 2.5 | 87 | 92 |
| 56.9 | 0.5 ± 2.5 | 54 | 89 |
| 61.6 | 5.1 ± 2.2 | 83 | 162 |
| 67.2 | −1.1 ± 2.7 | 56 | 78 |
| 73.9 | 4.2 ± 2.6 | 91 | 115 |
| 82.1 | −1.1 ± 2.9 | 65 | 75 |
| 92.4 | 2.5 ± 2.9 | 90 | 107 |
| **105.6–147.8 (three periods, favored by the entry)** | **−0.4 to 0.4, each ± 2.6 to 3.0** | **73–76** | **167** |
| 184.8–369.6 (three periods) | −3.0 to −0.8, each ± 2.5 to 2.8 | 77–106 | 199 |
| 739.1 | −1.9 ± 4.6 | 218 | 280 |

The limits are 3 sigma. Saturn has 95 Earth masses and Jupiter 318. So a star or a brown dwarf in orbit around this star cannot make these dips. At most periods the object is lighter than Saturn.

**3. The transit is shorter than the entry says.** We measure 8.0 to 8.4 hours, and the entry has 9.27. The thesis of F. Hawthorn, who found the first two dips, has 9.1. We fitted each of the three full transits alone, with three baselines, three time windows and light curves from two pipelines. The unflattened light curves give 7.9 to 8.7 hours, and nearly all lie between 8.0 and 8.4. The means per hour show the same: the light is low in eight hourly bins, and back up in the next.

This changes which period is likely. A planet on a wider orbit moves more slowly and takes longer to cross.

| Period (days) | Weight with our 8.1 to 8.35 hours | Weight with 9.3 hours |
|---|---|---|
| 41–49 | 16–19% | 11% |
| **53–106** | **72%** | 59% |
| 123–148 | 6–8% | 21% |
| 185–739 | 3–4% | 9% |

These weights allow for eccentric orbits, as usual for known planets, and for the chance to see a transit. The three periods that the entry favors (105.6, 123.2 and 147.8 days) get 12 to 16% together.

**4. A hint of the inner planet.** At 10.298 days, with the phase fixed by its transits, we get a wobble of 5.9 ± 2.0 m/s (2.9 sigma). This is about 22 ± 8 Earth masses. Wrong periods between 8 and 13 days with random transit times do as well in 0.5% of 400 tries. We call this a hint. The best phase is 0.9 days away from the right one.

## Controls

- **Planted planets.** We added a planet to the real speeds at each period, with 12 wrong transit times. One of 100 Earths is always above 3 sigma at 41 to 148 days, and one of 50 Earths in 39% of cases at 41 to 92 days. For 185 to 370 days, 100 Earths are seen in 53% of cases.
- **Wrong transit times.** With 400 wrong times for the outer object, 13% give a signal as good as the best real one. So the 2.4 sigma at 61.6 days is what luck gives.
- **Noise.** The speeds scatter by about 10 m/s, but their errors are 2.2 m/s. We put this into the test as noise that lasts for days. With simple noise the limits are 4 to 17% lower.
- **A slow drift.** With a free slope, no wobble rises above 2.4 sigma. The slope itself is −5 ± 4 m/s per year, so there is no sign of a massive body further out.
- **Other periods.** After removing the inner planet, the best other period is 1.79 days. Shuffled speeds do as well in 14% of 400 tries. So the source of the 10 m/s is not known.

## Limits

- The speeds show that nothing heavy orbits this star. They cannot exclude that the dips come from a very close background star. The entry limits this with TESS pixels and Gaia.
- We left out two spectra with weak signal. We used the speeds of the HARPS pipeline with its mask for a G2 star. The star is a little hotter.
- The star has 1.16 solar masses and 1.085 solar radii in our tests, as in the entry. For the weights we allowed 15% error in its density. A larger star would favor longer periods.
- The worst limits use eccentricities up to 0.6. More extreme orbits were not tested.

## Next steps

- **Watch the transit of 5 February 2027, 09:24 UTC.** It comes at every allowed period. It lasts about 8.2 hours, so it starts near 05:18 and ends near 13:30, about half an hour later and earlier than in the entry.
- **Then look for the next one.** That date gives the period. The likely ones come in spring, when the star can still be seen in the evening:

| Period (days) | First transit after 5 February 2027 (UTC) |
|---|---|
| 52.79 | 30 March, 04:29 |
| 56.86 | 3 April, 05:57 |
| 61.59 | 7 April, 23:40 |
| 67.19 | 13 April, 14:03 |
| 73.91 | 20 April, 07:19 |
| 82.12 | 28 April, 12:25 |
| 92.39 | 8 May, 18:47 |
| 105.59 | 21 May, 23:33 |

- **More speeds only help with the noise solved.** A planet of 25 Earths at 74 days makes a wobble of about 3.5 m/s, and the star itself scatters by 10.
