---
id: {id}
name: "TIC 336601627.01"
short_description: "A {size:.2f} R⊕ super-Earth candidate around a bright K dwarf every {p:.4f} days, independently seen in Sector 109"
claim: "Likely Planet, NOT statistically validated (TRICERATOPS FPP {fpp:.4f}, NFPP {nfpp:.3f}; validation needs < 0.015 and high-resolution imaging). A {depth} ppm dip on TIC 336601627 repeats in custom TESSCut Sector 109 at {hold} ppm (all {count} events; {hold_clean} ppm / {sig_clean:.1f}σ excluding discrepant Cycle 1966), with five-sector period {p:.7f} d."
claim_type: "new discovery"
status: candidate
kind: exoplanet-candidate
uat: ["Exoplanets", "Transit photometry", "K dwarf stars", "Super Earths"]
moving: false
discoverer: "Saurabh Prakash (@lightninGod100)"
discovered_date: "2026-12-29"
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
identifiers: ["TIC 336601627", "Gaia DR4 {source}", "2MASS J03201055+0611507"]
summary_rows:
  - label: Period
    value: "{p:.7f} ± {ep:.7f} d"
    dim: "Midpoint BTJD {t0:.5f} ± {et:.5f}"
  - label: Hunt
    value: "{depth} ppm"
    dim: "{size:.2f} R⊕ if unblended"
  - label: Unseen Sector 109
    value: "{hold} ppm ({hold_clean} excl. cyc 1966)"
    dim: "custom TESSCut (uncorrected for G={nb_g:.2f} neighbor at {near:.1f}″)"
  - label: Duration
    value: "{dur:.2f} h"
    dim: "Impact parameter {b:.2f} ± {eb:.2f} (formal; 0.32–0.62 w/ ρ★)"
  - label: Status
    value: "Likely Planet, NOT statistically validated"
    dim: "FPP {fpp:.4f} ± {sf:.4f}"
viewer_data:
  export_pill: "TIC 336601627.01 · {p:.4f} d · planet candidate"
  plot:
    mode: phase
    title: "TIC 336601627.01 · five TESS sectors"
    x_label: "Hours from mid-transit"
    y_label: "Relative flux (ppm)"
    x_min: -2.5
    x_max: 2.5
    y_min: -1000
    y_max: 500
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
  command: "python3 findings/code/{id}/verify_336601627.py"
  files:
    - path: findings/code/{id}/verify_336601627.py
      label: Offline verification
    - path: findings/code/{id}/notes.md
      label: Methods and prior searches
    - path: findings/code/{id}/forecast.csv
      label: All 2027 transit midpoints in BJD TDB
credit:
  observed_by: "NASA TESS Mission / ESA Gaia"
  measured_by: "Saurabh Prakash (@lightninGod100)"
  found_by: "Saurabh Prakash (@lightninGod100)"
data:
  survey: "TESS and Gaia"
  release: "TESS Sectors 4, 31, 70, 71, 109 and Gaia DR3/DR4"
  usage_rules: "Public MAST, ExoFOP and Gaia Archive products"
known_check:
  date: "2026-12-30"
  sources: ["Skydex (live GitHub)", "ExoFOP-TESS", "NASA Exoplanet Archive", "VizieR VSX (CfA mirror)", "Zenodo", "DataCite", "OpenAlex", "arXiv"]
  result: "No prior candidate match identified (Gaia ID appears once in Skydex as a comparison star; NED lists the target star and ZTF has a bright-star artifact 13″ away). SIMBAD (404) and ADS full text (401) unreachable."
reported_to: "not yet"
---

## Plain-language summary

Every {p:.4f} days, the bright K dwarf TIC 336601627 dims by about {depth} parts per million. A planet roughly {size:.2f} times Earth's radius could explain the dip. A star too close to resolve could also host it.

## Introduction

We found this signal in TESS-SPOC Sectors 4, 31, 70 and 71. We reserved a separate test for Sector 109, which the search never used. No SPOC light curve appeared for that sector in the MAST inventory, so we extracted custom TESSCut photometry.

## Methods

We fixed the timing from the hunt before measuring Sector 109. Only then did we fit a circular transit to all five sectors with finite exposure times, limb darkening and separate flux offsets. The TIC v8.2 stellar parameters and absence of unresolved dilution are assumptions.

## Results

![Five-sector folded transit and residuals](assets/{id}/transit.webp)

In custom TESSCut photometry of unseen Sector 109 (no crowding correction for the G = {nb_g:.2f} neighbor {near:.1f}″ away, TIC contamination ratio 0.39), all {count} events give **{hold} ppm** ({raw:.1f}σ unrounded, {sig:.1f}σ rounded; sector-agreement χ² = {chi:.2f}). One discrepant event (Cycle 1966, BTJD 4324.90, {hold_out} ppm) inflates that depth; excluding it leaves **{hold_clean} ppm ({sig_clean:.1f}σ across {count_clean} events; χ² = {chi_clean:.2f})**. These are local box statistics.

Odd and even hunt depths are {odd} and {even} ppm (combined fixed-ephemeris hunt depth {hunt_all} ppm, versus {depth} ppm from the initial BLS search and {td:.0f} ppm in the TRICERATOPS shape input). At exact phase 0.5 we measure {half} ppm ({half_base} ppm, {half_base_snr:.1f}σ with the same local baseline used for primary transits); the strongest off-primary dip reaches {peak:.1f}σ.

![Depths and secondary scan](assets/{id}/checks.webp)

The joint period is {p:.7f} ± {ep:.7f} d, duration {dur:.2f} h, and impact parameter {b:.2f} ± {eb:.2f} (formal; 0.32–0.62 allowing for stellar density uncertainty). The joint radius is **{joint:.2f} ± {joint_err:.2f} R⊕** (**{joint_clean:.2f} R⊕** excluding S109 Cycle 1966).

Five difference images place the dip {east:.1f} ± {se:.1f}″ east and {north:.1f} ± {sn:.1f}″ north of the target, ruling out the bright G = {nb_g:.2f} Gaia DR4 neighbor {near:.1f}″ away as the transit source.

![Five difference-image centroids and Gaia field](assets/{id}/field.webp)

## Discussion

**Likely Planet, NOT statistically validated.** Without a contrast curve, TRICERATOPS gives FPP {fpp:.4f} ± {sf:.4f} and NFPP {nfpp:.3f}. Validation requires FPP below 0.015 and NFPP below 0.001. High-resolution imaging could constrain the unresolved companion scenario. Follow-up observers should monitor both bright stars (TIC 336601627 and the G = {nb_g:.2f} neighbor {near:.1f}″ away) and obtain baseline on either side of the transit.

### Selected 2027 midpoints

| TDB date | Cycle | BJD TDB | Formal 1σ (min) |
|---|---:|---:|---:|
{table}

Convert to observatory UTC and check visibility before scheduling. The accompanying table includes all {total} predictions.

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100
