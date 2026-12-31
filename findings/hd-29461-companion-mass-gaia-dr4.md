---
id: hd-29461-companion-mass-gaia-dr4
name: "Gaia Supports a 2025 Mass for the Companion of HD 29461"
short_description: "Gaia positions agree with the 0.19 solar masses found in 2025, not with 0.09 or 0.12 from earlier papers"
claim: "Gaia DR4 positions of HD 29461 give an orbit tilted by 151.8 +/- 1.1 deg, and 150.3 +/- 0.2 when fitted together with the published speed orbit. Xiao et al. gave a tilt of 50.3 or 129.7 deg. For a star of 1.06 solar masses the unseen companion has 0.20 solar masses (0.19 to 0.21 across methods), not 0.121 (Xiao et al. 2023) or 0.089 (Feng et al. 2022). An et al. 2025 had already found 0.190 +/- 0.014 and a tilt of 150.9 deg from speeds and Hipparcos-Gaia motions; the Gaia DR4 positions agree."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "G dwarf stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 69.7393
  dec_deg: 14.105466
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "HD 29461"
  - "HIP 21654"
  - "Gaia DR4 3309170875916905856"
  - "Xiao et al. 2023 (arXiv:2303.12409)"
  - "An et al. 2025 (arXiv:2508.08374)"
summary_rows:
  - label: "Orbit's tilt"
    value: "150.3 +/- 0.2 deg"
    dim: "with the published speeds; 151.8 +/- 1.1 from positions alone; Gaia DR4 lists 152.9 +/- 1.3"
  - label: "Tilts published before"
    value: "150.9 deg; 50.3 or 129.7 deg"
    dim: "An et al. 2025; Xiao et al. 2023, who did not tell the two mirror images apart"
  - label: "Companion's mass"
    value: "0.19 to 0.21 solar masses"
    dim: "star of 1.06 solar masses; 0.195 from positions and speeds together"
  - label: "Masses published before"
    value: "0.190, 0.121 and 0.089 solar masses"
    dim: "An et al. 2025; Xiao et al. 2023; Feng et al. 2022"
  - label: "Orbital period"
    value: "10.22 yr"
    dim: "Xiao et al. 2023, from speeds; Gaia covers half of it"
viewer_data:
  plot:
    mode: scatter
    x_label: "Mass of the star (solar masses)"
    y_label: "Mass of the companion (solar masses)"
    series:
      - label: "Gaia DR4 tilt"
        color: "#2563eb"
        style: line
        points: [[0.8, 0.173], [0.831, 0.178], [0.862, 0.182], [0.894, 0.186], [0.925, 0.19], [0.956, 0.194], [0.988, 0.198], [1.019, 0.202], [1.05, 0.205], [1.081, 0.209], [1.112, 0.213], [1.144, 0.217], [1.175, 0.22], [1.206, 0.224], [1.238, 0.228], [1.269, 0.231], [1.3, 0.235]]
      - label: "tilt of 50.3 or 129.7 deg"
        color: "#9ca3af"
        style: line
        points: [[0.8, 0.101], [0.831, 0.104], [0.862, 0.106], [0.894, 0.109], [0.925, 0.111], [0.956, 0.113], [0.988, 0.116], [1.019, 0.118], [1.05, 0.12], [1.081, 0.123], [1.112, 0.125], [1.144, 0.127], [1.175, 0.129], [1.206, 0.132], [1.238, 0.134], [1.269, 0.136], [1.3, 0.138]]
      - label: "published 2023"
        color: "#a855f7"
        points: [[1.06, 0.1211]]
      - label: "published 2025"
        color: "#ea580c"
        points: [[1.081, 0.19]]
reproduce:
  command: "python3 findings/code/hd-29461-companion-mass-gaia-dr4/check_hd29461.py"
  files:
    - path: findings/code/hd-29461-companion-mass-gaia-dr4/check_hd29461.py
      label: "Orbit, fixed-tilt fits and companion's mass (Python with numpy, under a minute)"
    - path: findings/code/hd-29461-companion-mass-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 87 visits"
    - path: findings/code/hd-29461-companion-mass-gaia-dr4/joint_fit.py
      label: "Gaia positions and published speeds fitted together (Python with numpy, under a minute)"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive). The published period, masses and tilt are entered in the script as constants."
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
    - "arXiv (abstract search) and Zenodo by star name, 2026-12-30"
    - "Local copy of Skydex findings, text and data tables, by name and Gaia number, 2026-12-31 02:41 UTC; titles of later commits to 03:49 UTC"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
  result: "The mass is not new. An et al. 2025 (ApJS 280, 61, arXiv:2508.08374, Table 6) had found 0.190 +/- 0.014 solar masses and a tilt of 150.9 deg. The first version of this entry missed that paper. Gaia DR4 itself tabulates an orbit with this tilt and a companion of 0.21 solar masses beside a star of 1.04. No earlier fit to the individual Gaia DR4 positions of this star found. Gaia DR3 listed only an orbit from speeds with a wrong period of 984 d."
reported_to: "not yet"
---

## Plain-language summary
HD 29461 is a star much like the Sun with a faint companion that takes ten years to go around. Papers of 2022 and 2023 gave the companion 0.09 and 0.12 times the mass of the Sun, and one of 2025 gave 0.19. Gaia has now followed half of the orbit, including the fast part near closest approach. The orbit is closer to face-on than the two earlier papers found. The companion has about 0.2 solar masses, in agreement with the 2025 paper.

## Introduction
The speed of HD 29461 changes with a period of about ten years, which gives the companion at least 0.09 solar masses. The true mass depends on the tilt of the orbit. Xiao et al. (2023, arXiv:2303.12409) combined speeds with the average motions from Hipparcos and Gaia. They found a tilt of 50.3 degrees, or its mirror image of 129.7, and 126.9 Jupiter masses. Feng et al. (2022, arXiv:2208.12720) found 93.0 Jupiter masses. Xiao et al. listed the star among four clear disagreements between the two studies. An et al. (2025, ApJS 280, 61, arXiv:2508.08374) fitted speeds together with Hipparcos and Gaia motions. They found a tilt of 150.9 (+1.9, -2.1) degrees and a companion of 0.190 +/- 0.014 solar masses beside a star of 1.081. Gaia's individual positions had not been released.

## Methods
We fitted a position, a motion, a parallax and an orbit to 87 Gaia DR4 visits spread over 1,820 days. We did not use Gaia's own solution. An extra error of 0.030 mas was added to bring chi-square to the number of degrees of freedom. We then held the period and eccentricity at the published values, because Gaia covers only half of the orbit. We also held the tilt at 50.3 and at 129.7 degrees with everything else free.

The mass follows in two ways. One uses the published minimum mass with our tilt. The other uses the size of the orbit on the sky and the parallax.

We also fitted the positions together with the published speed orbit, letting its period, shape, timing and size move only within their errors. Its size comes from the published minimum mass, not from the speeds themselves.

## Results
With everything free the period is 3,537 days, the eccentricity 0.60, the size 16.8 +/- 0.6 mas and the tilt 151.8 +/- 1.1 degrees. With the published period of 10.22 years and eccentricity of 0.614 the size is 17.6 mas and the tilt 150.8 degrees, and chi-square rises by only 1.4. The tilt therefore does not depend on the unfinished orbit.

With the tilt held at 50.3 degrees chi-square rises by 86,000, and at 129.7 degrees by 1,560. The published speeds call for an orbit of 11.5 mas at those tilts and 18.6 mas at ours. Gaia measures 17 to 18.

For a star of 1.06 solar masses the companion has 0.207 +/- 0.009 solar masses from the tilt and 0.192 from the size.

Fitted together with the speed orbit, the positions give a period of 3,733 days, a size of 17.7 mas, a tilt of 150.3 +/- 0.2 degrees and a companion of 0.195 solar masses. Chi-square rises by 5.6 for five added values. The tilts of 50.3 and 129.7 degrees raise it by 137,000 and 12,000.

## Discussion
The first two masses differ by 7 percent because Gaia alone cannot fix the period. The speeds do, and the combined mass is close to the one from the size. Both agree with the 0.190 +/- 0.014 of An et al., whose tilt differs from our combined value by 0.6 degrees. The Gaia positions add a separate measurement of that tilt, with a smaller error. Gaia DR4's own table of masses gives the companion 0.21 (0.18 to 0.24) solar masses beside a star of 1.04.

Xiao et al. put their disagreement with Feng et al. down to the quality and time span of the speed data. The result concerns this star only.

Correction, 2026-12-31: the first version of this entry presented the higher mass as new and did not cite An et al. 2025.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
