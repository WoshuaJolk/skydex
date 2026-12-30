---
id: euclid-dr1-wide-j061153-cluster-lens
name: "EUCL J061153.73-352751.36: Group-Scale Blue Arc Candidate in Euclid DR1 Wide"
batch_count: null
short_description: "Curved blue tangential arc at 3.15 arcsec from a z_phot = 0.52 group BCG in Euclid DR1 Wide"
claim: >-
  Euclid DR1 Wide 4-band imaging (VIS, Y, J, H) reveals a curved blue tangential arc at r = 3.15 arcsec
  (VIS SNR = 255.7, SIE theta_E = 1.71 arcsec, mu_tot = 10.5) around a group BCG (z_phot = 0.52) at
  RA = 92.973862 deg, Dec = -35.464268 deg; the arc is 0.94 mag bluer than the BCG in VIS-H. No match was found
  on 2026-12-25 in the catalogs checked, and it remains a strong-lens candidate pending spectroscopy.
claim_type: new discovery
status: candidate
kind: strong-lens-candidate
uat:
  - Strong gravitational lensing
  - Galaxy clusters
  - Gravitational lensing
moving: false
discoverer: "Samuel De Queiroz (@seryn33)"
discovered_date: "2026-12-20"
viewer: figure
images:
  cutout: null
  fov_arcsec: 18
  survey: auto
  figure: findings/assets/euclid-dr1-wide-j061153-cluster-lens/audit.webp
  figure_caption: "Euclid DR1 H/Y/VIS RGB cutout (18.1 arcsec) and 12.1 arcsec RGB plus VIS zoom of EUCL J061153.73-352751.36, showing the blue tangential arc at r = 3.15 arcsec (dashed circle: theta_E = 1.71 arcsec)."
coords:
  ra_deg: 92.973862
  dec_deg: -35.464268
  epoch_mjd: null
identifiers:
  - EUCL J061153.73-352751.36
  - Euclid DR1 MER -929738624354642680
  - WISEA J061153.77-352751.4
summary_rows:
  - label: "Lens BCG redshift"
    value: "z_phot = 0.52"
    dim: "BCG VIS = 19.43, H = 17.42"
  - label: "Einstein radius"
    value: "theta_E = 1.71 arcsec"
    dim: "blue arc at r = 3.15 arcsec"
  - label: "Arc color contrast"
    value: "Delta(VIS-H) = -0.936 mag"
    dim: "arc VIS-H = 0.929 vs BCG 1.865"
  - label: "Model Delta BIC"
    value: "+1086.9 (2-disk)"
    dim: "+1540.4 (1-disk); 5466 VIS pixels"
  - label: "Magnification"
    value: "mu_tot = 10.51"
    dim: "SIE e = 0.468, |gamma_ext| = 0.068"
credit:
  observed_by: "ESA Euclid mission (Euclid Consortium / NASA DR1)"
  measured_by: "Samuel De Queiroz (@seryn33)"
  found_by: "Samuel De Queiroz (@seryn33)"
data:
  survey: "ESA Euclid DR1 Wide Survey (VIS, NIR_Y, NIR_J, NIR_H; MER & PHZ)"
  release: "Euclid DR1 (tile 102035035)"
  usage_rules: "Public ESA Euclid DR1 archive data"
known_check:
  date: "2026-12-25"
  sources:
    - "29,465-object local known-lens compilation (nearest 435.6 arcsec), 13 DES/Legacy/KiDS/SuGOHI VizieR lens catalogs, NASA ADS"
    - "macrogrants/skydex (upstream/main at 194608e98, plus open and closed pull requests)"
    - "SIMBAD Harvard mirror sim-coo, 30 arcsec: HTTP 200, 0 astronomical objects (2026-12-25)"
  result: "No match found on 2026-12-25 in the catalogs checked (nearest compiled lens 435.6 arcsec away)."
reported_to: "not yet"
---

## Plain-language summary
Euclid DR1 space imaging shows a short, curved blue arc lying 3.15 arcseconds from the brightest galaxy of a z_phot = 0.52 galaxy group. The arc is nearly one magnitude bluer than the red central galaxy, and a gravitational-lens model reproduces it far better than an unlensed galaxy, so it is a strong-lens candidate.

## Introduction
Group-scale tangential arcs magnify background galaxies and constrain the mass of the deflector and its satellites. This system was prepared on a fork branch on 2026-12-20 but was never opened as a pull request on macrogrants/skydex.

## Methods
A giant-arc search across 2,077 rich red-sequence groups and clusters from Euclid DR1 Wide flagged this system. Vetting used 4-band PSF-matched photometry (VIS, Y, J, H) and lenstronomy modeling on 5,466 VIS pixels, comparing an SIE + external shear + 3 red-member SIS model with unlensed 1-disk and 2-disk baselines via Delta BIC. Catalog checks covered the local known-lens compilation, VizieR lens catalogs, NASA ADS, Skydex, and SIMBAD, with a live SIMBAD and Skydex recheck on 2026-12-25.

## Results
At r = 3.15 arcsec from the BCG (z_phot = 0.52) lies a curved blue tangential arc (VIS SNR = 255.7, axis ratio a/b = 3.31, azimuthal span 54.9 deg). The arc has VIS-H = 0.929 +/- 0.009 versus 1.865 +/- 0.001 for the BCG. The lens model gives theta_E = 1.71 arcsec and mu_tot = 10.51, and beats the unlensed baselines by Delta BIC = +1540.4 (1-disk) and +1086.9 (2-disk).

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | RA = 92.973862 deg, Dec = -35.464268 deg | Tile 102035035 (Wide) |
| Cluster BCG | z_phot = 0.52 | VIS = 19.43, H = 17.42 |
| Blue arc | r = 3.15 arcsec, SNR = 255.7, a/b = 3.31 | VIS-H = 0.929 +/- 0.009 |
| lenstronomy fit | theta_E = 1.71 arcsec, mu_tot = 10.51 | Delta BIC +1540.4 / +1086.9 vs 1-disk / 2-disk |

## Discussion
Three caveats apply: (1) no bright opposite counter-image is predicted or confirmed; (2) the deflector redshift is photometric and the lens model prefers a moderately elliptical halo (e = 0.468), so a curved star-forming galaxy at the group redshift cannot be excluded from imaging alone; and (3) the arc is short. Spectroscopy of the BCG and the VIS = 22.06 arc is the decisive confirmation test.

*Catalog-check note:* No match was found on 2026-12-25 in the catalogs checked (nearest compiled lens 435.6 arcsec away); automated queries do not exclude appearance under an unlisted cross-identifier.
