---
id: j2309-0004-heavy-companion
name: 'EPIC 246429212: a stripped star and its unseen partner circle each other in 11.735 hours'
short_description: 'Orbit settled at 11.7 hours: this stripped star swings at about 200 km/s, more than its first trial orbits gave'
claim: 'EPIC 246429212 (SDSS J230911.41-000434.0) is a stripped star, an extremely low-mass white dwarf or a star about to become one ((pre-)ELM), with an unseen partner found by Mösenlechner et al. (2022). Its orbit takes 11.735 hours. The star swings at K = 200 ± 10 km/s and the mass function is 0.41 ± 0.06 solar masses. The 2022 paper gave 122 to 138 km/s and 0.05 to 0.10 solar masses, for trial periods of 6.0 and 8.6 hours. If the visible star weighs 0.15 to 0.25 solar masses, the smallest possible partner mass lies between 0.56 and 0.81. With that swing the partner is a compact star; a white dwarf is enough. The SOAR velocities published in 2022 give a smaller swing on this orbit (162 ± 6 km/s, smallest partner 0.4 to 0.5 solar masses), which we cannot explain.'
claim_type: new measurement (settles an orbit left open in 2022)
kind: close binary, stripped star with an unseen partner
uat:
- Spectroscopic binary stars
- Ellipsoidal variable stars
- White dwarf stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/j2309-0004-heavy-companion/figure.webp
  figure_caption: 'Both panels are folded on the 11.735-hour orbit, shown twice. Top: K2 light in 24 averages per orbit, with the fitted two waves. Bottom: velocity of the star from single SDSS exposures, with the fitted circular orbit. Open grey circles: the SOAR velocities published in 2022, not used in the fit.'
coords:
  ra_deg: 347.297630
  dec_deg: -0.076130
  epoch_mjd: null
identifiers:
- EPIC 246429212
- SDSS J230911.41-000434.0
- Gaia DR4 2651071282171159808
summary_rows:
- label: Orbital period
  value: 11.735 hours (0.488946 days)
  dim: K2 and ZTF light with SDSS velocities
- label: Velocity swing K
  value: 200 ± 10 km/s
  dim: seven SDSS exposures, 2000 to 2024; the SOAR velocities published in 2022 give 162 ± 6 on this orbit
- label: Mass function
  value: 0.41 ± 0.06 solar masses
  dim: published for trial periods, 0.05 and 0.10
- label: Smallest partner mass
  value: 0.56 to 0.81 solar masses
  dim: for a visible star of 0.15 to 0.25 and our K; 0.4 to 0.5 with the SOAR velocities published in 2022
reproduce:
  command: 'cd findings/code/j2309-0004-heavy-companion/ && uv run --with numpy,scipy python orbit.py'
  files:
  - path: findings/code/j2309-0004-heavy-companion/README.md
    label: What each file is, and what the script does not cover
  - path: findings/code/j2309-0004-heavy-companion/orbit.py
    label: 'Velocities, orbit, masses and checks (half a minute)'
  - path: findings/code/j2309-0004-heavy-companion/spectra.csv
    label: Seven SDSS exposures around the hydrogen lines
  - path: findings/code/j2309-0004-heavy-companion/exposures.csv
    label: Mid-times of the exposures
  - path: findings/code/j2309-0004-heavy-companion/k2.csv
    label: K2 light curve (EVEREST)
  - path: findings/code/j2309-0004-heavy-companion/ztf.csv
    label: ZTF measurements
  - path: findings/code/j2309-0004-heavy-companion/soar_2018.csv
    label: 'SOAR velocities: published, and our own reduction'
  - path: findings/code/j2309-0004-heavy-companion/numbers.json
    label: Numbers written by the script
  - path: findings/code/j2309-0004-heavy-companion/make_figure.py
    label: Makes the figure
  repo: null
  data_inputs: Public survey data, listed under data. The parts used are attached.
credit:
  observed_by: SDSS and SDSS-V; NASA K2; ZTF; SOAR (programme SO2018B-002, principal investigator Pelisoli); UKIDSS; GALEX; Pan-STARRS; ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Mösenlechner et al. (2022, A&A 657, A27) found the light waves, the tidal reading and the unseen partner. Pelisoli et al. (2018, 2019) and others classified the star. The period, velocity swing and masses given here are by Haden Wasserbaech, working with Claude AI agents.
data:
  survey: SDSS; K2; ZTF; SOAR; UKIDSS; Gaia DR4
  release: SDSS plate 381 (2000-09-24) and SDSS-V DR20 fields 104616 and 103491 (2022 and 2024), single exposures; K2 campaign 12, EVEREST light curve; ZTF public light curves (through the SNAD viewer); SOAR Goodman raw frames of 2018 (NOIRLab archive); UKIDSS DR9; Gaia DR4
  usage_rules: 'Public data. SDSS and SDSS-V (www.sdss.org). K2: Howell et al. 2014; EVEREST: Luger et al. 2016, 2018; via MAST at STScI. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). SOAR frames: NOIRLab Astro Data Archive. UKIDSS: Lawrence et al. 2007; GALEX: Bianchi et al. 2011; Pan-STARRS: Chambers et al. 2016; all via VizieR. Model spectra: PHOENIX, Husser et al. 2013. Filter curves: SVO Filter Profile Service, Rodrigo & Solano 2020. Brightness of ordinary stars by mass: Pecaut & Mamajek 2013. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required).'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex (all entries and code files, copy of 2026-12-26, and pull requests of 2026-12-27) and GitHub code search, by EPIC, SDSS and Gaia name
  - ADS full text under nine names; arXiv; a local index of Zenodo records
  - VizieR within 3 arcseconds; the Gaia DR4 tables of orbits, masses, compact companions, eclipsing binaries, classes and variability
  result: 'The only study of this pair we found is Mösenlechner et al. (2022); it gives no orbit at 11.7 hours. Gaia DR4 marks the star as variable and has no orbit for it. Its automatic frequency, 13.93 per day, is weak (false-alarm chance about 1 in 100) and does not match the orbit. Not checked: SIMBAD (offline).'
reported_to: not yet
---

## Plain-language summary
This small, hot star is probably the core of a larger star that lost its outer layers. An unseen partner swings it around. The pair was found in 2022, but its orbit was left open. Public spectra settle it: one orbit takes 11.7 hours. With the speeds we measure, the partner must be at least twice as heavy as the earlier trial orbits required. The speeds published in 2022 give a lighter partner on this orbit, which we cannot explain.

## Introduction
Mösenlechner et al. (2022) found brightness waves at 4.0908 and 2.0460 per day in K2 data of this (pre-)ELM star: an extremely low-mass white dwarf, or a star about to become one. They explained them by an unseen partner stretching the star. Their SOAR velocities allowed many periods; they gave two trial orbits, near 6.0 and 8.6 hours.

## Methods
A stretched star shows two humps per orbit, so the orbit is the slower wave. We tested this with the hydrogen lines in seven single SDSS exposures, four from one night in 2000 and three from 2022 and 2024. Velocities and light (K2, ZTF) were fitted with one clock.

## Results
- The orbit takes 0.488946 days (11.735 hours).
- Two exposures differ by 391 ± 13 km/s, so K, the swing to each side, is at least 196 ± 6 km/s.
- The fit gives K = 204 ± 7 km/s. Three other AI agents, measuring separately, got 199, 202 and 205. We quote 200 ± 10.
- At the same period and phase, 2000 alone gives 200 ± 28; 2022 and 2024 alone give 203 ± 7.
- The mass function, the least the partner could weigh even if the visible star weighed nothing, is 0.41 ± 0.06 solar masses. For a visible star of 0.15 to 0.25 solar masses, the smallest partner has 0.56 to 0.81.
- The higher hump comes within 0.03 of an orbit of the star's fastest approach, as Doppler brightening predicts.

### Ruled out

| Idea | Why not |
|---|---|
| Orbit of 5.87 hours | Velocities do not fit: chi-square 48.6 for 3 degrees of freedom, against 0.1 at 11.73 hours |
| Spectrograph error | In the two extreme exposures, the well-measured night-sky lines are within 14 km/s of their places |
| Ordinary star as partner | One of 0.57 solar masses would match all the infrared (K band) light seen, which the visible star alone already explains |

## Discussion
- The seven exposures come from four visits, one of them weak. Two exposures, of 2022 and 2024, carry most of the weight; leaving out any one visit gives a K between 196 and 207. For the difference between these two, SDSS's own pipelines give 378 and 332 ± 35 km/s, against our 391 ± 13. We assume a circular orbit.
- The SOAR velocities do not fit our orbit well. With our period and phase they give a smaller K, 162 ± 6 km/s as published (figure) and 151 ± 17 in our own quick reduction; the smallest partner would then be 0.35 to 0.5 solar masses. With the phase left free, the published ones give 189 ± 9, but run about 27 minutes late. We cannot explain this. We left them out: they never cover the moment when the star recedes fastest, and a K of 162 cannot produce the 391 km/s we measure between two SDSS exposures.
- The tilt is unknown, so the true mass is open. A neutron star is not excluded.
- ZTF also shows a wave near 383 seconds that Gaia DR4 does not. We claim nothing about it.

## Corrections
- 2026-12-27: The title and short description now give the measured orbit instead of a smallest mass for the partner. The claim now says that the SOAR velocities published in 2022 give a smaller swing and a lighter partner; before, only the Discussion said so. The measurements are unchanged.
