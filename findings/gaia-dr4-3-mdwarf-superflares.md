---
id: gaia-dr4-3-mdwarf-superflares
name: "Three Uncataloged Gaia DR4 M-Dwarf Superflares (lead: AT 2018mxx)"
batch_count: 3
short_description: "Three uncataloged 3.1-3.8 mag M-dwarf superflares (186-428 pc) recovered from Gaia DR4 EpochPhotometry"
claim: "Three previously uncataloged high-amplitude (Delta G = 3.14-3.83 mag) late-M dwarf superflares at 186-428 pc (AT 2018mxx, AT 2016joq, AT 2015ke) are recovered from ESA Gaia DR4 EpochPhotometry with zero prior WIS-TNS, Gaia Science Alerts, AAVSO VSX, or eRASS1 matches and minted on WIS-TNS (Bulk #302315)."
claim_type: new discovery
kind: stellar-flare
uat:
  - Stellar flares
  - M dwarf stars
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  survey: ps1
  cutout_label: "AT 2018mxx M-dwarf field · PS1 reference"
  fov_arcsec: 24
  figure: findings/assets/gaia-dr4-3-mdwarf-superflares/figure.webp
  figure_caption: "Gaia DR4 G/BP/RP superflare light curves and optical cutouts for AT 2018mxx, AT 2016joq, and AT 2015ke."
coords:
  ra_deg: 122.086792
  dec_deg: -47.754839
identifiers:
  - AT 2018mxx
  - AT 2016joq
  - AT 2015ke
summary_rows:
  - label: Superflares found
    value: "3 late-M dwarfs (186-428 pc)"
    dim: "AT 2018mxx, AT 2016joq, AT 2015ke"
  - label: Flare amplitudes
    value: "Delta G = 3.14 to 3.83 mag"
    dim: "18x to 34x optical brightening"
  - label: Double burst
    value: "AT 2016joq (2016 + 2018)"
    dim: "peak G = 15.214 at 362 pc"
  - label: Archive clearance
    value: "0 prior TNS, GSA, VSX, eRASS1"
    dim: "WIS-TNS Bulk #302315 (Reports 339684/87/88)"
reproduce:
  files:
    - path: findings/code/gaia-dr4-3-mdwarf-superflares/gaia_dr4_3_mdwarf_superflares.csv
      label: Astrometry, distances, peak G magnitudes, and amplitudes of all 3 superflares
  data_inputs: "ESA Gaia DR4 EpochPhotometry, DECaPS2/PS1 cutouts, and WIS-TNS certificates."
credit:
  observed_by: "ESA Gaia (DR4), DECaPS2, Pan-STARRS1"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 EpochPhotometry"
  usage_rules: "Public ESA Gaia DR4 archive"
---

## Summary

Mining ESA Gaia DR4 `EpochPhotometry` for pre-2020 uncataloged optical outbursts recovers **three large-amplitude (`Delta G = 3.14-3.83 mag`) M-dwarf superflares** (`AT 2018mxx`, `AT 2016joq`, and `AT 2015ke`), all absent from WIS-TNS (`30"`), Gaia Science Alerts, AAVSO VSX, and eRASS1 (`Bulk #302315`, 2026-12-24).

## Targets

- **AT 2018mxx** (`Gaia DR4 5519182547600033664`, `d = 428 pc`, `#339684`): `Delta G = 3.83 mag` superflare peaking at `G = 15.706` (`2018-04-18 09:41 UTC`).
- **AT 2016joq** (`Gaia DR4 3209842159398267008`, `d = 362 pc`, `#339687`): Double-bursting M dwarf (`2016-09-18` `G = 15.695` and `2018-03-23` peak `G = 15.214`, `Delta G = 3.14 mag`).
- **AT 2015ke** (`Gaia DR4 292205041966886528`, `d = 186 pc`, `b = -36.3 deg`, `#339688`): High-latitude M-dwarf superflare reaching `G = 16.519` (`Delta G = 3.67 mag`, `2015-02-18 12:53 UTC`).
