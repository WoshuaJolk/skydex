---
id: euclid-dr1-j050856-304140-double-arc
name: "EUCL J050856.85-304140.5: Concentric Double Blue Arc Candidate in a Euclid DR1 Cluster"
batch_count: null
short_description: "Two concentric blue tangential arcs around a dual-core z_phot = 0.53 BCG in Euclid DR1 Wide"
claim: >-
  Euclid DR1 Wide 4-band imaging reveals two concentric blue tangential arcs at r ~ 5.5-6.0 arcsec
  (SIE theta_E = 5.16 arcsec) around a dual-core cluster BCG (z_phot = 0.53, richness 28.8) at
  RA = 77.236868 deg, Dec = -30.694574 deg; no match was found on 2026-12-20 in the catalogs checked,
  and it remains a strong-lens candidate pending spectroscopy.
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
  figure: findings/assets/euclid-dr1-j050856-304140-double-arc/audit.webp
  figure_caption: "Euclid DR1 4-band (VIS, NIR_Y, NIR_J, NIR_H) inspection, color-achromaticity test, and lenstronomy SIE + Sersic model residuals for EUCL J050856.85-304140.5."
coords:
  ra_deg: 77.236868
  dec_deg: -30.694574
  epoch_mjd: null
identifiers:
  - EUCL J050856.85-304140.5
  - Euclid DR1 MER -772368684306945740
summary_rows:
  - label: "Lens BCG redshift"
    value: "z_phot = 0.53"
    dim: "Dual-core BCG, richness = 28.81"
  - label: "Einstein radius"
    value: "theta_E = 5.16 arcsec"
    dim: "Double blue arcs at r ~ 5.5-6.0 arcsec"
  - label: "Arc colors"
    value: "J-H: +0.027 mag"
    dim: "0.25s; Y-J: 3.24s; VIS-H: 4.56s"
  - label: "Model Delta BIC"
    value: "+102.9 (1-disk)"
    dim: "-813.1 (2-disk); chi2/dof = 1.40"
  - label: "BCG-arc contrast"
    value: "Delta(VIS-H) = 1.21"
    dim: "Euclid DR1 Wide tile 102041075"
credit:
  observed_by: "ESA Euclid mission (Euclid Consortium / NASA DR1)"
  measured_by: "Samuel De Queiroz (@seryn33)"
  found_by: "Samuel De Queiroz (@seryn33)"
data:
  survey: "ESA Euclid DR1 Wide Survey (VIS, NIR_Y, NIR_J, NIR_H; MER & PHZ)"
  release: "Euclid DR1 (tile 102041075)"
  usage_rules: "Public ESA Euclid DR1 archive data"
known_check:
  date: "2026-12-20"
  sources:
    - "29,377 local known-lens compilation (incl. ECLIPSE DR1, Euclid Q1, Lemon+2023; nearest 1028.5 arcsec)"
    - "VizieR strong-lens catalogs, NED (only WISEA IR/galaxy entries), NASA ADS, OpenAlex, DESI DR1, macrogrants/skydex (upstream/main)"
    - "SIMBAD: CDS TAP returned HTTP 404 on 2026-12-20; Harvard SIMBAD mirror (sim-coo, 30 arcsec) returned HTTP 200 with 0 objects"
  result: "No match found on 2026-12-20 in the catalogs checked (nearest known lens EUCL-DR1-L014190 is 1028.5 arcsec away)."
reported_to: "not yet"
---

## Plain-language summary
Euclid DR1 imaging shows two concentric blue tangential arcs curving at 5.5 to 6.0 arcseconds around a dual-core central galaxy in a z_phot = 0.53 cluster. Their strong blue color contrast relative to the red cluster core makes this a compelling cluster-scale strong-lens candidate, possibly involving two distinct background source planes.

## Introduction
Double concentric arcs around merging or dual-core cluster BCGs are valuable probes of inner dark-matter halo profiles and, if at distinct source redshifts, cosmological distance ratios. This field in Euclid DR1 Wide tile 102041075 has no prior strong-lens catalog entry.

## Methods
Selected from 333 Euclid DR1 Wide cluster/group targets scored for tangential blue arc morphology, the candidate was audited in 4-band Euclid imaging (VIS, NIR_Y, NIR_J, NIR_H) with aperture color achromaticity tests and lenstronomy SIE + Sersic modeling against 1-disk and 2-disk unlensed baselines. Live anti-duplicate verification on 2026-12-20 queried our 29,377-lens local compilation (including ECLIPSE and Lemon+2023), VizieR, NED, NASA ADS, OpenAlex, DESI DR1, Skydex, and SIMBAD.

## Results
The dual-core red BCG (z_phot = 0.53, richness 28.81, VIS = 19.80, H = 17.99, S/N = 904 / 2041) is bracketed by two concentric blue tangential arcs at r ~ 5.5-6.0 arcsec with strong blue contrast (Delta(VIS-H)_BCG-arc = 1.21 mag). The refined lenstronomy SIE fit gives theta_E = 5.16 arcsec (chi2/dof = 1.40 over 10,358 pixels) and improves over a 1-disk unlensed baseline by Delta BIC_1d = +102.9.

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | RA = 77.236868 deg, Dec = -30.694574 deg | Tile 102041075 (Wide) |
| Cluster BCG | z_phot = 0.53, richness 28.81 | Dual-core, VIS = 19.80, H = 17.99 |
| Arc color differences | J-H = +0.027 mag (0.25s), Y-J = -0.433 (3.24s), VIS-H = +0.385 (4.56s) | Possible dual source planes / host blending |
| lenstronomy fit | theta_E = 5.16 arcsec, chi2/dof = 1.40, Delta BIC_1d = +102.9 | Delta BIC_2d = -813.1 |

## Discussion
Key caveats are: (1) Delta BIC_2d = -813.1 relative to an unlensed 2-disk model, reflecting that a single SIE potential with one Sersic source cannot capture a dual-core BCG with nearby cluster perturbers or two distinct source planes; (2) the VIS-H (4.56 sigma) and Y-J (3.24 sigma) differences between the two arc segments could indicate either two different background source redshifts or residual cluster-light contamination; and (3) no spectroscopy is available. CDS SIMBAD TAP returned HTTP 404 on 2026-12-20, while the Harvard SIMBAD mirror (sim-coo, 30 arcsec) returned HTTP 200 with zero objects (NED lists only WISEA galaxy/IR entries). Spectroscopy of both arcs and the dual-core BCG is the decisive test.

*Catalog-check note:* No match was found on 2026-12-20 in the catalogs checked (nearest compiled lens EUCL-DR1-L014190 at 1028.5 arcsec); automated queries do not exclude appearance under an unlisted cross-identifier.
