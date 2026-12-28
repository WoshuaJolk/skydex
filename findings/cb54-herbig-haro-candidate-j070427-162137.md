---
id: cb54-herbig-haro-candidate-j070427-162137
name: "J070427.7-162137 near CB 54"
batch_count: null
short_description: "Small knots of glowing hydrogen beside a cloud where stars are being born, perhaps a baby star's jet"
claim: "Two compact, extended H-alpha knots at 106.1154, -16.3603 have an r/H-alpha count ratio about six times lower than field stars and lie 134 arcsec from the protostars of the Bok globule CB 54; they are a candidate Herbig-Haro object, without a spectrum."
claim_type: new discovery
status: candidate
kind: herbig-haro-object-candidate
uat:
  - Herbig-Haro objects
  - Stellar jets
  - Bok globules
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-28"
viewer: sky-cutout
images:
  cutout: "findings/assets/cb54-herbig-haro-candidate-j070427-162137/cutout.jpg"
  cutout_label: "Pan-STARRS i, r, g as red, green, blue (N up, E left)"
  fov_arcsec: 45
  survey: ps1
coords:
  ra_deg: 106.11515
  dec_deg: -16.36042
  epoch_mjd: null
identifiers:
  - "AllWISE J070427.65-162136.9"
  - "SSTSL2 J070427.47-162137.1"
summary_rows:
  - label: "Brighter knot"
    value: "106.11544, -16.36029"
  - label: "Fainter knot"
    value: "106.11446, -16.36056"
  - label: "r/H-alpha count ratio"
    value: "0.38 and 0.45"
    dim: "field stars in the same images: 2.6"
  - label: "Long axis"
    value: "position angle 69 degrees"
    dim: "the line to the CB 54 protostars is at 40 (or 220) degrees"
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "VPHAS+ DR4 H-alpha and r; Pan-STARRS DR1 g, r, i; AllWISE"
credit:
  observed_by: "VPHAS+ (ESO VST), Pan-STARRS1, WISE"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "VPHAS+"
  release: "DR4"
  usage_rules: "Public survey images from CDS HiPS"
known_check:
  date: "2026-12-28"
  sources:
    - "General Catalogue of Herbig-Haro Objects (V/104)"
    - "Molecular Hydrogen Object list"
    - "HASH planetary nebula list"
    - "Papers on CB 54 and recent Herbig-Haro surveys on arXiv"
    - "Skydex"
  result: "No optical knots reported at this position in the sources read. CB 54 itself is well studied, with a known CO outflow, water masers and shocked H2 near its core. NED lists only infrared sources here, including the Spitzer source SSTSL2 J070427.47-162137.1 within 3 arcsec, with no nebula or jet classification. SIMBAD (28 December 2026, within 60 arcsec, allowing for star motion) lists nothing at the knots. The nearest entries are ordinary field stars 33 arcsec and more away, most of them from a study of CB 54."
reported_to: "not yet"
---

## Plain-language summary
A few small knots of glowing hydrogen sit beside CB 54, a dark cloud where stars are forming. Jets from newborn stars make knots like these when they hit nearby gas, but that has not been proved here.

## Introduction
CB 54 is a Bok globule about 1.5 kpc away with young stars and a bipolar gas outflow. Herbig-Haro objects, the visible knots of such outflows, trace what young stars have been throwing out.

## Methods
The knots came out of a search of VPHAS+ images for compact H-alpha emission. I checked them in Pan-STARRS, a different telescope, and compared their r and H-alpha counts with stars in the same images.

## Results
Both telescopes show the same two fuzzy knots, bright in r, very faint in g and i, with no star at the centre. That pattern means line emission, not starlight or a reflection. A matching AllWISE source is brighter at 4.6 than at 3.4 microns, as shocked gas often is.

## Discussion
The link to CB 54 rests only on position. The knots' long axis misses the protostars by about 29 degrees, and I found no convincing matching knot on the other side. A compact nebula of another kind is not excluded. A spectrum or an [S II] image showing shocked gas would be the deciding test. A paper that SIMBAD has not indexed could still mention the knots.
