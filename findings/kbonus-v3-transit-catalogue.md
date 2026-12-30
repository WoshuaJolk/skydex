---
id: kbonus-v3-transit-catalogue
name: "Kepler Bonus v3: 1,408 transit signals"
batch_count: 1408
short_description: "Transit search in the light curves of 406 547 Kepler background sources"
claim: "We find 1408 KBonus objects of interest (BOIs) on 1251 stars, including 116 stars with multiple BOIs."
claim_type: catalogue release
kind: exoplanet-transit-signal
uat: ["Transit photometry", "Exoplanet detection methods"]
moving: false
discoverer: "Adam Betka (@adambetka2)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/kbonus-v3-transit-catalogue/periods.webp
  figure_caption: "Periods and multiple-event statistics for PSF Flat (left) and SAP (right). The bottom panels show catalogue signals up to MES 200."
identifiers: ["Kepler Bonus v3 BOI catalogue"]
summary_rows:
  - {label: Signals, value: "1,408"}
  - {label: Stars, value: "1,251"}
  - {label: Stars with multiple BOIs, value: "116"}
  - {label: Period range, value: "0.50–429.81 d"}
  - {label: Detected in both products, value: "456"}
reproduce:
  command: "python findings/code/kbonus-v3-transit-catalogue/build.py kepler-bonus"
  repo: https://github.com/adambetka2/kepler-bonus/tree/dabc8135cfb949c603e416ea9d20556c29da0ec3
  data_inputs: "Use the pinned kepler-bonus checkout alongside findings/. The script reads candidates, boi-members and sources from catalogue/v3/."
  files:
    - {path: findings/code/kbonus-v3-transit-catalogue/catalog.csv, label: "BOI catalog with coordinates and review flags"}
    - {path: findings/code/kbonus-v3-transit-catalogue/boi-members.csv, label: "All 1,864 product detections and review flags"}
    - {path: findings/code/kbonus-v3-transit-catalogue/candidates-1.csv, label: "Full measurements · rows 1–480"}
    - {path: findings/code/kbonus-v3-transit-catalogue/candidates-2.csv, label: "Full measurements · rows 481–960"}
    - {path: findings/code/kbonus-v3-transit-catalogue/candidates-3.csv, label: "Full measurements · rows 961–1,408"}
    - {path: findings/code/kbonus-v3-transit-catalogue/build.py, label: "Table and figure reproduction script"}
credit:
  observed_by: "NASA Kepler mission (2009–2013), KBonus photometry by J. Martínez-Palomera, C. Hedges and J. Dotson, ESA Gaia and DPAC"
  measured_by: "Adam Betka (@adambetka2), Kepler Bonus v3 survey pipeline"
  found_by: "Adam Betka (@adambetka2)"
data:
  survey: "Kepler Bonus background sources"
  release: "MAST HLSP kbonus-bkg v1.0, Kepler target pixel files, Gaia DR3"
  usage_rules: "Public MAST data with mission and HLSP credit. Gaia data under ESA terms."
known_check:
  date: "2026-12-29"
  sources:
    - "Published v3 Kepler ephemeris comparison (KOIs, Kepler eclipsing binaries and threshold crossing events)"
    - "Skydex finding pages at 327e2e9, Gaia DR3 identifiers and earlier KBonus periods"
  result: "Of 1408 BOIs, 163 match Kepler ephemerides, including 12 matches to confirmed planets. All ten previously reported Skydex KBonus candidates recur."
reported_to: "Public catalogue on GitHub (adambetka2/kepler-bonus, v3)"
---

## Data

We searched the light curves of the Kepler Bonus project (KBonus, [Martínez-Palomera et al. 2023](https://doi.org/10.3847/1538-3881/ad0727)), which extracted photometry for background sources recorded in the target pixel files of the primary Kepler mission. We selected 406 547 sources without Kepler pipeline light curves. KBonus simple aperture photometry (SAP) was available for the full sample and flattened point-spread-function photometry (PSF Flat) for 250 923 sources.

Of 657 470 light curves submitted, 652 206 yielded completed searches on 403 570 distinct sources.

![From input light curves to the merged catalogue](findings/assets/kbonus-v3-transit-catalogue/pipeline.webp)

![Light-curve preparation and pixel measurements for KIC 7214792](findings/assets/kbonus-v3-transit-catalogue/example.webp)

## Detection and localization

We searched for transits using a wavelet-based matched filter and combined the individual events into a multiple-event statistic (MES) for each trial ephemeris. Of 1 938 018 detections, 14 078 passed vetting. We attributed 1831 to their source.

Attribution requires a peak significance and an unconstrained matched-filter S/N at the source both at least 4, Δχ² < 11.83, and more than half the summed stellar weight. The weights depend on the catalog and flux model.

![Pixel localization and checks with injected signals](findings/assets/kbonus-v3-transit-catalogue/localization.webp)

We paired PSF Flat and SAP detections on the same star if the periods differed by less than 0.1% of the PSF Flat period and the epochs agreed modulo that period to within the longer duration. We processed PSF Flat detections in decreasing MES and took the closest unused SAP period. Attribution in either product qualifies a signal as a KBonus object of interest (BOI). We report the attributed product with the higher S/N at the star.

## KBonus objects of interest

We find 1408 BOIs on 1251 stars, including 116 stars with multiple BOIs. Both products detected 456 BOIs and support the position for 423. Six pairs just outside the period tolerance have matching transit times and may be duplicates. Four stars show similar periods at distinct phases. Twelve signals match the ephemerides of confirmed Kepler planets. For 10 of their 11 published hosts, Gaia resolves at least two stars within 2″. The ephemeris alone does not determine the host.

Changing the flux limit from twice the nominal flux to 1.30 or 3 times this flux gives 1410 or 1405 BOIs, respectively.

We flag 21 BOIs with fitted depths above 36%, including 5 reaching 99.9%, and 7 possible eclipse aliases. The flags do not change selection. For 13 paired BOIs only PSF Flat supports the position.

## Calibration

We considered an injected planet detectable if it had S/N ≥ 7.1, at least three observed transits and a period of 0.5–500 d. In the December holdout, search and vetting recovered 1611 of 1919 detectable planets in PSF Flat (83.9%) and 1934 of 2433 in SAP (79.5%).

Earlier SAP development used 228 of the 972 holdout hosts of known planets. The first two tests were fixed before the December evaluation. We added tests three to five afterwards and evaluated test three repeatedly during revision. These choices may bias the reported performance.

![Recovery of injected planets in the December holdout](findings/assets/kbonus-v3-transit-catalogue/efficiency.webp)

![Vetting scores and pass rates by signal population](findings/assets/kbonus-v3-transit-catalogue/vetting.webp)

## Cross-identifications

Of the 1408 BOIs, 163 match the ephemeris of a Kepler Object of Interest, a Kepler eclipsing binary or another nearby Kepler detection, including harmonic matches.

All ten [previously reported KBonus candidates](https://skydex.org/kbonus-validated-planets) have a counterpart on the same star within 0.1% in period. None of the six Gaia DR3 sources in the [earlier habitable-zone sample](https://skydex.org/kbonus-hz-earth-like) occur in the v3 BOI catalog.

## Data availability

The [v3 release](https://github.com/adambetka2/kepler-bonus/tree/66aa89d16c9475597beba1ff53c5147533b01bb5/catalogue/v3) lists all 1408 BOIs in `candidates.parquet` and their individual detections in `boi-members.parquet`. The [analysis code](https://github.com/adambetka2/kepler-bonus/tree/dabc8135cfb949c603e416ea9d20556c29da0ec3/pipeline/calibration) reproduces the survey figures and calibration results.

`catalog.csv` contains one row per BOI. Read Gaia DR3 `source_id` as text. Coordinates are in degrees, `period` and `tdur` in days, `t0` in BJD − 2454833 and `depth_ppt` in parts per thousand. The three `candidates-*.csv` files contain consecutive rows of the full catalog. Join them to `boi-members.csv` by `boi_id`.
