---
id: at2024qor-nuclear-flare-xray-dust-echo
name: "AT 2024qor"
short_description: "Black hole may have torn a star apart: X-rays and a late infrared glow found. Awaiting a spectrum to confirm."
claim: >-
  CANDIDATE, awaiting an optical spectrum. The known, unclassified optical transient AT 2024qor (GOTO, Gaia) lies at the
  centre of a galaxy with photometric redshift 0.246 ± 0.022. It is also an X-ray source (Einstein Probe FXT, all seven
  public visits, July to October 2024, about 1.4e-13 erg/s/cm2 at 0.2-2.3 keV, absent from the eRASS:3 catalogue) and a
  delayed infrared flare that faded by 38 ± 6% from June 2025 to June 2026. The data favour a tidal disruption event,
  but an active nucleus switching on is not excluded.
claim_type: link
status: candidate
kind: tidal disruption event candidate (unclassified nuclear transient)
uat:
  - Tidal disruption
  - Galaxy nuclei
  - X-ray transient sources
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: "findings/assets/at2024qor-nuclear-flare-xray-dust-echo/figure.webp"
  figure_caption: "AT 2024qor in visible light, infrared and X-rays. SPHEREx bars show its 15% scale uncertainty against NEOWISE."
coords:
  ra_deg: 13.597208
  dec_deg: -37.356731
  epoch_mjd: null
identifiers: ["AT 2024qor", "GOTO24dvz", "Gaia24cbe", "BGEM J005423.33-372124.2", "WISEA J005423.32-372124.0"]
summary_rows:
  - {label: "status", value: "candidate, awaiting an optical spectrum", dim: "no spectroscopic redshift or class is public"}
  - {label: "visible peak", value: "July-August 2024", dim: "nucleus brighter by 1.20 mag in g, 0.51 mag in r (VST); then e-folding in about 190-200 days"}
  - {label: "X-ray flux, 0.2-2.3 keV", value: "about 1.4e-13 erg/s/cm2", dim: "0.9-2.5e-13 with calibration; 77 counts against 2 background"}
  - {label: "infrared, 3.4 µm", value: "1.66 ± 0.07 × quiet level", dim: "NEOWISE, June 2024; faded by 38 ± 6% between June 2025 and June 2026 (SPHEREx)"}
reproduce:
  command: "python3 findings/code/at2024qor-nuclear-flare-xray-dust-echo/analyze.py figure.png"
  files:
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/analyze.py, label: "All numbers and the figure, no network"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/results.txt, label: "Output of analyze.py"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/einstein_probe.csv, label: "Einstein Probe FXT counts per visit"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/vst.csv, label: "VST nightly brightness changes, 2023-2025"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/gaia_alert.csv, label: "Gaia alert light curve, usable points"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/neowise.csv, label: "NEOWISE single exposures"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/spherex.csv, label: "SPHEREx fluxes, target and two control sources"}
    - {path: findings/code/at2024qor-nuclear-flare-xray-dust-echo/spherex_0p75_1p1um_positions.csv, label: "SPHEREx 0.75-1.1 micron fluxes, target and 82 control positions"}
  data_inputs: "ESA EPSA Einstein Probe FXT (obs 11908425473, 11908425474, 11908537601, 11908636935, 11908683015, 11908736265, 11908776714); ESO archive VST/OmegaCAM (113.26YU, 114.27U1 and 2023 NGC 300 frames); Gaia Photometric Science Alerts; IRSA NEOWISE-R and SPHEREx; eRASS:3; Legacy Surveys DR10; TNS"
credit:
  observed_by: "GOTO and Gaia (optical transient); Einstein Probe FXT; ESO VST; NEOWISE; SPHEREx; eROSITA"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks): X-ray source, infrared flare and visible fade. Optical transient: GOTO and Gaia Alerts"
data:
  survey: "Einstein Probe FXT, VST, Gaia Alerts, NEOWISE, SPHEREx, eRASS:3"
  release: "Public data on 2026-12-27"
  usage_rules: "Public archives"
known_check:
  date: "2026-12-27"
  sources: [TNS, "ATel (titles only)", GCN, arXiv, OpenAlex, "VizieR (cone search)", NED, Skydex, "text of 37 related papers"]
  result: "The optical transient is known: reported to TNS by GOTO (2024-07-30), Gaia Alerts (2024-07-31) and BlackGEM (2026-05-27), with no class, redshift or spectrum. No report of its X-rays or infrared flare was found. Not checked: ADS full text, SIMBAD (service down) and unpublished work by the Einstein Probe team."
reported_to: "not yet"
---

## Plain-language summary
In 2024 the centre of a quiet galaxy flared, and archive data show that it also shone in X-rays and later glowed in infrared, as if dust around a giant black hole had been heated. A star torn apart by the black hole is the leading explanation, but **this is a candidate: we are waiting for a spectrum to confirm it, and none is scheduled yet.**

## Introduction
GOTO and Gaia reported AT 2024qor in July 2024, and it was never classified. We found it again as an X-ray source missing from earlier catalogues, in a search of 762 public Einstein Probe observations.

## Methods
We measured X-ray counts in seven Einstein Probe visits, nightly changes of the nucleus in VST images tied to field stars, and infrared fluxes from NEOWISE and SPHEREx with control sources in the same images. The X-ray flux scale is empirical, from 51 eROSITA sources at similar off-axis angles, not a spectral fit.

## Results
The nucleus was steady in Gaia from 2014 to December 2023, peaked in July-August 2024, and then faded smoothly.

| Quantity | Value |
|---|---|
| Added visible light, e-folding time | 188 ± 12 d (g), 198 ± 10 d (r) |
| Added visible light, June 2025 / June 2024 | about 0.26 (interpolated) |
| 3.4 µm flux, June 2024 | 1.66 ± 0.07 × quiet level |
| 3.4 µm flux, June 2025 | about 1.8-2.1 × quiet level |
| 3.0-3.8 µm flux, June 2026 / June 2025 | 0.62 ± 0.06 |
| Light lost June 2025 to June 2026 | blackbody of 1,340 K (1,260-1,430 K) |

The added infrared had not dropped by June 2025, when the added visible light was down to about a quarter, so the infrared lagged. At the photometric redshift the X-ray luminosity is about 3e43 erg/s, uncertain by a factor of about 1.6 from the flux scale and 20% from the redshift.

## Discussion
The blue flare, smooth fade and delayed infrared favour a tidal disruption. The slow rise (at least five months), an exponential rather than t^(-5/3) fade, and X-rays that are not unusually soft leave room for an active nucleus switching on.

**No spectrum exists that can classify it, and the distance is photometric only.** SPHEREx shows a bump near 0.82 µm that would be H-alpha at redshift about 0.25 (5.3 sigma in the fit; 3.1 at most in 82 controls), but aperture photometry gives only 1.2 sigma, so we do not claim it. Five public VLT/GIRAFFE spectra (September 2025) cover only 8482-8993 Å and show no significant line.

BlackGEM lists a detection on 2023-07-24 at q = 19.84. VST frames two days later show no brightening, so we left it out. An optical spectrum of the nucleus is the decisive test; this entry will be updated with the result, whichever way it goes.
