---
id: southern-pulsation-fields
name: 3 candidate pulsator fields with multiple periods from 75 to 213 minutes in TESS
short_description: Two close rhythms recur near a bright pair. Which star produces them?
claim_type: candidate
claim: I locate groups of recurring brightness cycles near three bright southern sources in TESS images initially selected around fainter Gaia stars.
kind: Candidate multiperiodic stellar pulsations
uat:
- Stellar pulsations
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 185.2153
  dec_deg: -52.14179
identifiers:
- TIC 15371183
- CD-51 6600
- Gaia DR3 6077465589573765888
- Gaia DR3 6077465589567457280
summary_rows:
- label: TIC 15371183 field
  value: 74.86, 75.85 and about 88.4 min
  dim: All three recur in both apertures in six sectors
- label: TIC 238567713 field
  value: 120.08 and 213.07 min
  dim: Both recur in both apertures in five sectors
- label: TIC 147520920 field
  value: 126.80 min
  dim: Weaker signals near 134.58 and 141.32 min
viewer: figure
images:
  survey: auto
  fov_arcsec: 50
  figure_caption: Each column is a TESS sector. Dark cells mark a recovered peak in both apertures, tan cells label the one aperture that recovered it, and grey cells show neither.
  figure: findings/assets/southern-pulsation-fields/fields.webp
credit:
  observed_by: NASA TESS and ESA Gaia / DPAC
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: TESS and Gaia
  release: MAST TESSCut, Gaia DR3 and DR4
  usage_rules: Reduced photometry with credits in README.md
known_check:
  date: '2026-12-30'
  sources:
  - VizieR VSX and Gaia DR3 by position, TIC v8.2
  - Gaia DR4 classifier features and short timescale table by Gaia ID
  - Gootkin et al. 2024 Table 1 by TIC ID
  - SkyDex index and repository by Gaia and TIC IDs
  result: I found no matching period combinations in these checks. Gaia lists other frequencies in two fields. I report which signals recur and where the light changes. The individual pulsators remain candidates.
reported_to: not yet
reproduce:
  command: python3 findings/code/southern-pulsation-fields/check.py
  data_inputs: Reduced TESS light curves and pixel fits. Python 3, NumPy, SciPy and Astropy. Matplotlib and Pillow for the plot.
  files:
  - path: findings/code/southern-pulsation-fields/147520920_109.csv
    label: TIC 147520920, sector 109
  - path: findings/code/southern-pulsation-fields/147520920_110.csv
    label: TIC 147520920, sector 110
  - path: findings/code/southern-pulsation-fields/147520920_111.csv
    label: TIC 147520920, sector 111
  - path: findings/code/southern-pulsation-fields/147520920_34.csv
    label: TIC 147520920, sector 34
  - path: findings/code/southern-pulsation-fields/147520920_35.csv
    label: TIC 147520920, sector 35
  - path: findings/code/southern-pulsation-fields/147520920_61.csv
    label: TIC 147520920, sector 61
  - path: findings/code/southern-pulsation-fields/147520920_8.csv
    label: TIC 147520920, sector 8
  - path: findings/code/southern-pulsation-fields/147520920_88.csv
    label: TIC 147520920, sector 88
  - path: findings/code/southern-pulsation-fields/15371183_10.csv
    label: TIC 15371183, sector 10
  - path: findings/code/southern-pulsation-fields/15371183_100.csv
    label: TIC 15371183, sector 100
  - path: findings/code/southern-pulsation-fields/15371183_101.csv
    label: TIC 15371183, sector 101
  - path: findings/code/southern-pulsation-fields/15371183_11.csv
    label: TIC 15371183, sector 11
  - path: findings/code/southern-pulsation-fields/15371183_37.csv
    label: TIC 15371183, sector 37
  - path: findings/code/southern-pulsation-fields/15371183_64.csv
    label: TIC 15371183, sector 64
  - path: findings/code/southern-pulsation-fields/15371183_99.csv
    label: TIC 15371183, sector 99
  - path: findings/code/southern-pulsation-fields/238567713_34.csv
    label: TIC 238567713, sector 34
  - path: findings/code/southern-pulsation-fields/238567713_35.csv
    label: TIC 238567713, sector 35
  - path: findings/code/southern-pulsation-fields/238567713_36.csv
    label: TIC 238567713, sector 36
  - path: findings/code/southern-pulsation-fields/238567713_61.csv
    label: TIC 238567713, sector 61
  - path: findings/code/southern-pulsation-fields/238567713_7.csv
    label: TIC 238567713, sector 7
  - path: findings/code/southern-pulsation-fields/238567713_8.csv
    label: TIC 238567713, sector 8
  - path: findings/code/southern-pulsation-fields/238567713_88.csv
    label: TIC 238567713, sector 88
  - path: findings/code/southern-pulsation-fields/238567713_9.csv
    label: TIC 238567713, sector 9
  - path: findings/code/southern-pulsation-fields/check.py
    label: Repeat the period searches and locate the variable light
  - path: findings/code/southern-pulsation-fields/fields.csv
    label: Sector coverage, aperture and cutout positions
  - path: findings/code/southern-pulsation-fields/maps.csv
    label: Simultaneous sinusoidal fits for each pixel
  - path: findings/code/southern-pulsation-fields/plot.py
    label: Draw the recovery chart
  - path: findings/code/southern-pulsation-fields/README.md
    label: Methods and source credits
---

## Plain-language summary

I followed three faint stars into crowded TESS images. When I mapped where the brightness changed, the strongest signals pointed toward brighter neighbours. One field has two rhythms just a minute apart. Both return in six observing sectors.

## Introduction

Several hours-long cycles appeared in a search for short dips around faint Gaia sources. Multiple periods can arise from pulsations in one star or from several stars sharing a TESS pixel. I tested which periods survive a change of aperture and whether their light comes from the same part of each field.

## Methods

I extracted two light curves per sector around the brighter positions and searched each one independently. After fitting the strongest sinusoid I subtracted it and searched again, retaining five peaks. The chart counts peaks within 0.3 percent of each trial period. For selected periods I fitted the signal in each of 25 pixels to locate the changing light.

## Results

**TIC 15371183, near CD−51 6600.** Both apertures recover 74.86, 75.85 and approximately 88.4 minutes in sectors 10, 11, 37, 99, 100 and 101. Neither recovers them in sector 64. A fourth signal near 91.68 minutes appears in four sectors. The two shortest periods centre near Gaia DR3 6077465589573765888 and 6077465589567457280. These two bright stars are only about 0.6 arcsec apart. TESS cannot tell whether one or both vary.

**TIC 238567713, TYC 8144-59-1.** The 120.08 and 213.07 minute signals return together in both apertures in five sectors. Their median fitted positions lie within one arcsecond of Gaia DR3 5514139362644051712. The original faint target is only 2.27 arcsec away, so that association is tentative.

**TIC 147520920.** The large aperture recovers 126.80 minutes in all eight sectors. The small one recovers it in seven. The median signal position lies about 1.5 arcsec from Gaia DR3 5644251754754043264, toward the north and away from the original target 6.8 arcsec to the south. Weaker signals near 134.58 and 141.32 minutes each pass in both apertures in only one sector.

## Discussion

These bright stars are candidates for rapid pulsation. The close frequencies in the first field make it especially useful for testing whether several oscillations share one star. Resolved time series could identify the pulsators. The periods alone do not establish the stellar types or explain the original Gaia fades.
