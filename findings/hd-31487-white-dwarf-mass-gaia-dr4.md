---
id: hd-31487-white-dwarf-mass-gaia-dr4
name: "A Lighter White Dwarf Beside the Barium Star HD 31487"
short_description: "Gaia positions show the orbit nearly edge-on, so the partner has about 0.8 solar masses, not 1.6"
claim: "Gaia DR4 positions of the barium giant HD 31487 give a nearly edge-on orbit, tilted by 94.8 deg in our fit and 94.60 +/- 0.36 in Gaia's, not the 32.1 +/- 1.2 deg published in 2023. For a giant of 2.0 to 3.0 solar masses the unseen partner then has 0.66 to 0.85 solar masses, an ordinary white dwarf, in place of the published 1.59 +/- 0.22."
claim_type: audit
kind: literature-correction
uat:
  - "Barium stars"
  - "White dwarf stars"
  - "Astrometric binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 74.765500
  dec_deg: 51.942229
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-28"
viewer: data-plot
identifiers:
  - "HD 31487"
  - "HIP 23168"
  - "BD+51 1005"
  - "Gaia DR4 260022272200061824"
  - "Escorza and De Rosa 2023 (arXiv:2301.04232)"
summary_rows:
  - label: "Orbit's tilt"
    value: "94.60 +/- 0.36 deg"
    dim: "Gaia DR4; our own fit gives 94.8 (90 is edge-on)"
  - label: "Tilt published before"
    value: "32.1 +/- 1.2 deg"
    dim: "Escorza and De Rosa 2023"
  - label: "Partner's mass"
    value: "0.76 solar masses"
    dim: "giant of 2.5 solar masses; 0.66 to 0.85 for 2.0 to 3.0"
  - label: "Mass published before"
    value: "1.59 +/- 0.22 solar masses"
    dim: "Escorza and De Rosa 2023"
  - label: "Orbital period"
    value: "1065.3 d"
    dim: "Gaia DR4; our own fit gives 1065.4"
viewer_data:
  plot:
    mode: scatter
    x_label: "Mass of the giant (solar masses)"
    y_label: "Mass of the partner (solar masses)"
    series:
      - label: "Gaia DR4 tilt"
        color: "#2563eb"
        style: line
        points: [[1.0, 0.44], [1.1, 0.46], [1.2, 0.49], [1.3, 0.51], [1.4, 0.53], [1.5, 0.56], [1.6, 0.58], [1.7, 0.60], [1.8, 0.62], [1.9, 0.64], [2.0, 0.66], [2.1, 0.68], [2.2, 0.70], [2.3, 0.72], [2.4, 0.74], [2.5, 0.76], [2.6, 0.78], [2.7, 0.79], [2.8, 0.81], [2.9, 0.83], [3.0, 0.85], [3.1, 0.86], [3.2, 0.88], [3.3, 0.90], [3.4, 0.91], [3.5, 0.93], [3.6, 0.95], [3.7, 0.96], [3.8, 0.98], [3.9, 0.99], [4.0, 1.01]]
      - label: "tilt of 32.1 deg"
        color: "#9ca3af"
        style: line
        points: [[1.0, 1.04], [1.1, 1.09], [1.2, 1.14], [1.3, 1.19], [1.4, 1.23], [1.5, 1.28], [1.6, 1.32], [1.7, 1.36], [1.8, 1.40], [1.9, 1.44], [2.0, 1.48], [2.1, 1.52], [2.2, 1.56], [2.3, 1.60], [2.4, 1.64], [2.5, 1.67], [2.6, 1.71], [2.7, 1.75], [2.8, 1.78], [2.9, 1.82], [3.0, 1.85], [3.1, 1.88], [3.2, 1.92], [3.3, 1.95], [3.4, 1.98], [3.5, 2.02], [3.6, 2.05], [3.7, 2.08], [3.8, 2.11], [3.9, 2.14], [4.0, 2.17]]
      - label: "published 2023 (arXiv:2301.04232)"
        color: "#a855f7"
        points: [[2.5, 1.59]]
      - label: "published 2024 (arXiv:2409.16761)"
        color: "#ea580c"
        points: [[1.95, 0.73]]
reproduce:
  command: "python3 findings/code/hd-31487-white-dwarf-mass-gaia-dr4/check_hd31487.py"
  files:
    - path: findings/code/hd-31487-white-dwarf-mass-gaia-dr4/check_hd31487.py
      label: "Orbit, fixed-tilt fits, partner's mass and motion test (Python with numpy, under a minute)"
    - path: findings/code/hd-31487-white-dwarf-mass-gaia-dr4/gaia_transits.csv
      label: "Gaia DR4 position for each of 66 visits"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive). The size of the speed change and the published motions are entered in the script as constants."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "Zenodo by star name and Skydex findings by star name and Gaia number (commit 9c956ee79), 2026-12-31"
    - "arXiv and Zenodo, 2026-12-30; Crossref and GitHub, 2026-12-28"
    - "Skydex findings on GitHub, 2026-12-30"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
  result: "No earlier report found that applies the Gaia DR4 orbit to this star's partner. Gaia DR4 itself tabulates the orbit, and its table of masses gives the partner 0.53 solar masses beside a giant of 1.40. Dimoff et al. 2024 (arXiv:2409.16761) had already found a lower mass, 0.73 +/- 0.33, from speeds and an assumed range of tilts. Chen et al. 2026 (arXiv:2612.42178) fit Gaia DR4 speeds of 1,140 barium stars; this star is not among the rows printed in the paper, and we have not seen their full table."
reported_to: "not yet"
---

## Plain-language summary
HD 31487 is a red giant rich in barium. It received the barium from a partner that has since become a white dwarf. A 2023 paper gave this partner 1.59 times the mass of the Sun, above the limit of about 1.4 for a white dwarf. Gaia's new positions show that the orbit is seen almost from the side. The partner then has about 0.8 solar masses, which is normal for a white dwarf.

## Introduction
Escorza and De Rosa (2023, A&A 671, A97) combined speeds of the giant with its motions from Hipparcos and Gaia. They found a tilt of 32.1 +/- 1.2 degrees, an eccentricity of 0.135 +/- 0.019 and a partner of 1.59 +/- 0.22 solar masses. Gaia had not yet released its individual positions. The authors noted that the partner might be a close pair and left the star out of their further discussion of white dwarfs. Dimoff et al. (2024, A&A 691, A128) preferred 0.73 +/- 0.33 solar masses, but had no measured tilt.

## Methods
We fitted an orbit to 66 Gaia DR4 visits without using Gaia's own solution. We repeated the fit with the tilt held at 32.1 degrees, and at 147.9 degrees, its mirror image. The partner's mass follows from the tilt, the assumed mass of the giant and the change in its speed, for which we took Gaia's half-swing of 7.16 +/- 0.05 km/s.

We also tested the change in motion used in 2023. We kept only the 34 visits that fall inside the period covered by Gaia EDR3 and fitted a straight-line motion to them.

## Results
Our fit gives a period of 1065.4 days, an eccentricity of 0.04 and a tilt of 94.8 degrees, with a chi-square of 63 for 54 degrees of freedom. Holding the tilt at 32.1 degrees raises chi-square by about 6,300, and at 147.9 degrees by about 11,800.

The size of the orbit gives a second test. With our tilt the speeds call for an orbit of 2.82 mas on the sky, and Gaia measures 2.82. A tilt of 32.1 degrees would need 5.29. Speeds measured from the ground (Jorissen et al. 2019, A&A 626, A127) agree. Their mass function of 0.038 solar masses calls for 2.76 mas at our tilt and 5.18 at 32.1 degrees.

The partner has 0.66, 0.76 or 0.85 solar masses for a giant of 2.0, 2.5 or 3.0. The 2023 paper used 2.5 +/- 0.2. Jorissen et al. (2019, A&A 626, A127) gave the giant 3.4, but from a Gaia DR2 parallax of 3.04 mas. The DR4 parallax is 3.99 mas, which lowers the brightness they used by about 40 percent and points to a lighter giant. The partner would reach 1.4 solar masses only beside a giant of 6.8.

The straight-line fit to the 34 early visits gives a motion of -4.18 and -0.21 mas per year in right ascension and declination. Gaia EDR3 published -4.09 and -0.06. The long-term motion from our orbit is -5.62 and -3.75, close to the Hipparcos-Gaia average of -5.71 and -3.80. The new orbit thus accounts for the change in motion without another body.

## Discussion
The mass of the giant is now the main uncertainty. The mass quoted for the partner also assumes that it gives no light, which the matching orbit sizes support. We have not repeated the 2023 fit, so we cannot say why it settled on a low tilt. Its eccentricity also differs from the 0.04 found here and the 0.05 of Jorissen et al. Gaia DR4's own table of masses gives the partner 0.53 (0.52 to 0.55) solar masses beside a giant of 1.40, which is lighter than the giants considered here and agrees with our tilt.

A partner made of two stars, which the 2023 authors suggested, is no longer needed. The result concerns this star only and does not test the other masses in that paper.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
