---
id: tabby-q13-coverage
name: "Testing a 1,355-day cycle for Tabby’s Star with Kepler"
short_description: "Kepler saw no matching dip in Tabby’s Star (KIC 8462852) two proposed 1,355-day cycles before the 2019 dip."
claim: "Kepler Q13 retains 39 of 42 measurements at 1,355 days under a restricted quality cut. Their brightness strongly disfavors an unchanged, on-time repeat of the September 2019 TESS dip."
claim_type: null-result
kind: "Transit recurrence test"
uat: ["Transit photometry", "Variable stars"]
known_host: true
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-19"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: https://raw.githubusercontent.com/jowicoff/skydex/807c1b10f4cd22e05e9df54a84a506533c1c20ef/findings/assets/tabby-q13-coverage/comparison.png
  figure_caption: "The orange TESS points fall by about 1.15% at the center. The blue Kepler points stay near zero change, with 39 of 42 measurements retained in the shaded 20.69 hours. Below, the shaded exposure numbers span those 42 observations. All 633 wheel 4 readings assigned to them report zero."
coords:
  ra_deg: 301.564377
  dec_deg: 44.456875
identifiers: ["KIC 8462852", "TIC 185336364"]
viewer_data: {}
reproduce:
  command: "python3 findings/code/tabby-q13-coverage/verify.py"
  files:
    - path: findings/code/tabby-q13-coverage/README.md
      label: Method, references and reproduction guide
    - path: findings/code/tabby-q13-coverage/verify.py
      label: Retrieve MAST data, reconstruct flags and compare fluxes
    - path: findings/code/tabby-q13-coverage/files.tsv
      label: Public inputs and checksums
    - path: findings/code/tabby-q13-coverage/expected.json
      label: Derived results for comparison
  data_inputs: "MAST Kepler DR25 light curves and Q13 target pixels, ancillary reaction wheel speeds and TESS Sector 15 SPOC light curve"
credit:
  observed_by: "NASA Kepler and TESS missions"
  measured_by: "Kepler Science Operations Center and TESS Science Processing Operations Center. Archival reanalysis directed by Joshua Wicoff."
  found_by: "Joshua Wicoff, Independent Researcher (ORCID 0009-0004-8884-2305), for this coverage and recurrence audit. Under his supervision OpenAI ChatGPT agents retrieved data, wrote code, analyzed, plotted, drafted and performed internal checks."
data:
  survey: "Kepler and TESS via MAST"
  release: "Kepler DR25 and TESS Sector 15"
  usage_rules: "Public NASA mission data hosted by STScI. Links to the original data are provided. Only derived results, original text, figure and code are contributed."
known_check:
  date: "2026-12-20"
  sources: ["MNRAS", "arXiv", "OpenAlex", "Skydex", "Mysteries Department", "GitHub", "ExoFOP", "NASA Exoplanet Archive", "VSX via VizieR", "Zenodo"]
  result: "Published Kepler null and later coverage screens predate this audit. No equivalent target-specific telemetry and recurrence comparison located. SIMBAD unavailable. ADS and global code searches incomplete. Priority uncertain."
reported_to: "Zenodo technical note and data, 2026-12-19, doi:10.5281/zenodo.25438184. The DR25 flag discrepancy was reported to MAST on 2026-12-19. Clarification is pending."
---

## Plain-language summary

If the 2019 dip repeated every 1,355 days, it would also have happened in 2012. Discarding every spacecraft warning removes all 42 Kepler measurements at the predicted time, but the 39 with only a wheel warning show no comparable dip.

## Introduction

[Madurga-Favieres et al.](https://arxiv.org/abs/2607.20643) ([journal article](https://doi.org/10.1093/mnras/stag1273)) already reported no comparable Kepler transit. Their five windows omit the additional 1,354.4–1,356.1 days proposed by [Mysteries Department using apollo’s method](https://mysteriesdept.com/r/RUN0DEC25J1X101), with overlapping gaps reported by [Jon McBee](https://github.com/coracle-us/duo-transits/blob/294a0b5ec2972da94fa10896e9469d04a47dfba7/boyajian-companion/window_scan_1025_1375.csv#L31) and [Ryan Clinton](https://ryanclinton.uk/astro/tabby/).

## Methods

This retrospective test counts back two periods from BJD TDB 2458730.164 and selects long-cadence midpoints within 10.344 hours of that prediction (adopted duration 0.862 day). Retain valid [Kepler Q13 data](https://archive.stsci.edu/missions/kepler/lightcurves/0084/008462852/kplr008462852-2012179063303_llc.fits) with quality 0 or 16 only, reconstruct the wheel flag from [wheel speeds](https://archive.stsci.edu/missions/kepler/anc-eng/parameter-bundled/kplr_anc-eng_ReactionWheelSpeeds.csv.gz) using the [mission rule](https://archive.stsci.edu/files/live/sites/mast/files/home/missions-and-data/kepler/_documents/KSCI-19081-003-KDPH.pdf#page=111) and the [configured wheels](https://github.com/nasa/kepler-pipeline/blob/f58b21df2c82969d8bd3e26a269bd7f5b9a770e1/parameters/lc/Q00-to-Q17_LC_PA1_PID_11413_pipeline_report.txt#L296-L342), and compare two eclipsing systems selected from a larger control search. For the central 9.6 hours around maximum dimming, measure median corrected brightness loss relative to a straight line fitted on both sides, using offsets of 0.65–1.55 and 0.95–2 days separately.

## Results

Requiring zero flags removes all 42 measurements in the adopted 20.69 hours, while [Lightkurve](https://github.com/lightkurve/lightkurve/blob/v2.6.0/src/lightkurve/utils.py#L143-L192) retains 41 by default and 39 under its hard mask, matching the restricted count. All 633 wheel 4 readings assigned to those exposures report zero speed. The warning indicates sustained zero readings after filtering, without establishing photometric damage. The reconstructed flag agrees on all 69,778 long-cadence rows for this target, including 1,812 flagged rows. The 147 flags in Q13 contradict the stated absence in [release note §13.2](https://archive.stsci.edu/kepler/release_notes/release_notes25/KSCI-19065-002DRN25.pdf#page=36). The two baselines give central losses of 0.0082% and 0.0148% in Kepler (18 points) versus 1.151% and 1.145% in TESS (288 points).

| Test | Result |
|---|---|
| Full period range with ±0.030 day added timing margin | 15–20 retained central points at every possible center |
| Observed span across those points and outer reference intervals | 0.096% corrected, 0.301% aperture |
| KIC 9774400, 18.3-hour eclipse on another channel, 2 of 22 central samples in the 42 | 1.59% aperture loss versus 1.55% in later repeats |
| KIC 8780968, crowded 8-hour eclipse on the same channel, 8 of 8 central samples in the 42 | 16.56% versus 16.07% |

## Discussion

These measurements strongly disfavor an equally deep, on-time repeat of the same shape in Kepler’s band. The two selected controls match only some observing conditions, and the measured spans give no statistical depth limit. A different color response, timing shift or compensating brightening could hide an event, leaving the companion question open. Independent pixel analysis could test whether instrumental effects can mask a roughly 1% dip.

The [light curves and six-file reproduction package](https://joshuawicoff.com/tabbys-star/) accompany the [technical note and data](https://doi.org/10.5281/zenodo.25438184).

## Corrections

- 2027-01-01 — Added the star’s Kepler identifier and the timing of the comparison to the short description. The analysis and conclusions are unchanged.
- 2027-01-01 — Included the star’s common name and the proposed period in the standalone page heading. The analysis and conclusions are unchanged.
