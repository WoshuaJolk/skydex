---
id: interstellar-vs-real-black-holes-gr-audit
name: "Horizon Survival & Tidal Audit: 340 LIGO BBH Remnants, EHT Sgr A* & M87*, and Gargantua"
short_description: "GR audit of 340 LIGO black holes, EHT Sgr A* & M87*, and Interstellar: 100% of LIGO BHs shred outside r+"
claim: "An exact General Relativity tidal and proper-time audit anchored to primary EHT VLBI data (Sgr A*, M87*), 340 unique non-marginal LIGO/Virgo/KAGRA GWOSC binary black hole remnants (11.94-222.0 M_sun), and James et al. (2015) establishes a sharp 10g horizon-survival mass split at 13,753 M_sun (Schwarzschild) to 38,899 M_sun (extremal Kerr): 340/340 (100%) LIGO remnants shred a 1.80 m observer thousands of km outside r+ (GW150914 at 6,534 km outside, 768,000g at r+), whereas EHT Sgr A* and M87* permit 9.5-28.2 s and 4.0-11.9 hr of proper-time survival inside r+, verified by a Painleve-Gullstrand C ray-tracer across r = 2M to 0.25M."
claim_type: audit
kind: black-hole
uat:
  - Kerr black holes
  - Supermassive black holes
  - General relativity
  - Gravitational wave sources
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-28"
viewer: data-plot
identifiers:
  - "GW150914"
  - "GW190521"
  - "Sgr A*"
  - "M87*"
  - "doi:10.5281/zenodo.25733774"
summary_rows:
  - label: 10g critical mass
    value: "13,753 to 38,899 M_sun"
    dim: "Schwarzschild (a*=0) to extremal Kerr (a*->1), L = 1.80 m"
  - label: LIGO GWOSC BBHs
    value: "340 / 340 shred outside r+"
    dim: "11.94-222.0 M_sun · GW150914 shreds 6,534 km outside (768,000g)"
  - label: EHT supermassive BHs
    value: "Sgr A* 9.5-28.2 s · M87* 4.0-11.9 hr"
    dim: "tides at r+: 2.77e-4 g (Sgr A*) and 1.21e-10 g (M87*)"
  - label: PG ray-tracer check
    value: "max |H| = 7.76e-11 (r = 2M to 0.25M)"
    dim: "shadow half-angle error 0.0004 deg at r = 2M (42.104 vs 42.103 deg)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/interstellar-vs-real-black-holes-gr-audit/bh_tidal_comparison.csv", "x": "mass_msun", "y": ["tide_at_rplus_g"], "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Black hole mass (M_sun)"
    y_label: "Tidal pull at event horizon r+ (Earth g)"
    x_log: true
    y_log: true
    series:
      - label: "LIGO/Virgo/KAGRA BBH"
        style: points
        points:
          [[61.5, 768000], [147.4, 123000]]
      - label: "EHT Supermassive BH"
        style: points
        points:
          [[4297000, 0.000277], [6500000000, 1.21e-10]]
      - label: "Interstellar Gargantua"
        style: points
        points:
          [[100000000, 2.59e-07], [100000000, 1.33e-06]]
reproduce:
  command: "python3 scripts/bh_gr_audit.py (in external repository)"
  files:
    - path: findings/code/interstellar-vs-real-black-holes-gr-audit/bh_tidal_comparison.csv
      label: Mass and horizon-tide comparison across LIGO BBHs, EHT Sgr A* & M87*, and Gargantua
    - path: findings/code/interstellar-vs-real-black-holes-gr-audit/bh_plunge_real_data_audit.json
      label: Exact quadrature audit against EHT VLBI visibilities and 340 GWOSC BBH remnants
    - path: findings/code/interstellar-vs-real-black-holes-gr-audit/raytrace_diagnostics.json
      label: Kerr Boyer-Lindquist and Schwarzschild Painleve-Gullstrand geodesic diagnostics
  repo: "https://github.com/rpinho/space/tree/main/interstellar_black_hole_audit_2026"
  data_inputs: "EHT 2017 M87* (6,458 visibilities) & Sgr A* (13,357 visibilities) Stokes I CSVs; LIGO/Virgo/KAGRA GWOSC GWTC catalog (492 entries, 340 unique BBH remnants); James et al. (2015, CQG 32, 065001)."
credit:
  observed_by: "Event Horizon Telescope Collaboration; LIGO/Virgo/KAGRA Collaboration (GWOSC)"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted C/Python coding and dual blind cross-lab verification"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "EHT VLBI + LIGO/Virgo/KAGRA GWOSC GWTC"
  release: "EHT 2017/2019/2022 public releases + GWOSC GWTC-1 through GWTC-6.0"
  usage_rules: "Public EHT and GWOSC archival data"
known_check:
  date: "2026-12-28"
  sources:
    - "EHT Paper VI (2019) & Sgr A* Paper I (2022) primary visibility CSVs"
    - "LIGO/Virgo/KAGRA GWOSC GWTC-1 through GWTC-6.0"
    - "James, von Tunzelmann, Franklin & Thorne (2015, arXiv:1502.03808)"
    - "Skydex internal catalog"
  result: "Real-data-anchored General Relativity audit and exact Kerr / Painleve-Gullstrand numerical verification across all 340 published GWOSC BBH remnants and both EHT horizon-scale targets."
reported_to: "Zenodo, DOI 10.5281/zenodo.25733774"
---

## Plain-language summary
Combining primary Event Horizon Telescope observations (`Sgr A*`, `M87*`) with all 340 binary black hole remnants in the LIGO/Virgo/KAGRA catalog, we quantify the exact boundary between dying thousands of kilometers outside a black hole and crossing the event horizon intact. Every observed LIGO black hole shreds an astronaut far outside the horizon, whereas `Sgr A*` and `M87*` allow 9.5-28.2 seconds and 4.0-11.9 hours of survival inside, and we verify the horizon-crossing optics with an exact Painleve-Gullstrand C ray-tracer.

## Introduction
Popular visualizations such as *Interstellar*'s Gargantua (`James et al. 2015`) slowed black hole spin to `a* = 0.60`, disabled `g^4` relativistic Doppler beaming, and hand-composited the horizon plunge because Boyer-Lindquist coordinates are singular at `r = r_+`. Anchoring exact Kerr and Painleve-Gullstrand calculations directly to EHT and GWOSC primary catalogs separates Hollywood compromises from real observed black holes.

## Methods
Using `scipy.integrate.quad` (`epsrel = 1e-13`) and IAU 2015 constants, we evaluated principal-null-aligned equatorial radial tides `a_tidal(r) = (2 G M / r^3) L` (`L = 1.80 m`) and three exact free-fall proper-time geodesics (`E = 1`: Schwarzschild, Kerr `K = 0`, and Kerr `L_z = 0`) across all 340 unique non-marginal GWOSC BBH remnants (`m1, m2 >= 3 M_sun`, excluding 7 NSBH/BNS events and 145 entries lacking `final_mass_source` out of 492 snapshot entries) and EHT `Sgr A*` / `M87*` (verified against 6,458 and 13,357 primary Stokes I visibilities). Our 16-thread C ray-tracers integrate Kerr Boyer-Lindquist geodesics (`a* = 0.60` vs `0.999`, `i = 86.56 deg`) and Schwarzschild Painleve-Gullstrand plunges smoothly from `r = 8 r_s` across `r = 2M` to `0.25M`.

## Results
Setting `a_tidal(r_+) = 10g` gives an exact critical horizon-survival mass of `13,753 M_sun` (`a* = 0`) to `38,899 M_sun` (`a* -> 1`), splitting observed black holes cleanly:

| Black Hole | Mass (`M_sun`) | Spin `a*` | Tide at `r_+` (`g`) | Horizon Survival | Proper Time Inside (`Schw` / `Kerr L_z=0`) |
|---|---:|---:|---:|:---:|---|
| LIGO `GW150914` | `61.5` | `0.68` | `7.68e+05` | NO (`6,534 km` out) | `0.404 ms` / `0.247 ms` |
| LIGO `GW190521` | `147.4` | `0.62` | `1.23e+05` | NO (`8,567 km` out) | `0.968 ms` / `0.644 ms` |
| EHT `Sgr A*` | `4.297e6` | `0.90` | `2.77e-04` | YES | `28.2 s` / `9.54 s` |
| Gargantua (Real) | `1.00e8` | `0.999` | `1.33e-06` | YES | `10.95 min` / `22.0 s` (`r_+ -> r_-`) |
| EHT `M87*` | `6.50e9` | `0.90` | `1.21e-10` | YES | `11.86 hr` / `4.01 hr` |

All 340/340 GWOSC BBH remnants (`11.94-222.0 M_sun`, heaviest `GW231123_135430`) shred an observer thousands of kilometers outside `r_+`. Turning off `g^4` beaming in Gargantua removed a `470.6x` brightness asymmetry even at `a* = 0.60` (`g in [0.3335, 1.5535]`). Our Painleve-Gullstrand plunge achieves `max |H| = 7.76e-11` and reproduces the exact analytic shadow half-angle at `r = 2.00M` (`42.104` vs `42.103 deg`) and `r = 1.25M` (`49.818` vs `49.813 deg`).

## Discussion
Our horizon-crossing plunge ray-tracer uses Schwarzschild Painleve-Gullstrand coordinates (non-spinning), whereas the exterior disk rendering uses full Kerr Boyer-Lindquist geodesics; extending the interior plunge to spinning Kerr-Schild coordinates is a natural follow-up. All 145 GWOSC entries without published `final_mass_source` and 7 NSBH/BNS events are excluded cleanly from the 340-remnant BBH sample. Future space-VLBI (ngEHT/BHEX) photon-ring measurements will tighten `M87*` and `Sgr A*` spin constraints directly.
