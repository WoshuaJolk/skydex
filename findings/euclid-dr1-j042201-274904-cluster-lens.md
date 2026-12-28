---
id: euclid-dr1-j042201-274904-cluster-lens
name: "EUCL J042201.43-274904.4: Cluster Arc and Counter-Structure Candidate in Euclid DR1"
batch_count: null
short_description: "Blue NW tangential arc with symmetric SE counter-structure around a z_phot = 0.59 cluster BCG"
claim: >-
  Euclid DR1 Wide 4-band imaging shows a blue tangential arc to the NW (r ~ 5.5 arcsec) paired with a symmetric
  blue counter-structure to the SE (r ~ 4.3 arcsec) around a richness-51.9 cluster BCG (z_phot = 0.59) at
  RA = 65.505956 deg, Dec = -27.817883 deg, favored over both 1-disk (Delta BIC = +1703.3) and 2-disk
  (Delta BIC = +1062.2) unlensed baselines; no match was found on 2026-12-20 in the catalogs checked, and it is
  graded Silver pending spectroscopy given a 5.02-sigma Y-J color tension.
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
  fov_arcsec: 24
  survey: auto
  figure: findings/assets/euclid-dr1-j042201-274904-cluster-lens/audit.webp
  figure_caption: "Euclid DR1 4-band (VIS, NIR_Y, NIR_J, NIR_H) inspection, NW/SE color comparison, and lenstronomy SIE + Sersic model residuals for EUCL J042201.43-274904.4."
coords:
  ra_deg: 65.505956
  dec_deg: -27.817883
  epoch_mjd: null
identifiers:
  - EUCL J042201.43-274904.4
  - Euclid DR1 MER -655059556278178827
summary_rows:
  - label: "Lens BCG redshift"
    value: "z_phot = 0.59"
    dim: "Cluster richness = 51.87"
  - label: "Einstein radius"
    value: "theta_E = 2.75 arcsec"
    dim: "NW arc (5.5 arcsec) + SE counter (4.3 arcsec)"
  - label: "NW vs SE colors"
    value: "VIS-H: +0.041 mag"
    dim: "0.67s; J-H: 0.36s; Y-J: 5.02s"
  - label: "Model Delta BIC"
    value: "+1703.3 (1-disk)"
    dim: "+1062.2 (2-disk); chi2/dof = 1.48"
  - label: "BCG-arc contrast"
    value: "Delta(VIS-H) = 0.96"
    dim: "Euclid DR1 Wide tile 102044207"
credit:
  observed_by: "ESA Euclid mission (Euclid Consortium / NASA DR1)"
  measured_by: "Samuel De Queiroz (@seryn33)"
  found_by: "Samuel De Queiroz (@seryn33)"
data:
  survey: "ESA Euclid DR1 Wide Survey (VIS, NIR_Y, NIR_J, NIR_H; MER & PHZ)"
  release: "Euclid DR1 (tile 102044207)"
  usage_rules: "Public ESA Euclid DR1 archive data"
known_check:
  date: "2026-12-20"
  sources:
    - "29,377 local known-lens compilation (incl. ECLIPSE DR1, Euclid Q1, Lemon+2023; nearest 820.7 arcsec)"
    - "VizieR strong-lens catalogs, NED (only WISEA IR and NVSS radio entries), NASA ADS, OpenAlex, DESI DR1, macrogrants/skydex (upstream/main)"
    - "SIMBAD: CDS TAP returned HTTP 404 on 2026-12-20; Harvard SIMBAD mirror (sim-coo, 30 arcsec) returned HTTP 200 with 0 objects"
  result: "No match found on 2026-12-20 in the catalogs checked (nearest known lens EUCL-DR1-L015985 is 820.7 arcsec away)."
reported_to: "not yet"
---

## Plain-language summary
Around a rich z_phot = 0.59 cluster core in Euclid DR1, a bright blue tangential arc to the northwest is paired with a symmetric blue counter-structure to the southeast. A gravitational-lens model fits the geometry significantly better than one- or two-disk unlensed galaxies, though a color discrepancy in Y-J and a compact knot beneath the northwest arc require spectroscopic verification.

## Introduction
Symmetric arc and counter-image pairs around rich intermediate-redshift clusters allow direct measurement of the Einstein radius and enclosed mass even from single-epoch space imaging. This system in Euclid DR1 Wide tile 102044207 is absent from all compiled strong-lens catalogs checked.

## Methods
Identified in our 333-target Euclid DR1 Wide cluster/group scan, the field was audited in 4-band cutouts (VIS, NIR_Y, NIR_J, NIR_H) using aperture photometry (VIS-H, Y-J, J-H between the NW and SE structures) and lenstronomy SIE + Sersic lens modeling compared against 1-disk and 2-disk unlensed models (Delta BIC). Live anti-duplicate checks on 2026-12-20 queried our 29,377-lens local compilation, VizieR, NED, NASA ADS, OpenAlex, DESI DR1, Skydex, and SIMBAD.

## Results
The red BCG (z_phot = 0.59, richness 51.87, VIS = 20.32, H = 18.39, S/N = 768 / 2109) is flanked by a bright blue NW tangential arc (r ~ 5.5 arcsec, VIS = 21.76, H = 20.79, Delta(VIS-H)_BCG-arc = 0.96 mag) and a symmetric SE blue counter-structure (r ~ 4.3 arcsec). The lenstronomy SIE model (theta_E = 2.75 arcsec, chi2/dof = 1.48 over 11,916 pixels) outperforms both unlensed baselines (Delta BIC_1d = +1703.3, Delta BIC_2d = +1062.2).

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | RA = 65.505956 deg, Dec = -27.817883 deg | Tile 102044207 (Wide) |
| Cluster BCG | z_phot = 0.59, richness 51.87 | VIS = 20.32, H = 18.39 |
| NW vs SE colors | VIS-H = +0.041 mag (0.67s), J-H = +0.021 (0.36s) | Y-J = +0.302 mag (5.02s) tension |
| lenstronomy fit | theta_E = 2.75 arcsec, chi2/dof = 1.48 | Delta BIC_1d = +1703.3, Delta BIC_2d = +1062.2 |

## Discussion
Despite matching VIS-H (0.67 sigma) and J-H (0.36 sigma) colors and decisive Delta BIC preference over both 1-disk and 2-disk baselines, three caveats keep this target at Silver grade: (1) a 5.02 sigma (+0.302 mag) Y-J color tension between the NW and SE structures; (2) a compact blue knot immediately beneath the NW arc that may be a foreground/cluster star-forming galaxy contaminating the Y band; and (3) no spectroscopy. CDS SIMBAD TAP returned HTTP 404 on 2026-12-20, while the Harvard SIMBAD mirror (sim-coo, 30 arcsec) returned HTTP 200 with zero objects (NED lists only WISEA IR and NVSS radio entries). Spectroscopy of both the NW arc and SE counter-structure is the decisive test to confirm a common z_source > z_BCG.

*Catalog-check note:* No match was found on 2026-12-20 in the catalogs checked (nearest compiled lens EUCL-DR1-L015985 at 820.7 arcsec); automated queries do not exclude appearance under an unlisted cross-identifier.
