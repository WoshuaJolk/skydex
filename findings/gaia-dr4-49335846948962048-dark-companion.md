---
id: gaia-dr4-49335846948962048-dark-companion
name: "Gaia DR4 49335846948962048 (TIC 16050294): Astrometric Neutron-Star Companion Candidate"
batch_count: null
short_description: "Dark 1.49 Msun companion on a 606-day orbit in Gaia DR4, neutron-star candidate"
claim: >-
  Gaia DR4 49335846948962048 (TIC 16050294) exhibits a Gaia DR4 Orbital solution (P = 605.93 +/- 7.30 d,
  e = 0.344 +/- 0.088, significance = 16.7) around a 0.644 Msun dwarf, implying a dark companion of mass
  M2 = 1.490 [1.260-1.762] Msun (AMRF = 1.092, Class III); no match was found on 2026-12-25 in the catalogs checked,
  and it remains a candidate pending RV follow-up.
claim_type: new discovery
status: candidate
kind: compact-object
uat:
  - Astrometric binary stars
  - Compact objects
  - Neutron stars
  - White dwarf stars
moving: false
discoverer: "Samuel De Queiroz (@seryn33)"
discovered_date: "2026-12-20"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-49335846948962048-dark-companion/audit.webp
  figure_caption: "Multi-wavelength audit for Gaia DR4 49335846948962048: 8-band SED (H0 single star, H1 MS companion, H2 equal-mass inner binary), ZTF DR23 and TESSCut photometry, and field cutout."
coords:
  ra_deg: 63.690643
  dec_deg: 20.664956
  epoch_mjd: null
identifiers:
  - Gaia DR4 49335846948962048
  - Gaia DR3 49335846948962048
  - TIC 16050294
summary_rows:
  - label: "Companion mass M2"
    value: "1.490 Msun"
    dim: "[1.260-1.762] Msun"
  - label: "Primary mass M1"
    value: "0.644 Msun"
    dim: "Teff = 4944 K, [M/H] = +0.42"
  - label: "Orbital period P"
    value: "605.93 d"
    dim: "+/- 7.30 d (3.31 orbits)"
  - label: "Eccentricity / AMRF"
    value: "e = 0.344"
    dim: "AMRF = 1.092 (Class III)"
  - label: "Solution quality"
    value: "16.7 sigma"
    dim: "GoF = +2.03, flags = 0"
  - label: "SED triple test (H2)"
    value: "Delta chi2 = +2272"
    dim: "H1 Delta chi2 = +105069"
credit:
  observed_by: "ESA Gaia mission, ZTF, TESS, 2MASS, AllWISE, Pan-STARRS1"
  measured_by: "Samuel De Queiroz (@seryn33)"
  found_by: "Samuel De Queiroz (@seryn33)"
data:
  survey: "ESA Gaia DR4, ZTF DR23, TESS FFI, 2MASS, AllWISE"
  release: "Gaia DR4 (gaiadr4.nss_two_body_orbit, gaiadr4.nss_masses)"
  usage_rules: "Public ESA Gaia Archive, IPAC/IRSA, and MAST data"
known_check:
  date: "2026-12-25"
  sources:
    - "gaiadr3.nss_two_body_orbit, gaiadr4.bh_two_body_orbit, gaiadr4.vari_compact_companion, gaiadr4.vari_eclipsing_binary"
    - "macrogrants/skydex (upstream/main at 194608e98, plus open and closed pull requests)"
    - "SIMBAD Harvard mirror sim-coo 30 arcsec (HTTP 200, 0 objects) and identifier queries"
    - "AAVSO VSX, NASA ADS, OpenAlex, and arXiv checks recorded on 2026-12-20"
  result: "No match found on 2026-12-25 in the catalogs checked."
reported_to: "not yet"
---

## Plain-language summary
Gaia DR4 astrometry reveals a 0.64-solar-mass star orbiting an unseen 1.49-solar-mass companion every 606 days (e = 0.34). Optical and infrared photometry rule out an ordinary companion star or an equal-mass inner pair, making the dark object a neutron-star candidate.

## Introduction
Astrometric binaries with dark companions near 1.5 Msun probe neutron stars formed with modest kicks. The 606-day period is covered 3.31 times by Gaia DR4.

## Methods
We selected Orbital solutions new in gaiadr4.nss_two_body_orbit (absent from Gaia DR3 NSS, gaiadr4.bh_two_body_orbit, vari_compact_companion, and vari_eclipsing_binary) with flags = 0, ipd_frac_multi_peak = 0, and AMRF > 0.78. Vetting combined an 8-band SED fit (H0 single star vs. H1 MS companion and H2 equal-mass MS+MS inner binary), ZTF DR23 and TESSCut FFI light curves, Gaia neighbor counts, and catalog queries across SIMBAD, VSX, NASA ADS, OpenAlex, arXiv, and Skydex, with a live SIMBAD and Skydex recheck on 2026-12-25.

## Results
At d = 792.9 pc (parallax = 1.2612 +/- 0.0867 mas, G = 17.281, b = -21.41 deg), the Gaia DR4 solution covers 3.31 orbits (P = 605.93 +/- 7.30 d, e = 0.344 +/- 0.088, a0 = 1.667 +/- 0.100 mas, i = 107.4 +/- 4.5 deg, significance = 16.7, GoF = +2.03). With M1 = 0.644 [0.616-0.719] Msun (Teff = 4944 K, [M/H] = +0.42) and fluxratio = NULL, gaiadr4.nss_masses yields M2 = 1.490 [1.260-1.762] Msun and AMRF = 1.092.

| Quantity | Value | Notes |
|---|---|---|
| Primary mass M1 | 0.644 [0.616-0.719] Msun | Teff = 4944 K, [M/H] = +0.42 |
| Companion mass M2 | 1.490 [1.260-1.762] Msun | fluxratio = NULL, AMRF = 1.092 |
| Orbit (P, e, a0) | 605.93 +/- 7.30 d, 0.344 +/- 0.088, 1.667 +/- 0.100 mas | i = 107.4 +/- 4.5 deg, 3.31 orbits |
| 8-band SED | chi2(H0) = 38.9, Delta chi2(H1) = +105069, Delta chi2(H2) = +2272 | MS companion and MS+MS triple disfavored |
| Photometry & field | 765 ZTF pts (g/r), TESS S1751 (4 sectors covered) | 0 dips > 6 sigma; 0 neighbors < 5 arcsec (0 in 5-10 arcsec) |

## Discussion
The 8-band SED disfavors both a single MS companion (Delta chi2 = +105069) and an equal-mass MS+MS triple (Delta chi2 = +2272), and the available light curves show 0 dips > 6 sigma. Caveats are the elevated astrometric goodness of fit (GoF = +2.03), significant extinction (A_G = 1.32), a TESS sector 1751 light curve dominated by a systematic ramp rather than an eclipse, and a companion-mass interval (1.26-1.76 Msun) that overlaps ultra-massive white dwarfs at its lower end. Multi-epoch radial-velocity spectroscopy is the decisive confirmation test.

*Catalog-check note:* No match was found on 2026-12-25 in the catalogs checked; automated queries do not exclude appearance under an unlisted cross-identifier or in unpublished follow-up lists.
