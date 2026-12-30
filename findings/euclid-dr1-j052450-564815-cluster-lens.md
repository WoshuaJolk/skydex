---
id: euclid-dr1-j052450-564815-cluster-lens
name: "EUCL J052450.21-564815.4: Blue Tangential Arc Candidate in a Euclid DR1 Cluster"
batch_count: null
short_description: "Blue tangential arc at r ~ 3.6 arcsec around a z_phot = 0.53 cluster BCG in Euclid DR1 Wide"
claim: >-
  Euclid DR1 Wide 4-band imaging (VIS, Y, J, H) reveals a thin, curved blue tangential arc at r ~ 3.6 arcsec
  west-south-west of a richness-19.8 cluster BCG (z_phot = 0.53) at RA = 81.209227 deg, Dec = -56.804271 deg
  (SIE theta_E = 2.32 arcsec); no match was found on 2026-12-30 in the catalogs checked, and it remains a strong-lens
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
  figure: findings/assets/euclid-dr1-j052450-564815-cluster-lens/audit.webp
  figure_caption: "Euclid DR1 4-band (VIS, NIR_Y, NIR_J, NIR_H) inspection, BCG-subtracted VIS image, and lenstronomy SIE model residuals for EUCL J052450.21-564815.4."
coords:
  ra_deg: 81.209227
  dec_deg: -56.804271
  epoch_mjd: null
identifiers:
  - EUCL J052450.21-564815.4
  - Euclid DR1 MER -812092273568042709
summary_rows:
  - label: "Lens BCG redshift"
    value: "z_phot = 0.53"
    dim: "Cluster richness = 19.84"
  - label: "Einstein radius"
    value: "theta_E = 2.32 arcsec"
    dim: "blue arc at r ~ 3.62 arcsec"
  - label: "Arc achromaticity"
    value: "VIS-H: +0.004 mag"
    dim: "0.02s; J-H: 1.07s; Y-J: 3.72s"
  - label: "Model Delta BIC"
    value: "+31.1 (1-disk)"
    dim: "chi2/dof = 1.02, 3552 pixels; Delta BIC_2d = +185.0"
  - label: "Nearest known lens"
    value: "768.1 arcsec"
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
  date: "2026-12-30"
  sources:
    - "local known-lens compilation master_known_lenses.csv and ECLIPSE DR1 object catalogue (nearest 768.1 arcsec), known lensed quasars and DSPL lists"
    - "SIMBAD TAP (IDIA mirror), 30 arcsec cone: 0 objects"
    - "AAVSO VSX (VizieR B/vsx, IDIA mirror), 30 arcsec cone: no object"
    - "NASA ADS full text: 0 hits for J052450.21-564815.4"
    - "WoshuaJolk/skydex upstream/main 1352a85be and the 3 open pull requests: no finding for this position"
  result: "No match found on 2026-12-30 in the catalogs checked (nearest compiled lens 768.1 arcsec away)."
reported_to: "not yet"
---

## Plain-language summary
Euclid DR1 space imaging shows a thin blue arc curving around the brightest galaxy of a z_phot = 0.53 galaxy cluster, about 3.6 arcseconds from its centre. Its blue colour and a lens model preferred over an unlensed galaxy make it a strong-lens candidate.

## Introduction
Tangential arcs around intermediate-redshift cluster cores constrain cluster mass distributions and magnify distant star-forming galaxies. Euclid DR1 Wide combines 0.1-arcsec VIS resolution with NISP Y/J/H imaging over fields outside earlier lens surveys.

## Methods
We scored rich galaxy groups and clusters from Euclid DR1 Wide for tangential blue excess around their BCGs, then fetched 4-band cutouts (VIS, NIR_Y, NIR_J, NIR_H) for the finalists. Vetting measured arc colour achromaticity (VIS-H, Y-J, J-H), modelled the system with lenstronomy (SIE lens compared against an unlensed 1-disk baseline via Delta BIC), and checked the local known-lens compilation, VizieR, NASA ADS, OpenAlex, Skydex, and SIMBAD, with a live SIMBAD, lens-catalogue and Skydex recheck on 2026-12-30.

## Results
Around the red BCG (z_phot = 0.53, richness 19.84, global richness rank 3369), a thin, curved blue tangential arc lies at r ~ 3.62 arcsec to the west-south-west. The lenstronomy SIE model yields theta_E = 2.32 arcsec (chi2/dof = 1.02 over 3,552 pixels) and beats the 1-disk unlensed baseline (Delta BIC_1d = +31.1, Delta chi2 = +71.9; Delta BIC_2d = +185.0).

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | RA = 81.209227 deg, Dec = -56.804271 deg | Euclid DR1 Wide, B2#19 |
| Cluster BCG | z_phot = 0.53, richness 19.84 | global richness rank 3369 |
| Arc achromaticity | VIS-H = +0.004 mag (0.02s), Y-J = +1.135 (3.72s), J-H = -0.202 (1.07s) | Y-J measured on weak NIR_Y flux |
| lenstronomy fit | theta_E = 2.32 arcsec, chi2/dof = 1.02, Delta BIC_1d = +31.1 | 46 intruders masked |

## Discussion
Caveats: (1) the Y-J colour differs along the arc at 3.72 sigma, on weak NIR_Y flux, so the achromaticity test is not uniformly passed; (2) no bright counter-image is detected; (3) no spectroscopic redshift exists for either the BCG or the arc; and (4) the arc is short and the model preference is moderate (Delta BIC_1d = +31.1), weaker than for the clearest cluster arcs. Long-slit or IFU spectroscopy measuring z_arc > z_BCG is the decisive confirmation test.

*Catalog-check note:* No match found on 2026-12-30 in the catalogs checked (nearest compiled lens 768.1 arcsec away); automated queries do not exclude appearance under an unlisted cross-identifier.
