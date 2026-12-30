---
id: three-fading-binaries
name: 3 candidate binaries with deep fades and cycles of 92 to 509 minutes
short_description: Two Gaia fades separate eclipse predictions four hours apart for PB 9253. ZTF sees a broader dip in MGAB-V3397.
claim_type: candidate
claim: I measure two candidate eclipse cycles of 420.334 and 508.972 minutes and a broader 92.410 minute variation in the known variable MGAB-V3397.
kind: Two eclipse candidates and a cataclysmic variable
uat:
- Eclipsing binary stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 42.17341607
  dec_deg: -4.51808165
identifiers:
- Gaia DR4 5185340576538789632
- TIC 35862949
- PB 9253
summary_rows:
- label: Gaia DR4 989394236881152640
  value: 420.33406 min
  dim: Four fades of 1.77 to 1.80 mag
- label: Gaia DR4 5185340576538789632
  value: 508.97156 min
  dim: Two Gaia visits favour the longer period in PB 9253
- label: Gaia DR4 1854712701143883904
  value: 92.40997 min
  dim: MGAB-V3397 in 730 green and 1250 red observations
viewer: figure
images:
  survey: auto
  fov_arcsec: 35
  figure_caption: At left, the first two rows show TESS dips with fitted windows in gold. The third shows the ZTF cycle. Orange points at right mark the deepest Gaia visits.
  figure: findings/assets/three-fading-binaries/profiles.webp
credit:
  observed_by: ESA Gaia / DPAC, NASA TESS and ZTF
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, TESS and ZTF
  release: Gaia DR4, MAST TESSCut and ZTF public light curves
  usage_rules: Reduced photometry with credits in README.md
known_check:
  date: '2026-12-30'
  sources:
  - Gaia DR3 and DR4 variability tables, including short timescale and eclipsing binary periods
  - SIMBAD by Gaia ID and within 10 arcsec, VizieR VSX and TIC
  - OGLE eclipsing binaries and van Roestel catalogue matches
  - SkyDex findings, attachments and pull requests by Gaia ID
  result: Gaia classifies two as eclipsing and one as a cataclysmic variable. All three have different short timescale entries. SIMBAD identifies PB 9253 and VSX lists MGAB-V3397. Both appear in a SkyDex redshift list. I report the timing comparison and colour profiles.
reported_to: not yet
reproduce:
  command: python3 findings/code/three-fading-binaries/check.py
  data_inputs: Attached reduced photometry. Python 3, NumPy, Astropy and SciPy. Use Matplotlib and Pillow for the figure.
  files:
  - path: findings/code/three-fading-binaries/1854_s15.csv
    label: Gaia 1854, TESS sector 15
  - path: findings/code/three-fading-binaries/1854_s55.csv
    label: Gaia 1854, TESS sector 55
  - path: findings/code/three-fading-binaries/1854_s56.csv
    label: Gaia 1854, TESS sector 56
  - path: findings/code/three-fading-binaries/1854_s82.csv
    label: Gaia 1854, TESS sector 82
  - path: findings/code/three-fading-binaries/5185_s109.csv
    label: Gaia 5185, TESS sector 109
  - path: findings/code/three-fading-binaries/5185_s31.csv
    label: Gaia 5185, TESS sector 31
  - path: findings/code/three-fading-binaries/5185_s4.csv
    label: Gaia 5185, TESS sector 4
  - path: findings/code/three-fading-binaries/9893_s20.csv
    label: Gaia 9893, TESS sector 20
  - path: findings/code/three-fading-binaries/9893_s47.csv
    label: Gaia 9893, TESS sector 47
  - path: findings/code/three-fading-binaries/9893_s60.csv
    label: Gaia 9893, TESS sector 60
  - path: findings/code/three-fading-binaries/catalog.csv
    label: Gaia IDs, positions, thresholds and catalogue periods
  - path: findings/code/three-fading-binaries/check.py
    label: Repeat each sector search and compare with Gaia
  - path: findings/code/three-fading-binaries/gaia.csv
    label: Gaia DR4 visits
  - path: findings/code/three-fading-binaries/plot.py
    label: Rebuild the eclipse profiles
  - path: findings/code/three-fading-binaries/README.md
    label: Survey credits, selection and timing conventions
  - path: findings/code/three-fading-binaries/ztf.csv
    label: ZTF times, filters and relative magnitudes
---

## Plain-language summary

A difference of five seconds per cycle adds up to nearly four hours over several years. That difference lets two earlier Gaia observations pick between two eclipse predictions for PB 9253. In a second field Gaia caught four remarkably similar drops in brightness. A third star fades more gradually in both green and red light.

## Introduction

Gaia flags all three stars as variable. I wanted to know whether the deepest fades recur at predictable times. That matters for scheduling the few minutes of fast photography needed to see a compact star disappear behind its companion.

## Methods

I screened 267 additional Gaia sources with deep fades on two to six calendar dates. I searched 564 TESS sector light curves covering 266 fields and compared recurring dips with the Gaia visits. For the three systems below I also searched each available ZTF band separately. The periods in the table describe the repeating light pattern.

## Results

| Gaia DR4 source ID | Name | Cycle in minutes | Reference time in BTJD | Gaia short timescale in minutes |
| --- | --- | --- | --- | --- |
| 989394236881152640 | TIC 444988803 | 420.3340645 | 2941.5369589 | 37.27728 |
| 5185340576538789632 | PB 9253 | 508.9715629 | 4328.1449483 | 117.46076 |
| 1854712701143883904 | MGAB-V3397 | 92.4099695 | 2500.0 | 51.66160 |

**Four similar eclipses.** TESS sectors 20, 47 and 60 all favour a seven hour cycle for TIC 444988803. Four of 65 Gaia visits show drops of 1.77 to 1.80 mag. All four came 3.3 to 8.2 minutes early. Two fall outside the fitted ten minute window. The Gaia colour measurements do not independently confirm all four dips.

**One fewer cycle.** [PB 9253](https://simbad.cds.unistra.fr/simbad/sim-id?Ident=PB+9253) has a DA+Me spectral classification. TESS sectors 31 and 109 allow periods of 508.88886 and 508.97156 minutes. The shorter one misses two Gaia fades by 221 and 231 minutes. Counting one fewer cycle between the sectors puts both fades within seven minutes of the predicted centre. I used Gaia to choose this solution. Sector 4 favours another peak. Neither of these first two stars has another Gaia DR4 source within ten arcseconds. Neither has its proposed cycle as the strongest ZTF peak.

**A broader fade.** [VSX lists MGAB-V3397](https://www.aavso.org/vsx/index.php?view=detail.top&oid=2214784) as an AM Her variable. The strongest ZTF peaks give 92.40984 minutes in green and 92.41009 in red. TESS sectors 15, 55 and 82 recover a similar cycle. Sector 56 and the sparse ZTF i data do not. The six deepest Gaia visits span 26 percent of a cycle. Haden Wasserbaech previously listed this source and PB 9253 in the [SkyDex redshift study](https://skydex.org/gaia-false-quasar-redshift-stars).

## Discussion

For PB 9253 a resolved eclipse profile could show how long the white dwarf takes to disappear. For TIC 444988803 a new eclipse time would test the systematic early arrivals. For MGAB-V3397 the broader colour variation could trace the changing view of an accreting region. The first two reference times mark fitted centres. The third is an arbitrary phase origin.
