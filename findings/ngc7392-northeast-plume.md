---
id: ngc7392-northeast-plume
name: NGC 7392 north-east plume
short_description: Faint plume beside a nearby spiral galaxy, possible debris from a past merger
claim: Legacy Survey DR10 images show a candidate low-surface-brightness plume about 100 arcsec north-east of NGC 7392, seen in one survey only.
claim_type: new discovery
kind: tidal-feature-candidate
uat:
- Galaxy tides
- Galaxy stellar halos
discoverer: "Jay Dine (@AlphaBetaGammaChi)"
discovered_date: '2026-12-23'
viewer: sky-cutout
images:
  fov_arcsec: 360
  survey: legacy
coords:
  ra_deg: 342.974
  dec_deg: -20.587
identifiers:
- NGC 7392
summary_rows:
- label: offset from nucleus
  value: 68" east, 77" north
- label: surface brightness (g)
  value: 27.1 mag/arcsec2
- label: i-band test
  value: 11 sigma
credit:
  observed_by: DESI Legacy Imaging Surveys (DR10)
  measured_by: Jay Dine, with Claude (Anthropic)
  found_by: Jay Dine, with Claude (Anthropic)
data:
  survey: DESI Legacy Imaging Surveys
  release: DR10
  usage_rules: Public data; acknowledge the Legacy Surveys
known_check:
  date: '2026-12-30'
  sources:
  - Skydex repository
  - Web search
  - Text of five published tidal-feature survey papers
  result: No earlier report of this plume found. SIMBAD, VizieR and NED could not be queried.
reported_to: "not yet"
---

## Plain-language summary
The nearby spiral galaxy NGC 7392 appears to have a very faint smear of starlight off its north-east side. It could be what is left of a smaller galaxy that it pulled apart.

## Introduction
Faint plumes and loops around galaxies can record past mergers. NGC 7392 is known for an infrared flare attributed to a tidal disruption event (arXiv:2303.02710).

## Methods
The galaxy was found by eye among 60 randomly chosen galaxies in Legacy Survey DR10 images. A smooth elliptical model was subtracted from g and i separately; the patch was outlined in g only and measured in i, then compared with the same shape at 400 blank-sky positions and rotated about the galaxy.

## Results
The patch covers about 2300 arcsec2 at a mean g surface brightness of 27.1 mag/arcsec2. In i it is detected at 11 sigma, above all 400 blank positions and all three rotations. At an assumed 42.3 Mpc it lies about 21 kpc from the centre.

## Discussion
This is a candidate. The position was noticed by eye before testing, and the test passed only on the third version: one version measured the galaxy's own halo and one was mis-centred. A first fixed-circle measurement also fell short of 5 sigma. Pan-STARRS r+i images cannot decide: they show 2.1 sigma where 2.0 was expected. Faint spiral structure, Galactic cirrus or image-processing residuals are not ruled out. A loop on the east and south side also stands out but may be outer spiral arms, and is not claimed. The measurement scripts are not attached. Deeper independent imaging is the decisive test.
