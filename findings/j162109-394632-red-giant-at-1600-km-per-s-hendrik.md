---
id: j162109-394632-red-giant-at-1600-km-per-s-hendrik
name: 'SDSS J162109.60+394632.6: a red giant receding at 1,600 km/s, unbound from the Milky Way'
short_description: 'Hidden at the edge of the SDSS pipeline range at 1245 km/s; three calcium lines and TiO bands give 1600 km/s'
claim: 'The star SDSS J162109.60+394632.6 recedes at 1600 +- 20 km/s, about 1770 km/s as seen from the center of the Milky Way. The calcium triplet, H-alpha and the titanium oxide bands agree, and all eight partial spectra of the four exposures give 1530 to 1600 km/s. The SDSS pipeline lists it at 1245 km/s, the upper end of its allowed range for stars. The spectrum, infrared colors and Gaia DR4 parameters point to a red giant, probably 200 kpc away or more. No unbound red giant above 1000 km/s was found in the literature.'
claim_type: discovery
status: candidate
kind: 'hypervelocity red giant'
uat:
- Hypervelocity stars
- M giant stars
- Galactic halo
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/j162109-394632-red-giant-at-1600-km-per-s-hendrik/context.jpg
  figure: findings/assets/j162109-394632-red-giant-at-1600-km-per-s-hendrik/spectrum.webp
  cutout_label: 'The star in the box, Legacy Surveys, north up'
  fov_arcsec: 120
coords:
  ra_deg: 245.29
  dec_deg: 39.775713
  epoch_mjd: 58244
identifiers:
- 'SDSS J162109.60+394632.6'
- 'Gaia DR3 1380513883206452736'
- 'SDSS 10730-58244-850'
summary_rows:
- label: 'heliocentric velocity'
  value: '1600 km/s, about +- 20'
  dim: 'own measurement 1600, search 1603'
- label: 'galactocentric radial velocity'
  value: 'about 1770 km/s'
  dim: 'S5-HVS1 has 1755 +- 50 in total'
- label: 'calcium triplet alone'
  value: '1600 km/s'
  dim: 'three lines at a common speed'
- label: 'sky lines in the same fiber'
  value: 'within 3 km/s (red), 15 km/s (blue)'
  dim: 'check of the wavelength scale'
- label: 'Gaia DR4 proper motion'
  value: '-0.51 +- 0.13, -0.77 +- 0.14 mas per year'
  dim: 'real errors may be up to 1.5 times larger'
- label: 'Gaia DR4 parameters'
  value: '3782 K, log g = 1.27'
  dim: 'a giant'
- label: 'distance'
  value: '200 to 450 kpc for a normal giant; Gaia DR4 estimates 96 kpc'
  dim: 'not measured'
reproduce:
  command: uv run --with numpy python findings/code/j162109-394632-red-giant-at-1600-km-per-s-hendrik/reproduce.py
  files:
  - path: findings/code/j162109-394632-red-giant-at-1600-km-per-s-hendrik/reproduce.py
    label: 'Speed from the calcium lines alone and from comparison with a template'
  - path: findings/code/j162109-394632-red-giant-at-1600-km-per-s-hendrik/spectrum.csv
    label: 'SDSS spectrum 10730-58244-850, 480 to 900 nm'
  - path: findings/code/j162109-394632-red-giant-at-1600-km-per-s-hendrik/template.csv
    label: 'SDSS pipeline template M4.5 III, shifted to rest'
  repo: null
  data_inputs: 'SDSS DR17 eBOSS spectrum; Gaia DR4; Legacy Surveys; ZTF'
credit:
  observed_by: 'SDSS; Gaia; Legacy Surveys'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), new velocity measurement of spectra that the pipelines rejected or placed at the edge of their range'
data:
  survey: 'SDSS'
  release: 'DR17, observed 6 May 2018'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'papers on fast stars from SDSS, DESI, LAMOST, APOGEE, Gaia and Euclid'
  - 'OpenAlex, Zenodo and arXiv'
  result: 'The spectrum is public, and the catalog value of 1245 km/s is there for anyone to see. No report of this star as fast, or as anything but a photometric variable, was found (31 Dec 2026). A Skydex entry with null limits for fast stars in SDSS DR18 (nonwd-extragalactic-hvs-6d-null-limits) does not mention it; its limit holds within 20 kpc. VizieR could only be searched in part.'
reported_to: not yet
---

## Plain-language summary

This red giant moves away from us so fast that nothing in the Milky Way can hold it. Only burnt-out white dwarfs and one young star were known at such speeds. It went unnoticed because the software does not allow stars to be faster than about 1,245 km/s.

## Results

- **One speed for everything.** Calcium, hydrogen and titanium oxide are shifted together, in the blue and the red arm.
- **No common error of the software.** Of 46 M-type spectra checked at the edge of the pipeline range, only this one gives a clean fast star.
- **Sideways motion.** Gaia DR4 sees a small proper motion at about 4.5 sigma even with enlarged errors. An object in another galaxy would show none.

## Discussion

- **One night only.** The four exposures were taken one after the other. A second spectrum is needed, also to exclude a very heavy companion.
- **Neighboring galaxy.** A small blue galaxy lies 11 arcsec away. Its redshift is not measured, photometric estimates give about 0.07 to 0.08. If the star belonged to a galaxy at 1600 km/s, it would be about 2 magnitudes too bright for a single cool supergiant.
- **Origin open.** At 200 kpc or more the path does not lead back to the center of the Milky Way, if the proper motion is right. No source was found.

A spectrum of the star and one of the galaxy would settle the main questions.
