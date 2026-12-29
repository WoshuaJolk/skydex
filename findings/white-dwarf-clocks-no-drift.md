---
id: white-dwarf-clocks-no-drift
name: "32 white dwarfs with steady brightness cycles timed as clocks"
batch_count: 32
short_description: "No drift found in 32 white dwarfs with steady brightness cycles, timed as clocks over about 11 years"
claim: "The brightness cycles of 32 white dwarfs, 5 to 156 minutes long, were timed over 9.8 to 11.2 years with ZTF DR24 and Gaia DR4. No drift was found. The size of a drift here is its bend: how far the ticks stray, from the most early to the most late, from the best straight line through the whole time span. For 29 of the 32, a steady drift with a bend of 0.7 to 2 cycles, depending on the star (330 to 18,520 s), or larger was caught at least 8 times in 10 in test copies (15 copies per clock and size, sizes up to 4 cycles); for 3 the test can't tell. This is a limit on steady drifts of these stars, not on how common hidden black holes are."
claim_type: null-result
kind: "timing of white dwarf brightness cycles, search for unseen companions"
uat:
- White dwarf stars
- Stellar rotation
- Compact binary stars
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Clocks opened
  value: 32, no drift found
  dim: each once, under rules written first
- label: Smallest bend proven
  value: 0.7 to 2 cycles for 29 clocks
  dim: 330 to 18,520 s away from a straight line; caught at least 8 times in 10 in test copies, 15 per clock and size; can't tell for 3
- label: False finds
  value: 0 in 960
  dim: made-up copies of the 32 clocks without a drift
- label: Check star ZTF J2008+4449
  value: 2.0 +- 0.6 e-12 s/s
  dim: 3 times its error; published 1.80 +- 0.09 e-12; compared after the opening
- label: Not covered
  value: orbits under about 16 years
  dim: not caught reliably in an earlier test; full orbits of 16 to 40 years caught in 73 of 126, 93 of 113 and 46 of 91 copies at bends of 1, 2 and 4 cycles
viewer_data:
  export_pill: "32 white dwarf clocks, 9.8-11.2 years, ZTF DR24 and Gaia DR4"
  plot:
    mode: scatter
    title: "Smallest bend that the test catches at least 8 times in 10"
    x_label: "Length of one cycle (minutes)"
    y_label: "Bend away from a straight line, whole time span (minutes)"
    x_log: true
    y_log: true
    series:
    - label: "29 clocks with a proven bend"
      color: '#2a78d6'
      style: points
      points: [[5.502, 5.5], [8.5271, 8.5], [11.2726, 11.3], [14.7455, 29.5], [14.967, 10.5], [15.7582, 15.8], [28.9524, 57.9], [31.5937, 44.2], [31.9241, 31.9], [40.3114, 80.6], [40.3335, 40.3], [41.5606, 41.6], [43.4084, 30.4], [44.1982, 61.9], [61.2514, 61.3], [65.3802, 65.4], [65.8011, 46.1], [78.3253, 109.7], [78.9453, 157.9], [80.9304, 56.7], [81.9671, 57.4], [83.417, 83.4], [98.7501, 98.8], [100.311, 70.2], [115.633, 161.9], [137.342, 96.1], [149.069, 104.3], [154.333, 308.7], [156.208, 156.2]]
reproduce:
  command: python3 findings/code/white-dwarf-clocks-no-drift/reproduce.py
  files:
  - path: findings/code/white-dwarf-clocks-no-drift/reproduce.py
    label: Recounts the numbers from the table
  - path: findings/code/white-dwarf-clocks-no-drift/clocks.csv
    label: Each clock with position, cycle, time span, fitted bend and planted drifts caught
  - path: findings/code/white-dwarf-clocks-no-drift/orbit-copies.csv
    label: Planted orbits of 16 to 40 years, tried and caught per clock
  data_inputs: "ZTF DR24 light curves (g, r, i) and Gaia DR4 epoch photometry (G). Cycle lengths near those in the papers and records named in the table; where we found a period twice as long given or hinted at elsewhere, the table says so."
credit:
  observed_by: "ZTF; ESA Gaia Mission"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88)"
data:
  survey: "ZTF; Gaia"
  release: "ZTF DR24; Gaia DR4"
  usage_rules: "Public data; derived table only, CC BY 4.0"
known_check:
  date: '2026-12-28'
  sources:
  - "arXiv, Zenodo, DataCite, GitHub, Hugging Face and the web (28 December 2026)"
  - "Skydex, open and closed requests included (28 December 2026)"
  - "VSX, by position through VizieR (28 December 2026)"
  - "SIMBAD did not answer (26 and 28 December 2026)"
  result: "Known before: El-Badry et al. (arXiv:2612.05617, 3 December 2026) and Mathur (doi:10.5281/zenodo.25084091, 11 December 2026), timing of the white dwarf in Gaia BH27; Xiang and Li (arXiv:2612.07689, 4 December 2026), four massive white dwarfs timed over 12 years without drift, which also excludes a close companion of one of them, WD J0426-5025; another of the four is the steady star of our table, TIC 321159503; GD 356 (TIC 274239484, one of the 32), period checked before without change (arXiv:2103.01993, 2 March 2021); Janus J2033+3229 (one of the 32), period stable for three years (Caiazzo et al., arXiv:2308.07430, 14 August 2023); Mullally et al. (arXiv:0801.3104, 20 January 2008), the early and late arrival of the cycles of 15 pulsating white dwarfs, timed to find planets, with one candidate, GD 66, and an update by Winget et al. (2015, ASP Conference Series 493, 285); Yates et al. (arXiv:2602.17800, 19 February 2026), eclipse times of 43 pairs with a white dwarf, tested for outer companions and other causes; none of the 32 is in the lists of Mullally et al. or Yates et al. The same method on other kinds of stars, with ZTF and Gaia together: Varun Mathur (doi:10.5281/zenodo.25104052, on Skydex gaia-earlier-light-curves-more-long-timing-orbits, 11 December 2026), 4,560 eclipsing, ellipsoidal and pulsating stars, searched for orbits of years, with a single white dwarf among its usable clocks; Haden Wasserbaech (Skydex sx-phe-timing-orbits, 24 December 2026), 131 short-period pulsating stars, 40 of them with delays of one to three minutes. Searches by position among far more stars: Mathur (doi:10.5281/zenodo.25104153, 11 December 2026); Scaringi et al. (arXiv:2612.39784, 23 December 2026), white dwarfs within 500 pc; El-Badry et al. (arXiv:2612.41239, 24 December 2026), two new black holes beside white dwarfs. Same data or same stars: Jordan (doi:10.5281/zenodo.25669278, public since 26 December 2026), a search of 79,597 white dwarfs in the same ZTF DR24 data for new periods, drifting ones included. That list already holds one of the 32, Gaia 4001862578644425344 (31.59 minutes), in step over 8 of 8 seasons and with zero drift, as found here, and its search met a second one, J1719-1446, again; for the drift of another star, not one of ours, it names the light-travel delay round an unseen partner as one possible reason. Lin et al. (arXiv:2608.19493, 19 August 2026), a list of possible close pairs from ZTF DR23 that holds four of the 32, without a search for drifts. On Skydex: Wentao Li, Samir Mohammad and Mithil Salunkhe (nineteen-clocks-confirmed, 27 December 2026) found no measurable drift in the eclipse clocks of 19 other white dwarfs, one of which reached their mark but was not claimed; single spinning stars, for example two drift limits by Parker Tenney (gaia-dr4-rotating-wd-8065408 and gaia-dr4-magnetic-wd-3446528, both 10 December 2026) and the spin of WD 0121-429 used as a clock for its partner (wd-0121-429-gaia-dr4-tess-magnetic-double-white-dwarf, 19 December 2026); and a small hot star, not an ordinary white dwarf, whose 298-second cycle gets shorter (wdj1926-0034, 22 December 2026), for which a timing check over 12 years by Joshua Wolk (gaia-ztf-atlas-12yr-timing-audit, 23 December 2026) names an orbit in a wide triple as one possible reason. None of these Skydex stars is among the 32. A Skydex search by position for companions of the 1,067 white dwarfs within 40 pc (gaia-dr4-polluted-white-dwarf-companion-limits, 15 December 2026) holds three of the 32 and detected nothing at them. Brian Jordan (tess-8yr-compact-binary-etv-pdot-survey, 22 December 2026) timed the eclipses of 215 compact pairs, some with a white dwarf, and kept no light-travel-time candidate. A search for black holes or other heavy partners by timing the steady cycles of many white dwarfs in ZTF and Gaia was not found."
reported_to: "not yet"
---

## Plain-language summary
A spinning white dwarf with a spot brightens and fades like a ticking clock, and a heavy unseen partner would make the ticks come early or late. No drift was found in any of 32 clocks over about 11 years; for three of them the test can't tell, and small or curved drifts can be missed in all.

## Introduction
Timing the cycles of white dwarfs to find an unseen partner is not new: Mullally et al. (2008) did it for 15 pulsating ones, to look for planets, and Mathur (2026) used ZTF and Gaia together as clocks for 4,560 stars, nearly all of other kinds. In Gaia BH27 the ticks of a white dwarf run up to 80 minutes early or late as it circles a black hole. The question was whether other white dwarfs hide such a partner. The 32 used here have a steady cycle that is already published. It is often taken for the spin, but a spin is not shown for every one of them.

## Methods
ZTF and Gaia times were put on the Solar System's centre of mass and each cycle was followed with a straight and with a bent clock. The bend, used for every size here, is how far the ticks stray, from the most early to the most late, from the best straight line through the whole time span; with a steady drift, a clock set to the right time and rate at the start is off by four times the bend at the end. On BH27 the program gives back the published orbit at 0.91 +- 0.02 of its size; the discoverers' own timing gave 0.94 +- 0.03.

Two rules were used. Clocks were chosen with the looser one, which calls any bend of 0.25 cycles or more: steady copies had to keep a unique count of cycles, and planted drifts had to be caught at least 8 times in 10, averaged over one size and all larger ones. The result rests on the stricter one, written before the one opening: half a cycle or more, the same in green and in red light, and not carried by one half season. All counts below are for the stricter rule, and three chosen clocks do not reach 8 in 10 with it.

## Results
None of the 32 clocks drifts by either rule; the largest fitted bend is 0.09 cycles. In made-up copies of these 32 clocks with a planted steady drift, 15 per clock and size, the stricter rule catches 23 of 480 at a bend of half a cycle, 363 at 1 and 437 at 2; in 960 copies without a drift it finds none. For 29 clocks the smallest bend from which it catches at least 8 in 10, up to the largest size tried (4 cycles), is 0.7 to 2 cycles, depending on the star. It can't tell for Gaia 1454622616185847936, TIC 46199750 and TIC 299437785.

## Discussion
The limits are wide. The test is made for steady drifts; full orbits of 16 to 40 years are caught less often (73 of 126, 93 of 113 and 46 of 91 copies at bends of 1, 2 and 4 cycles; 128 were planned at each size, and those that would need a delay over 40,000 s were left out). Orbits under about 16 years were not caught reliably in an earlier test with the looser rule and are not covered. The opening was not fully blind, because an earlier control had already shown that the usable clocks, taken together, had no drift of about a cycle or more. A published rate is about one black hole in 40,000 white dwarfs, for periods of 100 days to 20 years (arXiv:2612.41239). Carried on to wider orbits, which is our assumption, it gives about 0.0001 black holes within reach of these clocks, so this says little about how many there are. The check star tests the time-keeping only: its known drift is too small for the rule. One cycle may be half a spin: for at least nine of the 32 a period twice as long is given or hinted at elsewhere, and the table marks them. Some cycles may not be a spin at all. Gaia 1454622616185847936 probably pulsates, says the list its cycle comes from; TIC 299437785 is in the VSX catalogue as a possible eclipsing pair; Lin et al. list TIC 741451769, TIC 313144249 and Gaia 2753189558472686464 among possible close pairs, though a single spinning star can explain such cycles too. VSX has five of the 32 under a type that is not a spin; the table says which. The bends are counted in brightness cycles, so they hold either way. At that rate about 300,000 such clocks would be needed to expect one black hole.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
