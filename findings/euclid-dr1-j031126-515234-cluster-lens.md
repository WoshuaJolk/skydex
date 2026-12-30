---
id: euclid-dr1-j031126-515234-cluster-lens
name: "EUCL J031126.56-515234.1: Blue Tangential Arc Candidate in a Euclid DR1 Double-BCG Cluster"
batch_count: null
short_description: "Blue tangential arc at r ~ 6.3 arcsec south of a z_phot = 0.63 double-BCG cluster in Euclid DR1 Wide"
claim: >-
  Euclid DR1 Wide 4-band imaging (VIS, Y, J, H) reveals a thin, curved blue tangential arc at r ~ 6.3 arcsec
  south of a richness-21.0 cluster with a double BCG (z_phot = 0.63) at RA = 47.860661 deg, Dec = -51.876131 deg
  (SIE theta_E = 4.04 arcsec); no match was found on 2026-12-30 in the catalogs checked, and it remains a strong-lens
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
  figure: findings/assets/euclid-dr1-j031126-515234-cluster-lens/audit.webp
  figure_caption: "Euclid DR1 4-band (VIS, NIR_Y, NIR_J, NIR_H) inspection, BCG-subtracted VIS image, and lenstronomy SIE model residuals for EUCL J031126.56-515234.1."
coords:
  ra_deg: 47.860661
  dec_deg: -51.876131
  epoch_mjd: null
identifiers:
  - EUCL J031126.56-515234.1
  - Euclid DR1 MER -478606614518761305
summary_rows:
  - label: "Lens BCG redshift"
    value: "z_phot = 0.63"
    dim: "Cluster richness = 21.01, double BCG"
  - label: "Einstein radius"
    value: "theta_E = 4.04 arcsec"
    dim: "blue arc at r ~ 6.34 arcsec"
  - label: "Arc achromaticity"
    value: "VIS-H: -0.209 mag"
    dim: "1.68s; Y-J: 2.64s; J-H: 3.07s"
  - label: "Model Delta BIC"
    value: "+9.0 (1-disk)"
    dim: "chi2/dof = 1.30, 11249 pixels; Delta BIC_2d = -103.6"
  - label: "Nearest known lens"
    value: "202.7 arcsec"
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
    - "local known-lens compilation master_known_lenses.csv and ECLIPSE DR1 object catalogue (nearest 202.7 arcsec), known lensed quasars and DSPL lists"
    - "SIMBAD TAP (IDIA mirror), 30 arcsec cone: 0 objects"
    - "AAVSO VSX (VizieR B/vsx, IDIA mirror), 30 arcsec cone: no object"
    - "NASA ADS full text: 0 hits for J031126.56-515234.1"
    - "WoshuaJolk/skydex upstream/main 1352a85be and the 3 open pull requests: no finding for this position"
  result: "No match found on 2026-12-30 in the catalogs checked (nearest compiled lens 202.7 arcsec away)."
reported_to: "not yet"
---

## Plain-language summary
Euclid DR1 space imaging shows a faint blue arc south of the two brightest galaxies of a z_phot = 0.63 galaxy cluster, about 6.3 arcseconds away. The arc geometry is consistent with lensing, but the lens-model preference is weak, so it is a low-confidence strong-lens candidate.

## Introduction
Tangential arcs around intermediate-redshift cluster cores constrain cluster mass distributions and magnify distant star-forming galaxies. Euclid DR1 Wide combines 0.1-arcsec VIS resolution with NISP Y/J/H imaging over fields outside earlier lens surveys.

## Methods
We scored rich galaxy groups and clusters from Euclid DR1 Wide for tangential blue excess around their BCGs, then fetched 4-band cutouts (VIS, NIR_Y, NIR_J, NIR_H) for the finalists. Vetting measured arc colour achromaticity (VIS-H, Y-J, J-H), modelled the system with lenstronomy (SIE lens compared against an unlensed 1-disk baseline via Delta BIC), and checked the local known-lens compilation, VizieR, NASA ADS, OpenAlex, Skydex, and SIMBAD, with a live SIMBAD, lens-catalogue and Skydex recheck on 2026-12-30.

## Results
South of the double BCG (z_phot = 0.63, richness 21.01, global richness rank 3247), a thin, curved blue tangential arc lies at r ~ 6.34 arcsec. The lenstronomy SIE model yields theta_E = 4.04 arcsec (chi2/dof = 1.30 over 11,249 pixels) and is only mildly preferred over the 1-disk unlensed baseline (Delta BIC_1d = +9.0, Delta chi2 = +55.6), while the 2-disk baseline is preferred (Delta BIC_2d = -103.6).

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | RA = 47.860661 deg, Dec = -51.876131 deg | Euclid DR1 Wide, B2#7 |
| Cluster BCG | z_phot = 0.63, richness 21.01, double BCG | global richness rank 3247 |
| Arc achromaticity | VIS-H = -0.209 mag (1.68s), Y-J = -0.636 (2.64s), J-H = +0.699 (3.07s) | low NIR signal-to-noise |
| lenstronomy fit | theta_E = 4.04 arcsec, chi2/dof = 1.30, Delta BIC_1d = +9.0 | 41 intruders masked |

## Discussion
Caveats: (1) the model preference is weak, Delta BIC_1d = +9.0, and the 2-disk unlensed baseline is preferred (Delta BIC_2d = -103.6); (2) the NIR colours are in tension at 2.64 sigma (Y-J) and 3.07 sigma (J-H), at low NIR signal-to-noise; (3) the double BCG is not captured by a single SIE; and (4) no spectroscopic redshift exists for the BCG or the arc. Long-slit or IFU spectroscopy measuring z_arc > z_BCG is the decisive confirmation test.

*Catalog-check note:* No match found on 2026-12-30 in the catalogs checked (nearest compiled lens 202.7 arcsec away); automated queries do not exclude appearance under an unlisted cross-identifier.
