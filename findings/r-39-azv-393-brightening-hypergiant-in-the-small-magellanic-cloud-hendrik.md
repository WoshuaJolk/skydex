---
id: r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik
name: 'R 39 (AzV 393): hypergiant in the Small Magellanic Cloud, 1.1 mag brighter in the infrared from 2014 to 2024'
short_description: 'A blue hypergiant grows brighter and redder since 2016, possibly the start of an S Doradus outburst'
claim: 'The blue hypergiant R 39 (AzV 393) in the Small Magellanic Cloud has brightened since about 2016. In Gaia red light it went from 11.5 mag in 2014 and 2015 to 11.3 mag in 2019. At 3.4 micron NEOWISE shows a rise from 11.44 mag in May 2014 to 10.33 mag in May 2024, half of it within the last year. The slow change over years and the redder color fit an S Doradus phase of a luminous blue variable. Without a spectrum from the bright phase this is a candidate only.'
claim_type: discovery
status: candidate
kind: 'S Doradus variable candidate'
uat:
- Luminous blue variable stars
- Hypergiant stars
- Small Magellanic Cloud
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/context.jpg
  figure: findings/assets/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/lightcurve.webp
  cutout_label: 'The star in the box, SkyMapper survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 16.48467
  dec_deg: -72.32911
  epoch_mjd: 60430
identifiers:
- 'R 39'
- 'AzV 393'
- 'Sk 124'
- 'SMC V1961'
- 'Gaia DR4 4687488965713758336'
summary_rows:
- label: 'Gaia RP'
  value: '11.49 to 11.52 mag in 2014-2016, 11.32 in 2019'
  dim: 'yearly medians'
- label: 'NEOWISE 3.4 micron'
  value: '11.44 mag in May 2014, 10.33 in May 2024'
  dim: 'a factor of 2.8'
- label: 'NEOWISE 4.6 micron'
  value: '11.39 to 10.22 mag'
  dim: ''
- label: 'AllWISE 2010, 3.4 micron'
  value: '11.19 mag'
  dim: 'so the rise since 2010 is about 0.9 mag'
- label: 'visual magnitude'
  value: '11.43 in 1971-72; about 11.23 in 2003'
  dim: 'Ardeberg and Maurice 1977; own medians of ASAS data'
reproduce:
  command: uv run --with numpy python findings/code/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/reproduce.py
  files:
  - path: findings/code/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/reproduce.py
    label: 'Prints the brightness by year and the rise'
  - path: findings/code/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/gaia_rp.csv
    label: 'Gaia DR4 single measurements in red light'
  - path: findings/code/r-39-azv-393-brightening-hypergiant-in-the-small-magellanic-cloud-hendrik/neowise.csv
    label: 'NEOWISE half-year means at 3.4 and 4.6 micron, own reduction'
  repo: null
  data_inputs: 'Gaia DR4 epoch photometry; NEOWISE single exposures; TESS; SPHEREx'
credit:
  observed_by: 'Gaia; NEOWISE; TESS; SPHEREx'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), brightness history of 8058 supergiants in both Magellanic Clouds'
data:
  survey: 'Gaia'
  release: 'DR4, and NEOWISE to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD, GCVS extragalactic volume and VSX'
  - 'about 20 papers on this star and on luminous blue variables'
  - 'OpenAlex and Zenodo'
  result: 'The star is well known, and its variability is not new: Ardeberg and Maurice (1977) suspected changes of 0.1 mag, the GCVS lists it as SMC V1961, and WISE-based catalogs give an amplitude of about 0.35 mag at 3.4 micron. Recent spectra classify it as a B3 Ia+ hypergiant with an unusually strong wind. No report of the rise since 2016 or of a luminous blue variable label was found (31 Dec 2026). Several older papers and ATel, theses and amateur data could not be searched properly.'
reported_to: not yet
---

## Plain-language summary

R 39 is one of the brightest stars in a neighboring galaxy. For about ten years it has been getting brighter and redder. Some very massive stars do this when they swell and cool for years. In the Small Magellanic Cloud only one star, R 40, is undisputed as such a case.

## Results

- **Same trend in two missions.** Gaia and NEOWISE rise together. TESS and SPHEREx, tied to the Gaia scale, continue the trend in red light to about 11.0 mag in 2023 to 2025.
- **Unusual among its kind.** According to the search, none of 380 blue supergiants used for comparison rose even a quarter as much.

## Discussion

- **Not constant before.** The star was also about 0.2 mag brighter around 2003.
- **A disk instead.** A gas disk could cause part of the infrared light.
- **Name.** SIMBAD also calls the star LHA 115-S 45. Ardeberg and Maurice (1977) argue that this name belongs to a small nebula about 40 arcsec away.

A new spectrum and a current visual magnitude would show whether the star has really cooled.
