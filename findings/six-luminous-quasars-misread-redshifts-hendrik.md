---
id: six-luminous-quasars-misread-redshifts-hendrik
name: 'J1506+2759 and five more luminous quasars cataloged at the wrong redshift'
short_description: 'Cataloged at redshift 0.5 to 1.7; H alpha in SPHEREx gives 2.65 to 4.01, J1506+2759 is among the brightest known'
claim: 'Six cataloged objects are luminous quasars at much higher redshift than listed: J1506+2759 (3.11 instead of 0.96), J0235-6052 (4.01 instead of 0.58), J1300-0158 (2.65 instead of 1.26), J1433+0852 (3.77 instead of 1.69), J1231-0819 (3.12 instead of 0.49) and J1608-0000 (3.48 instead of 0.86). Each redshift rests on an H alpha line seen in two separate SPHEREx passes. J1506+2759 reaches about 3e47 erg/s at 5.4 micrometers rest wavelength, close to the most luminous quasars known, unless a lens magnifies it. The objects were known, the redshift of J1300-0158 was published in May 2026, the other five were not described as far as we found.'
claim_type: discovery
status: candidate
kind: 'obscured and broad absorption line quasars'
uat:
- Quasars
- Broad-absorption line quasar
- High-luminosity active galactic nuclei
- Redshift surveys
- Infrared photometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/six-luminous-quasars-misread-redshifts-hendrik/context.jpg
  figure: findings/assets/six-luminous-quasars-misread-redshifts-hendrik/figure.webp
  cutout_label: 'J1506+2759 in the Legacy Surveys, north up, east left'
  fov_arcsec: 60
  cutouts:
  - src: findings/assets/six-luminous-quasars-misread-redshifts-hendrik/five.webp
    label: 'H alpha line of the other five quasars in SPHEREx data'
  - src: findings/assets/six-luminous-quasars-misread-redshifts-hendrik/images.webp
    label: 'The other five quasars in the Legacy Surveys, about 25 arcseconds each'
coords:
  ra_deg: 226.65447
  dec_deg: 27.99848
  epoch_mjd: 60846
identifiers:
- '2MASS J15063706+2759544'
- 'WISEA J023546.49-605256.0'
- 'WISEA J130010.45-015823.8'
- 'WISEA J143323.06+085251.5'
- 'WISEA J123141.81-081931.4'
- 'WISEA J160849.62-000046.2'
summary_rows:
- label: 'J1506+2759'
  value: 'redshift 3.11, log luminosity 47.5'
  dim: 'RA 226.65447, Dec +27.99848; all luminosities in erg/s from WISE W4 at 4.4 to 6.1 micrometers rest wavelength'
- label: 'J0235-6052'
  value: 'redshift 4.01, log luminosity 47.2'
  dim: 'RA 38.9438, Dec -60.8822; SDSS-V already classified it as a quasar'
- label: 'J1300-0158'
  value: 'redshift 2.65, log luminosity 47.3'
  dim: 'RA 195.0436, Dec -1.9733; iron absorption edges and helium agree'
- label: 'J1433+0852'
  value: 'redshift 3.77, log luminosity 47.3'
  dim: 'RA 218.3460, Dec +8.8810; NED lists 1.075'
- label: 'J1231-0819'
  value: 'redshift 3.12, log luminosity 46.8'
  dim: 'RA 187.9242, Dec -8.3254; faint companion 1.9 arcsec away'
- label: 'J1608-0000'
  value: 'redshift 3.48, log luminosity 47.2'
  dim: 'RA 242.20676, Dec -0.01285'
- label: 'comparison'
  value: '47.7 for W2246-0526, 47.5 for J2157-3602, 47.3 for HS 1700+6416'
  dim: 'same calculation from W4, 3.9 to 5.9 micrometers rest wavelength, no dust correction'
reproduce:
  command: uv run --with numpy python findings/code/six-luminous-quasars-misread-redshifts-hendrik/reproduce.py
  files:
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/reproduce.py
    label: 'Fits the hydrogen line of all six quasars, for each pass'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/infrared_J1506+2759.csv
    label: 'Own SPHEREx photometry of J1506+2759'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/infrared_J0235-6052.csv
    label: 'Own SPHEREx photometry of J0235-6052'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/infrared_J1300-0158.csv
    label: 'Own SPHEREx photometry of J1300-0158'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/infrared_J1433+0852.csv
    label: 'Own SPHEREx photometry of J1433+0852'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/infrared_J1231-0819.csv
    label: 'Own SPHEREx photometry of J1231-0819'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/infrared_J1608-0000.csv
    label: 'Own SPHEREx photometry of J1608-0000'
  - path: findings/code/six-luminous-quasars-misread-redshifts-hendrik/visible_J1506+2759.csv
    label: 'DESI spectrum of J1506+2759 in bins of 8 angstroms'
  repo: null
  data_inputs: 'DESI DR1 and SDSS-V spectra, SPHEREx images, AllWISE'
credit:
  observed_by: 'DESI collaboration; SDSS-V; SPHEREx (NASA/JPL-Caltech); WISE; Legacy Surveys (images)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for misclassified spectra
data:
  survey: 'DESI, SDSS-V, SPHEREx, WISE'
  release: DESI DR1; SPHEREx releases at IRSA; AllWISE
  usage_rules: Derived values, a binned public spectrum and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch and pull request branches (files over 200 kB not checked)'
  - 'SIMBAD through a mirror (only J1506+2759 listed, as a galaxy without redshift)'
  - 'NED (redshift only for J1433+0852, 1.075)'
  - 'arXiv, OpenAlex, Zenodo'
  - 'DESI DR1 and SDSS-V redshift catalogs (values quoted in the claim)'
  result: 'Objects known. The redshift of J1300-0158 (2.68) was published by Stepney et al. in May 2026 (arXiv 2605.06791), the other five were not described as far as we found. For J0235-6052 Gaia DR4 gives an automatic redshift of 4.13 with low confidence, and the ESO archive holds an unpublished spectrum of 2021 by the QUBRICS team.'
reported_to: not yet
---

## Plain-language summary

Automatic software placed these six quasars far too close to us. Dust and streaming gas cut so much out of their visible light that it picked the wrong distance. A hydrogen line in the infrared gives the right one. The most striking case, J1506+2759, was cataloged as a galaxy. Unless a lens magnifies it, it is one of the most luminous quasars known, almost completely hidden in visible light.

## Methods

The search went through DESI DR1 and the most conspicuous SDSS-V spectra for objects whose automatic classification cannot be right. For the six best cases I measured the brightness again in several hundred SPHEREx images each, with neighboring stars from AllWISE fitted at the same time. A line on a straight continuum was then fitted for each of the two passes.

For the luminosities I applied the same simple calculation to the six quasars and to well-known record holders.

## Results

All six show a strong line at the same wavelength in both passes. Read as H alpha, it gives the redshifts in the table. A second, independent measurement of the same images agrees within 0.04 in redshift.

J1506+2759 has the same pattern of broad absorption as J1354+3148, another hidden quasar at redshift 3.16. In the infrared it is about four times as luminous.

Artificial test cases were recovered in 86 to 100 percent of trials at a signal-to-noise ratio of 12 or more. J1354+3148 was found again blindly.

## Discussion

Reasons for caution:

- **Lensing.** A galaxy in front could magnify the light. The red neighbor 4 arcseconds from J1506+2759 is too faint for a strong effect. A lens hidden behind the glare is not ruled out for any of the six. J1231-0819 has a faint companion at 1.9 arcseconds.
- **Other readings of the line.** For J1300-0158 a second redshift fits the line alone equally well. Helium, Paschen beta and two iron edges decide in favor of 2.65. For J1433+0852 the visible spectrum also allows 1.45, but the hydrogen line expected there is missing.
- **Significance.** In the blind search the line of J1231-0819 was only slightly stronger than the strongest chance peak. A new measurement of all SPHEREx images gives 14 times the noise, the next peak has 4.6.
- **Luminosity.** The values come from single WISE measurements without a correction for dust. The masses of the black holes are unknown.

Sharp images would test for lenses. Infrared spectra could weigh the black holes.

## Corrections

- **2026-12-30:** J1300-0158 is not a new redshift. Stepney et al., "Hidden Monsters with SPHEREx I" (arXiv 2605.06791, May 2026), list it at 2.68 ± 0.01, also from SPHEREx data. Our value of 2.65 agrees within the resolution. The other five are not in their table.
- **2026-12-30:** An independent remeasurement with separate code confirms all six redshifts (4.03, 3.78, 3.46, 3.10, 3.11 and 2.63 to 2.65). The rank of J1506+2759 among the brightest holds at about 5 micrometers rest wavelength; at 3 micrometers it equals HS 1700+6416. The full QUBRICS table of December 2026 (arXiv 2612.18884) could not be checked yet and may contain J0235-6052.
- **2026-12-30:** Added for J0235-6052: Gaia DR4 gives an automatic redshift of 4.131 with low confidence (zscore 0.08), and the QUBRICS team observed it with EFOSC on 14 November 2021 as a candidate for a distant quasar (program 108.22L1.001). No published result was found.
