---
id: quasar-j1354-3148-hidden-behind-fast-wind-hendrik
name: 'J1354+3148: very luminous quasar at redshift 3.16 hidden behind a fast wind'
short_description: 'Cataloged at redshift 0.98 and 4.49; H alpha in SPHEREx gives 3.16, and the wind reaches about 18,000 km/s'
claim: 'The cataloged object WISEA J135457.62+314851.4 is a quasar at redshift 3.16. The redshift comes from a strong H alpha line at 2.73 micrometers in SPHEREx data of June and December 2025. Its DESI DR1 spectrum shows very broad overlapping absorption by C IV, Al II, Al III, Fe III and Fe II at redshift about 2.92, a wind of about 18,000 km/s. The redshift 0.98 in DESI DR1 and the estimate of 4.49 in NED are wrong. The object was known, its nature and distance were not described as far as we found.'
claim_type: discovery
status: candidate
kind: 'broad absorption line quasar'
uat:
- Broad-absorption line quasar
- Quasars
- Quasar absorption line spectroscopy
- Galactic winds
- Redshift surveys
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/quasar-j1354-3148-hidden-behind-fast-wind-hendrik/context.jpg
  figure: findings/assets/quasar-j1354-3148-hidden-behind-fast-wind-hendrik/figure.webp
  cutout_label: 'Legacy Surveys color image, north up, east left'
  fov_arcsec: 60
coords:
  ra_deg: 208.7401
  dec_deg: 31.8143
  epoch_mjd: 60839
identifiers:
- 'WISEA J135457.62+314851.4'
- 'DESI DR1 TARGETID 39628517498945756'
summary_rows:
- label: 'redshift'
  value: '3.16 +- 0.01'
  dim: 'H alpha at 2.732 micrometers; June 2025 gives 3.158, December 2025 gives 3.165'
- label: 'line strength'
  value: 'peak about 3 times the continuum'
  dim: 'chi2 11 with a line, 354 without, 28 points'
- label: 'wind'
  value: 'about 17,000 to 19,000 km/s'
  dim: 'deepest points of C IV, Al II, Fe III and Fe II; the troughs are roughly 16,000 km/s wide'
- label: 'luminosity'
  value: 'about 9e46 erg/s at 5 micrometers rest wavelength'
  dim: 'preliminary, not corrected for dust or possible lensing'
- label: 'not checked'
  value: 'TNS only through a public daily copy'
  dim: 'no near-infrared spectrum at higher resolution exists as far as we know'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j1354-3148-hidden-behind-fast-wind-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j1354-3148-hidden-behind-fast-wind-hendrik/reproduce.py
    label: 'Fits the hydrogen line and lists the speeds of the troughs'
  - path: findings/code/quasar-j1354-3148-hidden-behind-fast-wind-hendrik/infrared_photometry.csv
    label: 'Own SPHEREx photometry'
  - path: findings/code/quasar-j1354-3148-hidden-behind-fast-wind-hendrik/visible_spectrum.csv
    label: 'DESI spectrum in bins of 8 angstroms'
  repo: null
  data_inputs: 'DESI DR1 coadded spectrum and SPHEREx quick release images'
credit:
  observed_by: 'DESI collaboration; SPHEREx (NASA/JPL-Caltech); Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a second look at unexplained objects
data:
  survey: 'DESI, SPHEREx'
  release: DESI DR1; SPHEREx quick release at IRSA
  usage_rules: Derived values, a binned public spectrum and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch and pull request texts'
  - 'SIMBAD through a mirror (no object within 10 arcsec)'
  - 'NED (quasar candidate with estimated redshift 4.485)'
  - 'SDSS DR16 quasar catalog (not listed), OpenAlex, arXiv'
  - 'DESI DR1 redshift catalog (listed as a galaxy at 0.982)'
  result: 'Object known, true redshift and wind not described as far as we found.'
reported_to: not yet
---

## Plain-language summary

Gas streams out of this quasar at about 18,000 kilometers per second and swallows large parts of its light. That confused earlier surveys, which placed it at the wrong distance. A hydrogen line in the infrared now gives the right one. The light was on its way for about 11.8 billion years.

## Methods

I loaded the DESI spectrum and measured the brightness in 288 SPHEREx images again, with neighboring stars from AllWISE fitted at the same time. A line on a straight continuum was then fitted to the infrared data for each observing period.

## Results

The line stands at the same wavelength in both periods. At redshift 3.16 it is H alpha, and Lyman alpha then falls at 5057 angstroms, where the DESI spectrum rises and shows a narrow peak. The troughs of four different ions have nearly the same speed. In a test with 60 random line lists, none fitted the visible spectrum as well as the real one.

Other readings of the infrared line fail. Paschen alpha would mean redshift 0.46 and a strong H alpha line near 9560 angstroms, which is missing. H beta would mean redshift 4.6 and a much stronger line near 3.7 micrometers, which is also missing.

## Discussion

Reasons for caution:

- **Lensing.** A galaxy in front could magnify the quasar. It would then be less luminous.
- **Wind speed.** The troughs are very wide and overlap. The speeds are those of the deepest points.
- **Class.** Quasars with overlapping iron troughs are known. J1352+4239 is a well-studied example with an even faster wind.

An infrared spectrum could measure the mass of the black hole and the energy of the wind.
