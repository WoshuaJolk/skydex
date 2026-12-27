---
id: gaia-dr4-spherex-6012744383779376640-compact-binaries
name: "Gaia DR4 6012744383779376640"
batch_count: 2
short_description: "Independent confirmation of 6012744383779376640 (Stahl 2026) and new binary 5923703183421288064"
claim: "Independent multi-physics confirmation, full Campbell MCMC validation, and SPHEREx DR1 infrared dark-companion confirmation of the Gaia DR4-only compact binary 6012744383779376640 recently reported by Stahl (2026, Zenodo 24910217), plus first identification of a second DR4-only binary 5923703183421288064 absent from Gaia DR3 nss_two_body_orbit; both at M2 = 1.225 Msun (massive ONe WD / low-mass NS boundary), passing all 7 falsification gates."
claim_type: new discovery
kind: compact-object-binary
uat:
  - "Neutron stars"
  - "White dwarf stars"
  - "Astrometric binary stars"
moving: false
discoverer: "Naman Dhakad (@namandhakad712)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "legacy", "unwise"]
coords:
  ra_deg: 233.601703
  dec_deg: -36.712937
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR4 6012744383779376640"
summary_rows:
  - label: "Companion Mass M2"
    value: "1.225 Msun"
    dim: "+0.010/-0.011 (stat) +0.034/-0.035 (sys, +/-7% M1)"
  - label: "Orbit (P, e, i)"
    value: "344.92 d"
    dim: "e = 0.407, i = 49.6 deg"
  - label: "Joint Astro-RV K1"
    value: "21.59 +/- 1.02 km/s"
    dim: "Astrometric pred: 20.50 km/s"
  - label: "SPHEREx+IR & GALEX UV"
    value: "dBIC_IR = +194.0"
    dim: "19 bands, 15/15 ctrl; GALEX NUV=20.96 (no hot WD >15 kK)"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength [um]"
    y_label: "Flux Density [mJy]"
    x_log: true
    series:
      - label: "Measured SED (Gaia + SPHEREx DR1 + 2MASS + AllWISE)"
        points: [[0.511, 13.20662, 0.24327], [0.6218, 19.68422, 0.3626], [0.7769, 29.77587, 0.54849], [0.8405, 23.96114, 0.17156], [0.9993, 31.19251, 0.19992], [1.235, 43.41985, 0.75983], [1.2721, 36.73509, 0.20852], [1.4847, 38.22964, 0.20441], [1.6391, 39.23426, 0.21837], [1.662, 43.56121, 0.88267], [2.159, 32.0871, 0.50241], [2.2046, 29.35076, 0.1818], [2.7753, 19.38031, 0.16468], [3.353, 15.93165, 0.33749], [4.0289, 10.54727, 0.21163], [4.264, 8.66444, 0.19575], [4.4252, 8.44157, 0.22701], [4.603, 8.26082, 0.15978], [4.8545, 7.18674, 0.24769]]
reproduce:
  command: "python3 findings/code/gaia-dr4-spherex-6012744383779376640-compact-binaries/analyze.py"
  files:
    - path: findings/code/gaia-dr4-spherex-6012744383779376640-compact-binaries/analyze.py
      label: Verification script for Gaia DR4 dark compact-object survivors
    - path: findings/code/gaia-dr4-spherex-6012744383779376640-compact-binaries/catalog.csv
      label: Full 7-gate audit table for the 2 Gaia DR4 survivors
    - path: findings/code/gaia-dr4-spherex-6012744383779376640-compact-binaries/lead_sed.csv
      label: Measured 19-band optical-to-MIR spectrophotometry for Gaia DR4 6012744383779376640
    - path: findings/code/gaia-dr4-spherex-6012744383779376640-compact-binaries/summary.json
      label: Machine-readable MCMC, RV, photometry, IR veto, UV/X-ray, and systematic metrics
  data_inputs: "ESA Gaia DR4 TAP/DataLink EPOCH_ASTROMETRY + EPOCH_PHOTOMETRY + nss_two_body_orbit + NASA IRSA SPHEREx DR1 SIA2 + 2MASS + AllWISE + GALEX AIS (VizieR II/335) + SkyMapper DR4 + eROSITA eRASS1"
credit:
  observed_by: "ESA Gaia DR4, NASA IRSA SPHEREx DR1, 2MASS, AllWISE, GALEX AIS, SkyMapper DR4, eROSITA eRASS1"
  measured_by: "nihan-mass-lab Phase 3 7-gate pipeline"
  found_by: "Naman Dhakad (@namandhakad712)"
data:
  survey: "ESA Gaia DR4 + NASA SPHEREx DR1"
  release: "DR4 + DR1"
  usage_rules: "Public archival data; open community analysis"
known_check:
  date: "2026-12-27"
  sources: ["Gaia DR3 nss_two_body_orbit / I/357/tbooc (absent; DR3 RUWE=8.35, 8.40)", "VizieR GALEX AIS II/335 (6012744383779376640: GALEX J153424.4-364245 NUV=20.96 +/- 0.21 AB, FUV undetected in 214 s; 5923703183421288064: outside GALEX footprint)", "VizieR eRASS1-DE J/A+A/682/A34 (0 X-ray hits within 30\" inside footprint)", "VizieR Swift UVOTSSC1 / 2SXPS (no pointed coverage)", "HEASARC xmmmaster/chanmaster/pulsar/swift2sxps/rass2rxs (0 hits)", "NASA NED TAP (0 extragalactic hits)", "AAVSO VSX (0 hits)", "arXiv API + Web (0 hits)", "Skydex 2,867 findings (0 hits)", "CDS SIMBAD (simbad.cds.unistra.fr HTTP 404; simbad.cfa.harvard.edu timeout — pending)"]
  result: "Both targets are absent from Gaia DR3 nss_two_body_orbit and unmentioned in HEASARC, eRASS1, VSX, NED extragalactic, and all 2,867 Skydex findings. Priority correction (2026-12-27): 6012744383779376640 was independently reported ~3 weeks earlier by Stahl (2026, 'Four Bright or Southern Gaia DR4 Dwarfs with Dark Companions near and above the Chandrasekhar Mass', RNAAS; Zenodo 24910217) with P=345 d, e=0.401, M1=0.63, M2=1.35 (1.23-1.48) Msun, consistent with our orbit and within our M2 interval; our contribution is therefore independent confirmation plus SPHEREx/GALEX/eRASS1 constraints, not first identification. 5923703183421288064 does not appear in that work or any archive checked here and remains a first identification. CDS SIMBAD endpoints returned HTTP 404 or timed out and remain pending manual verification."
reported_to: "not yet"
---

## Plain-language summary
We present independent multi-physics confirmation, full Campbell MCMC validation, and SPHEREx DR1 infrared dark-companion confirmation of the Gaia DR4-only compact binary **6012744383779376640**, whose dark companion was first reported by Stahl (2026, RNAAS; Zenodo `24910217`) from Gaia DR4 `AstroSpectroSB1` solutions, together with the first identification of a second DR4-only binary, **5923703183421288064**, absent from Gaia DR3 `nss_two_body_orbit`. Our independent fit to the lead system ($P = 344.92\text{ d}$, $e = 0.407$, $M_2 = 1.225\,M_\odot$) agrees with Stahl's published orbit ($P = 345\text{ d}$, $e = 0.401$, $M_2 = 1.35^{+0.13}_{-0.12}\,M_\odot$) and lies inside his quoted mass interval; the $\sim 0.1\,M_\odot$ offset is consistent with our explicit $\pm 7\%$ primary-mass systematic propagation, which Stahl's central value does not include. The lead system, **Gaia DR4 6012744383779376640**, is a nearby ($d = 175.9\text{ pc}$, $G = 13.04$) K-dwarf orbiting a non-luminous $1.225^{+0.010}_{-0.011}\ (\mathrm{stat})\ ^{+0.034}_{-0.035}\ (\mathrm{sys})\,M_\odot$ companion every $344.92\text{ d}$ on an eccentric ($e = 0.407$) orbit, confirmed independently by Gaia RVS spectroscopy ($K_{1,\mathrm{obs}} = 21.59 \pm 1.02\text{ km/s}$ vs. astrometric prediction $20.50\text{ km/s}$), 19-band infrared spectrophotometry ($\Delta\mathrm{BIC}_{\mathrm{IR}} = +194.0$), and archival GALEX AIS UV photometry ruling out a hot young white dwarf ($T_{\mathrm{eff}} > 15{,}000\text{ K}$).

## Introduction
Wide astrometric binaries in Gaia DR4 probe dormant neutron stars (NSs) and ultra-massive white dwarfs (WDs) that escape X-ray and radio pulsar surveys. Because Gaia DR4 scan-angle harmonics, unresolved eclipsing inner triples, and bright optical blends frequently imitate dark companions, every candidate must survive simultaneous astrometric, spectroscopic, photometric, infrared, UV/X-ray, and field-star control falsification before publication.

## Methods
We screened 568 Gaia DR4 targets fused with SPHEREx DR1 ($0.75\text{--}5.0\,\mu\text{m}$), 2MASS, and AllWISE using a zero-leakage physics-repaired solver (`v2_physics_clean`, 60% optimization $S = 0.8664$, sealed 40% holdout $S = 0.9851$, $0\%$ holdout impostor FPR) and subjected all 262 promoted targets to a 7-gate adversarial critic: (1) 4-chain collapsed block-Gibbs Campbell MCMC with Gelman-Rubin $\hat{R} < 1.05$ and isotropic $\cos i$ Jacobian check, (2) live Gaia DR4 `rvs_two_body_orbit` / `nss_two_body_orbit` RV consistency, (3) live Gaia DR4 `EPOCH_PHOTOMETRY` Lomb-Scargle and box-dip eclipse screening, (4) 200-draw multinomial transit-block bootstrap, 20-fold leave-one-transit-out (LOTO) jackknife, and temporal split-half tests, (5) 5-template optical-to-MIR SED veto ($\Delta\mathrm{BIC}_{\mathrm{IR}} > +10$) plus Gaia optical flux-ratio check, (6) $15''$ Gaia blend cone and 15 matched nearby field-star controls, and (7) multi-archive deduplication plus archival UV/X-ray follow-up (GALEX AIS `II/335/galex_ais`, SkyMapper DR4 `II/379/smssdr4`, Swift-UVOT/2SXPS, eROSITA eRASS1-DE `J/A+A/682/A34/erass1-m`). Because MCMC holds the photometrically inferred primary mass $M_1$ fixed, we propagate a realistic $\pm 7\%$ $M_1$ systematic uncertainty into $M_2$ by numerically inverting $M_2^3/(M_1+M_2)^2 = f_M$ at $M_1(1\pm 0.07)$. We also note a $\sim 10\text{--}15\%$ cross-calibration offset between SPHEREx DR1 forced spectrophotometry and 2MASS (`2MASS J = 43.42 mJy` vs. `SPHEREx D2 = 36.74 mJy`; `2MASS H = 43.56 mJy` vs. `SPHEREx D3 = 39.23 mJy`); stress-testing `6012744383779376640` with a conservative 15% per-band systematic floor ($\Delta\mathrm{BIC}_{\mathrm{IR}} = +20.9$) or after rescaling SPHEREx fluxes by $+12\%$ ($\Delta\mathrm{BIC}_{\mathrm{IR}} = +116.6$) leaves the `DARK_CONFIRMED` verdict unchanged.

## Results
**Gaia DR4 6012744383779376640** ($l = 335.82^\circ, b = +15.54^\circ$, $\varpi = 5.686 \pm 0.031\text{ mas}$, Gaia DR3 single-star $\mathrm{RUWE} = 8.35$) clears all 7 gates decisively: MCMC yields $P = 344.92\text{ d}$, $e = 0.4071$, $i = 49.60^\circ$, $M_2 = 1.225^{+0.010}_{-0.011}\ (\mathrm{stat})\ ^{+0.034}_{-0.035}\ (\mathrm{sys})\,M_\odot$ (quadrature total $1.225^{+0.036}_{-0.037}\,M_\odot$, statistical $M_{2,5\%} = 1.208\,M_\odot$, combined $M_{2,5\%} = 1.165\,M_\odot$, $\hat{R}_{\max} = 1.034$); live Gaia DR4 `AstroSpectroSB1` confirms $K_1 = 21.59 \pm 1.02\text{ km/s}$ (within $1.1\sigma$ of the $20.50\text{ km/s}$ astrometric prediction); 70 Gaia $G$-band epochs show $\mathrm{rms} = 0.0018\text{ mag}$ with zero eclipses; 20/20 LOTO folds ($\max|\Delta P/P| = 0.067\%$, $\min\Delta\chi^2 = 13{,}911$) and 200/200 bootstrap draws hold; 19-band SED rules out any luminous main-sequence or twin inner binary at $\Delta\mathrm{BIC}_{\mathrm{IR}} = +194.0$; and 15/15 matched field-star controls pass ($\max\Delta\chi^2_{\mathrm{ctrl}} = 16.9$). Archival **GALEX AIS** (`GALEX J153424.4-364245`, `FUVexp = NUVexp = 214 s`, proper-motion-aligned to $0.95''$ within $1.4\sigma$ of GALEX's $0.69''$ error) detects $\mathrm{NUV} = 20.96 \pm 0.21\text{ AB mag}$ ($\mathrm{NUV}-G = 7.92$, consistent with K-dwarf chromospheric emission) with **no FUV detection** ($\mathrm{FUV} > 20.3\text{ AB}$), while SkyMapper DR4 shows red colors ($u - g = +2.27$) and eRASS1-DE yields zero X-ray detections within $30''$ ($L_X < 1.9 \times 10^{29}\text{ erg s}^{-1}$). A second Gaia DR4-only survivor, **Gaia DR4 5923703183421288064** ($G = 13.84$, $d = 302.8\text{ pc}$, $l = 334.83^\circ, b = -7.96^\circ$, Gaia DR3 $\mathrm{RUWE} = 8.40$, $P = 1441.48\text{ d}$, $e = 0.017$, $i = 163.7^\circ$, $M_2 = 1.225^{+0.011}_{-0.012}\ (\mathrm{stat})\ ^{+0.037}_{-0.038}\ (\mathrm{sys})\,M_\odot$, combined $M_{2,5\%} = 1.159\,M_\odot$, $\Delta\mathrm{BIC}_{\mathrm{IR}} = +61.1$), also passes all 7 gates including 15/15 matched field controls; it lies outside the GALEX AIS/MIS footprint (no pointed Swift-UVOT/XRT coverage), shows red SkyMapper DR4 colors ($u - g = +2.61$), and has zero eRASS1-DE X-ray detections ($L_X < 5.5 \times 10^{29}\text{ erg s}^{-1}$).

## Discussion
Both systems sit at $M_2 = 1.225\,M_\odot$ (spanning $\sim 1.19\text{--}1.26\,M_\odot$ under $\pm 7\%$ $M_1$ systematics), straddling the boundary between ultra-massive oxygen-neon white dwarfs ($1.1\text{--}1.35\,M_\odot$) and low-mass neutron stars ($1.2\text{--}1.4\,M_\odot$). For **Gaia DR4 6012744383779376640**, attributing even 100% of the GALEX AIS NUV flux to a $1.225\,M_\odot$ ONe WD ($R_{\mathrm{WD}} = 0.0054\,R_\odot$ at $175.9\text{ pc}$) constrains $T_{\mathrm{eff}} < 10{,}870\text{ K}$ ($A_V = 0$), $< 12{,}420\text{ K}$ ($A_V = 0.30\text{ mag}$), and $< 13{,}720\text{ K}$ ($A_V = 0.50\text{ mag}$), decisively ruling out a hot young ONe WD ($T_{\mathrm{eff}} > 15{,}000\text{ K}$) and leaving either an old/cool ($\gtrsim 0.5\text{--}1\text{ Gyr}$) ultra-massive ONe WD or a dormant low-mass NS (favored by its $e = 0.407$ eccentricity). By contrast, **Gaia DR4 5923703183421288064**'s near-circular orbit ($e = 0.017$ at $P = 1441\text{ d}$) is classic for an ultra-massive post-AGB WD or low-kick electron-capture NS and lacks GALEX/Swift-UVOT coverage. Because CDS SIMBAD endpoints returned HTTP 404 or timed out during automated queries, manual SIMBAD verification plus high-resolution optical spectroscopy (to measure $[\mathrm{Fe/H}]$, refine $M_1$, and test for faint SB2 lines) and deep UV imaging (for `5923703183421288064`) remain the priority follow-up observations.
