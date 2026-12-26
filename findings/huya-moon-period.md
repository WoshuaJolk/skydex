---
id: huya-moon-period
name: "Gaia and Keck point to 3.766 days for Huya's moon, not 3.463, and to a pair a quarter lighter"
short_description: Gaia and Keck point to 3.766 days per orbit for the moon of Huya, a small world beyond Neptune, not 3.463
claim: "The published orbit of the moon of the trans-Neptunian object (38628) Huya (Rommel et al. 2025, period 3.4629 days) fits its eight places poorly, as the authors say themselves. We find 3.7664 days instead: seven of the eight places fit a circular orbit at that period, and two data sets that the published orbit did not use agree. In Gaia DR4 Huya's light shifts in step with the new orbit and not with the old one, and in public Keck images of four more nights the moon lies nearer to the new orbit. The mass of the pair then becomes (34 ± 2) x 10^18 kg, a quarter below the published 45.2. Two single measurements miss the new orbit and are not explained: a brief dimming of a star on 2021-03-28, published as the moon passing in front of it, and the Keck night of 2021-08-27. Without our Keck places, and with that dimming counted, the old circle still scores better (chi-squared 163 against 183)."
claim_type: proposed correction of a published orbit
kind: orbit of a trans-Neptunian moon
uat:
- Trans-Neptunian objects
- Natural satellites (Solar system)
- Orbit determination
- Astrometry
moving: true
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/huya-moon-period/figure.webp
  figure_caption: "Left: how far the moon was seen from where each orbit puts it. The four lowest nights were used in neither fit. Top right: every period tried on Gaia alone; the coloured bars mark the two orbits. Bottom right: the shift of Huya's light in each Gaia pass against the moon's place from the seven published places. 3.4619 days is our own fit to the published places; the paper prints 3.4629."
coords:
  ra_deg: 248.102213
  dec_deg: -6.785276
  epoch_mjd: 58760.744
identifiers:
- '38628'
- (38628) Huya
- 2000 EB173
- Gaia DR4 -4284581016
summary_rows:
- label: Period
  value: 3.76638 ± 0.00001 days
  dim: published 3.46293
- label: Distance of the moon
  value: 1,827 ± 25 km
  dim: published 1,898; circular orbit, pole RA 29, Dec +29 (± 2)
- label: Mass of the pair
  value: (34 ± 2) x 10^18 kg
  dim: published 45.2 (+1.6, -1.5)
- label: Density of the pair
  value: 0.88 ± 0.06 g/cm3
  dim: published 1.07 ± 0.07; published sizes, flattening reworked for the new tilt
- label: Orbit edge-on to the Sun
  value: about 2042, give or take a year
  dim: 2039 with the published orbit
reproduce:
  command: cd findings/code/huya-moon-period/ && uv run --with numpy,scipy python check_orbit.py
  files:
  - path: findings/code/huya-moon-period/README.md
    label: What each file is
  - path: findings/code/huya-moon-period/check_orbit.py
    label: Computes the quoted numbers (a few minutes)
  - path: findings/code/huya-moon-period/turning_orbit.py
    label: Searches for turning orbits at either period
  - path: findings/code/huya-moon-period/turning_orbits.csv
    label: The best turning orbits found
  - path: findings/code/huya-moon-period/moon_places.csv
    label: The 8 published places and our 4 Keck places, with the viewing geometry
  - path: findings/code/huya-moon-period/keck_fits.csv
    label: The four Keck nights, measured three times
  - path: findings/code/huya-moon-period/stations_2019.csv
    label: The star's path past Huya on 2019-03-18, for the 16 stations that saw nothing
  - path: findings/code/huya-moon-period/gaia_huya.csv
    label: The 49 Gaia passes, averaged
  - path: findings/code/huya-moon-period/sun_to_huya.csv
    label: Direction from the Sun to Huya, 2023 to 2055
  - path: findings/code/huya-moon-period/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The Keck images are not attached.
credit:
  observed_by: ESA Gaia (DPAC); W. M. Keck Observatory (programmes of W. Grundy and A. Bosh); Hubble; the occultation observers of Rommel et al. (2025) and Santos-Sanz et al. (2022)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The moon was found by Noll et al. (2012). Its orbit, sizes and eight of the places used here are from Rommel et al. (2025), who said that their fit was poor, named a bad measurement as one possible cause and thought a turning orbit likelier. T. Li (Skydex 523727-2014-nw65-companion) had listed Huya among the bodies that stray most from their Gaia orbits.'
data:
  survey: Gaia DR4; Keck NIRC2
  release: Gaia DR4 Solar System observations (420 positions, 49 passes, 2015 to 2019); Keck NIRC2 images of 2013-03-21, 2014-05-08, 2020-02-05 and 2021-08-27 (Keck Observatory Archive); eight published places of the moon, 2002 to 2023
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration. Principal investigators: A. Bosh (N119N2L), W. Grundy (N093N2L, N040, N193). Published places: Rommel et al. 2025, PSJ 6, 48 (arXiv:2501.09739). Star passage of 2019-03-18: Santos-Sanz et al. 2022, A&A 664, A130 (arXiv:2205.12882). Planet positions: JPL DE440s.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries and pull requests, by name and number (2026-12-26)
  - ADS, papers that cite Rommel et al. (2025) (2026-12-23) and full text (2026-12-26); arXiv, by name (2026-12-26)
  - Gaia DR4's own list of candidate moons (Huya is not in it), Johnston's list of asteroids with satellites, GitHub, a web search and a local index of Zenodo (2026-12-26)
  result: 'No corrected period found. Proudfoot et al. (2026, ApJL 1001, L4) predict the eclipses of Huya and its moon from the 3.463-day orbit.'
reported_to: not yet
---

## Plain-language summary
Huya, a world about 400 km across beyond Neptune, has a moon close beside it. The published orbit takes 3.463 days, and its authors said that it fits poorly; we find 3.766. The pair then weighs a quarter less, and the years in which the two eclipse each other come about three years later. Two single measurements miss the new orbit, and we cannot explain them. One is a brief dimming of a star in 2021. Unless it is set aside, a circular orbit at the new period wins only with our own measurements of Keck images.

## Introduction
Rommel et al. (2025) fitted eight places of the moon, from Hubble, Keck and stars it covered. They said that the fit was poor: chi-squared, the measure of misfit, was 36 where about 9 would be good. They could not exclude a bad measurement, but thought it likelier that the orbit itself turns, once in a few years (precession), and expected period and mass to change little. Our fit to the same places gives their orbit, but at 3.4619 days; at the printed 3.4629 no steady orbit fits them (chi-squared above 1,500), so we use 3.4619.

## Results
**Published places.** One of the eight decides: the star dip of 2021-03-28, a brief dimming taken for the moon in front of a star (4.3 sigma, one station). Without it the other seven fit a circle at 3.7664 days (chi-squared 6 for 9 degrees of freedom; 38 at the old period). With it the old period wins (41 against 146). Leaving out any other place gives no good fit (18 or more).

**Gaia DR4** sees one blurred point. Its light shifts towards the moon, in step with the orbit from the seven places, by 0.059 ± 0.006 of their distance. Chi-squared falls from 132 to 35 (42 degrees of freedom); with the old orbit only to 123, and the shift points away from the moon. We added 1.5 mas (thousandths of an arcsecond) of noise per pass to bring this to about 1 per degree of freedom; without it: 465, 120, 447.

**Keck.** We measured public images of four nights that are not in the published table. Neither orbit was fitted to them. A fifth night, 2024-08-15, was too faint.

| Night | Miss, 3.7664 days | Miss, 3.4619 days |
|---|---|---|
| 2013-03-21 | 15 mas | 131 mas |
| 2014-05-08 | 9 mas | 58 mas |
| 2020-02-05 | 7 mas | 73 mas |
| 2021-08-27 | 49 mas | 162 mas |

With the published places, Gaia and Keck all counted, the dip included, the best circles have chi-squared 191 (3.7664 days) and 557 (3.4619).

## Ruled out
| Other explanation | Why not |
|---|---|
| The old period with a turning orbit (precession) | One such orbit fits the eight published places (chi-squared 2) but leaves Gaia at 115. With everything counted, turning as a flattened Huya would cause it reaches 295 at the old period, 103 at the new. With any turning allowed the old period reaches 179, below our plain circle (191), but the new one 95. Best values found, not proven minima (see README) |
| 4.130 days, next best for the seven places (31, or 13 with an oval orbit) | Gaia stays at 121 |
| Chance in Gaia | Gaia alone prefers 3.766 days only modestly: 7 of 1,000 shuffled sets did as well, up to 2 in 100 in wider searches. The strong test is the fixed orbit above |
| A flaw of the Keck images | A real danger: single stars of these nights show a false second source much like the moon, on 2020-02-05 even in its direction. With that pattern taken out the moon stayed in place on the first three nights (fourth not tested) |

## Limits
- The dip of 2021-03-28 lies 90 mas from the new orbit and 11 from the old one, even when the old one is fitted without it. We cannot explain it. In the paper's figure 3 it is a single exposure of 8 s; we do not have the data. On published places and Gaia alone, dip included, the old circle still scores better (163 against 183).
- Our rule, written before we opened the Keck images, asked for every night within 25 mas. 2021-08-27 fails it (six frames, scatter 24 mas).
- On 2019-03-18 Huya covered a star and no station saw the moon (Santos-Sanz et al. 2022). The new orbit brings the moon's centre to 61 ± 36 km from the line of a silent station, Erzurum. A moon 165 to 243 km across should have hidden the star there, unless the orbit is off by 0.6 to 1.7 sigma, depending on the size. The old orbit, against other stations, must be off by 2.6 to 3.5.
- Gaia follows the light, not the mass, so the moon's own mass is not measured.
