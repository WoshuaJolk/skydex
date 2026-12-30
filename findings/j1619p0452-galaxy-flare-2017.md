---
id: j1619p0452-galaxy-flare-2017
name: 'WISEA J161927.93+045242.2: a galaxy''s centre became nine times brighter in 2017 and faded for years'
short_description: In mid-2017 a galaxy's centre became nine times brighter, stayed blue for a year and took years to fade
claim: 'Gaia DR4 shows the centre of the galaxy WISEA J161927.93+045242.2 (z = 0.1183) steady at G 20.21 from September 2014 to March 2017 and 9.2 times (2.4 mag) brighter on 2 August 2017 (absolute magnitude about -20.7); DECam images of 25 April 2017 show it 0 to 0.05 mag brighter than in April 2016. It faded to 2.0 to 2.3 times the quiet level between August and October 2018 and to 1.3 times in January 2020; DECam and ZTF also saw the fading light. The added light lay at the centre within Gaia''s accuracy (about 0.01 arcsec) and kept the colour of a body of roughly 10,000 to 12,000 K until autumn 2018. The cause is open; Gaia DR4''s automatic classes say active nucleus (0.92).'
claim_type: archival discovery
kind: nuclear flare of unknown cause
uat:
- Transient sources
- Galaxy nuclei
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/j1619p0452-galaxy-flare-2017/figure.webp
  figure_caption: 'Top: light of the galaxy''s centre in Gaia, by visit. Middle: the galaxy in DECam images, against stars in the same images (r is drawn 22 days late so that the marks do not overlap). Bottom: colour of the added light 150 to 400 days later, against published events. Bars: 1 sigma.'
coords:
  ra_deg: 244.866380
  dec_deg: 4.878304
  epoch_mjd: null
identifiers:
- Gaia DR4 4436986372537571456
- WISEA J161927.93+045242.2
- ZTF19aapvtgw
- ZTFJ161927.93+045242.0
summary_rows:
- label: Brightest Gaia visit
  value: G 17.80 on 2017-08-02
  dim: quiet level 20.21, both in Gaia's small window
- label: Rise
  value: between 25 April and 2 August 2017
  dim: DECam images, then Gaia
- label: Absolute magnitude
  value: about -20.7 (G band)
  dim: redshift 0.1183 from DESI
- label: Fading
  value: 2.0 to 2.3 times the quiet level in August to October 2018, 1.3 times in January 2020
  dim: Gaia DR4
- label: Colour of the added light
  value: g-r = -0.1, 150 to 400 days later
  dim: ZTF, March to October 2018
- label: Left in June 2021
  value: about 0.1 mag in g
  dim: 14 DECam images on six nights
reproduce:
  command: 'cd findings/code/j1619p0452-galaxy-flare-2017/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/j1619p0452-galaxy-flare-2017/README.md
    label: What each file is, the same quantities from four analyses, limits of the tests
  - path: findings/code/j1619p0452-galaxy-flare-2017/measure.py
    label: Recomputes the quoted numbers
  - path: findings/code/j1619p0452-galaxy-flare-2017/gaia_epochs.csv
    label: The 77 Gaia passes
  - path: findings/code/j1619p0452-galaxy-flare-2017/gaia_positions.csv
    label: Gaia's position measurement for each pass
  - path: findings/code/j1619p0452-galaxy-flare-2017/comparison_positions.csv
    label: The same for 42 comparison sources
  - path: findings/code/j1619p0452-galaxy-flare-2017/gaia_passbands.csv
    label: Gaia DR4 passbands
  - path: findings/code/j1619p0452-galaxy-flare-2017/decam.csv
    label: DECam brightness of the galaxy, field stars and field galaxies, 2016 to 2021
  - path: findings/code/j1619p0452-galaxy-flare-2017/ztf.csv
    label: ZTF light curves, 2018 to 2025
  - path: findings/code/j1619p0452-galaxy-flare-2017/ztf_alerts.csv
    label: All 638 detections in ZTF's public alerts
  - path: findings/code/j1619p0452-galaxy-flare-2017/ztf_references.csv
    label: Dates of ZTF's comparison images
  - path: findings/code/j1619p0452-galaxy-flare-2017/colour_controls.csv
    label: Late colours of published supernovae and disruptions
  - path: findings/code/j1619p0452-galaxy-flare-2017/desi_spectrum.csv
    label: Parts of the DESI spectrum of 2022
  - path: findings/code/j1619p0452-galaxy-flare-2017/numbers.json
    label: Output of measure.py
  - path: findings/code/j1619p0452-galaxy-flare-2017/series.csv
    label: What the figure shows
  - path: findings/code/j1619p0452-galaxy-flare-2017/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. The DECam images are not attached.
credit:
  observed_by: ESA Gaia (DPAC); DECam; ZTF; DESI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Chen et al. (2020) had already listed the galaxy as a suspected variable in ZTF, and Arévalo et al. (2026) as a transient by machine, without describing the flare.'
data:
  survey: Gaia DR4; DECam; ZTF; DESI
  release: 'Gaia DR4 epoch photometry and epoch astrometry; public DECam images of 2016 to 2021 from the NOIRLab Astro Data Archive (programs 2014B-0404, 2017A-0060, 2020B-0253); ZTF DR24 light curves and public alerts; DESI DR1 spectrum (target 39627909542973985)'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). DECam: Flaugher et al. 2015; Astro Data Archive at NSF NOIRLab. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves through the SNAD ZTF viewer (Malanchev et al. 2023), alerts through ALeRCE (Förster et al. 2021), reference dates from the NASA/IPAC Infrared Science Archive. DESI DR1 (CC BY 4.0): DESI Collaboration, through SPARCL at the Astro Data Lab. Comparison supernovae: ZTF Bright Transient Survey (Fremling et al. 2020; Perley et al. 2020). Comparison disruptions: manyTDE (Mummery et al. 2024) and the discovery papers named in the README.'
known_check:
  date: '2026-12-29'
  sources:
  - Skydex entries (3,309, copy of 2026-12-29 07:35 UTC) by Gaia number, names and position; pull requests up to 5115 by Gaia number and names
  - 'Transient Name Server: the public copy at Fink of 2026-12-28 (325,173 rows) and D. Bishop''s Latest Supernovae pages, by position'
  - Gaia Photometric Science Alerts (table in DR4); ALeRCE; Fink; NED; SDSS DR20 spectra (SpecObjAll and spAll)
  - NASA ADS full text, arXiv, GitHub code, a local Zenodo index and local copies of 22 public result archives, by names and Gaia number
  - 'VizieR: all catalogues within 3 arcsec of the position (Harvard mirror, 29 December 2026); on the Chinese mirror also by name: ZTF variables (Chen et al. 2020), ATLAS variables, Gaia DR3 variability, nuclear transients in Gaia (Kostrzewa-Rutkowska et al. 2018), Milliquas, AAVSO VSX'
  result: 'No description of the flare found. The nearest object in the Transient Name Server copy is 13.6 arcmin away. Chen et al. (2020) list the galaxy among suspected ZTF variables, with periods of 0.998 and 947 days and no mention of a flare (their data include its fading). Arévalo et al. (2026, A&A 705, A247) sorted its ZTF light curve by machine as a transient (0.94) of class SN-other (0.63), one of 39.8 million light curves. Cavuoti et al. (2014) list the galaxy as a candidate active nucleus by its SDSS colours. Gaia DR4''s automatic variability classes call it an active nucleus (0.92; supernova 0.04), but it is not in Gaia''s own list of variable active nuclei (table vari_agn). It is not among the 53 flares in galaxy centres that Owen Colegrove (@emrgnt-cmplxty) found in Gaia DR4 (Skydex, flares-in-galaxy-centers-2014-2020, 27 December 2026), nor in the longer table attached there, nor among the 12,251 ZTF candidates of Anilkumar et al. (arXiv:2607.28510). It is not named in Quintin et al. (2026), Majumdar et al. (arXiv:2612.10806), Fazal (TNS AstroNote 2026-374) or McDermott (2026-378). Fink''s record of ZTF19aapvtgw (341 alerts since February 2020, all fainter) carries no Transient Name Server name and no SIMBAD match. Pan-STARRS DR2''s summary (mean date September 2012) shows no earlier flare: its ten g measurements lie between 19.55 and 19.73. Not checked: SIMBAD itself, ATLAS photometry, WISeREP, X-ray and ultraviolet archives.'
reported_to: not yet
---

## Plain-language summary
Between late April and early August 2017 the centre of a galaxy about 1.5 billion light-years away became at least nine times brighter. It shone blue for more than a year while it faded, and a little of the extra light was still there in 2021. The cause is not known.

## Earlier work
[Chen et al. (2020)](https://ui.adsabs.harvard.edu/abs/2020ApJS..249...18C) list the galaxy as a suspected variable in ZTF. A computer program of [Arévalo et al. (2026)](https://arxiv.org/abs/2510.06898) sorted its ZTF light curve as a transient, with "SN-other" (a supernova not of type Ia) as the likeliest kind (0.63; 17% of such labels were right in their test). Neither describes the flare. We add its rise, height, place, colour and slow end. We found no earlier description of it in the lists we could search.

## Method
We subtracted the galaxy's quiet level from Gaia and ZTF measurements, and compared it with stars in 23 DECam images. Four AI agents measured the main numbers, one without being told the result; ranges span them.

## Results
- **Before:** 18 Gaia visits from September 2014 to March 2017 scatter by 4%. On 25 April 2017 the galaxy was 0 to 0.05 mag brighter in DECam than in April 2016, too little to tell.
- **Flare:** 9.2 times the quiet level on 2 August 2017, 8.3 on 29 August, 5.7 on 25 September. The true peak may have been earlier and higher.
- **Second telescope:** in August 2018 DECam found the galaxy 0.5 mag brighter in g and 0.3 in r than in 2016. In June 2021 it was still 0.12 to 0.15 mag brighter in g than in 2016, and 0.07 to 0.11 than in April 2017.
- **Colour:** in Gaia, black bodies of 9,000 to 15,000 K, mostly near 10,000 K, fit best from August 2017 to autumn 2018. ZTF's g-r in 2018 points to about 12,000 K. Dust in the galaxy itself would hide a hotter source.
- **Power:** about 10^44 erg/s on 2 August 2017, if it shone like a black body.
- **Alerts:** ZTF's g and r comparison images in its main field here date from March to September 2018, while the flare still shone. All 638 detections in its public alerts say "fainter".
- **Place:** 7 mas (thousandths of an arcsecond; 15 parsecs) from the quiet centre. False shifts reach 9 mas (95%) in 42 comparison sources, so we see no real offset.

## What it could be
| Idea | Evidence |
|---|---|
| Star torn apart by the central black hole | Would fit the place, the blue colour, the slow fading and the light left in 2021. But about 10,000 K on 2 August 2017 is cool for one |
| Outburst of a weak active nucleus | Not excluded: a DESI spectrum of April 2022 shows gas lines as from shocks or a weak active nucleus, Gaia's automatic classes say active nucleus, and [Cavuoti et al. (2014)](https://ui.adsabs.harvard.edu/abs/2014MNRAS.437..968C) had picked the galaxy as a candidate by its SDSS colours. No clear broad line; steady before 2017 |
| Unusual supernova | Not excluded: Gaia's coarse spectra near the peak also fit a young, hydrogen-rich one. But 150 to 400 days later the 12 best measured type IIn supernovae in ZTF had g-r of +0.2 to +1.6; this flare had -0.1, five published disruptions -0.3 to 0.0 |

## Limits
- We know of no detailed spectrum taken during the flare.
- Three of our five rules for a disruption candidate, set beforehand, were not met: heat, no sign of an active nucleus, spectrum near the peak. The colour comparison was chosen after we had seen the colours.
- Not yet checked: ATLAS photometry of May to August 2017, which could show the rise.
