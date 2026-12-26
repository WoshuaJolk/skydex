---
id: two-gaia-dr4-sb2-eclipse-confirmations
name: "TESS eclipses of two Gaia DR4 binaries, set aside earlier on DR3 periods"
short_description: "Two stars set aside on their Gaia DR3 periods eclipse at their Gaia DR4 double-lined periods"
claim: "Confirmation of two eclipsing-binary candidates: TESS shows TIC 298165601 and TIC 358108126 dimming twice per orbit at the period of their Gaia DR4 double-lined orbits; an earlier Skydex list set both aside because its period rule used the Gaia DR3 period."
claim_type: confirmation
kind: eclipsing-binary
batch_count: 2
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/two-gaia-dr4-sb2-eclipse-confirmations/eclipses.webp
  figure_caption: "Both eclipses of each star in TESS QLP light curves, folded on the TESS period; one row per star."
  crosshair: false
coords:
  ra_deg: 219.400218
  dec_deg: 55.206727
identifiers:
  - "Gaia DR3 1607142166203524224"
  - "TIC 298165601"
  - "TYC 3863-434-1"
  - "Gaia DR3 4639313691912821120"
  - "TIC 358108126"
  - "CD-76 133"
summary_rows:
  - label: TIC 298165601
    value: "P 8.14432 d, depths 2.2 and 1.9%"
    dim: "DR4 period within 1.4 sigma; DR3 had 2.86 d"
  - label: TIC 358108126
    value: "P 12.33045 d, depths 16 and 2.2%"
    dim: "DR4 period within 0.9 sigma; DR3 had 3.62 d"
  - label: Minimum masses
    value: "0.86+0.78 and 1.21+1.20 solar masses"
    dim: "M sin^3 i from DR4; formal errors 0.02-0.06"
reproduce:
  command: "cd findings/code/two-gaia-dr4-sb2-eclipse-confirmations && python3 check.py cache && python3 pixels.py cache && python3 neighbours.py"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP) and DR3 G magnitudes, saved in stars.json"
    - "TESS QLP light curves and TESScut image cutouts (MAST); Gaia DR3 gaia_source"
  files:
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/check.py
      label: Fits both eclipses and compares period, spacing, times and masses with DR4
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/stars.json
      label: DR4 orbits, TESS sectors and TIC contamination ratios
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/coords.json
      label: Positions of both stars
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/results.json
      label: Output of check.py, with per-sector depths and timing
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/pixels.py
      label: Difference images per eclipse
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/pixels.json
      label: Output of pixels.py
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/neighbours.py
      label: Gaia DR3 stars within 45 arcsec
    - path: findings/code/two-gaia-dr4-sb2-eclipse-confirmations/neighbours.json
      label: Output of neighbours.py
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits); MIT QLP (light curves)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "Gaia DR4; TESS QLP"
  release: "Gaia DR4; TESS QLP HLSP"
  usage_rules: "Public archives; acknowledge ESA Gaia/DPAC, TESS and QLP"
known_check:
  date: "2026-12-26"
  sources:
    - "SIMBAD (object types and reference lists)"
    - "VSX, Gaia DR3 variable classes (I/358/vclassre), ASAS-SN (II/366), ATLAS (J/AJ/156/241), ZTF (J/ApJS/249/18), SuperWASP false positives (J/MNRAS/488/4905)"
    - "TESS variable and eclipsing-binary catalogues: J/ApJS/268/4, J/ApJS/258/16, J/ApJS/276/57, J/A+A/652/A120, J/A+A/691/A242, J/ApJS/279/50"
    - "Gaia DR4 vari_summary"
    - "Skydex findings/ on main and all pull requests"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches; the same literature services and Skydex on TYC 3863-434-1 and CD-76 133"
  result: "No source above calls either star eclipsing, apart from this author's earlier Skydex data file findings/code/nss-tess-eclipses/before_final_cut.csv, which lists both with these TESS periods, and records their DR4 SB2 periods, but did not carry them into its final catalogue. SIMBAD lists TYC 3863-434-1 and CD-76 133 as spectroscopic binaries (3 and 7 references: radial-velocity releases, stellar-diameter catalogues, cluster and calibration samples, a Gaia DR3 multiplicity paper) with no variable type. The DR4 and DR3 orbits are prior work and this entry claims neither. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Two previously set-aside stars have Gaia DR4 orbits matching their TESS eclipses.

## Introduction

The file `findings/code/nss-tess-eclipses/before_final_cut.csv`, from this author's earlier entry, gives TESS periods of 8.144296 and 12.330436 d for these stars. Its rows also record the DR4 double-lined periods, 8.14403 and 12.32999 d, but its period rule compared TESS with the DR3 orbits (2.86 and 3.62 d), so both were marked "differs from Gaia period". This entry compares them with DR4. G magnitudes: 10.79 and 10.39.

## Methods

`check.py` fits trapezoids to QLP SAP_FLUX in both eclipses. The periods here are refit from the DR4 period, bounded to 0.01 d; the earlier search found them independently of DR4. `pixels.py` builds difference images for two sectors per star.

## Results

Time is BTJD; phase locates the other eclipse.

| TIC | P (d) | time | phase TESS / DR4 | depths (%) | duration (h) | eclipses |
|---|---|---|---|---|---|---|
| 298165601 | 8.14432 +/- 0.00003 | 3382.251 | 0.6018 / 0.598 +/- 0.006 | 2.2, 1.9 | 2.4, 2.5 | 17+15 |
| 358108126 | 12.33045 +/- 0.00001 | 3196.102 | 0.7311 / 0.742 +/- 0.006 | 16, 2.2 | 4.4, 4.2 | 31+36 |

- Period errors: range of sector times over cycles spanned.
- TESS minus DR4: periods 1.4 and 0.9 sigma, conjunction times at most 1.2 and 1.4 sigma, second-eclipse phase 0.6 and 1.8 sigma.
- M sin^3 i (solar masses): 0.86+0.78 and 1.21+1.20; a sin i 20 and 30 solar radii.
- Sectors: 15, 22, 23, 49, 50, 76, 77 (last two: version 2); 1 to 98, 19 sectors.
- Difference images put the eclipses within 0.65 and 0.24 pixel of the target (the worst is the weak second eclipse in sector 50). Gaia DR3 has no other star brighter than G=16 within 45 arcsec of either.

## Discussion

**TIC 298165601.** First-eclipse times differ between sectors by up to 5 minutes, well beyond formal errors, and the eclipse spacing is 1.5 to 3 minutes longer than the fit in sectors 15, 22 and 23, and within 0.5 minute in 49 to 77. A third body or systematics could cause this; apsidal motion is too slow to.

**TIC 358108126.** The eccentricity is 0.44. The spacing falls from about 1 minute above the fit in early sectors to about 0.5 minute below it in late ones, as apsidal motion would do; this is not modelled. The SAP depth drops to 13.6 to 14.6% in sectors 94 to 98, while the large aperture stays at 16 to 17%, so the aperture is the likely cause and the joint depths are slightly low. The small aperture fails.

DR4 goodness of fit is 14 and 20, so its formal errors are probably too small. Gaia DR3 RUWE is 1.9 and 1.4, which leaves room for a third body.

Limits: sub-pixel blends are not excluded; no light-curve model; DR4 parameter correlations are ignored; TESS errors are formal lower limits.
