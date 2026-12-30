---
id: pds-iota-chord-test
parent: pds-occultation-longitudes
title: Conflicting longitudes shift 103 chords of the 1983 Pallas occultation by about 9,600 km
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-29'
summary: NASA’s Planetary Data System and IOTA disagree on longitude signs in 4,430 stellar occultation records. In 411 of 432 occultations with comparison sites, the IOTA signs bring the timings into closer agreement.
evidence:
- label: Occultation timings matched
  value: 18,052 records with both disappearance and reappearance times
- label: Longitude conflicts
  value: 4,430 records in 2,657 events, including 2,066 records outside the earlier comparison
- label: Distance to other sites’ projected midpoints
  value: Median of 3,997 km as printed and 29.9 km with IOTA signs for 1,009 records
- label: Deliberate reversal at control sites
  value: Improved the median distance in 2 of 2,370 events
images:
  cutout: findings/followups/pds-occultation-longitudes/assets/pds-iota-chord-test/main.webp
  cutout_label: Each line joins the two timed contacts of a star behind Pallas on 29 May 1983. The animation switches longitude signs for 103 orange chords. Mint chords stay fixed. The dashed 350 km circle counts midpoints around the published centre. The lower panel shows all 125 chords.
  crosshair: false
  figure: findings/followups/pds-occultation-longitudes/assets/pds-iota-chord-test/detail.webp
  figure_caption: Each point shows the event median distance to the comparison sites before and after reversing longitude. Points below the diagonal improve after reversal. The right panel deliberately reverses longitudes that agree between the archives, leaving each tested site out of its own comparison.
reproduce:
  command: python3 -B findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/check.py
  data_inputs: Reduced projections of 18,052 PDS records matched to IOTA, Pallas chord endpoints, and Apophis position vectors from PDS, MPC and ESA. NumPy and pandas suffice for offline checks.
  files:
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/README.md
    label: Method, caveats and reconstruction from public archives
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/check.py
    label: Verify the counts and event comparisons offline
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/peers.py
    label: Compare each station to the other sites
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/figures.py
    label: Recreate the animation and comparison plot
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/pallas.csv
    label: Measured Pallas contact positions on the plane of the sky
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/vectors.csv
    label: Apophis shadow-axis positions in kilometres
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/tolerances.csv
    label: Two IOTA releases and three match tolerances
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/inputs.json
    label: Public data sources and hashes
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/fetch.py
    label: Download the public inputs
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/rebuild.py
    label: Recreate all reduced tables
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/plane.py
    label: Project the timed stations
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/cross.py
    label: Match the records without using signs
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/pallas.py
    label: Project the Pallas contact endpoints
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/vectors.py
    label: Compare Apophis positions across products
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/design.py
    label: Panel rendering helpers
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/chords1.csv
    label: Projected midpoints and flags, part 1
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/chords2.csv
    label: Projected midpoints and flags, part 2
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/chords3.csv
    label: Projected midpoints and flags, part 3
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/chords4.csv
    label: Projected midpoints and flags, part 4
  - path: findings/followups/pds-occultation-longitudes/code/pds-iota-chord-test/chords5.csv
    label: Projected midpoints and flags, part 5
---

## A single asteroid, two apparent shadows

On 29 May 1983, asteroid (2) Pallas passed in front of a star. At each observing site, the times when the star disappeared and reappeared trace a line across the asteroid’s silhouette. Astronomers call that line a chord.

Of 125 usable chords, 103 appear about 9,600 km from the published centre when reconstructed from the site longitudes in [NASA’s Planetary Data System v4](https://doi.org/10.26033/ap0g-wf63). Switching those 103 signs to the values in the [International Occultation Timing Association archive](https://occultations.org/sw/occult/) brings the two groups together. The median shift is 9,573 km. The number of chord midpoints within 350 km rises from 22 to 124. One outlier remains.

## Can the other observers tell us which sign works?

We matched 18,052 pairs of disappearance and reappearance times without using the coordinate signs. In all 4,430 cases where the IOTA file gives a negative longitude between 0° and 100° west, the PDS table gives a positive one. No other longitude signs differ. Those 4,430 include 2,364 of the earlier 2,400 conflicts and 2,066 outside the earlier match. The two archives share observations.

The PDS file provides a clue. All 21,094 longitude degree fields below 100° in magnitude lack a sign. All 18,061 larger ones have an explicit plus or minus. The longitude hemisphere field always says east. **Do not reverse every unsigned value.** Of the 9,594 matched unsigned records, 5,164 already agree with IOTA.

For 1,009 conflicting records we could use separate sites to test the sign. We projected each timed midpoint onto a plane perpendicular to the star’s direction and accounted for the motion of the shadow. We then measured its distance to the median position of sites whose longitude signs agree. The asteroid’s fitted centre cancels from this comparison.

The median distance fell from **3,997 km to 29.9 km**. The IOTA sign improved the median in 411 of 432 events. Excluding Pallas leaves 410 of 431. Requiring at least two comparison sites leaves 219 of 231. Reversing the sign at sites where both archives already agree improved just 2 of 2,370 control events.

## What this means for Apophis

For five chords across asteroid (99942) Apophis, the midpoint distance to the published centre falls from 4,538–10,459 km to about 0.08–0.19 km. These three events lack a comparison site with an agreed sign, so this check uses the published centre.

For all seven Apophis events in PDS v4, the shadow-axis position vectors in the PDS astrometry table match the corresponding Minor Planet Center and ESA records to the published precision. Those products can share a reduction. The evidence concerns the site coordinates used to reconstruct individual chords. It gives no reason to revise the orbit or Earth-encounter forecast for Apophis.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
