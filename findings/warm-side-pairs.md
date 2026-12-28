---
id: warm-side-pairs
name: 'Three blue white dwarf candidates that brighten every 70 to 72 minutes, most in red light'
short_description: Three faint blue stars vary every 69.6, 71.0 and 71.9 minutes, each more strongly in red light than in green
claim: 'WDJ1502-2113, WDJ1618+1028 and WDJ1835+2126 (G 19.9 to 20.2) vary smoothly every 69.636, 71.003 and 71.935 minutes. In each star Gaia DR4 and ZTF give the period separately, and Pan-STARRS images from 2009 to 2014 follow it. The change is larger in red light than in green. The cause is open; no companion has been measured. An automatic table of Gaia DR4, made for classification, already holds the three frequencies.'
claim_type: 'measurement: periods and colours of three catalogued white dwarf candidates (no published report found as of 2026-12-22)'
kind: white dwarf candidates with periods of 70 to 72 minutes
uat:
- White dwarf stars
- Close binary stars
- Periodic variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
batch_count: 3
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/warm-side-pairs/figure.webp
  figure_caption: 'ZTF brightness folded on each period, two cycles shown, brighter upwards. Blue: green light. Orange: red light. Points are averages in eighths of a cycle, lines are fitted waves. Zero is the moment of maximum light in Gaia.'
coords:
  ra_deg: 225.586281
  dec_deg: -21.226627
  epoch_mjd: null
identifiers:
- WDJ150220.71-211335.81
- Gaia DR4 6232565375532527360
- WDJ161839.43+102805.40
- Gaia DR4 4453611258927911424
- WDJ183526.55+212643.56
- Gaia DR4 4526027396835811200
summary_rows:
- label: Periods
  value: 69.63585, 71.00311 and 71.93515 min
  dim: each ± 0.00003 or better
- label: Red change divided by green change
  value: about 1.8, 4.5 and 2.1
  dim: ZTF r and g, in the same order; the second is uncertain by about 1.5
- label: Same period in Gaia alone and in ZTF alone
  value: 3 of 3
reproduce:
  command: cd findings/code/warm-side-pairs/ && uv run --with numpy,pandas python check_period.py
  files:
  - path: findings/code/warm-side-pairs/epochs.csv
    label: All measurements used, barycentric times
  - path: findings/code/warm-side-pairs/check_period.py
    label: Finds the period in each survey and measures every band
  - path: findings/code/warm-side-pairs/glow.py
    label: Colour of the varying light, and a test of alternate cycles
credit:
  observed_by: ESA Gaia (DPAC); ZTF; Pan-STARRS1; DESI; SDSS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. Catalogued as white dwarf candidates by Gentile Fusillo et al. (2021).
data:
  survey: Gaia DR4; ZTF; Pan-STARRS1; DESI
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); Pan-STARRS1 DR2 detections; one DESI DR1 spectrum (through SPARCL); three SDSS DR20 spectra
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). Pan-STARRS1: Chambers et al. 2016; via MAST at STScI. DESI DR1. SDSS and SDSS-V (www.sdss.org).'
known_check:
  date: '2026-12-22'
  sources:
  - AAVSO VSX; period and variability tables on VizieR and Zenodo, by position; Gaia DR3 and DR4 variability tables
  - Texts of papers on short-period white dwarf binaries, among them Burdge et al. 2020, Keller et al. 2022, Ren et al. 2023 and Lin et al. 2026
  - ADS full text by name; Skydex; GitHub code search by Gaia number
  result: 'No published report found. Gaia DR4 contains the three frequencies in a table made for automatic classification (`vari_classifier_feature`), from the same Gaia data; none of the stars is in a DR4 table of periodic stars. WDJ1618+1028 is in the DESI DR1 catalogue of hot white dwarfs (Kilic et al. 2026, arXiv:2602.07246), fitted as a single hydrogen-atmosphere star of 0.32 ± 0.07 solar masses (colours) or 0.39 (spectrum). Not checked: SIMBAD, which did not answer.'
reported_to: not yet
---

## Plain-language summary
These three faint blue stars get brighter and dimmer every 70 to 72 minutes, and have kept time for more than ten years. The change is larger in red light than in green. The cause is open. A small, cool object circling a hot white dwarf would do this: the side facing the white dwarf would be warmed and glow, and we would see it come and go once per orbit. In such a tight orbit the object could not be much larger than Jupiter. A magnetic white dwarf slowly drawing gas from a companion could look the same. Better spectra, taken through a whole cycle, would tell.

## Methods
We searched the Gaia DR4 brightness measurements of 359,000 white dwarf candidates for short periods and tested the best in ZTF. For these stars, Gaia and ZTF were each searched alone from 5 to 60 cycles per day. One period and one peak time were then fitted to all bands, with a free size per band. Pan-STARRS was not used to find any period.

## Results
Changes are from faintest to brightest, in magnitudes. A more negative Gaia colour (BP-RP) means a bluer star.

| Star | Gaia DR4 G, colour | Period (min) | Green (ZTF g) | Red (ZTF r) | Near-infrared (Pan-STARRS i) |
| --- | --- | --- | --- | --- | --- |
| WDJ1502-2113 | 19.9, -0.15 | 69.63585 ± 0.00003 | 0.27 ± 0.05 | 0.49 ± 0.05 | 0.58 ± 0.09 |
| WDJ1618+1028 | 19.9, -0.37 | 71.00311 ± 0.00002 | 0.05 ± 0.02 | 0.23 ± 0.02 | 0.37 ± 0.05 |
| WDJ1835+2126 | 20.2, -0.25 | 71.93515 ± 0.00002 | 0.16 ± 0.02 | 0.32 ± 0.02 | 0.46 ± 0.10 |

- **Period:** Gaia alone and ZTF alone agree to about 0.0001 minutes in all three stars.
- **Timing:** Pan-STARRS r and i, measured years earlier, peak within 0.06 of a cycle of the predicted time.
- **Colour:** the larger change in red is not a chance effect. With equal changes in green and red, noise gave a difference this large once in 4,000 trials for WDJ1502-2113 and never for the other two. The other Pan-STARRS bands (g and z) have few points and wide errors, and do not settle it.
- **Shape:** one smooth wave per cycle, no eclipse seen, and no difference between alternate cycles.

## Discussion
Spots usually change all colours about equally, or blue more. Here the varying light is redder than the star. It has the colour of a glowing patch near 5,000 K in WDJ1618+1028 and 5,700 K in WDJ1835+2126 (`glow.py`). The fit is only fair for WDJ1618+1028 (chi-square 14 for 6 degrees of freedom). In WDJ1502-2113 the patch would be at about 8,000 K, poorly known, so the case is weaker there.

A cool companion stretched by gravity would also vary in red light, with an orbit twice as long. We think that is unlikely: the varying part is 30 to 40 per cent of all the near-infrared light, far more than stretching gives.

If the period is the orbit, anything that fits beside a white dwarf must be denser than about 75 g/cm³. That leaves brown dwarfs, the very smallest stars, or another compact star. Two published systems of this kind have similar periods: EPIC 212235321 (68.2 minutes, Casewell et al. 2018) and WD 1202-024 (71.2 minutes, Rappaport et al. 2017).

Limits:
- The companions are inferred from colour alone. A magnetic white dwarf slowly drawing gas from a companion can also vary most in red light.
- The stars are catalogued as white dwarfs from colour, brightness and distance. The distance of WDJ1502-2113 is so uncertain that it could be a larger, more distant kind of hot star. We found no public spectrum of it.
- WDJ1835+2126 has two short, noisy SDSS DR20 spectra (August 2024). They show weak, broad hydrogen absorption lines and no clear emission lines, and are too noisy to measure an orbit.
- WDJ1618+1028 has a short, noisy DESI spectrum with weak hydrogen lines. They may be shifted by about 260 km/s towards us. A brown dwarf would swing the white dwarf by only about 60 km/s, so either the pair as a whole moves fast, or the companion is heavier. We do not rely on one spectrum this noisy. A second short spectrum, from SDSS in May 2023, also shows hydrogen lines, but its velocity is too uncertain to confirm or exclude the shift.
- Spectra through one orbit would settle all three.

## Corrections
- 2026-12-23: The entry said that we could find no public spectrum of WDJ1835+2126. SDSS DR20 has two, and we had not looked there. It also has one of WDJ1618+1028, now added. The periods and colours are unchanged.
- 2026-12-27: Short description, claim, type and kind now state only the measured periods and colours; the warmed companion is one possible cause, in the text only. The claim says that a table of Gaia DR4 already holds the three frequencies. The measurements are unchanged.
