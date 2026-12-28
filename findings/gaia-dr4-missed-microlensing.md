---
id: gaia-dr4-missed-microlensing
name: 'Three gravitational lenses weighed with Gaia DR4, and 61 more brightenings missing from its lensing table'
short_description: Three lenses weighed at 0.73, 0.62 and 0.26 Suns, and 61 more one-time brightenings missing from Gaia's own table
batch_count: 64
claim: 'In Gaia DR4 light curves, 64 stars show one event of at least 0.3 mag that fits a single gravitational lens, with the same height in blue and red as far as the errors allow, and a flat level outside it. They are not in the Gaia DR4 table of 1,359 events, nor in the other event lists we checked; Roberts, Ajmera and Flanagan published lists of such missed events before us. For three of them the Gaia positions also shift as light bending predicts, which gives the mass of the lens: 0.73 (95 per cent range 0.60 to 0.88), 0.62 (0.48 to 0.82) and 0.26 (0.21 to 0.33) solar masses. The other 61 are candidates: the light curve is the only evidence, and a few may be variable stars.'
claim_type: 'measurement: one-time brightenings that fit a gravitational lens, three of them with a measured mass (no prior report found as of 2026-12-22)'
kind: one-time brightenings that fit gravitational lensing
uat:
- Gravitational microlensing
- Astrometric microlensing effect
moving: false
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-missed-microlensing/figure.webp
  figure_caption: 'Six of the events, magnitudes above the normal level. Dots: Gaia G. Triangles: ASAS-SN, scaled to the Gaia height. Squares: ZTF r. Line: one lens, seen from the moving Earth, fitted to Gaia, and to ZTF where there is enough of it, but not to ASAS-SN. The first, second and fourth panels are the three weighed lenses.'
coords:
  ra_deg: 299.654683
  dec_deg: 20.551126
  epoch_mjd: null
identifiers:
- Gaia DR4 1823388856154896768
- Gaia DR4 2919029137812270848
reproduce:
  command: 'cd findings/code/gaia-dr4-missed-microlensing/ && uv run --with numpy,pandas,scipy,astropy python check_events.py .'
  files:
  - path: findings/code/gaia-dr4-missed-microlensing/events.csv
    label: The 64 events with positions, dates, fits and checks
  - path: findings/code/gaia-dr4-missed-microlensing/check_events.py
    label: Applies the rules to every event and weighs the three lenses
  - path: findings/code/gaia-dr4-missed-microlensing/lightcurves_g.csv
    label: Gaia DR4 G measurements of the 64 stars
  - path: findings/code/gaia-dr4-missed-microlensing/lightcurves_bp.csv
    label: Gaia DR4 BP measurements
  - path: findings/code/gaia-dr4-missed-microlensing/lightcurves_rp.csv
    label: Gaia DR4 RP measurements
  - path: findings/code/gaia-dr4-missed-microlensing/positions.csv
    label: Gaia DR4 positions along the scan for the three weighed lenses
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
summary_rows:
- label: Events
  value: '64, with a table of positions, dates and fits'
  dim: 42 last longer than 100 days (Einstein time)
- label: False alarms
  value: 0 of 383 control stars, 0 of 799 shuffled light curves
  dim: for the first rules; the list was then narrowed after looking at the light curves
- label: Lens masses
  value: 0.73, 0.62 and 0.26 solar masses
  dim: from Gaia brightness and positions together
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ASAS-SN
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The candidate stars come from the Gaia DR4 variability classifier; the Gaia table of 1,359 events is Wyrzykowski et al. (2026, arXiv:2612.04044). Lists of events missing from that table were published first by Roberts, Ajmera and Flanagan (Zenodo, December 2026).'
data:
  survey: Gaia DR4; ZTF; ASAS-SN
  release: Gaia DR4 epoch photometry, epoch astrometry and classifier table; ZTF public light curves; ASAS-SN Sky Patrol V3, release 85548276addd484b
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves read through the SNAD mirror (Malanchev et al. 2023). ASAS-SN: Sky Patrol V3 (Shappee et al., in prep.), Kochanek et al. 2017, Shappee et al. 2014.'
known_check:
  date: '2026-12-22'
  sources:
  - By position - Gaia DR4 and DR3 microlensing tables, Gaia science alerts, OGLE early-warning lists (2013 to 2019), OGLE-IV bulge and disc papers (Mroz et al. 2019, 2020), KMTNet (2016 to 2020), MOA, ZTF events (Rodriguez et al. 2022, Medford et al. 2023, Zhai et al. 2025), AAVSO VSX (copy of 2026-11-16), Skydex (every file and table)
  - By Gaia number - Skydex, ADS full text, arXiv 2612.04044 and 2612.06217, and the December 2026 Zenodo records that mention Gaia DR4 (2,280 records, their descriptions and small tables)
  result: 'Fifteen more events that pass all our rules had been published in December 2026 by Roberts (13, Zenodo 25137735; one is also in West-Roberts'' Skydex entry gaia-dr4-ztf-disk-microlensing-dark-lens), Ajmera (1, 25235054) and Flanagan (1, 25511465), and are left out. One that passes only our first rules was published by J. J. Kim (25308485). For the 64 no earlier report as microlensing was found. Two are in VSX as semiregular variables; one of these, 1823388856154896768, also has ZTF alerts (ZTF18aawbnbj), which the ALeRCE broker classes automatically as a variable star. Not checked: SIMBAD (unreachable on 2026-12-22), the Transient Name Server, OGLE lists after 2019, KMTNet 2015.'
reported_to: not yet
---

## Plain-language summary
When a dim object passes almost exactly in front of a distant star, its gravity makes the star look brighter for weeks or months. Gaia published a table of 1,359 such events. We read the light curves of 4,718 more stars that Gaia's software thought might be lensed, and kept 64 that look like single, clean events and that we found in no list; others had published lists of such missed events before us. For three of them Gaia also saw the star's position shift, which weighs the object that passed in front.

## Methods
Two groups were read: 1,618 stars that Gaia's classifier calls microlensing but its table omits, and the 3,100 best-ranked of 65,211 stars without a class. One lens in front of one star was fitted, with and without the effect of the Earth's motion. The rules were written down first; 220 stars pass them, and 16 of these turned out to be listed already.

A stricter group was then defined after looking at the light curves: at least 0.3 mag, the same height in G, BP and RP within the errors, a good fit, no second event. That left 72 unlisted stars. A last check with separate code took out eight. Four had not come back to their quiet level when the data end. One brightened more in BP and RP than a lens allows. One is lopsided, one has two humps, and one has its fitted peak in a gap.

## Results
| Gaia DR4 | RA, Dec (deg) | Quiet G | Peak | Lens mass (Sun = 1, 95 per cent) |
| --- | --- | --- | --- | --- |
| [5347192265877799168](https://skydex.org/gaia-dr4-5347192265877799168) | 166.58475, -54.73752 | 16.94 | July 2018 | 0.73 (0.60 to 0.88) |
| 1823388856154896768 | 299.65468, +20.55113 | 15.80 | March 2018 | 0.62 (0.48 to 0.82) |
| 2919029137812270848 | 102.66841, -27.51596 | 16.17 | September 2016 | 0.26 (0.21 to 0.33) |

The first has its own entry, linked in the table.

- For these three the light curve predicts the direction of the position shift to within 5 degrees of the measured one. Two separately written programs find masses of 0.74, 0.69 and 0.25, and (attached) 0.76, 0.61 and 0.25.
- AAVSO VSX lists the second and third as semiregular variables. That does not fit: each brightened once, by the same factor in blue and red to within 3 per cent, and has not done so again in ZTF or ASAS-SN up to 2025 or 2026. Red variables repeat, and change more in blue light.
- False alarms: none of 383 control stars and none of 799 light curves with shuffled visits pass the first rules. Of 199 stars that Gaia puts in another class but with a high lens probability, 4 pass.
- The first rules find 36 per cent of the events longer than 100 days in Gaia's own table, so more are missing.
- ZTF overlaps ten of the events in time. It sees nine of them at 4.9 sigma or more, and the tenth, 2021031878018549632, only weakly.

## Discussion
The 61 events without a measured mass are candidates. 46 of them are fainter than G 19, where the Gaia team did not inspect candidates by eye. For these the colour test is weak, and a few may be variable stars. Three events (2028166918229062400, 4161158517615992448 and 4086296932731300992) were already under way when Gaia began. In 4514378590853941504 the Earth's motion splits the event into several humps; ZTF sees the last one as predicted. For faint stars the Einstein times are rough, and those longer than about 800 days are poorly fixed. Only a single lens was tried.

## Corrections
- 2026-12-27: Title and short description now lead with the three measured masses. The claim no longer calls all 64 events candidates, only the 61 without a measured mass, and names the earlier lists of missed events. The measurements are unchanged.
