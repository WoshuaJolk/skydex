---
id: six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik
name: 'Six very luminous quasars at redshift 2.84 to 3.25, one listed as a young star in Taurus (lead: J0432+2302)'
short_description: 'New redshifts from SPHEREx and Gaia spectra; J0432+2302 is a quasar behind the Taurus cloud, not a young star'
claim: 'Six cataloged infrared sources without a measured redshift are very luminous quasars. J0432+2302, a young star candidate in Taurus, lies at redshift 3.25. The others are J1824+3102 (2.86), J0100-4206 (2.84), J0047+2719 (3.23), J1333+1816 (2.86) and J1420+6810 (3.20). Five redshifts rest on H alpha in SPHEREx data, the sixth on three lines in its Gaia spectrum. At 3 micrometers rest wavelength they reach 1.8 to 3.4e47 erg/s, comparable to W2246-0526. No earlier redshift measurement was found.'
claim_type: discovery
status: candidate
kind: 'luminous quasars, most of them reddened by dust'
uat:
- Quasars
- High-luminosity active galactic nuclei
- Broad-absorption line quasar
- Redshift surveys
- Infrared photometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/context.jpg
  figure: findings/assets/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/figure.webp
  cutout_label: 'J0432+2302 in Pan-STARRS, north up, east left'
  fov_arcsec: 60
coords:
  ra_deg: 68.18429
  dec_deg: 23.04018
  epoch_mjd: 61000
identifiers:
- 'WISEA J043244.23+230224.6'
- 'WISEA J182404.02+310205.9'
- 'WISEA J010000.04-420633.7'
- 'WISEA J004707.45+271910.6'
- 'WISEA J133325.90+181621.7'
- 'WISEA J142005.11+681047.2'
summary_rows:
- label: 'lead: J0432+2302'
  value: 'redshift 3.25, log luminosity 47.26'
  dim: 'RA 68.18429, Dec +23.04018; all luminosities in erg/s at 3 micrometers rest wavelength, not corrected for dust'
- label: 'J1824+3102'
  value: 'redshift 2.86, log luminosity 47.38'
  dim: 'RA 276.01678, Dec +31.03500; deep helium absorption near 4.1 microns'
- label: 'J0100-4206'
  value: 'redshift 2.84, log luminosity 47.47'
  dim: 'RA 15.00018, Dec -42.10938; known quasar candidate with an estimate of 2.27'
- label: 'J0047+2719'
  value: 'redshift 3.23, log luminosity 47.37'
  dim: 'RA 11.78106, Dec +27.31964'
- label: 'J1333+1816'
  value: 'redshift 2.86, log luminosity 47.28'
  dim: 'RA 203.35795, Dec +18.27271; helium absorption near 4.1 microns'
- label: 'J1420+6810'
  value: 'redshift 3.20, log luminosity 47.53'
  dim: 'RA 215.02133, Dec +68.17979; known quasar candidate with an estimate of 2.4'
reproduce:
  command: uv run --with numpy python findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/reproduce.py
  files:
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/reproduce.py
    label: 'Fits the hydrogen line for each pass and estimates the infrared luminosities'
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/infrared_J0432+2302.csv
    label: 'Own SPHEREx photometry of J0432+2302'
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/infrared_J1824+3102.csv
    label: 'Own SPHEREx photometry of J1824+3102'
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/infrared_J0100-4206.csv
    label: 'Own SPHEREx photometry of J0100-4206'
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/infrared_J0047+2719.csv
    label: 'Own SPHEREx photometry of J0047+2719'
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/infrared_J1333+1816.csv
    label: 'Own SPHEREx photometry of J1333+1816'
  - path: findings/code/six-luminous-quasars-spherex-redshifts-behind-taurus-hendrik/visible_J1420+6810.csv
    label: 'Gaia DR4 mean spectrum of J1420+6810'
  repo: null
  data_inputs: 'SPHEREx images, AllWISE, Gaia DR4 mean spectra'
credit:
  observed_by: 'SPHEREx (NASA/JPL-Caltech); WISE; ESA/Gaia/DPAC; Pan-STARRS (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for luminous quasars without a spectrum
data:
  survey: 'SPHEREx, WISE, Gaia, Pan-STARRS'
  release: SPHEREx releases at IRSA; AllWISE; Gaia DR4; Pan-STARRS DR1
  usage_rules: Derived values and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror (only J0432+2302, as a young stellar object, references from 2010 and 2011)'
  - 'NED (WISE entries only, no redshift)'
  - 'Milliquas, Quaia, CatNorth, CatGlobe (estimates for J0100-4206 and J1420+6810 only)'
  - 'OpenAlex'
  result: 'Sources known, two of them as quasar candidates. No measured redshift found. Gaia DR4 gives an automatic redshift of 3.244 for J1420+6810, close to the 3.20 found here.'
reported_to: not yet
---

## Plain-language summary

In the Taurus cloud stars are being born. One red dot there was taken for such a young star. It is really a quasar far behind the cloud, and its light traveled for 11.8 billion years. The same search found five more quasars of this kind. All are among the more luminous ones in the infrared.

## Methods

The search looked through AllWISE, away from the plane of the Milky Way, for the colors of dusty quasars without a cataloged redshift. It then looked blindly for emission lines in SPHEREx data. I measured five of the objects again in about 210 to 300 SPHEREx images each and fitted a line on a straight continuum. For J1420+6810 I used the calibrated Gaia DR4 mean spectrum.

The luminosities come from the WISE bands at 12 and 22 micrometers, interpolated to 3 micrometers rest wavelength.

## Results

In four objects the line stands at the same wavelength in two separate passes. For J1333+1816 my data cover it well in one pass only, the search saw it in three. J1420+6810 shows Lyman alpha, C IV and C III] at matching redshifts. The search found H alpha there with SPHEREx at 3.20.

J1824+3102 and J1333+1816 show a deep trough near 4.1 micrometers in both passes. It fits helium at 1.083 micrometers, absorbed by gas flowing toward us at several thousand km/s.

The same calculation gives 47.46 for W2246-0526 and 47.40 for J2157-3602.

## Discussion

Reasons for caution:

- **Lensing.** A galaxy in front could magnify some of them. The search found faint objects 0.2 to 0.4 arcseconds from J0047+2719 and J1824+3102. No available image settles this.
- **Dust.** J0432+2302 is seen through the Taurus cloud. Its true luminosity is higher than given.
- **Resolution.** SPHEREx has a low spectral resolution. That adds an uncertainty of about 0.02 to the redshifts.

## Corrections

- **2026-12-30:** The redshift of J1420+6810 is not entirely new. The table qso_candidates of Gaia DR4 gives 3.244 (3.240 to 3.247) with high confidence, close to the 3.20 found here. For the other five no matching redshift was found.
- **2026-12-30:** J0432+2302, J0100-4206, J0047+2719 and J1333+1816 were already in the infrared color list of candidates for active galaxies by Secrest et al. 2015 (J/ApJS/221/12), without redshifts.
