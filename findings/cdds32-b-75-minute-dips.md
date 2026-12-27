---
id: cdds32-b-75-minute-dips
name: A 75-minute eclipse-like signal in the hot subdwarf CDDS32-B
short_description: I found a hot subdwarf that dims every 75 minutes in Gaia and ZTF. Could a companion be blocking its light?
claim: I found recurring dips in CDDS32-B at 75.01446 minutes in Gaia G. Independent searches of ZTF g and r recover 75.01421 and 75.01432 minutes.
claim_type: periodic variability in a known star
kind: eclipsing binary candidate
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
  result: Baxter et al. identified the sdO star. I found no matching 75-minute report in the sources checked. The SIMBAD query failed, so priority remains open.
reported_to: not yet
---
## Plain-language summary

I found that the hot subdwarf CDDS32-B fades by about a quarter of its light every 75 minutes. The dip appears in Gaia observations from space and in two colours measured from the ground. Could a companion be passing in front of this hot star?

## Introduction

[Baxter et al. (2014)](https://academic.oup.com/mnras/article/440/4/3184/1105658) identified SDSS J135713.14−065913.7 as an O-type hot subdwarf, CDDS32-B. They concluded that the nearby white dwarf CDDS32-A likely lies much closer to us. The question here is whether B itself has a close companion.

## Methods

I searched 74 Gaia G measurements for recurring dips using box least squares. I then searched the green and red light curves from the [Zwicky Transient Facility](https://irsa.ipac.caltech.edu/Missions/ztf.html) separately with Lomb–Scargle periodograms. Each ground-based search covered periods from five minutes to 25 days without using the Gaia period to select a peak.

## Results

The Gaia search gave 75.01446 minutes. The strongest peaks in 206 green and 332 red measurements gave 75.01421 and 75.01432 minutes respectively. Combining the two colours after subtracting their separate medians gave 75.01427 minutes.

At that period, the median dimming near minimum was 0.33 mag in Gaia and 0.31 mag in each ZTF band. Folding at twice the period gives two dips. The two Gaia minima differ by only 0.004 mag, with four points in one window and five in the other. I aligned each band separately to compare shapes, so the figure does not test absolute timing.

## Discussion

The repeated dip makes CDDS32-B an eclipsing binary candidate. A 75-minute brightness cycle could also arise from two similar eclipses per longer orbit. Rapid continuous photometry could resolve ingress and egress, while radial velocities could establish the orbital period.

Xinghang Yu, Tianjin University. Data from ESA Gaia and DPAC and from ZTF via NASA IPAC IRSA. I used AI assistance for code and editing.
