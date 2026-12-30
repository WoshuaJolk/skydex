---
id: three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik
name: 'Three extremely bright hidden quasars at redshift 3 to 3.5: J2246-3716, J0908-1804 and J2230+2734'
short_description: 'New redshifts from H alpha in SPHEREx; two reach 1e48 erg/s in the infrared, possibly magnified by lenses'
claim: 'Three cataloged infrared sources without a known redshift are dust-covered quasars: J2246-3716 at redshift 2.96, J0908-1804 at 2.97 and J2230+2734 at 3.47. Each redshift rests on an H alpha line seen in two separate SPHEREx passes. At 3 micrometers rest wavelength the first two reach about 1e48 erg/s, 3.5 times as much as W2246-0526 in the same calculation. Faint visible sources next to them make magnification by a foreground galaxy possible, for J2230+2734 probable. A true luminosity record is therefore not claimed.'
claim_type: discovery
status: candidate
kind: 'obscured quasars, possibly gravitationally lensed'
uat:
- Quasars
- High-luminosity active galactic nuclei
- Strong gravitational lensing
- Redshift surveys
- Infrared photometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/context_j2246.jpg
  figure: findings/assets/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/figure.webp
  cutout_label: 'J2246-3716 in the Legacy Surveys, north up, east left. The dot lies 0.7 arcseconds from the quasar'
  fov_arcsec: 60
  cutouts:
  - src: findings/assets/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/j0908_vista_ks.webp
    label: 'J0908-1804 in two VISTA Ks exposures: a second point B, 0.62 arcseconds from A'
  - src: findings/assets/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/figure_j2230.webp
    label: 'J2230+2734: H alpha line in SPHEREx data and luminosity'
  - src: findings/assets/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/context_j2230.jpg
    label: 'J2230+2734 in the Legacy Surveys, 60 arcseconds, north up'
coords:
  ra_deg: 341.65306
  dec_deg: -37.26683
  epoch_mjd: 60980
identifiers:
- 'WISEA J224636.73-371600.5'
- 'WISEA J090841.33-180428.5'
- 'WISEA J223040.54+273421.9'
summary_rows:
- label: 'J2246-3716'
  value: 'redshift 2.96, log luminosity 48.01'
  dim: 'RA 341.65306, Dec -37.26683; all luminosities in erg/s at 3 micrometers rest wavelength from WISE W3 and W4'
- label: 'J0908-1804'
  value: 'redshift 2.97, log luminosity 48.00'
  dim: 'RA 137.17224, Dec -18.07459'
- label: 'J2230+2734'
  value: 'redshift 3.47, log luminosity 47.66'
  dim: 'RA 337.66895, Dec +27.57275; visible source extended, radio source in LoTSS and NVSS'
- label: 'comparison'
  value: '48.5 for APM 08279+5255 (lensed), 47.5 for W2246-0526, 47.4 for J2157-3602'
  dim: 'same calculation, no correction for dust or lensing'
- label: 'visible source beside J2246-3716'
  value: '0.75 arcseconds away'
  dim: 'WISE and Gaia positions of 23 stars around it scatter by 0.04 arcseconds'
reproduce:
  command: uv run --with numpy python findings/code/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/reproduce.py
  files:
  - path: findings/code/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/reproduce.py
    label: 'Fits the hydrogen line for each pass and estimates the infrared luminosity'
  - path: findings/code/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/infrared_J2246-3716.csv
    label: 'Own SPHEREx photometry of J2246-3716'
  - path: findings/code/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/infrared_J0908-1804.csv
    label: 'Own SPHEREx photometry of J0908-1804'
  - path: findings/code/three-hidden-quasars-j2246-3716-j0908-1804-j2230-2734-hendrik/infrared_J2230+2734.csv
    label: 'Own SPHEREx photometry of J2230+2734'
  repo: null
  data_inputs: 'SPHEREx images, AllWISE, Legacy Surveys DR10, LoTSS, NVSS'
credit:
  observed_by: 'SPHEREx (NASA/JPL-Caltech); WISE; Legacy Surveys; LoTSS; NVSS'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for luminous quasars without a spectrum
data:
  survey: 'SPHEREx, WISE, Legacy Surveys'
  release: SPHEREx releases at IRSA; AllWISE; Legacy Surveys DR10
  usage_rules: Derived values and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch and pull request branches (files over 200 kB not checked)'
  - 'SIMBAD through a mirror (no entry for any of the three)'
  - 'NED (WISE entries only, no redshift)'
  - 'OpenAlex, Zenodo'
  - 'HST, JWST and ALMA archives (no observation within 11 to 36 arcseconds)'
  - 'Color-selected lists of active galaxies contain J2246-3716 without a redshift (Secrest et al. 2015, Assef et al. 2018)'
  result: 'Sources known, redshifts not described as far as we found. MORX v2 (V/158) lists J2230+2734 as a radio source and likely quasar at redshift 0.2, Barrows et al. 2021 (J/ApJ/922/179) estimate 1.14 from its colors, and a 2024 catalog (VII/300) gives color redshifts of 0.66 and 4.24 for J2246-3716. None of them matches the lines found here.'
reported_to: not yet
---

## Plain-language summary

In visible light there is almost nothing to see at these three places. In the infrared they are among the brightest quasars we could compare them with. Dust swallows the visible light and sends it out again as heat. A hydrogen line gives the distance: the light traveled for 11.6 to 12 billion years. Galaxies in front may act as magnifying glasses. Then the quasars are fainter than they look, but the lens would show them in unusual detail.

## Methods

The search looked through AllWISE, away from the plane of the Milky Way, for the colors of dusty quasars without a cataloged redshift. It then looked blindly for emission lines in SPHEREx data. For the three objects here I measured the brightness again in several hundred SPHEREx images each. A line on a straight continuum was then fitted for each pass.

The luminosities come from the WISE bands at 12 and 22 micrometers, interpolated to 3 micrometers rest wavelength. The same calculation was applied to well-known quasars.

## Results

All three show a strong line at the same wavelength in two passes. Read as H alpha, it gives redshifts of 2.96, 2.97 and 3.47. A second bump at 4.3 and 4.9 micrometers fits helium and Paschen gamma at the same redshifts. The search measured the lines with separate code and got the same redshifts.

J2246-3716 and J0908-1804 reach about 1e48 erg/s. Of the quasars compared, only the lensed APM 08279+5255 lies above them.

## Discussion

Reasons for caution:

- **Lensing.** The visible source at J2246-3716 lies 0.75 arcseconds from the infrared position, far more than the position errors. It is probably another galaxy. At J2230+2734 the visible source is extended, with the colors of a galaxy at a redshift of roughly 0.4. J0908-1804 is double in the near infrared, see the note below. No available image is sharp enough to show several copies of a quasar.
- **Luminosity.** The values come from single WISE measurements without a correction for dust. They depend on the wavelength at which quasars are compared. The masses of the black holes are unknown.
- **Comparison.** Only selected well-known quasars were calculated, so this is no complete ranking.

Sharp images would test for lenses. Infrared spectra could weigh the black holes.

## Corrections

- **2026-12-30:** J0908-1804 is double. Both VISTA Ks exposures of 5 January 2013 (VHS survey, image quality about 0.5 arcseconds) show a second point about half as bright, 0.62 arcseconds south-southeast of the first. Six neighboring stars served as templates for each exposure, and two points fit much better than one with all of them. This makes a gravitational lens likely, so J0908-1804 is probably no record for a single quasar. Two quasars side by side are not ruled out. J2246-3716 is a single point in the same survey, a second point with more than a tenth of its light would have shown up beyond 0.7 arcseconds.
- **2026-12-30:** Added earlier catalog values. MORX v2 (V/158) lists J2230+2734 as a radio source, 58 percent likely a quasar, with redshift 0.200, and Barrows et al. 2021 (J/ApJ/922/179) estimate 1.14 from its colors; the line here gives 3.48. The Legacy Surveys catalog of Li et al. 2024 (VII/300) gives 0.664 and 4.236 for J2246-3716; the lines here give 2.96.
