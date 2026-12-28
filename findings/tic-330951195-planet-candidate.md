---
id: tic-330951195-planet-candidate
name: TIC 330951195
short_description: "Withdrawn: false positive caused by the neighboring eclipsing binary TIC 330951170"
status: withdrawn
withdrawn: true
claim: "TIC 330951195 (V = 11.97, Gaia DR3 2198463539721659136) shows seven shallow dips of about 0.3-0.7% on a P = 18.34066 d clock in TESS QLP data, with the light flat at phase 0.5. This is a possible planet candidate only: the depth changes from dip to dip, and Gaia DR3 lists a separate 912.6 d spectroscopic binary orbit."
claim_type: new discovery
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Transit photometry
moving: false
discoverer: "Sean League (@nadventr2)"
discovered_date: "2026-11-11"
viewer: figure
images:
  cutout: null
  cutout_label: "Public survey cutout centered on TIC 330951195"
  fov_arcsec: 240
  survey: auto
  blink_surveys:
    - dss2
    - ps1
  figure: findings/assets/tic-330951195-planet-candidate/phase.webp
  figure_caption: "TIC 330951195 folded on 18.34066 d (left) and a zoom on the dip in 0.03-day medians (right)."
coords:
  ra_deg: 334.294667
  dec_deg: 56.856
  epoch_mjd: null
identifiers:
  - "TIC 330951195"
  - "Gaia DR3 2198463539721659136"
summary_rows:
  - label: "period"
    value: "18.34066 d"
    dim: "Min = BTJD 1766.5308 + 18.34066 E"
  - label: "dips"
    value: "7 covered dips"
    dim: "sectors 17, 56, 83, 84; depth about 0.3-0.7%, changing from dip to dip"
  - label: "phase 0.5"
    value: "flat"
    dim: "within about 0.1% of full light in eight covered epochs"
  - label: "timing scatter"
    value: "10 min rms"
    dim: "largest residual 23 min"
  - label: "T0_bjd_tdb"
    value: "2458766.5308"
  - label: "next_transit_utc"
    value: "2027-01-02 02:01"
    dim: "next transit after 2026-12-24 10:00 UTC; window about ±25 min from the timing scatter"
  - label: "Gaia DR3"
    value: "SB1, P = 912.559 d"
    dim: "K1 = 4.1 km/s; does not explain the 18.34 d dips"
reproduce:
  command: null
  files:
    - path: findings/code/tic-330951195-planet-candidate/tic330951195_folded_sap.csv
      label: "TIC 330951195: phase-binned median TESS QLP SAP flux (sector-median normalized, QUALITY = 0)"
  repo: null
  data_inputs: "TESS Quick-Look Pipeline (QLP) FFI light curves from MAST, sectors 16, 17, 56, 57, 76, 77, 83, 84, SAP_FLUX with QUALITY = 0, each sector divided by its median"
credit:
  observed_by: "NASA TESS mission (MAST)"
  measured_by: "Sean League"
  found_by: "Sean League"
data:
  survey: "TESS"
  release: "TESS Quick-Look Pipeline (QLP) FFI light curves; Gaia DR3"
  usage_rules: "Public NASA MAST and ESA Gaia archive products."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex llms.txt index, findings/*.md, findings/_aliases.json, and open pull requests: 0 matches by TIC ID or Gaia DR3 ID"
    - "SIMBAD (IDIA mirror): UCAC4 735-083288, object type SB*; no planet or variable classification"
    - "AAVSO VSX (VizieR B/vsx mirror at CfA), 90 arcsec cone: no VSX entry on the target"
    - "ExoFOP-TESS JSON: 0 TOIs, 0 CTOIs"
    - "NASA Exoplanet Archive TAP (toi and ps tables): 0 rows for TIC 330951195"
    - "arXiv API, OpenAlex, Zenodo: 0 records matching TIC 330951195 or its Gaia DR3 ID"
    - "Sean's checks of 21 November 2026: not in the Villanova TESS EB catalogue, Prša et al. (2022), or IJspeert et al. (2021)"
  result: "No catalog, literature, or Skydex entry reports a planet candidate or eclipsing binary at TIC 330951195 as of 2026-12-24."
reported_to: "not yet"
---

## Plain-language summary
TIC 330951195 is a star in Lacerta that dims slightly every 18.34 days in TESS data, and stays at full light halfway between those dips, which is what a planet crossing its star can look like. The dips are not all the same depth, so this is a possible planet that still needs checking.

## Introduction
Sean League flagged TIC 330951195 as a possible planet detection on 11 November 2026 while searching TESS QLP light curves around V345 Lacertae for repeating dips. The star is kept apart from the eclipsing-binary discoveries on that site.

## Methods
Seven dips in QLP sectors 17, 56, 83, and 84 fall on Min = BTJD 1766.5308 + 18.34066 E, and every predicted time that lands inside a sector is a dip. The dips between every third cycle are real, so a 55-day spacing is ruled out, and the centroid shifts by only a few hundredths of a pixel. The depth was not turned into a planet radius.

## Results
The dips are about 0.3-0.7% deep, the times scatter by 10 minutes rms (largest residual 23 minutes), and phase 0.5 stays within about 0.1% of full light. Gaia DR3 gives a spectroscopic orbit of 912.559 d (K1 = 4.05 km/s) and RUWE 7.58, which shows a long-period companion but neither explains the 18.34-day dips nor confirms a planet. The next predicted transit is 2027-01-02 02:01 UTC.

## Discussion
The changing depth, the Gaia spectroscopic orbit, and the high RUWE leave open an eclipsing blend or another source, so the planet interpretation is unconfirmed. The star is listed by SIMBAD as a spectroscopic binary (UCAC4 735-083288) but is not cataloged as a variable or planet host. Camera photometry of a predicted transit, keeping the rotator 54 arcsec away out of the aperture, is the decisive next test. Full details, light curves, and updated transit predictions are on the [TIC 330951195 star page](https://seansastronomyshop.com/tess-eclipses/tic-330951195/), the [TESS eclipses index](https://seansastronomyshop.com/tess-eclipses/), and the [TESS papers page](https://seansastronomyshop.com/tess-papers/).

## Corrections
- **2026-12-28:** Withdrawn as a planet candidate. TESS difference images, Gaia DR4 epoch photometry, and ZTF *i*-band photometry show that the 18.34-day dips come from the blended background eclipsing binary [TIC 330951170](https://skydex.org/tic-330951170-eclipsing-binary). See the [correction follow-up](https://skydex.org/tic-330951195-planet-candidate#followup-false-positive-blended-eclipsing-binary).
