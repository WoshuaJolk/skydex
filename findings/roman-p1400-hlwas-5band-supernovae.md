---
id: roman-p1400-hlwas-5band-supernovae
name: "Roman HLWAS 5-Band Supernovae (lead: AT 2026aslu)"
batch_count: 4
short_description: "Four newly registered 5-band Roman HLWAS supernovae (AT 2026aslu-aslx) in an 18-SN census across 10.49 deg^2"
claim: "A five-band (F087-F213) search of 99.8 million detections across 10.49 deg^2 of public Roman Program 01400 HLWAS imaging vetted against >27.0 AB Subaru HSC-SSP PDR3 pixels yields 18 archival-pixel-verified supernovae, including four newly registered WIS-TNS discoveries (AT 2026aslu, AT 2026aslv at z_spec = 0.65155, AT 2026aslw corroborated by 7 Rubin detections, and AT 2026aslx; Bulk #303765)."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Near infrared astronomy
  - Transient sources
moving: false
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2026aslu host pair · Legacy DR10 pre-explosion"
  fov_arcsec: 24
  figure: findings/assets/roman-p1400-hlwas-5band-supernovae/figure.webp
  figure_caption: "Five-band Roman WFI (F087-F213) detections and pre-2021 Subaru HSC-SSP PDR3 baselines for AT 2026aslu-aslx."
coords:
  ra_deg: 35.438879
  dec_deg: -3.320721
identifiers:
  - AT 2026aslu
  - AT 2026aslv
  - AT 2026aslw
  - AT 2026aslx
  - Roman J022145.33-031914.6
  - Roman J021951.00-055642.2
  - Roman J022522.74-052502.5
  - Roman J021954.49-061030.2
summary_rows:
  - label: New TNS discoveries
    value: "4 five-band SNe"
    dim: "AT 2026aslu-aslx (Bulk #303765)"
  - label: Total verified census
    value: "18 supernovae"
    dim: "4 new + 5 TNS recoveries + 9 5-band SEDs"
  - label: Survey footprint
    value: "10.49 deg^2 (2,355 skycells)"
    dim: "Roman PID 01400, 99.8M detections"
  - label: Brightest new SN
    value: "AT 2026aslu (F106 = 21.87)"
    dim: "AT 2026aslv host z_spec = 0.65155"
reproduce:
  files:
    - path: findings/code/roman-p1400-hlwas-5band-supernovae/hlwas_18_verified_supernovae.csv
      label: Complete 18-supernova 5-band Roman HLWAS catalog (4 new + 14 prior/cross-matched)
  data_inputs: "Public NASA Roman WFI Program 01400 Level-3 catalogs (MAST), Subaru HSC-SSP PDR3 cutouts, ESO VISTA VIDEO DR5, and Rubin Fink alerts."
credit:
  observed_by: "NASA Roman Space Telescope (Program 01400), Subaru HSC-SSP, Vera C. Rubin Observatory"
  measured_by: "Ayan Mitra, Phuong M. Cao (@pmcao)"
  found_by: "Ayan Mitra, Phuong M. Cao (@pmcao)"
data:
  survey: "NASA Roman Space Telescope WFI HLWAS"
  release: "Program 01400 (2026 Dec 23-27)"
  usage_rules: "Public NASA/STScI MAST data"
---

## Summary

Searching all `99,820,912` detections (`S/N >= 5`) across `2,355` five-band skycells (`10.49 deg^2`) of public Roman Program `01400` (`F087, F106, F129, F146, F213`) using rest-frame optical peaks (`F106`/`F129`) paired with a Rayleigh-Jeans drop into `F213` (`F129 - F213 <= -0.14 mag`) and direct pre-2021 Subaru `8.2 m` HSC-SSP PDR3 (`>27.0 AB`) pixel vetting yields **18 verified supernovae**:

1. **Four newly registered WIS-TNS discoveries (`2026-12-28 UTC`, Bulk `#303765`, `0` prior matches in TNS, SIMBAD, SkyDex, XMM/Chandra, Quaia, VSX, FIRST/VLASS, or SkyBoT):**
   - **AT 2026aslu** (`Roman J022145.33-031914.6`, `35.438879, -3.320721`, `#342549`): `F087=21.95, F106=21.87, F129=22.05, F146=22.18, F213=23.01 AB` (`10` detections, `14.1 mas` RMS), `1.12"` on an interacting galaxy pair (`z_phot = 0.388`).
   - **AT 2026aslv** (`Roman J021951.00-055642.2`, `34.962486, -5.945069`, `#342550`): `F087=22.92, F106=22.71, F129=22.85, F146=22.96, F213=23.48 AB` (`18` detections, `13.2 mas` RMS), `2.73"` SE of `SDSS J021950.90-055639.9` (`z_spec = 0.65155`, `M_R ~ -20.3 AB`).
   - **AT 2026aslw** (`Roman J022522.74-052502.5`, `36.344756, -5.417371`, `#342551`): `F087=23.44, F106=23.25, F129=23.35, F146=23.48, F213=23.88 AB` (`66` Roman detections, `12.5 mas` RMS), blank in 2012 VIDEO `J > 24.6` and HSC `> 27.0`, independently detected 7 times by Rubin (`diaObjectId = 171185198354399242`, SuperNNova `0.844`).
   - **AT 2026aslx** (`Roman J021954.49-061030.2`, `34.977027, -6.175049`, `#342552`): `F087=24.62, F106=24.24, F129=24.16, F146=24.22, F213=24.54 AB` (`10` detections, `33.4 mas` RMS), `1.21"` N of an inclined spiral (`z_phot = 0.767 +/- 0.084`).
2. **Five blind WIS-TNS benchmark recoveries:** `AT 2026apxr`, `AT 2026ansg`, `SN 2026aigd`, `AT 2026akgv`, and `AT 2026aljq`.
3. **Nine first five-band SEDs of previously reported two-band candidates:** Matched within `0.01"-0.08"` to Wentao Li `roman-xmm-lss-598-supernova-candidates` (2026-12-25), explicitly credited to Li (2026) and excluded from our `batch_count` and TNS filings.
