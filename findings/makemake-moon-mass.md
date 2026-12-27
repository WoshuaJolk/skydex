---
id: makemake-moon-mass
name: "Gaia DR4 sees the light of Makemake swing 40 km to each side every 18 days, opposite to its moon"
short_description: Gaia sees the light of the dwarf planet Makemake swing 40 km to each side, in step with its moon's 18-day orbit
claim: "In Gaia DR4 the light of the dwarf planet Makemake moves opposite to its moon S/2015 (136472) 1, by 0.0017 ± 0.0002 of their distance (40 km), in step with the moon's 18.043-day orbit from public Hubble images. If this is Makemake's motion around the common centre of mass, the moon has a mass of (5.2 ± 0.6) x 10^18 kg and, for densities of 1 to 2 g/cm3, reflects only about 3 to 5 per cent of the light. Parker et al. (2016) had proposed so dark a moon. The mass may be too high: for the moon of Eris the same kind of fit gives more than ALMA measured. Wentao Li (Skydex) published the orbit and the mass of the pair from the same Hubble visits before us."
claim_type: 'measurement: shift of Makemake''s light in step with its moon, and the mass of the moon under a stated assumption'
kind: moon of a dwarf planet
uat:
- Dwarf planets
- Natural satellites (Solar system)
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/makemake-moon-mass/figure.webp
  figure_caption: "Left: Makemake's shift in each Gaia pass, along the scan, against the place of the moon from the Hubble orbit. A falling line means that Makemake moves away from the moon. Middle: how well Gaia fits a moon in the same plane at other periods. Right: Makemake's brightness in Gaia (G) over the moon's orbit, brighter upwards. Dashed: the wave needed if one bright side of Makemake, keeping step with the moon, made the shift."
coords:
  ra_deg: 197.669171
  dec_deg: 23.013080
  epoch_mjd: 58840.25
identifiers:
- '136472'
- (136472) Makemake
- S/2015 (136472) 1
- Gaia DR4 -4283602576
summary_rows:
- label: Shift of Makemake's light
  value: 0.0017 ± 0.0002 of the distance to the moon
  dim: 40 km to each side, away from the moon; Gaia DR4, orbit held fixed
- label: Mass of the moon
  value: (5.2 ± 0.6) x 10^18 kg
  dim: if the shift is the motion around the centre of mass; may be too high (see Eris under Limits)
- label: Moon's diameter and albedo
  value: 215 to 171 km, 0.03 to 0.05
  dim: for assumed densities of 1 to 2 g/cm3
- label: Period
  value: 18.0431 ± 0.0002 days
  dim: our ten Hubble visits; agrees with 18.04318 ± 0.00025 by Wentao Li (makemake-mk2-orbit)
- label: Brightness wave at the moon's period
  value: under 0.012 mag to each side (95 per cent)
  dim: a bright side that imitates the shift would need about 0.16 mag
reproduce:
  command: cd findings/code/makemake-moon-mass/ && uv run --with numpy,scipy python check_moon.py && uv run --with numpy,scipy python other_causes.py
  files:
  - path: findings/code/makemake-moon-mass/README.md
    label: What each file is
  - path: findings/code/makemake-moon-mass/check_moon.py
    label: Computes the orbit, the shift, the mass and the size (under a minute)
  - path: findings/code/makemake-moon-mass/other_causes.py
    label: Tests other causes of the shift (under a minute)
  - path: findings/code/makemake-moon-mass/moon_places.csv
    label: The moon in 15 Hubble visits, with the viewing geometry
  - path: findings/code/makemake-moon-mass/gaia_makemake.csv
    label: The 71 Gaia passes, averaged
  - path: findings/code/makemake-moon-mass/other_bodies.csv
    label: The same fit on 72 other distant bodies
  - path: findings/code/makemake-moon-mass/sun_to_makemake.csv
    label: Direction from the Sun to Makemake, 1995 to 2055
  - path: findings/code/makemake-moon-mass/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The Hubble images and the Gaia rows of the other bodies are not attached.
credit:
  observed_by: ESA Gaia (DPAC); Hubble (programmes 15207 and 15500 of A. Parker, 18006 of B. Proudfoot)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The moon was found by Parker et al. (2016), who proposed that it is dark. Parker et al. (2018, DPS meeting 50) reported a mass of 3.1 x 10^21 kg for the pair, and Bamberger (2025, arXiv:2509.05880) published an orbit. Wentao Li (@VictorLiwentao, Skydex makemake-mk2-orbit, 2026-12-25) published the orbit, the mass of the pair and the choice of tilt from the same Hubble visits before us. Weighing moons with Gaia was announced earlier for other bodies by Jensen, Ragozzine, Tanga and Spencer (DPS meeting 2024, Eris) and by Liu, Hestroffer, Desmars and David (EPSC2026-207, seven pairs, among them Orcus, Varda and Eris). The Gaia team searched DR4 for shifts caused by moons and lists 718 candidate binaries (Gaia Collaboration, Tanga et al. 2026, arXiv:2612.04628). We came to it through the Eris signal in the Skydex entry of Brian Jordan (gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa).'
data:
  survey: Gaia DR4; Hubble WFC3
  release: Gaia DR4 Solar System observations (615 positions, 71 passes, 2014 to 2019); Hubble WFC3 images in F350LP, 15 visits, 2018 to 2026
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by AURA under NASA contract NAS 5-26555. Planet positions: JPL DE440s.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries, data files and pull requests, by name and number (2026-12-26)
  - ADS abstracts and full text, arXiv, GitHub code and a web search, by name and number (2026-12-26)
  - Zenodo, by name (records up to 2026-12-23)
  result: 'We found no measured mass for the moon itself. The orbit and the mass of the pair are known (Wentao Li, Skydex makemake-mk2-orbit, merged on 2026-12-25; Parker et al. 2018; Bamberger 2025). The team of Hubble programme 18006 has an abstract on the orbits of the moons of Haumea, Makemake and Quaoar (Proudfoot et al., DPS meeting 2026; no numbers in it) and may have the same orbit or more. Makemake is not among the 718 candidate binaries of the Gaia team (table gaiadr4.astrometric_satellite_detections, 2026-12-26), but that search stopped at periods of 10 days.'
reported_to: not yet
---

## Plain-language summary
A moon tugs its planet back and forth. Gaia sees the light of the dwarf planet Makemake swing by about 40 km to each side, opposite to its moon. If the moon's pull is the cause, the size of the swing gives the moon's mass. For so faint a moon that mass is large, so its surface would be about as dark as charcoal. The moon's discoverers had suspected this. One warning: for the dwarf planet Eris the same method gives more than radio images do (see Limits).

## Introduction
Parker et al. (2016) found the moon, more than 1,000 times fainter than Makemake, and proposed that it is dark: at an albedo of 4 per cent it would be 175 km across and, if as dense as Makemake, hold up to about 0.2 per cent of the mass. Its orbit and the mass of the pair are known from Hubble, most recently from Wentao Li's Skydex entry makemake-mk2-orbit. We found no measured mass for the moon alone.

## Methods and results
**Hubble.** We measured the moon separately in the same 15 visits as Li. Ten passed our cuts and fit a circle of 23,140 ± 70 km and 18.0431 ± 0.0002 days, which agrees with Li (23,084 ± 88 km). The pair weighs (3.02 ± 0.03) x 10^21 kg (Li: 2.99 ± 0.03).

**Gaia.** We held that orbit fixed and fitted the size of Makemake's shift to 71 Gaia passes, together with six numbers for Makemake's own path around the Sun. The shift is 0.0017 ± 0.0002 of the distance to the moon, in the direction away from it. Li's orbit gives the same. The formal error is 0.00012; we quote more because Gaia's two fields of view give 0.0015 and 0.0019. The unexplained noise per pass falls from 0.45 to 0.10 mas (thousandths of an arcsecond).

**A dark moon.** If the shift is the motion around the common centre of mass, the share of 0.17 per cent is what Parker et al. expected of a dark moon. At 2 g/cm3, about the density of Makemake, the moon would be about 171 km across and reflect about 5 per cent of the light.

## Ruled out
| Other explanation | Why not |
|---|---|
| Chance | No other period from 3 to 100 days fits as well (chi-squared, the measure of misfit, falls by 49.6, at best 38.3 elsewhere). With the noise that remains without a moon, the shift is 7.0 sigma; 20,000 shuffles of Gaia's visits gave at most 6.9. With the noise fitted together with the moon it is 14 sigma; the same fit on 59 distant bodies without a known moon gave at most 3.9 |
| One bright side of Makemake that keeps step with the moon | Makemake's brightness would rise and fall by about 0.16 mag to each side every 18 days. Gaia sees less than 0.012 mag (95 per cent). The published spin periods are also far shorter: 7.8 hours (Heinze & de Lahunta 2009), or 11.4 or 22.8 hours (Hromakina et al. 2019; Kiss et al. 2024) |
| Bright ground turning with Makemake's spin | Any period from 3 to 60 hours lowers chi-squared by at most 26, the moon's period by 50. With both in the fit the share stays between 0.0015 and 0.0020 |
| Light of the moon in Gaia's window | It pulls the other way, towards the moon, and changes the share by 1 to 4 per cent |
| Gaia's scan direction | Terms in the scan angle, the season and the 63-day turn of Gaia's axis lower chi-squared by at most 21 and change the share by at most 4 per cent |

## Limits
- Gaia follows the light, not the mass. Several patches whose light always adds up to the same total could still imitate the shift.
- **A warning from Eris.** The same kind of fit gives 0.014 for Eris and its moon, more than ALMA measured: 0.005 ± 0.0035, which its authors report only as an upper limit (0.015 at 3 sigma; Brown & Butler 2023). So the method may give too large a mass. Eris turns in step with its moon (Szakáts et al. 2023; Bernstein et al. 2023), so bright ground may add to the shift there; Makemake's published spins are much faster than its moon's orbit.
- One pass (10 May 2015) is 0.14 mag fainter in G, but not in BP or RP. We cannot explain it: by the orbit the moon passed beside the disc, and in front of it would dim the light by only about 0.03 mag. The result does not depend on this pass.
- How dark the moon is depends on its unknown density: at 3 g/cm3 it would reflect 7 per cent. We used our own brightness ratio (7.6 mag) and, as Parker et al. did, a Makemake 1,430 km across that reflects 82 per cent of the light. With their ratio of 7.8 mag the moon reflects a fifth less.

## Corrections
- 2026-12-27: Title and short description now state the measured swing of the light, not the mass that follows if the moon causes it. The claim now carries the warning from Eris and names Wentao Li's earlier orbit. The measurements are unchanged.
