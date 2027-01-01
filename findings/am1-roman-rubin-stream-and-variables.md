---
id: am1-roman-rubin-stream-and-variables
name: "AM-1 Globular Cluster: 6-Band Roman Sub-Turnoff Tidal Stream, Mass Function & Rubin DIA Audit"
short_description: "6-band Roman WFI extends AM-1 tidal stream 2 mag deeper (p = 0.019), measures alpha = -0.44 PDMF, and audits Rubin DIA"
claim: "Combining 6-band NASA Roman WFI Program 1062 (F062-F184, 16,051 stars), 26.88-yr HST imaging, Gaia DR4, and 18,123 Rubin LSSTCam alerts in AM-1 extends its extra-tidal stream ~2 mag below I_E = 25 (+135.3 net stars across 9-25 arcmin, p = 0.019), measures a flat lower-MS mass function (alpha = -0.44 +/- 0.25), isolates 18 PM-vetted core Blue Stragglers (K-S p = 0.016), and exposes a crowded-core Rubin templateFlux trap (46.9% negative DIA rate)."
claim_type: multi-survey characterization
kind: globular-cluster-stream
uat:
  - Globular star clusters
  - Tidal tails
  - Blue straggler stars
  - Stellar mass functions
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AM-1 globular cluster · Legacy DR10 reference"
  fov_arcsec: 120
  figure: findings/assets/am1-roman-rubin-stream-and-variables/figure.webp
  figure_caption: "6-band Roman WFI Program 1062 deep CMD, extra-tidal stream profile, and Rubin LSSTCam DIA audit in AM-1."
coords:
  ra_deg: 58.7596
  dec_deg: -49.6153
identifiers:
  - AM 1
  - C0353-497
  - Gaia DR4 4829785900827929600
summary_rows:
  - label: Extra-tidal stream
    value: "+135.3 net stars (9-25')"
    dim: "MC p = 0.019 overall; p = 0.048 at 25-26.8 AB"
  - label: Present-day MF
    value: "alpha = -0.44 +/- 0.25"
    dim: "0.605-0.835 M_sun (MIST 10.6 Gyr, [Fe/H]=-1)"
  - label: Core Blue Stragglers
    value: "18 PM-vetted (15 inside r_h)"
    dim: "r_50 = 0.44 vs 0.84 r_h (K-S p = 0.016)"
  - label: Rubin DIA audit
    value: "0/47 core HB vars; 1 cand P=0.825 d"
    dim: "46.9% crowded-core templateFlux artifact rate"
reproduce:
  files:
    - path: findings/code/am1-roman-rubin-stream-and-variables/am1_5band_radial_profile.csv
      label: 5-band Roman WFI radial surface-density profile of AM-1 out to 30 arcmin
    - path: findings/code/am1-roman-rubin-stream-and-variables/am1_rubin_variables.csv
      label: Rubin LSSTCam variability audit within 10 arcmin of AM-1
  data_inputs: "Public NASA Roman WFI Program 1062 (F062-F184), HST WFPC2 (6512) and WFC3 (18025), ESA Gaia DR4, Euclid Q1, and Rubin Fink alerts."
credit:
  observed_by: "NASA Roman Space Telescope (PID 1062), HST, Vera C. Rubin Observatory, ESA Gaia DR4, Euclid"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Roman WFI + HST + Rubin LSSTCam + Gaia DR4"
  release: "Public MAST / Fink / Gaia DR4 archives"
  usage_rules: "Public NASA/STScI, Rubin, and ESA data"
---

## Summary

Combining 6-band NASA Roman WFI Program `1062` (`F062-F184`, `5 sigma` depths `26.41-27.15 AB`, `16,051` stars) in EDFS with `26.88 yr` of archival HST imaging (`WFPC2 6512` + `WFC3 18025`), Gaia DR4 astrometry, Euclid Q1 proper motions, and `18,123` Rubin LSSTCam alerts (`r <= 30'`) yields four coupled results on the outer-halo globular cluster **AM-1**:

1. **Sub-turnoff tidal stream (`25-26.8 AB`):** Extends the extra-tidal stream `~2 mag` deeper than `I_E = 25` (`+135.3` net stars across `9'-25'`; 1,000-trial masked MC `p = 0.019` overall and `p = 0.048` strictly in `25-26.8 AB`, with `96.4%` stationary in `Euclid Q1 x Roman`).
2. **Lower-MS mass function:** Calibrated via 400-trial/bin `WFC3` artificial-star tests and MIST v1.2 isochrones (`10.6 Gyr`, `[Fe/H] = -1.00`), yielding a flat PDMF (`alpha = -0.44 +/- 0.25` over `0.605-0.835 M_sun`) and reducing the unseen-mass extrapolation factor `w_GC` by `>3x` (`7.07-10.54 -> 2.39-3.33`).
3. **Core Blue Stragglers & HST `driz_cr` bias:** `18` proper-motion-vetted core BSS (`15/18` inside `r_h = 0.361'`, `r_50 = 0.44 r_h` vs `0.84 r_h`, K-S `p = 0.016`) show core-onset dynamical segregation while exposing a `41%` (`7/17`) MAST `HAP _drc` `driz_cr` core-clipping bias (`+0.23` to `+0.45 mag`).
4. **Rubin DIA variability audit:** Establishes `0/47` variable core HB stars across 3 space epochs and identifies a candidate `P = 0.8249 d` HB pulsator (`LSST 313985346350088230` / `Gaia DR4 4829785900827929600`, `r = 0.83'`), while unmasking a crowded-core Rubin `r:templateFlux` trap (`46.9%` negative DIA rate).
