---
id: euclid-dr1-edfs-7-rubin-hosts
name: "Euclid DR1 0.1 arcsec Host Morphologies for 7 Rubin EDFS Transients (lead: AT 2026apda)"
batch_count: 7
short_description: "0.1 arcsec Euclid VIS+NISP host morphologies, offsets, and DR1 photo-z for seven Rubin EDFS transients"
claim: "ESA Euclid DR1 0.1 arcsec/px VIS and NISP Y/J/H mosaics and deep-survey MER/PHZ/Zoobot catalogs resolve host galaxies for all seven of our Rubin LSSTCam transients in the Euclid Deep Field South (z_phot = 0.12-1.79), separating clean off-nuclear supernovae (AT 2026apda at 2.13 arcsec in a major merger, AT 2026apmu in a quenched elliptical, AT 2026apla in a face-on spiral) from sub-0.1 arcsec nuclear flares and ruling out strong gravitational lensing in 7/7 hosts."
claim_type: host-galaxy characterization
kind: transient-host-galaxies
uat:
  - Supernovae
  - Galaxy morphology
  - Extragalactic astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2026apda merger host · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/euclid-dr1-edfs-7-rubin-hosts/figure.webp
  figure_caption: "Euclid 0.1 arcsec VIS and NISP Y/J/H host-galaxy cutouts for all seven Rubin LSSTCam EDFS transients."
coords:
  ra_deg: 58.291099
  dec_deg: -50.705732
identifiers:
  - AT 2026apda
  - AT 2026apmu
  - AT 2026apla
  - AT 2026apmz
  - AT 2026apnc
  - AT 2025anfc
summary_rows:
  - label: Hosts resolved
    value: "7 / 7 Rubin EDFS transients"
    dim: "Euclid DR1 MER + PHZ + Zoobot"
  - label: Redshift range
    value: "z_phot = 0.12 to 1.79"
    dim: "NISP grism spe_z_rel <= 0.33 rejected"
  - label: Strong-lens audit
    value: "0 / 7 gravitational lenses"
    dim: "2 close pairs confirmed physical (same z)"
  - label: Extreme offset
    value: "AT 2026apda: 2.13 arcsec"
    dim: "5.3-7.3 kpc in 79% Zoobot major merger"
reproduce:
  files:
    - path: findings/code/euclid-dr1-edfs-7-rubin-hosts/euclid_dr1_edfs_7hosts.csv
      label: Euclid DR1 MER astrometry, offsets, PHZ redshifts, stellar masses, and Zoobot morphologies
  data_inputs: "ESA Euclid DR1 deep-survey MER/PHZ/morphology TAP tables and IRSA DpdMerBksMosaic VIS/Y/J/H cutouts; Rubin LSSTCam WIS-TNS positions."
credit:
  observed_by: "ESA Euclid Space Telescope (DR1 EDFS), Vera C. Rubin Observatory"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "ESA Euclid DR1 + Vera C. Rubin Observatory"
  release: "Euclid DR1 Deep Survey EDFS"
  usage_rules: "Public ESA Euclid DR1 / NASA IRSA data"
---

## Summary

Using `0.1"/px` ESA Euclid VIS and NISP `Y/J/H` background-subtracted mosaics paired with Euclid DR1 deep-survey MER photometry, Zoobot/Sersic morphology, and PHZ physical parameters, we characterize the host galaxies of all seven of our Rubin LSSTCam WIS-TNS discoveries inside the Euclid Deep Field South (EDFS). Because all seven NISP grism entries in `dr1.spectro_z_spe_galaxy_candidates_deep` had low reliability (`spe_z_rel <= 0.33`, below the `>= 0.9` threshold), we adopt Euclid DR1 photometric redshifts (`phz_median` / `phz_mode_1`).

## Key Host Classifications

- **Off-nuclear supernovae:** `AT 2026apda` (`2.131"` / `~5.3-7.3 kpc` SSE in the outer tidal plume of a `merging_merger = 79.4%` major merger at `z_phot = 0.21`), `AT 2026apmu` (`0.499"` / `2.28 kpc` SE in a deeply quenched elliptical, `smooth = 87%`, `log SFR = -2.85`, `z_phot = 0.31`, textbook SN Ia host), and `AT 2026apla` (`0.246"` / `0.53 kpc` in a face-on spiral at `z_phot = 0.12`).
- **Near-nuclear & nuclear flares:** `AT 2026apmz` (`0.090"` in an inclined disk, `z_phot = 0.39`), `AT 2025aney` (`0.029"` / `~120 pc` dead-nuclear in a massive barred spiral, `log M* = 10.56`, `z_phot = 0.27`), `AT 2026apnc` (`0.055"` nuclear flare in a `z ~ 0.59` merger pair whose companion `1.57"` NE shares `mode_1 = 0.591`), and `AT 2025anfc` (`0.103"` QSO/AGN flare at `z_phot = 1.79` with a companion `1.47"` S/SW at `z_phot = 1.81`).
- **Strong-lensing audit:** `0 / 7` strong gravitational lenses — both close companion pairs (`AT 2026apnc` and `AT 2025anfc`) have matched photometric redshifts and are physical mergers/pairs rather than lensed arcs.
