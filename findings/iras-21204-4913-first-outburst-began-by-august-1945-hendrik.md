---
id: iras-21204-4913-first-outburst-began-by-august-1945-hendrik
name: 'IRAS 21204+4913: the outburst of the 1940s was under way by August 1945, three years earlier than known'
short_description: 'Harvard plates: nothing in October 1940, blue magnitude 16.2 in August 1945, 14.7 in September 1946'
claim: 'The young star IRAS 21204+4913 (TCP J21220926+4926242), in outburst since autumn 2025, had an earlier outburst that was known from Moscow plates of October 1948 to November 1952 (Burlak et al. 2026). Digitized Harvard plates show that it began at least three years earlier and rose slowly. The star is missing in September 1939 and October 1940, stands at blue magnitude 16.1 to 16.7 on four plates of August 1945, and reaches 15.3 in June 1946 and 14.6 in September 1946. Burlak et al. state that the speed of the rise was unknown.'
claim_type: discovery
status: candidate
kind: 'recurrent outburst of an FU Orionis star'
uat:
- FU Orionis stars
- Young stellar objects
- Stellar accretion disks
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/context.jpg
  figure: findings/assets/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/plates.webp
  cutouts:
  - src: findings/assets/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/lightcurve.webp
    label: 'Blue brightness from 1899 to 1963'
  cutout_label: 'The star before 2025 in Pan-STARRS, north up, star in the box'
  fov_arcsec: 170
coords:
  ra_deg: 320.53757
  dec_deg: 49.44016
  epoch_mjd: 31675
identifiers:
- 'IRAS 21204+4913'
- 'TCP J21220926+4926242'
summary_rows:
- label: 'September 1939 and October 1940'
  value: 'not seen'
  dim: 'fainter than about 16.8 and 15.7 in the check, about 17 in the search'
- label: '8 to 11 August 1945'
  value: '16.1 to 16.7'
  dim: 'four plates, position within 0.4 arcsec; the check gives 16.1 to 16.3 on three of them'
- label: 'June 1946'
  value: '15.3'
  dim: 'plate j00739; 15.4 in the check'
- label: 'September 1946'
  value: '14.6'
  dim: 'plate j01019; 14.7 in the check'
- label: 'July 1947'
  value: 'about 14.4'
  dim: 'plate rh14314; 14.0 +- 0.4 in the check'
- label: 'June 1950'
  value: '14.4'
  dim: 'plate rh15360'
- label: 'from September 1950 on'
  value: 'fainter than about 15.1'
  dim: 'plate limits'
- label: 'number of detections'
  value: '26 plates'
  dim: '77 more plates give limits'
reproduce:
  command: uv run --with numpy python findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/reproduce.py
  files:
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/reproduce.py
    label: 'Measures the signal at the star in the cutouts'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/detections.csv
    label: 'All 26 detections with plate, magnitude and position offset'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/1939-09-12_ir03021.csv
    label: 'Plate ir03021 of 1939-09-12, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/1940-10-27_mc31139.csv
    label: 'Plate mc31139 of 1940-10-27, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/1945-08-08_j00407.csv
    label: 'Plate j00407 of 1945-08-08, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/1945-08-10_j00417.csv
    label: 'Plate j00417 of 1945-08-10, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/1946-06-14_j00739.csv
    label: 'Plate j00739 of 1946-06-14, 61 by 61 pixels of 1.4 arcsec, star in the middle'
  - path: findings/code/iras-21204-4913-first-outburst-began-by-august-1945-hendrik/1946-09-21_j01019.csv
    label: 'Plate j01019 of 1946-09-21, 61 by 61 pixels of 1.4 arcsec, star in the middle'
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
  - 'OpenAlex full text by name'
  - 'arXiv and web search'
  - 'SIMBAD through a mirror'
  result: 'The star and both outbursts are known (Burlak et al., arXiv 2602.15157), without Harvard plates. No mention of detections from 1945 to 1947 was found. The AAVSO forum thread on the star and the Astronomer Telegrams 17556 and 17823 could not be read.'
reported_to: not yet
---

## Plain-language summary

This young star is erupting now and did so once before, in the 1940s. Old photographic plates at Harvard show that the first eruption started years earlier than known and built up slowly.

## Results

- **On by August 1945.** Four plates of one week show a point exactly at the star. Deeper plates of 1939 and 1940 show nothing.
- **Slow rise.** The star gained one and a half to two magnitudes in 13 months. The outburst of 2025 rose by almost five within weeks.
- **Two methods agree.** The DASCH photometry and separate aperture photometry match within about 0.3 mag.

## Discussion

- **Start.** It lies between October 1940 and August 1945. The plates in between only reach about magnitude 15.5.
- **Type.** No spectrum exists from that time. A weaker outburst of the EXor kind is possible.
- **Scatter.** The values of autumn 1946 vary between 14.5 and 15.6, partly because of coarse plates of the rh series.
- **Three plates left out.** On mc34128, j00983 and mc36081 the star is visible, but the calibration is ambiguous.

Moscow or Sonneberg plates from 1941 to 1945 could narrow down the start.
