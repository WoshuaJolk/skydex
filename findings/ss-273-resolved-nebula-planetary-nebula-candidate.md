---
id: ss-273-resolved-nebula-planetary-nebula-candidate
name: "SS 273 (IRAS 16280-5207)"
batch_count: null
short_description: "A star listed in 1977 for its glowing hydrogen turns out to be a tiny cloud, perhaps thrown off by a dying star"
claim: "The catalogued H-alpha emission star SS 273 is spatially resolved in VPHAS+ H-alpha, 2.3 x 1.8 arcsec against 1.0 arcsec for field stars, and coincides with flat-spectrum radio and warm infrared emission; it is a candidate compact planetary nebula, without a spectrum."
claim_type: new discovery
status: candidate
kind: planetary-nebula-candidate
uat:
  - Planetary nebulae
  - Emission nebulae
  - Emission line stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-28"
viewer: sky-cutout
images:
  cutout: "findings/assets/ss-273-resolved-nebula-planetary-nebula-candidate/cutout.jpg"
  cutout_label: "VPHAS+ H-alpha, r, i as red, green, blue (30 arcsec wide)"
  fov_arcsec: 30
  survey: auto
coords:
  ra_deg: 247.99766
  dec_deg: -52.23555
  epoch_mjd: null
identifiers:
  - "SS 273"
  - "IRAS 16280-5207"
  - "AllWISE J163159.43-521407.9"
  - "RACS-MID J163159.4-521408"
summary_rows:
  - label: "Already known"
    value: "H-alpha emission star, 1977"
    dim: "new here: that the emission is resolved"
  - label: "Size in H-alpha"
    value: "2.31 x 1.81 arcsec"
    dim: "field stars 1.02 +/- 0.04; none of 40 is wider"
  - label: "Radio"
    value: "9.7 mJy at 0.89 GHz, 10.6 mJy at 1.37 GHz"
    dim: "nearly flat, as expected from hot ionised gas"
  - label: "IRAS colours"
    value: "F12/F25 = 0.23, F25/F60 = 0.51"
    dim: "in the usual planetary nebula range; F12 and F60 are moderate quality"
  - label: "Star near the centre"
    value: "Gaia DR4 5934086902558984704, G = 17.05"
    dim: "within 0.5 arcsec; link to the nebula not proven"
reproduce:
  command: null
  files:
    - path: findings/code/ss-273-resolved-nebula-planetary-nebula-candidate/sizes.csv
      label: "Fitted widths of the object and field stars in three bands"
    - path: findings/code/ss-273-resolved-nebula-planetary-nebula-candidate/photometry.csv
      label: "Radio and infrared measurements used"
  repo: null
  data_inputs: "VPHAS+ DR4 H-alpha, r, i; RACS-low and RACS-mid; AllWISE; AKARI; IRAS PSC; Gaia DR4"
credit:
  observed_by: "Stephenson and Sanduleak 1977 (H-alpha emission); VPHAS+ (ESO VST), ASKAP RACS, WISE, AKARI, IRAS, Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "VPHAS+"
  release: "DR4"
  usage_rules: "Public survey images from CDS HiPS"
known_check:
  date: "2026-12-28"
  sources:
    - "SIMBAD, with the paper list for SS 273"
    - "HASH planetary nebula list (local copy)"
    - "MASH I and II"
    - "Red MSX Source survey"
    - "Gaia DR3 planetary nebula candidates (arXiv:2604.24730)"
    - "OpenAlex and web search by name"
    - "Skydex"
  result: "SIMBAD lists the emission star SS 273, with one paper (1977ApJS...33..459S), and the infrared source IRAS 16280-5207. Neither is classed as a nebula. No planetary nebula, H II region or resolved nebula was found here in the sources read. The nearest HASH entry is 23 arcmin away."
reported_to: "not yet"
---

## Plain-language summary
In 1977 astronomers listed SS 273 as a star with glowing hydrogen. Sharper pictures show that the glow is a tiny cloud, not a point. It may be gas thrown off by a dying star, but that has not been proved.

## Introduction
Compact planetary nebulae can look like single stars in older surveys, so some are still filed as emission-line stars. SS 273 comes from the Stephenson and Sanduleak list of H-alpha emission objects.

## Methods
The object came out of a search for compact H-alpha emission near the Milky Way's plane. I fitted a two-dimensional Gaussian to it and to field stars of similar peak brightness in the same VPHAS+ images, then looked for radio and infrared emission at the same place.

## Results
In H-alpha the object is more than twice as wide as the stars, and none of 40 comparison stars is as wide. The excess is smaller in r and nearly gone in i, so the extended light is line emission. Two ASKAP surveys, WISE and AKARI all have a source within 1.5 arcsec. The radio spectrum is nearly flat, and the IRAS colours are in the usual range for planetary nebulae.

## Discussion
Hydrogen emission here was already known. The new part is that it is resolved. A compact H II region, or a symbiotic star with an extended nebula, is not excluded. Several stars lie within 3 arcsec, and at this size the fit cannot give a reliable shape. The images come from resampled survey tiles, not the original exposures. A spectrum showing [O III] and other nebular lines would be the deciding test.
