---
id: gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik
name: 'Gaia DR4 1818127211943458048: sun-like star with an unseen companion of about 8 solar masses, probably a black hole'
short_description: 'Gaia lists no orbit; Pan-STARRS images from 2009 to 2013 show the star 19 mas off its straight path'
claim: 'The sun-like star Gaia DR4 1818127211943458048 (G = 16.1) follows a curved path around an unseen companion. Own orbit solutions from Gaia epoch astrometry and the Pan-STARRS position give about 15 solar masses, or about 8 (95 percent: 1.8 to 59) without the most influential Gaia pass. The solution of the search, which also uses yearly Pan-STARRS and ZTF positions, gives 7.8, above 3.3 at 97.5 percent. The period is about 11 to 15 years. A dormant black hole is the most likely explanation. There is no radial velocity yet.'
claim_type: discovery
status: candidate
kind: 'dormant black hole candidate'
uat:
- Stellar mass black holes
- Astrometric binary stars
- Astrometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/context.jpg
  figure: findings/assets/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/orbit.webp
  cutout_label: 'The star in the box, Pan-STARRS, north up'
  fov_arcsec: 60
coords:
  ra_deg: 309.844479
  dec_deg: 21.918878
  epoch_mjd: 57936
identifiers:
- 'Gaia DR4 1818127211943458048'
summary_rows:
- label: 'companion mass'
  value: 'about 15 solar masses with all data, about 8 without the strongest pass'
  dim: 'own solution, medians'
- label: 'companion below 1.4 solar masses'
  value: 'about 1 percent'
  dim: 'cautious case, own solution'
- label: 'companion below 3 solar masses'
  value: '11 percent'
  dim: 'cautious case, own solution'
- label: 'period'
  value: 'about 11 to 15 years'
  dim: ''
- label: 'Gaia passes'
  value: 'chi squared 448 for a straight path, 63 for a curved one'
  dim: '70 and 66 degrees of freedom'
- label: 'Pan-STARRS offset, epoch 2011.7'
  value: '19.0 mas west, 5.2 mas south'
  dim: 'scatter of similar stars 4.5 and 3.3 mas'
- label: 'star'
  value: 'G = 16.07, parallax 0.58 +- 0.05 mas, 5770 K'
  dim: 'Gaia DR4, single-star solution'
reproduce:
  command: uv run --with numpy python findings/code/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/reproduce.py
  files:
  - path: findings/code/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/reproduce.py
    label: 'Tests the curved path, the Pan-STARRS offset and prints the companion mass'
  - path: findings/code/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/gaia_passes.csv
    label: 'Gaia DR4 epoch astrometry, averaged per pass'
  - path: findings/code/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/panstarrs_offsets.csv
    label: 'Pan-STARRS mean positions against Gaia, target and reference stars'
  - path: findings/code/gaia-dr4-1818127211943458048-probable-dormant-black-hole-hendrik/orbit_draws.csv
    label: '2000 draws each of the orbit solution with and without the strongest Gaia pass'
  repo: null
  data_inputs: 'Gaia DR4 epoch astrometry; Pan-STARRS DR2; ZTF'
credit:
  observed_by: 'Gaia; Pan-STARRS; ZTF'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), comparison of proper motions in Gaia DR3 and DR4'
data:
  survey: 'Gaia'
  release: 'DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'Gaia DR4 binary tables'
  - '16 papers on Gaia DR4, among them arXiv 2612.41239, 2612.30798, 2612.04279 and 2612.29369'
  - 'Black Hole Atlas (Zenodo 25576577)'
  - 'SIMBAD through a mirror, NED, OpenAlex'
  result: 'No entry as a binary or compact object candidate was found (31 Dec 2026). The method is not new: El-Badry et al. (arXiv 2612.41239) found twelve black holes in the same data, this star is not among them. The full OpenOrbit catalog could not be searched and may contain an orbit for this star.'
reported_to: not yet
---

## Plain-language summary

A star like the sun is being pulled around by something invisible. The motion shows that the invisible object is probably heavier than any neutron star. Such silent black holes give off no light and can only be found this way.

## Results

- **Curved path.** A straight path does not fit the Gaia passes, a curved one fits them completely.
- **Old images agree.** Pan-STARRS shows the star where the orbit predicts it, years before Gaia. According to the search, ZTF positions after 2018 agree as well.

## Discussion

- **Gaia alone is not enough.** Without one single pass, the Gaia data alone give a median of only 3.6 solar masses. The high mass then rests on the ground positions.
- **Faint neighbor.** A star of G = 19.9 lies 1.6 arcsec to the south-southwest and can pull the ground positions toward it. The offset points almost due west. The pull was a free quantity in the solution.
- **Neutron star.** It is not excluded.

A few radial velocities over one to two years would test the orbit.
