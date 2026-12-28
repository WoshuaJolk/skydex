---
id: at-2016aqe-luminous-nuclear-flare
name: 'AT 2016aqe: Gaia DR4 shows the rise and fall of a hot flare of 2016 in the centre of a red galaxy'
short_description: A flare reported in 2016 made a red galaxy's centre about 20 times brighter, stayed hot for months, ended by mid-2017
claim: 'AT 2016aqe (LSQ16tf), reported by La Silla-QUEST in February 2016, was a single smooth flare in the centre of a red galaxy. Gaia DR4 shows the centre brighten about 20-fold to G 18.0 in under three months; the added light fell to half in about 150 days and was gone by June 2017. It was hot, 22,000 to 36,000 K in February 2016 and 14,000 to 26,000 K in August. At the photometric redshift of the galaxy, 0.34 to 0.42, it reached an absolute magnitude of -22.9 to -23.4, about the same as ASASSN-15lh. We found no type, no classifying spectrum and no spectroscopic redshift, so its cause is open.'
claim_type: 'measurement: light curve and temperature of a known transient (the detection is not ours)'
kind: nuclear transient, cause open
uat:
- Tidal disruption
- Transient sources
- Supermassive black holes
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/at-2016aqe-luminous-nuclear-flare/figure.webp
  figure_caption: 'Top: the flare; every Gaia pass (blue), the La Silla-QUEST discovery (orange) and a VST image in u (green). The dashed line is the quiet core of the galaxy as Gaia sees it. Bottom: change in light against the quiet level of each survey, 2010 to 2025.'
coords:
  ra_deg: 191.064198
  dec_deg: -12.220547
  epoch_mjd: 57437.5
identifiers:
- AT 2016aqe
- LSQ16tf
- Gaia DR4 3529124221388465152
summary_rows:
- label: Brightest Gaia visit
  value: G 18.0 on 2016-02-19
  dim: core of the galaxy alone about 21.2
- label: Fall to half light
  value: about 150 days (about 110 in the galaxy's frame)
  dim: between two Gaia visits
- label: Temperature of the added light
  value: 22,000 to 36,000 K, later 14,000 to 26,000 K
  dim: galaxy's frame, February and August 2016, two fits to Gaia spectra with 4,000 K of further error
- label: Absolute magnitude (AB)
  value: -22.9 to -23.4 near 430 nm
  dim: photometric redshift 0.34 to 0.42; ASASSN-15lh, measured the same way about 25 days after its peak, -23.0 near 490 nm
- label: Distance from the galaxy's centre
  value: under about 0.05 arcsec
  dim: images from before the flare
reproduce:
  command: 'cd findings/code/at-2016aqe-luminous-nuclear-flare/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/README.md
    label: What each file is, and the temperatures measured three ways
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/measure.py
    label: Light curve, colour temperature, luminosity, quiet history
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/gaia_epochs.csv
    label: The 52 Gaia passes
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/gaia_passbands.csv
    label: Gaia DR4 passbands
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/asassn15lh_gaia_epochs.csv
    label: ASASSN-15lh in Gaia DR4, for comparison
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/history.csv
    label: Pan-STARRS, ZTF and WISE, 2010 to 2025
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/host_position.csv
    label: Centre of the galaxy against the place of the flare
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/numbers.json
    label: Output of measure.py
  - path: findings/code/at-2016aqe-luminous-nuclear-flare/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The raw spectra and images are not attached.
credit:
  observed_by: La Silla-QUEST; ESA Gaia (DPAC); VST ATLAS (ESO); Pan-STARRS1; DECam and DESI Legacy Imaging Surveys; ZTF; WISE and NEOWISE
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Flare: C. Baltay and the La Silla-QUEST survey (Transient Name Server report 2016TNSTR.151....1B). Gaia light curve, temperature and likely luminosity: Haden Wasserbaech, working with Claude AI agents. The Gaia source number is also on a machine-made list of fading sources by Frostbyrne, without comment.'
data:
  survey: Gaia DR4; VST ATLAS; Pan-STARRS1; DECam; DESI Legacy Imaging Surveys; ZTF; WISE and NEOWISE; SDSS
  release: 'Gaia DR4 epoch photometry, low-resolution epoch spectra and epoch astrometry; VST ATLAS DR4 and the raw u exposure of 2022-01-30 (ESO programmes 177.A-3011 and 0104.A-0365); Pan-STARRS1 DR2 detections; NOIRLab Source Catalog DR2 (DECam, 2013 to 2015); Legacy Surveys DR10 photometry and photometric redshifts; ZTF light curves, April 2018 to June 2025; AllWISE and NEOWISE, 2010 to 2024; SDSS photometry'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required); passbands: Montegriffo et al. VST ATLAS: Shanks et al. 2015; based on observations made with ESO telescopes at Paranal (CC BY 4.0). Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016; via MAST at STScI. DECam: NOIRLab Source Catalog, Nidever et al. 2021; Astro Data Lab at NOIRLab. Legacy Surveys: Dey et al. 2019; photometric redshifts: Zhou et al. 2021. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation. WISE and NEOWISE: Wright et al. 2010, Mainzer et al. 2014. ZTF and WISE via the NASA/IPAC Infrared Science Archive. SDSS (www.sdss.org).'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries (2,904, fetched 2026-12-27 08:39 UTC) and pull requests, by name, Gaia number and position
  - NASA ADS full text, arXiv, GitHub code and a local Zenodo index, by name and Gaia number; a web search
  - Transient Name Server data through Fink; the Rochester list of supernovae of 2016 (D. Bishop)
  - VizieR (Harvard mirror), by position; Gaia Photometric Science Alerts (27,076 entries); ESO archive, by name and position
  result: 'The flare was reported by La Silla-QUEST as LSQ16tf, now AT 2016aqe (discovered 2016-02-15, magnitude 18.0). Both transient lists give no type and no redshift. The only paper or report we found that names it is the discovery report. Gaia issued no alert for it, and it is not among the 482 candidate nuclear transients, with peaks from July 2016 to June 2017, that Kostrzewa-Rutkowska et al. (2018) found in Gaia data. The ESO archive lists no spectrum under its names or at its place. Related work on other archival transients in Gaia DR4: Fazal (TNS AstroNote 2026-374), McDermott (2026-378), Majumdar et al. (arXiv:2612.10806). The galaxy is on automated lists of quasar candidates (Gaia DR3 and DR4, CatNorth, CatGlobe), probably because Gaia took their colours and spectra during the flare. Not checked: SIMBAD (offline), the object page at the Transient Name Server itself, WISeREP, the texts of the Astronomer''s Telegrams (our ADS search does not cover them), ATLAS.'
reported_to: not yet
---

## Plain-language summary
In February 2016 the La Silla-QUEST survey [reported](https://ui.adsabs.harvard.edu/abs/2016TNSTR.151....1B) a new light in the sky, AT 2016aqe. We found no sign that anyone worked out what it was. Gaia DR4 now shows the whole event: the centre of a distant red galaxy became about 20 times brighter in under three months, stayed hot for half a year, and was back to normal by June 2017. If the galaxy is as far away as its colours suggest, the flare was about as luminous as ASASSN-15lh, among the most luminous known. What caused it is open: a star torn apart by a giant black hole, an outburst of an active galactic nucleus and a very luminous supernova are all possible, and we found no spectrum that could decide.

## Introduction
ASASSN-15lh was announced as [the most luminous supernova](https://arxiv.org/abs/1507.03010); others argued that it was [a star torn apart by a spinning black hole](https://arxiv.org/abs/1609.02927), and its nature is [still debated](https://ui.adsabs.harvard.edu/abs/2020MNRAS.498.3730M). It sat in the centre of a massive galaxy with few young stars.

## Methods
We subtracted the quiet level from Gaia's 52 passes and fitted the rest with black bodies (ideal glowing objects of one temperature). A second AI agent, with its own code and not told our result, repeated the fits; the temperature ranges span the best values of both, widened by 4,000 K on each side.

## Results
- **Light:** quiet up to 26 November 2015, magnitude 19.2 in Gaia's G band on 4 January 2016, 18.0 on 19 February; the added light halved in about 150 days. No Gaia pass fell in the 91 days after 19 February, so the true peak may be missing.
- **Heat:** 22,000 to 36,000 K in February, 21,000 to 37,000 K in May and 14,000 to 26,000 K in August, in the galaxy's frame. A VST image of 13 March 2016 (u 17.57) confirms a hot source; in 2022 u was fainter than 21.0.
- **Power:** about 0.5 to 2 trillion Suns (2 to 9 × 10^45 erg/s) in February 2016, for redshifts 0.34 to 0.42.
- **Place:** within about 0.05 arcsec (0.25 kpc) of the galaxy's centre.
- **Other years:** in red light, nothing above a tenth of the flare in Pan-STARRS (2010 to 2013) or ZTF (2018 to 2025). WISE shows no infrared echo above about 10% of the blended source there.

## What it could be
| Idea | Evidence |
|---|---|
| Star torn apart by the black hole | Fits place, heat and the quiet galaxy; not proven. A galaxy this bright probably holds a black hole of more than 100 million Suns, which would swallow a Sun-like star whole unless it spins fast; ASASSN-15lh has the same difficulty |
| Outburst of an active nucleus | Not excluded. The galaxy is red, its infrared colour (W1-W2 = 0.09) is that of starlight, and no other outburst is seen |
| Superluminous supernova | Not excluded. They normally cool much faster, and only about 4% of the galaxy's light lies this close to its centre |
| Ordinary supernova | Too luminous, hot for too long |
| Star of our Galaxy | Would lie on the galaxy's centre by chance |

## Limits
- We found no spectrum. A type could be recorded where we did not look: the flare's own Transient Name Server page, WISeREP or a telegram.
- The redshift is photometric: 0.367 (95%: 0.340 to 0.395), while two galaxies beside it have 0.41 and 0.42. The luminosity depends on it.
- Gaia's spectra show no clear broad hydrogen line but are too coarse to rule one out.

## Corrections
- 2026-12-27: Title, short description and claim now state only what was measured. They no longer name a star torn apart by a black hole; that stays in the text as one of three open causes. The comparison with ASASSN-15lh is out of the title and stays in the claim. The measurements are unchanged.
