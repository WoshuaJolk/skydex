---
id: gaia-dr4-cleaning-drops-microlensing-peaks
name: "Peak visits missing from Gaia DR4's cleaned light curves"
batch_count: 660
short_description: "Gaia's own cleaning removes many bright visits near the peak of known lensing events"
claim: "In microlensing events known from OGLE (2014-2019), 527 of the 660 listed here, the cleaning that Gaia DR4 applies before its variability searches removed 41 % (175 of 430) of the bright peak visits of 262 events that are not in Gaia's own lensing table, against 12 % (200 of 1,724) for 265 comparable events in it. This comparison was chosen after looking. Only about 39 of the 430 bright visits outside the table are expected by chance (also counted after looking), so most are light of the event, though not each one is shown to be; where OGLE predicts a rise of 30 % or more, the shares are 44 % against 7.5 %. It is not shown that the cleaning is why events are absent from the table."
claim_type: measurement
kind: "Gaia DR4 light-curve cleaning, tested on known microlensing events"
uat:
- Gravitational microlensing
- Astronomy data reduction
- Light curves
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-20'
viewer: figure
images:
  cutout: null
  figure: findings/assets/gaia-dr4-cleaning-drops-microlensing-peaks/figure.webp
  figure_caption: "Share of visits that Gaia DR4's cleaning removes, for OGLE events in and not in Gaia's lensing table."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- doi:10.5281/zenodo.25443083
summary_rows:
- label: Bright peak visits removed
  value: 41 % against 12 %
  dim: events not in Gaia's lensing table against comparable ones in it; chosen after looking
- label: Events that lose every bright peak visit
  value: 41 of 153 against 1 of 259
  dim: of events with at least one bright peak visit; not in the table, in the table (same range)
- label: Bright visits that OGLE predicts too
  value: 44 % against 7.5 %
  dim: 50 of 114, 71 of 941; OGLE predicts at least 30 % more light; rule written before this was counted
- label: Plainly matched to another star
  value: 12 of 262 against 0 of 265
  dim: marked in the table of events; without them 175 of 427, still 41 %; mark chosen after looking
- label: A learned copy of the cleaning
  value: 86 % of the gap (76-95 %)
  dim: trained on other stars of one bulge field, not told which events are in the table
- label: Table timescales that appear shifted
  value: about 7.7 to 11 of 164 events
  dim: evidence, not proof; range 2-17, counted after looking; no overall bias seen
reproduce:
  command: python3 findings/code/gaia-dr4-cleaning-drops-microlensing-peaks/reproduce.py
  files:
  - path: findings/code/gaia-dr4-cleaning-drops-microlensing-peaks/reproduce.py
    label: Recounts the shares, the counts per event and the brightness bins
  - path: findings/code/gaia-dr4-cleaning-drops-microlensing-peaks/events.csv
    label: The 660 events with their Gaia numbers and the counts of bright and removed visits; three columns give the longest run of bright visits before and after the cleaning, and whether a run of three or more with at least one visit near the event was there before the cleaning and no run of three was left after it; then the distance and the brightness difference of the star match, whether its colour is known, and a mark for stars plainly other than OGLE's
  repo: https://doi.org/10.5281/zenodo.25443083
  data_inputs: "OGLE-IV EWS 2014-2019; Gaia DR4 vari_microlensing, gaia_source, EPOCH_PHOTOMETRY and EPOCH_FLAGS_VARI (ESA archive). The controls, the learned copy and the timescale test are described in the Zenodo note."
credit:
  observed_by: "ESA Gaia Mission; OGLE (Early Warning System); KMTNet"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88)"
data:
  survey: "Gaia; OGLE-IV; KMTNet"
  release: "Gaia DR4 epoch photometry and variability flags"
  usage_rules: "Public ESA/Gaia/DPAC data; derived table only, CC BY 4.0"
known_check:
  date: '2027-01-01'
  sources:
  - "Wyrzykowski et al. 2026 (arXiv:2612.04044) and the Gaia DR4 documentation, 15.2.3.2 and 15.11"
  - "Zenodo, arXiv, GitHub, Hugging Face and the web"
  - "SkyDex, open and closed requests included (1 January 2027)"
  result: "The Gaia team describes the cleaning, names three events whose bright points were masked, and puts the table's incompleteness mainly down to sparse visits. Haden Wasserbaech (SkyDex, gaia-dr4-missed-microlensing, 22 December 2026) and the authors named there list brightenings that the table misses. No earlier count of removed peak visits was found."
reported_to: "Public note, not peer reviewed: doi:10.5281/zenodo.25443083 (all versions; version 4 is the newest)"
---

## Plain-language summary
Before Gaia searches its light curves, a cleaning step throws out single points that jump too far, which can include the very moment a star is brightened by a gravitational lens. In lensing events already known from the OGLE survey, that step removed 41 % of the bright peak visits of events that Gaia's own lensing table lacks, and 12 % for comparable events that it holds.

## Introduction
Anyone who looks for short brightenings in Gaia DR4 should know what the cleaned light curves leave out. The original visits and the flags are both public, so the loss can be counted.

## Methods
OGLE events of 2014-2019 were matched to Gaia DR4: 398 that are in the lensing table and 262 of 300 random ones that are not. Four pairs of the 262 share one Gaia star, so they are 258 stars; counting each star once gives 172 of 423 visits, still 41 %. A visit counts as bright when it is more than 3 sigma above the star's usual level within 1.5 Einstein times of the peak, and as removed when the variability flags use none of its G measurements. For the shares given here, table events are cut to the same range as the others (timescale 20 days or more, G brighter than 19), which leaves 265 of the 398. Two earlier studies of mine had already read the light curves of 42 of the 660 events; without them the shares are the same, 168 of 406 (41 %) and 189 of 1,575 (12 %), counted after looking. Far from the event, ordinary visits are removed only 0.3 to 0.4 % of the time, and bright ones about equally often in both groups (153 of 488 outside the table, 31 %; 24 of only 66 in it, 36 %).

Not every event is matched to the right star. Twelve of the 262 outside the table are plainly matched to another one: more than 0.5 arcsec from OGLE's place and more than 0.8 mag off in brightness, a mark chosen after looking; none of the 265 is. The table of events marks them and gives both numbers for every event. The distances suggest about 20 wrong matches in all among the 262 (at most 33, one-sided 95 % limit). The 12 hold 3 of the 430 bright visits and none of the 175 removed. On securely matched stars alone the gap stays (144 of 334, 43 %, against 156 of 1,387, 11 %).

## Results

| | not in the table | in the table, same range |
|---|---|---|
| Bright peak visits removed | 175 of 430 (41 %) | 200 of 1,724 (12 %) |
| Events with a bright peak visit that lose at least one | 95 of 153 | 101 of 259 |
| Events with a bright peak visit that lose all | 41 of 153 | 1 of 259 |
| Bright visits that OGLE predicts to be at least 30 % brighter | 50 of 114 (44 %) | 71 of 941 (7.5 %) |

The gap is there in every brightness bin. A copy of the cleaning, learned from other stars in one bulge field, makes 86 % of it (76-95 %); on the visits of the last row it makes 77 % (58-94 %, counted after looking). Of all 398 table events 164 lost a bright peak visit; there is evidence that the timescales of about 7.7 to 11 of these are shifted (range 2-17, counted after looking), with no overall bias seen; the rules of that test were written after its fits had been seen.

## Discussion
This describes what the cleaning did, not what it cost. Events outside the table also have fewer bright visits and lower peaks, and 605 of the table's 1,360 events were added from published lists after a look by eye. Are the 430 bright visits outside the table light of the events? Most are, by numbers counted after looking: far from the event 488 of 13,986 visits are bright (3.5 %), so near the peak, if they are as frequent there, about 39 of the 430 (7 to 12 %) are expected by chance. Not each one is shown to be: OGLE predicts a rise of 30 % or more at only 114 of them, and my timing check failed for these events (in events with a visit close to the peak, 62 of 121 predicted rises were seen, 51 %; the bar was 60 %). Version 2 of the Zenodo note said that about half are not shown to be lensing light, which was a wrong count, and that all rules were written before the data were opened, which was not so; version 3 corrected both. The last row of the table is the strictest comparison. On KMTNet events the gap is also seen (31 % against 13 %), but no rule was written for that beforehand; the test that had a rule counts events that no longer pass a simplified copy of the first search step after the cleaning. On OGLE these were 40 of 217 outside the table and 14 of 393 in it (6 of 265 in the same range). By the rule written beforehand that meant lost events; I set this reading aside after looking, because the other 177 keep such a run and are still not in the table, and a second channel feeds Gaia's search. On KMTNet, counting only runs with a visit near the event, it did not repeat: 14 of 184 against 2 of 50 (one-sided p = 0.29). A search run on the uncleaned visits would show how many events come back.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
