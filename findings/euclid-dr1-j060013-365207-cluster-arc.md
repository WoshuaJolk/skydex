---
id: euclid-dr1-j060013-365207-cluster-arc
name: "EUCL J060013.25-365207.3: Blue Tangential Arc Candidate in a Euclid DR1 Cluster"
batch_count: null
short_description: "Blue tangential arc at r ~ 8.9 arcsec around a z_phot = 0.49 cluster BCG in Euclid DR1 Wide"
claim: >-
  Euclid DR1 Wide 4-band imaging (VIS, Y, J, H) reveals a blue tangential arc at r ~ 8.9 arcsec
  (SIE theta_E = 8.24 arcsec) around a richness-20.2 cluster BCG (z_phot = 0.49) at RA = 90.055216 deg,
  Dec = -36.868697 deg; no match was found on 2026-12-25 in the catalogs checked, and it remains a strong-lens
  candidate pending spectroscopy.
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
  figure: findings/assets/euclid-dr1-j060013-365207-cluster-arc/audit.webp
  figure_caption: "Euclid DR1 4-band (VIS, NIR_Y, NIR_J, NIR_H) inspection, BCG-subtracted VIS image, and lenstronomy SIE model residuals for EUCL J060013.25-365207.3."
coords:
  ra_deg: 90.055216
  dec_deg: -36.868697
  epoch_mjd: null
identifiers:
  - EUCL J060013.25-365207.3
  - Euclid DR1 MER -900552159368686965
summary_rows:
  - label: "Lens BCG redshift"
    value: "z_phot = 0.49"
    dim: "Cluster richness = 20.21"
  - label: "Einstein radius"
    value: "theta_E = 8.24 arcsec"
    dim: "blue arc at r ~ 8.91 arcsec"
  - label: "Arc achromaticity"
    value: "VIS-H: +0.115 mag"
    dim: "1.46s; J-H: 0.96s; Y-J: 3.93s"
  - label: "Model Delta BIC"
    value: "+512.5 (1-disk)"
    dim: "chi2/dof = 1.24, 7960 pixels"
  - label: "Nearest known lens"
    value: "659.3 arcsec"
    dim: "local known-lens compilation"
credit:
  observed_by: "ESA Euclid mission (Euclid Consortium / NASA DR1)"
  measured_by: "Samuel De Queiroz (@seryn33)"
  found_by: "Samuel De Queiroz (@seryn33)"
data:
  survey: "ESA Euclid DR1 Wide Survey (VIS, NIR_Y, NIR_J, NIR_H; MER & PHZ)"
  release: "Euclid DR1"
  usage_rules: "Public ESA Euclid DR1 archive data"
known_check:
  date: "2026-12-25"
  sources:
    - "local known-lens compilation (nearest 659.3 arcsec), VizieR strong-lens catalogs, NASA ADS, OpenAlex"
    - "macrogrants/skydex (upstream/main at 194608e98, plus open and closed pull requests)"
    - "SIMBAD Harvard mirror sim-coo, 30 arcsec: HTTP 200, 0 astronomical objects (2026-12-25)"
  result: "No match found on 2026-12-25 in the catalogs checked (nearest compiled lens 659.3 arcsec away)."
reported_to: "not yet"
---

## Plain-language summary
Euclid DR1 space imaging shows a blue arc curving tangentially around the brightest galaxy of a z_phot = 0.49 galaxy cluster, about 8.9 arcseconds from its center. Its blue color against the red cluster core and a lens model that fits much better than an unlensed galaxy make it a strong-lens candidate.

## Introduction
Tangential arcs around intermediate-redshift cluster cores constrain cluster mass distributions and magnify distant star-forming galaxies. Euclid DR1 Wide combines 0.1-arcsec VIS resolution with NISP Y/J/H imaging over fields outside earlier lens surveys.

## Methods
We scored rich galaxy groups and clusters from Euclid DR1 Wide for tangential blue excess around their BCGs, then fetched 4-band cutouts (VIS, NIR_Y, NIR_J, NIR_H) for the finalists. Vetting measured arc color achromaticity (VIS-H, Y-J, J-H), modeled the system with lenstronomy (SIE lens compared against an unlensed 1-disk baseline via Delta BIC), and checked the local known-lens compilation, VizieR, NASA ADS, OpenAlex, Skydex, and SIMBAD, with a live SIMBAD and Skydex recheck on 2026-12-25.

## Results
Around the red BCG (z_phot = 0.49, richness 20.21), a blue tangential arc lies at r ~ 8.91 arcsec. The lenstronomy SIE model yields theta_E = 8.24 arcsec (chi2/dof = 1.24 over 7,960 pixels) and beats the 1-disk unlensed baseline (Delta BIC_1d = +512.5, Delta chi2 = +557.4).

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | RA = 90.055216 deg, Dec = -36.868697 deg | Euclid DR1 Wide, B2#9 |
| Cluster BCG | z_phot = 0.49, richness 20.21 | global richness rank 3282 |
| Arc achromaticity | VIS-H = +0.115 mag (1.46s), Y-J = -0.336 (3.93s), J-H = +0.080 (0.96s) | Y-J differs along the arc |
| lenstronomy fit | theta_E = 8.24 arcsec, chi2/dof = 1.24, Delta BIC_1d = +512.5 | 12 intruders masked |

## Discussion
Three caveats apply: (1) the Y-J color differs along the arc at 3.93 sigma, so the achromaticity test is not uniformly passed; (2) no spectroscopic redshift exists for either the BCG or the arc; and (3) the arc is a modest segment rather than a giant continuous arc. Long-slit or IFU spectroscopy measuring z_arc > z_BCG is the decisive confirmation test.

*Catalog-check note:* No match was found on 2026-12-25 in the catalogs checked (nearest compiled lens 659.3 arcsec away); automated queries do not exclude appearance under an unlisted cross-identifier.
