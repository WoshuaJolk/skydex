---
id: usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik
name: 'USco J160018.4-223011: two long outbursts in 1902 to 1904 and 1947 to 1948, before the one of 2026'
short_description: 'Harvard plates: 42 detections near blue magnitude 14 to 15 in two outbursts, about 18 in between'
claim: 'The young M4.5 star USco J160018.4-223011 (TCP J16001844-2230106) in Upper Scorpius brightened in spring 2026. Digitized Harvard plates show two earlier outbursts. The star is at blue magnitude 14 to 15 on 11 plates from May 1902 to June 1904 and on 31 plates from April 1947 to August 1948. On more than 200 other plates from 1889 to 1952 it is missing or near its quiet level of 18 to 19. The outbursts lasted at least 2.0 and 1.4 years. The outburst of 2026 reached about the same blue brightness.'
claim_type: discovery
status: candidate
kind: 'recurrent accretion outbursts of a young star'
uat:
- Young stellar objects
- Stellar accretion disks
- Eruptive variable stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/context.jpg
  figure: findings/assets/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/plates.webp
  cutouts:
  - src: findings/assets/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/lightcurve.webp
    label: 'Blue brightness from 1889 to 1952'
  cutout_label: 'The star in Pan-STARRS, north up, star in the box'
  fov_arcsec: 240
coords:
  ra_deg: 240.07679
  dec_deg: -22.50319
  epoch_mjd: 32300
identifiers:
- 'USco J160018.4-223011'
- 'TCP J16001844-2230106'
- '2MASS J16001844-2230114'
summary_rows:
- label: 'first outburst'
  value: 'May 1902 to June 1904, 11 plates'
  dim: 'missing in October 1901 (limit 15.9) and April 1905 (limit 15.4)'
- label: 'second outburst'
  value: 'April 1947 to August 1948, 31 plates'
  dim: 'missing in July 1946 (limit 16.4) and February 1949 (limit 15.6)'
- label: 'blue brightness in outburst'
  value: '14 to 15'
  dim: 'up to 1.5 mag uncertain on single plates'
- label: 'check with separate code'
  value: '14.8 in June 1904, 14.9 in May 1947'
  dim: 'and about 18 in June 1900 and June 1946'
- label: 'quiet level'
  value: 'about 18 to 19'
  dim: 'deepest plates, weak signal'
- label: 'outburst of 2026'
  value: 'B = 14.1 to 14.5 in May 2026'
  dim: 'CBAT follow-up page; discovered by T. Kojima'
- label: 'position'
  value: 'mostly within 0.5 arcsec of the star'
  dim: 'sharp plates of the b and mf series'
- label: 'distance'
  value: 'about 138 pc'
  dim: 'Gaia, literature'
reproduce:
  command: uv run --with numpy python findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/reproduce.py
  files:
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/reproduce.py
    label: 'Measures the signal at the star in the cutouts'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/detections.csv
    label: 'All 42 detections in outburst with plate, magnitude and position offset'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1900-06-01_b25504.csv
    label: 'Plate b25504 of 1900-06-01, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1904-06-08_b34007.csv
    label: 'Plate b34007 of 1904-06-08, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1905-04-25_b35911.csv
    label: 'Plate b35911 of 1905-04-25, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1946-06-30_b71846.csv
    label: 'Plate b71846 of 1946-06-30, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1947-05-12_b72607.csv
    label: 'Plate b72607 of 1947-05-12, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1949-02-08_mf38049.csv
    label: 'Plate mf38049 of 1949-02-08, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/usco-j160018-4-223011-outbursts-of-1902-and-1947-hendrik/1949-05-01_b74681.csv
    label: 'Plate b74681 of 1949-05-01, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  repo: null
  data_inputs: 'Digitized plates from DASCH Data Release 7'
credit:
  observed_by: 'Harvard College Observatory plates, digitized by DASCH; Pan-STARRS (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while searching digitized Harvard plates for forgotten outbursts'
data:
  survey: 'DASCH'
  release: 'Data Release 7'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'CBAT follow-up page of the outburst'
  - 'OpenAlex and web search by names'
  - 'SIMBAD through a mirror'
  result: 'The star, its disk and the outburst of 2026 are known. No mention of the outbursts of 1902 and 1947 was found. The AAVSO index and the vsnet archive could not be searched.'
reported_to: not yet
---

## Plain-language summary

This young star flared up in spring 2026. Old photographic plates at Harvard show that it did so at least twice before, around 1903 and in 1947 and 1948, each time for more than a year.

## Results

- **On and off with the same telescope.** Plates of the rb series never show the star in 1945, 1946 and 1949, but do so throughout 1947 and 1948.
- **Three outbursts in 124 years.** The old ones began about 45 years apart, and all three reached a similar blue brightness.
- **Not a color effect.** The plates are sensitive to blue light, in and out of outburst.

## Discussion

- **Brightness.** The DASCH photometry and separate aperture photometry differ by up to 1.5 mag on some b plates. The star lies at the edge of the halo of a bright neighbor.
- **Gaps.** There is no deep plate between June 1904 and April 1905, and after 1952 the plates only reach about magnitude 15. More outbursts may be missing.
- **Type.** No spectrum exists from the old outbursts.

Plates in other archives from 1949 to 1990 could show whether there were more.
