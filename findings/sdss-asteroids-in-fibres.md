---
id: sdss-asteroids-in-fibres
name: 'Light of about 350 known asteroids in public SDSS spectra, and at least four targets misclassified because of it'
short_description: Known asteroids crossed SDSS fibres and left sunlight in about 350 spectra; at least four targets got a wrong label
claim: 'Sunlight reflected by known asteroids that drifted across a fibre during one exposure is present in public SDSS, BOSS and eBOSS spectra. We predicted 641 measurable passes and find the extra light in 361, of which 10 to 13 are expected to be chance. The published redshift usually survives. In about 55 targets without a warning flag the asteroid gives over 30% of the blue or red light; 28 of them have another confident spectrum, which agrees in 24 cases. At least four automatic classifications in data release 17 are wrong because of an asteroid, each confirmed by another spectrum: 3647-56219-0802 (quasar at z 5.707, really a galaxy at 0.741), 8757-58428-0293 (star, really a galaxy at 0.662), 4468-55894-0165 (star, really a galaxy at 0.553) and 7607-56902-0448 (star, really a quasar at 1.624). Of the 27 that no other spectrum can check, two more are very probably wrong: 4211-55446-0437 (quasar at z 6.365, probably a galaxy at 0.495) and 5122-55841-0834 (galaxy at 0.937, probably at 0.210, the value SDSS itself gave in data releases 12 and 13).'
claim_type: 'data quality: light of known asteroids recognised in published spectra of other targets'
kind: asteroid light in survey spectra
batch_count: 361
uat:
- Asteroids
- Sky surveys
- Quasars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sdss-asteroids-in-fibres/figure.webp
  figure_caption: 'First three panels: published SDSS spectrum (grey) and the same without the asteroid exposure (blue), lightly smoothed; the first starts at 4,010 angstroms because of noise below; the quasar redshift 1.624 comes from DESI. Both curves keep the pipeline''s scaling, so the blue one shows the shape, not the true brightness (about 2.3 times too high in the first). Fourth: extra light in the asteroid exposure (orange) and sunlight times a smooth curve (black). Bottom: how often our rule finds extra light where an asteroid was predicted (orange) and in the controls (grey).'
coords:
  ra_deg: 37.451677
  dec_deg: 0.556619
  epoch_mjd: null
identifiers:
- SDSS J022948.40+003323.8
- SDSS spectrum 3647-56219-0802
summary_rows:
- label: Asteroid light found
  value: 361 of 641 predicted passes
  dim: 280 of 369 in BOSS and eBOSS, 81 of 272 in SDSS-I/II
- label: Same asteroids, sky shifted
  value: 6 of 402
  dim: by 5 or 8 arcmin; 1 of 235 and 5 of 167
- label: Over 30% asteroid light in blue or red
  value: about 55 targets without a warning flag
  dim: 45, 55 and 63 by three ways of measuring the share
- label: Those checked with another spectrum
  value: 24 of 28 agree
  dim: 27 have no other confident spectrum
- label: Coordinates on this page
  value: 3647-56219-0802, published as a quasar at z 5.707
  dim: a galaxy at 0.741; asteroid (41768) 2000 VB37
reproduce:
  command: 'cd findings/code/sdss-asteroids-in-fibres/ && python3 check_counts.py && uv run --with numpy python refit.py'
  files:
  - path: findings/code/sdss-asteroids-in-fibres/README.md
    label: What each file is, the exact rules, and checks left out of this page
  - path: findings/code/sdss-asteroids-in-fibres/passes.csv
    label: 'All 641 predicted passes: spectrum, asteroid, time, distance, light found'
  - path: findings/code/sdss-asteroids-in-fibres/check_counts.py
    label: Recounts the numbers on this page
  - path: findings/code/sdss-asteroids-in-fibres/refit.py
    label: Redshifts of the six targets without the asteroid exposure (seconds)
  - path: findings/code/sdss-asteroids-in-fibres/spectra.csv
    label: The six spectra, published and without the asteroid exposure
  - path: findings/code/sdss-asteroids-in-fibres/other_spectra.csv
    label: Targets with another confident SDSS or DESI spectrum
  - path: findings/code/sdss-asteroids-in-fibres/light_left.csv
    label: What the light left without the asteroid says, for the 55 targets
  - path: findings/code/sdss-asteroids-in-fibres/controls.csv
    label: The control measurements
  - path: findings/code/sdss-asteroids-in-fibres/share_control.csv
    label: Share of asteroid light measured where there was none
  - path: findings/code/sdss-asteroids-in-fibres/fit_test.csv
    label: An earlier version of the redshift fit, tried on galaxies with known redshifts
  - path: findings/code/sdss-asteroids-in-fibres/galaxy_template.csv
    label: Mean galaxy spectrum used by the fit
  - path: findings/code/sdss-asteroids-in-fibres/asteroid_light.csv
    label: Extra light of (41768) 2000 VB37, and sunlight
  - path: findings/code/sdss-asteroids-in-fibres/measure.py
    label: The second measurement of the light, for one spectrum (needs SDSS files)
  - path: findings/code/sdss-asteroids-in-fibres/third_measurement.csv
    label: 'A third, simpler measurement of all passes and of the shifted sky'
  - path: findings/code/sdss-asteroids-in-fibres/third_measurement.py
    label: That measurement for one spectrum (needs SDSS files)
  - path: findings/code/sdss-asteroids-in-fibres/orbit_check.csv
    label: Closest approach of all 641 passes by a second orbit code
  - path: findings/code/sdss-asteroids-in-fibres/orbit_check.py
    label: That orbit code (needs the public orbit file and planet positions)
  - path: findings/code/sdss-asteroids-in-fibres/data_releases.csv
    label: What SDSS data releases 12 to 19 say about eight of these spectra
  - path: findings/code/sdss-asteroids-in-fibres/make_figure.py
    label: Draws the figure from these tables
  repo: null
  data_inputs: Public data, listed under data.
credit:
  observed_by: SDSS (SDSS-I/II, BOSS, eBOSS); DESI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The asteroids and their orbits were known (Minor Planet Center). The redshift 0.741 of 3647-56219-0802 is already in the SDSS quasar catalogue DR16Q, by visual inspection; SDSS data releases 12 and 13 already gave 0.210 for 5122-55841-0834.'
data:
  survey: SDSS-I/II; BOSS; eBOSS; DESI; Minor Planet Center; CALSPEC
  release: SDSS DR17 spectra with single exposures, and its image catalogue; redshifts in SDSS DR12 to DR19; SDSS DR20 spectrum list; DESI DR1 redshifts; MPCORB orbit file of December 2026
  usage_rules: 'Public data. Funding for the Sloan Digital Sky Survey has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science and the participating institutions (www.sdss.org); SDSS DR17: Abdurro''uf et al. 2022; DR16Q: Lyke et al. 2020. DESI DR1 (CC BY 4.0): DESI Collaboration 2025, read through SPARCL at NSF NOIRLab. Orbits and positions: Minor Planet Center. Solar spectrum: CALSPEC (STScI), file sun_reference_stis_002.fits, Bohlin et al. 2001. Planet positions: JPL DE440. Galaxy templates in one redshift fit: BOSS pipeline idlspec2d, Bolton et al. 2012. Asteroid spectra for a test: ESA Gaia DR3, DPAC. Colour redshifts of one target: Legacy Surveys DR8 and DR10, and SCUSS (Gao et al. 2018), through VizieR. NASA/IPAC Extragalactic Database (NED), funded by NASA and operated by the California Institute of Technology. This research has made use of the VizieR catalogue access tool, CDS, and of IMCCE''s SkyBoT.'
known_check:
  date: '2026-12-26'
  sources:
  - 'ADS (abstracts and full text), arXiv, GitHub, a local index of Zenodo titles, and Skydex entries and pull requests: searched on 2026-12-26 for asteroids in survey fibres, for the six spectra by number, and for four of the asteroids by designation (ADS)'
  - 'The six targets: SDSS data releases 12 to 19, the DR20 spectrum list, DESI DR1, NED, and through VizieR the Million Quasars catalogue (version 8) and AAVSO VSX (neither of these two has any of them)'
  - 'SDSS quasar catalogue DR16Q, by position: it gives 3647-56219-0802 the right redshift by visual inspection, repeats the wrong ones for 7607-56902-0448 (0) and 5122-55841-0834 (0.937), and does not have the other three'
  - 'NED: 0.2103 for 5122-55841-0834, from SDSS DR13. For the target of 3647-56219-0802 it lists 1.541, from another weak SDSS spectrum in DR13; six SDSS spectra without a warning give 0.741'
  result: 'No earlier search for asteroid light in SDSS spectra found, and no paper that names the six spectra by number. Related work: see Introduction. Not checked: SIMBAD (offline), and papers that use the targets under other names.'
reported_to: not yet
---

## Plain-language summary
The Sloan Digital Sky Survey (SDSS) collects the light of stars and galaxies through thin glass fibres. Now and then an asteroid drifted across one, and its reflected sunlight ended up in the published spectrum. We find this in about 350 spectra. It is usually harmless, but at least four targets got a wrong label.

## Introduction
That moving objects can shine into fibres is known. GAMA leaves out its two brightest sky fibres partly for that reason (Hopkins et al. 2013, MNRAS 430, 2047), HETDEX lists asteroids among its spectra (Gebhardt et al. 2021, ApJ 923, 217), and Kovalev et al. (2023, MNRAS 525, L60) suspect some satellite light, besides moonlit cloud, in LAMOST spectra. Steinhardt et al. (2021, arXiv:2101.12738) blame satellites, or possibly natural Solar System objects, for flashes in single Keck exposures. Hainaut and Moehler (2024, A&A 683, A147) warn that some spectra with satellite or asteroid light are hard to recognise. Flesch (2021, MNRAS 504, 621) found three asteroids in the SDSS quasar catalogue by looking at images. We found no earlier search in SDSS spectra.

## Methods
We computed where 1.39 million asteroids were during SDSS exposures within about 30 degrees of the ecliptic, and kept passes predicted brighter than V 21.5 and within 1.3 arcsec of a fibre's centre (SDSS-I/II: 1.8). SDSS rescales exposures to match, which hides an asteroid; we undid this with standard stars. A pass counts if its exposure is the brightest and exceeds the mean of the others by over 4 sigma in blue and red together, and by over 1 sigma in each.

## Results
We find extra light in 361 of 641 passes. Two other measurements with separate code repeat 346 and 352. Stacked, the light shows the Sun's absorption lines at rest and at about the Sun's depth.

In 55 targets without a quality warning from SDSS, the asteroid gives over 30% of the blue or red light (45 to 63, depending on the method). Only 28 of the 55 have another confident spectrum: 24 agree, four do not. With weaker asteroid light, 109 of 110 agree.

| Spectrum | Published type, redshift | Asteroid | Without that exposure | Other spectra |
|---|---|---|---|---|
| 3647-56219-0802 | quasar 5.707 | (41768) | galaxy 0.74 | 0.741, SDSS (six) |
| 8757-58428-0293 | F8 star | (12421) Zhenya | galaxy 0.662 | 0.662, SDSS |
| 4468-55894-0165 | K0 star | (32042) | galaxy 0.553 | 0.553, DESI |
| 7607-56902-0448 | F8 star | (104581) | quasar lines at 1.624 | quasar 1.624, DESI |
| 4211-55446-0437 | quasar 6.365 | (50468) | galaxy 0.495 | none; image colours give 0.46 to 0.53 |
| 5122-55841-0834 | galaxy 0.937 | (4942) Munroe | galaxy 0.210 | none; SDSS releases 12 and 13 gave 0.210 |

The published values come from SDSS's automatic fit (data releases 17 to 20), which takes no account of asteroids. The SDSS quasar catalogue already has the first redshift right. For the first two targets, SDSS marks the asteroid spectrum as the main one. The last two corrections are very probable, but no other spectrum confirms them; the last rests on two emission lines. Two more published quasars are suspect (README).

## Ruled out

| Other explanation | Why not |
|---|---|
| Chance | With the asteroids' paths moved by 5 or 8 arcmin, only 6 of 402 passes meet the rule |
| Targets that vary | Only 119 of 6,009 exposures without an asteroid meet the rule |
| Instrument changes | Only 24 of 2,032 standard stars in the same exposures meet the rule |
| Wrong orbits | 34 SDSS image positions agree to 0.1 arcsec (median); a second orbit code repeats 639 of the 641 passes |

## Limits
- About 8 of the 81 SDSS-I/II detections should be chance; 37 of all 361 are weak (4 to 5 sigma).
- The rule changed twice during the first 148 detections; for the other 213 it was fixed beforehand.
- Leaving out the exposure repairs the redshift, not the brightness.
- The spectra do not show asteroid types.
