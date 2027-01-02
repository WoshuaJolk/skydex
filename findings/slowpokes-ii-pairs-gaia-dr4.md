---
id: slowpokes-ii-pairs-gaia-dr4
name: "Gaia DR4: 1,953 of 4,318 Tested SLoWPoKES-II Star Pairs Do Not Move Together"
short_description: "Tested share of unrelated pairs: 46%, and 2% within 2 arcsec but 91% beyond 12"
claim: "SLoWPoKES-II (Dhital et al. 2015) lists 105,537 wide pairs of stars found from position, brightness and colour. We drew 10,000 at random and tested the 4,318 that Gaia DR4 measures well enough. In 2,310 both stars agree in distance and in motion across the sky, in 1,953 they do not, and 55 are unclear. Of the 1,953, all but 2 fail on motion; the distances alone are seldom sharp enough to decide. The share is 46 per cent of the clear cases, and it depends mostly on separation: 2 per cent below 2 arcsec, 13 at 2 to 4, 46 at 4 to 8, 81 at 8 to 12 and 91 beyond. The mean printed probability of chance alignment of the same pairs is 2.3 per cent. Velocities from DESI spectra support the verdicts, and star counts around the pairs lead to a similar share of unrelated pairs. For the whole list we estimate 55 to 62 per cent. Pairs whose separation times printed distance is below 2,750 au (a fifth of the list) are safer: 10 per cent do not match, and 15 per cent of pairs not used to set that limit. Moving together does not prove that two stars are bound."
claim_type: audit
kind: catalogue-test
uat:
  - "Wide binary stars"
  - "Low mass stars"
  - "Proper motions"
moving: false
batch_count: 1953
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
summary_rows:
  - label: "Pairs tested"
    value: "1,953 of 4,318 do not share"
    dim: "2,310 share, 55 unclear"
  - label: "Clean DR4 fit for both stars"
    value: "1,915 of 4,210 do not share"
    dim: "2,245 share, 50 unclear"
  - label: "Printed chance probability"
    value: "0.023 on average"
    dim: "same 4,318 pairs"
  - label: "Closer than 4 arcsec"
    value: "156 of 1,447 do not share"
    dim: "beyond 8 arcsec: 1,081 of 1,269"
  - label: "Under 2,750 au (rule for users)"
    value: "147 of 1,473 do not share"
    dim: "other sampled pairs, looser test: 50 of 330"
  - label: "Close equal pairs (control)"
    value: "18 of 252 do not share"
    dim: "about 24 unrelated pairs expected"
  - label: "DESI velocities, Gaia says no match"
    value: "108 of 124 differ"
    dim: "Gaia says match: 8 of 258"
  - label: "Field stars (control)"
    value: "17 of 2,866 share"
    dim: "0.6%"
reproduce:
  command: "python3 findings/code/slowpokes-ii-pairs-gaia-dr4/check.py"
  files:
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/pairs_1.csv
      label: "The 4,540 pairs with small enough errors, with Gaia values and verdict (part 1 of 3)"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/pairs_2.csv
      label: "Part 2 of 3"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/pairs_3.csv
      label: "Part 3 of 3"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/equal_pairs.csv
      label: "300 close pairs of equal brightness and colour"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/field_1.csv
      label: "3,324 field stars near the same first stars (part 1 of 2)"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/field_2.csv
      label: "Part 2 of 2"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/cells.csv
      label: "How the whole list divides by printed probability, separation and distance"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/equal_pairs_wide.csv
      label: "Equal pairs at 1.5 to 14 arcsec, and unrelated ones at 20 to 40"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/desi.csv
      label: "479 pairs with a DESI velocity for both stars"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/star_counts.csv
      label: "Pairs found from Gaia brightness and colour, and after shifting the sky"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/list_distance.csv
      label: "The looser test of 7,822 pairs with the list's own distances"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/list_size.csv
      label: "Pairs of the whole list below each limit of separation times distance"
    - path: findings/code/slowpokes-ii-pairs-gaia-dr4/check.py
      label: "Recomputes the verdicts and counts (Python with numpy, a few seconds)"
  data_inputs: "VizieR J/AJ/150/57 (table 3), read at the IDIA mirror (vizier.idia.ac.za) on 2027-01-01; Gaia DR4 and DR3 source tables (ESA Gaia archive); DESI DR1 stellar velocities (Milky Way Survey catalogue)"
credit:
  observed_by: "Sloan Digital Sky Survey, ESA Gaia and DESI"
  measured_by: "ESA Gaia DPAC"
  found_by: "The pairs and their probabilities are by Dhital et al. (2015). Test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC. DESI DR1, CC BY 4.0."
known_check:
  date: "2027-01-02"
  sources:
    - "Dhital et al. (2015, arXiv:1504.05249), the paper, and VizieR J/AJ/150/57"
    - "El-Badry and Rix (2018, arXiv:1807.06011; 2019, arXiv:1906.10128), El-Badry et al. (2021, arXiv:2101.05282), Tian et al. (2020, arXiv:1909.04765), Hartman and Lepine (2020, arXiv:2002.08850), Oelkers et al. (2017, arXiv:1611.07883), Zavada and Piska (arXiv:1810.13270, arXiv:2104.04231), searched for this list"
    - "CARMENES input catalogue IX (arXiv:2412.12264)"
    - "Works that cite the 2015 paper (OpenCitations), arXiv, Zenodo, DataCite, Crossref, web searches and the Skydex index, 2027-01-01 and 2027-01-02"
  result: "We found no published count of how many of these pairs Gaia supports. El-Badry and Rix (2019) matched the list to Gaia DR2 to study pairs of equal brightness and state no share of real pairs. Many single pairs can be judged from DR3 already: by our own calculation, 1,256 of our 2,310 sharing pairs pass the cuts of El-Badry et al. (2021) and 176 of the 1,953 others lie in its range and fail; most of the rest are beyond its distance or error limits. Its table was not opened. The supplement to the Washington Double Star Catalog was not opened, NASA ADS asked for a human check and was not searched, and OpenAlex and Semantic Scholar refused part of our requests."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/slowpokes-ii-pairs-gaia-dr4/chart.csv", "x": "printed_probability", "y": ["under_4_arcsec", "4_to_8_arcsec", "over_8_arcsec"], "line": ["printed_itself"]}
    mode: "scatter"
    x_label: "Printed probability of chance alignment"
    y_label: "Share that does not move together"
    series:
      - label: "Closer than 4 arcsec"
        style: points
        points:
          [[0.0019, 0.075], [0.0072, 0.095], [0.0144, 0.101], [0.0244, 0.129], [0.0345, 0.165], [0.0449, 0.194]]
      - label: "4 to 8 arcsec"
        style: points
        points:
          [[0.0019, 0.362], [0.0072, 0.393], [0.0144, 0.459], [0.0244, 0.481], [0.0345, 0.495], [0.0449, 0.489]]
      - label: "Over 8 arcsec"
        style: points
        points:
          [[0.0019, 0.862], [0.0072, 0.813], [0.0144, 0.852], [0.0244, 0.846], [0.0345, 0.858], [0.0449, 0.857]]
      - label: "Printed value itself"
        style: line
        points:
          [[0.0019, 0.0019], [0.0449, 0.0449]]
---

## Plain-language summary
Two stars that look close together may circle each other, or may lie far apart along the same line of sight. In 2015 a team searched the Sloan survey for wide pairs of small stars. Gaia had not yet published distances, so they estimated them from brightness and colour. Gaia has now measured how these stars move. In the part of a random sample that Gaia can test, a little over half of the pairs move together. Close pairs nearly always do, and most pairs more than 8 arcsec apart do not.

## Methods
**The list.** The printed probability is the average number of unrelated stars within the search limits around the first star in simulated skies. Pairs at 0.05 or less were accepted, and the values add up to 2,464 for the whole list (2.3 per cent). It is a number per star searched. The share of unrelated pairs among the finds also depends on how rare real pairs are. The list holds one pair for every 228 of the 24 million stars searched, so two unrelated finds per thousand stars searched would already make about half of it.

**The sample.** We drew 10,000 pairs at random and looked for both stars in DR4. We kept the 4,540 whose DR4 errors were small enough, judged without seeing distances or motions. The rule was then written down and run once. It set aside 222 more, mostly for a weak parallax.

**The rule.** A pair matches if the parallaxes agree within 3 errors and the speeds across the sky differ by less than 2 km/s plus the escape speed for two solar masses, with an allowance for errors. It does not match if the parallaxes differ by more than 5 errors and 5 per cent, or if the speed is over that limit by a further 5 km/s. Errors were multiplied by RUWE where that is above 1.

## Results

| Separation (arcsec) | Clear cases | Do not match | Mean printed probability |
|---|---|---|---|
| 1 to 2 | 311 | 2% | 0.7% |
| 2 to 4 | 1,136 | 13% | 1.6% |
| 4 to 8 | 1,547 | 46% | 2.5% |
| 8 to 12 | 758 | 81% | 3.0% |
| over 12 | 511 | 91% | 3.2% |

Motion decides: 1,951 of the 1,953 fail on it, half of them by a speed difference above 70 km/s. Only 61 also fail on parallax, and in 1,762 the parallaxes agree within their errors, which are large for such faint stars. Half of the matching pairs differ by less than 0.6 km/s. Some 12 to 24 of them should be unrelated, judging from field stars.

**The whole list.** Gaia tests near and bright pairs more easily. Weighted by printed probability, separation and distance, the share is 57 per cent; other weightings, with brightness or colour, give 55 to 62. A looser test, made afterwards with the list's own distances and motions only, reaches 7,712 of the 10,000 pairs: 55 per cent do not move together.

## Checks
- **Real pairs are not lost.** Among pairs of equal brightness and colour matched to our sample, 18 of 252 fail, where about 24 unrelated ones are expected. Out to 14 arcsec, 367 of 812 equal pairs fail, and counts at 20 to 40 arcsec predict 358. An unseen third star therefore explains few failures.
- **Velocities.** DESI has spectra of both stars for 479 pairs of the whole list. Where Gaia says the pair does not match, the velocities along the line of sight differ by over 10 km/s in 108 of 124; where it says match, in 8 of 258.
- **Star counts.** We counted pairs of red Gaia stars with the distance cuts of the list, before and after shifting the sky by a few arcminutes. Unrelated pairs should then make up 45 per cent of the pairs we tested beyond 2 arcsec, where 49 per cent fail.

The last two checks, the equal pairs beyond 4 arcsec and the rule below were added after the result.

**For users of the list.** Multiply the separation in arcsec by the mean printed distance in parsecs, and keep pairs below 2,750 (au). That keeps 21,511 pairs, of which 10 per cent do not match in our strict test. Among 330 sampled pairs that had no part in setting the limit, 50 (15 per cent) fail the looser test, against 68 per cent of all such pairs. Cutting on the printed probability alone helps less: at 1 per cent or below, 24 per cent do not match. Where Gaia has both stars, its motions decide each pair better.

## Limits
- Moving together does not show that two stars orbit each other.
- About one pair in five has no usable motion for both stars in DR4, so the share for the whole list is an estimate.
- Only the main table was tested, not those of very-low-mass stars, white dwarfs and subdwarfs.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
