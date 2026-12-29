---
id: nuclear-outburst-j041527-year-long-plateau-hendrik
name: 'Galaxy core became 36 times brighter in 2017 and stayed bright for at least 500 days'
short_description: 'Outburst of a galactic nucleus with a long plateau and a strong infrared echo; no earlier report found'
claim: 'The nucleus of the spiral galaxy WISEA J041527.14-370120.7 brightened in Gaia G from about 21.5 to 17.6 between March and November 2017. It then faded by less than one magnitude and stayed near G = 18.4 for at least 500 days, until the end of the Gaia DR4 data. The infrared brightness at 4.6 micrometers rose by a factor of 6.7 and was still about 3 times the earlier level in January 2024. No earlier report of this outburst was found. A tidal disruption event of unusual length or an active nucleus that switched on are both possible.'
claim_type: discovery
status: candidate
kind: 'nuclear outburst, long-lasting'
uat:
- Active galactic nuclei
- Tidal disruption
- Transient sources
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/nuclear-outburst-j041527-year-long-plateau-hendrik/context.webp
  figure: findings/assets/nuclear-outburst-j041527-year-long-plateau-hendrik/figure.webp
  cutout_label: Legacy Surveys color image of the host galaxy, north up, east left
  fov_arcsec: 60
coords:
  ra_deg: 63.863117
  dec_deg: -37.022488
  epoch_mjd: 58075.5
identifiers:
- 'WISEA J041527.14-370120.7'
- 'Gaia DR4 4868782971222165632'
summary_rows:
- label: 'brightening'
  value: 'factor of 36 in the Gaia G band'
  dim: 'G = 21.48 (median 2014 to March 2017) to 17.60 (18 November 2017)'
- label: 'plateau'
  value: '500 days at G = 18.43, scatter 0.06 mag'
  dim: '17 Gaia visits, July 2018 to November 2019; the data end there'
- label: 'infrared'
  value: '5.5 times brighter at 3.4 and 6.7 times at 4.6 micrometers'
  dim: 'NEOWISE; January 2024 still 2.0 and 3.1 times the earlier level'
- label: 'position'
  value: 'at the center of the galaxy'
  dim: 'Dark Energy Camera difference images, January 2018'
- label: 'spectrum'
  value: 'one broad line at 732 nm, probably H-alpha at redshift 0.12'
  dim: 'Gaia DR4 mean spectrum, very low resolution'
- label: 'redshift'
  value: '0.12 to 0.18, uncertain'
  dim: 'single line in the Gaia spectrum against the photometric redshift of 0.18 +- 0.02'
- label: 'infrared energy'
  value: 'about 1.5e52 erg for redshift 0.12, 3.7e52 erg for 0.18'
  dim: 'blackbody through two NEOWISE bands; an estimate'
- label: 'not checked'
  value: 'SIMBAD, ATLAS and ASAS-SN could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026'
reproduce:
  command: uv run --with numpy python findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/reproduce.py
  files:
  - path: findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/gaia.csv
    label: 'Gaia DR4, median per visit'
  - path: findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/neowise.csv
    label: 'NEOWISE, median per visit'
  - path: findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/decam.csv
    label: 'Dark Energy Camera, change against a reference image'
  - path: findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/gaia_spectrum.csv
    label: 'Gaia DR4 mean spectrum, 645 to 930 nm'
  - path: findings/code/nuclear-outburst-j041527-year-long-plateau-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, NEOWISE single exposures, Dark Energy Camera exposures of the Legacy Surveys'
credit:
  observed_by: 'Gaia (ESA); NEOWISE (NASA); Dark Energy Camera'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: 'Gaia DR4, NEOWISE, Legacy Surveys'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and all retrievable pull request heads'
  - 'Transient Name Server, public copy of 29 December 2026'
  - 'Gaia Science Alerts, Rochester supernova list, VSX, NED (listed only as a galaxy)'
  - 'WISE-VAULT catalog of infrared variability (Zenodo 23682572): not included'
  - 'arXiv 2612.10806 (nuclear transients in Gaia DR4), OpenAlex, Zenodo'
  result: 'No report of this outburst was found. SIMBAD, ATLAS and ASAS-SN could not be checked.'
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
        points: [[2014.714, 21.294], [2014.827, 21.431], [2014.952, 21.487], [2015.024, 21.422], [2015.109, 21.211], [2015.207, 21.483], [2015.259, 21.587], [2015.53, 21.457], [2015.69, 21.561], [2015.801, 21.649], [2015.864, 21.428], [2016.062, 21.648], [2016.243, 21.263], [2016.842, 21.845], [2017.169, 21.539], [2017.678, 20.048], [2017.757, 17.68], [2017.881, 17.598], [2017.945, 17.769], [2018.048, 18.063], [2018.199, 18.245], [2018.311, 18.174], [2018.35, 18.181], [2018.468, 18.243], [2018.524, 18.355], [2018.625, 18.414], [2018.718, 18.286], [2018.791, 18.369], [2018.917, 18.489], [2018.985, 18.491], [2019.079, 18.472], [2019.172, 18.448], [2019.229, 18.407], [2019.344, 18.428], [2019.382, 18.46], [2019.499, 18.405], [2019.586, 18.361], [2019.684, 18.433], [2019.742, 18.48], [2019.855, 18.468], [2019.892, 18.469]]
      - label: 'NEOWISE, 4.6 micrometers'
        style: points
        points: [[2014.1, 13.44], [2014.619, 13.54], [2015.088, 13.57], [2015.616, 13.65], [2016.074, 13.69], [2016.613, 13.62], [2017.068, 13.66], [2017.611, 13.71], [2018.051, 11.91], [2018.615, 11.6], [2019.051, 11.57], [2019.612, 11.56], [2020.048, 11.59], [2020.613, 11.68], [2021.046, 11.83], [2021.614, 11.95], [2022.05, 12.06], [2022.612, 12.31], [2023.047, 12.38], [2023.616, 12.41], [2024.048, 12.41]]
---

## Plain-language summary

In 2017 the center of a spiral galaxy suddenly became 36 times brighter. Flares like this usually fade within a year. This one stayed at about half its peak brightness for at least 500 days. Dust near the center was heated and still glowed in 2024. The cause is very likely a supermassive black hole that suddenly received much more gas, either from a torn star or from a new steady flow.

## Methods

The object stood out in a search for unusual Gaia DR4 light curves. I read the Gaia light curve and NEOWISE data again independently, calibrated the Gaia spectrum with GaiaXPy, and compared Dark Energy Camera images from before and after. One Gaia visit has false BP and RP values; colors are not used here.

## Results

| Date | Gaia G | 4.6 micrometers |
|---|---:|---:|
| 2014 to March 2017 | 21.48 | 13.63 |
| 5 September 2017 | 20.05 | 13.7 (August) |
| 18 November 2017 | 17.60 | |
| January 2018 | 18.06 | 11.91 |
| July 2018 to November 2019 | 18.43 | 11.57 to 11.60 |
| January 2024 | no data | 12.41 |

The dust temperature fell from about 1700 K to about 850 K.

## Discussion

Reasons for caution:

- **Distance.** The redshift rests on one line in a coarse spectrum. The photometric redshift is higher. The energies change by a factor of about 2.5 between the two.
- **Earlier activity.** The infrared color before the outburst (W1-W2 = 0.5) allows a weakly active nucleus.
- **Gaia before the outburst.** The quiet level includes light of the galaxy, so the nucleus itself brightened by at least the factor given.
- **Known relatives.** Similar flares have been described, for example AT 2017bgt.
- **After 2019.** I have no optical measurement after November 2019, so the end of the plateau is unknown.

A spectrum of the nucleus would give the redshift and show whether broad lines or Bowen lines are present.
