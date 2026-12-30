---
id: rrc-second-beat-smaller-colour-lead
name: 'RRc-type RR Lyrae stars with two close beats: on average, their blue light runs less far ahead of their red light'
short_description: In pulsating RRc stars blue light runs ahead of red; with a second beat close by, the head start is smaller on average
claim: 'In RR Lyrae stars of type RRc the blue light curve runs slightly ahead of the red one. In Gaia DR4, 862 RRc stars with a second beat close to the main one show a smaller lead (BP over RP, main beat) on average than one-beat stars of similar period, colour and swing: 2.2 instead of 3.3 degrees of the cycle, a difference of 1.1 ± 0.1. The size depends on the stars: 0.7 ± 0.1 in the 251 with the closest matches, 2.4 ± 0.3 where the second beat has at least 0.45 of the size of the main one. ZTF shows the same in g and r, in a test with stars and a rule fixed beforehand that was passed narrowly: 1.0 ± 0.2 degrees. The cause is open.'
claim_type: 'measurement: light curves of known RR Lyrae stars in several colours'
kind: colour timing of RR Lyrae stars with two close beats
uat:
- RR Lyrae variable stars
- Blazhko effect
- Stellar pulsations
- Multi-color photometry
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/rrc-second-beat-smaller-colour-lead/figure.webp
  figure_caption: 'Left: how far blue light runs ahead of red light in the best-measured Gaia stars, with one beat (dashed) and with two close beats. Right: the lead minus that of similar one-beat stars, against the size of the second beat; bars are 1-sigma errors of the averages.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Lead of blue over red, two-beat stars
  value: 2.2 ± 0.1 degrees of the cycle
  dim: 862 RRc stars, main beat, Gaia BP and RP
- label: Lead of similar one-beat stars
  value: 3.3 degrees
  dim: about 4 minutes; from 9,345 RRc stars
- label: Difference
  value: 1.1 ± 0.1 degrees
  dim: 0.7 ± 0.1 in the closest-matched stars, 2.4 ± 0.3 where the second beat is strong
- label: ZTF, g and r
  value: 1.0 ± 0.2 degrees smaller
  dim: 110 two-beat against 105 one-beat stars; stars and rule fixed beforehand
reproduce:
  command: 'cd findings/code/rrc-second-beat-smaller-colour-lead/ && uv run --no-project --with numpy,pandas python compare.py && uv run --no-project --with numpy,pandas python null_test.py && uv run --no-project --with numpy,pandas python measure_lead.py'
  files:
  - path: findings/code/rrc-second-beat-smaller-colour-lead/README.md
    label: How the stars were chosen and compared, every file and column, what is not claimed
  - path: findings/code/rrc-second-beat-smaller-colour-lead/compare.py
    label: Recomputes the numbers of the page
  - path: findings/code/rrc-second-beat-smaller-colour-lead/null_test.py
    label: Tests the matching with one-beat stars in the place of the two-beat stars
  - path: findings/code/rrc-second-beat-smaller-colour-lead/two_beat_stars.csv
    label: The 1,847 RRc stars with a close second beat
  - path: findings/code/rrc-second-beat-smaller-colour-lead/ordinary_stars_1.csv
    label: The 9,345 one-beat stars, first half
  - path: findings/code/rrc-second-beat-smaller-colour-lead/ordinary_stars_2.csv
    label: The 9,345 one-beat stars, second half
  - path: findings/code/rrc-second-beat-smaller-colour-lead/ztf.csv
    label: The same measurement in ZTF
  - path: findings/code/rrc-second-beat-smaller-colour-lead/planted.csv
    label: Second beats planted into one-beat stars
  - path: findings/code/rrc-second-beat-smaller-colour-lead/measure_lead.py
    label: Measures the lead from a light curve
  - path: findings/code/rrc-second-beat-smaller-colour-lead/example_visits.csv
    label: Gaia DR4 light curves of 40 of the stars
  - path: findings/code/rrc-second-beat-smaller-colour-lead/example_start.csv
    label: Their starting frequencies
  - path: findings/code/rrc-second-beat-smaller-colour-lead/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public Gaia DR4 epoch photometry and ZTF light curves. Only 40 of the light curves are attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stars are from the Gaia DR4 RR Lyrae table (Clementini et al. 2026). Close second beats in RRc stars were known before (Netzel et al. 2018, OGLE).'
data:
  survey: Gaia DR4; ZTF
  release: Gaia DR4 epoch photometry (G, BP, RP), RR Lyrae table and total galactic extinction map; ZTF public light curves through the SNAD mirror
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023).'
known_check:
  date: '2026-12-29'
  sources:
  - Skydex (3,328 entries with their code files, and pull requests)
  - NASA ADS (abstracts and full texts) and arXiv, by topic
  - Public Gaia DR4 result archives on GitHub (21 local copies) and GitHub repository search; our own index of Zenodo records
  result: 'One star was measured before: Wils et al. (2008) give the timing difference between V and I for each beat of the RRc star LS Her. We found no comparison of a sample of such stars with ordinary RRc stars. Related work is named in the text. SIMBAD: not checked. VizieR: the search by keyword gave no usable answer.'
reported_to: not yet
---

## Plain-language summary
RRc stars are old stars that swell and shrink in 5 to 11 hours. Their blue light brightens and fades a few minutes ahead of their red light. With a second beat close to the first, that head start is on average a third shorter (2.7 instead of 4 minutes), and shorter still when the second beat is strong.

## Introduction
Such a second beat was found in 5.6% of the RRc stars in OGLE (Netzel et al. 2018), 10% in TESS (Benkő et al. 2023), 35% in Stripe 82 (Varma et al. 2024) and 5.4% here. It is usually read as the Blazhko effect, a slow change of the pulsation. In RRab stars, the other main type, that effect changes how far the temperature swings, but hardly how far the visible surface moves (Jurcsik and Hajdu 2017; Jurcsik et al. 2018). The lag between the two tends to be smaller than normal when the swing is weakest, with no systematic shift in the average light curve. Jurcsik et al. (2015) measured the timing between colours for RRc stars in the cluster M3. For one RRc star with close second beats, LS Her, Wils et al. (2008) found V and I 2.6 ± 0.3 degrees apart in the main beat and no clear difference in the beats beside it. This page compares hundreds of such stars with ordinary RRc stars.

## Methods
Of 34,200 known RRc stars in Gaia DR4, 1,847 have a close second beat, at most 12% faster or slower than the main one (1 with shuffled data). Gaia's own table (Clementini et al. 2026) already marks 665 of them as candidates for the Blazhko effect. For the 862 with good colours we measured how far BP (Gaia's blue light) runs ahead of RP (red) in the main beat, in degrees (360 = one cycle), and compared each with the 80 one-beat stars nearest in period, colour, swing, dust and brightness.

## Results
- **Lead:** 2.2 ± 0.1 degrees, against 3.3 in similar one-beat stars. The difference is 1.1 ± 0.1 (0.9 to 1.4 when compared in other ways).
- **The size depends on the stars:** the 251 stars with the closest matches, which have larger main swings and somewhat weaker second beats, show 0.7 ± 0.1 (the closest 79: 0.4 ± 0.2), the other 611 show 1.3 ± 0.1. Loose matching is not the reason (see below).
- **It grows with the second beat:** 0.7 ± 0.1 where that beat has less than 0.2 of the size of the main one, 2.4 ± 0.3 where it has at least 0.45 (1.7 to 2.5 in other ways).
- **ZTF:** the lead of g over r is smaller by 1.0 ± 0.2 degrees (110 two-beat against 105 one-beat stars). This narrowly passes the limit of 4 errors set beforehand. Without the allowance for star-to-star scatter, also set beforehand, it is 0.7 ± 0.2; a second way of fitting gives 0.8 ± 0.3. Either (about 3 errors) would have failed.
- **The second beat itself** has no such lead: BP runs 1.3 ± 0.2 degrees behind RP.

## Ruled out

| Other explanation | Test |
| --- | --- |
| Loose matching | one-beat stars put in place of the two-beat stars, with the same mismatches, lead 0.08 ± 0.04 degrees less, for close and loose matches alike: not quite zero, but far too little; the 251 closest matches, loosened on purpose, still give 0.6 ± 0.1 |
| A different mix of stars | one-beat stars, split into tenths by period, colour, swing, brightness or dust, average at least 3.0 degrees in every part |
| The second beat disturbs the fit | second beats planted into one-beat stars change the main lead by only 0.1 ± 0.1 degrees |
| Eclipsing or spotted stars in the list | these change by more similar amounts in blue and red; here BP swings 1.4 to 1.9 times as much as RP (461 best-measured stars) |
| One period of time | first half of the Gaia visits 0.8 ± 0.2, second half 1.1 ± 0.2 |

## Limits
- This is an average. Among the best-measured stars many two-beat ones have an ordinary lead, while 61 of 355 (17%) have none or a reversed one, against 32 of 471 (7%) similar one-beat stars. The stars were not matched in metal content, which Gaia gives for only 146 of the 862.
- The cause is open. By our own reasoning, not a model, a change of temperature alone would give a second beat with almost no lead. That is near the small lag of 1.3 degrees that we see, but does not explain the smaller lead of the main beat.
- No spectra or velocities were used. Lengyel et al. (2026, meeting abstract) have begun to use them for LS Her.
