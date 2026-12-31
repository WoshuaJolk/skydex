---
id: hd-141937-companion-brown-dwarf-tilt
name: "HD 141937's Companion Is a Brown Dwarf on a Nearly Face-on Orbit"
short_description: "Gaia positions and star speeds together give 43 Jupiter masses where a 2026 paper gave 11"
claim: "The companion of the Sun-like star HD 141937 was given 11.3 +/- 0.5 Jupiter masses on an edge-on orbit in 2026 (arXiv:2601.09401). One orbit fitted to 111 published velocities and the Gaia DR4 positions on 70 visits is tilted 15.3 deg (14.8 to 15.8, 99.7 percent range) and gives 43 Jupiter masses (39 to 46, with the star between 0.95 and 1.11 suns), which makes the companion a brown dwarf. Holding the orbit edge-on raises chi-square from 140 to 8996 for 181 measurements."
claim_type: audit
kind: literature-correction
uat:
  - "Brown dwarfs"
  - "Astrometric binary stars"
  - "Orbit determination"
moving: false
coords:
  ra_deg: 238.073616
  dec_deg: -18.435959
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "HD 141937"
  - "HD 141937 b"
  - "HIP 77740"
  - "Gaia DR4 6248534171318085376"
  - "Piccinini et al. 2026 (arXiv:2601.09401)"
  - "Udry et al. 2002 (arXiv:astro-ph/0202458)"
summary_rows:
  - label: "Tilt of the orbit"
    value: "15.3 deg (14.8 to 15.8)"
    dim: "published 90.0 +/- 6.8; 0 deg is face-on"
  - label: "Companion's mass"
    value: "43 Jupiter masses (39 to 46)"
    dim: "published 11.3 +/- 0.5"
  - label: "Orbital period"
    value: "662.4 d"
    dim: "eccentricity 0.461, star's speed 279.6 m/s"
  - label: "Fit quality"
    value: "chi-square 140 for 181 measurements"
    dim: "8996 if the orbit is held edge-on"
reproduce:
  command: "python3 findings/code/hd-141937-companion-brown-dwarf-tilt/check_hd141937.py"
  files:
    - path: findings/code/hd-141937-companion-brown-dwarf-tilt/size_and_tilt.csv
      label: The numbers in the chart
    - path: findings/code/hd-141937-companion-brown-dwarf-tilt/check_hd141937.py
      label: "Orbit fit, tilt scan and tests (Python with numpy and scipy, under a minute)"
    - path: findings/code/hd-141937-companion-brown-dwarf-tilt/gaia_visits.csv
      label: "Gaia DR4 position for each of 70 visits"
    - path: findings/code/hd-141937-companion-brown-dwarf-tilt/velocities.csv
      label: "111 published velocities (CORALIE and HIRES)"
    - path: findings/code/hd-141937-companion-brown-dwarf-tilt/make_inputs.py
      label: "How the two tables were made from the raw downloads"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); CORALIE velocities of Udry et al. 2002 and HIRES velocities of Butler et al. 2017 (VizieR)."
credit:
  observed_by: "ESA Gaia; the CORALIE and HIRES velocity teams"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper list for HD 141937 (mirror simbad.idia.ac.za), 2026-12-31"
    - "Text of arXiv:astro-ph/0202458, 2009.14164, 2411.06705, 2601.09401 and 2612.15775, 2026-12-31"
    - "Text of the Gaia DR4 orbit papers arXiv:2611.31419, 2612.06266, 2612.15394, 2612.10883, 2612.06296, 2612.06171 and 2612.15481 by star name, 2026-12-31"
    - "Gaia DR4 tables nss_two_body_orbit, nss_masses and rv_constrained_single_systems, 2026-12-31"
    - "Skydex repository and Zenodo by star name and Gaia number, 2026-12-31"
  result: "That Gaia DR4 implies a brown dwarf here is already public. Gaia DR4 lists tilts of 22 and 25 deg and a mass of at least 41 Jupiter masses. Sean Russell (Zenodo 10.5281/zenodo.25017552, 2026-12-09) gave 41 to 44 Jupiter masses from the DR4 orbit and noted that its size does not match the star's speed at the listed tilt. A test table in the Skydex entry hd-22781-b-and-six-gaia-dr4-true-masses (Siam Siraji, 2026-12-14) already contains a tilt of 15.3 deg and 44.2 Jupiter masses for this star, with the velocity orbit held at its published values. Our own entry six-published-orbit-tilts-against-gaia-dr4 named this star among those whose published tilt disagrees with DR4 (9.6 sigma) and made no claim on it. What is added here is a joint fit to the velocities themselves, the test of the published edge-on orbit, and the reason for the mismatch. No text found that compares the 2026 edge-on orbit with Gaia DR4."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-141937-companion-brown-dwarf-tilt/size_and_tilt.csv", "x": "tilt_deg", "y": ["joint_fit_mas", "listed_or_published_mas"], "line": ["size_required_mas"], "log": "y"}
    mode: "scatter"
    x_label: "Tilt of the orbit (degrees, 0 is face-on)"
    y_label: "Speeds and Gaia positions together (this work)"
    y_log: true
    series:
      - label: "Speeds and Gaia positions together (this work)"
        style: points
        points:
          [[15.27, 1.702]]
      - label: "Gaia DR4 tables (22 and 25 deg) and the 2026 paper (90 deg)"
        style: points
        points:
          [[22, 1.724], [24.8, 1.734], [90, 0.448]]
      - label: "Size the star's speed requires"
        style: line
        points:
          [[10, 2.5807], [11, 2.3486], [12, 2.1554], [13, 1.9921], [14, 1.8524], [15, 1.7315], [16, 1.6258], [17, 1.5328],
           [18, 1.4502], [20, 1.3103], [22, 1.1963], [25, 1.0604], [28, 0.9545], [32, 0.8457], [37, 0.7446], [43, 0.6571],
           [50, 0.585], [58, 0.5284], [67, 0.4868], [78, 0.4581], [90, 0.4481]]
---

## Plain-language summary
HD 141937 is a star much like the Sun with a companion that circles it every 1.8 years. The star's changing speed shows only part of the companion's pull, and how much depends on how the orbit is tilted. A paper from 2026 took the orbit to be edge-on, which makes the companion a giant planet. Gaia saw the star itself swing back and forth by almost four times what that orbit allows. We see the orbit from nearly above, and the companion is a brown dwarf, an object between a planet and a star.

## Introduction
Udry and co-workers (2002, arXiv:astro-ph/0202458) found the companion from the star's speed and gave a minimum mass of 9.7 Jupiter masses. Published values for the true mass disagree. Kiefer and co-workers (2021, arXiv:2009.14164) obtained 27.4 Jupiter masses at a tilt of 20.5 deg from the scatter of the Gaia DR1 positions. Wallace and co-workers (2025, arXiv:2411.06705) obtained 23.5 at 153 deg from the scatter in Gaia DR3. Piccinini and co-workers (2026, arXiv:2601.09401) combined velocities with the change in motion between Hipparcos and Gaia and obtained an edge-on orbit, 90.0 +/- 6.8 deg, and 11.3 +/- 0.5 Jupiter masses. They call the companion likely a planet, add that their data do not firmly fix its mass, and name Gaia DR4 as the test.

## Methods
We used 81 CORALIE and 30 HIRES velocities and averaged the Gaia DR4 positions within each of 70 visits. One orbit was fitted to both. The velocities give the period, the shape and the star's speed, and these fix how large the star's orbit must look at each tilt. Gaia measures that size. The free quantities were the orbit, the star's position, motion and parallax, and one velocity offset per instrument. The error of each visit was given a floor of 0.05 mas, and 9.6 and 7.5 m/s were added to the CORALIE and HIRES errors so that the velocities alone fit as well as expected. For the mass we took the star as 1.04 suns, the Gaia DR4 value; Udry and co-workers used 1.1.

## Results
The joint fit has chi-square 140 for 181 measurements. The period is 662.4 d, the eccentricity 0.461, the star's speed 279.6 m/s and the parallax 29.66 mas. The star's orbit measures 1.70 mas on the sky. An edge-on orbit with this speed would measure 0.45 mas.

The tilt is 15.3 deg. Chi-square rises by 9 at 14.75 and by 7 at 15.75 deg. It rises by 561 at 20.5 deg, 9794 at 153 deg and 8856 at 90 deg. The last orbit fails for its size, so the error quoted for the published tilt does not help: at 60 deg the rise is still 6493.

The mass is 42.6 Jupiter masses for a star of 1.04 suns, 40.1 for 0.95 and 44.4 for 1.11.

The result is stable. Odd and even visits give 15.4 and 15.1 deg, the first 40 and last 35 visits give 15.5 and 15.2, and each velocity set alone gives 15.0 and 15.2. Doubling the position errors or the velocity errors changes the tilt by 0.01 deg. In 40 made-up data sets with a true tilt of 15.3 deg the fit returned 15.2 on average with a scatter of 0.14.

## Discussion
Gaia DR4 itself lists tilts of 21.9 +/- 2.8 deg from the positions alone and 24.8 deg from a fit that used the 2002 velocities. With the orbit size it measured, those tilts would require the star to move at about 400 to 450 m/s, well above the 280 m/s observed. When an orbit is seen from nearly above, positions alone fix its size well and its tilt poorly, and the speed settles the tilt. Our own fit to the positions alone gives 20.6 deg and nearly the same mass, 43.4 Jupiter masses. The mass therefore hardly depends on this difference.

The 2026 paper also used 26 velocities from HARPS, which we did not have. Its speed for the star, 278.4 +/- 2.2 m/s, agrees with ours, so the disagreement comes from the tilt. We have not repeated its Hipparcos-Gaia analysis and do not know why it favored an edge-on orbit. The velocities end in 2014 and the Gaia positions begin later, so the two sets do not overlap; the fit assumes that the same single orbit holds throughout. HD 141937 is bright (G = 7.1), and Gaia's errors are less well known for bright stars than for faint ones.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
