---
id: gaia-dr4-vari-yso-vim-dippers
name: 'Amplitude-Controlled Gaia DR4 VariYso x NssVimFl Census (N = 78): Dipper Dominance, Sub-AU Shifts, and Wide Blends'
batch_count: 78
short_description: '78 Gaia DR4 VariYso x NssVimFl systems: 7.58x dipper dominance, isotropic sub-AU shifts, and 16% wide-neighbor blends.'
claim: 'Cross-matching all 218,341 Gaia DR4 VariYso young stellar objects against all 3,775 NssVimFl Variability-Induced Movers yields 78 pre-main-sequence VIM systems (median d = 412 pc, median D_vim = 0.61 mas / 0.39 AU). Five-bin amplitude-stratified Cochran-Mantel-Haenszel testing establishes 7.58x dipper dominance over bursters (p = 2.34e-3) and 2.27x dust-reddening (I) dominance over color-inversion (CI, p = 5.27e-3), with D_vim strongly anti-correlated with amplitude (r_s = -0.733, p = 2.41e-14). Ecliptic position-angle isotropy (Rayleigh p = 0.84 and 0.98) rules out along-scan epoch chromaticity, while a 5 arcsec Gaia DR3/SIMBAD/AllWISE/WDS/X-ray audit of the 19 highest-signal systems vetoes 16% (3/19) PA-aligned wide-neighbor blends and confirms 16 genuine sub-AU dippers and unresolved young binaries.'
claim_type: discovery
status: published
kind: yso-vim-census
discoverer: '@pmcao'
discovered_date: '2026-12-25'
viewer: data-plot
coords:
  ra_deg: 320.029900
  dec_deg: 51.794600
identifiers:
- '78 objects, see yso_vim_78.csv'
- 'ATO J320.0299+51.7946'
- 'GSC 06526-01178'
- 'WRAY 15-54'
- '2MASS J04560118+3026348'
- 'V* NO Ori B'
related_findings:
- gaia-dr4-3-eruptive-yso-outbursts
- gaia-dr4-vari-yso-compact-sb1sb1-triple
summary_rows:
- label: 'Sample & regimes'
  value: '78 VariYso x NssVimFl systems (plx/e_plx > 3 for 78/78)'
  dim: 'Anti-correlation D_vim vs Delta G: r_s = -0.733 (p = 2.41e-14); 45 sub-AU dippers + 19 wide-shift binaries'
- label: 'Amplitude-controlled CMH tests'
  value: 'Dippers vs Bursters OR = 7.58x (p = 2.34e-3); I vs CI OR = 2.27x (p = 5.27e-3)'
  dim: '5-bin stratified across Delta G >= 0.5 mag; achromatic FA = 0/775 (p = 2.25e-3)'
- label: 'Chromaticity falsification'
  value: 'Isotropic ecliptic PA (Rayleigh p = 0.84 small-scale, p = 0.98 reddening)'
  dim: 'Zero correlation between D_vim and slope_gvs_g_rp (r_s = +0.037, p = 0.80)'
- label: '5 arcsec DR3 neighbor audit (N=19)'
  value: '16/19 (84%) genuine; 3/19 (16%) PA-aligned wide-neighbor blends vetoed'
  dim: '10/19 zero DR3 neighbors; 14/14 WISE W4 disk excess (med W1-W4 = 3.63); 9/16 X-ray detected'
uat:
- Young stellar objects
- Astrometry
- Time domain astronomy
- Eruptive variable stars
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-vari-yso-vim-dippers/yso_vim_78.csv", "x": "amplitude_g", "y": ["d_vim_mas"], "by": "colour_label", "log": "y"}
    mode: "scatter"
    x_label: "amplitude g"
    y_label: "VIM photocenter shift D_vim (mas)"
    y_log: true
    series:
      - label: "CI"
        style: points
        points:
          [[1.846, 0.2334], [0.613, 8.5641], [0.793, 3.7184], [2.376, 0.4645], [2.267, 0.809], [1.899, 0.7151], [2.701, 0.2828], [0.561, 10.9866],
           [1.138, 0.7773], [2.455, 0.6319], [2.837, 0.2894], [0.518, 11.8855], [2.698, 0.1339], [2.635, 0.2065], [0.325, 1.6316], [1.537, 0.5266],
           [2.227, 0.5051], [2.088, 2.1835]]
      - label: "I"
        style: points
        points:
          [[2.388, 0.2543], [2.793, 0.0844], [1.289, 0.1256], [1.177, 0.6048], [2.709, 0.4942], [1.01, 0.5151], [0.439, 0.6956], [0.919, 1.5806],
           [1.286, 0.4581], [2.916, 0.0836], [1.034, 0.5516], [1.21, 0.251], [1.319, 0.3196], [0.785, 0.393], [0.967, 1.899], [0.312, 0.8503],
           [2.58, 0.266], [0.594, 0.5281], [1.568, 0.5662], [1.294, 0.5138], [1.269, 0.2298], [1.271, 0.6135], [0.463, 1.0547], [2.005, 0.4737],
           [0.399, 1.2139], [1.933, 0.1617], [0.314, 3.2888], [0.32, 7.1976], [2.056, 0.1664], [1.489, 0.4824], [2.45, 0.1009], [1.132, 0.8929],
           [0.291, 5.8043], [2.329, 0.2151], [1.563, 0.399], [1.096, 1.3504], [1.449, 0.8938], [1.32, 1.2572], [0.983, 2.0653], [0.383, 3.5987],
           [2.306, 0.3923], [2.054, 2.1794], [1.171, 0.1456], [0.788, 4.8784], [0.415, 1.1512], [1.879, 0.243], [0.574, 0.9995], [3.048, 0.2634],
           [2.419, 0.4091], [0.244, 1.0863], [2.178, 0.673], [2.738, 0.2451], [0.933, 2.6973], [0.218, 4.4304], [1.872, 0.319]]
      - label: "FA"
        style: points
        points:
          [[0.194, 10.4173], [0.323, 2.4564], [0.473, 6.321]]
      - label: "Other"
        style: points
        points:
          [[0.329, 5.387], [1.022, 10.2482]]
reproduce:
  files:
    - path: findings/code/gaia-dr4-vari-yso-vim-dippers/yso_vim_78.csv
      label: The numbers in the chart
---

## Summary

Joining all 218,341 Gaia DR4 `VariYso` sources to the 3,775-source `NssVimFl` Variability-Induced Mover (VIM) catalog yields **78 pre-main-sequence VIM systems** (`plx/e_plx > 3` for `78/78`, median `d = 412 pc`, median `D_vim = 0.61 mas [0.39 AU]`).

## Three Core Results

1. **Amplitude-Controlled Dipper & Dust-Reddening Dominance:** Across five fixed amplitude bins (`[0.5, 1.0)` through `>=3.0 mag`), dippers (`APD+QPD`) produce VIM detections at **`OR_MH = 7.58x`** the rate of bursters (`B`, `chi2 = 9.26`, `p = 2.34e-3`; `0.93% [36/3,870]` vs. `0.16% [1/614]` at `Delta G >= 1.0 mag`). Reddening (`I`) stars exceed color-inversion (`CI`) stars by **`OR_MH = 2.27x`** (`p = 5.27e-3`) and achromatic (`FA`, `0/775`) stars (`p = 2.25e-3`).
2. **Two Physical Regimes & Ecliptic PA Isotropy:** `D_vim` anti-correlates steeply with photometric amplitude (`r_s = -0.733, p = 2.41e-14` in mas; `r_s = -0.679` in AU), separating **moderate-amplitude unresolved binaries** (`D_vim >= 2.0 mas`, `N = 19`, tracking DR3 `RUWE` at `r_s = +0.586, p = 0.0135`) from **high-amplitude sub-AU dippers** (`D_vim < 1.0 mas, Delta G >= 1.0 mag`, `N = 45`, median `0.29 mas [0.10 AU]`, `83% [20/24]` below `0.5 AU` at `Delta G >= 2.0 mag`). Ecliptic position angles (`PA_ecl mod 180 deg`) are statistically isotropic (`Rayleigh p = 0.84` and `0.98`) with zero correlation against `slope_gvs_g_rp` (`r_s = +0.037, p = 0.80`), ruling out unmodeled along-scan epoch chromaticity.
3. **5-Arcsec Neighbor Audit (`19` Highest-Signal Targets):** Direct Gaia DR3 / SIMBAD / AllWISE / WDS / eRASS1 / 4XMM vetting flags **`3/19 (16%)` PA-aligned wide-neighbor blends** (`|Delta PA|_180 = 2-10 deg` at `2.90-4.78 arcsec`: `5613133273583022208`, `4105229251662848256`, and `[DM99] 245` `3336111002446797184`) and confirms **`16/19 (84%)` clean systems**.

## Headline Zero-Neighbor Targets

| Name | Gaia DR4 Source ID | Sig. | d (pc) | D_vim (mas / AU) | Class | Delta G | W1-W4 | RUWE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ATO J320.0299+51.7946` | `2172309284828066944` | `45.5` | `1555` | `3.72 / 5.8` | `APD CI` | `0.79` | `5.46` | `2.02` |
| `GSC 06526-01178` | `2921860517694400256` | `32.7` | `829` | `0.81 / 0.7` | `APD CI` | `2.27` | `5.29` | `1.68` |
| `2MASS J04560118+3026348` | `156904161871193088` | `22.6` | `162` | `8.56 / 1.4` | `B CI` | `0.62` | `3.63` | `8.63` |
| `WRAY 15-54` | `5506463598950113280` | `21.1` | `328` | `0.26 / 0.1` | `APD I` | `3.05` | `4.71` | `1.48` |
| `V* NO Ori B` | `3209527325414404864` | `38.0` | `390` | `11.3 / 4.4` | `QPD I` | `0.73` | `3.60` | `7.63` |

*(For `V* NO Ori B`, `PA_VIM = 162 deg` is orthogonal (`|Delta PA|_180 = 67 deg`) to its `2.53 arcsec` WDS companion at `PA = 276 deg`, revealing an unresolved inner binary in a young triple.)*

## Reproducibility

All 78 `VariYso x NssVimFl` systems (coordinates, distance, G-band variability amplitude, `D_vim` in mas and AU, VIM significance, PA, color label, variability class, and quality flags) are archived in `findings/code/gaia-dr4-vari-yso-vim-dippers/yso_vim_78.csv`.
