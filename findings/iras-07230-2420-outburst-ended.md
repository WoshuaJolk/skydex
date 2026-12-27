---
id: iras-07230-2420-outburst-ended
name: 'IRAS 07230-2420 faded to 1% of its red light after a bright phase of at least 12 years'
short_description: 'A young-star candidate, bright for at least 12 years, faded in 2018-2022 to 1% of its red light and stayed faint'
claim: '2MASS J07251365-2426285 = IRAS 07230-2420, a catalogued young-star candidate towards the dark cloud Lynds 1664, was faint on 2 February 1999 and in a bright phase from at least 30 December 2009 to early 2022. During that phase its visible or far-red light was at times more than 2 mag below its peak, for example in 2011, in late 2013, for much of 2015 to 2017 and in September 2020. Its 3.4 micron light began to fade in late 2018. Its red light collapsed in early 2022; from November 2022 to March 2026 it was about 5 mag below its level of 2018-19. In autumn 2025 its infrared light dropped again, and it was still low in early November 2026. We know of no classification spectrum and of no spectrum since the fall.'
claim_type: 'measurement: new behaviour of a catalogued star (no published report found as of 2026-12-27)'
kind: young star candidate, faded after a long bright phase
uat:
- Young stellar objects
- Variable stars
- Stellar accretion
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutouts:
  - src: findings/assets/iras-07230-2420-outburst-ended/2018-11.webp
    label: '8 November 2018, ZTF r: bright'
    crosshair: [0.5, 0.5]
  - src: findings/assets/iras-07230-2420-outburst-ended/2022-04.webp
    label: '2 April 2022, ZTF r: during the collapse'
    crosshair: [0.5, 0.5]
  - src: findings/assets/iras-07230-2420-outburst-ended/2025-12.webp
    label: '22 December 2025, ZTF r: still faint'
    crosshair: [0.5, 0.5]
  fov_arcsec: 90
  survey: auto
  scale_label: '90" across; N up, E left; same brightness scale in all three'
  figure: findings/assets/iras-07230-2420-outburst-ended/figure.webp
  figure_caption: 'Top: visible light since 1953. Bottom: infrared light since 1999, on a logarithmic scale. The time axis is cut between 2001 and 2009. The grey band marks January to early April 2022. SPHEREx and WISE measure slightly different bands. The ASAS-SN points are 8-day medians around the collapse, raised by 0.24 mJy to match ZTF.'
coords:
  ra_deg: 111.306862
  dec_deg: -24.441288
  epoch_mjd: null
identifiers:
- IRAS 07230-2420
- 2MASS J07251365-2426285
- Gaia DR4 5616795162696331520
- WISEA J072513.64-242628.6
- ASASSN-V J072513.71-242628.6
- ZTF18adauale
summary_rows:
- label: Before
  value: J 17.0, H 15.4, K 13.7 on 2 February 1999
  dim: 2MASS; i 19.3 on a plate of 20 February 1980, against i 15.0 on 30 December 2009
- label: Bright phase
  value: at least 12 years, at most 23
  dim: from 30 December 2009 at the latest to early 2022; at times more than 2 mag below its peak in visible or far-red light (for example 2011, late 2013, much of 2015 to 2017, September 2020)
- label: Fall in red light
  value: r 14.07 (2018-19), 14.77 (late 2021), 18.99 (from November 2022)
  dim: ZTF medians
- label: Fall at 3.4 micron
  value: 7.75 (October 2018), 9.18 (October 2021), 11.51 (March 2023)
  dim: WISE magnitudes
- label: Second infrared drop
  value: 13 to 8 mJy at 4.0 micron, 15 October to 11 November 2025
  dim: SPHEREx
- label: Latest
  value: red light still missing on 27 December 2026
  dim: ZTF alert; r fainter than about 16.9
reproduce:
  command: 'cd findings/code/iras-07230-2420-outburst-ended/ && uv run --with numpy,pandas python check_numbers.py'
  files:
  - path: findings/code/iras-07230-2420-outburst-ended/README.md
    label: What each file is and how the numbers were made
  - path: findings/code/iras-07230-2420-outburst-ended/check_numbers.py
    label: Works out the quoted numbers
  - path: findings/code/iras-07230-2420-outburst-ended/brightness.csv
    label: Brightness from 1953 to 2026, survey by survey
  - path: findings/code/iras-07230-2420-outburst-ended/asassn.csv
    label: ASAS-SN light curve
  - path: findings/code/iras-07230-2420-outburst-ended/spherex.csv
    label: SPHEREx brightness, image by image, with two comparison stars
  - path: findings/code/iras-07230-2420-outburst-ended/ztf_alerts.csv
    label: ZTF alerts to 27 December 2026
  - path: findings/code/iras-07230-2420-outburst-ended/midinfrared.csv
    label: Brightness at 8 to 12 micron, 1983 to 2010
  - path: findings/code/iras-07230-2420-outburst-ended/calcium.csv
    label: Calcium emission by year
  - path: findings/code/iras-07230-2420-outburst-ended/calcium.py
    label: How the calcium emission was measured (needs the spectra)
  - path: findings/code/iras-07230-2420-outburst-ended/make_tables.py
    label: How the other tables were made (needs the raw downloads)
  - path: findings/code/iras-07230-2420-outburst-ended/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. Images and spectra are not attached.
credit:
  observed_by: ZTF; ASAS-SN; ESA Gaia (DPAC); WISE and NEOWISE; SPHEREx; Pan-STARRS1; 2MASS; Digitized Sky Survey; IRAS; MSX; AKARI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents, in a search for Gaia stars that are missing in SPHEREx images
data:
  survey: ZTF; ASAS-SN; Gaia DR4; WISE and NEOWISE; SPHEREx; Pan-STARRS1; 2MASS; Digitized Sky Survey and SuperCOSMOS; IRAS; MSX; AKARI
  release: ZTF light curve (2018 to March 2025), public science images to 9 March 2026 and alerts to 27 December 2026; ASAS-SN Sky Patrol, release 85548276addd484b; Gaia DR4 light curve and 70 per-visit spectra; WISE and NEOWISE single exposures 2010 to 2024; SPHEREx DR1 (doi:10.26131/IRSA678) and QR3 (doi:10.26131/IRSA662) spectral images, October 2025 to November 2026; Pan-STARRS1 DR2; 2MASS point sources; Digitized Sky Survey scans of 1953 to 1995, Guide Star Catalog 2, SuperCOSMOS; IRAS, MSX6C and AKARI/IRC point sources
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; alerts via ALeRCE (Förster et al. 2021), light curve via the SNAD project. ASAS-SN: Shappee et al. 2014, Kochanek et al. 2017, Sky Patrol V3 (Shappee et al., in preparation); ASAS-SN is supported by the Gordon and Betty Moore Foundation through grants GBMF5490 and GBMF10501, by the Alfred P. Sloan Foundation through grants G-2021-14192 and G-2026-79678, and by the U.S. National Science Foundation through grant AST-2407205. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). WISE and NEOWISE: Wright et al. 2010, Mainzer et al. 2014. SPHEREx: accessed in December 2026; pipeline Akeson et al. 2026 (arXiv:2511.15823). This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This research has made use of the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology. Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016; via MAST at STScI. 2MASS: Skrutskie et al. 2006. Digitized Sky Survey: STScI, from plates of the Palomar Observatory and the UK Schmidt Telescope. SuperCOSMOS Science Archive: Wide-Field Astronomy Unit, University of Edinburgh. Guide Star Catalog 2: Lasker et al. 2008. IRAS Point Source Catalog; MSX: Egan et al. 2003; AKARI: Ishihara et al. 2010, a JAXA project with the participation of ESA. This research has made use of the VizieR catalogue service (CDS), through its mirror at Harvard.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex (2,993 entries by name, Gaia number, cloud and position within 1.5 degrees; pull requests by 12 searches), 2026-12-27
  - ADS full text by IRAS, 2MASS, WISE and Gaia names and by cloud, 2026-12-27
  - arXiv by name and cloud, and the texts of more than 40 papers on young-star outbursts and large infrared changes, 2026-12-27
  - VizieR, all journal tables (Harvard mirror, complete to 2026-10-14; 16 hold the star), 2026-12-27
  - AAVSO VSX (VizieR copy of 2026-10-18, nothing within 20 arcsec), 2026-12-27
  - VarWISE catalogue of infrared variables (Paz et al. 2026) at IRSA, no entry within 36 arcsec, 2026-12-27
  - ALeRCE (ZTF18adauale, unclassified), GitHub code by four names, Zenodo records by name, two web searches, 2026-12-27
  result: 'No report of the long bright phase or of its end found. The star is already listed as a variable of type YSO by ASAS-SN (Jayasinghe et al.), as an irregular variable by ATLAS (Heinze et al. 2018), as a large-amplitude variable by Mowlavi et al. 2021, as a young-star candidate by Marton et al. 2019 and in Gaia DR4, as an H-alpha source in Gaia-HELIX (Malhotra et al. 2026), as a long-period variable candidate (108 days) by Suresh et al. 2024, and as a quasar candidate by Secrest et al. 2015 and Paine et al. 2018. Not checked: SIMBAD and the VSX website (offline); the Transient Name Server; the list of variable WISE sources by Kang et al. (arXiv:2511.22071); the WISE Transients Project catalogue (De et al. 2026, arXiv:2611.38160).'
reported_to: not yet
---

## Plain-language summary
Young stars grow by taking in gas, sometimes in outbursts that last for years. This likely young star was faint in 1999 and bright from at least the end of 2009. It began to fade in the infrared in late 2018, its visible light collapsed early in 2022, and it was still faint in December 2026. This may be the end of a long outburst, or one of several low states. We know of no spectrum taken since the fall.

## Results
| When | Brightness | Source |
|---|---|---|
| 20 Feb 1980 | i 19.3 | sky survey plate |
| 2 Feb 1999 | J 17.0, H 15.4, K 13.7 | 2MASS |
| 30 Dec 2009 | i 15.0 | Pan-STARRS |
| 2010 to March 2019 | 3.4 micron: 7.3 to 8.1 mag, 12 visits | WISE |
| 2018-19 | r 14.07 | ZTF |
| Late 2021 | r 14.77; 3.4 micron: 9.2 mag | ZTF, WISE |
| 12 Feb, 2 Apr 2022 | r 15.6, 17.45 | ZTF |
| Nov 2022 to March 2025 | r 18.99, flat | ZTF |
| March 2023, March 2024 | 3.4 micron: 11.5, 10.8 mag | WISE |

- **Second drop.** From mid-October to mid-November 2025 the 4.0 micron light fell from 13 to 8 mJy. By April 2026 about three quarters of the 2.2 micron light was gone (SPHEREx).
- **Gas.** Gaia's spectra show calcium emission in every year from 2014 to 2020, as expected if the star was taking in gas.
- **No return seen.** ASAS-SN caught a short, partial recovery in May 2022 (g about 17.6). From September 2022 to November 2026 no 30-day median was brighter than g 18.4.

Kulkarni et al. (2026, ApJ 1000, 188) describe similar long outbursts, some with a steep end.

## Ruled out
| Idea | Evidence against it |
|---|---|
| Fault in one survey | ZTF, ASAS-SN and WISE show the fall; comparison stars stay steady in WISE and SPHEREx |
| Neighbour mixed in | nearest Gaia star 12.4 arcsec away, G 19.2 |
| Ordinary dust in front, alone | it would dim 3.4 micron by about 0.4 mag and redden g-r by well over 1 mag; seen after late 2021: 2.3 and 0.2 mag |

Grey or very thick dust may still have added to the visible fall. From March 2016 to June 2017 Gaia saw the star mostly at G 16 to 17.5, against 14.3 in 2018-19, with little change of colour. That time the infrared stayed bright and the visible light came back.

## Limits
- "Young" rests on warm dust, calcium and H-alpha emission, and a place 12 arcmin from a known young star in Lynds 1664 (Magakian et al. 2016). We know of no classification spectrum, so another kind of dusty variable star is not excluded.
- The start is not dated: between February 1999 and December 2009.
- It was not quiet before. Plates of 1984 and 1995 show red light of 17.1 to 17.4, between the bright and the faint level, and it gave 0.2 to 0.4 Jy at 8 to 12 micron in 1983, 1996-97 and 2006-07, against 0.9 Jy in 2010. There may have been earlier bright phases.
- The IRAS position (1983) is 42 arcsec from the star, beyond its quoted error of 29 arcsec, but no other WISE source within 2 arcmin of it reaches 2% of this star's 12 micron light.
- We have no data from early June to early August 2022.
- The distance is unknown (poor Gaia fit), and so is the light now emitted beyond 5 micron.
