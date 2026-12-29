---
id: supernova-gaia15aat-year-long-plateau-hendrik
name: 'Supernova Gaia15aat stayed almost equally bright for most of a year'
short_description: 'A known supernova without a hydrogen peak faded far too slowly for radioactive decay alone'
claim: 'The known supernova Gaia15aat = PS1-14jb (z = 0.0477) varied by less than a factor of about two in red light over 327 days in 2014. From March to October 2015 it faded by about 0.42 mag per 100 days with the galaxy light subtracted, less than half the rate of cobalt-56 decay. Radioactivity alone would need more than about seven solar masses of nickel-56 in autumn 2015, so an additional energy source is likely. The object, its class as a core-collapse supernova and its Gaia alert light curve are known; new are the combination with Pan-STARRS, the Gaia DR4 spectrum and the energy estimate.'
claim_type: 'new property of a known object'
status: candidate
kind: 'supernova, probably without hydrogen, long-lasting'
uat:
- Core-collapse supernovae
- Type Ic supernovae
- Transient sources
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/supernova-gaia15aat-year-long-plateau-hendrik/context.webp
  figure: findings/assets/supernova-gaia15aat-year-long-plateau-hendrik/figure.webp
  cutout_label: Legacy Survey, north up, east left
  fov_arcsec: 60
  cutouts:
  - src: findings/assets/supernova-gaia15aat-year-long-plateau-hendrik/before-after.webp
    label: 'Pan-STARRS i band, March 2013 and April 2014, 40 arcsec wide'
coords:
  ra_deg: 198.118465
  dec_deg: 41.866210
  epoch_mjd: 56677.65
identifiers:
- 'Gaia15aat'
- 'PS1-14jb'
- 'Gaia DR4 1525926980338173952'
summary_rows:
- label: 'bright phase'
  value: 'at least 327 days within a factor of about 1.8 in red light'
  dim: 'Pan-STARRS January to April 2014, Gaia August to December 2014; different filters, gap from May to July 2014'
- label: 'brightest measurement'
  value: 'absolute magnitude about -18.8'
  dim: 'i band, 10 April 2014; the true maximum may have been missed'
- label: 'decline in 2015'
  value: '0.42 mag per 100 days (rest frame)'
  dim: 'March to October 2015, galaxy light subtracted; cobalt-56 decay alone gives 0.98'
- label: 'nickel-56 needed without another source'
  value: 'more than about 7 solar masses in autumn 2015'
  dim: 'cautious case with galaxy light subtracted; luminosity uncertain by a factor of 1.5 to 2'
- label: 'spectrum'
  value: 'broad oxygen and calcium peaks, no hydrogen peak'
  dim: 'Gaia DR4 mean BP/RP spectrum, very low resolution'
- label: 'host galaxy'
  value: 'z = 0.0477, supernova 5.1 arcsec from its center'
  dim: 'NED; about 5 kiloparsecs in projection'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026 (20 arcsec)'
reproduce:
  command: uv run --with numpy python findings/code/supernova-gaia15aat-year-long-plateau-hendrik/reproduce.py
  files:
  - path: findings/code/supernova-gaia15aat-year-long-plateau-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/supernova-gaia15aat-year-long-plateau-hendrik/gaia.csv
    label: 'Gaia DR4 brightness, median per visit'
  - path: findings/code/supernova-gaia15aat-year-long-plateau-hendrik/panstarrs.csv
    label: 'Pan-STARRS aperture photometry against field stars'
  - path: findings/code/supernova-gaia15aat-year-long-plateau-hendrik/gaia_spectrum.csv
    label: 'Gaia DR4 mean spectrum, 560 to 980 nm'
  - path: findings/code/supernova-gaia15aat-year-long-plateau-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, Pan-STARRS single exposures, Legacy Survey'
credit:
  observed_by: 'Gaia (ESA); Pan-STARRS; Legacy Surveys'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: 'Gaia DR4, Pan-STARRS, Legacy Survey'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and all retrievable pull request heads'
  - 'NED'
  - 'Gaia Science Alerts page of Gaia15aat'
  - 'Transient Name Server, public copy of 29 December 2026'
  - 'OpenAlex, arXiv, Zenodo, web search'
  result: 'The supernova is known: Gaia alert of 17 January 2015, class CCSN, ATel 7177. The Gaia alert page already shows the brightness from August 2014 to March 2016. No publication on its long duration or energy was found. The text of ATel 7177 was not available to us. SIMBAD could not be checked.'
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
        points: [[2014.588, 18.389], [2014.67, 18.52], [2014.691, 18.526], [2014.797, 18.653], [2014.854, 18.739], [2014.95, 18.835], [2015.046, 18.964], [2015.091, 19.291], [2015.223, 19.669], [2015.354, 19.799], [2015.507, 19.911], [2015.628, 20.068], [2015.669, 20.139], [2015.829, 20.195], [2015.896, 20.401], [2015.979, 20.644], [2016.118, 21.109], [2016.246, 21.059], [2016.691, 20.902]]
      - label: 'Pan-STARRS, red filters'
        style: points
        points: [[2014.054, 18.32], [2014.141, 18.24], [2014.272, 17.85]]
---

## Plain-language summary

This supernova in a small galaxy about 650 million light-years away has been known since 2014. Most supernovae fade clearly within a few months. This one stayed almost equally bright for most of a year and was still visible in late 2015. The usual heating by radioactive metals cannot explain that.

## Introduction

After an explosion, a supernova without hydrogen is mainly heated by radioactive nickel and cobalt. Once that is the only source, the light drops by about one magnitude every 100 days. A few known cases fade more slowly, for example SN 2010mb. Two explanations are discussed: a young, fast-spinning magnetar inside, or a collision with gas the star had shed before.

## Methods

The object stood out in a search for slowly fading supernovae in Gaia DR4. I measured it in the single Pan-STARRS exposures through a 1.5 arcsec aperture, calibrated on 10 to 12 field stars, and calibrated the Gaia mean spectrum with GaiaXPy. For the energy estimate I assumed a bolometric factor of 1.5 on the Gaia band and full trapping of the radioactive energy, with the explosion at the first detection. An earlier explosion or leaking gamma rays would require even more nickel.

## Results

| Date | Brightness | Source |
|---|---:|---|
| 2010 to July 2013 | not visible | Pan-STARRS |
| 20 January 2014 | 18.32 (z) | Pan-STARRS |
| 21 February 2014 | 18.24 (r) | Pan-STARRS |
| 10 April 2014 | 17.85 (i) | Pan-STARRS |
| 3 August 2014 | 18.39 (G) | Gaia |
| 14 December 2014 | 18.83 (G) | Gaia |
| 23 March 2015 | 19.67 (G) | Gaia |
| 30 October 2015 | 20.20 (G) | Gaia |

The mean spectrum shows broad peaks at the positions of [O I] 630, [Ca II] 730, O I 777 and the calcium triplet at the redshift of the galaxy. There is no peak at H-alpha.

## Discussion

Reasons for caution:

- **Known supernova.** The class and the later part of the light curve were public before. Only the long view and the energy estimate are new.
- **Galaxy light.** From 2016 on, Gaia levels off near G = 21, which is mostly the galaxy. I subtracted this level completely and do not use the 2016 points.
- **Gaps and filters.** Nothing was observed between July 2013 and January 2014 or between May and July 2014. The bright phase combines z, r, i and G.
- **Hydrogen.** The Gaia spectrum has a resolution of only 20 to 40 nm. Weak or narrow hydrogen lines, and so a collision with hydrogen-rich gas, are not excluded.
- **Not a record.** The total radiated energy, a few times 10^50 erg, is well below that of superluminous supernovae.

A classic spectrum from 2015, if one exists in an archive, would show whether the supernova hit surrounding gas.
