---
id: two-eclipsing-triples-third-star-gives-the-light
name: "In Two More Eclipsing Triples, the Third Star Gives Most of the Light"
short_description: "Gaia DR4 spectra of TIC 237202126 and TIC 441768471 follow the third star, not the eclipsing pair"
claim: "The eclipsing pairs TIC 237202126 and TIC 441768471 each circle a known third star, every 1.5 and 2.5 years. The lines in Gaia DR4 spectra move with the third star, by about 24 and 20 km/s, and fit that better than motion with the pair by 113 and 72 in chi-square, more than any of 500 shuffled sets of dates. Eclipse times, Gaia's tilts and the brightness then give the third stars about 1.3 suns (1.1 to 1.5) and 1.2 suns (1.0 to 1.4), with the pair supplying about 20 to 25 and 40 percent of the light."
claim_type: audit
kind: multiple-star-system
uat:
  - "Trinary stars"
  - "Eclipsing binary stars"
  - "Astrometric binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 292.82537
  dec_deg: 72.0602
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "TIC 237202126"
  - "Gaia DR4 2263613314508498176"
  - "TIC 441768471"
  - "Gaia DR4 1656793912290318336"
summary_rows:
  - label: "TIC 237202126, motion of the lines"
    value: "+24 km/s, with the third star"
    dim: "32 spectra; expected about 20"
  - label: "TIC 441768471, motion of the lines"
    value: "+20 km/s, with the third star"
    dim: "38 spectra; expected about 20"
  - label: "TIC 237202126, third star"
    value: "about 1.3 suns (1.1 to 1.5)"
    dim: "wide orbit tilted 81.7 +/- 2.3 deg, 533 d"
  - label: "TIC 441768471, third star"
    value: "about 1.2 suns (1.0 to 1.4)"
    dim: "wide orbit tilted 92.9 +/- 2.2 deg, 908 d"
reproduce:
  command: "python3 findings/code/two-eclipsing-triples-third-star-gives-the-light/check_triples.py"
  files:
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/line_motion.csv
      label: "The numbers in the chart"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/check_triples.py
      label: "Motion of the lines, wide orbits and masses (Python with numpy and scipy, 10 seconds)"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/orbit_tools.py
      label: "Orbit fits and brightness table used by the script (numpy and scipy)"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/tic_237202126_spectra.csv
      label: "32 Gaia DR4 spectra with their dates"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/tic_441768471_spectra.csv
      label: "38 Gaia DR4 spectra with their dates"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/tic_237202126_visits.csv
      label: "Gaia DR4 position for each of 70 visits"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/tic_441768471_visits.csv
      label: "Gaia DR4 position for each of 67 visits"
    - path: findings/code/two-eclipsing-triples-third-star-gives-the-light/make_inputs.py
      label: "How the visit and spectrum tables were made from the ESA downloads"
  data_inputs: "Gaia DR4 epoch astrometry and epoch RVS spectra (ESA archive); eclipse-time orbits from arXiv:2604.04004, entered in the script as constants. Star brightness by mass from E. Mamajek's table (2022.04.16)."
credit:
  observed_by: "ESA Gaia; NASA TESS (the published eclipse times)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public TESS data, NASA/MAST."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star, 2026-12-31"
    - "Text of arXiv:2604.04004 and 2612.32025 and the data behind the latter (Zenodo 25408167), 2026-12-31"
    - "Gaia DR4 orbit and mass tables, 2026-12-31"
    - "Skydex repository and Zenodo by TIC and Gaia number, 2026-12-31"
    - "Tables of Roberts (Zenodo 10.5281/zenodo.25668010) and Boubee (10.5281/zenodo.25597508), 2026-12-31"
  result: "Both third stars are known from eclipse times (Mitnyan et al. 2024, A&A 685, A43; arXiv:2604.04004), and Gaia DR4 lists both wide orbits. The Skydex entry 371-triple-stars-gaia-ztf includes TIC 237202126, already gives the light to the third star, and has two sets of masses: 4.7 suns (3.2 to 6.7) for the pair and 2.55 for the third star from speeds, and 1.4 (assumed) and 1.3 from the eclipse times. Boubee's list of fits includes TIC 237202126 among those that fail its selection. No text found that tests either star with the individual spectra. For TIC 441768471 no statement found on which star gives the light."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-eclipsing-triples-third-star-gives-the-light/line_motion.csv", "x": "swing_km_s", "line": ["tic_237202126", "tic_441768471"]}
    mode: "scatter"
    x_label: "Speed swing (km/s), above 0 third star, below 0 pair"
    y_label: "Gain in chi-square over no motion"
    series:
      - label: "TIC 237202126"
        style: line
        points:
          [[-40, -159.3], [-36, -150.1], [-32, -144.2], [-28, -136.3], [-24, -124.4], [-20, -104.8], [-16, -79.5], [-12, -57.3],
           [-8, -37.7], [-4, -14.9], [0, 0], [4, 15.4], [8, 32.1], [12, 36.6], [16, 40.4], [20, 38.4],
           [24, 47], [28, 43.3], [32, 37.8], [36, 38.9], [40, 37]]
      - label: "TIC 441768471"
        style: line
        points:
          [[-40, -131.8], [-36, -119.4], [-32, -101.2], [-28, -92.5], [-24, -89.8], [-20, -80.1], [-16, -65], [-12, -43.9],
           [-8, -25.4], [-4, -10.7], [0, 0], [4, 6], [8, 15.4], [12, 23.5], [16, 33.1], [20, 35.1],
           [28, 11.4], [32, 2], [36, -6.7], [40, -13]]
---

## Plain-language summary
In each of these systems two stars eclipse each other, and a third star circles the pair. Gaia sees one blended point of light. Its spectra show that the lines move the way the third star moves, so most of the light comes from the third star. Knowing which star shines makes it possible to weigh the parts.

## Introduction
Mitnyan and co-workers (2024) and Borkovits and co-workers (arXiv:2604.04004) found both third stars, because the eclipses run early and late as the pair moves away and back. This gives the size of the pair's orbit. Gaia DR4 adds the tilt and the motion of the light on the sky.

Gaia's positions alone leave two answers. The light can follow the pair or the third star, on opposite sides of the same orbit, and the masses differ greatly between the two. An earlier Skydex entry (bright-third-stars-two-eclipsing-triples) settled this for two other systems with Gaia's spectra. We apply the same test here.

## Methods
We used 32 and 38 public Gaia DR4 spectra. The published eclipse times fix the period, shape and dates of each wide orbit, so the only unknown is how fast the lines move and in which direction. We shifted the spectra by each trial motion, added them and measured how well they agree. We repeated the test with shuffled dates, with odd and even spectra, and with each half.

We fitted the wide orbits to the individual Gaia positions. The pair's orbit from the eclipse times and the light's orbit from Gaia then give all masses for each assumed share of light, and we compared the brightness of ordinary stars of those masses with the brightness seen.

## Results
In TIC 237202126 the spectra agree best for a motion of 24 km/s with the third star, better than no motion by 47 in chi-square. In 200 shuffled sets of dates the largest gain was 33. Motion with the third star at the expected 19 km/s fits better than motion with the pair by 113. In TIC 441768471 the best motion is 20 km/s with the third star, with a gain of 35 against at most 30 from shuffled dates, and the third star is preferred over the pair by 72. None of 500 shuffled sets reaches either preference. Odd and even spectra each prefer the third star in both systems, by 60 and 40 in TIC 237202126 and by 12 and 37 in TIC 441768471. The lines do not swing with the eclipse period in either system.

The positions give wide orbits of 533.1 +/- 2.5 and 908 +/- 8 days with tilts of 81.7 +/- 2.3 and 92.9 +/- 2.2 deg. The eclipse times give 534.6 and 915.4 days.

For TIC 237202126 the masses match the observed brightness when the pair gives 20 to 25 percent of the light. The third star then has 1.2 to 1.45 suns and the pair 1.4 to 2.0 in total. For TIC 441768471 the share is about 40 percent, the third star has 1.1 to 1.2 suns and the pair 1.9 to 2.1. The ranges in the claim allow a further 5 percent of the light either way.

## Discussion
Ordinary stars explain both systems. The masses agree with those of the 2026 paper, which found a minimum of 1.20 suns for the third star in TIC 237202126 and 1.20 +/- 0.05 for the one in TIC 441768471, from the eclipse times alone. Gaia DR4's mass table lists 1.23 and 0.91 suns (0.65 to 1.22) for the two parts of TIC 237202126. The first agrees with our third star. The second is lower than our 1.4 to 2.0 for the pair, and that table does not use the eclipse times.

The Skydex entry 371-triple-stars-gaia-ztf has two sets of masses for TIC 237202126. Its main table assumes 1.4 suns for the pair and finds 1.3 for the third star, close to our values. Its table of masses from speeds lists 4.7 suns (3.2 to 6.7) for the pair and 2.55 for the third star. The pair's two stars circle each other in 7.3 hours. Ordinary stars of more than two suns each would not fit in an orbit that short, and they would be about ten times brighter than the system we see. Our result supports the first set.

The brightness comparison assumes ordinary stars and pairs of two similar stars. Dust of about 0.5 mag in front of TIC 237202126 is uncertain. The spectra are faint, with a signal of only about twice the noise in each pixel, so the size of the motion is known less well than its direction.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
