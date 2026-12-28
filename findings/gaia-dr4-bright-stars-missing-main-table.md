---
id: gaia-dr4-bright-stars-missing-main-table
name: 'One fault cost the main table of Gaia DR4 about 138,500 stars brighter than magnitude 17: a whole-sky count and list'
short_description: Gaia DR4's main table lost about 138,500 stars brighter than magnitude 17 to one fault; five are naked-eye stars
claim: 'One fault cost the main table of Gaia DR4 (gaia_source) about 138,500 stars brighter than G 17 that are in Gaia DR3, among them Alpha Sextantis, Rho Herculis A, Sigma Ceti, Eta Capricorni and 17 Sextantis. The effect was known: Megan Bedell noted on 2 December 2026, in the code of her Kepler cross-match, that DR4 left out both members of some duplicate pairs, and Matthew J. Hooton gave the rate and the cause on 17 December (about 1 in 1,000 stars, cause found in five cases). Added here: a count over the whole sky, a list of the 3,724 brightest entries, and checks against DR3. Both DR4 records of each star are still in the all_source tables.'
claim_type: catalogue audit (whole-sky count and list of an effect reported by M. Bedell and M. J. Hooton)
kind: stars missing from a catalogue table
uat:
- Catalogs
- Astronomy databases
- Astrometry
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-bright-stars-missing-main-table/figure.webp
  figure_caption: 'Top: number of entries per square degree over the whole sky (white: none), with the five naked-eye stars. Bottom left: brightness of the stars, with a jump at G 16. Bottom right: how much fainter the preferred DR4 record of each star is than the one with the calibrated magnitude.'
coords:
  ra_deg: 151.984453
  dec_deg: -0.371718
  epoch_mjd: null
identifiers:
- Alpha Sextantis
- HR 3981
- Gaia DR3 3830286576563947136
summary_rows:
- label: Stars lost to this fault
  value: about 138,500 brighter than G 17 (137,100 to 140,000)
  dim: 142,246 entries counted; 974 of 1,000 drawn at random are in DR3 and missing
- label: Share
  value: about 1 in 1,100 DR3 stars brighter than G 17
  dim: 158 million such stars, from 4 million random DR3 sources; Hooton gives about 1 in 1,000
- label: Naked-eye stars among them
  value: Alpha Sextantis, Rho Herculis A, Sigma Ceti, Eta Capricorni, 17 Sextantis
  dim: V magnitude 4.5 to 5.9
- label: Known planet hosts among them
  value: HATS-39, Kepler-1046, Kepler-1715, Kepler-1791
  dim: at least these four
- label: Coordinates on this page
  value: Alpha Sextantis
  dim: the brightest one
reproduce:
  command: 'cd findings/code/gaia-dr4-bright-stars-missing-main-table/ && python3 check_list.py'
  files:
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/README.md
    label: What each file is, definitions and all counts
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/missing_brighter_than_13.csv
    label: The 3,724 entries brighter than G 13, each checked in DR3 and DR4
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/queries.sql
    label: Archive queries, for one small part of the sky at a time
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/planet_hosts.csv
    label: The four planet hosts, with their records
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/random_sample.csv
    label: 1,000 entries drawn at random, with the same checks
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/test_regions.csv
    label: The seven test regions, with their counts
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/test_regions_missing.csv
    label: The 538 DR3 stars of the test regions without a similar source in DR4's main table
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/count_from_files.py
    label: Counts the entries from ESA's public files
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/check_list.py
    label: Recounts the quoted numbers from these tables
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/make_figure.py
    label: Draws the figure
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/counts_brightness.csv
    label: Entries by brightness, with the share of DR3 stars
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/counts_difference.csv
    label: Entries by brightness difference of the two records
  - path: findings/code/gaia-dr4-bright-stars-missing-main-table/counts_sky.csv
    label: Entries by place on the sky
  repo: null
  data_inputs: Public Gaia data, listed under data.
credit:
  observed_by: ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Stars left out together with their duplicate: Megan Bedell (github.com/megbedell/gaia-kepler.fun, code of 2 December 2026, table descriptions of 4 December). The rate and the cause: Matthew J. Hooton, in the notes to the star database of Hooton & Pedersen (github.com/mhooton/gaia-tmass-sqlite, 17 December 2026; Zenodo 25343875). Two planet hosts without a DR4 counterpart: Sean Russell (Zenodo 25017544, 9 December 2026). Whole-sky count, list and bright stars: Haden Wasserbaech, working with Claude AI agents. The two selection rules: Gaia DPAC.'
data:
  survey: Gaia DR4; Gaia DR3
  release: Gaia DR4 all_source_astrometry, all_source_photometry and gaia_source (every file read), dr3_neighbourhood and bright_source_astrometry; Gaia DR3 gaia_source; Bright Star Catalogue (VizieR V/50) for names and V magnitudes; Hipparcos (VizieR I/311)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required); read in part through the GAVO data centre (Heidelberg). VizieR catalogue access tool and SIMBAD, CDS, Strasbourg. Planet hosts: list of S. Russell (Zenodo 25017544), from the NASA Exoplanet Archive.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries and pull requests, GitHub code, repositories and issues, index of Zenodo records, arXiv (search and the December 2026 papers on Gaia DR4), web search
  - 'ESA: known issues of Gaia DR4 (37 items, last changed 22 December 2026), DR4 documentation chapters 18 and 21, and the DR4 papers on validation (Fabricius et al., arXiv 2612.02792), astrometry (Hernández et al., arXiv 2612.03167) and content (arXiv 2612.06191)'
  - SIMBAD (Harvard mirror), for the names and DR3 numbers of the nine stars named here
  - 'Not searched: ADS full text (daily limit reached)'
  result: 'Bedell (gaia-kepler.fun, 2 and 4 December 2026) notes that DR4 left out both members of some duplicate pairs; by its description, her Kepler table marks sources that are only in the all_source tables (we read her code and descriptions, not the table itself). Hooton (17 December 2026) states that about 1 in 1,000 DR3 stars is not in the main table, and gives the cause from five cases. Russell (9 December 2026) lists three planet hosts without a DR4 counterpart within 4 arcsec: Kepler-1046 and Kepler-1791, which are in our count, and the fast-moving Teegarden''s Star, which is not. ESA documents both selection rules, says that nearly 9 million sources with good astrometry but no usable photometry are absent, and says that 1.2% of all DR3 sources have no probable match in the DR4 main table. Two of its texts describe similar losses in other places: about two million where the pipelines AGIS and SEAPipe met (Fabricius et al., section 3.3.2), and two groups of about 3 million sources each tied to the losing record of an AGIS duplicate (documentation, section 18.4.2). In our entries both records come from AGIS. Fabricius et al., section 8.3, count 355,485 sources with a valid radial velocity that are not in gaia_source, nearly all flagged as duplicates, and say that about 300,000 of these velocities are not represented there; they do not say whether the stars themselves are missing. Jo Bovy (github.com/jobovy/vertical-waves-dr4, paper draft of 3 December 2026) finds that 5% of nearby stars with good parallaxes are not in gaia_source, about half of them duplicates of other sources; he does not say that some are lost together with their duplicate. We found no statement by ESA that bright stars are lost through duplicates, and no whole-sky count or list by anyone.'
reported_to: not yet
---

## Plain-language summary
One fault has cost the main star table of Gaia's fourth data release (DR4) about 138,500 stars brighter than magnitude 17 that the third (DR3) had. Five of them are visible to the naked eye. DR4 still has them all in its longer tables.

## Introduction
Megan Bedell noted on 2 December 2026, in the code of her Kepler cross-match, that DR4's main table, `gaia_source`, left out both members of some duplicate pairs. Matthew J. Hooton reported on 17 December that about 1 in 1,000 DR3 stars is missing there, and found the cause in five cases. New here: a whole-sky count, a list and checks.

## Methods
We read every file of DR4's two `all_source` tables and of `gaia_source`, then looked up 1,000 random entries and all 3,724 brighter than G 13 in DR3 and in DR4's main table.

## Results
**Cause.** Each of these stars has two (rarely more) DR4 records at nearly the same position. Of such a pair the main table takes only the preferred record, and only if it has a calibrated magnitude. Here the preferred record has none, and the one with the magnitude is set aside as a duplicate.

**Count.** 142,246 such entries are brighter than G 17. Of the 1,000 random ones, 974 are in DR3 and missing from DR4's main table: about 138,500 ± 1,400 stars (95% range), 1 in 1,100 of that brightness. Of the 3,724 brighter than G 13, 3,682 are.

**Planet hosts.** At least four are missing: HATS-39, Kepler-1046, Kepler-1715 and Kepler-1791. Sean Russell had already listed Kepler-1046 and Kepler-1791 as having no DR4 counterpart.

**Origin (our reading, not proven).** The preferred record is typically 3 magnitudes fainter. For 56 ± 2% of the entries fainter than G 16, the main table lists a neighbour of just that brightness, about 0.25 arcsec away. There, we think, the neighbour's record took over the star's position, a mix-up ESA describes (Fabricius et al., section 6.2). Only 35 ± 3% of the brighter entries have such a neighbour. The cases without one stay unexplained.

**Jump at G 16.** 1 star in 2,400 is missing just brighter than G 16, 1 in 800 just fainter. We do not know why.

## Ruled out

| Other explanation | Why not |
|---|---|
| Listed under another number | 20 of 1,000 have a similar source within 1 arcsec; at places shifted by 20 arcsec, 10 do. ESA's own DR3-DR4 neighbour table has no probable match (0.06 arcsec, about 0.3 magnitudes) for any of the 4,631 missing stars we looked up |
| Not real stars | 993 of 1,000 are in DR3 at the same place and brightness; at shifted places, 1 |
| Moved to ESA's table of 49 very bright stars | None of the 3,724 brightest is there |
| Reading error | Two separate scans of all files agree; a third reading of five sky regions gave the same 411 entries |

## Limits
- Do not trust the values blindly: 99.7% of the entries brighter than G 13 have RUWE above 1.4, a poor single-star fit. Alpha Sextantis has parallaxes of 8.4 ± 0.2 and 4.8 ± 0.4 mas in DR4, 7.7 ± 0.4 in DR3 and 11.5 ± 1.0 from Hipparcos.
- Not counted: stars missing for other reasons, more naked-eye stars among them. Iota Leonis and Zeta Sagittarii, for example, are in DR3 but not in DR4's main table; Alpha Gruis is in ESA's table of 49 very bright stars instead.
- Not counted: stars listed with a wrong magnitude. Seven test regions, not a fair sample of the sky, have 244 of these beside 286 missing stars.
- Another 980,000 entries are fainter than G 17 or have no magnitude. We did not test how many are real stars.
