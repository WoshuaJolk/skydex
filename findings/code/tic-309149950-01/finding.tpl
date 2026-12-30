---
id: {id}
name: "TIC 309149950.01"
short_description: "Independent recovery of a 13.35-day transit around a K dwarf, with a test of the anomalous Sector 95 event"
claim: "{disclosure}"
claim_type: "independent recovery and characterization"
status: candidate
kind: exoplanet-candidate
uat: ["Exoplanets", "Transit photometry", "K dwarf stars"]
moving: false
discoverer: "Saurabh Prakash (@lightninGod100) — independent recovery of the candidate Marc Faschian reported on ExoFOP on 2026-12-11"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: findings/assets/{id}/transit.webp
  figure_caption: "All sectors folded in six-minute bins. Orange shows the cadence-integrated fit. Residuals are below."
coords:
  ra_deg: {ra:.8f}
  dec_deg: {dec:.8f}
  epoch_mjd: 57936.375
identifiers: ["TIC 309149950", "Gaia DR4 {source}", "2MASS J08150283-6042000"]
summary_rows:
  - label: Status
    value: "Strong Planet Candidate — NOT statistically validated"
    dim: "FPP 0.0397, NFPP 0.0254"
  - label: Period
    value: "{p:.7f} ± {ep:.7f} d"
    dim: "Midpoint BTJD {t0:.5f} ± {et:.5f}"
  - label: Duration
    value: "{dur:.2f} h"
    dim: "Impact parameter {b:.2f} ± {eb:.2f}"
viewer_data:
  export_pill: "TIC 309149950.01 · {p:.4f} d · planet candidate"
  plot:
    mode: phase
    title: "TIC 309149950.01 · 17 sectors with transits"
    x_label: "Hours from mid-transit"
    y_label: "Relative flux (ppm)"
    x_min: -4.5
    x_max: 4.5
    y_min: -2600
    y_max: 1200
    y_ref: 0
    legend_pos: bottom-left
    series:
      - label: "TESS in 6 min bins"
        color: "#017b84"
        style: points
        points:
{dots}
      - label: "Integrated model"
        color: "#bb4920"
        style: line
        points:
{line}
reproduce:
  command: "python3 findings/code/{id}/verify_309149950.py"
  files:
    - path: findings/code/{id}/verify_309149950.py
      label: Offline verification
    - path: findings/code/{id}/notes.md
      label: Methods and prior searches
    - path: findings/code/{id}/forecast.csv
      label: All 2027 transit midpoints in BJD TDB
credit:
  observed_by: "NASA TESS Mission / ESA Gaia"
  measured_by: "Saurabh Prakash (@lightninGod100)"
  found_by: "Prior report by Marc Faschian. Independent recovery by Saurabh Prakash (@lightninGod100)"
data:
  survey: "TESS and Gaia"
  release: "TESS S4, 8–10, 31, 34–37, 61–64, 68, 88–90, 95 and Gaia DR3/DR4"
  usage_rules: "Public MAST, ExoFOP and Gaia Archive products"
known_check:
  date: "2026-12-30"
  sources: ["ExoFOP-TESS", "NASA Exoplanet Archive", "Skydex local snapshot", "Zenodo", "DataCite"]
  result: "Marc Faschian reported this signal at 13.350312 days in TIC309149950_vetting.pdf on ExoFOP on 2026-12-11. No TOI or CTOI in the snapshot."
reported_to: "not yet"
---

## Plain-language summary

{disclosure}

Every {p:.4f} days the light from this patch of sky dips for about {dur:.1f} hours. A planet crossing the K dwarf could explain it. A nearby eclipsing star could also explain it.

## Introduction

[Marc Faschian’s ExoFOP report](https://exofop.ipac.caltech.edu/tess/target.php?id=309149950) lists a period of 13.350312 days and epoch BJD 2459472.81858. The same signal appears in our nine-sector search. The later observations were held out of this search and overlap the prior analysis.

## Methods

We fixed the hunt ephemeris ({hunt:.8f} d, BTJD {origin:.6f}) before testing QLP SAP and a separate two-pixel-radius aperture. These reductions share exposures. We used only the cached hunt and later pixel curves for the joint circular fit, integrating over each cadence. Of 18 sectors, S68 supplied no usable transit. Radii assume the TIC v8.2 host and ignore residual dilution.

## Results

![Folded transit and residuals](assets/{id}/transit.webp)

The joint period is **{p:.7f} ± {ep:.7f} d** at BTJD {t0:.5f} ± {et:.5f}. Hunt odd and even events give {odd} and {even} ppm. At exact phase 0.5 the secondary window measures {half_ppm} ± {half_err} ppm. The largest off-phase dip in the binned search is {max_ppm} ppm at phase {max_phase} ({max_snr}σ before trials).

![Sector depths and secondary search](assets/{id}/checks.webp)

The 17 sector depths scatter more than expected for a constant depth (χ² = {chi:.2f} for 16 degrees of freedom). Removing just the anomalous S95 event reduces χ² to {clean[chi]:.2f}. The other S95 event remains. Neither treatment establishes the source.

![Gaia neighbors and both centroid solutions](assets/{id}/field.webp)

## Discussion

The centroid moves several arcseconds when one event is removed. Observe the target and especially the stars 9.4″ and 16.6″ away through ingress and egress, with baseline on both sides. A repeatable eclipse confined to a neighbor would overturn the target interpretation. Gaia velocities lack the precision to measure a planetary mass here.

### Selected 2027 midpoints

| TDB date | Cycle | BJD TDB | Formal 1σ (min) |
|---|---:|---:|---:|
{table}

Allow a ±20 min timing buffer in addition to the full transit and baseline. Convert to observatory UTC and check visibility before scheduling. The accompanying table includes all {total} predictions.

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100
