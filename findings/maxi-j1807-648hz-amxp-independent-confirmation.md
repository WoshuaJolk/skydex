---
id: maxi-j1807-648hz-amxp-independent-confirmation
name: 'MAXI J1807+132 (647.69 Hz) and three RXTE accreting millisecond X-ray pulsars: independent confirmation'
short_description: Zero-shared-code confirmation of the 647.69 Hz AMXP MAXI J1807+132 (28.3 sigma) and three RXTE AMXPs
claim: 'We independently confirm all four accreting millisecond X-ray pulsar (AMXP) candidates submitted to Skydex by Hendrik (@Ginandstocks) using zero shared code and raw public NASA HEASARC NICER and RXTE FITS files. For the record-holder MAXI J1807+132 (40 NICER OBSIDs, 11.45 million photons in 0.8-8 keV), independent astropy Solar System Barycentric correction and orbital demodulation recover summed Leahy Z^2_1 = 1979.15 vs. Poisson noise 494.0 +- 31.4 (28.29 sigma exact one-sided Gaussian, log10 p_single = -175.7; 27.30 sigma post-trials after 1e12 trials, log10 p_global = -163.7). Fitting 40 un-demodulated raw segments independently recovers f0 = 647.68712 +- 0.00014 Hz, Porb = 7645.04 +- 0.17 s (2.1236 hr), and a sin i = 34.87 +- 0.34 lt-ms (RMS 0.77 mHz), matching the discovery ephemeris within 1 sigma on f0, Porb, and a sin i (and 54 s on T_asc). Flipping the orbital phase by 180 deg collapses Z^2_1 to 498.33 (pure noise), and the fractional RMS rises with energy from 0.61% (0.5-1.5 keV) to 2.17% (6-10 keV). We also independently confirm MXB 1658-298 (567.93340 Hz, Z^2_1 = 93.52, 9.34 sigma, vanishing to 0.71 during eclipse), SAX J1753.5-2349 (431.70077 Hz, Z^2_1(f)+Z^2_1(2f) = 803.6, 21.55 sigma, vs. 320.4 at RXTE satellite period), and SAX J1747.0-2853 (329.06355 Hz, coherent Z^2_1 = 159.3, 12.35 sigma). A blind 100-1200 Hz acceleration search across 8 other bright NICER neutron-star LMXBs (41.57 million photons) yields 0 new detections, with exact noncentral chi2 95% CL upper limits of 1.24%-4.99% (accelerated) and 0.28%-1.09% (stack).'
claim_type: independent confirmation of a reported discovery
status: candidate
kind: other-candidate
uat:
- Millisecond pulsars
- Low-mass x-ray binary stars
- Neutron stars
moving: false
discoverer: Ricardo Pinho (@rpinho_sci)
discovered_date: '2026-12-30'
viewer: figure
coords:
  ra_deg: 272.03144
  dec_deg: 13.2515
  epoch_mjd: 60133.0
identifiers:
- MAXI J1807+132
- MXB 1658-298
- SAX J1753.5-2349
- SAX J1747.0-2853
- doi:10.5281/zenodo.25773560
images:
  figure: findings/assets/maxi-j1807-648hz-amxp-independent-confirmation/figure.webp
  figure_caption: 'Panel A: MAXI J1807+132 summed Leahy Z^2_1 power (247 NICER segments) showing orbit-demodulated 28.3 sigma exact Gaussian peak (1,979) vs. raw Doppler-broadened signal (902) and anti-phase orbit collapse (498). Panel B: Independent circular orbit fit to 40 raw un-demodulated segments (Porb = 7645.04 s, a sin i = 34.87 lt-ms, RMS = 0.77 mHz). Panel C: Hard energy-dependent fractional RMS (0.61% to 2.17%) and 4/4 Part 1 confirmation scorecard. Panel D: Blind 100-1200 Hz acceleration search exact noncentral chi2 95% CL upper limits across 8 NICER NS-LMXBs (41.6M photons, 0 new detections).'
  fov_arcsec: 60
  survey: auto
summary_rows:
- label: MAXI J1807+132
  value: 647.68721 Hz (28.3 sigma)
  dim: NICER 40 OBSIDs, Z^2_1 = 1979.2 vs 494 noise (27.3s post-1e12); anti-phase 498.3
- label: Independent orbit
  value: Porb 7645.04 s · a sin i 34.87 lt-ms
  dim: 40 raw segments, RMS 0.77 mHz; matches 2.129 hr optical period
- label: Energy spectrum
  value: 0.61% to 2.17% RMS (0.5-10 keV)
  dim: Hard rising pulsation amplitude, 25/40 OBSIDs p < 0.01
- label: MXB 1658-298
  value: 567.93340 Hz (Z^2_1 = 93.5, 9.3s)
  dim: RXTE PCA L1; vanishes in eclipse (Z^2_1 = 0.71); repeats in 3 OBSIDs
- label: SAX J1753 & J1747
  value: 431.70 Hz (21.6s) · 329.06 Hz (12.4s)
  dim: RXTE PCA; J1753 beats 5642.3 s satellite control (803.6 vs 320.4)
- label: 8-source blind hunt
  value: 0 new detections (41.6M photons)
  dim: NICER 100-1200 Hz accel search; ncx2 95% UL 0.28%-1.09% stack RMS
reproduce:
  command: python3 findings/code/maxi-j1807-648hz-amxp-independent-confirmation/audit_maxi_j1807_648hz.py
  files:
  - path: findings/code/maxi-j1807-648hz-amxp-independent-confirmation/audit_maxi_j1807_648hz.py
    label: Independent zero-shared-code NICER audit for MAXI J1807+132
  - path: findings/code/maxi-j1807-648hz-amxp-independent-confirmation/audit_rxte_3targets.py
    label: Independent zero-shared-code RXTE PCA audit for MXB 1658-298, SAX J1753.5-2349, SAX J1747.0-2853
  - path: findings/code/maxi-j1807-648hz-amxp-independent-confirmation/amxp_audit_summary.json
    label: Consolidated Part 1 and Part 2 audit metrics
  repo: null
  data_inputs: "Public NASA HEASARC NICER XTI event and orbit FITS files (MAXI J1807+132: 40 OBSIDs 6200840101-6200840114 and 6634010101-6634010126; 8 control NS-LMXBs) and RXTE PCA event and FPorbit FITS files (proposals 60048, 95085, 93064)."
credit:
  observed_by: NASA NICER; NASA RXTE
  measured_by: Ricardo Pinho (@rpinho_sci), independent zero-shared-code re-analysis from public HEASARC FITS archives
  found_by: Original archival discoveries by Hendrik (@Ginandstocks) on Skydex (PRs 5040, 5047, 5048, 5049). Independent confirmation and 8-source NICER blind search by Ricardo Pinho.
data:
  survey: NICER XTI + RXTE PCA
  release: NASA HEASARC public archive, 2026-12-30
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-30'
  sources:
  - Skydex entries millisecond-pulsar-maxi-j1807-648-hz-hendrik, x-ray-pulsations-mxb-1658-298-568-hz-hendrik, millisecond-pulsar-432-hz-sax-j1753-hendrik, millisecond-pulsar-329-hz-sax-j1747-hendrik
  - arXiv and web literature searches for MAXI J1807+132 and SAX J1753.5-2349 pulsations
  result: This entry is an independent zero-shared-code confirmation of the four Skydex AMXP discoveries by Hendrik (@Ginandstocks), plus an 8-source blind NICER control search yielding null upper limits. No prior published spin detection for MAXI J1807+132 was found; ATel 16125 reported a 5.8% 3-sigma upper limit above the 1.14% RMS pulsation confirmed here.
reported_to: Zenodo report doi:10.5281/zenodo.25773560 (2026-12-30).
---

## Plain-language summary
We wrote a completely independent X-ray timing pipeline from scratch and downloaded the raw public NASA NICER and RXTE FITS files to test four new accreting millisecond X-ray pulsars recently reported on Skydex. All four signals are independently confirmed, including MAXI J1807+132 at 647.69 rotations per second, making it the fastest known accreting millisecond pulsar.

## Evidence
- **MAXI J1807+132 (647.68721 Hz, NICER):** Orbit-demodulated Leahy $Z^2_1 = 1979.15$ across 247 segments (11.45M photons in 0.8-8 keV) vs. Poisson noise $494.0 \pm 31.4$ (28.29 sigma exact one-sided Gaussian; 27.30 sigma post-trials after $10^{12}$ trials, $\log_{10} p_{\text{global}} = -163.7$). Independent fitting of 40 un-demodulated segments recovers $P_{\text{orb}} = 7645.04 \pm 0.17$ s and $a\sin i = 34.87 \pm 0.34$ lt-ms (RMS 0.77 mHz). Anti-phase orbit demodulation collapses power to 498.33. Fractional RMS rises with energy from 0.61% (0.5-1.5 keV) to 2.17% (6-10 keV), and 25/40 OBSIDs independently exceed $p < 0.01$.
- **MXB 1658-298 (567.93340 Hz, RXTE PCA Layer 1):** Coherent $Z^2_1 = 93.52$ (9.34 sigma; 2nd harmonic 22.59) in `60048-04-01-00` using an independently measured Layer-1 eclipse midpoint ($T_{\text{ecl}} = \text{MJD } 52131.469062$). The pulsation disappears completely during eclipse ($Z^2_1 = 0.71$) and repeats at 567.93340 Hz (`60048-04-02-00`, $Z^2_1 = 27.92$) and 567.93320 Hz (`60048-02-01-00`, $Z^2_1 = 32.30$).
- **SAX J1753.5-2349 (431.70077 Hz, RXTE PCA):** Orbit-demodulated $Z^2_1(f) + Z^2_1(2f) = 803.6$ vs. noise 116 (21.55 sigma exact Gaussian), collapsing to 104.4 on the anti-phase orbit and decisively beating the RXTE 5642.3 s satellite-orbit control (max 320.4).
- **SAX J1747.0-2853 (329.06355 Hz, RXTE PCA):** Coherent $Z^2_1 = 159.3$ (12.35 sigma) across 3 OBSIDs (12.51M photons), collapsing to max 17.3 across 601 trial frequencies on the anti-phase orbit and 16.8 without orbital correction.
- **8-source NICER blind control search:** Running a blind 100-1200 Hz Fourier-domain acceleration search ($|z| \le 16$, $T = 256$ s) across 8 bright NICER neutron-star LMXBs (4U 1636-536, 4U 1728-34, 4U 1608-52, 4U 1702-429, GS 1826-238, 4U 1735-44, Ser X-1, 4U 1820-30; 41.57M photons, 67.84 ks) yields 0 new detections, with exact noncentral chi2 95% CL upper limits of 1.24%-4.99% (accelerated) and 0.28%-1.09% (semi-coherent stack).

## Limits
- This confirmation uses the same public NASA HEASARC archival observations as the original reports, though with zero shared code and independent barycentering and orbital fitting.
- RXTE PCA is a non-imaging collimated instrument (~1 deg FWHM), so while the astrophysical binary millisecond pulsations in the SAX J1753.5-2349 and SAX J1747.0-2853 fields are securely confirmed, spatial association with those specific counterparts remains probable pending imaging X-ray timing during a future outburst.
- MAXI J1807+132 (NICER ~5 arcmin FoV, optical period match) and MXB 1658-298 (signal vanishes in eclipse) have unambiguous counterpart identifications.

## Confidence
- **All four astrophysical AMXP pulsations are real:** very high (independently confirmed with zero shared code).
- **MAXI J1807+132 is the fastest known AMXP (647.69 Hz):** very high.
