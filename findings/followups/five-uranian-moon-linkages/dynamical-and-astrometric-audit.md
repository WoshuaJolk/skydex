---
parent: five-uranian-moon-linkages
id: dynamical-and-astrometric-audit
title: "Dynamical and astrometric audit: M2 is unbound, M1/M3/M4 are suspect 2-opp fits, and M12 has a 0.55″ jump"
kind: correction
author: "Maia K (@thunkii)"
date: "2026-12-31"
summary: "REBOUND IAS15 integrations of the five MPC-submitted Uranus linkages show M2 (F2Y058) escapes Uranus in -335/+2,468 yr, M1/M3/M4 are degenerate 2-opp fits with extreme Kozai/Hill excursions (M3 crosses Oberon), and M12 has a 0.55″ overnight jump."
evidence:
  - label: "M2 (F2Y058)"
    value: "Unbound: crosses R_H (70.1 Gm) at -323/+2,453 yr; e >= 1 at -335/+2,468 yr; r > 1 AU at -338/+2,472 yr"
  - label: "M3 (E3Y093)"
    value: "2-opp Kozai desert (i = 77.7°): e_max = 0.9725, q_min = 0.472 Gm (crosses Oberon at 0.583 Gm; approaches Titania at 0.436 Gm)"
  - label: "M1 (F1Y074) & M4 (F4Y026)"
    value: "2-opp fits with extreme apocenters: Q_max = 0.72 R_H,peri (M1) and 0.58 R_H,peri prograde (M4); M4 alt Y071 beats Y026 RMS"
  - label: "M12 (M12C10)"
    value: "3-opp stable orbit, but 0.55″ overnight Subaru East jump (2008-09-01 vs 09-02) and weak 2004/2010 anchors"
plot:
  mode: timeseries
  x_label: "Years from 2025-01-01 TDB"
  y_label: "Distance from Uranus (Gm)"
  series:
    - label: "F2Y058 (M2) distance"
      color: "#dc2626"
      style: line
      points: [[-338.0, 151.12], [-335.0, 122.81], [-334.8, 120.91], [-330.0, 93.7], [-325.0, 75.91], [-322.8, 70.46], [-320.0, 66.58], [-315.0, 66.66], [-310.0, 65.87], [-305.0, 52.65], [-300.0, 15.54], [-295.0, 43.18], [-290.0, 38.05], [-285.0, 22.5], [-280.0, 44.54], [-275.0, 40.87], [-270.0, 19.01], [-265.0, 46.23], [-260.0, 46.25], [-255.0, 29.22], [-250.0, 31.77], [-245.0, 43.57], [-240.0, 31.94], [-235.0, 27.21], [-230.0, 42.5], [-225.0, 23.27], [-220.0, 38.23], [-215.0, 57.78], [-210.0, 61.19], [-205.0, 44.91], [-200.0, 18.42], [-195.0, 46.78], [-190.0, 32.31], [-185.0, 28.96], [-180.0, 47.91], [-175.0, 35.61], [-170.0, 30.49], [-165.0, 49.23], [-160.0, 44.87], [-155.0, 27.24], [-150.0, 32.59], [-145.0, 40.56], [-140.0, 28.81], [-135.0, 30.77], [-130.0, 42.5], [-125.0, 26.95], [-120.0, 34.77], [-115.0, 53.51], [-110.0, 52.24], [-105.0, 17.42], [-100.0, 44.83], [-95.0, 44.07], [-90.0, 19.2], [-85.0, 43.84], [-80.0, 47.33], [-75.0, 11.87], [-70.0, 52.0], [-65.0, 55.33], [-60.0, 45.73], [-55.0, 27.03], [-50.0, 33.16], [-45.0, 39.92], [-40.0, 26.81], [-35.0, 33.82], [-30.0, 43.86], [-25.0, 29.88], [-20.0, 32.44], [-15.0, 52.6], [-10.0, 54.66], [-5.0, 29.61], [0.0, 39.08], [40.0, 47.07], [80.0, 27.29], [120.0, 50.23], [160.0, 24.91], [200.0, 43.17], [240.0, 23.01], [280.0, 43.58], [320.0, 33.39], [360.0, 37.87], [400.0, 36.24], [440.0, 43.78], [480.0, 24.95], [520.0, 46.83], [560.0, 37.73], [600.0, 34.63], [640.0, 45.92], [680.0, 33.15], [720.0, 45.85], [760.0, 17.93], [800.0, 44.72], [840.0, 24.46], [880.0, 43.15], [920.0, 49.05], [960.0, 32.64], [1000.0, 47.53], [1040.0, 28.15], [1080.0, 26.73], [1120.0, 41.0], [1160.0, 33.49], [1200.0, 50.29], [1240.0, 21.24], [1280.0, 42.48], [1320.0, 37.11], [1360.0, 18.2], [1400.0, 43.37], [1440.0, 18.35], [1480.0, 55.15], [1520.0, 45.65], [1560.0, 41.84], [1600.0, 37.52], [1640.0, 40.23], [1680.0, 53.33], [1720.0, 10.58], [1760.0, 40.35], [1800.0, 17.02], [1840.0, 55.95], [1880.0, 40.62], [1920.0, 45.08], [1960.0, 31.33], [2000.0, 48.88], [2040.0, 42.52], [2080.0, 50.21], [2120.0, 30.89], [2160.0, 59.65], [2200.0, 42.46], [2240.0, 25.62], [2280.0, 42.0], [2320.0, 53.99], [2360.0, 20.14], [2400.0, 52.4], [2440.0, 27.43], [2453.0, 70.2], [2468.0, 110.86], [2472.0, 150.81]]
    - label: "Uranus mean Hill radius (70.1 Gm)"
      color: "#64748b"
      style: line
      points: [[-338.0, 70.1], [2472.0, 70.1]]
reproduce:
  command: python3 findings/followups/five-uranian-moon-linkages/code/dynamical-and-astrometric-audit/audit.py
  files:
    - path: findings/followups/five-uranian-moon-linkages/code/dynamical-and-astrometric-audit/audit.py
      label: "Astrometric residual audit and REBOUND IAS15 100,000-yr integrations"
    - path: findings/followups/five-uranian-moon-linkages/code/dynamical-and-astrometric-audit/outer_system_2025.json
      label: "Planetary barycentric states at JD 2460676.5 TDB (2025-01-01)"
  data_inputs: "Parent finding files under findings/code/five-uranian-moon-linkages/ (elements, positions.csv, comparisons.csv); REBOUND 4.4.11 IAS15 (epsilon = 1e-9), Sun+inner + four giant planets."
---

## Summary

An independent astrometric and N-body dynamical audit indicates that all five MPC-submitted linkages in this finding are suspect and none should be treated as confirmed Uranian satellites on the current evidence: **one is clearly unbound (`M2` / `F2Y058`), three are highly physically suspect as degenerate 2-opposition fits (`M1` / `F1Y074`, `M3` / `E3Y093`, `M4` / `F4Y026`), and one is dynamically stable but astrometrically sketchy (`M12` / `M12C10`)**.

All integrations below start from the parent finding's exact Uranus-centric J2000 equatorial state vectors (`*-elements.txt`), propagated in REBOUND IAS15 (`ε = 10⁻⁹`) with Sun+inner planets, Jupiter, Saturn, Uranus, and Neptune to `2025-01-01 TDB` (`JD 2460676.5`). For reference, Uranus's Hill radius is **`R_H,mean = 70.10 Gm`** (`a = 19.19 AU`) and **`R_H,peri = 66.79 Gm`** (`q = 18.29 AU`).

| Track | Solution | Opp / Obs | Fit RMS | `a_mean` (Gm) | `e_mean` (`e_max`) | `q_min` (Gm) | `Q_max` (Gm) | `Q_max / R_H,peri` | `i_ecl` range (°) | 100 kyr result |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `M2` | `F2Y058` | 2 / 6 | 0.019″ | — | — | — | — | > 1.0 | — | **Escapes (`-335` / `+2,468 yr`)** |
| `M3` | `E3Y093` | 2 / 6 | 0.102″ | 17.14 | 0.825 (0.9725) | **0.472** | 33.82 | 0.51 | 55.0–78.8 | Kozai desert; crosses Oberon (approaches Titania) |
| `M1` | `F1Y074` | 2 / 6 | 0.039″ | 23.99 | 0.666 (0.9479) | 1.222 | **47.96** | **0.72** | 111.7–151.5 | Extreme `Q_max` (`0.72 R_H,peri`); physically suspect |
| `M4` | `F4Y026` | 2 / 6 | 0.078″ | 21.19 | 0.584 (0.8076) | 3.972 | **38.90** | **0.58** | 30.5–54.7 | Extreme prograde `Q_max` (`0.58 R_H,peri`); suspect |
| `M12` | `M12C10` | 3 / 12 | 0.234″ | 11.26 | 0.443 (0.5202) | 5.385 | 17.13 | 0.26 | 21.6–31.2 | Stable, but 0.55″ overnight jump |

## 1. `M2` (`F2Y058`) is clearly unbound

Integrating the nominal `F2Y058` state backward and forward from `2025-01-01 TDB` at 0.25-yr cadence shows a short-lived temporary capture rather than a permanent satellite (see plot above):

- **Backward:** exits Uranus's Hill sphere (`r > 70.1 Gm`) at **`-322.75 yr`** (ca. 1702, `r = 70.46 Gm, e = 0.388`), becomes hyperbolic (`e >= 1`) at **`-334.75 yr`** (`r = 120.91 Gm, e = 1.023`), and passes **`1 AU`** from Uranus at **`-338.0 yr`** (`r = 151.12 Gm, e = 2.325`).
- **Forward:** exits Uranus's Hill sphere at **`+2,453.0 yr`** (`r = 70.20 Gm, e = 0.791`), becomes hyperbolic at **`+2,468.0 yr`** (`r = 110.86 Gm, e = 1.016`), and passes **`1 AU`** at **`+2,472.0 yr`** (`r = 150.81 Gm, e = 2.728`).

Total residence inside Uranus's Hill sphere is under `2,800 yr` — consistent with a false 2-opposition linkage rather than a long-lived irregular moon.

## 2. `M1` (`F1Y074`), `M3` (`E3Y093`), and `M4` (`F4Y026`) are degenerate and physically suspect

All four 2021–2024 tracks (`M1`–`M4`) share the same structural weakness: a **single night** in Sep 2021 (two sub-stacks separated by 33 minutes) linked to **two consecutive nights** in Dec 2024, drawn from a pool of ~100 faint 2021 shift-and-stack detections (`Y001`–`Y093`) with **no photometry** to test brightness consistency across epochs. With only ~8 effective position/rate constraints for a 6-parameter orbit, unrelated faint detections easily fit to `< 0.1″`. As *Minor Planet Circular* 9121 warned about sparse multi-year identifications, a short-arc linkage to a single distant epoch is far too underconstrained to be trusted without independent recovery.

- **Explicit degeneracy in `comparisons.csv`:** For `M4`, pairing the exact same Dec 2024 tracklet with a *different* 2021 source (`Y071`) yields a **lower** Find_Orb radial RMS (`0.0766″`, `P = 4,129.9 d`, `e = 0.754`, `i = 19.97°`) than the submitted `Y026` (`0.0782″`, `P = 2,867.0 d`, `e = 0.612`, `i = 48.53°`). A third source (`Y063`) also fits at `0.1341″`.
- **`M3` (`E3Y093`):** Sits squarely in the high-inclination Kozai instability desert (`i = 77.7°`). Over 100 kyr its eccentricity climbs to **`e_max = 0.9725`**, driving periuranus down to **`q_min = 0.472 Gm`** (yr 96,509) — **crossing the orbit of Oberon (`0.583 Gm`)** and approaching Titania (`0.436 Gm`).
- **`M1` (`F1Y074`):** Huge uncertainty (`σ_i = ±11°`, `U = 9.3`) with `e_max = 0.9479` and **`Q_max = 47.96 Gm` (`0.72 R_H,peri`, `0.68 R_H,mean`)**, well outside the `~0.5 R_H` retrograde Hill-stability rule of thumb.
- **`M4` (`F4Y026`):** Huge period uncertainty (`σ_P = ±628 d`, `U = 10.5`) on a prograde orbit reaching `e_max = 0.8076` and **`Q_max = 38.90 Gm` (`0.58 R_H,peri`, `0.55 R_H,mean`)**, far beyond the `~0.36–0.40 R_H` prograde Hill-stability rule of thumb.

Note that the `~0.5 R_H` (retrograde) and `~0.36–0.40 R_H` (prograde) Hill-stability boundaries are empirical long-term rules of thumb rather than absolute cutoffs. Those apocenter excursions do not categorically rule out `M1` or `M4` on their own, but combined with the 2-opposition degeneracy and large formal uncertainties they render both orbits extremely physically suspect.

## 3. `M12` (`M12C10`) is dynamically plausible but astrometrically sketchy

`M12` is the only submission with three oppositions (`2004/2008/2010`, 12 positions) and a genuinely stable orbit (`a = 11.26 Gm`, `e = 0.443`, `i = 26.4°`, `q_min = 5.39 Gm`, `Q_max = 17.13 Gm = 0.26 R_H,peri`). However, `positions.csv` raises serious flags:

- **`~0.55″` overnight systematic jump on Subaru (`T09`):** All three `2008-09-01` East residuals sit at **`+0.229″` to `+0.258″`** (`mean +0.240″`), while both `2008-09-02` East residuals jump to **`-0.306″` and `-0.330″`** (`mean -0.318″`). That overnight offset is roughly 4–6× larger than typical Subaru scatter on faint Uranian irregulars (`0.09″–0.14″` RMS across 20 yr for `u24108b`–`u24116a`).
- **Weakly anchored outer oppositions:** `2010-09-08` (`568`) is a **single position** weighted at `0.45″`, and `2004-09-15/16` (`568`) are two positions weighted at `0.30″–0.35″` (both carrying rounded `09:01:26.400Z` timestamps).
- **No photometry and no modern recovery:** No magnitudes are reported to verify brightness consistency across 2004–2010, and the orbit has not been recovered in the 2021 or 2024 Subaru HSC imaging.

| UTC | Stn | `σ` (E, N) | `ΔE` | `ΔN` | Radial |
| --- | --- | --- | ---: | ---: | ---: |
| `2004-09-15T09:01:26.400Z` | `568` | 0.35″, 0.35″ | -0.019″ | -0.323″ | 0.324″ |
| `2004-09-16T09:01:26.400Z` | `568` | 0.30″, 0.30″ | +0.016″ | +0.090″ | 0.091″ |
| `2008-09-01T10:13:06.544Z` | `T09` | 0.19″, 0.20″ | **+0.258″** | +0.184″ | 0.317″ |
| `2008-09-01T12:06:01.030Z` | `T09` | 0.17″, 0.30″ | **+0.229″** | +0.003″ | 0.229″ |
| `2008-09-01T14:02:11.772Z` | `T09` | 0.21″, 0.24″ | **+0.234″** | +0.023″ | 0.235″ |
| `2008-09-02T09:32:29.342Z` | `T09` | 0.17″, 0.17″ | **-0.306″** | +0.065″ | 0.313″ |
| `2008-09-02T12:17:38.893Z` | `T09` | 0.17″, 0.17″ | **-0.330″** | -0.180″ | 0.376″ |
| `2008-09-29T07:21:51.259Z` | `T09` | 0.48″, 0.17″ | +0.016″ | -0.106″ | 0.107″ |
| `2008-09-29T08:32:33.913Z` | `T09` | 0.17″, 0.17″ | -0.085″ | +0.102″ | 0.133″ |
| `2008-09-29T10:52:30.676Z` | `T09` | 0.17″, 0.18″ | +0.074″ | +0.021″ | 0.077″ |
| `2008-09-29T12:04:01.479Z` | `T09` | 0.17″, 0.18″ | +0.022″ | -0.103″ | 0.105″ |
| `2010-09-08T11:37:43.697Z` | `568` | 0.45″, 0.45″ | +0.053″ | +0.213″ | 0.219″ |

## 4. Appendix tracks (`M5` and `M6`)

The unsubmitted appendix tracks show the same 2-opposition linkage degeneracy (1 night in Sep 2021 + 2 nights in Dec 2024, no photometry). Running `±20,000 yr` REBOUND IAS15 integrations from `2025-01-01 TDB` (`R_Uranus = 0.0254 Gm`) gives:

- **`M5` (`E5Y001`, 2-opp, 6 obs, `a = 31.3 Gm`, `e = 0.788`, `i = 97.8°`):** reaches `e_max = 0.9998` and **`q_min = 0.007 Gm`** (`< R_Uranus`, planetary impact) while exiting Uranus's Hill sphere at **`-136 yr`** backward and **`+1,798 yr`** forward. An alternate 2021 pairing (`Y019`) also fits at `0.178″` RMS.
- **`M6` (`F6Y088`, the pairing-preferred match at `674/720` pairings; `a = 26.6 Gm`, `e = 0.890`, `i = 146.4°`):** reaches `e_max = 0.9994`, **`q_min = 0.017 Gm`** (`< R_Uranus`, planetary impact), and `Q_max = 59.02 Gm` (`0.88 R_H,peri`).
- **`M6` (`F6Y076`, alternate match; `a = 17.9 Gm`, `e = 0.784`, `i = 135.6°`):** remains outside `R_Uranus` over `±20 kyr` (`q_min = 3.13 Gm`, `Q_max = 32.52 Gm = 0.49 R_H,peri`, `e_max = 0.822`), but passes only **`14/720`** exposure pairings in the parent finding's own split test.

## Recommendation

Before treating any of these five tracks as real Uranian satellites, `M1`–`M4` need independent third- and fourth-opposition recoveries with consistent photometry (and `M2` is dynamically ruled out as a permanent moon). `M12` needs Gaia-calibrated remeasurement explaining the `2008-09-01`/`09-02` East residual step, verified photometry, and an additional opposition recovery (e.g., 2021 or 2024 HSC).
