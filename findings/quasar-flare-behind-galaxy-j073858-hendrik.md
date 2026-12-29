---
id: quasar-flare-behind-galaxy-j073858-hendrik
name: 'Sevenfold flare of a quasar next to a foreground galaxy (J0738-6957)'
short_description: A quasar beside a nearer galaxy brightened sevenfold and faded again
claim: 'The quasar Gaia DR4 5264666977523471872 rose from G = 19.6 to 17.3 between 2014 and April 2018 with a single sharp peak and was back at about its starting brightness in September 2021. It lies 4.3 arcsec from a much nearer elliptical galaxy. The object is known as a quasar candidate; the new property is the flare. Magnification by a star in the galaxy is one possible explanation, an ordinary quasar flare another.'
claim_type: 'new property of a known object'
status: candidate
kind: 'quasar flare, cause open'
uat:
- Quasars
- Gravitational microlensing
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/quasar-flare-behind-galaxy-j073858-hendrik/context.webp
  figure: findings/assets/quasar-flare-behind-galaxy-j073858-hendrik/figure.webp
  cutout_label: Legacy Survey, 60 arcsec wide, north up, east left
  fov_arcsec: 60
coords:
  ra_deg: 114.742829
  dec_deg: -69.962014
  epoch_mjd: 58222.0
identifiers:
- 'Gaia DR4 5264666977523471872'
- 'SMSS J073858.43-695743.5'
summary_rows:
- label: 'flare'
  value: 'about 7 times brighter'
  dim: 'G = 19.4 (typical 2014-2015) to 17.27 in April 2018'
- label: 'second instrument'
  value: 'SkyMapper, about 300 images'
  dim: 'the neighbouring galaxy stays constant within about 0.02 mag in the epoch averages'
- label: 'colour'
  value: 'equal rise in green and red'
  dim: '0.72 and 0.70 mag between 2015 and mid-2017'
- label: 'model comparison'
  value: 'a lopsided ordinary flare fits slightly better'
  dim: 'BIC about 160 against about 184 for a single-star lens'
- label: 'distances'
  value: 'galaxy z about 0.11, quasar z about 0.4-0.55'
  dim: 'photometric or flagged values; no spectra'
- label: 'chance of such a neighbour'
  value: 'about 0.4% for one of 9 similar flares'
  dim: 'calculated after the fact, so only indicative'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026 (20 arcsec)'
reproduce:
  command: uv run --with numpy --with scipy python findings/code/quasar-flare-behind-galaxy-j073858-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-flare-behind-galaxy-j073858-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/quasar-flare-behind-galaxy-j073858-hendrik/gaia.csv
    label: 'gaia measurements'
  - path: findings/code/quasar-flare-behind-galaxy-j073858-hendrik/skymapper.csv
    label: 'skymapper measurements'
  - path: findings/code/quasar-flare-behind-galaxy-j073858-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, SkyMapper DR4, NEOWISE, Legacy Survey DR10'
credit:
  observed_by: 'Gaia (ESA); SkyMapper; NEOWISE (NASA); Legacy Survey'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: 'Gaia DR4, SkyMapper DR4, NEOWISE, Legacy Survey DR10'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and all retrievable pull request heads'
  - 'VSX and other VizieR catalogues through the CfA mirror'
  - 'NED'
  - 'Transient Name Server, public copy of 29 December 2026'
  - 'Gaia Alerts'
  - 'OpenAlex, web search'
  result: 'No report of this flare was found. SIMBAD could not be checked.'
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    x_label: Year
    y_label: 'Brightness (magnitudes)'
    invert_y: true
    series:
      - label: 'Gaia, visible light'
        style: points
        points: [[2014.643, 19.569], [2014.853, 19.52], [2014.919, 19.46], [2015.014, 19.424], [2015.088, 19.325], [2015.178, 19.273], [2015.265, 19.239], [2015.355, 19.002], [2015.54, 19.374], [2015.618, 19.344], [2015.719, 19.197], [2015.786, 19.255], [2015.885, 19.196], [2016.047, 18.994], [2016.123, 19.076], [2016.213, 19.061], [2016.392, 19.124], [2016.479, 19.183], [2016.753, 18.848], [2016.918, 18.777], [2017.079, 18.809], [2017.248, 18.729], [2017.337, 18.562], [2017.514, 18.382], [2017.613, 18.29], [2017.685, 18.178], [2017.787, 18.114], [2017.852, 18.071], [2017.95, 18.155], [2018.02, 18.001], [2018.112, 17.771], [2018.194, 17.557], [2018.283, 17.265], [2018.373, 17.515], [2018.466, 17.598], [2018.549, 17.881], [2018.649, 18.044], [2018.719, 18.057], [2018.82, 17.986], [2018.885, 18.108], [2018.982, 18.18], [2019.145, 18.384], [2019.229, 18.436], [2019.319, 18.5], [2019.409, 18.51], [2019.503, 18.628], [2019.559, 18.471], [2019.742, 18.528], [2019.831, 18.544], [2019.917, 18.624], [2020.006, 18.731]]
---

## Plain-language summary

A distant quasar became about seven times brighter over a few years, peaked sharply in April 2018 and faded back. In the sky it sits right beside a much nearer galaxy. A star in that galaxy may have passed in front and acted as a lens, but the quasar may also have flared by itself.

## Introduction

Stars in a galaxy can briefly magnify a quasar behind it. This is well known where a galaxy splits the quasar into several images. Cases with a single image are hard to prove.

## Methods

I searched Gaia DR4 light curves of quasars for smooth single flares. For this quasar I measured about 300 SkyMapper images, fitting the quasar and the galaxy together, and compared a single-star lens with a lopsided flare.

## Results

| Date | Brightness (G or equivalent) |
|---|---:|
| 2014-2015 | about 19.4 |
| April 2018 | 17.27 |
| late 2019 | about 18.6 |
| September 2021 | about 19.4-19.5 |

In the infrared, quasar and galaxy together rose by only about 15%. Scaled to the quasar alone this is roughly 20-35%, much less than in visible light.

## Discussion

Reasons for caution:

- **An ordinary flare fits slightly better.** A lopsided flare beats the simplest lens model.
- **Shoulder in 2019-2020.** The decline paused, and the peak is sharper than a single-star lens predicts. A lens would need more than one star.
- **No spectra.** The distances of both the galaxy and the quasar are uncertain.
- **The time scale is short for a lens.** It asks for a very light star or a high speed.
- **After-the-fact probability.** The 0.4% chance of a bright neighbour was computed once the case had been noticed.

Spectra of the quasar and the galaxy would fix the distances and test the lens idea.
