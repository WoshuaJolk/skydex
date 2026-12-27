---
id: asteroid-pair-236777-2025-nn272
name: 'Asteroid (236777) 2007 PL10 has a faint partner on almost the same orbit, 2025 NN272'
short_description: 'Two asteroids on nearly the same orbit: 17 arcsec from each other in April 2015, 150 arcsec in July 2025'
claim: 'The main-belt asteroid (236777) 2007 PL10 and the 2 to 3 magnitudes fainter 2025 NN272 are two bodies on orbits that differ by about 2 m/s (5-95% range 1.4 to 3.1). They moved together 17.3 arcsec apart (26,000 km on the sky) in archive DECam images of 19, 21 and 22 April 2015, and were 149 to 151 arcsec apart (161,000 km) in July 2025. If they come from one body and have not lapped each other since, they parted at one of the moments, one per 4.6-year orbit, when both could be at the same place. Which one is open: 1967 to 2003 is allowed with our standard errors, 1935 to 2008 with larger ones.'
claim_type: 'measurement: two asteroids on nearly the same orbit, with archive images of the fainter one'
kind: asteroid pair
uat:
- Asteroids
- Main belt asteroids
- Asteroid dynamics
moving: true
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutouts:
  - src: findings/assets/asteroid-pair-236777-2025-nn272/april19.webp
    label: DECam VR, 5 exposures, 19 April 2015
    crosshair: [0.824, 0.218]
  - src: findings/assets/asteroid-pair-236777-2025-nn272/april21.webp
    label: DECam VR, 5 exposures, 21 April 2015
    crosshair: [0.824, 0.217]
  - src: findings/assets/asteroid-pair-236777-2025-nn272/april22.webp
    label: DECam VR, 5 exposures, 22 April 2015
    crosshair: [0.823, 0.217]
  fov_arcsec: 40
  scale_label: 40 arcsec field, asteroid (236777) at the centre
  survey: auto
  figure: findings/assets/asteroid-pair-236777-2025-nn272/figure.webp
  figure_caption: 'Top: the partner (orange marks) beside (236777) on three nights. Bottom: how well a shared position fits, once per orbit, and the speed at which the two would have parted. Pale lines before 1965 and at 2013 are cut off at the bottom.'
coords:
  ra_deg: 202.07186
  dec_deg: -19.01844
  epoch_mjd: 57134.24205
identifiers:
- (236777) 2007 PL10
- 2003 WR8
- 2025 NN272
summary_rows:
- label: The two bodies
  value: H 16.3 and 18.7, about 1.4 to 3.2 km and 0.5 to 1.1 km
  dim: semi-major axis 2.75 au; sizes assume a reflectivity of 5 to 25%
- label: Apart in April 2015
  value: 17.3 arcsec, about 26,000 km on the sky
  dim: DECam, three nights, signal-to-noise 14, 10 and 16
- label: Apart in July 2025
  value: 149 to 151 arcsec, about 161,000 km
  dim: Rubin, both in the same exposures, four nights
- label: Difference between the orbits
  value: about 2 m/s (1.4 to 3.1)
  dim: 5-95% range over our four analyses, with errors near 0.1 arcsec for 2025; next nearest catalogued orbit 313 m/s
- label: Shared position, best fits
  value: 1985, 1990, 1994, 1999
  dim: 1967 to 2003 not excluded; depends on the 2025 positions used; assumes a common origin
- label: Speed at parting
  value: 1.05 (1999) to 1.56 m/s (1985) for the best dates
  dim: escape speed of (236777) about 0.8 to 1.7 m/s, if its density is 2 g/cm3
reproduce:
  command: 'cd findings/code/asteroid-pair-236777-2025-nn272/ && uv run --with numpy,scipy,astropy,rebound==4.6.0,assist==1.2.3,naif-de440,jpl-small-bodies-de441-n16,mpc-obscodes python fit_and_dates.py'
  files:
  - path: findings/code/asteroid-pair-236777-2025-nn272/README.md
    label: What each file is
  - path: findings/code/asteroid-pair-236777-2025-nn272/fit_and_dates.py
    label: Orbit fits, separations and dates
  - path: findings/code/asteroid-pair-236777-2025-nn272/measure_images.py
    label: Finds and measures the partner in the 2015 images (needs the public images)
  - path: findings/code/asteroid-pair-236777-2025-nn272/offsets_2015.csv
    label: Partner minus asteroid, three nights
  - path: findings/code/asteroid-pair-236777-2025-nn272/separations.csv
    label: Separations in 2025 and 2015
  - path: findings/code/asteroid-pair-236777-2025-nn272/dates.csv
    label: Every shared position tested, with three choices of errors, and the speed at parting
  - path: findings/code/asteroid-pair-236777-2025-nn272/distance.csv
    label: True distance between the two, 2012 to 2026
  - path: findings/code/asteroid-pair-236777-2025-nn272/fit_numbers.json
    label: Quoted numbers
  - path: findings/code/asteroid-pair-236777-2025-nn272/other_checks.json
    label: Numbers from the other analyses, the chance estimate, sizes, and searches that settled nothing
  - path: findings/code/asteroid-pair-236777-2025-nn272/second_check.py
    label: Separately written second calculation of the dates, the made-up partners, and the fit with same-exposure offsets only
  - path: findings/code/asteroid-pair-236777-2025-nn272/second_check.txt
    label: Its output
  - path: findings/code/asteroid-pair-236777-2025-nn272/frames.csv
    label: The 15 DECam exposures used
  - path: findings/code/asteroid-pair-236777-2025-nn272/controls.txt
    label: Image controls (reversed motion, wrong order, planted sources)
  - path: findings/code/asteroid-pair-236777-2025-nn272/stamps.csv
    label: The three stacked images around the asteroid, as numbers
  - path: findings/code/asteroid-pair-236777-2025-nn272/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Positions from the Minor Planet Center (attached) and public DECam images from the NOIRLab archive (listed in frames.csv, not attached)
credit:
  observed_by: 'DECam programme 2013B-0536 (L. Allen); NSF-DOE Vera C. Rubin Observatory; the observers who report (236777) to the Minor Planet Center'
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. 2025 NN272 itself was discovered by Rubin Observatory.
data:
  survey: Minor Planet Center positions; DECam (NOIRLab Astro Data Archive)
  release: MPC positions and orbits read on 2026-12-24 (positions unchanged on 2026-12-26); DECam community-pipeline images of 2015-04-19, 21 and 22
  usage_rules: 'Public data. Positions and orbits: IAU Minor Planet Center. Images: Dark Energy Camera, constructed by the Dark Energy Survey collaboration, on the Blanco 4-m telescope at Cerro Tololo, from the Astro Data Archive at NSF NOIRLab. VST images (not used for any number): ESO Science Archive, programmes 0102.B-0913 and 177.A-3016. Orbit computation: ASSIST (Holman et al. 2023) and REBOUND (Rein & Liu 2012), with the JPL tables DE440 for the planets (Park et al. 2021) and SB441-N16 for 16 large asteroids (Farnocchia 2021).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (entries, code files, pull requests in every state), searched by all three names and by "asteroid pair"
  - NASA ADS full text, arXiv, Zenodo, GitHub code search, web search
  - 'Pair tables, only for another partner of (236777): Pravec et al. 2019 (Icarus 333, 429), Kyrylenko et al. 2024 (A&A 689, A291; new pairs, inner main belt) and Honsová 2025 (master''s thesis, Masaryk University; orbits of March 2025). All three are older than the discovery of 2025 NN272 in July 2025, so they could not contain this pair'
  - Minor Planet Center name service (2025 NN272 is not joined to any other name)
  - IMCCE SkyBoT (on 22 April 2015 no other known asteroid within 80 arcsec of the partner)
  result: 'No earlier report of this pair found. ADS full text has no paper that contains "2007 PL10" or "2025 NN272", but it can miss names that appear only in tables. None of the pair tables lists (236777) with another partner. SIMBAD was offline; it does not list asteroids.'
reported_to: not yet
---

## Plain-language summary
Asteroid (236777) has a faint partner, 2025 NN272, on almost the same path around the Sun. Rubin Observatory discovered it in July 2025, when the two were 161,000 km apart on the sky. In images from April 2015 we found them only 26,000 km apart. They may once have been one body that came apart only decades ago, but that is not proven.

## Introduction
Some pairs of asteroids were once one body (Pravec et al. 2019). In the pair described in 2022 as the youngest known, (458271) 2010 UM26 and 2010 RN221, the orbits meet around March 2003 at 0.03 m/s or less; a parting as early as the 1960s is possible (Vokrouhlický et al. 2022, A&A 664, L17).

## Methods
We refitted both orbits to Minor Planet Center positions and stacked 15 DECam exposures along the motion of (236777). For the dates, we put the small body at the large one, with a free speed, and fitted all positions. Sunlight's push is too weak to matter over decades. AI agents did the analysis four times with separate programs, once blind to where the partner was.

## Results
In July 2025 Rubin recorded both in the same exposures on four nights, 149 to 151 arcsec apart. In 2015 a source 2.7 to 3.1 magnitudes fainter stayed 17.3 arcsec north-west of (236777) for three nights. One orbit fits it and the nine positions of 2025 (chi-squared 20.6, 18 degrees of freedom).

The two can share a position once per orbit. The best dates are April 1990 and November 1994, then September 1985 and May 1999. With our standard errors, those from 1967 to 2003 stay within the 95% limit; none from 1650 to 1962 does. November 2015 is too late: the April images show two bodies. The distance swings during each orbit (distance.csv), so a straight line from 2015 to 2025 misleads.

| Ruled out or very unlikely | Why |
|---|---|
| One asteroid, two names | Both in the same Rubin exposures |
| Star, image flaw, passing asteroid | It follows the asteroid for three nights; one orbit fits 2015 and 2025 |
| Unrelated asteroids | Roughly one such pair expected by chance in a million catalogues |
| A moon | Gravity reaches under 1,000 km |

## Discussion
A common origin is likely, not proven; it rests on how alike the orbits are. That the paths can meet is weaker support: of 1,000 made-up partners on equally close orbits, 15% also meet within the 95% limit after 1895, and 3% fit at least as well as the real one. An older pair that has drifted once around the orbit is less likely, not excluded.

The best dates need a parting at 1.05 to 1.56 m/s, about the escape speed of (236777) and far faster than in the 2010 UM26 pair. A slower one would favour later dates (0.83 m/s in 2003); 1967 needs 1.95.

The partner has positions from two years only, so the dates depend on the errors assumed for 2025: 0.10 arcsec is our standard; 0.05, with two outlying positions left out, leaves 1990 to 2003, with 1999 best; 0.15 allows 1935 to 2008. The dates also depend on which 2025 positions are trusted: with only the seven taken in the same exposures as (236777), as offsets from it with 0.10 arcsec errors, 1999 is best, 1972 to 2008 is allowed, and the orbits differ by 1.6 m/s (1.1 to 2.7). Images of 2019 and 2024 did not settle a third year.

## Corrections
- 2026-12-27: The short description no longer says that the two may have parted only decades ago, and the claim no longer lists the best-fitting years, which stay in the Results. That the two were once one body is likely, not proven; when they parted is open. The measurements are unchanged.
