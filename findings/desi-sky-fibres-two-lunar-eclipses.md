---
id: desi-sky-fibres-two-lunar-eclipses
name: "Two lunar eclipses in DESI's blank-sky fibres: the Moon's fading shows, the ozone of the Earth's rim does not"
short_description: "DESI's sky fibres caught two lunar eclipses, but night-sky glow hides the ozone of the Earth's rim"
claim: "Null result, and not a limit: in DESI DR1 blank-sky spectra from the lunar eclipses of 2021-11-19 and 2022-05-16, neither the ozone of the Earth's rim nor the Doppler shift from the Earth covering one side of the turning Sun can be told apart from ordinary effects. In the best exposure (2022-05-16, 05:28 UT) the dip at 600 nm is 1.6, 2.4 or 3.4%, depending on the dark sky subtracted. The Earth's rim should add 0.7%, the lower Moon about as much, and ordinary full-Moon nights scatter by 1.0 to 1.5%, so a signal of the expected size would have gone unnoticed."
claim_type: null-result
kind: 'null search: Earth as a transiting planet'
uat:
- Lunar eclipses
- Transmission spectroscopy
- Earth atmosphere
- Night sky brightness
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/desi-sky-fibres-two-lunar-eclipses/figure.webp
  figure_caption: "Top left: moonlight in DESI's sky fibres during the 2022 eclipse. Top right: ozone above Kitt Peak on ordinary full-Moon nights. Bottom: the dip at 600 nm in the 05:28 UT eclipse exposure with three dark skies, and ordinary nights (grey; 26 pairs with a much lower Moon lie outside the plot)."
identifiers:
- DESI DR1 exposure 134915
- DESI DR1 exposure 134913
- DESI DR1 exposure 109370
summary_rows:
- label: Exposures during the eclipses
  value: '27'
  dim: 13 on 2021-11-19, 14 on 2022-05-16
- label: Ozone dip, 05:28 UT
  value: 1.6, 2.4 or 3.4%
  dim: three dark skies; expected from the Earth's rim 0.7%
- label: Ordinary full-Moon nights
  value: scatter 1.0 to 1.5%
  dim: 321 pairs of exposures, 17 nights
reproduce:
  command: 'cd findings/code/desi-sky-fibres-two-lunar-eclipses/ && uv run --with numpy python check_numbers.py'
  files:
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/README.md
    label: What each file is, and the history of the analysis
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/check_numbers.py
    label: Recomputes the quoted numbers from the tables
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/measure.py
    label: Measures the dips from DESI's public files
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/line_shift.py
    label: Measures the Doppler shifts of 2021-11-19 from DESI's public files
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/model.py
    label: Expected light, ozone dip and Doppler shift
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/make_figure.py
    label: Draws the figure from the tables
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/exposures.csv
    label: The eclipse exposures
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/expected.csv
    label: Model values per exposure
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/eclipse_dips.csv
    label: Dips measured on the eclipse nights
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/ordinary_pairs.csv
    label: Dips measured on ordinary nights
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/ordinary_ozone_curve.csv
    label: Ozone curve of ordinary nights
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/dark_sky_changes.csv
    label: Test with planted moonlight
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/line_shifts.csv
    label: Doppler shifts
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/lamp_lines.csv
    label: Lamp lines on 2021-11-19
  - path: findings/code/desi-sky-fibres-two-lunar-eclipses/moonless_exposures.csv
    label: The moonless exposures used as dark sky
  repo: null
  data_inputs: DESI DR1 sky files (sky-*.fits.gz), read from the public bucket desidata on Amazon S3. They are not attached.
credit:
  observed_by: DESI Collaboration (Mayall 4-metre telescope, Kitt Peak)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents
data:
  survey: DESI
  release: DESI DR1 (iron), sky models of single exposures
  usage_rules: 'Public data. DESI DR1: DESI Collaboration et al. 2026, AJ 171, 285 (CC BY 4.0; acknowledgement text at data.desi.lbl.gov/doc/acknowledgments). Ozone cross-section: Gorshelev et al. 2014 (AMT 7, 609) and Serdyuchenko et al. 2014 (AMT 7, 625).'
known_check:
  date: '2026-12-27'
  sources:
  - ADS (abstracts and full text), arXiv, web search
  - Skydex entries (2,627, copied 2026-12-26) and pull requests; GitHub repositories
  result: 'No use of a survey''s sky fibres for a lunar eclipse found. The Earth''s ozone and the Doppler effect of the Earth crossing the Sun have been measured from spectra of the Moon itself (papers named on the page). Not searched: Zenodo, whose search pages are closed to automated clients.'
reported_to: not yet
---

## Plain-language summary
During a lunar eclipse, some of the light on the Moon has passed through the rim of the Earth's atmosphere, where ozone removes a little orange light. We looked for that in moonlight scattered over the sky, which the galaxy survey DESI recorded during two eclipses. The Moon's fading is plain, but the glow of the night sky hides the ozone.

## Introduction
Pallé et al. (2009, Nature 459, 814), Vidal-Madjar et al. (2010, A&A 523, A57) and Arnold et al. (2014, A&A 564, A58) found ozone in spectra of the eclipsed Moon itself. Yan et al. (2015, ApJL 806, L23) measured the Doppler shift that arises when the Earth covers one side of the turning Sun. Arnold et al. (2026, A&A 710, A109) observed the 2021 eclipse in the near infrared. The fading of the moonlit sky has been recorded with light meters (for example Birriel & Adkins 2019, JAAVSO 47, 94).

## Methods
DESI DR1 has 27 exposures taken at least partly during these eclipses. We subtracted a moonless sky from each blank-sky spectrum, divided by an exposure outside the dark shadow from the same night, and measured the dip at 600 nm against 500 and 750 nm. The control, 321 pairs of exposures from 17 ordinary full-Moon nights, does show the ozone above Kitt Peak, which takes more light the lower the Moon stands: 170 to 410 Dobson units, depending on the smooth curve fitted (300 is typical).

## Results
On 2022-05-16 the moonlight was down to 1 to 2% at 04:49 UT and 29% at 05:28 (expected: 0.9% and 26%).

| Signal | Expected | Measured | Why it decides nothing |
|---|---|---|---|
| Ozone, 2022, 05:28 UT | 0.7%, plus 0.6 to 0.7% from the lower Moon | 1.6, 2.4 or 3.4% with three dark skies | the dark sky is a fifth of the light; ordinary nights scatter by 1.0 to 1.5% |
| Ozone, 2022, 04:49 UT | 8% | -26, +8 or +25% | the dark sky is over three quarters of the light |
| Ozone, 2021, 08:28 and 09:26 UT | 19 and 12% | -47 to -91% | cloud, and lamp lines up to 4.1 times as strong as usual |
| Doppler shift, 2021 | -0.98 to +0.94 km/s | -2.5 to +0.5 km/s (zero: the night's median) | seven exposures outside the shadow, where 0 is expected, gave +1.2 to -1.9 km/s (+1.2 to about 0 without the last, taken in the first light of dawn with the Moon 14 degrees up); cause not found |

A negative dip means extra light at 600 nm. Dips are for one tenth of the focal plane; the medians of all ten parts at 05:28 UT are 1.5, 2.4 and 4.0%.

## Discussion
- This is about the sensitivity of the method, not a limit on ozone. Detecting 0.7% at three sigma would need about five times less scatter.
- The 05:28 dip lies 0.3 to 4.0 times the ordinary scatter above ordinary nights, depending on the dark sky and on corrections for telescope height and Moon distance. The highest values come from the median of 120 moonless exposures, the lowest from the five nearest in date. Both fit this night badly (+25 and -26% at 04:49, where 8% is expected). With the same night's own dark sky it is 0.9 to 2.5 times.
- The dip also depends on the recipe: subtracting averages or medians of whole 10 nm bands, airglow lines included, instead of single pixels turns the 2.4% into 1.6 or 3.8%.
- The Doppler shifts lean the expected way in both eclipses (1.4 and 1.5 times the prediction). But the 1.5 rests on one exposure (0.6 without it), and the 2021 curve laid over twelve ordinary nights gives 1.8 on one of them.
- The dark skies were chosen after first results were seen.
- Expected values come from our own model of the atmosphere (300 Dobson units of ozone).
