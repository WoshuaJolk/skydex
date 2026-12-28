---
id: white-dwarfs-gaia-caught-switching-off
name: "13 white dwarfs Gaia caught switching off"
batch_count: 13
short_description: "13 dead stars that vanish every 46 minutes to 17 hours; Gaia saw most of them fade within about a minute"
claim: "Eclipses with orbital periods for 13 white dwarf binaries in Gaia DR4. We found no earlier report of the eclipses; a Gaia DR4 table already holds seven of the frequencies, unlabelled. The periods run from 45.56 minutes (SDSS J012905.53-580841.2, a known helium-feeding pair) through 71.12, 84.06 and 91.90 minutes to 17.395 hours. Most were found from fades that Gaia's individual detectors resolve in 5-second steps, and TESS shows the repeats. For the 45.56-minute star, four dated DECam exposures from 2013 to 2016, not used to find the period, show it faint at the predicted times. ATLAS images, not used in the search, later confirmed all 13 periods."
claim_type: new discovery
status: candidate
kind: eclipsing-white-dwarf-binaries
uat:
  - White dwarf stars
  - Eclipsing binary stars
  - Close binary stars
  - Cataclysmic variable stars
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"

viewer: figure

coords:
  ra_deg: 22.272945
  dec_deg: -58.144778
  epoch_mjd: 57657.66

identifiers:
  - "Gaia DR4 4909542996837627648"
  - "SDSS J012905.53-580841.2"
  - "Gaia DR4 6354142194442055680"
  - "WDJ230320.89-771102.45"
  - "Gaia DR4 3803746491877719936"
  - "WDJ110331.46-003949.47"
  - "Gaia DR4 5899029592693715200"
  - "WDJ142451.85-510058.96"
  - "Gaia DR4 5333761078495208320"
  - "Gaia DR4 5036140117120855936"
  - "WDJ013500.47-261240.05"
  - "Gaia DR4 5431432684953300992"
  - "WDJ094259.41-410157.33"
  - "Gaia DR4 5411575539316917760"
  - "WDJ094708.34-455221.54"
  - "Gaia DR4 5728623118797366400"
  - "WDJ090208.23-185654.96"
  - "Gaia DR4 6057247701070681984"
  - "WDJ130647.81-580940.42"
  - "Gaia DR4 6491800015151849984"
  - "WDJ225933.00-584540.28"
  - "Gaia DR4 5569113672717935104"
  - "WDJ062646.12-425404.32"
  - "Gaia DR4 5602308306736175360"
  - "WDJ074926.66-254342.21"

images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  figure: "findings/assets/white-dwarfs-gaia-caught-switching-off/figure.svg"
  figure_caption: "Animated. White points: light of six stars measured every 5 seconds while they crossed Gaia's detectors. The small discs are drawings, not images. Blue: TESS light at the same orbital phase, blurred by its 200-second exposures."

summary_rows:
  - label: periods
    value: "45.56, 71.12, 84.06, 91.90, 117.0, 133.4, 135.0, 146.9, 163.8, 196.8, 233.7, 351.3 min and 17.395 h"
    dim: "full digits in the attached table"
  - label: fading time
    value: "about 30 to 80 s for most"
    dim: "time for the white dwarf's disc to be covered, from 5-second light"
  - label: brightness
    value: "G = 17.9 to 20.2"
    dim: "Gaia DR4"
  - label: control
    value: "2 of 104 ordinary stars pass the loose fade test"
    dim: "neither fades smoothly; 54 of 93 known eclipsing white dwarfs with deep dips do pass"
  - label: spectra
    value: "4 of 13"
    dim: "SDSS-V for the 45.56-minute, 3.89-hour and 5.85-hour stars, DESI for the 84.06-minute star"

reproduce:
  command: "python3 findings/code/white-dwarfs-gaia-caught-switching-off/check_eclipses.py"
  files:
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/check_eclipses.py
      label: "Checks the fades, the TESS dips, every Gaia visit and the DECam exposures"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/systems.json
      label: "Clocks, eclipse lengths and crossing times with ranges"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/gaia_5s_fades.csv
      label: "Gaia light in 5-second steps during the fades"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/gaia_visits.csv
      label: "All Gaia visits of the 13 stars"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/tess_folded.csv
      label: "Folded TESS light"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/decam.csv
      label: "Dated DECam measurements"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/fade_search.py
      label: "The search for fades, for reading (needs Gaia per-detector files)"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/ccdread.py
      label: "Reader and clock conversion for Gaia per-detector light"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/period_search.py
      label: "The period search, for reading"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/tess_cutouts.py
      label: "TESS light from image cut-outs, for reading"
    - path: findings/code/white-dwarfs-gaia-caught-switching-off/unseen_sectors.py
      label: "Test on older TESS sectors with 1,500 wrong periods, for reading"
  repo: null
  data_inputs: "Gaia DR4 EPOCH_PHOTOMETRY_CCD from the ESA data server; TESS full-frame images through TESScut; NOIRLab Source Catalog DR2 single exposures; DESI DR1 spectrum 39627769390304554; Montreal white dwarf models; Mamajek dwarf colour table"

credit:
  observed_by: "ESA Gaia (DPAC); NASA TESS; the DECam observers behind the NOIRLab Source Catalog; DESI"
  measured_by: "Eclipse fits and periods by Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). The 45.56-minute star was identified as a helium-feeding (AM CVn) pair by Inight et al. (arXiv:2406.19459), and the 84.06-minute star as a cataclysmic variable from DESI spectra (2026ApJS..282...26H and arXiv:2607.22836)"
  found_by: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3) and Mithil Salunkhe (@mithils3), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "Gaia, TESS, DECam, DESI, VISTA VHS, SkyMapper, Pan-STARRS1, CatWISE2020"
  release: "Gaia DR4; TESS sectors to 111; NSC DR2; DESI DR1"
  usage_rules: "All public data. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). This paper includes data collected by the TESS mission, funded by the NASA Explorer Program, and obtained from MAST at STScI. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI)."

known_check:
  date: "2026-12-25"
  sources:
    - "OpenAlex and Zenodo by Gaia number and white dwarf name: no eclipse or period found"
    - "VSX by position: only the 45.56-minute star is listed, as an interacting white dwarf pair without a period; a known eclipsing star came back correctly as a test"
    - "Gaia DR3 eclipsing-binary table: none. Gaia DR4 eclipsing-binary table: 5036140117120855936 is listed with a different frequency (3.2534 per day). DR4's classifier labels several of the others as eclipsing or variable white dwarfs"
    - "Skydex: no entry named any of them on 25 December. A later entry, sixteen-white-dwarfs-eclipsed-gaia-decam-tess, finds ten of the 13 with the same orbits"
    - "Gaia DR4 vari_classifier_feature (added 27 December): holds the right frequency, without calling it an eclipse, for 5899029592693715200, 3803746491877719936, 5431432684953300992, 5728623118797366400, 6491800015151849984, 6057247701070681984 and 5602308306736175360"
    - "arXiv 2505.10535 and 2406.19459: the 45.56-minute star is listed, without a period or eclipses"
    - "arXiv 2607.22836 (1,029 cataclysmic variables in DESI): the 84.06-minute star is listed, without a period"
    - "Recent Gaia DR4 white dwarf searches (arXiv 2612.20959, Zenodo 24904920 and 25104258): none of the 13 named"
    - "Not checked: the ADS full-text search"
  result: "Two of the 13 were known interacting pairs. No earlier report of the eclipses was found in these sources. Seven of the periods sit unlabelled in a Gaia DR4 table, which we missed at first."

reported_to: "not yet"
---

## Plain-language summary
Thirteen burnt-out stars the size of Earth disappear on a strict clock because something dark passes in front of them. The Gaia satellite happened to be looking while many of them went out, and its 5-second measurements show the light going within a minute, which only happens when the star is tiny.

## Introduction
Eclipsing white dwarfs let sizes and masses be measured directly, and the shortest-period ones show how pairs of stars spiral together. Gaia DR4 released the light from each of its detectors separately, which turns one 40-second pass into a short film.

## Methods
We tested the 5-second light of about 1,300 white dwarf candidates whose normal light curves show a deep dip, looking for the profile of an Earth-sized disc being covered. Each fade then fixed the clock for a period search in TESS images and in all other Gaia visits. Stars seen next to each target were checked at the same second, because small disturbances of the spacecraft make every star in the field fade together. That check removed several false cases.

## Results
| Gaia DR4 | Period | Mid-eclipse (barycentric MJD, UTC) | Hidden body |
|---|---|---|---|
| 4909542996837627648 | 45.5584 min | 59356.29165 | small donor of a helium-feeding pair |
| 6354142194442055680 | 71.1181 min | 59304.20083 | later than about M6 |
| 3803746491877719936 | 84.0608 min | 59172.48735 | donor, infrared like an L2 to L5 dwarf |
| 5899029592693715200 | 91.8951 min | 59450.24697 | about M8.5 to L3, warm on one side |
| 5333761078495208320 | 117.0203 min | 59369.07141 | not known (red star 2 arcseconds away) |
| 5036140117120855936 | 133.3574 min | 59338.41063 | about M7 to M9 |
| 5431432684953300992 | 135.0211 min | 59205.31270 | M5.5 or later, warm on one side |
| 5411575539316917760 | 146.9208 min | 59234.96999 | M6 or later |
| 5728623118797366400 | 163.8282 min | 59025.64426 | about M5 |
| 6057247701070681984 | 196.7615 min | 59200.60315 | red dwarf |
| 6491800015151849984 | 233.6710 min | 59447.43829 | about M5 |
| 5569113672717935104 | 351.2914 min | 59303.19149 | about M6 |
| 5602308306736175360 | 17.3950 h | 59248.09559 | about M5.5 |

Every one of the low Gaia visits (below 70% light) falls inside a predicted eclipse, and none of the 1,281 normal visits falls in the middle of one. The 45.56-minute star is 1.4 magnitudes fainter in three DECam exposures centred within 15 seconds of the predicted mid-eclipse, and back to normal two minutes after one of them.

The 84.06-minute star had the weakest period, from one TESS sector. Three older sectors, not used in the search, show the dip at the predicted times at 8.8 sigma, while 1,500 wrong periods never exceed 2.7. Its DESI spectrum has the double-peaked hydrogen line of a disc seen edge-on. The 17.4-hour period passes the same test at 4.8 sigma.

## Discussion
Types of the hidden bodies come from brightness and colour only, with typical dwarf stars as the yardstick, so they are estimates. In the 84.06-minute pair the disc may add to the infrared light. At 71.12 minutes a pair is tighter than ordinary hydrogen-fed ones get, so that companion may be a brown dwarf or a stripped star; one spectrum would tell. The weakest detection in TESS is the 135.0-minute star (5.9 sigma, supported by the orbit's heating pattern in Gaia).

Two more stars had likely periods: Gaia DR4 1831493390690161536 (5.246 h) and 4978552130464190976 (10.96 h). The follow-up below confirms both, adds four more stars and weighs the 5.85-hour pair.

## Corrections
- 2026-12-27: Two of the TESS image sets we used, for the 133.4-minute and 5.85-hour stars, held empty pixels because the stars had fallen off the working part of the detector. Without them the 133.4-minute star is seen at 20 sigma, not 4.8, and the 5.85-hour star at 61 sigma. The folded TESS table is repaired. The published periods and eclipse times stand within their errors.
- 2026-12-27: We had said that none of the periods was reported before. Seven of the 13 frequencies are in a Gaia DR4 table that we had not checked. Two more stars turned out to have public SDSS spectra.
