---
id: cdds32-b-75-minute-dips
name: Gaia and ZTF recover the 75-minute half-orbit signal of CDDS32-B
short_description: Two similar eclipses per 2.5-hour orbit explain the 75-minute dips in this known double hot subdwarf.
claim: Independent Gaia G and ZTF g and r searches recover dips every 75.014 minutes in CDDS32-B, half the known orbital period. I report a recovery of the signal.
claim_type: recovery
kind: known eclipsing double hot subdwarf
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
coords:
  ra_deg: 209.30479711356
  dec_deg: -6.98715718324
identifiers:
- Gaia DR4 3619552318263484416
- Gaia DR3 3619552318263484416
- SDSS J135713.14-065913.7
- CDDS32-B
- EPIC 212749730
summary_rows:
- label: Gaia G
  value: 75.01446 min
  dim: 74 measurements
- label: ZTF g
  value: 75.01421 min
  dim: 206 measurements
- label: ZTF r
  value: 75.01432 min
  dim: 332 measurements
viewer: figure
images:
  figure: findings/assets/cdds32-b-75-minute-dips/folds.webp
  figure_caption: The same observations folded at 75.014 and 150.029 minutes. Lines join bin medians. Each band has its own phase origin.
  fov_arcsec: 90
reproduce:
  command: python3 findings/code/cdds32-b-75-minute-dips/verify.py
  files:
  - path: findings/code/cdds32-b-75-minute-dips/gaia.csv
    label: Gaia G photometry and elapsed days
  - path: findings/code/cdds32-b-75-minute-dips/ztf.csv
    label: ZTF g and r photometry and heliocentric dates
  - path: findings/code/cdds32-b-75-minute-dips/verify.py
    label: Independent Gaia and ZTF searches
  - path: findings/code/cdds32-b-75-minute-dips/plot.py
    label: Folded light curves and alternate dip depths
  - path: findings/code/cdds32-b-75-minute-dips/README.md
    label: Data selection and reproduction instructions
data:
  survey: Gaia
  release: Gaia DR4 and ZTF public light curves
  usage_rules: Derived photometry credited to ESA Gaia and DPAC and to ZTF via NASA IPAC IRSA.
known_check:
  sources:
  - Baxter et al. 2014
  - AAVSO VSX via VizieR
  - Chen et al. 2020 ZTF catalogue
  - SkyDex
  - Braker 2019, University of Leicester PhD thesis, chapter 9
  - Finch et al. 2019, ASP Conference Series 519, section 3
  - Reindl et al. 2026, introduction
  result: SDSS J135713.14-065913.7 is a known eclipsing pair of hot subdwarfs. The earlier K2 work already identified the half-period signal.
reported_to: not yet
---
## Plain-language summary

The two hot stars in CDDS32-B eclipse each other once each during a roughly 150-minute orbit. The eclipses have similar depths, so the light curve repeats about every 75 minutes. Gaia and both ZTF filters recover this pattern.

## Introduction

[Baxter et al. (2014)](https://academic.oup.com/mnras/article/440/4/3184/1105658) identified SDSS J135713.14−065913.7 as an O-type hot subdwarf, CDDS32-B. They concluded that the nearby white dwarf CDDS32-A likely lies much closer to us. [Braker (2019), chapter 9](https://hdl.handle.net/2381/44849), identified the 75.01-minute periodogram peak on p. 210 and reported a 0.104206 ± 0.000015 day orbit on p. 212. [Finch et al. (2019), section 3](https://aspbooks.org/publications/519/231.pdf) detected both stars spectroscopically and described the 2.5-hour orbit. [Reindl et al. (2026)](https://arxiv.org/abs/2603.22247) also identify this system as a known double hot subdwarf.

## Methods

I searched 74 Gaia G measurements for recurring dips using box least squares. I then searched the green and red light curves from the [Zwicky Transient Facility](https://irsa.ipac.caltech.edu/Missions/ztf.html) separately with Lomb–Scargle periodograms. Each ground-based search covered periods from five minutes to 25 days without using the Gaia period to select a peak.

## Results

The Gaia search gave 75.01446 minutes. The strongest peaks in 206 green and 332 red measurements gave 75.01421 and 75.01432 minutes respectively. Combining the two colours after subtracting their separate medians gave 75.01427 minutes.

At that period, the median dimming near minimum was 0.33 mag in Gaia and 0.31 mag in each ZTF band. Folding at twice the period gives two dips. The two Gaia minima differ by only 0.004 mag, with four points in one window and five in the other. I aligned each band separately to compare shapes, so the figure does not test absolute timing.

## Discussion

Doubling the combined ZTF spacing gives 150.02854 minutes, consistent with the known orbit. This comparison uses the recurrence times measured separately in each survey. The plotted phase alignment cannot establish absolute eclipse times across surveys.

Xinghang Yu, Tianjin University. Data from ESA Gaia and DPAC and from ZTF via NASA IPAC IRSA. I used AI assistance for code and editing.

## Corrections

2026-12-28 — I missed the prior work under the SDSS and K2 identifiers. I withdraw the suggestion that the binary status or the 75-minute signal was unknown. Braker (2019) and Finch et al. (2019) take precedence. This entry reports an independent Gaia and ZTF recovery. The data and measured periods are unchanged.
