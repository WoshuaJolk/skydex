---
id: desi-sky-zodiacal-dust-motion
name: "DESI's sky spectra confirm that dust between the planets circles the Sun in the same direction as the Earth"
short_description: Sunlight scattered by this dust shifts by 17 to 22 km/s between evening and morning sky; dust at rest would give 56
claim: "Solar absorption lines in 3,753 dark DESI sky spectra are shifted to the red on the evening side of the sky and to the blue on the morning side. Within 10 degrees of the planets' plane, 90 to 120 degrees from the Sun, evening minus morning is 17 to 22 km/s. Dust at rest would show 56, and stars about 46 to 56. The smaller shift means dust orbiting in the same direction as the Earth, as found before with the WHAM instrument, whose speeds, averaged by us, give 24 km/s (Reynolds et al. 2004)."
claim_type: confirmation with a new data set
kind: Doppler shift of the zodiacal light
uat:
- Zodiacal cloud
- Interplanetary dust
- Doppler shift
- Night sky brightness
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/desi-sky-zodiacal-dust-motion/figure.webp
  figure_caption: 'Top: average evening-side sky spectrum minus average morning-side spectrum (blue), and the pattern a Doppler shift makes in sunlight (black). The part shown matches better than average (correlation 0.80; 0.63 over the whole range). Bottom: shift against angle from the Sun, DESI (circles) and WHAM (diamonds). Zero for DESI is set midway between evening and morning. Green: model dust discs.'
coords: null
identifiers:
- Zodiacal light
- DESI DR1 sky spectra
summary_rows:
- label: 90 to 120° from the Sun
  value: 17 to 22 km/s, evening minus morning
  dim: 80 + 138 exposures; dust at rest would give 56
- label: Same, WHAM 2004
  value: 24 km/s
  dim: mean of 3 + 6 directions
- label: 30 to 45° above or below the plane
  value: 8 to 13 km/s
  dim: 90 to 140° from the Sun along the plane; 69 + 32 exposures
- label: Control, moonlit sky
  value: 0.2 ± 0.1 km/s
  dim: height of the evening-to-morning curve; 10 to 11 km/s in dark sky
reproduce:
  command: 'cd findings/code/desi-sky-zodiacal-dust-motion/ && uv run --with numpy python analyse.py'
  files:
  - path: findings/code/desi-sky-zodiacal-dust-motion/README.md
    label: What each file is, and what is weak
  - path: findings/code/desi-sky-zodiacal-dust-motion/analyse.py
    label: Nearly every number on this page, from the tables
  - path: findings/code/desi-sky-zodiacal-dust-motion/exposures.csv
    label: Direction and speed for each exposure
  - path: findings/code/desi-sky-zodiacal-dust-motion/stacks_plane.csv
    label: Average spectra near the planets' plane
  - path: findings/code/desi-sky-zodiacal-dust-motion/stacks_high.csv
    label: Average spectra at four heights
  - path: findings/code/desi-sky-zodiacal-dust-motion/stack_errors.csv
    label: Errors of the averages
  - path: findings/code/desi-sky-zodiacal-dust-motion/planted.csv
    label: Test with made-up spectra
  - path: findings/code/desi-sky-zodiacal-dust-motion/spectrographs.csv
    label: Ten spectrographs one by one
  - path: findings/code/desi-sky-zodiacal-dust-motion/moonlit.csv
    label: Moonlit control
  - path: findings/code/desi-sky-zodiacal-dust-motion/wham.csv
    label: WHAM speeds from Reynolds et al. 2004
  - path: findings/code/desi-sky-zodiacal-dust-motion/disc_models.csv
    label: Model discs at the observed fields
  - path: findings/code/desi-sky-zodiacal-dust-motion/model_grid.csv
    label: Grid of model discs
  - path: findings/code/desi-sky-zodiacal-dust-motion/dust_model.py
    label: Makes the disc models
  - path: findings/code/desi-sky-zodiacal-dust-motion/starlight.py
    label: Fits the share of starlight
  - path: findings/code/desi-sky-zodiacal-dust-motion/fetch_sky.py
    label: Downloads the DESI sky spectra
  - path: findings/code/desi-sky-zodiacal-dust-motion/make_stacks.py
    label: Makes the averages
  - path: findings/code/desi-sky-zodiacal-dust-motion/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public DESI DR1 sky files from the Amazon bucket and the TSIS-1 solar atlas. The raw files and the three fitting programs are not attached.
credit:
  observed_by: DESI Collaboration, Mayall 4-meter Telescope, Kitt Peak
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Reynolds, Madsen & Moseley (2004) and earlier observers since the 1960s, with dedicated observations. Haden Wasserbaech, working with Claude AI agents, for the DESI sky spectra. Huestis et al. (2001) announced the same kind of analysis of sky spectra from the Keck telescope and others.'
data:
  survey: DESI
  release: Data Release 1 (iron), sky spectra of 2020-12-14 to 2022-06-10
  usage_rules: 'DESI DR1: DESI Collaboration et al. 2026, AJ 171, 285, CC BY 4.0; averaged and normalised by us; full acknowledgement text in the README. Solar atlas: TSIS-1 HSRS version 2, Coddington et al. 2021, LASP. WHAM speeds: Reynolds et al. 2004, table 1. Star map: ESA Gaia DR3, Gaia DPAC.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries and pull requests
  - ADS abstracts and full text, arXiv, papers citing Reynolds et al. 2004
  - GitHub repositories and code, VizieR, web search
  result: 'The motion of the dust was known: Hicks, May & Reay 1974; East & Reay 1984; Reynolds et al. 2004 (arXiv:astro-ph/0405529); Madsen et al. 2007; models by Ipatov et al. 2008 (arXiv:0711.3494). Mann et al. 2021 (conference abstract) announced a new three-year WHAM campaign on the same motion. Huestis et al. 2001 (conference abstract) announced such an analysis of sky spectra from Keck and other telescopes; we found no published result. We found no use of DESI or SDSS sky spectra for it. Saydjari et al. 2026 (arXiv:2608.28740) use DESI sky fibres for light from the Milky Way. Not searched: Zenodo for this topic, theses in full.'
reported_to: not yet
---

## Plain-language summary
Even a moonless sky holds some sunlight, scattered by dust between the planets. DESI, a galaxy survey, records this light in fibres pointed at blank sky and subtracts it. We used it. Dark lines in the sunlight are shifted to the red in the evening sky and to the blue in the morning sky. Because the Earth moves, dust standing still would do the same, but two to three times as strongly. So the dust moves along with us, around the Sun in the same direction as the Earth.

## Earlier work
Dedicated observations have measured this since the 1960s, among them Hicks et al. (1974), East & Reay (1984) and WHAM (Reynolds et al. 2004). Huestis et al. (2001) announced the same kind of analysis of Keck sky spectra; we found no published result. Ours confirms the direction of the motion with data taken for another purpose. At 90–120° our shifts are 2 to 7 km/s smaller than WHAM's; we have not explained that.

## Method
We compared the solar lines in 3,753 dark exposures from 290 nights with a solar atlas. Three separate programs fitted the exposures one by one (the third 3,642 of them). As a fourth way, we subtracted the average morning spectrum from the average evening one. The ranges cover all of these, including 15 versions of the averaging.

## Results
Evening minus morning, within 10° of the planets' plane:

| Angle from the Sun | DESI (km/s) | WHAM | Dust at rest | Stars |
| :--- | :--- | :--- | :--- | :--- |
| 90–120° | 17–22 | 24 | 56 | 46–56 |
| 120–140° | 13–19 | 18 | 45 | 40–47 |
| 140–160° | 9–14 | 13 | 30 | 23–32 |

At 30–45° above or below the plane the shift is still 8–13 km/s (90–140° from the Sun along the plane).

| Ruled out | Test |
| :--- | :--- |
| Mostly stars or dust at rest | They would show two to three times the shift at 90–120° |
| Drift of the instrument | Moonlit sky shows no such trend (height of the evening-to-morning curve 0.2 ± 0.1 km/s, against 10–11 in dark sky) |
| One bad spectrograph | All ten agree: 20.1 to 21.2 km/s at 90–120° |
| Chance | With pointings swapped between nights, the same curve is at most 3 km/s high in 1,000 trials |

## Limits
- Only differences count. The zero of speed is uncertain by several km/s.
- The direction is firm, the size less so. With DESI's own moonlit sky in place of the solar atlas, our averages give 16 to 18 km/s at 90–120°, near the low end of our range.
- Some starlight is mixed in. Near the plane our fits give 4 to 17% of the light that carries solar lines; without it, the dust alone would show 11 to 19 km/s at 90–120°. For this reason we make no claim about how thick the dust cloud is.
- In our simulation, DESI's own wavelength calibration removes 4 to 16% of such a shift. We did not correct for it.
- We chose the final averaging method after seeing that parts of the spectrum disagreed; `analyse.py` prints all 15 versions.

## Corrections
- 2026-12-27: The title now says that this confirms a known motion, and the short description gives the measured shift. The measurements are unchanged.
