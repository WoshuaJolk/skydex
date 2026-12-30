---
id: toi-1692-b-c
name: TOI-1692 b & c
short_description: Statistically validated warm sub-Saturns TOI-1692 b & c (5.26 and 7.66 Earth radii) around late-F star TYC 4574-518-1
subtitle: '337.8 pc late-F star (T = 10.74) · b: 17.73 d, 5.26 R⊕ (FPP = 0.00160) · c: 32.21 d, 7.66 R⊕ (FPP < 1e-6) · Pure M = 1'
claim: 'Public TESS SPOC 120-s photometry across 29 analyzed sectors (out of 36 total TESS sectors; 31 isolated transits of b, 15 of c, plus the Sector 81 simultaneous b+c double transit modeled jointly) combined with Keck2 10 m NIRC2 K-band adaptive optics, Gemini-N 8 m ''Alopeke speckle imaging, archival SAI-2.5m speckle imaging, four archival NOT/FIES and FLWO/TRES reconnaissance spectra (TRES SNR 24.1–44.7), and live Gaia DR4 astrometry independently statistically validates both inner TESS Objects of Interest TOI-1692.01 and TOI-1692.02 (initial CTOI TIC 288636342.02 by Ethan Kruse) as a two-planet warm sub-Saturn system around TYC 4574-518-1 (TIC 288636342) with pure M = 1 unboosted TRICERATOPS probabilities: TOI-1692 b (P = 17.7287279 d, Rp = 5.260 R⊕, Keck2-K FPP = 0.001600 ± 0.001004 SEM, SD = 0.005018, NFPP = 0.0) and TOI-1692 c (P = 32.2079034 d, Rp = 7.662 R⊕, b = 0.3835, Keck2-K FPP < 1e-6 [exact 1.92e-7], NFPP = 0.0). Full archival technical preprint and public reproducibility bundle published at https://doi.org/10.5281/zenodo.25306768 (Concept DOI: https://doi.org/10.5281/zenodo.25306767). The outer candidate TOI-1692.03 (171.86 d / Brown 2026 85.93 d, 10.5281/zenodo.23297362) is masked from out-of-transit baselines and is neither claimed nor validated here. Statistical validation does not constitute dynamical mass confirmation.'
claim_type: confirmation
status: candidate
kind: exoplanet-transit-candidate
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-16'
reported_to: 'Archival technical preprint & public reproducibility bundle published on Zenodo: https://doi.org/10.5281/zenodo.25306768 (Concept DOI: https://doi.org/10.5281/zenodo.25306767)'
reproduce:
  repo: null
  files:
  - findings/code/toi-1692-b-c/folds.json
  - findings/code/toi-1692-b-c/verify.py
  command: python3 findings/code/toi-1692-b-c/verify.py --offline
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - unwise
coords:
  ra_deg: 279.464343
  dec_deg: 78.611108
  epoch_mjd: null
identifiers:
- TOI-1692 b
- TOI-1692 c
- TOI-1692.01
- TOI-1692.02
- TOI-1692
- TYC 4574-518-1
- TYC 4574-00518-1
- 2MASS J18375149+7836401
- WISE J183751.46+783640.0
- UCAC4 844-014237
- TIC 288636342
- Gaia DR4 2294040683899770752
- Gaia DR3 2294040679602868736
summary_rows:
- label: toi-1692 b (.01)
  value: P = 17.7287279 d · 5.260 (+0.313/-0.302) R⊕
  dim: T14 = 6.547 hr · Teq = 958.6 K (A_B = 0) · Unboosted M = 1 Keck2-K FPP = 0.001600 ± 0.001004 SEM (SD 0.005018), NFPP = 0.0
- label: toi-1692 c (.02)
  value: P = 32.2079034 d · 7.662 (+0.447/-0.434) R⊕
  dim: T14 = 7.655 hr · b = 0.3835 · Teq = 785.6 K (A_B = 0) · Unboosted M = 1 Keck2-K FPP < 1e-6 (exact 1.92e-7), NFPP = 0.0
- label: host star
  value: TYC 4574-518-1 · late-F · 337.76 pc · T = 10.741
  dim: Teff = 6210 ± 177 K · R★ = 1.4682 R☉ · M★ = 1.2825 M☉ · Gaia DR4 RUWE = 0.9631 · TRES SNR 24.1–44.7
- label: architecture & stability
  value: P_c / P_b = 1.8167 · ΔH = 10.38 R_H · 100 kyr MEGNO = 2.0000–2.0002
  dim: AMD β = 0.0109/0.0140 · P_both(M=20) = 0.999920 · outer .03 (85.93/171.86 d) masked only, not validated
- label: preprint & jwst/rv
  value: DOI 10.5281/zenodo.25306768 · TSM = 27.41 (b) / 36.66 (c)
  dim: Near-CVZ (β_ecl = +77.66°) · 27/42 (b) & 15/23 (c) JWST windows in 2027–2028 · K_RV ≈ 5.0–8.5 m/s
viewer_data:
  plot:
    mode: phase
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm; TOI-1692 c offset -2200 ppm)
    y_ref: 0
    series:
    - label: TOI-1692 b (SPOC PDCSAP)
      points:
      - - -10.0
        - 31.4
        - 86.8
      - - -9.5
        - -50.9
        - 86.2
      - - -9.0
        - -95.6
        - 85.3
      - - -8.5
        - -55.2
        - 85.4
      - - -8.0
        - 42.9
        - 85.5
      - - -7.5
        - 74.1
        - 84.3
      - - -7.0
        - -124.9
        - 83.7
      - - -6.5
        - -91.1
        - 84.0
      - - -6.0
        - 44.9
        - 83.7
      - - -5.5
        - 17.5
        - 83.8
      - - -5.0
        - 16.0
        - 83.8
      - - -4.5
        - -107.9
        - 84.0
      - - -4.0
        - 65.5
        - 83.8
      - - -3.5
        - -62.2
        - 83.8
      - - -3.0
        - -763.2
        - 83.8
      - - -2.5
        - -1111.3
        - 83.9
      - - -2.0
        - -1247.1
        - 83.9
      - - -1.5
        - -1123.5
        - 83.8
      - - -1.0
        - -1264.5
        - 83.9
      - - -0.5
        - -1148.6
        - 83.9
      - - 0.0
        - -1288.1
        - 84.0
      - - 0.5
        - -1216.5
        - 83.8
      - - 1.0
        - -1320.8
        - 83.8
      - - 1.5
        - -1374.5
        - 84.1
      - - 2.0
        - -1036.1
        - 83.9
      - - 2.5
        - -1053.6
        - 83.7
      - - 3.0
        - -567.8
        - 84.0
      - - 3.5
        - 15.5
        - 84.2
      - - 4.0
        - 21.5
        - 84.2
      - - 4.5
        - -20.6
        - 84.1
      - - 5.0
        - -2.2
        - 83.9
      - - 5.5
        - 76.8
        - 84.0
      - - 6.0
        - -41.5
        - 85.3
      - - 6.5
        - -124.1
        - 85.6
      - - 7.0
        - -7.9
        - 86.2
      - - 7.5
        - 84.7
        - 85.7
      - - 8.0
        - 139.8
        - 85.3
      - - 8.5
        - 104.5
        - 85.2
      - - 9.0
        - 145.1
        - 85.3
      - - 9.5
        - -19.7
        - 85.4
      - - 10.0
        - 45.6
        - 85.5
    - label: TOI-1692 b (SPOC SAP)
      points:
      - - -10.0
        - 43.0
        - 86.4
      - - -9.5
        - -18.8
        - 85.8
      - - -9.0
        - -79.3
        - 84.9
      - - -8.5
        - -51.0
        - 85.0
      - - -8.0
        - 58.6
        - 85.1
      - - -7.5
        - 107.1
        - 83.9
      - - -7.0
        - -99.5
        - 83.3
      - - -6.5
        - -68.2
        - 83.6
      - - -6.0
        - 28.2
        - 83.3
      - - -5.5
        - 19.0
        - 83.4
      - - -5.0
        - 45.6
        - 83.4
      - - -4.5
        - -103.6
        - 83.6
      - - -4.0
        - 68.7
        - 83.4
      - - -3.5
        - -97.7
        - 83.4
      - - -3.0
        - -738.3
        - 83.4
      - - -2.5
        - -1113.3
        - 83.5
      - - -2.0
        - -1239.5
        - 83.6
      - - -1.5
        - -1155.4
        - 83.4
      - - -1.0
        - -1287.2
        - 83.5
      - - -0.5
        - -1173.2
        - 83.5
      - - 0.0
        - -1295.6
        - 83.6
      - - 0.5
        - -1213.8
        - 83.4
      - - 1.0
        - -1307.6
        - 83.5
      - - 1.5
        - -1420.2
        - 83.7
      - - 2.0
        - -1079.1
        - 83.5
      - - 2.5
        - -1054.5
        - 83.3
      - - 3.0
        - -566.6
        - 83.6
      - - 3.5
        - 10.1
        - 83.8
      - - 4.0
        - 6.2
        - 83.8
      - - 4.5
        - -57.4
        - 83.8
      - - 5.0
        - -33.8
        - 83.5
      - - 5.5
        - 49.5
        - 83.6
      - - 6.0
        - -141.3
        - 85.0
      - - 6.5
        - -200.1
        - 85.3
      - - 7.0
        - -6.9
        - 85.8
      - - 7.5
        - 124.8
        - 85.3
      - - 8.0
        - 100.5
        - 84.9
      - - 8.5
        - 68.7
        - 84.8
      - - 9.0
        - 118.3
        - 85.0
      - - 9.5
        - -36.6
        - 85.0
      - - 10.0
        - 14.9
        - 85.1
    - label: TOI-1692 c (SPOC PDCSAP, -2200 ppm)
      points:
      - - -10.0
        - -2287.0
        - 123.4
      - - -9.5
        - -2176.2
        - 123.6
      - - -9.0
        - -2219.0
        - 123.3
      - - -8.5
        - -2174.4
        - 123.2
      - - -8.0
        - -2197.7
        - 123.4
      - - -7.5
        - -2300.6
        - 123.4
      - - -7.0
        - -2282.2
        - 123.1
      - - -6.5
        - -2131.2
        - 120.7
      - - -6.0
        - -2314.4
        - 118.8
      - - -5.5
        - -2074.7
        - 119.0
      - - -5.0
        - -2159.9
        - 118.8
      - - -4.5
        - -2076.0
        - 119.1
      - - -4.0
        - -2063.2
        - 119.0
      - - -3.5
        - -3487.7
        - 118.9
      - - -3.0
        - -4192.4
        - 118.7
      - - -2.5
        - -4623.6
        - 118.9
      - - -2.0
        - -4528.5
        - 118.7
      - - -1.5
        - -4695.4
        - 118.7
      - - -1.0
        - -4882.4
        - 118.9
      - - -0.5
        - -4788.1
        - 119.0
      - - 0.0
        - -4802.1
        - 118.9
      - - 0.5
        - -4958.9
        - 118.7
      - - 1.0
        - -4704.9
        - 118.9
      - - 1.5
        - -4600.4
        - 120.3
      - - 2.0
        - -4592.4
        - 118.6
      - - 2.5
        - -4500.2
        - 118.6
      - - 3.0
        - -4297.0
        - 118.6
      - - 3.5
        - -3454.7
        - 118.9
      - - 4.0
        - -2022.2
        - 118.7
      - - 4.5
        - -1990.6
        - 119.0
      - - 5.0
        - -2173.1
        - 118.8
      - - 5.5
        - -2123.1
        - 119.1
      - - 6.0
        - -2148.4
        - 118.9
      - - 6.5
        - -2236.9
        - 119.4
      - - 7.0
        - -2048.3
        - 118.9
      - - 7.5
        - -2110.3
        - 119.1
      - - 8.0
        - -2222.3
        - 120.6
      - - 8.5
        - -2209.1
        - 119.6
      - - 9.0
        - -2253.7
        - 120.0
      - - 9.5
        - -2259.3
        - 118.9
      - - 10.0
        - -2168.2
        - 118.9
    - label: TOI-1692 c (SPOC SAP, -2200 ppm)
      points:
      - - -10.0
        - -2300.2
        - 122.9
      - - -9.5
        - -2177.8
        - 123.1
      - - -9.0
        - -2294.1
        - 122.8
      - - -8.5
        - -2230.2
        - 122.8
      - - -8.0
        - -2268.6
        - 123.0
      - - -7.5
        - -2322.7
        - 122.9
      - - -7.0
        - -2304.4
        - 122.7
      - - -6.5
        - -2186.8
        - 120.3
      - - -6.0
        - -2365.3
        - 118.3
      - - -5.5
        - -2146.5
        - 118.5
      - - -5.0
        - -2193.3
        - 118.3
      - - -4.5
        - -2072.4
        - 118.6
      - - -4.0
        - -2114.5
        - 118.5
      - - -3.5
        - -3559.9
        - 118.5
      - - -3.0
        - -4200.9
        - 118.2
      - - -2.5
        - -4672.2
        - 118.5
      - - -2.0
        - -4572.5
        - 118.2
      - - -1.5
        - -4787.1
        - 118.2
      - - -1.0
        - -4935.5
        - 118.5
      - - -0.5
        - -4866.4
        - 118.5
      - - 0.0
        - -4864.9
        - 118.5
      - - 0.5
        - -5047.4
        - 118.2
      - - 1.0
        - -4786.1
        - 118.4
      - - 1.5
        - -4669.8
        - 119.8
      - - 2.0
        - -4669.4
        - 118.2
      - - 2.5
        - -4569.9
        - 118.2
      - - 3.0
        - -4415.4
        - 118.1
      - - 3.5
        - -3493.0
        - 118.4
      - - 4.0
        - -2083.5
        - 118.3
      - - 4.5
        - -2065.4
        - 118.5
      - - 5.0
        - -2212.9
        - 118.3
      - - 5.5
        - -2151.7
        - 118.6
      - - 6.0
        - -2231.1
        - 118.4
      - - 6.5
        - -2305.2
        - 118.9
      - - 7.0
        - -2140.7
        - 118.5
      - - 7.5
        - -2177.3
        - 118.7
      - - 8.0
        - -2284.3
        - 120.2
      - - 8.5
        - -2224.1
        - 119.1
      - - 9.0
        - -2249.6
        - 119.5
      - - 9.5
        - -2261.9
        - 118.5
      - - 10.0
        - -2133.5
        - 118.5
---
## Summary

I present the independent statistical validation of the two inner TESS Objects of Interest **TOI-1692.01** and **TOI-1692.02** as the warm sub-Saturn multi-planet system **TOI-1692 b & c**, orbiting the bright northern late-F star **TYC 4574-518-1** (`TOI-1692`, `2MASS J18375149+7836401`, `TIC 288636342`, `Gaia DR4 2294040683899770752`; $T = 10.741$, $G = 11.0969$, $V = 11.056$, $K_s = 10.005$, $d = 337.76 \pm 0.63\,\mathrm{pc}$) near the northern ecliptic pole ($\beta_{\mathrm{ecl}} = +77.66^\circ$). The complete 15-page archival technical preprint and public reproducibility bundle are published on Zenodo at [`https://doi.org/10.5281/zenodo.25306768`](https://doi.org/10.5281/zenodo.25306768) (record: [`https://zenodo.org/records/25306768`](https://zenodo.org/records/25306768); Concept DOI: [`https://doi.org/10.5281/zenodo.25306767`](https://doi.org/10.5281/zenodo.25306767)).

Combining 29 analyzed sectors of TESS SPOC 120-s photometry (out of 36 total TESS sectors; 31 isolated transits of `b`, 15 of `c`, plus the Sector 81 simultaneous `b+c` double transit modeled jointly), Keck2 10 m NIRC2 $K$-band adaptive optics, Gemini-N 8 m `'Alopeke` speckle imaging, archival SAI-2.5m speckle imaging, four archival high-resolution reconnaissance spectra (1 NOT/FIES and 3 FLWO/TRES epochs with TRES SNR `24.1–44.7`), and live Gaia DR4 astrometry, each planet passes statistical validation independently at pure $M = 1$ without requiring any multiplicity boost:

- **TOI-1692 b (`TOI-1692.01`):** $P = 17.7287279^{+0.0000461}_{-0.0000524}\,\mathrm{d}$, $R_p = 5.260^{+0.313}_{-0.302}\,R_\oplus$, $T_{\mathrm{eq}} = 958.6^{+29.8}_{-29.4}\,\mathrm{K}$ ($A_B = 0$), $\mathrm{TSM} = 27.41$, pure unboosted $M = 1$ Keck2-$K$ TRICERATOPS $\mathrm{FPP} = 0.001600 \pm 0.001004$ SEM (per-trial $\mathrm{SD} = 0.005018$, $\beta_{\mathrm{formal}}$-inflated stress $0.000057$, 6-prior thermal $\mathrm{STP}_{\mathrm{ecc}}$ max $0.003411$), $\mathrm{NFPP} = 0.0$.
- **TOI-1692 c (`TOI-1692.02`):** $P = 32.2079034^{+0.0000696}_{-0.0000732}\,\mathrm{d}$, $R_p = 7.662^{+0.447}_{-0.434}\,R_\oplus$, $b = 0.3835^{+0.0592}_{-0.0462}$, $T_{\mathrm{eq}} = 785.6^{+24.4}_{-24.1}\,\mathrm{K}$ ($A_B = 0$), $\mathrm{TSM} = 36.66$, pure unboosted $M = 1$ Keck2-$K$ TRICERATOPS $\mathrm{FPP} < 10^{-6}$ (exact mean $1.92 \times 10^{-7}$ across $25 \times 10^6$ draws), $\mathrm{NFPP} = 0.0$.

**Explicit scope boundary on `TOI-1692.03`:** Only the inner two planets **TOI-1692 b** ($17.73\,\mathrm{d}$) and **TOI-1692 c** ($32.21\,\mathrm{d}$) are statistically validated and claimed here. A third, outer transit candidate (`TOI-1692.03`, listed on ExoFOP-TESS at $171.8645\,\mathrm{d}$ since 2026-11-06; half-period $85.9319\,\mathrm{d}$ previously preregistered as an unvalidated transit candidate by **David H. Brown 2026**, [`10.5281/zenodo.23297362`](https://doi.org/10.5281/zenodo.23297362) and v1 [`10.5281/zenodo.23285521`](https://doi.org/10.5281/zenodo.23285521)) is masked from all out-of-transit baselines and included solely as an optional 3-planet dynamical sensitivity check; it is neither claimed nor validated in this finding.

I explicitly credit the TESS Science Processing Operations Center (SPOC) and TESS Science Office for alerting `TOI-1692.01` (2020-01-30) and `TOI-1692.02` (2020-09-11), **Ethan Kruse** for the initial Community TOI submission of `TIC 288636342.02` (2020-04-01, GI Program G022227), **E. Gonzales / D. Ciardi** for public Keck2 10 m NIRC2 $K$-band AO imaging (2020-05-28), **S. Howell** for public Gemini-N 8 m `'Alopeke` 562/832 nm speckle imaging (2025-06-12), **B. Safonov** for archival SAI-2.5m $I$-band speckle imaging (2021-07-15), **L. Buchhave**, **A. Bieryla**, and **D. Latham** for public NOT/FIES and FLWO/TRES spectra (2020–2021), and **R. Schwarz** and **K. Collins** for TFOP SG1 ground-based photometric notes.

**Author:** Anton Wilhelm Doos (`@dlab-anton`, ORCID `0009-0003-5639-9452`).

## Prior-art & Novelty Check

On 2026-12-16 UTC (re-verified live at 20:52 UTC immediately prior to archival Zenodo publication), I audited 13 stellar and planet aliases (`TOI-1692`, `TOI 1692`, `TOI-1692.01`, `TOI-1692.02`, `TOI-1692 b`, `TOI-1692 c`, `TIC 288636342`, `TYC 4574-518-1`, `TYC 4574-00518-1`, `GSC 04574-00518`, `2MASS J18375149+7836401`, `UCAC4 844-014237`, `WISE J183751.46+783640.0`, `Gaia DR4 2294040683899770752`, and `Gaia DR3 2294040679602868736`) across 14 public astronomical databases, archives, literature catalogs, web search, and code repositories. Because TOI-1692 lies at $\delta = +78.61^\circ$ (far north of the ESO observing horizon), southern ESO precision-RV archives were not queried. Every queried source confirms that neither `TOI-1692.01` nor `TOI-1692.02` had previously been statistically validated or dynamically confirmed:

1. **NASA Exoplanet Archive (`ps`, `pscomppars`, and `toi`):** 0 confirmed or validated planet entries for `TIC 288636342` / `TOI-1692` in `ps` and `pscomppars` (wildcard hits on `1692` belong to unrelated `Kepler-1692`, `TIC 158324044`); the `toi` table lists `TOI-1692.01`, `TOI-1692.02`, and `TOI-1692.03` strictly as unvalidated Planet Candidates (`PC`).
2. **Live ExoFOP-TESS (catalog, observing notes, and archival follow-up files):** Confirmed-planets field empty (last updated 2026-12-09); TESS and TFOPWG dispositions set to `PC` ("Active planet candidate") for `.01`, `.02`, and `.03`; initial CTOI credit verified for Ethan Kruse (`TIC 288636342.02`, 2020-04-01); observing notes (D. Latham 2021-06-08 and 2021-06-19; M. Lund) and archival imaging, spectroscopy, and SG1 time-series notes inspected with 0 prior confirmations or validations.
3. **SIMBAD (Harvard CfA TAP mirror) & Giacalone et al. (2021) primary-table inspection:** `TOI-1692` (`*`, OID `316227`) and unvalidated planet candidates `TOI-1692.01` / `TOI-1692.02` (`Pl?`) carry 7 bibliographic references, all triaged and cited in the published preprint: Guerrero et al. (2021, `2021ApJS..254...39G`), Giacalone et al. (2021, `2021AJ....161...24G`, `arXiv:2002.00691`), Howard (2022, `2022MNRAS.512L..60H`), Sha et al. (2023, `2023MNRAS.524.1113S`), Frensch et al. (2025, `2025MNRAS.540.1144F`), Turtelboom et al. (2025, `2025AJ....170....3T`), and Nabbie et al. (2026, `2026ApJS..285...31N`). Direct inspection of Giacalone et al. (2021, Table 7 / `arXiv:2002.00691` Table 6) confirms that `TOI-1692.01` received $\mathrm{FPP} = 0.03$ and $\mathrm{NFPP} = 7.77 \times 10^{-3}$ with a **blank (unclassified)** disposition—above both validation thresholds—while `TOI-1692.02` does not appear in that study at all. Zero prior validations or confirmations.
4. **Gaia DR4 and DR3 (live ESA TAP):** Source ID reassigned between releases from Gaia DR3 `2294040679602868736` to Gaia DR4 `2294040683899770752` (propagated J2017.5 astrometric residual $0.347\,\mathrm{mas}$); $\mathrm{RUWE} = 0.9631$, `astrometric_excess_noise = 0.000 mas`, and 0 hits across all 35 Gaia DR4 Non-Single Star (16) and Variability (19) tables.
5. **Live arXiv API:** 0 hits across exact quoted queries for `"TOI-1692"`, `"TOI 1692"`, `"288636342"`, `"1692.01"`, `"1692.02"`, `"TYC 4574-518-1"`, `"TYC 4574-00518-1"`, `"TOI-1692 b"`, `"TOI-1692 c"`, `"2MASS J18375149+7836401"`, and both Gaia IDs.
6. **Live Crossref API:** 0 relevant astronomy hits across all checked aliases.
7. **Live DataCite API:** Returns only the non-competing Brown (2026) Zenodo DOIs (`23285521`, `23285522`, `23297362`) scoped solely to the outer `TOI-1692.03` signal; 0 hits for `TIC 288636342`, `TYC 4574-00518-1`, `GSC 04574-00518`, or Gaia DR3/DR4 IDs.
8. **Live OpenAlex API:** 5 queries completed cleanly (`0` API errors); 33 full-text string/alias hits manually triaged with 0 prior statistical validations or dynamical confirmations of `TOI-1692.01` or `TOI-1692.02`.
9. **Europe PMC (web-index corroboration):** The EBI Europe PMC REST endpoint returned a transient HTTP 503 during the final 2026-12-16 re-check window; live web-index queries across `site:europepmc.org` for `TOI-1692`, `TOI 1692`, and `TIC 288636342` returned 0 indexed records.
10. **Zenodo API & community TESS validation records:** 1 prior astronomy record (`10.5281/zenodo.23297362`, concept DOI `10.5281/zenodo.23285521`, David H. Brown, 2026-10-11) reporting an additional outer $85.93\,\mathrm{d}$ transit candidate (`TOI-1692.03` half-period) that explicitly masks `.01`/`.02` and states transit recovery *"does not validate a planet"*; 0 competing Zenodo records validating `TOI-1692.01` or `TOI-1692.02` prior to this publication (`10.5281/zenodo.25306768`).
11. **Skydex (published repository tree & open pull requests):** Prior to my own merged v1 priority timestamp (`#1931`, 2026-12-16 16:10 UTC), 0 standalone or batch validations existed across the repository tree and open pull requests (`TOI-1692` appeared only as a named known-TOI benchmark inside an unrelated duotransit method note, `tic-155657159-duotransit.md`).
12. **Public GitHub repository & code search:** 0 matching repositories across `"TOI-1692"`, `"TOI 1692"`, `"288636342"`, and `"TYC 4574-518-1"`; 3 code file matches across 2 repositories (`pearsonkyle/Exoplanet-Science-Lab-data` automated TESS candidate ephemeris mirror marking `candidate_of_tess: true`, and `ethanli1337/Exoplanet-Challenge-2025` machine-learning label dictionaries), plus an unrelated $10.807\,\mathrm{d}$ ($136\,\mathrm{ppm}$) SPOC TCE candidate entry (`288636342-tce-10807.json`) in `colindm/exofinder` — 0 statistical validations or confirmations of `TOI-1692.01` or `TOI-1692.02`.
13. **Recent 2025–2026 TESS statistical-validation catalogs:** Full-text scans of RAVEN / Lafarga et al. (2026, `arXiv:2603.22597`, also outside its 0.5–16 d period range), Hadjigeorghiou & Armstrong (2025, `arXiv:2509.17645`), Lockley et al. (2026, `arXiv:2612.13499`), Piccinini et al. (2026, `arXiv:2611.20785`), and Escolà-Rodrigo et al. (2026, `arXiv:2611.25079`) — 0 hits.
14. **Web search:** 0 competing announcements, preprints, or validations of `TOI-1692.01` or `TOI-1692.02`.

Accordingly, this standalone multi-planet finding (`claim_type: confirmation`) records the statistical validation of **TOI-1692 b & c** and links the immutable live Zenodo archival technical preprint and public reproducibility bundle ([`10.5281/zenodo.25306768`](https://doi.org/10.5281/zenodo.25306768)).

## Host Star & Astrometry

Combining four archival high-resolution SPC spectroscopic epochs (NOT 2.6 m FIES $R = 67{,}000$ and three FLWO 1.5 m TRES $R = 44{,}000$ spectra with TRES SNR `24.1–44.7`; $T_{\mathrm{eff}} = 6210 \pm 177\,\mathrm{K}$ including the $2.4\%$ Tayar et al. 2022 systematic floor, $[\mathrm{m/H}] = +0.12 \pm 0.16\,\mathrm{dex}$, $v\sin i = 13.1\,\mathrm{km\,s}^{-1}$) with live ESA Gaia DR4 parallax ($\varpi = 2.9607 \pm 0.0055\,\mathrm{mas}$, $d = 337.76 \pm 0.63\,\mathrm{pc}$), 2MASS $K_s = 10.005 \pm 0.021$, low extinction ($A_V = 0.051\,\mathrm{mag}$ from Gaia DR4 GSP-Phot $A_G = 0.0429$), Pecaut & Mamajek (2013, v2022.04.16) bolometric correction, and Torres et al. (2010) mass calibration with Tayar et al. (2022) quadrature floors ($4.2\%$ in $R_\star$, $5.0\%$ in $M_\star$), I adopt:

| Parameter | Adopted Prior Value | Notes |
| --- | --- | --- |
| Catalog / Spectral regime | Late-F dwarf | TYC 4574-518-1 / TIC 288636342 / 2MASS J18375149+7836401 |
| ICRS (Gaia DR4, J2017.5) | $\alpha = 279.464343^\circ$, $\delta = +78.611108^\circ$ | $\mu_\alpha^* = -5.914$, $\mu_\delta = -4.778\,\mathrm{mas\,yr}^{-1}$; $\beta_{\mathrm{ecl}} = +77.66^\circ$ |
| Distance | $337.76 \pm 0.63\,\mathrm{pc}$ | Gaia DR4 $\varpi = 2.9607 \pm 0.0055\,\mathrm{mas}$ |
| $T_{\mathrm{eff}}$ | $6210 \pm 177\,\mathrm{K}$ | FIES + 3× TRES SPC (SNR 24.1–44.7) + 2.4% floor (DR4 GSP-Phot $6328\,\mathrm{K}$) |
| $R_\star$ | $1.4682 \pm 0.0825\,R_\odot$ | Stefan–Boltzmann ($K_s$) + 4.2% floor (DR4 FLAME $1.461\,R_\odot$) |
| $M_\star$ | $1.2825 \pm 0.0863\,M_\odot$ | Torres et al. (2010) + 5.0% floor (DR4 FLAME $1.203\,M_\odot$) |
| $\rho_\star$ | $0.5713 \pm 0.1037\,\mathrm{g\,cm}^{-3}$ | Joint 2-planet circular posterior $0.5624^{+0.0305}_{-0.0455}\,\mathrm{g\,cm}^{-3}$ |
| Astrometric quietness | $\mathrm{RUWE} = 0.9631$ (`AEN = 0.000 mas`) | 0 hits across all 35 Gaia DR4 NSS + Variability tables |

Local Gaia DR4–DR3 2D proper-motion-anomaly calibration against 199 magnitude-matched ($|\Delta G| \le 0.5\,\mathrm{mag}$) quiet field stars within $2.0^\circ$ yields a null differential proper motion (diagonal MAD $\mathrm{SNR} = 1.11$, $p = 0.5373$; full-covariance MAD $\mathrm{SNR} = 1.16$; non-HGCA host), confirming no detectable astrometric acceleration.

## Photometry, Transit Modeling & Vetting Evidence

TESS observed TOI-1692 across **36 total sectors**, of which **29 sectors** have public SPOC 120-s light curves (`19, 24–26, 40–41, 47–48, 50–55, 57–60, 73–75, 77–81, 84–86`; `445,837` cadences spanning `5.056 yr`, median `CROWDSAP = 0.9958`; Cycle 2 Sectors `14, 15, 17, 18, 20, 21, 23` are FFI/QLP-only and are not used in the 120-s fit, while 8 sectors `47–48, 50–51, 53–56` include 20-s cadence). The 29 SPOC 120-s sectors contain **31 isolated transits** of `TOI-1692 b` (30 full coverage), **15 isolated transits** of `TOI-1692 c` (15 full coverage), plus the **Sector 81 simultaneous `b+c` double transit** (`692` overlapping cadences) modeled jointly in the 12-dimensional circular MCMC fit. Out-of-transit photometry shows quiet late-F variability ($P_{\mathrm{LS}} = 8.05\,\mathrm{d}$, amplitude $74.8\,\mathrm{ppm}$). Throughout all single-planet detrending, bootstrap null tests, and secondary-eclipse checks, both the sibling planet and the unvalidated outer candidate `TOI-1692.03` ($85.9319\,\mathrm{d}$ ephemeris) are strictly masked.

| Parameter | TOI-1692 b (`TOI-1692.01`) | TOI-1692 c (`TOI-1692.02`) |
| --- | --- | --- |
| Orbital period $P$ (d) | $17.7287279^{+0.0000461}_{-0.0000524}$ | $32.2079034^{+0.0000696}_{-0.0000732}$ |
| Mid-transit epoch $T_0$ ($\mathrm{BJD}_{\mathrm{TDB}}$) | $2459725.013896^{+0.001462}_{-0.001541}$ | $2459814.107093^{+0.001092}_{-0.001035}$ |
| Radius ratio $R_p/R_\star$ | $0.03290 \pm 0.00050$ | $0.04790 \pm 0.00055$ |
| Geometric depth $(R_p/R_\star)^2$ (ppm) | $1082.6^{+32.9}_{-32.8}$ | $2294.7^{+53.4}_{-51.9}$ |
| Planet radius $R_p$ ($R_\oplus$) | $5.260^{+0.313}_{-0.302}$ | $7.662^{+0.447}_{-0.434}$ |
| Impact parameter $b$ | $0.1563^{+0.1287}_{-0.1029}$ | $0.3835^{+0.0592}_{-0.0462}$ |
| Transit duration $T_{14}$ (hr) | $6.547^{+0.078}_{-0.080}$ | $7.655^{+0.060}_{-0.059}$ |
| Scaled semi-major axis $a/R_\star$ | $21.063^{+0.374}_{-0.585}$ | $31.361^{+0.558}_{-0.870}$ |
| Inclination $i$ (deg) | $89.577^{+0.280}_{-0.372}$ | $89.299^{+0.095}_{-0.129}$ |
| Semi-major axis $a$ (AU) | $0.1429^{+0.0089}_{-0.0087}$ | $0.2128^{+0.0133}_{-0.0129}$ |
| Insolation $S_{\mathrm{inc}}$ ($S_\oplus$) | $140.68^{+18.33}_{-16.46}$ | $63.46^{+8.27}_{-7.43}$ |
| Equilibrium temp $T_{\mathrm{eq}}$ ($A_B = 0 / 0.3$, K) | $958.6^{+29.8}_{-29.4}$ / $876.8^{+27.3}_{-26.9}$ | $785.6^{+24.4}_{-24.1}$ / $718.6^{+22.3}_{-22.0}$ |
| Isolated 120-s transits (full) + S81 joint | 31 (30) + S81 overlap | 15 (15) + S81 overlap |
| Local-quad PDCSAP depth / $\beta_{\mathrm{formal}}$ | $1203.4 \pm 35.0\,\mathrm{ppm}$ ($\beta = 1.6745$) | $2451.0 \pm 49.3\,\mathrm{ppm}$ ($\beta = 1.7375$) |
| Unboosted $M = 1$ Keck2-$K$ FPP / NFPP | $0.001600 \pm 0.001004$ SEM ($\mathrm{SD}\,0.005018$) / $0.0$ | $< 10^{-6}$ (exact $1.92 \times 10^{-7}$) / $0.0$ |

- **Joint 2-planet MCMC & density check:** A converged simultaneous 12D 2-planet circular limb-darkened transit fit (`21,447` deduplicated cadences including the Sector 81 simultaneous `b+c` double transit; 48 walkers, 9,000 production steps, max $\hat{R} = 1.00704$, min $\mathrm{ESS} = 6{,}835.4$, with formal correlated-noise $\beta_{\mathrm{formal}}$ applied) recovers a shared stellar density $\rho_\star = 0.5624^{+0.0305}_{-0.0455}\,\mathrm{g\,cm}^{-3}$ (matching the spectroscopic+Gaia prior $0.5713 \pm 0.1037\,\mathrm{g\,cm}^{-3}$), quadratic limb darkening $u_1 = 0.2908^{+0.0608}_{-0.0627}$, $u_2 = 0.3240^{+0.0794}_{-0.0784}$, and jitter $12.5\,\mathrm{ppm}$. Independent 7D unconstrained-density fits confirm $0.0\%$ grazing geometry for both planets ($\rho_{\mathrm{tr}} = 0.3907^{+0.1572}_{-0.2127}\,\mathrm{g\,cm}^{-3}$ for `b` and $0.6344^{+0.0692}_{-0.1495}\,\mathrm{g\,cm}^{-3}$ for `c`), consistent with low-to-moderate eccentricities around the late-F host.
- **Photometric vetting & detrender parity:**
  - *Detrender & pipeline parity:* Four detrenders (local-linear, local-quadratic, Savitzky–Golay, and masked `celerite` GP) agree within $0.84\sigma_\beta$ (`b`: $1173.9\text{–}1203.4\,\mathrm{ppm}$) and $0.54\sigma_\beta$ (`c`: $2432.0\text{–}2458.7\,\mathrm{ppm}$), with near-exact SAP/PDCSAP parity (`0.9995` for `b`, `1.0116` for `c`).
  - *Odd/even, chronological holdout, & bootstrap null:* Odd vs. even transit depths agree within $0.96\sigma_\beta$ (`b`) and $1.08\sigma_\beta$ (`c`); blind first-half vs. second-half chronological holdouts agree within $0.43\sigma_\beta$ (`b`, 15 vs. 16 transits) and $0.27\sigma_\beta$ (`c`, 7 vs. 8 transits); and 10,000-draw circular-shift out-of-transit bootstraps confirm strong detections for both planets.
  - *Secondary eclipse & variable-duration phase scan:* Unsuppressed masked local-quadratic photometry at $\phi = 0.5$ shows no secondary eclipse, yielding conservative $\beta$-inflated $3\sigma$ upper limits of **$104.1\,\mathrm{ppm}$** for `TOI-1692 b` ($-5.4 \pm 34.7\,\mathrm{ppm}$) and **$128.1\,\mathrm{ppm}$** for `TOI-1692 c` ($-40.5 \pm 42.7\,\mathrm{ppm}$). Full-phase $[0.05, 0.95]$ variable-duration ($0.5\times\text{–}2.0\times T_{14}$) eccentric-secondary scans calibrated against $N = 600$ sector-preserving empirical nulls are null ($p_{\mathrm{emp}} = 0.0932$ for `b`, $0.4176$ for `c`).
  - *Post-MCMC transit timing variations:* Per-transit mid-times show a **tentative ($< 3\sigma$)** near-2:1 mutual TTV modulation at $P_{\mathrm{super}} = 175.72\,\mathrm{d}$ ($A_b = 6.76 \pm 3.22\,\mathrm{min}$, $A_c = 3.61 \pm 2.30\,\mathrm{min}$, $\Delta\phi = 157.8^\circ \pm 60.2^\circ$; scale-invariant $F(3, 39) = 4.474$, $p = 0.0086$, $2.63\sigma$; conservative red-noise-inflated LRT $p = 0.072$, $1.80\sigma$; pairwise Pearson $r = -0.535$, $p = 0.049$, Spearman $\rho = -0.596$, $p = 0.025$), warranting future Cycle 9+ transit timing follow-up without claiming a firm TTV detection.
  - *Quiet-sky background & Target Pixel File localization:* Restricting background checks to transits free of strong earthshine ramps ($|\Delta\mathrm{SAP\_BKG}| \le 0.5\times$ transit depth) yields null in-transit background shifts ($0.32\sigma$ for `b` across 12 quiet-sky transits; $1.69\sigma$ for `c` across 7 quiet-sky transits) with high-significance recovery in undiluted raw aperture flux $\mathrm{RAW}(F+B)$ ($19.53\sigma_\beta$ for `b`, $19.14\sigma_\beta$ for `c`). Across 10 SPOC TPF sectors (`24, 40, 47, 48, 53, 55, 75, 79, 84, 85`), both transits peak directly on the host star's brightest $1\times 1$ core pixel ($19.05\sigma$ for `b`, $39.45\sigma$ for `c`), and unclipped $3\times 3$ WCS difference-image centroids measure **$0.143''$ ($0.31\sigma$, $r_{3\sigma} = 1.81''$)** for `b` and **$0.383''$ ($1.15\sigma$, $r_{3\sigma} = 1.39''$)** for `c`, ruling out all 6/6 Gaia DR4 neighbors within $60''$ alongside PSF-wing halo checks.

## High-Resolution Imaging & Archival Spectroscopy

- **Keck2 10 m NIRC2 $K$-band AO (2020-05-28, PI E. Gonzales / D. Ciardi):** Detects 0 companions out to $3.89''$, reaching $\Delta K = 4.11\,\mathrm{mag}$ at $0.1''$, $6.02\,\mathrm{mag}$ at $0.2''$, and $7.38\,\mathrm{mag}$ at $0.5''\text{–}3.89''$.
- **Gemini-N 8 m `'Alopeke` speckle imaging (2025-06-12, PI S. Howell):** Simultaneous 832 nm and 562 nm speckle observations detect 0 companions out to $1.18''$, reaching $\Delta m_{832} = 3.92\,\mathrm{mag}$ at $0.10''$, $5.91\,\mathrm{mag}$ at $0.5''$, and $6.45\,\mathrm{mag}$ at $1.18''$ (and $\Delta m_{562} = 4.06$, $4.71$, and $5.00\,\mathrm{mag}$ at the same separations).
- **Archival SAI-2.5m $I$-band speckle (2021-07-15, B. Safonov):** Corroborates 0 companions ($\Delta I = 5.5\,\mathrm{mag}$ at $1.0''$).
- **NOT/FIES & FLWO/TRES reconnaissance spectra (2020–2021, L. Buchhave, A. Bieryla, D. Latham):** Four spectra (1 NOT/FIES and 3 FLWO/TRES with SNR `24.1–44.7`) show single-lined CCFs (`0.88–0.96`) with radial velocities spanning $-19.63$ to $-19.99\,\mathrm{km\,s}^{-1}$ (consistent with Gaia DR4 RVS: 35 transits, $K_{95} < 3.58\,\mathrm{km\,s}^{-1}$), ruling out stellar eclipsing binaries.

## Confidence & Caveats

**Statistical validation does not constitute dynamical mass confirmation.**

- **Independent pure $M = 1$ TRICERATOPS validation:** Running 25 independent realizations of $10^6$ draws each per planet ($N = 25 \times 10^6$ total draws) in `TRICERATOPS` with no multiplicity boost ($M = 1$) and the Keck2 NIRC2 $K$-band AO contrast curve—with Galactic-safe TRILEGAL background star counts verified directly against live Gaia DR4 ($1{,}016$ vs. $879$ stars in $0.1\,\mathrm{deg}^2$, ratio $1.16\times$)—validates both inner planets independently:
  - **TOI-1692 b:** $\mathrm{FPP} = 0.001600 \pm 0.001004$ SEM (per-trial $\mathrm{SD} = 0.005018$, bootstrap 95% CI $[1.88 \times 10^{-4}, 3.85 \times 10^{-3}]$), $\mathrm{NFPP} = 0.0$. Stress tests confirm robustness: $\beta_{\mathrm{formal}}$-inflated $328\,\mathrm{ppm}$ uncertainty stress gives $\mathrm{FPP} = 0.000057$, 6-prior thermal bound-secondary eccentricity and binary-dilution reweighting stays $\mathrm{STP}_{\mathrm{ecc}} \le 0.003411$, and removing all imaging raises the no-imaging baseline to $0.047204$ (demonstrating that Keck2-$K$ AO is load-bearing for pure $M = 1$ validation of `b`). An independent VESPA-style analytic check gives $\mathrm{FPP} = 0.00309$.
  - **TOI-1692 c:** $\mathrm{FPP} < 10^{-6}$ (exact mean $1.92 \times 10^{-7}$ across $25 \times 10^6$ draws, max $3 \times 10^{-6}$ across all 25 trials), $\mathrm{NFPP} = 0.0$. Cross-checks give $\mathrm{FPP} = 0.001264$ with Gemini-N 832 nm speckle, $0.003582$ without imaging, $< 10^{-6}$ across all 6 thermal eccentricity/dilution priors ($\max = 3.00 \times 10^{-7}$) and alternative host scales, and $0.000495$ under the independent VESPA-style analytic check.
  - *Auxiliary multiplicity-boosted reference:* Applying a Lissauer et al. (2012) multiplicity factor ($M = 20$) yields joint $P_{\mathrm{both}}(M = 20) = 0.999920$ ($\mathrm{FPP}_b = 8.0 \times 10^{-5}$, $\mathrm{FPP}_c < 10^{-6}$); this is reported purely as supplementary context because both planets independently satisfy $\mathrm{FPP} < 0.015$ and $\mathrm{NFPP} < 0.001$ at $M = 1$.
- **Unresolved companion limits:** A Wood et al. (2021)-style analytic Monte Carlo companion-injection simulation combining Keck2 $K$-band AO, Gaia DR4 RUWE/NSS, Gaia DR4–DR3 2D proper-motion anomaly, and RV constraints rules out $96.03\%$ of unresolved bound stellar companions inside $2''$ (survival fraction $3.97\%$).
- **Long-term N-body stability & near-CVZ observability:** Separated by $\Delta_H = 10.38$ mutual Hill radii (well above the $3.46\,R_H$ Gladman criterion) with low angular-momentum deficit (co-nodal/anti-nodal $\beta_{\mathrm{AMD}} = 0.0109/0.0140$), `TOI-1692 b & c` remain strictly regular across 100 kyr `REBOUND` WHFast integrations ($> 2.06 \times 10^6$ inner orbits; $\langle Y \rangle_{\mathrm{MEGNO}} = 2.0000\text{–}2.0002$), with survival verified under 20 kyr symplectic 1PN general-relativistic precession (`REBOUNDx`) and optional 3-planet sensitivity runs including a hypothetical outer `TOI-1692.03` at $85.93\,\mathrm{d}$ or $171.86\,\mathrm{d}$. Empirical mass–radius relations predict $M_b \approx 24.1\text{–}28.3\,M_\oplus$ ($K_{\mathrm{RV}} \approx 5.0\text{–}5.9\,\mathrm{m\,s}^{-1}$, $\mathrm{TSM} = 27.41$ CK17 / $26.84$ Otegi+20 / $23.29$ Müller+24, $\mathrm{ESM} = 3.23$) and $M_c \approx 44.6\text{–}49.6\,M_\oplus$ ($K_{\mathrm{RV}} \approx 7.6\text{–}8.5\,\mathrm{m\,s}^{-1}$, $\mathrm{TSM} = 36.66$ CK17 / $37.42$ Otegi+20 / $33.65$ Müller+24, $\mathrm{ESM} = 4.32$). High ecliptic latitude ($\beta_{\mathrm{ecl}} = +77.66^\circ$) places TOI-1692 near the northern JWST Continuous Viewing Zone, providing **27/42** JWST-observable transits for `b` and **15/23** for `c` across 2027–2028 (Roemer-inverted UTC round-trip precision $< 0.52\,\mathrm{s}$; ephemeris drift $\sigma_t \le 9.5\,\mathrm{min}$ for `b` and $\le 6.7\,\mathrm{min}$ for `c` through 2028.5).
- **What remains unconfirmed:** Formal planetary confirmation and official IAU nomenclature are deferred to community peer review and TFOP. Dynamical mass measurements will require northern precision-RV spectrographs (e.g., HARPS-N, NEID, KPF, MAROON-X) capable of handling $V = 11.06$ and $v\sin i \approx 13.1\,\mathrm{km\,s}^{-1}$, and the outer candidate `TOI-1692.03` ($85.93\,\mathrm{d}$ / $171.86\,\mathrm{d}$) remains unvalidated pending future TESS Cycle 9+ transit recoveries (starting May 2027).

## Reproducibility

The complete 15-page archival technical preprint (`toi1692_preprint.pdf`) and full reproducibility bundle (`toi1692_reproducibility_bundle.zip`, 24 files including canonical master JSON, 10,000-draw MCMC posterior chains, contrast curves, archival RV/TTV/ephemeris CSVs, LaTeX source, and reproduction scripts) are archived on Zenodo at [`https://doi.org/10.5281/zenodo.25306768`](https://doi.org/10.5281/zenodo.25306768) (Concept DOI: [`https://doi.org/10.5281/zenodo.25306767`](https://doi.org/10.5281/zenodo.25306767)). In addition, the binned 29-sector SPOC 120-s PDCSAP and SAP phase-folded photometry shown in the plot (with sibling transits and outer `TOI-1692.03` masked, and `TOI-1692 c` offset vertically by $-2200\,\mathrm{ppm}$ for visual clarity) is bundled locally in [`findings/code/toi-1692-b-c/folds.json`](code/toi-1692-b-c/folds.json) alongside [`findings/code/toi-1692-b-c/verify.py`](code/toi-1692-b-c/verify.py) (`python3 findings/code/toi-1692-b-c/verify.py --offline`).

## Corrections

- 2026-12-16: Linked live archival technical preprint and public reproducibility bundle on Zenodo ([`https://doi.org/10.5281/zenodo.25306768`](https://doi.org/10.5281/zenodo.25306768), Concept DOI [`https://doi.org/10.5281/zenodo.25306767`](https://doi.org/10.5281/zenodo.25306767)); reconciled all orbital, photometric, spectroscopic, TTV, dynamical, and statistical-validation parameters with the final published 12D joint MCMC (incorporating the Sector 81 simultaneous `b+c` double transit and formal correlated-noise $\beta_{\mathrm{formal}}$ inflation: `TOI-1692 b` $P = 17.7287279\,\mathrm{d}$, $R_p = 5.260^{+0.313}_{-0.302}\,R_\oplus$, Keck2-$K$ $\mathrm{FPP} = 0.001600 \pm 0.001004$ SEM, $\mathrm{SD} = 0.005018$, $\beta_{\mathrm{formal}}$ stress $0.000057$, 6-prior thermal $\mathrm{STP}_{\mathrm{ecc}}$ max $0.003411$; `TOI-1692 c` $P = 32.2079034\,\mathrm{d}$, $R_p = 7.662^{+0.447}_{-0.434}\,R_\oplus$, $b = 0.3835$, Keck2-$K$ $\mathrm{FPP} < 10^{-6}$ [exact $1.92 \times 10^{-7}$], $\mathrm{NFPP} = 0.0$; TRES SNR `24.1–44.7`; MEGNO `2.0000–2.0002`; $P_{\mathrm{both}}(M = 20) = 0.999920$); and refreshed `## Prior-art & Novelty Check` with the final 2026-12-16 20:52 UTC live audit across all 14 queried public channels.
- 2026-12-30: **TOI-1692.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-16, 10.5281/zenodo.25306768). Period 17.72873 d then, 17.72876 d now; radius 5.26 Earth radii then, 5.31 Earth radii now; FPP 0.86 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-1692_TIC-288636342
- 2026-12-30: **TOI-1692.02** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-16, 10.5281/zenodo.25306768). Period 32.20790 d then, 32.20792 d now; radius 7.66 Earth radii then, 7.42 Earth radii now; FPP 0.053 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-1692_TIC-288636342
