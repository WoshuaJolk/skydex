---
id: velocities-shifted-in-copies-of-2006-table
name: "36 Stars Carry Another Star's Velocity in Online Copies of One 2006 Table"
batch_count: 36
short_description: "Two blocks of rows slipped in VizieR and SIMBAD; the article itself is right"
claim: "In the VizieR copy of table 10 of Griffin & Cornell (2006) 31 stars carry the mean velocity of another star in the same table, and SIMBAD lists the same values. They are off by 0.4 to 58.6 km/s, with a median of 22.6 km/s. Five further stars carry a value from this paper in the velocity catalogue III/249, or there and in SIMBAD, because one digit of an HD number differs. The article itself is right in all 36 cases."
claim_type: correction
kind: correction
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Radial velocity"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "J/MNRAS/371/1140"
  - "2006MNRAS.371.1140G"
  - "VizieR III/249"
summary_rows:
  - label: "VizieR and SIMBAD, slipped rows"
    value: "31 stars"
    dim: "two closed blocks; the other 597 stars agree with the article"
  - label: "Size of the difference"
    value: "22.6 km/s"
    dim: "median; 28 of 31 are off by 10 km/s or more"
  - label: "Gaia nearer to the article"
    value: "31 of 31"
    dim: "Gaia DR3 velocities, DR2 for two stars"
  - label: "III/249, one digit of a star number"
    value: "5 stars"
    dim: "two of them in SIMBAD as well"
reproduce:
  command: "python3 findings/code/velocities-shifted-in-copies-of-2006-table/check.py"
  files:
    - path: findings/code/velocities-shifted-in-copies-of-2006-table/chart.csv
      label: The numbers in the chart
    - path: findings/code/velocities-shifted-in-copies-of-2006-table/rows.csv
      label: "The 36 stars: value listed, value in the article with its single measurements, the star the value belongs to, Gaia velocities"
    - path: findings/code/velocities-shifted-in-copies-of-2006-table/table10.csv
      label: "All 628 stars of the table: mean velocity and number of measurements in the article and in VizieR"
    - path: findings/code/velocities-shifted-in-copies-of-2006-table/papers.csv
      label: "Matches between III/249 and SIMBAD for each paper, as they stand and shuffled"
    - path: findings/code/velocities-shifted-in-copies-of-2006-table/check.py
      label: "Recomputes the counts (Python standard library)"
  data_inputs: "The article, as held by NASA ADS; VizieR J/MNRAS/371/1140 and III/249 (IDIA mirror and the China-VO copy); SIMBAD tables mesVelocities, ident and basic (IDIA mirror); XHIP, VizieR V/137D; Gaia DR3 gaia_source. All read 2027-01-01"
credit:
  observed_by: "R. F. Griffin and A. P. Cornell (2006)"
  measured_by: "The same authors; compiled by S. Malaroda, H. Levato and S. Galliani (III/249) and the CDS (VizieR, SIMBAD)"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR; SIMBAD; Gaia"
  release: "J/MNRAS/371/1140, III/249 and SIMBAD as read on 2027-01-01; Gaia DR3"
  usage_rules: "Public catalogues. SIMBAD and VizieR are services of the CDS, Strasbourg. Gaia: ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Web search, also for an erratum to the paper"
    - "DOI records through DataCite, which include Zenodo's, and Crossref"
    - "Skydex findings, by paper, by catalogue and by all 31 star numbers"
    - "ReadMe files of J/MNRAS/371/1140 and III/249"
    - "Zenodo, one search for the paper's reference code"
  result: "We found no report of this. Neither ReadMe has a note about these rows. Zenodo's own search was asked once, for the paper's reference code, and had no record; it was not searched by topic. The abstract search of NASA ADS was not used."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/velocities-shifted-in-copies-of-2006-table/chart.csv", "x": "gaia_velocity_km_s", "y": ["listed_velocity_km_s"], "by": "group"}
    mode: "scatter"
    x_label: "Velocity from Gaia (km/s)"
    y_label: "Velocity from the 2006 paper (km/s)"
    series:
      - label: "VizieR and SIMBAD"
        style: points
        points:
          [[14.02, 39.7], [-1.05, 13.9], [-12.19, -1.4], [1.69, -12.5], [6.62, 3.1], [29.18, 6.3], [41.15, 28.9], [13.99, 45.1],
           [24.42, 9.4], [11.51, 24.4], [34.42, 11.4], [34.55, 34.3], [8.68, 34.7], [24.01, 8.8], [39.6, 24.0], [0.09, -29.6],
           [-6.68, 15.0], [-28.3, 28.2], [15.38, 21.4], [28.42, -8.1], [21.56, -35.0], [-7.91, 12.8], [-36.06, -5.1], [12.86, -25.2],
           [-12.99, -63.1], [-24.42, -12.4], [-64.08, -7.1], [-8.42, -24.5], [-7.05, -65.4], [-23.77, -0.1], [-64.89, -6.8]]
      - label: "The article"
        style: points
        points:
          [[14.02, 13.9], [-1.05, -1.4], [-12.19, -12.5], [1.69, 3.1], [6.62, 6.3], [29.18, 28.9], [41.15, 45.1], [13.99, 9.4],
           [24.42, 24.4], [11.51, 11.4], [34.42, 34.3], [34.55, 34.7], [8.68, 8.8], [24.01, 24.0], [39.6, 39.7], [0.09, -0.1],
           [-6.68, -6.8], [-28.3, -29.6], [15.38, 15.0], [28.42, 28.2], [21.56, 21.4], [-7.91, -8.1], [-36.06, -35.0], [12.86, 12.8],
           [-12.99, -5.1], [-24.42, -25.2], [-64.08, -63.1], [-8.42, -12.4], [-7.05, -7.1], [-23.77, -24.5], [-64.89, -65.4]]
---

## Plain-language summary
A star's velocity tells how fast it moves toward us or away from us. In 2006 two astronomers published the velocities of more than 600 orange stars, most of them giants. In the online copy of their table two blocks of rows have slipped, so that 31 stars show the velocity of another star on the list. The printed article has every one of them right.

## Methods
SIMBAD and the catalogue III/249 (Malaroda, Levato and Galliani) both gather velocities from the literature and give the source of each. For every paper in both we matched equal velocities and kept those with one candidate on each side: 7,447 rows from 149 papers, omega Centauri left out. Of these, 95.5% lead to the same star, against 1.4% when the stars are shuffled inside each paper. This entry covers one of the papers behind the rest, [Griffin & Cornell (2006)](https://articles.adsabs.harvard.edu/pdf/2006MNRAS.371.1140G), and its whole table 10.

## The slipped rows
We compared all 628 stars in the article with VizieR's copy, J/MNRAS/371/1140. Velocity and number of measurements agree for 597. The other 31 form two unbroken blocks.

- **Area 14, HD 48732 to HD 53103, 15 stars.** Each has the velocity of the star one row above, and the top one has that of the last.
- **Area 16, HD 184626 to HD 190288, 16 stars.** Each has the velocity of the star two rows below, and the last two have those of the top two.

The number of measurements and the mark for a suspected binary moved along with the velocity. Star number, brightness, colour and type stayed in place.

**Which copy is right?** The article also prints the single measurements behind each mean. HD 190288 was measured at -65.3, -65.4 and -65.5 km/s, and its mean in the article is -65.4. VizieR and SIMBAD have -6.8. The single measurements fit the article's mean for all 31 stars. Gaia's velocities are nearer to the article for all 31: of 29 with a DR3 velocity, 4 are more than 3 km/s from the article and 28 from VizieR. III/249 has the article's values.

## One digit in a star number
In III/249 five values from this paper stand under a star that is not in its table, with an HD number that differs in one digit. The star that is in the table is missing from III/249 each time, while its type and number of measurements stand beside the value.

| Listed under | Belongs to | Velocity (km/s) | Types |
|---|---|---|---|
| HD 90016 | HD 90046 | -12.0 | K0 III; K0/K1 III |
| HD 90198 | HD 90498 | +53.4 | F, metallic lines; K0 V |
| HD 94128 | HD 94428 | -6.3 | A9 IV/V; K0 III |
| HD 96102 | HD 96402 | +88.1 | B8/9 III; G8 IV |
| HD 118011 | HD 118041 | +58.5 | G6 IV; K1 III |

Gaia DR3 has velocities for four of the five stars on the left. Three are far from the listed value: HD 90016 at +19.4 km/s, HD 90198 at +11.0 and HD 118011 at -8.2.

SIMBAD has the HD 90016 and HD 90198 values as well. For HD 90198 it is the only velocity there, so it is also the star's main velocity.

## Who is affected
- Anyone who looks for companions by comparing old and new velocities. HD 190288 seems to have changed by 58 km/s between VizieR's value and Gaia's. With the article's value the change is 0.5 km/s.
- The Hipparcos compilation XHIP (VizieR V/137D) gives +53.4 km/s for HD 90198 and -12.0 for HD 90016, with this paper as the source and its lowest quality mark. Its space motion and orbit for HD 90198 follow from that value. For the ten slipped stars that are in Hipparcos it has the right velocities, from another source.
- SIMBAD's main velocity for the 31 slipped stars comes from other sources and is not affected. The slipped values are in its list of measurements.

Until the copies are updated, take the velocities of the two blocks from the article or from `rows.csv`.

## Limits
- Gaia is a weak test for HD 51950, which is off by only 0.4 km/s, and for HD 188202, a possible binary whose velocity varies.
- Gaia's velocity for HD 94128 is -5.9 km/s with an error of 2.2, close to the listed -6.3. There the case rests on the article, which has HD 94428 and not HD 94128.
- In III/249 two more names, HD 19100 and HD 52600, stand for HD 191 and HD 526. Their positions there are those of the right stars with the leading zero hours lost, so we do not count them.
- The comparison also marked rows from 21 other papers. Some are chance matches or differences in naming; the rest we have not settled and do not count.
- SIMBAD and VizieR were read on mirrors. The main site was not checked. The slip is in the table file itself, which its ReadMe says came from the journal's electronic version, so it may have arisen before the file reached VizieR.
- Gaia DR4 velocities were not used, because its archive did not answer.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
