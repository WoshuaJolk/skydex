---
id: lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509
name: "PGC 058202 (I Zw 152) + PGC 028509 (KUG 0950+526)"
batch_count: 2
short_description: "Two uncataloged northern early-type galaxies with faint tidal shells and loops confirmed in Legacy, SDSS, and PS1"
claim: "Deep DESI Legacy Imaging Surveys DR9 g+r imaging combined with four-tier host subtraction and independent archival confirmation uncovers two previously uncataloged far-northern early-type tidal shell and umbrella-loop galaxies: lenticular PGC 058202 (I Zw 152, z = 0.03347) hosting an asymmetric closed West umbrella tidal loop (R = 52 arcsec / 35.9 kpc; flat plateau mu_38 = 25.55 to mu_48 = 25.68 mag/arcsec^2 vs opposite East 27.88 mag/arcsec^2, a 2.20 mag/arcsec^2 asymmetry; g - r = 0.77 matching host core 0.71; confirmed in raw SDSS r and Pan-STARRS1 r) with a spectroscopic SDSS DR16 starburst companion 74.3 arcsec (51.3 kpc) SE at z_spec = 0.03278 +/- 0.00001 (Delta v = -200 km/s), and pure elliptical PGC 028509 (KUG 0950+526, z = 0.03458; Dominguez Sanchez+2018 Pdisk = 0.00043, Mamon+2020 age = 9.1-11.2 Gyr) hosting a razor-sharp NW caustic shell (R = 35.0 arcsec / 24.5 kpc; plunging 1.75 mag/arcsec^2 in 4 arcsec from 25.54 to 27.29 mag/arcsec^2, slope 0.437 mag/arcsec^2 per arcsec, g - r = 0.82) plus a giant SE old-stellar tidal loop extending to ~55 arcsec (~39 kpc; flat shelf 26.43-26.53 mag/arcsec^2, g - r = 0.70, confirmed in raw SDSS r). Both features survive photutils free-isophote Ellipse (6.01 and 7.14 sigma), lopsided double-Sersic + m=1/m=4 (11.0 and 12.2 sigma), and smooth radial m=0..4 harmonic subtraction (7.5 and 8.5 sigma), show negligible Galactic cirrus (E(B-V) = 0.0092 and 0.0077; clean unWISE W3 12 um), and have zero prior tidal/shell matches across Skydex, unfiltered VizieR, and 15+ dedicated tidal catalogs; both remain candidates pending deep integral-field or long-slit debris kinematics."
claim_type: new discovery
kind: galaxy-tidal-feature
status: candidate
hunt: extragalactic-tidal-features
uat:
  - "Early-type galaxies"
  - "Galaxy mergers"
  - "Galaxy stellar halos"
  - "Tidal tails"
moving: false
known_host: true
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/cutout_pgc058202_gr.webp"
  cutout_label: "PGC 058202 (I Zw 152, S0, z=0.03347) | LS DR9 Deep g+r (West Umbrella Loop)"
  cutouts:
    - src: "findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/cutout_pgc058202_gr.webp"
      label: "PGC 058202 (I Zw 152, S0, z=0.03347) | LS DR9 Deep g+r (West Umbrella Loop)"
    - src: "findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/cutout_pgc058202_resid.webp"
      label: "PGC 058202 | Lopsided 2-Sersic+m1/m4 Residual (11.0 sigma, 2.20 mag/arcsec^2 W-vs-E asym)"
    - src: "findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/cutout_pgc028509_gr.webp"
      label: "PGC 028509 (KUG 0950+526, E, z=0.03458) | LS DR9 Deep g+r (NW Shell + 39 kpc SE Loop)"
    - src: "findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/cutout_pgc028509_resid.webp"
      label: "PGC 028509 | Lopsided 2-Sersic+m1/m4 Residual (12.2 sigma, NW cliff 0.437 mag/arcsec^2/\")"
  crosshair: false
  fov_arcsec: 180.3
  scale_label: '180" field (0.262"/px DESI Legacy Surveys DR9; N up, E left)'
  survey: auto
  figure: "findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/diagnostics.png"
  figure_caption: "Multi-survey confirmation and radial surface-brightness diagnostics for PGC 058202 (top) and PGC 028509 (bottom). Left to right: LS DR9 deep g+r (180 arcsec, N up, E left), lopsided 2-Sersic + m=1/m=4 residuals, independent SDSS r and Pan-STARRS1 r deep stamps, unWISE W3 12 um cirrus checks, and sector mu_r(R) profiles highlighting PGC 058202's 2.20 mag/arcsec^2 W-vs-E umbrella asymmetry and PGC 028509's 0.437 mag/arcsec^2/arcsec NW caustic cliff plus 39 kpc SE shelf."
coords:
  ra_deg: 246.93822
  dec_deg: 38.40680
identifiers:
  - "PGC 058202"
  - "I Zw 152"
  - "CGCG 196-069"
  - "MCG +06-36-043"
  - "2MASX J16274521+3824248"
  - "PGC 028509"
  - "KUG 0950+526"
  - "CGCG 265-046"
  - "MCG +09-16-057"
  - "2MASX J09533526+5224516"
summary_rows:
  - label: "PGC 058202 (I Zw 152)"
    value: "W umbrella loop (35.9 kpc, 2.20 mag/arcsec^2 asym)"
    dim: "mu_38=25.55 to mu_48=25.68 vs E 27.88; (g-r)=0.77; LS DR9 + SDSS r + PS1 r"
  - label: "PGC 058202 companion"
    value: 'SDSS DR16 starburst 74.3" (51.3 kpc) SE'
    dim: "z_spec=0.03278+/-0.00001 (Delta v=-200 km/s), g=17.85, r=17.74"
  - label: "PGC 028509 (KUG 0950+526)"
    value: 'NW caustic cliff (0.437 mag/arcsec^2/") + 39 kpc SE loop'
    dim: 'R=35.0" (24.5 kpc): 25.54 to 27.29 in 4"; SE shelf 26.43-26.53; LS DR9 + SDSS r'
  - label: "4-tier residual survival"
    value: "Free-iso 6.01 / 7.14 sig; Lop 2S 11.0 / 12.2 sig"
    dim: "Smooth m=0..4 7.5 / 8.5 sig; E(B-V)=0.0092 / 0.0077; clean unWISE W3 12 um"
  - label: "Gate 1 + Gate 2 novelty"
    value: "0 hits across Skydex, VizieR, and 15+ tidal catalogs"
    dim: "Missed by GZ2 (93.6%/94.6% not odd), GZ-DESI (MNo=0.66/0.44), and Nair+2010"
reproduce:
  command: "python3 findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/verify_tidal_shells.py"
  files:
    - path: findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/verify_tidal_shells.py
      label: "Standalone pure-stdlib verification of umbrella asymmetry, NW caustic slope, companion kinematics, multi-model survival, chart CSV consistency, and novelty receipts"
    - path: findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/tidal_shells_summary.csv
      label: "Complete verified photometric, multi-model residual, cirrus, host, and spectroscopic companion metrics for PGC 058202 and PGC 028509"
    - path: findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/radial_sb_profiles_full.csv
      label: "All eight azimuthal sector r-band surface-brightness and (g-r) radial profiles (r = 10 to 60 arcsec) measured from raw LS DR9 FITS cubes"
    - path: findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/radial_sb_profiles.csv
      label: "Chart-backing CSV of flagship sector radial surface-brightness profiles for both galaxies"
    - path: findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/novelty_receipts.csv
      label: "Gate 1 (Skydex, unfiltered VizieR, GZ/morphology catalogs) and Gate 2 (15+ dedicated tidal catalogs) zero-hit audit receipts"
  repo: null
  data_inputs: "Public DESI Legacy Imaging Surveys DR9 g, r, z FITS cutouts (0.262 arcsec/pix), SDSS r-band FITS and DR16 spectroscopy (VizieR V/154/sdss16), Pan-STARRS1 r-band imaging, unWISE W3 12 um FITS cutouts, and IRSA SFD/SandF dust extinction."
credit:
  observed_by: "DESI Legacy Imaging Surveys (DR9 BASS/MzLS); Sloan Digital Sky Survey (SDSS DR16); Pan-STARRS1; WISE / unWISE"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "DESI Legacy Imaging Surveys DR9, SDSS DR16, Pan-STARRS1, unWISE W3"
  release: "Public LS DR9, SDSS DR16, PS1 DR2, and unWISE archival cutouts and spectra"
  usage_rules: "All imaging and spectroscopic products are public archival releases with no proprietary data."
known_check:
  date: "2026-12-29"
  sources:
    - "Skydex local index (5,932 markdown files, 120 arcsec cone + cross-IDs) and 300 live GitHub PRs"
    - "Unfiltered VizieR 15 arcsec and 30 arcsec cone searches plus 2022-2026 journal sweep (VII/*, J/A+A/*, J/ApJ/*, J/ApJS/*, J/MNRAS/*, J/AJ/*)"
    - "Galaxy Zoo 1 (Lintott+2011), Galaxy Zoo 2 (Willett+2013), Galaxy Zoo DESI (Walmsley+2023), Nair & Abraham (2010), Dominguez Sanchez et al. (2018), and Mamon et al. (2020)"
    - "15+ dedicated tidal/shell catalogs: Malin & Carter (1983), Atkinson et al. (2013), Kaviraj (2010), Kaviraj et al. (2010, 2011), Miskolczi et al. (2011), Darg et al. (2010), Duc et al. (2015), Morales et al. (2018), Hood et al. (2018), Kado-Fong et al. (2018), Bilek et al. (2020), Sola et al. (2022, 2025 STRRINGS), Martinez-Delgado et al. (2023), Miro-Carretero et al. (2024), Desmons et al. (2024), and Gordon et al. (2024)"
  result: "Zero prior tidal-shell, stream, umbrella, or merger-debris reports for either PGC 058202 or PGC 028509 across Skydex (5,932 md files + 300 PRs), unfiltered VizieR, and all 15+ dedicated tidal catalogs. Both hosts were explicitly missed by SDSS and Legacy Survey morphology/merger classifiers (PGC 058202: GZ2 93.6% not odd, GZ-DESI MNo=0.66/MM=0.03; PGC 028509: Nair+2010 TT=-5/Int=0, GZ2 94.6% not odd, Dominguez Sanchez+2018 Pmerg=0.104, GZ-DESI MNo=0.44/MM=0.02)."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/radial_sb_profiles.csv", "x": "radius_arcsec", "line": ["mu_r_mag_arcsec2"], "by": "profile"}
    mode: "scatter"
    x_label: "Radius (arcsec)"
    y_label: "r-band surface brightness (mag/arcsec^2)"
    invert_y: true
    highlight_x: [33.0, 48.0]
    series:
      - label: "PGC 058202 West umbrella loop"
        style: line
        points:
          [[11, 22.6], [13, 23], [15, 23.31], [17, 23.51], [19, 23.74], [21, 24.02], [23, 24.43], [25, 24.75],
           [27, 24.98], [29, 25.17], [31, 25.11], [33, 25.26], [35, 25.45], [37, 25.55], [39, 25.71], [41, 25.55],
           [43, 25.74], [45, 25.73], [47, 25.68], [49, 25.93], [51, 26.03], [53, 26.1], [55, 26.11], [57, 26.21]]
      - label: "PGC 058202 East opposite side"
        style: line
        points:
          [[11, 22.43], [13, 22.79], [15, 23.11], [17, 23.46], [19, 23.75], [21, 23.92], [23, 24.16], [25, 24.53],
           [27, 24.65], [29, 24.99], [31, 25.05], [33, 25.25], [37, 25.63], [39, 26.07], [41, 26.25], [43, 26.38],
           [45, 26.84], [47, 27.88], [49, 27.53], [51, 28.26], [53, 27.64], [55, 27.56], [57, 28.22]]
      - label: "PGC 028509 NW caustic shell"
        style: line
        points:
          [[11, 22.72], [13, 23], [15, 23.32], [17, 23.56], [19, 23.76], [21, 24.02], [23, 24.26], [25, 24.39],
           [27, 24.5], [29, 24.66], [31, 24.93], [33, 25.54], [35, 26.36], [37, 27.29], [39, 27.4], [41, 27.18],
           [43, 27.34], [45, 27.38], [47, 27.4], [49, 26.97], [51, 27.73], [53, 27.45], [55, 27.83], [57, 27.65]]
      - label: "PGC 028509 SE giant tidal loop"
        style: line
        points:
          [[11, 22.67], [13, 23.09], [15, 23.54], [17, 23.88], [19, 24.1], [21, 24.41], [23, 24.63], [25, 24.93],
           [27, 25.2], [29, 25.5], [31, 25.86], [33, 25.93], [35, 26.26], [37, 26.43], [39, 26.85], [41, 26.62],
           [43, 26.78], [45, 26.44], [47, 26.53], [49, 26.68], [51, 26.62], [53, 26.63], [55, 26.44], [57, 26.48]]
---

## Plain-language summary

Two quiet early-type galaxies in the northern sky preserve giant, faint loops and sharp-edged shells of old stars torn from smaller galaxies during past minor mergers. Independent archival images from three sky surveys confirm both structures, while infrared dust maps and multi-harmonic light-profile subtraction rule out Milky Way cirrus and smooth outer disks.

## Introduction

Low-surface-brightness shells and umbrella loops around nearby early-type galaxies (`mu_r ~ 25.5-27.5 mag/arcsec^2`) record minor-merger accretion histories and constrain host dark-matter halo potentials. Above `Dec > +32 deg`, deep BASS/MzLS imaging from DESI Legacy Surveys DR9 reaches surface brightnesses far fainter than classic SDSS classifications while sitting largely outside southern DECam and `z <= 0.02` STRRINGS catalogs.

## Methods

We analyzed `180" x 180"` (`0.262"/px`) DESI Legacy Surveys DR9 `g, r, z` FITS cubes, raw SDSS `r` frames, Pan-STARRS1 `r` cutouts, and unWISE W3 (`12 um`) maps for far-northern early-type hosts (`|b| > 43 deg`, `E(B-V) < 0.01`). Compact sources outside `r = 18"` were masked via unsharp-masked filtering, and each host was subtracted using four models of increasing flexibility: rigid 1-Sersic, lopsided 2-Sersic with free outer centroid plus `m=1/m=4` harmonics, smooth log-radial `m=0..4` splines, and `photutils` free-center/PA/ellipticity `Ellipse` isophotes. Azimuthal sector median profiles (`2"` bins, `60-65 deg` wedges) directly test outer-ring symmetry and radial caustic slopes (`d mu_r / dR` over `4"`). Three additional northern early-type candidates from the initial scan were excluded after multi-harmonic subtraction and unfiltered VizieR audits revealed a barred/oval disk impostor and two prior catalog classifications.

## Results

![Multi-survey confirmation and radial surface-brightness profiles for PGC 058202 and PGC 028509](findings/assets/lsdr9-northern-etg-tidal-shells-pgc058202-pgc028509/diagnostics.png)

| Host (Aliases) | Type, `z` | RA, Dec (deg) | Key Tidal Structure & SB Profile | 4-Tier Survival (`15"-65"`) | `(g-r)` Feat/Host | Multi-Survey & Cirrus |
|---|---|---|---|---|---|---|
| **PGC 058202** (`I Zw 152`, `CGCG 196-069`) | S0, `0.03347` | `246.93822, +38.40680` | West closed umbrella loop (`52"`, `35.9 kpc`): `mu_38=25.55` to `mu_48=25.68` vs East `27.88` (`2.20 mag/arcsec^2` asym) | Rigid `16.5`, Lop-2S `11.0` (`surv=0.67`), `m=0..4` `7.5`, Free-iso `6.01` (`5.64` outer) | `0.77` / `0.71` | LS DR9 + SDSS `r` + PS1 `r`; `E(B-V)=0.0092`, clean W3 |
| **PGC 028509** (`KUG 0950+526`, `CGCG 265-046`) | E, `0.03458` | `148.39710, +52.41432` | NW caustic cliff (`R=35.0"`, `24.5 kpc`: `25.54 -> 27.29` in `4"`, `0.437 mag/arcsec^2/"`) + SE shelf `26.43-26.53` to `~55"` (`~39 kpc`) | Rigid `15.9`, Lop-2S `12.2` (`surv=0.56`), `m=0..4` `8.5`, Free-iso `7.14` (twist `4.6 deg`) | NW `0.82`, SE `0.70` / `0.74` | LS DR9 + SDSS `r`; `E(B-V)=0.0077`, clean W3 |

**PGC 058202 (`I Zw 152`):** Raw LS DR9 `g+r`, raw SDSS `r`, and Pan-STARRS1 `r` independently confirm an asymmetric closed tidal loop reaching `52"` (`35.9 kpc`) west of this S0 host (`l=61.34 deg, b=+43.82 deg`, `E(B-V)=0.0092`, clean unWISE W3). At `R=37"-48"` (audit checkpoints `mu_38` to `mu_48`), the West loop holds a flat bright plateau (`25.55` to `25.68 mag/arcsec^2`, hollow interior) while the opposite East drops to `27.88 mag/arcsec^2`, a `2.20 mag/arcsec^2` West-vs-East asymmetry (North/South controls `27.99 / 29.65`) that rules out a symmetric S0 outer ring. Debris color `(g-r)=0.77` matches the host core (`0.71`), and residuals survive free-isophote `Ellipse` (`6.01 sigma` at `16"-62"`, `5.64 sigma` at `32"-62"`), lopsided 2-Sersic + `m=1/m=4` (`11.0 sigma`, `surv=0.67`), and smooth `m=0..4` harmonics (`7.5 sigma`). SDSS DR16 (`V/154/sdss16`) confirms a physical blue starburst companion `74.3"` (`51.3 kpc`) SE at `(246.9571, +38.392423)` (`g=17.85`, `r=17.74`, `z_spec=0.03278 +/- 0.00001`, `Delta v = -200 km/s`).

**PGC 028509 (`KUG 0950+526`):** Archival SDSS catalogs confirm a pure old elliptical (`Dominguez Sanchez+2018 Pdisk=0.00043, Pmerg=0.104`; `Mamon+2020` ages `9.1-11.2 Gyr`, `f0-1=0.00`) at `l=163.06 deg, b=+48.48 deg` (`E(B-V)=0.0077`, clean W3). Raw LS DR9 `g+r` and raw SDSS `r` reveal knot-free red debris: a sharp NW caustic shell (`g-r=0.82`) plunging `1.75 mag/arcsec^2` in `4"` at `R=35.0"` (`24.5 kpc`, `25.54` to `27.29 mag/arcsec^2`, slope `0.437 mag/arcsec^2/"`) plus a giant SE loop (`g-r=0.70`, host core `0.74`) holding a flat `26.43-26.53 mag/arcsec^2` shelf out to `~55"` (`~39 kpc`) opposite a sky-dark NW halo (`27.40`). Both survive free-isophote `Ellipse` (`7.14 sigma`, PA twist `4.6 deg`), lopsided 2-Sersic + `m=1/m=4` (`12.2 sigma`), and smooth `m=0..4` (`8.5 sigma`).

## Discussion

Both targets clear Gate 1 and Gate 2 audits with zero prior tidal/shell hits across Skydex (`5,932` files + `300` live PRs), unfiltered VizieR (`15"/30"` + 2022-2026 journal sweep), and 15+ dedicated tidal catalogs (Malin & Carter 1983 through Gordon+2024 and Sola+2025 STRRINGS), missed by GZ2 (`93.6%/94.6%` not odd), GZ-DESI (`MNo=0.66/0.44`), and Nair+2010 (`TT=-5/Int=0`). Both remain candidates pending deep optical spectroscopy to test radial-orbit caustic versus rotational kinematics and verify whether `PGC 058202`'s SE starburst companion is dynamically linked to the umbrella loop.
