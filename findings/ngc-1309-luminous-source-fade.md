---
id: ngc-1309-luminous-source-fade
name: 'NGC 1309: a yellow point source brightened by 1.2 mag, then faded by over 3 mag in green light and turned red'
short_description: Yellow point source seen in the galaxy NGC 1309 brightened from 2005 to 2021, then lost most of its visible light
claim: 'A point-like source at the place of the galaxy NGC 1309 (about 32 Mpc; RA 50.527596, Dec -15.410719) with the colour of a yellow supergiant brightened unevenly by 1.2 mag in F555W between 2005 and February 2019, and was brighter still on 5 August 2021 (r about 22.4 AB). By 16 December 2022 most of its r light was gone (at least about 60%, 2 sigma), while in z it was still seen in October 2023: it had turned red. In October 2025 Hubble sees a faint, very red point at the same place within about 0.005 arcsec: 1.85 mag fainter in F814W than in February 2019, at least 3.2 mag fainter in F555W and at least 3.1 in F435W. The Hubble Catalog of Variables lists it as a variable candidate from images up to 2016; we found no report of the later rise, the fade or a transient. When it faded at the red end is not known. The cause is unknown, we have no spectrum, and nothing shows that a star has died.'
claim_type: 'measurement: fading of a point source already listed as variable (no report of the fade found as of 2026-12-26)'
kind: fading point source, cause unknown
uat:
- Massive stars
- Variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/ngc-1309-luminous-source-fade/figure.webp
  figure_caption: 'Top: Hubble images, 3.6 arcsec wide, north up, east left, same grey scale; red marks point at the source. Third row: ground-based images, 12 arcsec wide, minus the Hubble images of October 2025 without the source, so what is left at the marks is its light on those dates; the wide patch on the left does not belong to it. Bottom: its brightness, fainter downwards. The Hubble points are from one of our three measurements (another gives values about 0.2 mag brighter throughout), those of 2010 were measured separately; the z points are from the fourth measurement. 2010, 2013 and 2014 are from the camera WFC3, the others from ACS. The r point of August 2021 is the middle of four; the first z point is the mean of 2014 to 2018, the last that of 2023. Bars with arrows are upper limits: 2 sigma in r, 95% in F555W. Grey: the time in which most of the r light was lost.'
coords:
  ra_deg: 50.527596
  dec_deg: -15.410719
  epoch_mjd: null
identifiers:
- HSC 56917819
- NGC 1309 J032206.62-152438.6
summary_rows:
- label: Rise, 2005 to February 2019
  value: 1.2 mag at steady colour
  dim: Hubble F555W and F814W
- label: 5 August 2021
  value: r 22.3 to 22.5 (AB)
  dim: CFHT, 1.4 to 1.9 times the light of February 2019
- label: 16 December 2022
  value: at least about 60% of the r light gone
  dim: DECam, 2 sigma; four measurements give 79 to 96%
- label: August 2022 to October 2023
  value: still there in z, 2.0 +- 0.2 microjansky
  dim: DECam; 1.8 +- 0.3 in 2014 to 2018
- label: October 2025
  value: F814W 24.55 to 24.74 (AB), F555W fainter than about 26.3
  dim: Hubble; F555W-F814W was 0.6 (Vega), now redder than about 2.0 (2.7 if the 2.4 sigma trace in F555W is real)
reproduce:
  command: 'cd findings/code/ngc-1309-luminous-source-fade/ && uv run --with numpy,pandas python check_numbers.py'
  files:
  - path: findings/code/ngc-1309-luminous-source-fade/README.md
    label: What each file is, how the tables were made, further checks
  - path: findings/code/ngc-1309-luminous-source-fade/check_numbers.py
    label: Works out the quoted numbers
  - path: findings/code/ngc-1309-luminous-source-fade/hubble_visits.csv
    label: The source on each usable Hubble visit, three measurements (July 2010 separately)
  - path: findings/code/ngc-1309-luminous-source-fade/neighbours.csv
    label: 317 neighbours in 2005, 2019 and 2025
  - path: findings/code/ngc-1309-luminous-source-fade/leftover_2025.csv
    label: Light of October 2025 against blank places
  - path: findings/code/ngc-1309-luminous-source-fade/hubble_2010.csv
    label: The source in July 2010, visible light and 1.6 micron
  - path: findings/code/ngc-1309-luminous-source-fade/stars_2010.csv
    label: Stars of the field in 2005, 2010 (1.6 micron) and 2019
  - path: findings/code/ngc-1309-luminous-source-fade/year_2010.py
    label: Measures the images of July 2010
  - path: findings/code/ngc-1309-luminous-source-fade/ground.csv
    label: Changes in r, i and z from the ground, measurements 1 to 3
  - path: findings/code/ngc-1309-luminous-source-fade/ground_direct.csv
    label: The source on 86 ground-based images, measurement 4
  - path: findings/code/ngc-1309-luminous-source-fade/ground_controls.json
    label: The same at 300 stars and 300 empty places, for the errors
  - path: findings/code/ngc-1309-luminous-source-fade/m4_template.py
    label: Measurement 4, prepares the Hubble images
  - path: findings/code/ngc-1309-luminous-source-fade/m4_ground_direct.py
    label: Measurement 4, compares ground-based images with Hubble
  - path: findings/code/ngc-1309-luminous-source-fade/ground_frames.csv
    label: List of the ground-based images
  - path: findings/code/ngc-1309-luminous-source-fade/atlas_check.py
    label: Looks for an outburst in ATLAS (added 27 December 2026)
  - path: findings/code/ngc-1309-luminous-source-fade/atlas_nights.csv
    label: ATLAS brightness of this place, night by night, 2019 to 2026
  - path: findings/code/ngc-1309-luminous-source-fade/make_figure.py
    label: Draws the figure
  - path: findings/code/ngc-1309-luminous-source-fade/stamps.json
    label: The Hubble cut-outs in the figure
  - path: findings/code/ngc-1309-luminous-source-fade/ground_stamps.json
    label: The ground-based cut-outs in the figure
  repo: null
  data_inputs: Public archive images, listed under data. Raw images are not attached.
credit:
  observed_by: NASA/ESA Hubble Space Telescope; CFHT MegaCam; DECam; ZTF; NEOWISE; ATLAS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents
data:
  survey: Hubble ACS and WFC3; CFHT MegaCam; DECam; NEOWISE; ZTF; ATLAS
  release: Hubble programmes 10497, 10711, 10802, 11570, 12880, 12913, 13360, 13757, 15205, 16741 and 17907 (2005 to 2025), pipeline images of single visits; CFHT programmes 05BT01 and 21BC05; DECam programmes 2012B-0001, 2022B-297190, 2023A-881453, 2023B-735801 and 2023B-184194; NEOWISE single exposures up to January 2024; ZTF alerts and nights of observation; Hubble Source Catalog version 3; Hubble Catalog of Variables
  usage_rules: 'Public data. Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the archive at the Space Telescope Science Institute, operated by AURA under NASA contract NAS 5-26555, and through the Canadian Astronomy Data Centre. The images of October 2025 come from programme 17907 (M. Schwab), those of 2016 and 2019 from 13757 and 15205 (S. Jha), those of 2005 and 2010 mostly from 10497 and 11570 (A. Riess). Hubble Source Catalog: Whitmore et al. 2016. Hubble Catalog of Variables: Bonanos et al. 2019, through VizieR (CDS). CFHT: MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, through the Canadian Astronomy Data Centre; the images of 5 August 2021 come from programme 21BC05 (K. Spekkens). DECam: Dark Energy Camera, Cerro Tololo Inter-American Observatory, through the NSF NOIRLab Astro Data Archive; the images of 2022 and 2023, which help to date the fade, come from programmes 2022B-297190, 2023A-881453 and 2023B-735801 (Palmese and Wang), those of 2014 to 2018 from 2012B-0001 (Dark Energy Survey, Frieman), the blue images of late 2025 from 2023B-184194 (Dey and Schlegel). Field stars for the ground-based images: Pan-STARRS1 (Chambers et al. 2016) and Gaia (ESA, DPAC). NEOWISE: Mainzer et al. 2014, via the NASA/IPAC Infrared Science Archive. ZTF: Bellm et al. 2019, Masci et al. 2019; alerts through ALeRCE (Förster et al. 2021), nights through the SNAD light-curve server. ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex, 26 December, 2,735 entries by galaxy name, position and MatchID; its pull requests on GitHub, open and closed, by the same
  - ADS, 26 December (abstracts on NGC 1309, full text by galaxy name, MatchID and coordinates), and arXiv
  - GitHub code by galaxy name and MatchID; a local copy of 2,332 recent Zenodo records on Gaia data release 4, by galaxy name (nothing)
  - Hubble Catalog of Variables (Bonanos et al. 2019, A&A 630, A92; VizieR J/A+A/630/A92)
  - VizieR, 1.5 arcsec around the source in 18 other catalogues, among them Gaia DR3, Pan-STARRS1, AllWISE, CatWISE, VSX, Milliquas and the Chandra and XMM-Newton source lists (no entry)
  - McCully et al. 2022 and Schwab et al. 2025 (arXiv:2504.01063) on SN 2012Z, which use images of the same field, read for this source
  - Reynolds, Fraser and Gilmore 2015 (MNRAS 453, 2885), a Hubble search for vanished massive stars, searched for NGC 1309 (not in it)
  - NED, 14 arcsec around the source (nothing)
  - Transient lists of rochesterastronomy.org for 2019 to 2025 (nothing within 4 arcmin) and Gaia alerts (nothing within 1 degree)
  - ZTF alerts through ALeRCE (none within 11 arcsec)
  - A public copy of the list of the Transient Name Server, 30 March 2026 (starhash, arXiv:2603.29584), read on 27 December (nothing within 23 arcmin; the copy has few objects from before 2016, and SN 2012Z in this galaxy is not in it)
  - Hubble Source Catalog version 3
  result: 'Listed as a variable candidate in F814W in the Hubble Catalog of Variables (same MatchID, 56917819, images up to 2016; automatic class 1, not checked by an expert there). We found no report of the later rise, the fade or a transient at its place. A table of tests in a Skydex follow-up by Will DePue (25 December, on NGC 3621) has two on NGC 1309 without naming a star or position; as we read them, their numbers do not fit this source. Not checked: the Transient Name Server itself (no account; the copy covers mainly 2016 to March 2026), SIMBAD (offline), all of Zenodo, and all of VizieR at once (the reply was cut off twice).'
reported_to: not yet
---

## Plain-language summary
A yellow point of light seen in the galaxy NGC 1309, probably a very luminous star there, grew brighter for years. After August 2021 it lost most of its visible light and turned red. A faint red point is left. We do not know what happened.

## Introduction
Massive stars can fade because they collapse (candidates: N6946-BH1, Adams et al. 2017; M31-2014-DS1, De et al. 2026, arXiv:2410.14778), merge, end an eruption or hide in dust. At least one came back: M51-DS1 had brightened again by 2021 (Jencson et al. 2022). Reynolds et al. 2015 searched Hubble images for such stars. The most similar case we know on Skydex is a [yellow supergiant candidate in NGC 1637](https://skydex.org/vanished-stars-hendrik) (Hendrik); two red faders are [NGC 3621 HSC 44261340](https://skydex.org/ngc-3621-hsc-44261340-fade) and [NGC 7250 HSC 85058936](https://skydex.org/ngc-7250-hsc-85058936-fading) (Craig Vander Galien). Hendrik's [16 long outbursts](https://skydex.org/long-stellar-outbursts-hendrik) include five other stars in NGC 1309. The Hubble Catalog of Variables (Bonanos et al. 2019) already lists this source as a variable candidate.

## Methods
We compared Hubble star lists of 167 nearby galaxies years apart; this is the one case that passed our strict cuts and stayed unexplained. Three separate programs measured it, one of them blind. A fourth compared each ground-based image directly with Hubble's, blurred to match.

## Results
| AB magnitude | 2005 | February 2019 | October 2025 |
|---|---|---|---|
| F435W | 24.31 to 24.62 | 23.20 to 23.46 | fainter than about 26.6 |
| F555W | 24.05 to 24.28 | 22.88 to 23.09 | fainter than about 26.3 |
| F814W | 23.87 to 24.08 | 22.68 to 22.89 | 24.55 to 24.74 |

F435W is a blue filter, F555W green to yellow, F814W far red. Ranges span the three measurements; limits are 95%. The rise was uneven. At 32 Mpc (Riess et al. 2022) the absolute visual magnitude in 2019 was about -9.6.

| Ground, microjansky | 2014 to 2018 | 5 August 2021 | 16 December 2022 | 2023 |
|---|---|---|---|---|
| r | 1.8 ± 0.2 | 3.5 ± 0.2 | 0.7 ± 0.3 | 0.5 ± 0.4 |
| i | 1.7 ± 0.2 | | | 1.5 ± 0.3 |
| z | 1.8 ± 0.3 | | 2.2 ± 0.4 | 2.1 ± 0.3 |

These values are from the fourth measurement; the other three give 3.8 to 4.3 for August 2021. 1.8 microjansky is AB magnitude 23.3, 3.5 is 22.5, 0.7 is 24.3; r is red light, i and z lie further towards the infrared. So most of the r light was gone while i and z still stood near their level of 2014 to 2018. In October 2025 Hubble gives about 0.5 in F814W, a filter close to i, about 3 sigma below i in 2023.

## Ruled out
| Explanation | Evidence against it |
|---|---|
| Faulty late images | none of 317 neighbours faded even half as much from 2019 to 2025 |
| Nearby foreground star or asteroid | same place in 2005, 2019 and 2025 within about 0.005 arcsec |
| Red star of constant brightness beside it | at 1.6 micron, July 2010 gave 0.65 to 0.86 microjansky in all; that star alone should give about 1.1 (0.8 to 1.5), and together with the yellow light at least about 1.2 |
| Ordinary galaxy behind | the red source is as sharp as a star |

## Limits
- **Not decided:** end of a luminous-blue-variable eruption with new dust, survivor behind dust, merger, failed supernova, or a red companion that brightened later.
- **No spectrum.** Only its position ties it to NGC 1309. A background quasar is not excluded, though its light fell towards 1.6 micron, as in a star.
- **Dates are coarse.** We have no usable r image between August 2021 and December 2022, and the DECam archive lists no i or z image after October 2023.
- **An outburst could have been missed.** ZTF has almost no data from 22 November 2021 to 14 August 2022 and misses anything fainter than about absolute magnitude -12. ATLAS, checked after posting, shows nothing on 49 nights in that gap, but reaches only absolute magnitude -12.5 to -13 a night and has one night between 20 February and 13 July 2022. DECam images from 18 October to 19 December 2025 show that its blue light had not come back.
- **Infrared.** NEOWISE shows nothing new to January 2024, but would miss a star of under a million Suns behind warm dust.

## Corrections

- 2026-12-27: Added a check of ATLAS forced photometry (January 2019 to December 2026), which the page had listed as not checked. No night stands out by more than 3.2 sigma. The measurements and the claim are unchanged.
- 2026-12-27: The title, short description, claim and kind now state only what was measured. The word "luminous" is gone from them, because no spectrum shows the distance. The label "candidate" is gone too, because the fade is measured; what the source is stays unknown. Added a check of a public copy of the Transient Name Server's list, which covers mainly 2016 to March 2026. The measurements are unchanged.
