---
id: xmm-galactic-plane-optical-dark-fast-xray-transients
name: "Five Optical-Dark Fast X-Ray Transients from the 2015–2026 XMM-Newton Galactic-Plane Archive"
batch_count: 5
short_description: "Five fast X-ray transients in 2015-2026 XMM-Newton Galactic-plane data, led by an empty-field extragalactic candidate"
claim: "I report five previously unpublished, coincident EPIC-pn and EPIC-MOS fast X-ray transient candidates (T90 = 1.7–3.4 ks) found in 2015–2026 XMM-Newton Galactic-plane observations (|b| <= 15 deg), including two uncataloged post-5XMM-DR15 bursts and one empty-field extragalactic candidate (5XMM J152304.6-443741, Gamma = 1.90, >360x dynamic range)."
claim_type: new discovery
status: reported
kind: transient
uat:
  - X-ray transient sources
  - X-ray bursts
  - X-ray binary stars
  - Compact objects
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-29"
viewer: figure
images:
  figure: findings/assets/xmm-galactic-plane-optical-dark-fast-xray-transients/figure.webp
  figure_caption: "Lead candidate 5XMM J152304.6-443741 light curve and spectrum (left); all five vetted transients in NH-Gamma and dynamic range (right)."
  crosshair: true
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 230.76920
  dec_deg: -44.62796
identifiers:
  - "5XMM J152304.6-443741"
  - "4XMM J152304.6-443740"
  - "5XMM J174803.2-292356"
  - "4XMM J174803.3-292356"
  - "5XMM J172712.3-335148"
  - "4XMM J172712.2-335148"
summary_rows:
  - label: "vetted candidates"
    value: "5 coincident pn+MOS fast X-ray transients"
    dim: "2 uncataloged post-5XMM-DR15 bursts; 4 further sources dropped during counterpart vetting"
  - label: "lead extragalactic candidate"
    value: "5XMM J152304.6-443741 (ObsID 0904410401)"
    dim: "empty to DECaPS2 r > 23.46 AB and VHS Ks > 18.12 Vega inside r99 = 2.0 arcsec"
  - label: "lead burst spectrum"
    value: "Gamma = 1.90 (1.74–2.08), NH = 0.62e22 cm-2"
    dim: "power law beats blackbody by dW = +58.2 (7.6 sigma); excess over Galactic NH = 0.22e22"
  - label: "dynamic ranges"
    value: ">26x to >360x (0.5–10 keV)"
    dim: "measured against 2000–2026 XMM-Newton, Chandra, Swift-XRT, and 1eRASS upper limits"
  - label: "coincident timing"
    value: "T90 = 1,745–3,356 s"
    dim: "all 5 detected independently in EPIC-pn (6.6–30.7 sigma) and EPIC-MOS (6.4–30.4 sigma)"
reproduce:
  command: "python3 findings/code/xmm-galactic-plane-optical-dark-fast-xray-transients/verify.py"
  files:
    - path: findings/code/xmm-galactic-plane-optical-dark-fast-xray-transients/verify.py
      label: "Recomputes all quoted dynamic ranges, counts, and bounds from the CSV tables"
    - path: findings/code/xmm-galactic-plane-optical-dark-fast-xray-transients/candidates.csv
      label: "Coordinates, burst timing, RMF/ARF spectral fits, and optical/NIR limits for all 5 candidates"
    - path: findings/code/xmm-galactic-plane-optical-dark-fast-xray-transients/multiepoch_xray.csv
      label: "Complete 2000-2026 XMM-Newton, Chandra, Swift-XRT, and 1eRASS epochs and 3-sigma upper limits"
    - path: findings/code/xmm-galactic-plane-optical-dark-fast-xray-transients/excluded_candidates.csv
      label: "Four candidates excluded or held during counterpart vetting (YSOs, stellar flare, pre-cataloged BAT source)"
  repo: null
  data_inputs: "Public XMM-Newton EPIC event lists and PPS responses (1,449 Galactic-plane ObsIDs, 2015-2026), Chandra ACIS/HRC, Swift-XRT, 1eRASS, Gaia DR3/DR4, DECaPS2, Pan-STARRS, ESO VISTA VHS/VVV, 2MASS, GLIMPSE, CatWISE2020, and SPHEREx L2."
credit:
  observed_by: "ESA XMM-Newton, NASA Chandra X-ray Observatory, NASA Neil Gehrels Swift Observatory, eROSITA/eRASS1, DECaPS2, ESO VISTA, Spitzer/GLIMPSE, NASA SPHEREx"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "XMM-Newton EPIC (2015-2026 Galactic-plane archive)"
  release: "Public XSA/HEASARC PPS, 5XMM-DR15, Chandra CSC 2.1, Swift 2SXPS, 1eRASS, Gaia DR3/DR4"
  usage_rules: "All archival event lists, catalogs, and derived measurements are public observatory products."
known_check:
  date: "2026-12-29"
  sources:
    - "SIMBAD (simbad.idia.ac.za mirror, 60 arcsec cone)"
    - "NED (NEDTAP.objdir, 30 arcsec cone)"
    - "XMM-Newton 5XMM-DR15 (XSA TAP) and 4XMM-DR14"
    - "Chandra CSC 2.1, Gaia DR3/DR4, 2MASS, CatWISE2020, VVV DR2, GLIMPSE, SPICY, and AAVSO VSX (VizieR Harvard mirror)"
    - "arXiv, Crossref, Astronomer's Telegram, GCN Circulars, Transient Name Server, and existing Skydex entries"
  result: "Three sources appear as unstudied catalog entries in 4XMM-DR14/5XMM-DR15 and two (2024-2025 bursts) are uncataloged. None of the five have prior transient reports, identifications, or literature studies as of 2026-12-29."
reported_to: "not yet"
---

## Plain-language summary

Fast X-ray transients are brief, minutes-to-hours flashes of high-energy light produced by compact-object mergers, magnetars, or accreting dead stars. By searching 1,449 public XMM-Newton observations along the Milky Way plane (2015–2026) and rejecting stars and young stellar objects across optical and infrared surveys, I isolate five previously unpublished transient candidates, led by an empty-field extragalactic candidate (`5XMM J152304.6-443741`) that flared over 360 times above archival limits.

**Read this first.**

- **Only one candidate (`5XMM J152304.6-443741`) sits in a clean, empty optical and infrared field.** The four low-latitude Galactic-plane candidates (`|b| < 0.8 deg`) are optically dark (`r > 23.7` AB for three, `r = 21.28` for one), but crowded bulge and disk fields place faint near-infrared stars within `1.0–1.2 arcsec` (`P_chance = 0.04–0.51`).
- **Four further flares were dropped during vetting.** Deep SIMBAD and mid-infrared checks caught an embedded NGC 6334 Class II young stellar object (`4XMM J172207.4-353527`, `1.31 arcsec` from `SSTU J172207.50-353525.8`), a bright mid-infrared source beside a star-forming bubble (`4XMM J172515.3-370713`), a soft cooling stellar flare (`5XMM J162152.8-494708`), and a pre-cataloged Palermo Swift-BAT source (`2SXPS J171735.0-380249` / `3PBC J1717.5-3802`, held separately).

## Introduction

Serendipitous X-ray archives contain both extragalactic fast X-ray transients (`CDF-S XT1`-like bursts) and heavily obscured Galactic compact-object outbursts, yet Galactic-plane searches are heavily contaminated by coronal flares from M dwarfs and embedded young stellar objects (YSOs). Simultaneous EPIC-pn and EPIC-MOS detection paired with deep optical, near-infrared, and mid-infrared vetting can cleanly separate genuine compact and extragalactic transients from foreground stellar activity.

## Methods

I searched 1,449 public 2015–2026 XMM-Newton Galactic-plane observations (`|b| <= 15 deg`, `39.70 Ms` flare-screened EPIC-pn exposure) using unbinned Bayesian Blocks and a blind time-sliced peak finder requiring simultaneous EPIC-pn and EPIC-MOS detection above a local `45–95 arcsec` background annulus. Frozen selection cuts were calibrated prior to unblinding on 24 known Galactic transients (21/24 recovered), 222 synthetic bursts (207/222 recovered), and 3,222 real null controls including 515 M-dwarf flares (0/3,222 false positives). For surviving bursts, I fit `0.5–10 keV` joint EPIC-pn/MOS spectra through exact response matrices (`RMF/ARF`) with `tbabs` absorption and W-statistics, extracted `2000–2026` archival XMM-Newton, Chandra, Swift-XRT, and `1eRASS` upper limits, and vetted counterparts against Gaia DR3/DR4, DECaPS2, Pan-STARRS, ESO VISTA VHS/VVV, 2MASS, Spitzer/GLIMPSE, CatWISE2020, SPHEREx, SIMBAD, and NED.

## Results

Five previously unpublished fast X-ray transient candidates pass all X-ray, visual, and multi-wavelength checks (`T90 = 1,745–3,356 s`, dynamic ranges `>26x` to `>360x`):

| Designation (ObsID) | RA, Dec (deg) | `(l, b)` | `T90` (s) | `NH` (`10^22 cm-2`) | `Gamma` (90% CI) | Peak `F_obs` (`0.5-10 keV`) | Dynamic range | Optical / NIR |
|---|---|---|---:|---:|---:|---:|---:|---|
| `5XMM J152304.6-443741` (`0904410401`) | `230.76920, -44.62796` | `(329.32, +10.33)` | `2,552` | `0.62` | `1.90 (1.74-2.08)` | `2.50e-12` | `>360x` (XMM) | Empty (`r>23.46`, `Ks>18.12`) |
| `5XMM J174803.2-292356` (`0801680801`) | `267.01393, -29.39896` | `(359.88, -0.69)` | `3,356` | `3.02` | `1.77 (1.35-2.24)` | `7.23e-13` | `>58x` (Chandra) | `r>23.93`, bulge `Ks=13.90` at `1.1"` |
| `J184821.1-030357` (`0943750201`) | `282.08799, -3.06571` | `(29.85, -0.71)` | `2,141` | `0.60` | `0.97 (0.56-1.46)` | `7.93e-13` | `>80x` (XMM) | `r=21.28`, `[3.6]-[4.5]=+0.11` at `1.1"` |
| `5XMM J172712.3-335148` (`0916810301`) | `261.80108, -33.86338` | `(353.73, +0.66)` | `1,745` | `1.30` | `1.25 (0.65-1.94)` | `9.62e-13` | `>39x` (XMM) | `r>24.10`, faint `Ks=16.34` at `1.1"` |
| `J173704.1-310855` (`0944380101`) | `264.26719, -31.14854` | `(357.14, +0.40)` | `2,586` | `3.50` | `1.59 (0.50-3.02)` | `3.81e-13` | `>26x` (XMM) | `r>23.67`, bulge `Ks=14.91` at `1.0"` |

`5XMM J152304.6-443741` stands out as a clean `CDF-S XT1`-class extragalactic fast X-ray transient candidate at `b = +10.33 deg` (`A_V = 0.67` mag): it displays a fast-rise exponential-decay burst (`decay/rise = 7.9x`, `454` pn + `391` MOS net counts), a pure non-thermal power law (`Gamma = 1.90`) preferred over a blackbody by `dW = +58.2` (`7.6 sigma`) with excess absorption (`0.40e22 cm-2` above Galactic), zero detections in six other XMM-Newton exposures (`>360x`), and a completely empty `r99 = 2.0 arcsec` error circle (`FX/F_r > 344`, `FX/F_Ks > 48`). Among the four Galactic-plane candidates, `J184821.1-030357` (uncataloged in 5XMM-DR15) repeats an archival 2019 XMM-Newton detection (`4.9 sigma`), exhibits a hard `Gamma = 0.97` spectrum (`FX/F_r = 14.7`) with a non-YSO counterpart (`[3.6]-[4.5] = +0.11`), and matches an accreting compact binary or magnetic cataclysmic variable. `5XMM J174803.2-292356`, `5XMM J172712.3-335148` (absent 5 hours earlier), and uncataloged `J173704.1-310855` (`0` photons in two Chandra observations) are non-repeating obscured hard transients.

![Burst light curves, hardness evolution HR(t), and counterpart vetting for all five survivors and four excluded sources](findings/assets/xmm-galactic-plane-optical-dark-fast-xray-transients/diagnostic_panel.webp)

## Discussion

Barycentered `Z_2^2` timing searches (`0.2-5,000 s`) found no coherent pulsations in any burst. Four initially promising flares were excluded during final counterpart vetting (`excluded_candidates.csv`), highlighting that automated mid-infrared aperture photometry can oversubtract crowded star-forming regions like NGC 6334 (`4XMM J172207.4-353527`) and ATLASGAL clumps (`4XMM J172515.3-370713`). Deep 8 m-class optical/near-infrared imaging (`r ~ 26-27` AB) of `5XMM J152304.6-443741` to identify a faint host galaxy, alongside sub-arcsecond Chandra localization of the four Galactic-plane bursts, will decisively establish their physical origins.
