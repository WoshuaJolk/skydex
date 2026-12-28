---
id: tic-330951170-eclipsing-binary
name: TIC 330951170
short_description: "Faint background star in Cepheus that eclipses every 18.34 days"
claim: "TIC 330951170 (Gaia DR3/DR4 2198464295635901568) is a newly reported eclipsing-binary candidate in Cepheus, provisionally type EA, with P = 18.340652 ± 0.000025 d and a resolved ZTF i-band eclipse of 0.280 mag. A double period of 36.681304 d is not excluded."
claim_type: new discovery
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Light curves
moving: false
discoverer: "Sean League (@nadventr2)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  cutout_label: "Public survey cutout centered on TIC 330951170"
  fov_arcsec: 120
  survey: auto
  blink_surveys:
    - dss2
    - ps1
  figure: findings/assets/tic-330951170-eclipsing-binary/phase.webp
  figure_caption: "TIC 330951170 folded on 18.340652 d: blended TESS light curve (top), resolved ZTF i (middle), and Gaia DR4 G (bottom)."
coords:
  ra_deg: 334.287803
  dec_deg: 56.859845
  epoch_mjd: null
identifiers:
  - "TIC 330951170"
  - "Gaia DR3 2198464295635901568"
  - "Gaia DR4 2198464295635901568"
  - "2MASS J22170908+5651355"
  - "UCAC4 735-083282"
summary_rows:
  - label: "type"
    value: "EA (provisional)"
    dim: "Narrow V-shaped eclipses"
  - label: "period"
    value: "18.340652 ± 0.000025 d"
    dim: "Double-period alias 36.681304 d not excluded"
  - label: "T0_bjd_tdb"
    value: "2458766.5329"
    dim: "±0.0020 d"
  - label: "duration"
    value: "T14 = 5.10 h"
    dim: "V-shaped; T23/T14 = 0.26"
  - label: "ZTF i eclipse"
    value: "0.280 mag"
    dim: "One clean point 0.38 h before mid-eclipse"
  - label: "Gaia DR4 G eclipse"
    value: "0.121 mag"
    dim: "One ingress point 1.78 h before mid-eclipse"
  - label: "Gaia DR4 magnitudes"
    value: "G = 15.21"
    dim: "BP = 15.72; RP = 14.52"
  - label: "optical magnitudes"
    value: "V = 15.68"
    dim: "TESS T = 14.60; ZTF i median = 14.84"
  - label: "2MASS"
    value: "J = 13.64"
    dim: "H = 13.42; K = 13.23"
  - label: "parallax"
    value: "0.350 ± 0.015 mas"
    dim: "Gaia DR4; 1000/parallax gives about 2,853 pc (about 9,310 ly)"
  - label: "Teff"
    value: "8105 K"
    dim: "Gaia DR4"
  - label: "RUWE"
    value: "1.02"
    dim: "Gaia DR4"
  - label: "next_eclipse_utc"
    value: "2027-01-02 02:03"
    dim: "2027-01-01 18:03 PST"
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public TESS full-frame images from MAST TESScut (21x21 pixels, sectors 16, 17, 56, 57, 76, 77, 83, 84), centered on TIC 330951195; IRSA ZTF light curves, object 1836306400039284; Gaia DR3 and DR4 source 2198464295635901568, including DR4 epoch photometry from Gaia DataLink"
credit:
  observed_by: "NASA TESS mission (MAST); ESA Gaia mission; Zwicky Transient Facility (IRSA)"
  measured_by: "Sean League"
  found_by: "Sean League"
data:
  survey: "TESS; ZTF; Gaia"
  release: "TESS full-frame images; ZTF; Gaia DR3 and DR4; TIC v8.2; 2MASS"
  usage_rules: "Public NASA MAST, ESA Gaia, and IRSA archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex findings and open pull requests: no entry for TIC 330951170 or Gaia 2198464295635901568; the separate neighbor TIC 330951195, 19.34 arcsec away, is the earlier planet-candidate entry whose dips come from this star"
    - "AAVSO VSX live API and VizieR B/vsx: no match"
    - "Gaia DR3 and DR4 eclipsing-binary and variability tables: no entry; DR4 phot_variable_flag = NON_VARIABLE"
    - "TESS EB catalogs: Prša et al. (2022), live tessEBs, Kostov et al. (2025), IJspeert et al. (2021, 2024): no match"
    - "ZTF catalogs: Chen et al. (2020), Vaessen et al. (2024), Bauer-Fasching et al. (2024), Guidry et al. (2021): no match"
    - "ASAS-SN, ATLAS, GCVS/NSV: no match"
    - "ExoFOP-TESS: 0 TOIs, 0 CTOIs"
    - "SIMBAD: not queried live because CDS was down"
  result: "Not listed as a variable star or eclipsing binary in the catalogs checked on 2026-12-28. SIMBAD remains to be checked."
reported_to: "not yet"
---

## Plain-language summary
TIC 330951170 is a faint star in Cepheus that dims every 18.34 days, most likely because two stars are eclipsing each other. Its eclipses were first mistaken for a possible planet around a brighter neighboring star, because TESS blends the light of the two stars.

## Introduction
The 18.34-day dips were reported as a possible planet around [TIC 330951195](https://skydex.org/tic-330951195-planet-candidate), 19.34 arcsec southeast of TIC 330951170 (position angle from TIC 330951195: 315.7°). The two stars have different parallaxes, so TIC 330951170 is a background blend rather than a bound companion.

## Methods
TESS difference images from 10 clean events locate the fading source 0.95 arcsec from TIC 330951170 and 19.38 ± 0.67 arcsec from TIC 330951195; two corrupted difference images were excluded. We folded 29 ZTF i-band epochs and 95 Gaia DR4 G epochs on the TESS ephemeris from 11 full eclipses, and checked neighboring stars and variable-star catalogs.

## Results
Both ZTF and Gaia independently caught an eclipse on TIC 330951170 at the predicted time. The distance below is the inverse of the Gaia DR4 parallax.

| Quantity | Value |
| --- | --- |
| Position (Gaia DR3) | RA 334.287803°, Dec +56.859845° (Cepheus) |
| Gaia DR4 | G = 15.21, BP = 15.72, RP = 14.52 |
| Other magnitudes | V = 15.68, TESS T = 14.60, ZTF i = 14.84; 2MASS J = 13.64, H = 13.42, K = 13.23 |
| Stellar properties | Parallax 0.350 ± 0.015 mas, about 2,853 pc (9,310 ly); Teff = 8105 K; RUWE = 1.02 (Gaia DR4) |
| Ephemeris | P = 18.340652 ± 0.000025 d; T0 = BJD_TDB 2458766.5329; provisional type EA |
| Duration | T14 = 5.10 h, V-shaped |
| Resolved eclipses | ZTF i: 0.280 mag faint, 0.38 h before mid-eclipse; Gaia DR4 G: 0.121 mag faint, 1.78 h before mid-eclipse (ingress) |

## Discussion
The December 28, 2026 catalog sweep found no variable or eclipsing-binary entry in VSX, Gaia DR3/DR4, the TESS EB catalogs (Prša 2022, tessEBs, Kostov 2025, IJspeert 2021 and 2024), ZTF (Chen 2020, Vaessen 2024, Bauer-Fasching 2024, Guidry 2021), ASAS-SN, ATLAS, GCVS/NSV, or ExoFOP; SIMBAD was not queried live because CDS was down. Odd and even eclipses have consistent depths, and neither Gaia DR4 nor ZTF sampled the alternate eclipse, so the true period could be 36.681304 d; three flagged Gaia G-only outliers were excluded. The next predicted mid-eclipse is 2027-01-02 02:03 UTC (2027-01-01 18:03 PST), and ground photometry of consecutive eclipses, keeping TIC 330951195 out of the aperture, would measure the depth and distinguish the two periods. See the [TIC 330951170 star page](https://tesseclipses.com/tic-330951170/).
