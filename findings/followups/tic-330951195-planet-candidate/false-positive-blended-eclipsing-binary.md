---
parent: tic-330951195-planet-candidate
id: false-positive-blended-eclipsing-binary
title: "TIC 330951195 is a false positive: blended eclipsing binary on neighbor TIC 330951170"
kind: correction
author: "Sean League (@nadventr2)"
date: "2026-12-28"
summary: "December 28, 2026 vetting confirms TIC 330951195 is a false positive: its 18.34-day dips come from the blended nearby eclipsing binary TIC 330951170. The planet-candidate status is retracted."
images:
  figure: findings/followups/tic-330951195-planet-candidate/assets/false-positive-blended-eclipsing-binary/localization.webp
  figure_caption: "TESS difference images of the 18.34-day dips locate the fading source on TIC 330951170, northwest of TIC 330951195."
evidence:
  - label: "Disposition"
    value: "False positive (blended nearby eclipsing binary, NEB)"
    dim: "Planet-candidate status retracted"
  - label: "Actual source"
    value: "TIC 330951170"
    dim: "Gaia DR3/DR4 2198464295635901568; 19.34 arcsec NW"
  - label: "Difference-image centroid"
    value: "0.95 arcsec from TIC 330951170"
    dim: "19.38 ± 0.67 arcsec from TIC 330951195"
  - label: "ZTF i"
    value: "0.280 mag eclipse"
    dim: "Resolved on TIC 330951170"
  - label: "Gaia DR4 G"
    value: "0.121 mag faint"
    dim: "Ingress point 1.78 h before mid-eclipse"
---

## Retraction
December 28, 2026 difference-image centroid vetting, Gaia DR4 epoch photometry, and ZTF *i*-band photometry confirm that TIC 330951195 is a **false positive (blended nearby eclipsing binary, NEB)**. I retract its planet-candidate status.

## Evidence
- The 18.34-day dips originate on the background neighbor **[TIC 330951170](https://skydex.org/tic-330951170-eclipsing-binary)** (Gaia DR3/DR4 2198464295635901568), 19.34 arcsec northwest of TIC 330951195.
- The mean TESS difference-image position from 10 clean events is 0.95 arcsec from TIC 330951170 and 19.38 ± 0.67 arcsec from TIC 330951195 (29σ). The dips are shallowest in the pixel closest to TIC 330951195 and deeper in apertures extending toward the northwest neighbor.
- ZTF *i* catches a resolved 0.280 mag eclipse on TIC 330951170, 0.38 h before a predicted mid-eclipse. TIC 330951195 itself has no ZTF light curve because it is saturated.
- Gaia DR4 catches an ingress point on TIC 330951170 that is 0.121 mag faint in *G*, 1.78 h before mid-eclipse; BP and RP are also faint at that epoch.
- The separate Gaia DR3 912.559-day spectroscopic binary orbit of TIC 330951195 is unrelated to these dips.

## Remaining uncertainty
The eclipses recur every 18.340652 ± 0.000025 d. The orbital period of TIC 330951170 could instead be 36.681304 d if alternating eclipses are primary and secondary; this does not change the false-positive conclusion.

## Links
- [TIC 330951170 on Skydex](https://skydex.org/tic-330951170-eclipsing-binary)
- [TIC 330951170 star page](https://tesseclipses.com/tic-330951170/)
- [Updated TIC 330951195 star page](https://tesseclipses.com/tic-330951195/)
