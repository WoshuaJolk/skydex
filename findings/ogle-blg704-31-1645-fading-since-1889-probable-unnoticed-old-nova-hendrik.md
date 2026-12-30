---
id: ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik
name: 'OGLE BLG704.31.1645: fading since 1889 on Harvard plates, probably an old nova whose outburst nobody noticed'
short_description: 'Blue magnitude 14 in the 1890s, 16 in the 1940s, 17.2 to 17.5 today; period 89.8 min, strong He II in ESO spectra'
claim: 'The 89.8 minute binary OGLE BLG704.31.1645 in Sagittarius has faded by about 3 magnitudes since the 1890s. Digitized Harvard plates show it at blue magnitude 14.3 in July 1889, 13.8 to 14.4 from 1893 to 1907, 14.8 in 1914, 15.8 in 1922 and 16.0 in 1949. Today it is at 17.2 to 17.5 (SkyMapper g, Gaia G), and Schmidt plates of 1981 and 1992 already show it near this level. Constant neighbors show no such trend. Unpublished ESO spectra of June 2025 show He II 4686 more than three times as strong as H beta. This fits an old nova that erupted before July 1889, like CP Puppis with a similar period. The eruption itself is not on any plate, and no shell is known.'
claim_type: discovery
status: candidate
kind: 'probable old nova'
uat:
- Classical novae
- Cataclysmic variable stars
- Interacting binary stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/context.jpg
  figure: findings/assets/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/plates.webp
  cutouts:
  - src: findings/assets/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/lightcurve.webp
    label: 'Own photometry on Harvard plates and the brightness today'
  - src: findings/assets/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/spectra.webp
    label: 'NTT spectra, light curve over the orbit and comparison with other sources'
  cutout_label: 'The star in the box, NTT pointing image, north up'
  fov_arcsec: 60
coords:
  ra_deg: 279.19702
  dec_deg: -34.29751
  epoch_mjd: 60850
identifiers:
- 'OGLE BLG704.31.1645'
summary_rows:
- label: 'blue magnitude 1889 to 1907'
  value: '13.8 to 14.4'
  dim: '16 plates; scatter of comparison stars 0.2 to 0.6'
- label: 'blue magnitude 1914, 1922, 1949'
  value: '14.8, 15.8, 16.0'
  dim: 'plates b45010, a12225 and three plates of 1948 and 1949'
- label: 'today'
  value: 'g = 17.2, G = 17.5'
  dim: 'SkyMapper DR4, Gaia DR3; varies by 0.85 mag over the orbit; the ATLAS reference catalog value of 18.2 is too faint'
- label: 'neighbors'
  value: '24 stars within 100 arcsec constant'
  dim: 'most to 0.1 mag, in the DASCH data over the same decades'
- label: 'orbital period'
  value: '89.787 minutes'
  dim: 'OGLE; confirmed in Gaia epoch photometry'
- label: 'He II 4686 / H beta'
  value: '3.5 +- 0.3 and 3.2 +- 0.5'
  dim: 'two NTT spectra of 24 June 2025; next best of 199 comparison sources 1.4'
- label: 'distance'
  value: 'about 2.4 kpc'
  dim: 'Gaia DR4 parallax 0.375 +- 0.076 mas'
- label: 'absolute magnitude today'
  value: 'about 5.3 in G'
  dim: '20 times brighter than the brightest ordinary polar compared'
reproduce:
  command: uv run --with numpy python findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/reproduce.py
    label: 'Compares the star with two constant neighbors on ten plates and fits the light curve'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/light_curve.csv
    label: 'Own aperture photometry on 31 plates, 1889 to 1949'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1890-05-23_b05255.csv
    label: 'Plate b05255 of 1890-05-23, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1895-06-05_b13581.csv
    label: 'Plate b13581 of 1895-06-05, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1896-10-16_b17709.csv
    label: 'Plate b17709 of 1896-10-16, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1897-08-27_a02673.csv
    label: 'Plate a02673 of 1897-08-27, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1903-09-18_b32633.csv
    label: 'Plate b32633 of 1903-09-18, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1907-06-30_b37696.csv
    label: 'Plate b37696 of 1907-06-30, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1922-10-09_a12225.csv
    label: 'Plate a12225 of 1922-10-09, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1940-04-04_a21670.csv
    label: 'Plate a21670 of 1940-04-04, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1937-08-02_b62315.csv
    label: 'Plate b62315 of 1937-08-02, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  - path: findings/code/ogle-blg704-31-1645-fading-since-1889-probable-unnoticed-old-nova-hendrik/1949-04-08_b74608.csv
    label: 'Plate b74608 of 1949-04-08, 81 by 81 pixels of 1.4 arcsec, star in the middle, north up, east left'
  repo: null
  data_inputs: 'Digitized plates from DASCH Data Release 7; ESO Science Archive; Gaia; SkyMapper DR4; ATLAS reference catalog'
credit:
  observed_by: 'Harvard College Observatory plates, digitized by DASCH; ESO New Technology Telescope; Gaia; OGLE'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while following up an unpublished archival spectrum on old plates'
data:
  survey: 'DASCH'
  release: 'Data Release 7'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'VSX'
  - 'GCVS'
  - 'Ritter and Kolb catalog of cataclysmic variables'
  - 'OpenAlex'
  - 'Zenodo'
  - 'arXiv'
  result: 'The star, its period and its unusual light curve were published by OGLE (arXiv 2404.17715), which lists the type as unknown. No nova, outburst or long-term fading at this place was found in the catalogs and papers searched. The ESO spectra belong to an observing program on ultra-short period variables, and a paper may be in preparation.'
reported_to: not yet
---

## Plain-language summary

This pair of stars has been fading for more than 130 years. That is what a white dwarf does after a nova explosion, while it slowly cools. The explosion must have happened before the first Harvard plate of July 1889, and apparently nobody recorded it.

## Results

- **Long decline.** Own photometry on plate images and the DASCH database agree within about 0.2 mag.
- **Not an effect of the plates.** The star changes against its neighbors on the same images. On plates of the same series it falls from 14.4 (a02673, 1897) to 15.8 (a12225, 1922) and 16.1 (a21670, 1940).
- **Hot white dwarf.** Strong ionized helium and the high luminosity fit a pair that is still heated by a past nova.

## Discussion

- **No eruption seen.** The nova is inferred from the decline. The eruption is on none of the plates. About eight novae with orbital periods below two hours are known (Schaefer 2022, arXiv 2207.02932).
- **Other kinds of pairs.** A luminous interacting binary whose mass transfer dropped over decades is not strictly excluded.
- **Blue plates and modern filters differ.** The step from 16.0 in 1949 to 17.2 to 17.5 today mixes two color systems, which can account for some tenths of a magnitude. The decline between 1893 and 1949 does not depend on this.

A deep H alpha image could show the shell. Records of guest stars in Sagittarius before 1889 could give the date.
