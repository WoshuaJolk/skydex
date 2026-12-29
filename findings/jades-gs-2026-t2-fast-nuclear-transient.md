---
id: jades-gs-2026-t2-fast-nuclear-transient
name: "JADES-GS-2026-T2: Fast Near-Nuclear Infrared Transient in GOODS-S (GO 12577 JETS)"
short_description: "Fast near-nuclear JWST transient in GOODS-S fading >2.64 mag in 45.8 d (GO 12577 JETS)"
claim: "Archival public-data characterization of JADES-GS-2026-T2 (RA 53.188671 deg, Dec -27.812552 deg, GOODS-S), a fast near-nuclear transient of uncertain origin detected across six SW+LW JWST NIRCam bands (F115W-F444W, F200W PSF S/N = 26.5, empirical aperture S/N = 9.8) in public JWST GO 12577 JETS exposures (PI Eiichi Egami) on 2026-10-09/10 after a quiet 2022-2026 baseline (GO 1180, 6541, 8060, 5324), then fading cleanly back to baseline by 2026-11-24 (>2.64 mag PSF / >1.92 mag aperture in F200W over 45.83 d observed frame). Offset 28-46 mas from the host centroid (JADES DR2 103607 at 7.5 mas, z_phot = 2.47 giving 13.2 d rest-frame; CANDELS J033245.27-274844.9, z_phot = 1.855 giving 16.1 d rest-frame; JADES DR3 spectrum 10989 unsuccessful flag E), nuclear AGN variability remains a competing explanation alongside a fast-evolving supernova or tidal disruption event; first discovery is not claimed over potential internal JETS survey detections."
claim_type: archival characterization
kind: transient
uat:
  - Transient sources
  - Active galactic nuclei
  - Supernovae
  - James Webb Space Telescope
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/jades-gs-2026-t2-fast-nuclear-transient/f200w_2025_10_06_baseline.webp"
      label: "JWST GO 8060 F200W · 2025-10-06 baseline (host only)"
    - src: "findings/assets/jades-gs-2026-t2-fast-nuclear-transient/f200w_2026_10_09_outburst.webp"
      label: "JWST GO 12577 JETS F200W · 2026-10-09 outburst (+33 nJy, 26.5s PSF)"
    - src: "findings/assets/jades-gs-2026-t2-fast-nuclear-transient/f200w_2026_11_24_postfade.webp"
      label: "JWST GO 12577 JETS F200W · 2026-11-24 post-fade (+45.83 d, back to baseline)"
  crosshair: true
  fov_arcsec: 3.0
  scale_label: '3.0" (N up, E left)'
  figure: "findings/assets/jades-gs-2026-t2-fast-nuclear-transient/jades_gs_2026_t2_diagnostic.png"
  figure_caption: "Six-band JWST NIRCam outburst and difference stamps (F115W-F444W), 2022-2026 multi-epoch aperture light curve, and outburst difference SED for JADES-GS-2026-T2 from public JWST GO 12577 JETS observations (PI Eiichi Egami) and GO 8060 / 1180 / 5324 / 6541 comparison imaging. The flare fades cleanly by >2.64 mag PSF / >1.92 mag aperture in F200W over 45.83 d (13.2 d rest-frame at JADES DR2 103607 z_phot = 2.47; 16.1 d at CANDELS z_phot = 1.855) at 28-46 mas host offset, leaving nuclear AGN variability, fast-evolving SN, and TDE interpretations open."
coords:
  ra_deg: 53.188671
  dec_deg: -27.812552
  epoch_mjd: 61322.961
identifiers:
  - "JADES-GS-2026-T2"
  - "JADES DR2 103607"
  - "JADES DR3 10989"
  - "CANDELS J033245.27-274844.9"
summary_rows:
  - label: "Outburst (6 bands)"
    value: "2026-10-09/10 (F115W-F444W)"
    dim: "F200W +0.033 uJy (27.59 AB, 26.5s PSF / 9.8s emp ap)"
  - label: "45.83 d Fade"
    value: ">2.64 mag PSF / >1.92 mag ap"
    dim: "Back to baseline on 2026-11-24 (F200W residual -0.8s)"
  - label: "Host & Redshift"
    value: "JADES DR2 103607 (z_phot=2.47)"
    dim: "7.5 mas away (13.2 d rest); CANDELS z_phot=1.855 (16.1 d); DR3 10989 flag E"
  - label: "Host Offset"
    value: "28-46 mas (0.23-0.40 kpc)"
    dim: "Near-nuclear; AGN flare vs fast SN/TDE unresolved"
  - label: "Data Credit"
    value: "JWST GO 12577 JETS (PI E. Egami)"
    dim: "Archival public-data note; comparison GO 8060, 1180, 5324, 6541"
reproduce:
  command: "python3 findings/code/jades-gs-2026-t2-fast-nuclear-transient/verify_jades_gs_2026_t2.py"
  files:
    - path: "findings/code/jades-gs-2026-t2-fast-nuclear-transient/verify_jades_gs_2026_t2.py"
      label: "Pure-stdlib verification of 6-band outburst, 45.83 d fade bounds, and dual-redshift timescales"
    - path: "findings/code/jades-gs-2026-t2-fast-nuclear-transient/lightcurve_chart.csv"
      label: "Clustered 4-band (F150W, F200W, F277W, F356W) 2022-2026 light curve plotted in viewer"
    - path: "findings/code/jades-gs-2026-t2-fast-nuclear-transient/jades_gs_2026_t2_lightcurve.csv"
      label: "Full 49-measurement 6-band multi-epoch aperture light curve (GO 1180, 6541, 8060, 12577)"
    - path: "findings/code/jades-gs-2026-t2-fast-nuclear-transient/jades_gs_2026_t2_sixband_sed.csv"
      label: "Six-band Oct 9-10, 2026 PSF difference photometry and host offsets"
    - path: "findings/code/jades-gs-2026-t2-fast-nuclear-transient/jades_gs_2026_t2_epoch_diffs.csv"
      label: "Matched-epoch difference photometry for outburst, direct fade, baseline return, and GO 5324 checks"
  repo: null
  data_inputs: "Public STScI MAST JWST NIRCam Level-3 _i2d mosaics from GO 12577 JETS (PI Eiichi Egami; visits o001 on 2026-10-09/10 and o004 on 2026-11-24), GO 8060 (2025-10-06 and 2025-11-18), GO 1180 JADES (2022-2024), GO 6541 (2023-11), and GO 5324 (2025-12-08 and 2026-02-04); JADES DR2/DR3 and CANDELS GOODS-S catalogs."
credit:
  observed_by: "JWST GO 12577 JETS (PI Eiichi Egami); comparison imaging from JWST GO 8060, GO 1180 (JADES), GO 5324, and GO 6541"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Archival public-data characterization by Wayde Lyle (@waydelyle) from public JWST GO 12577 JETS observations (PI Eiichi Egami); first discovery not claimed over potential internal JETS survey detections"
data:
  survey: "JWST NIRCam GOODS-S / JADES multi-epoch public imaging"
  release: "STScI MAST public Level-3 calibrated _i2d mosaics (2022-09 to 2026-11)"
  usage_rules: "All JWST MAST mosaics and JADES/CANDELS catalogs used are publicly released with no exclusive access period."
known_check:
  date: "2026-12-29"
  sources:
    - "IAU Transient Name Server (official 5 arcsec and 10 arcsec searches; positive control SN 2023ixf verified)"
    - "Recent TNS AstroNotes and Astronomer's Telegrams (ATels)"
    - "NED TAP (3 arcsec cone)"
    - "SIMBAD and checked VizieR records (incl. DeCoursey+2025 JADES variables, JADES DR2/DR3, CANDELS)"
    - "arXiv and Zenodo literature searches"
    - "Live Skydex findings (3,504 entries on main) and open PRs"
  result: "Zero matching public transient or variable reports across official 5 arcsec TNS search, recent AstroNotes, ATels, NED, SIMBAD, checked VizieR records, arXiv, Zenodo, and live Skydex findings/PRs (0 Skydex entries within 60 arcsec; nearest NED host entries are JADES DR2 103607 at 7.5 mas and CANDELS J033245.27-274844.9 at 10 mas, with an unrelated z=5.25 galaxy at 1.5 arcsec). Public GO 12577 JETS data belong to PI Eiichi Egami's transient survey, which may hold unpublished internal detections."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jades-gs-2026-t2-fast-nuclear-transient/lightcurve_chart.csv", "x": "year_utc", "y": ["flux_uJy"], "err": "flux_err_uJy", "by": "filter"}
    mode: "scatter"
    x_label: "Observation Year (UTC)"
    y_label: "Aperture Flux (uJy)"
    highlight_x: [2026.74, 2026.82]
    series:
      - label: "F150W"
        style: points
        points:
          [[2022.751, 0.04071, 0.00051], [2023.747, 0.04482, 0.00098], [2023.871, 0.04071, 0.00136], [2023.906, 0.04505, 0.00347], [2025.763, 0.04552, 0.0012], [2025.881, 0.04666, 0.00137], [2026.772, 0.06523, 0.00156], [2026.898, 0.0459, 0.00118]]
      - label: "F200W"
        style: points
        points:
          [[2022.748, 0.04063, 0.0006], [2023.747, 0.0417, 0.0008], [2023.872, 0.03936, 0.00129], [2023.906, 0.03893, 0.00328], [2023.999, 0.03872, 0.00155], [2025.763, 0.04324, 0.00093], [2025.881, 0.04141, 0.00096], [2026.772, 0.0697, 0.00138],
           [2026.897, 0.04006, 0.00114]]
      - label: "F277W"
        style: points
        points:
          [[2022.749, 0.05816, 0.00055], [2023.746, 0.05763, 0.00073], [2023.872, 0.06125, 0.00173], [2023.906, 0.05894, 0.00229], [2025.763, 0.05763, 0.00161], [2025.881, 0.06056, 0.00163], [2026.772, 0.07892, 0.00175], [2026.897, 0.06097, 0.00233]]
      - label: "F356W"
        style: points
        points:
          [[2022.747, 0.06145, 0.00077], [2023.746, 0.06097, 0.0006], [2023.872, 0.05976, 0.00116], [2023.906, 0.05988, 0.00278], [2025.763, 0.06004, 0.00156], [2025.881, 0.0625, 0.00161], [2026.772, 0.08006, 0.00118], [2026.898, 0.06088, 0.00241]]
---

## Plain-language summary
Public James Webb Space Telescope (JWST) infrared images of the GOODS-S deep field reveal a brief, bright point-source flare near the center of a distant galaxy in October 2026 that faded completely back to normal just 45.8 days later. Because the flare appeared very close to its host galaxy's core and no spectrum was taken during outburst, it remains a fast near-nuclear transient of uncertain origin that could represent active galactic nucleus (AGN) variability, a fast-evolving supernova, or a tidal disruption event.

## Introduction
Multi-epoch JWST NIRCam monitoring of GOODS-S by the public GO 12577 JETS survey (PI Eiichi Egami), anchored by deep archival comparison imaging from GO 1180 (JADES), GO 6541, GO 8060, and GO 5324, enables sub-50-mas difference imaging of faint high-redshift transients. This note documents an archival, public-data characterization of `JADES-GS-2026-T2` (`RA = 53.188671 deg`, `Dec = -27.812552 deg`) without claiming first discovery over potential internal detections or ongoing analysis by the JETS survey team.

## Methods
We performed astrometrically registered difference imaging (`< 1 mas` registration RMS) and empirical control-star flux scaling across `15-25` non-variable field sources on public MAST NIRCam `_i2d` mosaics from 2022 through November 2026, validating detections across both independent short-wavelength (`F115W`, `F150W`, `F200W`) and long-wavelength (`F277W`, `F356W`, `F444W`) detectors. Aperture uncertainties incorporate both blank-sky scatter and empirical control-source scatter; three 2023-10 visits where the source fell off-chip (`jw01180-o009`) were excluded. Priority checks found zero matching public reports across an official `5"` TNS search, recent AstroNotes, ATels, NED, SIMBAD, checked VizieR catalogs (including DeCoursey+2025 JADES variables), arXiv, Zenodo, and live Skydex findings/PRs (`0` entries within `60"`).

## Results

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | `53.188671, -27.812552` | GOODS-S / JADES field |
| Outburst (2026-10-09/10) | 6-band SW+LW (`F115W`-`F444W`) | `F200W`: `+0.033 uJy` (`27.59 AB`, `26.5s` PSF / `9.8s` emp ap) |
| Post-fade (2026-11-24) | `> 2.64 mag` PSF / `> 1.92 mag` ap (`F200W`) | Clean return to baseline in `45.83 d` obs (`-0.8s` ap, `-0.4s` matched) |
| Host & Photo-z | `JADES DR2 103607` (`7.5 mas`, `z_phot = 2.47`) | Rest-frame fade `13.2 d`; `CANDELS` `z_phot = 1.855` gives `16.1 d` |
| Host Spectroscopy | `JADES DR3 10989` (flag `E`) | Unsuccessful spectroscopic redshift; photo-z only |
| Strong-Band Host Offset | `28-46 mas` (`F200W`, `F277W`, `F356W`) | `~0.23-0.38 kpc` (`z = 2.47`) or `~0.24-0.40 kpc` (`z = 1.855`) |

The host remained steady across all pre-flare epochs from September 2022 through February 2026 (including GO 5324 visits on 2025-12-08 and 2026-02-04; `F200W` baseline std `0.0015 uJy`), flared across all six NIRCam bands on 2026-10-09/10 (`F115W` `6.4s`, `F150W` `19.5s`, `F200W` `26.5s`, `F277W` `18.9s`, `F356W` `14.7s`, `F444W` `8.1s` PSF; empirical aperture `+9.8s` in `F200W` and `+6.3s` in `F356W`), and returned cleanly to baseline by 2026-11-24 (`-9.3s` direct `F200W` fade; `-0.8s` vs 2025-11-18). The 6-band difference SED peaks near `2.0 um` (`T_obs = 2146 +/- 51 K`), corresponding to rest-frame `T_rest ~ 7,450 K` (`M_0.57um ~ -17.6`, `L_bol ~ 3.3e42 erg/s`) at `z_phot = 2.47` or `T_rest ~ 6,130 K` (`M_0.70um ~ -17.1`, `L_bol ~ 1.7e42 erg/s`) at `z_phot = 1.855`.

![JADES-GS-2026-T2 6-band NIRCam outburst, multi-epoch light curve, and SED](findings/assets/jades-gs-2026-t2-fast-nuclear-transient/jades_gs_2026_t2_diagnostic.png)

## Discussion
Three caveats govern interpretation. First, the `28-46 mas` strong-band host offset (`0.23-0.40 kpc`) is small enough relative to astrometric and host-centroid uncertainties that **nuclear AGN variability** remains a fully viable competing explanation alongside a fast-evolving supernova or tidal disruption event; this object is therefore classified strictly as a fast near-nuclear transient of uncertain origin. Second, host redshift is photometric only (`JADES DR2 103607` `z_phot = 2.47` vs `CANDELS` `z_phot = 1.855`, with `JADES DR3 10989` carrying unsuccessful flag `E`), leaving both the rest-frame fade interval (`13.2 d` vs `16.1 d`) and peak luminosity uncertain. Third, photometric aperture corrections carry a `~0.15-0.30 mag` systematic between PSF and total-aperture estimates, while conservative zero-clamped 3-sigma fade floors remain `> 2.13 mag` matched / `> 1.57 mag` aperture. Deep JWST NIRSpec host spectroscopy (to secure `z_spec` and test for narrow/broad AGN lines) plus continued JETS monitoring for repeat flares will decisively separate recurring nuclear AGN activity from a one-off fast transient.
