---
id: two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik
name: 'Two planetary nebula candidates in the Crater II dwarf galaxy and the far halo of Andromeda'
short_description: 'Two cataloged quasar candidates glow only in rest-frame [O III] and H alpha, like planetary nebulae'
claim: 'Two sources classified as quasars by Gaia show almost nothing but [O III] 500.7 nm and H alpha at rest in their Gaia DR4 spectra, so they are probably planetary nebulae. WISEA J114826.67-183022.7 lies 12.6 arcmin from the center of the dwarf galaxy Crater II, and its brightness and motion fit membership. Gaia DR4 2881786303858910336 (J0001+3921) lies 8.0 degrees from the Andromeda galaxy, and its [O III] brightness equals that of the brightest nebulae there. No radial velocity exists, so membership is not proven for either. No earlier mention as nebulae was found.'
claim_type: discovery
status: candidate
kind: 'planetary nebula candidate'
batch_count: 2
uat:
- Planetary nebulae
- Dwarf galaxies
- Andromeda Galaxy
- Galaxy stellar halos
- Emission line stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/crater_field.jpg
  figure: findings/assets/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/crater_nebula.webp
  cutouts:
  - src: findings/assets/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/andromeda_nebula.webp
    label: 'J0001+3921: Gaia spectrum, and position relative to the Andromeda galaxy'
  - src: findings/assets/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/andromeda_field.jpg
    label: 'J0001+3921 in Pan-STARRS, 60 arcsec wide, north up'
  cutout_label: 'J1148-1830, Legacy Surveys, north up. It looks blue because [O III] dominates'
  fov_arcsec: 60
coords:
  ra_deg: 177.11116
  dec_deg: -18.50631
  epoch_mjd: 57936
identifiers:
- 'WISEA J114826.67-183022.7'
- 'Gaia DR4 3543896984740947328'
- 'Gaia DR4 2881786303858910336'
summary_rows:
- label: 'J1148-1830 (177.11116 -18.50631)'
  value: '[O III] and H alpha at 49 sigma each'
  dim: 'Gaia DR4 mean spectrum; 73 and 27 times the light between the lines'
- label: 'J1148-1830, SPHEREx'
  value: 'He I 1.083 um at 1.28 +- 0.06 mJy'
  dim: 'surroundings 0.05 mJy; Pa beta, Pa alpha and Br alpha also show, on top of warm dust'
- label: 'J1148-1830, place'
  value: '12.6 arcmin from the center of Crater II'
  dim: 'half-light radius 31 arcmin; about 4400 suns from 2 to 22 um at 117 kpc'
- label: 'J0001+3921 (0.48493 +39.35868)'
  value: '[O III] at 17 sigma, H alpha at 9 sigma'
  dim: 'Pan-STARRS g 20.1, r 21.0, i 22.3; constant in ZTF from 2018 to 2025'
- label: 'J0001+3921, place'
  value: '8.0 degrees from Andromeda, about 110 kpc projected'
  dim: '[O III] magnitude 20.1, calibrated on four known nebulae in Andromeda'
- label: 'radial velocity'
  value: 'not measured'
  dim: 'about +89 km/s expected for Crater II, about -300 km/s for Andromeda'
reproduce:
  command: uv run --with numpy python findings/code/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/reproduce.py
  files:
  - path: findings/code/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/reproduce.py
    label: 'Finds the lines in the Gaia and SPHEREx spectra'
  - path: findings/code/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/gaia_j1148.csv
    label: 'Gaia DR4 mean spectrum of J1148-1830'
  - path: findings/code/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/gaia_j0001.csv
    label: 'Gaia DR4 mean spectrum of J0001+3921'
  - path: findings/code/two-planetary-nebula-candidates-crater-ii-and-andromeda-halo-hendrik/spherex_j1148.csv
    label: 'SPHEREx photometry of J1148-1830'
  repo: null
  data_inputs: 'Gaia DR4 mean BP/RP coefficients, calibrated with GaiaXPy; SPHEREx images'
credit:
  observed_by: 'ESA/Gaia/DPAC; NASA/JPL-Caltech/SPHEREx; Legacy Surveys; Pan-STARRS; ZTF'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while going through unexplained infrared sources, then in a search of Gaia spectra for the same two lines'
data:
  survey: 'Gaia, SPHEREx, Pan-STARRS, ZTF'
  release: 'Gaia DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Both are known sources and quasar candidates. Neither was described as a nebula as far as we found. The planetary nebula database HASH could not be reached.'
reported_to: not yet
---

## Plain-language summary

When a star like the Sun dies, it throws off a shell that glows in the light of oxygen and hydrogen for some ten thousand years. These two blue dots shine almost only in that light. One stands in front of or inside Crater II, a very faint companion of the Milky Way. The other lies far outside the Andromeda galaxy, on the side where its thin halo of old stars continues.

## Methods

I calibrated the Gaia DR4 spectra with GaiaXPy and measured the peak of each line against the light between them. For J1148-1830 I also measured its flux in SPHEREx images. The searches used separate code. They found the known nebulae in Fornax, in the Sagittarius dwarf and several in Andromeda blind, among other test cases.

## Results

- **At rest.** Both lines sit at their laboratory wavelengths within the accuracy of Gaia. The quasar redshift in the Gaia catalog (0.78 for J1148-1830) does not fit.
- **J1148-1830** has the same H alpha strength in S-PLUS, measured by the search. SPHEREx adds helium, hydrogen and warm dust. ZTF sees it constant to about 0.02 mag, which speaks against a symbiotic star with a pulsating giant.
- **J0001+3921** is bright only in g and r, where the lines lie. There is no infrared source.

## Discussion

- **Foreground.** A much fainter nebula in the halo of the Milky Way would show the same lines. For J1148-1830 the small motion asks for at least about 62 kpc at a speed of 150 km/s. For J0001+3921 the motion is too uncertain to help.
- **Odds.** A galaxy as small as Crater II should host only 0.02 to 0.05 such nebulae at any time. J1148-1830 is also brighter than expected for stars that old.
- **Andromeda.** Apart from companion galaxies, the outermost nebulae of Andromeda we found in the literature lie less than half as far out. That J0001+3921 would also be among the brightest is a small argument against membership.

A single spectrum with a 4 to 8 meter telescope would give the velocity and settle it for each.

## Corrections

- **2026-12-30:** Size test added. In the raw Gaia DR4 scans both sources are almost as small as stars (relative width 1.015 +- 0.007 for J0001+3921 and 1.017 +- 0.002 for J1148-1830; stars 1.009, a known nebula in Fornax 1.290). For J0001+3921 this argues against an ordinary nebula in the halo of the Milky Way. For J1148-1830 it means a very young and compact shell, at most about 0.016 pc, if it lies in Crater II.
