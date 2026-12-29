---
id: red-dwarf-j1112p0908
name: 'J1112+0908: a red dwarf that gains light in bands of colour twice every 3.92 hours'
short_description: 'A red dwarf 1,100 light-years away brightens in bands of colour, and may circle an unseen, heavier star'
claim: 'Gaia DR4 3867046926772461312 (G 17.5) is a red dwarf 3.3 arcseconds from a K star with the same distance and motion. It brightens twice in every 3.9218 hours, by up to 0.5 mag. Gaia''s per-visit spectra show that the added light is not more of the red dwarf''s own light: it peaks near 855 and 695 nm, with a shallow gap near 760 nm, while the K star stays steady. Between two SDSS exposures 21 minutes apart, in a field that SDSS marks as bad, the red dwarf''s velocity changes by about 120 km/s (110 to 130 in four analyses). On a circular orbit with the period of the light and the K star''s velocity, this suggests an unseen partner of at least about 0.4 suns. The partner is a candidate: two velocities only, and it is not seen itself.'
claim_type: 'new measurement: colours and velocities of a star with a known light cycle'
kind: red dwarf with a light cycle, candidate close pair
uat:
- Close binary stars
- M dwarf stars
- Variable stars
- Radial velocity
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: null
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/red-dwarf-j1112p0908/figure.webp
  figure_caption: 'Left: Gaia light on the 3.92-hour cycle; match with a red dwarf at each velocity in the two SDSS exposures. Right: added light divided by faint light at each colour, for J1112+0908, the K star beside it and 19 other red variable stars. A plain copy would be a flat line. Dividing by the faint light moves the peak at 695 to about 680 nm.'
coords:
  ra_deg: 168.187194
  dec_deg: 9.135178
  epoch_mjd: null
identifiers:
- Gaia DR4 3867046926772461312
- SDSS J111244.97+090806.8
- ULAS J111244.96+090806.8
summary_rows:
- label: Light cycle
  value: 3.9218 hours, two unequal humps
  dim: 'Gaia, 94 visits, 2014 to 2019; TESS, 2021 and 2023'
- label: Added light
  value: peaks near 855 and 695 nm, a shallow gap near 760 nm
  dim: 'Gaia spectra of 92 visits; the K star changes by 0.5%'
- label: Velocity change
  value: about 120 km/s in 21 minutes
  dim: 'two SDSS exposures, 28 January 2025; 110 to 130 in four analyses'
- label: Unseen partner (candidate)
  value: at least about 0.4 suns
  dim: 'circular orbit, if the pair moves with the K star; both velocities give about 0.7 to 0.9 (0.5 to 1.3 within the errors), or more if tilted'
reproduce:
  command: 'cd findings/code/red-dwarf-j1112p0908/ && uv run --with numpy,scipy python measure.py'
  files:
  - path: findings/code/red-dwarf-j1112p0908/README.md
    label: What each file is, controls and further limits
  - path: findings/code/red-dwarf-j1112p0908/measure.py
    label: Period, colours, velocities, masses and controls
  - path: findings/code/red-dwarf-j1112p0908/numbers.json
    label: The numbers quoted here
  - path: findings/code/red-dwarf-j1112p0908/gaia_visits.csv
    label: Gaia DR4 light of both stars
  - path: findings/code/red-dwarf-j1112p0908/gaia_spectra.csv
    label: Gaia DR4 per-visit spectra of both stars
  - path: findings/code/red-dwarf-j1112p0908/wavelengths.csv
    label: Wavelength of each Gaia sample
  - path: findings/code/red-dwarf-j1112p0908/colour.csv
    label: Added and faint light at each colour
  - path: findings/code/red-dwarf-j1112p0908/comparison_curves.csv
    label: The same for 19 other red variable stars
  - path: findings/code/red-dwarf-j1112p0908/comparison_stars.csv
    label: List of these 19 stars
  - path: findings/code/red-dwarf-j1112p0908/tess.csv
    label: TESS light, 10-minute steps
  - path: findings/code/red-dwarf-j1112p0908/sdss_exposures.csv
    label: The two SDSS exposures and eight comparison spectra
  - path: findings/code/red-dwarf-j1112p0908/sdss_wide.csv
    label: The two exposures in 40-angstrom steps
  - path: findings/code/red-dwarf-j1112p0908/templates.csv
    label: Seven red dwarfs with Gaia velocities
  - path: findings/code/red-dwarf-j1112p0908/velocity_scan.csv
    label: Misfit at each velocity
  - path: findings/code/red-dwarf-j1112p0908/make_figure.py
    label: Draws the figure
  - path: findings/code/red-dwarf-j1112p0908/prepare.py
    label: How the tables were made from the public files
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ESA Gaia (DPAC); SDSS-V (Apache Point Observatory); NASA TESS; UKIDSS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The light cycle: Gaia''s automatic table of short-period variables (DR4, at half our period). SDSS-V chose the star as a candidate compact pair and took the spectrum. The colour bands, velocities and candidate partner: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: Gaia DR4; SDSS-V; TESS; UKIDSS; eROSITA
  release: Gaia DR4 epoch photometry, epoch BP/RP spectra, source and variability tables; SDSS DR20, field 101436, MJD 60703 (reduction v6_2_1); TESS full-frame images of sectors 45, 46 and 72; UKIDSS DR9 K magnitude; eRASS1 main catalogue
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required); wavelength table from GaiaXPy 3.0.0 (Montegriffo et al. 2026). SDSS-V (www.sdss.org): SDSS Collaboration 2026 (arXiv:2607.26149). TESS: NASA, via MAST at STScI. UKIDSS: Lawrence et al. 2007. eROSITA: Merloni et al. 2024. Searches used NASA ADS, arXiv, VizieR (CDS) and AAVSO VSX.'
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex entries, code files and pull requests (29 December, 13 h UT); GitHub code search; one web search; copies of 20 public archives of Gaia DR4 and TESS results and of the SCI archive (ag8): not found'
  - 'NASA ADS full text by both Gaia numbers and nine forms of the name; arXiv by topic: no paper on this star found'
  - 'An index of Zenodo records up to 28 December 2026: not found'
  - 'PolarCat, editions 2025 and 2026 (Schwope 2025; 265 polars and candidates, 33 low-accretion polars), and van Roestel et al. 2025: not listed'
  - 'VizieR, chosen tables of variable stars, cataclysmic variables and X-ray sources: VSX lists only the K star (rotating variable); GALEX has a faint ultraviolet source (20.7 mag) at the place of the two stars'
  - 'Gaia DR4 tables: vari_short_timescale lists the star at 12.23915 cycles a day; not in vari_eclipsing_binary or vari_compact_companion'
  - 'ALeRCE: two ZTF alerts at the K star''s place, both negative image differences'
  - 'SIMBAD and OpenAlex: not checked (closed to scripts; daily limit reached)'
  result: 'Its light cycle was known at half the period. SDSS DR20 lists −110 ± 8 km/s for its two exposures added together, which is about midway between our two values; a second SDSS method (BOSS-Net, with a warning flag) gives −53 ± 9 km/s. No report of a changing velocity, of colour bands or of a partner was found for this star.'
reported_to: not yet
---

## Plain-language summary
A small red star brightens twice in every 3.9 hours, by up to 1.6 times. The added light comes in bands of colour, unlike the star's own light. The star may also circle something heavier that we do not see.

## Results
- **The light.** Gaia's G runs from 17.67 to 17.17 in two unequal humps per 3.9218 hours. TESS shows the same cycle. The K star beside it holds steady to 0.006 mag.
- **The colours.** The added light peaks near 855 and 695 nm and is weak beyond 950 nm. Near 760 nm it falls a quarter below its 695 nm level, a drop of 2.6 times its error. A third peak near 585 nm is only a hint: the light does not clearly fall again before 630 nm. The K star's spectra change by 0.5% at the same visits.
- **The motion.** Four analyses of the first SDSS exposure put the red dwarf at −46 to −68 km/s; all find about −177 in the second. SDSS itself lists −110 ± 8 km/s for both exposures added together, about midway, and −53 ± 9 by a second method, with a warning flag. The K star has +53.
- **The partner.** On a circular orbit, the change alone needs at least 0.23 to 0.34 suns (95% limits, four analyses), so the partner need not be heavier. If the pair moves with the K star, it is: the second velocity needs at least 0.43 suns, and both together give the red dwarf an orbital speed of 270 to 295 km/s and the partner 0.7 to 0.9 suns (0.5 to 1.3 within the errors), or more if the orbit is tilted.

## What it may be
Electrons circling in a strong magnetic field shine in such bands. About 30 pairs are known in which a strongly magnetic white dwarf catches a thin wind from a red dwarf (van Roestel et al. 2025, arXiv:2412.15153; Schwope 2025, arXiv:2505.10337). J1112+0908 is a candidate, in a triple with the K star. Fields of 15.5, 25.5 and 31 million gauss fit equally well; van Roestel et al. typically find 48 to 60 million. We see no line or light of a white dwarf.

## Ruled out
| Could it be | Result |
|---|---|
| More of the red dwarf's own light | Misfit 633 for 50 samples; 100 stand-ins reach at most 165 |
| Another red dwarf or a hot spot | Best of 190 mixes: 259. Bands of one magnetic field: 63 |
| Light of the K star | It is steady, and the two red peaks return whichever way Gaia scanned |
| A drifting spectrograph | Six night-sky lines move by at most 1 km/s |
| An ordinary star of 0.45 suns or more as partner | It alone would give 1.2 to 1.3 times the infrared light of the whole pair (relation of Mann et al. 2019). The change alone does not exclude a smaller one |

## Limits
- Two velocities, one night. SDSS marks the quality of this field as bad, though each of the two exposures as excellent. The masses assume the period of the light and a red dwarf of 0.30 to 0.42 suns.
- The second SDSS exposure shows the bands at only 20 to 40% of the strength Gaia predicts. We cannot explain this.
- Part of the humps may come from the red dwarf's stretched shape.
- The star is at its faintest when the red dwarf should be in front, but it is just as faint half a cycle later. An eclipse is possible, not shown.
- eROSITA's first survey lists no X-ray source within an arcminute, which excludes only a bright one.

Velocities around a whole orbit, or polarised light, would decide. A separate AI agent that was not told the result found the same bands and velocities with its own code.
