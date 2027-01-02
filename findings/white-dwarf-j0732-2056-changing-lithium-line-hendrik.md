---
id: white-dwarf-j0732-2056-changing-lithium-line-hendrik
name: 'White dwarf LSPM J0732+2056 shows a line at the place of lithium that changes from night to night'
short_description: 'SDSS-V spectra: carbon bands stay, a 6710 Angstrom line varies between about 1 and 14 Angstrom'
claim: 'The cool white dwarf LSPM J0732+2056 (75 pc, G 19.1) shows blueshifted carbon bands and a line at 6709.9 +- 1.0 Angstrom that fits lithium (6709.6). In four nights of March 2021 the equivalent width is 3.4, 8.2, 14.0 and 3.3 Angstrom, and a constant line is ruled out (chi2 70 for 3 degrees of freedom). Lithium spread unevenly over a rotating star is the likely reading. The star is cataloged as type DA, and no earlier mention of carbon, lithium or changes was found.'
claim_type: discovery
status: candidate
kind: 'white dwarf with a variable metal line'
uat:
- White dwarf stars
- DQ stars
- Stellar abundances
- Stellar rotation
- Spectroscopy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/white-dwarf-j0732-2056-changing-lithium-line-hendrik/context.jpg
  figure: findings/assets/white-dwarf-j0732-2056-changing-lithium-line-hendrik/figure.webp
  cutout_label: 'Color image, north up. The box marks the white dwarf'
  fov_arcsec: 60
coords:
  ra_deg: 113.11325
  dec_deg: 20.93579
  epoch_mjd: 59293
identifiers:
- 'LSPM J0732+2056'
- 'Gaia DR3 864943569460727040'
summary_rows:
- label: 'line strength, 2 / 3 / 20 / 21 March 2021'
  value: '3.4 +- 1.4, 8.2 +- 1.0, 14.0 +- 1.0, 3.3 +- 0.9 Angstrom'
  dim: 'own measurement; the search agrees within the errors'
- label: 'January 2025'
  value: '8.7 +- 1.2 and 0.8 +- 0.9 Angstrom'
  dim: 'two consecutive nights, measured by the search'
- label: 'constant line'
  value: 'ruled out, chi2 70 for 3 degrees of freedom'
  dim: 'the search gets 130 for 9 over ten nights'
- label: 'comparison'
  value: 'strongest change among 406 stars of the same field'
  dim: 'other stars scatter by about 0.7 Angstrom'
- label: 'line position'
  value: '6709.9 +- 1.0 Angstrom'
  dim: 'lithium 6709.6 in vacuum'
reproduce:
  command: uv run --with numpy python findings/code/white-dwarf-j0732-2056-changing-lithium-line-hendrik/reproduce.py
  files:
  - path: findings/code/white-dwarf-j0732-2056-changing-lithium-line-hendrik/reproduce.py
    label: 'Measures the line and two control windows'
  - path: findings/code/white-dwarf-j0732-2056-changing-lithium-line-hendrik/spectra.csv
    label: 'SDSS-V BOSS spectra of the four nights, 4150 to 8600 Angstrom'
  repo: null
  data_inputs: 'SDSS-V DR20 BOSS spectra, field 15286, MJD 59275 to 59294'
credit:
  observed_by: 'SDSS-V; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for spectra that change between visits'
data:
  survey: 'SDSS-V'
  release: 'SDSS DR20'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Known white dwarf, listed as DA in SIMBAD. Carbon, lithium and the changes are not described as far as we found.'
reported_to: not yet
---

## Plain-language summary

Lithium does not belong in a white dwarf. In the few known cases it probably comes from planets or asteroids that fell onto the star. Here a line at the place of lithium is strong on one night and almost gone on the next. If the star rotates and the lithium sits in one spot, that is what we would see.

## Methods

The search looked at individual SDSS-V exposures for stars that change between visits. I measured the line again with separate code in the original field files of four nights: a straight line through the neighborhood, then the missing light within 30 Angstrom. The same was done for all other stars in these files.

## Results

- **The line changes, the carbon stays.** The bands near 4620, 5030 and 5450 Angstrom are there every night, so it is always the same star.
- **It is not the instrument.** Neighboring fibers show nothing at this wavelength. Eleven other carbon white dwarfs don't have the line.
- **Control windows.** At 7065 Angstrom nothing varies significantly. At 6430 one night deviates by -4.0 +- 1.2, so the errors are somewhat too small. That is far less than the change of the line.

## Discussion

- **One line only.** Lithium rests on a single line. Another absorber at the same place can't be excluded.
- **Not split hydrogen.** A field of about 7 million gauss moves one part of H alpha to 6710 Angstrom, but also an equal part to about 6415. On the two strong nights that place shows -0.8 +- 0.8 Angstrom, where about 11 would be expected.
- **Uneven surface.** Spots of other metals held by magnetic fields are known on a few white dwarfs. We found no case with lithium. A magnetic field is not shown here.
- **No period yet.** Ten nights are too few to find the rotation, and ZTF and Gaia show no clear rhythm.
- **One survey.** All spectra come from SDSS-V. A series over one or two nights with a large telescope would settle it.
