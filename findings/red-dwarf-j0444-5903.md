---
id: red-dwarf-j0444-5903
name: 'J0444-5903: a red dwarf swung at about 280 km/s around an unseen, heavier star every 165.8 minutes'
short_description: 'A red dwarf 513 light-years away is swung around at 280 km/s by an unseen star of at least about half a Sun'
claim: 'The red dwarf Gaia DR4 4774044513886434560 (G 17.4, 157 parsecs) changes its velocity by 526 ± 13 km/s between seven public SDSS exposures, in step with its light. The orbit lasts 165.827 minutes, twice the 82.9-minute light cycle that Gaia already lists. The red dwarf swings by 277 to 292 km/s each way, depending on the lines used. For a red dwarf of about 0.25 suns the unseen companion has at least about 0.5 suns. A normal star of that mass would outshine the pair and would not fit into the orbit, so the companion is a compact star.'
claim_type: 'new measurement: the orbit and the unseen companion of a star with a known light cycle'
kind: close pair of a red dwarf and an unseen compact star
uat:
- Close binary stars
- M dwarf stars
- White dwarf stars
- Radial velocity
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: null
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/red-dwarf-j0444-5903/figure.webp
  figure_caption: 'Left: the red dwarf''s two sodium lines in the seven SDSS exposures, in order of orbital phase; the short marks show where the fit puts them. Right, top: velocities of sodium and of the hydrogen glow on the orbit. Right, bottom: Gaia light on the same orbit.'
coords:
  ra_deg: 71.110539
  dec_deg: -59.062153
  epoch_mjd: null
identifiers:
- Gaia DR4 4774044513886434560
- 2MASS J04442649-5903447
- 1eRASS J044426.2-590345
summary_rows:
- label: Orbit
  value: 165.8269 ± 0.0001 minutes
  dim: 'from Gaia light, 67 visits, 2014 to 2020; twice the light cycle'
- label: Velocity change
  value: 526 ± 13 km/s
  dim: 'sodium lines, seven SDSS exposures, 3 and 4 January 2024'
- label: Half-range of the swing
  value: 277 to 292 km/s
  dim: 'sodium lines alone: 277 ± 5'
- label: Companion
  value: at least about 0.5 suns
  dim: 'for a red dwarf of about 0.25 suns'
reproduce:
  command: 'cd findings/code/red-dwarf-j0444-5903/ && uv run --with numpy,scipy python measure.py'
  files:
  - path: findings/code/red-dwarf-j0444-5903/README.md
    label: What each file is, and the controls
  - path: findings/code/red-dwarf-j0444-5903/measure.py
    label: Light cycle, velocities, orbit and masses
  - path: findings/code/red-dwarf-j0444-5903/numbers.json
    label: The numbers quoted here
  - path: findings/code/red-dwarf-j0444-5903/velocities.csv
    label: The seven velocities
  - path: findings/code/red-dwarf-j0444-5903/gaia_g.csv
    label: Gaia DR4 light, 67 visits
  - path: findings/code/red-dwarf-j0444-5903/exposures.csv
    label: Times of the seven exposures
  - path: findings/code/red-dwarf-j0444-5903/spectra.csv
    label: The parts of the seven SDSS exposures used
  - path: findings/code/red-dwarf-j0444-5903/blue.csv
    label: Added spectrum beside a plain red dwarf
  - path: findings/code/red-dwarf-j0444-5903/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: SDSS-V (Las Campanas Observatory); ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The light cycle: Gaia''s automatic tables of short-period variables (DR3 and DR4). The first velocities, one per night: SDSS''s automatic DR20 tables. The orbit and the companion: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: SDSS-V; Gaia DR4; 2MASS; eROSITA
  release: SDSS DR20, field 110209, MJD 60312 and 60313 (reduction v6_2_1); Gaia DR4 epoch photometry and source table; 2MASS point sources; eRASS1 catalogue of coronal sources
  usage_rules: 'Public data. SDSS-V (www.sdss.org): SDSS Collaboration 2026 (arXiv:2607.26149). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). 2MASS: Skrutskie et al. 2006. eROSITA: Merloni et al. 2024, Freund et al. 2024. Searches used NASA ADS, arXiv, VizieR (CDS), AAVSO VSX and the Gaia copy at AIP Potsdam.'
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex entries, code files and pull requests; GitHub code search; copies of 21 public archives of Gaia DR4 and TESS results and the SCI archive (ag8): not found'
  - 'NASA ADS full text by Gaia number, short name, X-ray names and 2MASS name; arXiv by topic: no paper on this star found. Recent papers on cataclysmic variables seen by eROSITA and XMM-Newton do not name it'
  - 'An index of Zenodo records up to 28 December 2026, 03 h UT, among them Raymond Flanagan''s lists of white dwarf and red dwarf pairs: not found'
  - 'VizieR, chosen tables: VSX (type VAR, 0.0575789 days); the X-ray catalogues of XMM-Newton (4XMM J044426.4-590345), Chandra (2CXO J044426.5-590344) and eROSITA; Freund et al. 2024 (likely coronal X-ray source); Tranin et al. 2022 (automatic X-ray classes, undecided: active galaxy 36%, star 34%, cataclysmic variable 25%). In no table of white dwarf and red dwarf pairs or cataclysmic variables that we asked. The public SDSS DR20 table of 587 cataclysmic variables with eROSITA X-rays: not listed'
  - 'Gaia DR4 tables: the 82.9-minute cycle is in vari_short_timescale; vari_rotation_modulation gives 0.736 days, which fits the light much worse; the star is not in nss_two_body_orbit, vari_eclipsing_binary or vari_compact_companion'
  - 'SDSS DR20 tables: spAll and mwm_boss_allvisit give one automatic velocity per night, +282.8 ± 8.5 km/s (3 January 2024) and -211.0 ± 8.4 km/s (4 January 2024); boss_net_boss_star gives a scatter of 247 km/s. A second automatic method (boss_net_boss_visit) gives +42 and -56 km/s, which SDSS flags as bad. No orbit or companion in these tables'
  - 'SIMBAD: not checked'
  result: 'No published orbit or measured companion found for this star. Its light cycle, its X-rays and an automatic SDSS velocity for each night were known.'
reported_to: not yet
---

## Plain-language summary
A small red star is flung toward us and away again at about 280 km/s, once every 2 hours and 46 minutes. Something heavier, which we do not see, swings it around. It holds at least about half the Sun's mass but gives off little light: most likely a white dwarf, the burnt-out core of a star.

## Results
- **The light.** Gaia's tables already list the cycle: the star brightens and fades by 0.18 mag every 82.9135 minutes.
- **The motion.** SDSS took seven 15-minute exposures on 3 and 4 January 2024. In each we measured the speed of the red dwarf from its two sodium lines. It runs from 311 km/s away from us to 216 km/s toward us.
- **The orbit.** A circle with twice the light cycle fits all seven (chi2 1.8 for 4 degrees of freedom). The star is brightest when it moves fastest along our line of sight, as expected if a close companion stretches it.
- **The companion.** The red dwarf's infrared light and distance give it about 0.25 suns (relation of Mann et al. 2019, arXiv:1811.06938). The companion then has at least 0.54 to 0.60 suns; even with a red dwarf of only 0.15 suns it has at least 0.45.

The orbit lies in the "period gap" of 147 to 191 minutes, where few white dwarfs without a strong magnetic field are seen taking gas from a red dwarf (Schreiber et al. 2024, arXiv:2402.02076).

## Ruled out
| Could it be | Result |
|---|---|
| One spinning, spotted star | A constant velocity fails: chi2 3,186 for 6 degrees of freedom |
| An orbit of 82.9 minutes | Fails: chi2 2,256 for 4 |
| A drifting spectrograph | Strong night-sky lines stay within about 2 km/s |
| A normal star as companion | Even 0.45 suns would give 3.6 times the infrared light of the whole pair, and would not fit into the orbit |

## Limits
- We see no lines of a white dwarf. Extra blue light in the spectrum is only a hint.
- The tilt is unknown, so the companion's mass is only a lower limit. A neutron star is not excluded.
- SDSS marks both nights "bad" in an old quality column, but warns that this column may not show the true quality of a spectrum. We rely on the steady night-sky lines and on different parts of the spectrum giving nearly the same swing.
- The exposures cover about half of the orbit. Alone they would also allow an orbit of 189 minutes (chi2 5.9 for 4 degrees of freedom) and, barely, one of 147 (10.7); the companion would then have at least 0.63 or 0.49 suns. The exact 165.827 minutes comes from the Gaia light.
- The light of a stretched star does not mark its centre exactly, so the true swing may differ by a few per cent.
- The hydrogen glow swings by only 152 ± 5 km/s, so it does not come evenly from the whole red dwarf. Whether gas falls onto the companion is open.

## Already known
Gaia (DR3 and DR4) and VSX list the 82.9-minute light cycle. Gaia DR4's table of spinning stars gives 17.7 hours instead; that cycle explains about 58% of the scatter in the light, the 82.9-minute cycle over 95%. XMM-Newton, Chandra and eROSITA had all recorded its X-rays. Freund et al. (2024) list it as a likely coronal source; the automatic classes of Tranin et al. (2022, A&A 657, A138) were undecided between an active galaxy, a star and a white dwarf taking gas. SDSS observed it as a candidate compact pair and as a possible counterpart of an eROSITA source. Similar pairs in the gap are known (van Roestel et al. 2017, arXiv:1704.01182; He et al. 2025, arXiv:2501.01171). In December 2026 Raymond Flanagan published lists of more than 100 likely pairs of this kind from Gaia DR4, and measured [one](https://zenodo.org/records/25669853) with single SDSS exposures. SDSS's own DR20 tables already give an automatic velocity for each night, +283 ± 8 and -211 ± 8 km/s, so the large change can be read there. We found no published orbit and no measured companion. This page adds the velocity in each exposure, the orbit, and the companion's least mass.

One AI agent measured 287 ± 10 km/s by comparison with plain red dwarfs. A second, not told this, found the same orbit and 281 ± 6 km/s with its own code; the sodium fit here has the same form as the second agent's.
