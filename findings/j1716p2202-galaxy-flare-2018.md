---
id: j1716p2202-galaxy-flare-2018
name: 'J171627+220237: a galaxy''s centre brightened by 0.64 mag in spring 2018 and was quiet by December'
short_description: A galaxy's centre brightened by 0.64 mag in 2018, just when the ZTF survey took its comparison images there
claim: 'Gaia DR4, ZTF and DECam show one flare in eleven years of data at the centre of the star-forming galaxy J171627.00+220237.2 (z = 0.1638), in spring 2018. It was absent on 22 January and present on 16 March, stood 0.64 mag above the quiet level at Gaia''s brightest visit (G band, 28 April), reached an absolute magnitude of about -20.9 near 410 nm, and faded by a factor e every 63 to 80 days, to within 3% of the old level in December. The added light lay about 0.01 arcsec or less from the galaxy''s light centre and stayed blue (g-r between -0.4 and -0.1) for at least four months. All 1,082 detections in ZTF''s public alerts say "fainter", because its comparison images were taken during the flare. We found no report of it, but could not search the Transient Name Server by position. The cause is open.'
claim_type: archival discovery
kind: nuclear flare of unknown cause
uat:
- Transient sources
- Galaxy nuclei
- Starburst galaxies
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/j1716p2202-galaxy-flare-2018/figure.webp
  figure_caption: 'Top: light of the galaxy''s centre, 2014 to 2025. Middle: added light in 2018. Bottom: its colour, corrected for dust in our Galaxy. Bars: 1 sigma.'
coords:
  ra_deg: 259.112521
  dec_deg: 22.043671
  epoch_mjd: null
identifiers:
- Gaia DR4 4567591242766801664
- WISEA J171627.00+220237.2
- ZTF18aazzeum
- ZTF18adkhppq
summary_rows:
- label: Brightest Gaia visit
  value: G 17.78 on 2018-04-28
  dim: quiet level 18.42
- label: Absolute magnitude
  value: about -20.9 near 410 nm
  dim: average of March and April 2018; redshift 0.1638 from DESI
- label: Fall by a factor e
  value: 63 to 80 days
  dim: as seen from Earth, depending on the band
- label: Colour of the added light
  value: g-r between -0.4 and -0.1
  dim: no reddening seen from late March to late August 2018
- label: Distance from the light centre
  value: about 0.01 arcsec or less
  dim: 25 parsecs; Gaia epoch astrometry
- label: Detections in public ZTF alerts
  value: 1,082, all "fainter"
  dim: from ALeRCE, June 2018 to February 2026
reproduce:
  command: 'cd findings/code/j1716p2202-galaxy-flare-2018/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/j1716p2202-galaxy-flare-2018/README.md
    label: What each file is, the same quantities from four analyses, limits of the tests
  - path: findings/code/j1716p2202-galaxy-flare-2018/measure.py
    label: Recomputes the quoted numbers
  - path: findings/code/j1716p2202-galaxy-flare-2018/gaia_epochs.csv
    label: The 199 Gaia passes
  - path: findings/code/j1716p2202-galaxy-flare-2018/gaia_positions.csv
    label: Gaia's position measurement for each pass
  - path: findings/code/j1716p2202-galaxy-flare-2018/ztf.csv
    label: ZTF light curves, 2018 to 2025
  - path: findings/code/j1716p2202-galaxy-flare-2018/ztf_alerts.csv
    label: All 1,082 detections in ZTF's public alerts
  - path: findings/code/j1716p2202-galaxy-flare-2018/ztf_references.csv
    label: Dates of ZTF's comparison images
  - path: findings/code/j1716p2202-galaxy-flare-2018/decam.csv
    label: DECam brightness against field stars, 2015 to 2025
  - path: findings/code/j1716p2202-galaxy-flare-2018/colour_controls.csv
    label: Late colours of published disruptions, supernovae and active-nucleus flares
  - path: findings/code/j1716p2202-galaxy-flare-2018/steadiness.csv
    label: Yearly steadiness of active nuclei and starburst galaxies in ZTF
  - path: findings/code/j1716p2202-galaxy-flare-2018/desi_spectrum.csv
    label: Parts of the DESI spectrum of 2021
  - path: findings/code/j1716p2202-galaxy-flare-2018/numbers.json
    label: Output of measure.py
  - path: findings/code/j1716p2202-galaxy-flare-2018/series.csv
    label: What the figure shows
  - path: findings/code/j1716p2202-galaxy-flare-2018/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. The DECam images are not attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; DECam; DESI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Chen et al. (2020) had already listed the galaxy as a suspected variable in ZTF, without describing a flare.'
data:
  survey: Gaia DR4; ZTF; DECam; DESI
  release: 'Gaia DR4 epoch photometry and epoch astrometry; ZTF DR24 light curves, public alerts and reference-image table; public DECam images of 2015 to 2025 from the NOIRLab Astro Data Archive; DESI DR1 spectrum (target 39628308089930020)'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves through the SNAD ZTF viewer (Malanchev et al. 2023), alerts through ALeRCE (Förster et al. 2021), reference dates from the NASA/IPAC Infrared Science Archive. DECam: Flaugher et al. 2015; Astro Data Archive at NSF NOIRLab. DESI DR1 (CC BY 4.0): DESI Collaboration, through SPARCL at the Astro Data Lab. Comparison supernovae: ZTF Bright Transient Survey (Fremling et al. 2020; Perley et al. 2020). Comparison disruptions: manyTDE v0.7 (Mummery et al. 2024) and the discovery papers named in the README. Comparison galaxies: Sloan Digital Sky Survey spectra.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries (3,005, copy of 2026-12-27 19:28 UTC) by Gaia number, names and position; its live list and pull requests up to 4517 (2026-12-27 22:00 UTC) by Gaia number, names and topic
  - 'Transient Name Server: a public copy of March 2026 (193,098 objects) and D. Bishop''s Latest Supernovae pages for 2014 to 2026 (the 2018 page fetched again on 2026-12-27), by position'
  - Gaia Photometric Science Alerts and the alerts table in DR4; ALeRCE; Fink; NED
  - NASA ADS full text, arXiv, GitHub code, a local Zenodo index, a copy of the SCI archive (github.com/ag8/sci-archive) and web searches, by names and topic
  - 'VizieR (Harvard mirror, data to October 2026): all journal tables, by position'
  result: 'No report of the flare found. The nearest object in the March copy of the Transient Name Server is 6.7 arcmin away. Chen et al. (2020) list the galaxy among suspected ZTF variables, with periods of 381 and 390 days and no mention of a flare (their data include it). Gaia DR4''s automatic variability classes call it an active nucleus (0.9999). It is not named in Quintin et al. (2026), 19 overlooked nuclear transients from the ZTF archive, nor in Majumdar et al. (arXiv:2612.10806), Gaia DR4 light curves of known nuclear transients. Other archival transients from Gaia DR4: Fazal (TNS AstroNote 2026-374) and McDermott (2026-378). Not checked: a position search at the Transient Name Server itself, WISeREP, the Astronomer''s Telegram, SIMBAD (offline), ATLAS photometry.'
reported_to: not yet
---

## Plain-language summary
In spring 2018 the centre of a galaxy about two billion light-years away flared up, shone blue for months and was back to normal by the end of the year. ZTF finds new lights by comparing each picture with older ones. Here those had been taken during the flare, so its public alerts only ever said that the galaxy had become fainter. The cause is not known.

## Earlier work
[Chen et al. (2020)](https://ui.adsabs.harvard.edu/abs/2020ApJS..249...18C) list the galaxy as a suspected variable in ZTF, with periods of 381 and 390 days. We add the single flare, its place, colour and power, and why the public alerts missed it. [Quintin et al. (2026)](https://arxiv.org/abs/2511.19016) report 19 other flares from the ZTF archive. That a flare can sit in ZTF's comparison images is known: [Pomeroy & Norris (2024)](https://ui.adsabs.harvard.edu/abs/2024MNRAS.530.3043P) met eight ZTF objects, by their account supernovae active while those images were made in early 2018, whose alerts stayed "fainter", and set them aside.

## Method
We subtracted the galaxy's quiet level from Gaia and ZTF measurements, and compared it with field stars in 35 DECam images. Three AI agents repeated the main measurements, one without being told our result; the ranges cover all of them.

## Results
- **Light:** quiet on 22 January 2018. On 16 March DECam saw the galaxy 0.15 ± 0.02 mag brighter in the near infrared (z band). Gaia's brightest visit was on 28 April, 0.64 mag above the quiet level. On 16 May DECam still found 0.37 ± 0.02 mag in g and 0.22 ± 0.01 in r.
- **Other years:** no other flare in Gaia (2014 to 2020) or ZTF (2019 to 2025).
- **Colour:** g-r of the added light averaged between -0.4 and -0.1 in each of six periods from late March to late August (error 0.05 at first, 0.15 at the end), like a black body of 12,000 to 21,000 K. Later it is too faint to tell.
- **Power:** 1 to 2.5 × 10^44 erg/s at the peak, 30 to 60 billion Suns, if it shone like a black body and dust in its own galaxy took none of the light.
- **Alerts:** all 1,082 detections in the public alerts, since 12 June 2018, say "fainter". ZTF's g and r comparison images were taken from 9 March to 21 June 2018. Since 2020 the galaxy has been 93 (g) and 98 (r) microjansky fainter than in them; the flare added about 105 and 95 on average in those weeks.
- **Galaxy:** a DESI spectrum from June 2021 shows strong star formation and no clear broad line. H-alpha falls where our own air absorbs light, so a weak broad line could hide.

## What it could be
| Idea | Evidence |
|---|---|
| Star torn apart by the central black hole | Would fit the colour: 60 to 130 days after their peaks, 10 of 14 published cases were bluer than g-r = -0.1, like this flare. It would fit the place only if the true nucleus lies slightly off the light centre (see Limits) |
| Unusual supernova near the centre | Not excluded. None of 20 long-lived supernovae was that blue, but the bluest is less than 2 sigma from this flare. Of 202 flares with a spectrum in one ZTF search of galaxy centres, most [were supernovae](https://arxiv.org/abs/2610.18633), nearly all ordinary (Concepción et al. 2026) |
| Outburst of an active nucleus | Not excluded: one of three line-ratio diagrams allows a weak one, and Gaia DR4's automatic classes call the galaxy an active nucleus, perhaps because of the flare itself. But yearly ZTF medians vary by only 0.3%, against 2 to 23% in 14 active nuclei with broad lines (13 starburst galaxies: 0.3 to 6%) |
| Ordinary supernova | Too luminous, blue for too long |

## Limits
- We know of no spectrum taken during the flare; its type may stay unknown.
- We could not search the Transient Name Server itself by position; a public copy of March 2026 holds nothing within 6 arcmin.
- ZTF's own count of detections here starts on 24 April 2018, so the survey team may have had a brightening alert that we cannot see.
- We chose the colour limit of -0.1 after seeing the colours, and published disruptions were partly picked for being blue.
- Gaia puts the flare 8 to 9 ± 1 mas (thousandths of an arcsecond) from the light centre of this slightly lopsided galaxy, which may not be its true nucleus. Our rule, set before the tests, asked for no measurable offset, so we do not call the flare a disruption candidate.
