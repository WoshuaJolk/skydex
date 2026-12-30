---
id: young-star-cluster-behind-galactic-center-j1810-1028-hendrik
name: 'Uncataloged young star cluster J1810-1028, probably 24 kpc away behind the Galactic center'
short_description: 'Nine hot stars share one motion within 25 arcsec; the brightest is probably a blue supergiant'
claim: 'At RA 272.677, Dec -10.481 (l 18.9, b +4.1) nine stars within 25 arcsec share color and proper motion where 0.02 are expected by chance. The group appears without Gaia too, as an excess of blue stars in VPHAS+ and VVVX. Reddening, colors and motion fit a cluster 5 to 10 million years old at about 24 kpc, on the far side of the Milky Way; colors alone allow 13 to 29 kpc. The brightest member, Gaia DR4 4157266078963137664, is then a blue supergiant. No cluster is listed at this place in the catalogs checked.'
claim_type: discovery
status: candidate
kind: 'young star cluster candidate'
uat:
- Young star clusters
- Open star clusters
- Milky Way disk
- B supergiant stars
- Proper motions
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/young-star-cluster-behind-galactic-center-j1810-1028-hendrik/context.jpg
  figure: findings/assets/young-star-cluster-behind-galactic-center-j1810-1028-hendrik/figure.webp
  cutout_label: 'Pan-STARRS, north up. The box marks the cluster'
  fov_arcsec: 60
coords:
  ra_deg: 272.677
  dec_deg: -10.481
  epoch_mjd: 57936
identifiers:
- 'Gaia DR4 4157266078963137664'
summary_rows:
- label: 'members'
  value: '9 stars within 25 arcsec where 0.02 are expected, 7 within 12 arcsec where 0.005 are expected'
  dim: 'same motion within 3 sigma, BP-RP below 1.95, G below 19.6, Gaia DR3'
- label: 'without Gaia'
  value: '8 blue stars where 0.1 are expected (VPHAS+), 6 where 0.0 are expected (VVVX)'
  dim: 'within 15 arcsec; at 3000 random places at most 3 and 2; measured by the search'
- label: 'mean parallax'
  value: '-0.014 +- 0.025 mas'
  dim: 'Gaia DR3, before the zero point of about -0.03 mas'
- label: 'mean motion'
  value: '-1.82 east, -3.53 north, mas per year'
  dim: 'fits circular rotation at 24 kpc'
- label: 'distance'
  value: 'about 24 kpc from the motion, 13 to 29 kpc from the colors alone'
  dim: '8 kpc is ruled out by the size of the stars'
- label: 'age and reddening'
  value: '5 to 10 million years, E(B-V) about 1.5'
  dim: 'for 24 kpc; 10 to 25 million years at 15 to 18 kpc'
- label: 'height above the disk'
  value: 'about 1.7 kpc'
  dim: 'unusual for such young stars'
reproduce:
  command: uv run --with numpy python findings/code/young-star-cluster-behind-galactic-center-j1810-1028-hendrik/reproduce.py
  files:
  - path: findings/code/young-star-cluster-behind-galactic-center-j1810-1028-hendrik/reproduce.py
    label: 'Counts matching stars in the cluster and in the ring around it'
  - path: findings/code/young-star-cluster-behind-galactic-center-j1810-1028-hendrik/gaia_field.csv
    label: 'Gaia DR3 stars within 5 arcmin, G below 20'
  repo: null
  data_inputs: 'Gaia DR3 and DR4; VPHAS+ and VVVX catalogs from the ESO archive'
credit:
  observed_by: 'ESA/Gaia/DPAC; Pan-STARRS (image); VPHAS+; VVVX'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for compact groups of stars with the same motion'
data:
  survey: 'Gaia, VPHAS+, VVVX'
  release: 'Gaia DR3'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'VizieR'
  - 'OpenAlex, arXiv and Zenodo'
  - 'Cluster lists of Hunt, Cantat-Gaudin, Dias, Kharchenko and others'
  result: 'The single stars are cataloged. No cluster is listed within 6 arcmin in seven cluster catalogs, and it is not in the Gaia DR4 cluster catalog of Hunt et al. of December 2026.'
reported_to: not yet
---

## Plain-language summary

Young stars are born in groups. This group of hot stars seems to sit far beyond the center of the Milky Way, where dust and crowding hide most things. It stood out because its stars are bluer than the reddish crowd in front and all move the same way.

## Methods

The search went through 1.95 billion Gaia stars for small groups with one motion. I repeated the count with separate code: stars that share motion and color with the brightest member, against the ring from 60 to 300 arcsec. A second check used surveys without Gaia, stellar models and the rotation of the Milky Way.

## Results

- **It is a group.** The excess is about four hundred times the expected number and appears in three independent surveys.
- **The stars are hot.** The u-band light gives about 16,000 to 25,000 K for the faint members and 14,000 to 18,000 K for the brightest star.
- **It is far away.** At 24 kpc the motion matches a circular orbit at about 220 km/s, without motion outward or upward.
- **The brightest star** would have about 60,000 solar luminosities and 33 solar radii there.

## Discussion

- **Distance.** This is the weakest point. Without a circular orbit 13 to 20 kpc remain possible, and the brightest star would be a bright giant.
- **Height.** At 24 kpc the cluster stands about 1.7 kpc above the plane. The warp of the outer disk may help to explain that, but we did not test it.
- **Velocity.** Gaia marks its radial velocity of the brightest star as invalid. Corrected for a shift left in the mean spectrum it is about -57 +- 20 km/s, which fits 24 kpc.

Spectra of the brightest star and two or three members would settle distance and age.
