---
id: ngc5897-pal13-outer-halo-gc-tails
name: "NGC 5897 20.1° Bilateral Extra-Tidal Stream & Palomar 13 26.0° Outer Anchors in Faint (G > 15.5) Gaia DR4 × SpecCLIP"
short_description: "Faint outer-halo GC census finds a 20.1-deg NGC 5897 stream (dBIC=+39.7) and two new Palomar 13 outer anchors"
claim: "A faint (G > 15.5), distant (d > 10 kpc) 6D orbital-tube census of 37 non-Sagittarius outer-halo globular clusters across 52,872 unmasked SpecCLIP Gaia DR4 giants detects a +6.7 sigma extra-tidal excess (11 vs 1.91 +/- 1.36 across N=500 shuffled halos, p = 0.0020), led by a new 20.1-degree bilateral stream around NGC 5897 (3 Gaia DR4 RVS giants + 3 independent withheld-5D giants, Joint dBIC = +39.67, Laplace +37.26) and two strictly new outer bilateral anchors extending Palomar 13 to 26.0 degrees (15.45-deg trailing Gaia DR4 RRab 2654128749129869440 with 0/250 rotated-orbit hits [p = 0.0040; Laplace/Jeffreys 2*dlnL = +9.06/+10.44] + 10.55-deg leading 6D RVS 2827193494250683136, pre-registered standard-tube strictly-new Joint dBIC = +15.80), alongside calibrated field-halo sibling nulls."
claim_type: discovery
hunt: gaia-stellar-common-origins
kind: stellar-stream
status: confirmed
moving: false
known_host: true
coords:
  ra_deg: 229.352
  dec_deg: -21.010
  epoch_mjd: 57935.0
identifiers:
  - "NGC 5897"
  - "Gaia DR4 6254384707050608256"
  - "Gaia DR4 6232486004537682688"
  - "Gaia DR4 6272518982385825792"
  - "Palomar 13"
  - "Gaia DR4 2654128749129869440"
  - "Gaia DR4 2827193494250683136"
discovered_date: "2026-12-29"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "Globular star clusters"
  - "Tidal tails"
  - "Stellar streams"
  - "Milky Way stellar halo"
  - "RR Lyrae variable stars"
reported_to: "not yet"
credit:
  observed_by: "ESA Gaia DR4 (GaiaSource, GaiaSourceWithRv, ApRvs, ApChem, VariRrlyrae), SpecCLIP Metal-Poor Halo RGB Catalog"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  release: "ESA Gaia DR4 (VOParquet), SpecCLIP Distant Halo RGB Catalog (arXiv:2612.41003)"
  usage_rules: "Public archival astronomical survey releases; compact frozen proof tables and standalone pure-stdlib verification script attached."
viewer: figure
images:
  figure: "findings/assets/ngc5897-pal13-outer-halo-gc-tails/figure.webp"
  figure_caption: "NGC 5897 20.1-deg bilateral 6D stream and Palomar 13 26.0-deg outer anchors with rotated-orbit null distributions."
summary_rows:
  - label: "NGC 5897 Bilateral Stream"
    value: "6 RGBs (3 6D RVS + 3 5D), 20.1 deg"
    dim: "Joint dBIC = +39.67 (Laplace +37.26); rot-orbit 1/250 6D & 1/250 5D (Fisher p < 1e-4)"
  - label: "Palomar 13 Outer Anchors"
    value: "2 NEW anchors (26.0 deg end-to-end)"
    dim: "Trailing RRab 15.45 deg (0/250 rot; Jeffreys 2*dlnL=+10.4) + leading 6D RVS; std-tube dBIC = +15.80"
  - label: "Global 37-GC Excess"
    value: "11 vs 1.91 +/- 1.36 (+6.7 sigma)"
    dim: "G > 15.5, d > 10 kpc; 0/500 shuffled halos (p = 0.0020); NGC 5466 & 1851 recovered"
  - label: "Field Sibling Nulls"
    value: "UMP p=0.538; VMP p=0.653; ApChem p=0.214"
    dim: "N=250 azimuthal-precession null isolates LMS-1/Wukong plane spike; 0 NSS/astrometric flags"
known_check:
  date: "2026-12-29"
  sources:
    - "Shipp et al. (2020, AJ 160, 244), Abbas et al. (2021, ApJ 914, 123 / arXiv:2106.00702), DELVE DR2 (arXiv:2507.11629)"
    - "galstreams (Mateu 2023), CCATS (arXiv:2612.39517), Skydex claims ledger, VizieR, Zenodo, arXiv, CDS Sesame SIMBAD"
  result: "Zero galstreams tracks, zero Skydex hits, and zero prior stream/GC associations for all six NGC 5897 stars and the two outer Palomar 13 anchors. On NGC 5897, both Abbas et al. (2021) and DELVE DR2 (arXiv:2507.11629) have 0 star overlap with our G > 15.5 bilateral 20.1-deg extension (DELVE DR2 reported only a compact photometric extra-tidal envelope with zero spectroscopic 6D matches). On Palomar 13, direct cross-check against Shipp et al. (2020) and Abbas et al. (2021, Table 2: 4 escaped RRLs comprising the 3 Shipp+2020 stars plus one at 345.559, +13.961) confirms 0 overlap with our two new outer anchors; trailing RRab 2654128749129869440 appears only in field RRL catalogs (ZTF/Stripe 82: Watkins+ 2009, Sesar+ 2010, Ngeow+ 2017) with no Palomar 13 association. Three inner Palomar 13 RRab stars recovered by our pipeline (2815432636842520960, 2712246494232725120, 2705495870795198464) are credited to Shipp+2020 as prior-art recoveries, not claimed as new."
reproduce:
  command: "python3 -I findings/code/ngc5897-pal13-outer-halo-gc-tails/reproduce.py"
  files:
    - path: "findings/code/ngc5897-pal13-outer-halo-gc-tails/reproduce.py"
      label: "Standalone pure-stdlib offline verifier recomputing bilateral spans, NGC 5897 Poisson/Laplace dBICs, and Palomar 13 N_rot=250 Laplace/Jeffreys and standard-tube dBICs"
    - path: "findings/code/ngc5897-pal13-outer-halo-gc-tails/ngc5897_bilateral_members.csv"
      label: "Frozen table of the 6 faint (G > 15.5) NGC 5897 bilateral stream giants (3 6D Gaia DR4 RVS + 3 withheld-5D)"
    - path: "findings/code/ngc5897-pal13-outer-halo-gc-tails/pal13_outer_anchors.csv"
      label: "Frozen table of the 2 strictly new Palomar 13 outer anchors and 3 credited Shipp+2020 RRab recoveries"
    - path: "findings/code/ngc5897-pal13-outer-halo-gc-tails/proof_summary.json"
      label: "Integrity-sealed summary of N=500 global shuffled-halo nulls, N=250 rotated-orbit bounds, and field-halo sibling nulls"
  data_inputs: "ESA Gaia DR4 (GaiaSource, GaiaSourceWithRv, ApRvs, ApChem, VariRrlyrae); SpecCLIP Metal-Poor Halo RGB Catalog (arXiv:2612.41003)"
---

## What is claimed

We execute a faint (`G > 15.5`, disjoint from bright APOGEE/GALAH escaper searches), outer-halo (`d > 10 kpc`) 6D orbital-tube census across **37 primary non-Sagittarius globular clusters** plus whole-sky Gaia DR4 `VariRrlyrae` and `ApRvs x ApChem` field-halo sibling searches. We report: (1) a **new `20.1 deg` bilateral extra-tidal stream around NGC 5897** (`3` Gaia DR4 RVS giants + `3` independent withheld-5D giants, Joint `dBIC = +39.67`, Laplace `+37.26`, `0` star overlap with Abbas+2021 or DELVE DR2), (2) **two strictly new bilateral outer anchors extending Palomar 13 to `26.0 deg`** (`+6.5 deg` south and `+3.2 deg` north of Shipp et al. 2020 and disjoint from Abbas et al. 2021 Table 2, pre-registered standard-tube strictly-new Joint `dBIC = +15.80`), and (3) calibrated field-halo nulls for uncatalogued dissolved clusters outside known macro-structures.

## Data and method

We integrate `+/-500 Myr` orbits for `37` outer-halo GCs in the analytical Gala Milky Way potential (`v_c(8.12 kpc) = 231.5 km/s`) and check potential sensitivity across `MWPotential2014` (`v_c = 220 km/s`) and a heavy McMillan-like halo (`v_c = 239 km/s`). Unmasked SpecCLIP `G > 15.5` giants (`52,872` 6D stars; `535,869` withheld 5D stars) and halo-GC-calibrated Gaia DR4 `VariRrlyrae` are matched in observable space (`ang_track`, `dv_pm`, `drv`, `rel_d`, `[Fe/H]`), calibrated against `N = 500` radial-shell shuffled halos and `N = 250` azimuthally rotated GC orbits against the real unshuffled halo. For zero-hit (`0/250`) rotated-orbit nulls, background rates are bounded honestly by `N_rot = 250` Laplace (`1/251 = 0.0040`) and Jeffreys (`0.5/251 = 0.0020`) priors without arbitrary sub-resolution floors. All candidates are vetted for `parallax - tentative_parallax_bias` consistency, empirical core RGB CMD alignment, and all 15 Gaia DR4 non-single-star tables.

## Measurements and model comparison

- **Global 37-GC Excess & Positive Controls:** Across all 37 primary GCs, faint extra-tidal matches show `11` vs `1.91 +/- 1.36` (`0/500`, `p = 0.0020`, `+6.7 sigma`, `1.5 deg` tube) and `16` vs `3.41 +/- 1.83` (`+6.9 sigma`, `2.5 deg` tube), while blindly recovering known stream members of `NGC 5466` (`3` 6D + `2` 5D) and `NGC 1851`.
- **NGC 5897 (`d = 12.55 kpc`, `[Fe/H] = -2.01`, zero `galstreams` track):** Three faint 6D Gaia DR4 RVS giants (`6254384707050608256`, `6232486004537682688`, `6272518982385825792`; `G = 16.00-16.35`, `29-51` RVS transits, `sep = 2.70-13.75 deg`, `|drv| = 0.5-7.3 km/s`, `dv_pm = 8.7-11.4 km/s`) yield `6D dBIC = +32.63` (`1/250` rotated-orbit hit, `lam = 0.004`; conservative Laplace `1.5/251` gives `+30.22`; pure held-out RV `dBIC = +16.02`). Three independent withheld-5D giants (`6241755510333817344`, `6231566988911487872`, `6272233732134586496`; `sep = 2.19-11.75 deg`, `1/250` rotated orbits, `dBIC = +7.04`) independently confirm both leading and trailing tails across `20.1 deg` (Joint `dBIC = +39.67`, Laplace `+37.26`, Fisher `p < 1e-4`), tracking the steep `pmra` (`-6.34` to `-3.95 mas/yr`) and RV (`+101` to `+75 km/s`) gradients with `0` star overlap against Abbas+2021 or DELVE DR2 (`arXiv:2507.11629`).
- **Palomar 13 (`d = 23.47 kpc`, `[Fe/H] = -1.64`):** Beyond three recovered Shipp+2020 RRab stars (and disjoint from Abbas+2021 Table 2's 4 RRL escapers), two strictly new outer anchors lock onto the orbit across all three Milky Way potentials: trailing RRab `2654128749129869440` (`sep = 15.45 deg`, `d = 18.25` vs `18.39 kpc` [`0.8%`], `dv_pm = 4.2 km/s`, `0/250` rotated orbits, `p = 0.0040`; honest `N_rot = 250` single-star `2*dlnL = +9.06` Laplace / `+10.44` Jeffreys, `dAIC = +7.06 / +8.44`) and leading 6D RVS giant `2827193494250683136` (`sep = 10.55 deg`, `drv = +9.5 km/s`, `2/250` pre-registered standard-tube rotated orbits, `p = 0.0120`). Combining both strictly new anchors in the pre-registered standard tube (`lam_std = 2/250 + 1/251 = 0.0120`) yields Joint `dBIC = +15.80`.
- **Field-Halo Sibling Nulls & Tier-B Support:** Under `N = 250` azimuthal-precession nulls, naive `+9.4 sigma` high-`|L|` pair clustering resolves completely into the unmasked `LMS-1/Wukong` orbital plane (`462/849` stars); field-halo UMP (`p = 0.538`), VMP (`p = 0.653`), and Gaia DR4 `ApRvs x ApChem` (`N = 200`, `1` vs `0.22`, `p = 0.214`) searches yield calibrated nulls. One ultra-distant `38 kpc` NGC 5694 6D escaper (`6271711704629361280`) plus a leading RRab (`Joint dBIC = +4.95`) remain a Tier-B candidate.

## Confidence and limitations

All eight claimed stars (`6` NGC 5897 + `2` Palomar 13) have `0` Gaia DR4 NSS flags, `RUWE = 0.965-1.037`, and `|plx_z| <= 1.68 sigma` after `tentative_parallax_bias` correction. A candidate trailing NGC 5897 RRab (`4131311621635786752`, `sep = 17.45 deg`) failed the rotated-orbit null (`p = 0.566`, heavy bulge `A_G = 1.85 mag`) and was excluded. NGC 5897's far-leading star (`6272518982385825792`) remains consistent across `v_c = 220-239 km/s` (`drv = -15.8` to `+8.8 km/s`) but drifts to `2.1 sigma` in an extreme light `v_c = 211.5 km/s` halo.

## Reproduce

```bash
python3 -I findings/code/ngc5897-pal13-outer-halo-gc-tails/reproduce.py
```

## Corrections

Initial submission (2026-12-29).
