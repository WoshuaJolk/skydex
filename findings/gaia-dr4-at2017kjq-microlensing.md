---
id: gaia-dr4-at2017kjq-microlensing
name: "AT 2017kjq (DR4-BH-5944): Archival Gaia DR4 Mass-Gap Microlensing Candidate"
short_description: "Archival Gaia DR4 microlensing event AT 2017kjq (t_E=239 d, f_s,G=0.994, theta_E=1.64 mas)"
claim: "We report the archival WIS-TNS registration (Report No. 338322) and multi-archive vetting of AT 2017kjq (DR4-BH-5944; Gaia DR4 5944287514233111296), a long-timescale gravitational microlensing event in gaiadr4.vari_microlensing that Mroz et al. (2020) had already published as OGLE GD1112.22.37868. Across 70 clean G-band epochs (2014-2019), AT 2017kjq brightens symmetrically and achromatically by Delta G=0.55 mag (Delta[BP-RP]=+0.060 mag; t_E=238.98 +/- 18.20 d, f_s,G=0.994 +/- 0.101, theta_E=1.637 +/- 0.759 mas at 2.16 sigma, 0% multipeak/blended flags). Pairing theta_E with |pi_E|=0.0827 +/- 0.0434 gives a formal mass-gap point estimate M_L=2.43 M_sun, with a wide true joint uncertainty (~52% fractional error in pi_E). No outburst spectrum exists."
claim_type: recovery
status: candidate
kind: microlensing-candidate
uat:
  - Gravitational microlensing
  - Compact objects
  - Astrometry
moving: false
discoverer: "Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-20"
viewer: data-plot
coords:
  ra_deg: 248.277444
  dec_deg: -44.092380
identifiers:
  - "AT 2017kjq"
  - "DR4-BH-5944"
  - "Gaia DR4 5944287514233111296"
  - "OGLE GD1112.22.37868"
reported_to: "WIS-TNS (Report No. 338322; AstroNote 2026-398)"
reproduce:
  data: "findings/code/gaia-dr4-at2017kjq-microlensing/at2017kjq_g_epochs.csv"
  notes: "70 clean Gaia DR4 G-band epochs (2014-09-05 to 2019-10-13 UTC). Full manuscript, 2-page RNAAS note, DataLink VOTable, and figures archived at Zenodo DOI 10.5281/zenodo.25458639."
viewer_data:
  plot:
    title: "AT 2017kjq (Gaia DR4 5944287514233111296): G-Band Light Curve & Paczynski0 Fit"
    x_label: "MJD (UTC)"
    y_label: "Gaia G (Vega mag, brighter up)"
    y_invert: true
    series:
      - label: "Gaia DR4 G epochs (n=70)"
        mode: markers
        color: "#0f172a"
        points:
          - [56905.46, 18.429]
          - [57112.39, 18.488]
          - [57112.46, 18.444]
          - [57130.22, 18.441]
          - [57130.47, 18.423]
          - [57262.66, 18.464]
          - [57262.73, 18.513]
          - [57297.88, 18.402]
          - [57313.45, 18.422]
          - [57406.55, 18.415]
          - [57406.72, 18.403]
          - [57406.80, 18.398]
          - [57419.30, 18.400]
          - [57454.95, 18.401]
          - [57455.03, 18.423]
          - [57496.94, 18.380]
          - [57497.19, 18.401]
          - [57497.26, 18.404]
          - [57497.44, 18.401]
          - [57497.51, 18.392]
          - [57497.69, 18.389]
          - [57497.76, 18.373]
          - [57497.94, 18.381]
          - [57498.01, 18.387]
          - [57498.19, 18.316]
          - [57498.26, 18.382]
          - [57498.44, 18.403]
          - [57498.51, 18.377]
          - [57499.44, 18.407]
          - [57499.94, 18.398]
          - [57500.69, 18.394]
          - [57500.76, 18.387]
          - [57500.94, 18.385]
          - [57587.22, 18.336]
          - [57587.29, 18.337]
          - [57587.47, 18.344]
          - [57587.54, 18.333]
          - [57601.80, 18.338]
          - [57601.97, 18.344]
          - [57678.49, 18.280]
          - [57678.67, 18.272]
          - [57678.74, 18.291]
          - [57686.17, 18.279]
          - [57686.24, 18.268]
          - [57686.42, 18.264]
          - [57686.49, 18.270]
          - [57780.34, 18.188]
          - [57830.81, 18.070]
          - [57961.32, 17.894]
          - [57961.40, 17.908]
          - [58014.81, 17.983]
          - [58206.43, 18.212]
          - [58206.61, 18.225]
          - [58336.87, 18.371]
          - [58336.94, 18.383]
          - [58364.19, 18.393]
          - [58390.35, 18.384]
          - [58390.43, 18.427]
          - [58529.99, 18.391]
          - [58530.17, 18.419]
          - [58558.16, 18.441]
          - [58558.23, 18.428]
          - [58581.91, 18.410]
          - [58581.98, 18.420]
          - [58716.08, 18.417]
          - [58716.15, 18.422]
          - [58745.45, 18.417]
          - [58745.63, 18.449]
          - [58769.15, 18.430]
          - [58769.23, 18.440]
      - label: "paczynski0 (t_E=238.98 d)"
        mode: lines
        color: "#d97706"
        points:
          - [56900.00, 18.444]
          - [56931.86, 18.443]
          - [56963.73, 18.443]
          - [56995.59, 18.442]
          - [57027.46, 18.441]
          - [57059.32, 18.440]
          - [57091.19, 18.439]
          - [57123.05, 18.438]
          - [57154.92, 18.437]
          - [57186.78, 18.435]
          - [57218.64, 18.433]
          - [57250.51, 18.431]
          - [57282.37, 18.428]
          - [57314.24, 18.425]
          - [57346.10, 18.421]
          - [57377.97, 18.417]
          - [57409.83, 18.411]
          - [57441.69, 18.405]
          - [57473.56, 18.396]
          - [57505.42, 18.387]
          - [57537.29, 18.375]
          - [57569.15, 18.360]
          - [57601.02, 18.343]
          - [57632.88, 18.321]
          - [57664.75, 18.295]
          - [57696.61, 18.263]
          - [57728.47, 18.226]
          - [57760.34, 18.182]
          - [57792.20, 18.132]
          - [57824.07, 18.077]
          - [57855.93, 18.021]
          - [57887.80, 17.970]
          - [57919.66, 17.932]
          - [57951.53, 17.915]
          - [57983.39, 17.923]
          - [58015.25, 17.953]
          - [58047.12, 18.000]
          - [58078.98, 18.055]
          - [58110.85, 18.110]
          - [58142.71, 18.163]
          - [58174.58, 18.209]
          - [58206.44, 18.249]
          - [58238.31, 18.283]
          - [58270.17, 18.311]
          - [58302.03, 18.335]
          - [58333.90, 18.354]
          - [58365.76, 18.369]
          - [58397.63, 18.382]
          - [58429.49, 18.393]
          - [58461.36, 18.402]
          - [58493.22, 18.409]
          - [58525.08, 18.415]
          - [58556.95, 18.419]
          - [58588.81, 18.424]
          - [58620.68, 18.427]
          - [58652.54, 18.430]
          - [58684.41, 18.432]
          - [58716.27, 18.434]
          - [58748.14, 18.436]
          - [58780.00, 18.438]
---

We document the archival registration and multi-archive vetting of **[AT 2017kjq](https://www.wis-tns.org/object/2017kjq)** (DR4-BH-5944; Gaia DR4 `5944287514233111296`; TNS Report No. 338322; [AstroNote 2026-398](https://www.wis-tns.org/astronotes/astronote/2026-398); Zenodo DOI [10.5281/zenodo.25458639](https://doi.org/10.5281/zenodo.25458639)), a long-timescale gravitational microlensing event recovered in a 97-object audit of `gaiadr4.vari_microlensing`.

**Correction (30 December 2026).** This event was discovered by [Mroz et al. (2020)](https://doi.org/10.3847/1538-4365/ab9366) as OGLE GD1112.22.37868, 0.13 arcsec from the Gaia position. Credit for the microlensing discovery is theirs. Hendrik (@Ginandstocks) pointed this out in a [follow-up](https://github.com/WoshuaJolk/skydex/pull/5175). What this entry adds is the Gaia DR4 photometry, astrometry and parallax.

## Verified Gaia DR4 Parameters

- **Light curve:** 70 clean `G`-band epochs (2014-09-05 to 2019-10-13 UTC; 33 pre-peak, 10 post-peak), peaking at `G = 17.894 +/- 0.007` Vega mag on 2017-07-27 07:45 UTC (`Delta G = 0.55 mag` above quiescent baseline `G = 18.423 +/- 0.013` on 2016-03-08; discovery epoch `G = 18.188 +/- 0.011` on 2017-01-27).
- **Color & astrometry:** 52 matched `BP-RP` epochs remain achromatic (`Delta[BP-RP] = +0.060 mag`); `RUWE = 1.000`, `0.0% multi_peak`, `0.0% blended` across 74 epoch-astrometry rows.
- **`paczynski0` (PSPL):** `g0 = 18.448 +/- 0.012`, `u_0 = 0.727 +/- 0.044`, `t_E = 238.98 +/- 18.20 d`, `t_max = 2017-07-23 20:09 UTC` (MJD 57957.84), `chi2/dof = 0.105` (RMS `0.0213 mag`).
- **`paczynski1` (blending):** `f_s,G = 0.994 +/- 0.101` (negligible `G`-band blending despite a bright neighbor `3.3 arcsec` ENE in DECaPS2 and a `Y = 18.08-18.44` neighbor `2.95 arcsec` SSE of the `Y = 16.30-16.34` target in NSC DR2).
- **`paczynski2` (annual parallax):** `pi_E,N = +0.0484 +/- 0.0404`, `pi_E,E = -0.0670 +/- 0.0449` (`|pi_E| = 0.0827 +/- 0.0434`, ~52% fractional uncertainty; `chi2/dof = 0.093`).
- **`paczynski3` (astrometric deflection):** `theta_E = 1.637 +/- 0.759 mas` (`2.16 sigma`, `chi2/dof = 0.951`).

## Caveats and Follow-Up

1. The published OGLE `I`-band fit prefers a blended source (`f_s = 0.31 +0.20/-0.11`, `t_E = 407 +127/-92 d`), unlike Gaia's `f_s,G = 0.994 +/- 0.101` and `t_E = 239 d`. An unblended fit describes the OGLE data nearly as well, so the blending and timescale remain uncertain, and with them the lens interpretation.
2. The astrometric Einstein-radius detection is marginal (`2.16 sigma`).
3. Because `|pi_E|` carries ~52% fractional uncertainty, the true joint uncertainty on the formal mass-gap point estimate `M_L = 2.43 M_sun` is substantially wider than `+/- 1.70 M_sun`.
4. Our original search found no match within 15 arcsec in VSX, eRASS1 or SIMBAD, or in prior WIS-TNS reports (checked to 30 arcsec), and missed the OGLE event. No outburst spectrum exists. A faint main-sequence lens behind heavy Galactic dust cannot be excluded without high-resolution post-peak near-infrared imaging (AO/HST/JWST) and Gaia DR5 astrometry.

For context, the same audit recovered benchmark [AT 2018etg](https://www.wis-tns.org/object/2018etg) (Gaia18cbf) and reconciled DR4-BH-5867 (`5867828613838081408`) with the earlier GaiaAlerts report [AT 2019tcj](https://www.wis-tns.org/object/2019tcj) (Gaia19ere, `0.018 arcsec` offset).
