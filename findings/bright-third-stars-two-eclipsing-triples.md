---
id: bright-third-stars-two-eclipsing-triples
name: "Two Eclipsing Triples Where the Third Star Is the Bright One"
short_description: "In TIC 259168350 and TIC 199632809 the light comes mostly from the third star, not the eclipsing pair"
claim: "The eclipsing pairs TIC 259168350 and TIC 199632809 each circle a known third star every 3.5 years. The lines in Gaia DR4 spectra do not swing with the eclipse periods, so the third star gives most of the light. For TIC 259168350 this reverses a 2024 comparison that had Gaia following the pair. With Gaia's tilts, the eclipse times and the brightness, the third star has about 2 solar masses (1.7 to 2.5) in TIC 259168350 and about 0.7 in TIC 199632809."
claim_type: audit
kind: multiple-star-system
uat:
  - "Trinary stars"
  - "Eclipsing binary stars"
  - "Astrometric binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 291.972490
  dec_deg: 66.151660
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "TIC 259168350"
  - "Gaia DR4 2254791692203484800"
  - "TIC 199632809"
  - "Gaia DR4 1431986081247699200"
  - "Borkovits et al. 2026 (arXiv:2604.04004)"
summary_rows:
  - label: "TIC 259168350, third star"
    value: "about 2 solar masses"
    dim: "1.7 to 2.5 within the tilt error, if the pair gives little light"
  - label: "TIC 259168350, tilt of the wide orbit"
    value: "34 +/- 4 deg"
    dim: "Gaia DR4; our fit gives 33.1 +/- 3.5"
  - label: "TIC 199632809, third star"
    value: "about 0.7 solar masses"
    dim: "pair about 1.0 in total, giving about 20% of the light"
  - label: "TIC 199632809, tilt of the wide orbit"
    value: "38.2 +/- 0.6 deg"
    dim: "Gaia DR4; our fit gives 38.5 +/- 1.4"
  - label: "Deepest eclipses"
    value: "0.6% and 4%"
    dim: "TESS sector 73, TIC 259168350 and TIC 199632809"
viewer_data:
  plot:
    mode: scatter
    x_label: "Speed swing (km/s): above 0 third star, below 0 pair"
    y_label: "Improvement in chi-square over no motion"
    series:
      - label: "TIC 259168350"
        color: "#2563eb"
        style: line
        points: [[-16, -1701], [-12, -1116], [-8, -593], [-4, -406], [0, 0], [4, 205], [8, 249], [12, 242], [16, 50]]
      - label: "TIC 199632809"
        color: "#ea580c"
        style: line
        points: [[-16, -154], [-12, -106], [-8, -77], [-4, -22], [0, 0], [4, 2], [8, 0], [12, -16], [16, -15]]
reproduce:
  command: "python3 findings/code/bright-third-stars-two-eclipsing-triples/check_speeds.py && python3 findings/code/bright-third-stars-two-eclipsing-triples/check_orbits.py && python3 findings/code/bright-third-stars-two-eclipsing-triples/check_brightness.py"
  files:
    - path: findings/code/bright-third-stars-two-eclipsing-triples/check_speeds.py
      label: "Which star the spectra follow (Python with numpy; downloads 1 MB from ESA)"
    - path: findings/code/bright-third-stars-two-eclipsing-triples/check_orbits.py
      label: "Wide orbits, tilts and masses (Python with numpy, 10 seconds)"
    - path: findings/code/bright-third-stars-two-eclipsing-triples/check_brightness.py
      label: "Masses against the observed brightness (standard Python)"
    - path: findings/code/bright-third-stars-two-eclipsing-triples/spectrum_times.csv
      label: "Dates of the 84 spectra"
    - path: findings/code/bright-third-stars-two-eclipsing-triples/tic_259168350_visits.csv
      label: "Gaia DR4 position for each of 78 visits"
    - path: findings/code/bright-third-stars-two-eclipsing-triples/tic_199632809_visits.csv
      label: "Gaia DR4 position for each of 64 visits"
  data_inputs: "Gaia DR4 epoch astrometry, epoch RVS spectra and orbit table (ESA archive); eclipse-time orbits from arXiv:2604.04004; TESS 120 s light curves, sector 73 (MAST). Star brightness by mass from E. Mamajek's table (2022.04.16). The orbit values are entered in the scripts as constants. The eclipse depths were read from the light curves and have no script."
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public TESS data, NASA/MAST."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv and Zenodo, 2026-12-30"
    - "Skydex findings on GitHub, 2026-12-30"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
  result: "Both third stars are known: Mitnyan et al. 2024 (A&A 685, A43) and arXiv:2604.04004 found them from eclipse times, and the Skydex finding eclipse-clocks-third-stars-gaia-dr4 by Haden Wasserbaech lists both wide orbits as seen by Gaia. Table 7 of the 2024 paper says which component Gaia follows: the third star in TIC 199632809, which we find too, and the pair in TIC 259168350, where we find the third star. Gaia DR4's own table of masses gives the brighter star and its companion 1.75 and 1.81 solar masses in TIC 259168350, and 0.85 and 0.61 in TIC 199632809. No earlier paper found that weighs the third stars this way."
reported_to: "not yet"
---

## Plain-language summary
In each of these two systems, a close pair of stars eclipses every day and a half and also circles a third star every 3.5 years. The third stars were already known. Gaia's spectra show that most of the light comes from the third star, and that the eclipsing pair is the fainter part. Knowing which star shines makes it possible to weigh all parts of the system.

## Introduction
Mitnyan et al. (2024) and Borkovits et al. (arXiv:2604.04004) found the third stars because the eclipses come early and late as the pair moves towards us and away. That gives the size of the pair's orbit, but only multiplied by the sine of its tilt. Gaia DR4 adds the tilt and the motion of the light on the sky.

The motion of the light can be read in two ways. If the pair shines, the light moves with the pair. If the third star shines, the light moves with the third star, on the opposite side of the orbit. The masses differ greatly between the two. The 2024 paper compared its orbits with those of Gaia DR3 and marked Gaia as following the third star in TIC 199632809 and the pair in TIC 259168350. Those Gaia orbits came from positions alone, which cannot tell the two sides of an orbit apart. Speeds can.

## Methods
We used 45 and 39 public Gaia DR4 spectra. If the light came from two similar stars with a period of 1.5 days, its lines would swing by tens of kilometres per second or more. We shifted all spectra of a system by a trial motion, added them and measured how well the common spectrum fits. We tried swings with the eclipse period and swings along the wide orbit in both directions, and repeated the second test with shuffled dates.

We also fitted the wide orbits to the individual Gaia positions. The sum of the two orbit sizes, the pair's from the eclipse times and the third star's from Gaia, gives the masses for each assumed share of light. We then compared the brightness of ordinary stars of those masses with the brightness Gaia measured.

## Results
In both systems the lines do not move with the eclipse period. A swing of only 20 km/s with that period worsens the chi-square by about 1,060 in TIC 259168350 and 105 in TIC 199632809.

In TIC 259168350 the lines move along the wide orbit by 9 km/s in the direction of the third star. This is better than no motion by 255 in chi-square, and 200 shuffled sets of dates gave at most 63. In TIC 199632809 the motion along the wide orbit is too small to detect. The direction of the third star fits better than that of the pair by 54, which shuffled dates reach in 2 percent of cases. The case there rests mainly on the absence of a swing with the eclipse period.

In TIC 199632809 the third star has 0.73 solar masses if the pair gives 20 percent of the light, and the pair has 1.06 in total. Stars of these masses match the observed brightness to about 10 percent. With 10 percent of the light from the pair, the masses are 0.58 and 0.68, and the system would shine at only a quarter of what is seen.

In TIC 259168350 the third star has 2.03 solar masses if the pair gives no light, with a range of 1.7 to 2.5 from the error of the tilt. The pair then has about 1.6 in total. A share of 10 percent would make the system about three times too bright, so the pair gives little of the light.

## Discussion
Ordinary stars explain both systems, and no white dwarf is needed. In TIC 259168350 the third star is redder than an unevolved star of two solar masses, so it has probably begun to swell. The comparison with ordinary stars is then only a guide.

The masses assume that dust dims the light little and that each pair consists of two similar stars. The two methods also differ on the wide orbits. For TIC 199632809 Gaia gives an eccentricity of 0.49 and the eclipse times 0.33. For TIC 259168350 the periods are 1,294 and 1,322 days. We used Gaia's shape for the speeds and the published size for the pair's orbit.

The pairs must be seen nearly from the side because they eclipse, while the wide orbits are tilted by 34 and 38 degrees. The planes therefore differ by a large angle in both systems. Gaia DR4's own table of masses gives the brighter star and its companion 1.75 and 1.81 solar masses in TIC 259168350, and 0.85 and 0.61 in TIC 199632809. It does not use the eclipse times. Our masses differ most for the pair in TIC 199632809, where the light of the pair matters.

Spectra with higher resolution could show the faint lines of the pairs and measure all the masses directly.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
