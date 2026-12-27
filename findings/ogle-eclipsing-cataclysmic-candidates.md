---
id: ogle-eclipsing-cataclysmic-candidates
name: '25 OGLE eclipsing stars probably orbit in half the listed time; a second set of data backs this for 18'
batch_count: 25
short_description: On the listed periods the two eclipses would hide more than all the light; true periods are probably 2.8 to 7.5 hours
claim: '25 stars that OGLE''s 2026 Milky Way list files as non-contact eclipsing pairs probably have orbits of 2.80 to 7.50 hours, half of what OGLE lists. On the listed periods the two eclipses together would hide more than 100% of the light in OGLE-IV (24 of 25 at 3 sigma). A second brightness scale (Gaia DR4, OGLE V or OGLE-III) confirms that at 3 sigma for 18 of them; for the other 7 it does not decide. In Gaia the sum is 107 to 173% in the 14 stars with both eclipses caught (10 of them above 100% at 3 sigma), and 56 to 97% in 51 ordinary pairs measured the same way. One Gaia DR4 table already lists the same period for six, though its table of eclipsing binaries gives the doubled period for four of those. OGLE-GD-ECL-249461 is already on Skydex as a 12.04-hour eclipsing binary. The stars were chosen partly for short period, blue colour and flicker, the signs of cataclysmic variables, so these do not count as evidence for that class, and no spectrum confirms it.'
claim_type: 'measurement: probable half periods for catalogued stars'
kind: eclipsing stars with halved periods
uat:
- Cataclysmic variable stars
- Eclipsing binary stars
- Compact binary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/ogle-eclipsing-cataclysmic-candidates/figure.webp
  figure_caption: 'Top: Gaia light folded on the period OGLE lists, for one of the 25 ("candidate"), the old nova BT Mon and an ordinary pair; one dot per visit, 1 = the light just beside the eclipse, grey where more than half is gone. Bottom left: light lost in the two eclipses together; bars show one standard error. Bottom right: scatter outside eclipse, which was partly used to choose the stars.'
coords:
  ra_deg: 224.928333
  dec_deg: -63.473028
  epoch_mjd: null
identifiers:
- OGLE-BLG-ECL-059106
- OGLE-BLG-ECL-131966
- OGLE-BLG-ECL-140550
- OGLE-BLG-ECL-390807
- OGLE-BLG-ECL-413066
- OGLE-BLG-ECL-547195
- OGLE-BLG-ECL-636754
- OGLE-BLG-ECL-657869
- OGLE-GD-ECL-005593
- OGLE-GD-ECL-011103
- OGLE-GD-ECL-088184
- OGLE-GD-ECL-132906
- OGLE-GD-ECL-161416
- OGLE-GD-ECL-204008
- OGLE-GD-ECL-232172
- OGLE-GD-ECL-249461
- OGLE-GD-ECL-294726
- OGLE-GD-ECL-340210
- OGLE-GD-ECL-371539
- OGLE-GD-ECL-373929
- OGLE-GD-ECL-417786
- OGLE-GD-ECL-421064
- OGLE-GD-ECL-432026
- OGLE-GD-ECL-445261
- OGLE-GD-ECL-460198
- Gaia DR4 4060964837700417024
- Gaia DR4 4057400599001418624
- Gaia DR4 4040705472839316224
- Gaia DR4 4052193479416349952
- Gaia DR4 4053019491795264896
- Gaia DR4 4039882870449815808
- Gaia DR4 4104143071650320128
- Gaia DR4 4076625662782015744
- Gaia DR4 5338015874976182528
- Gaia DR4 5864202969930022784
- Gaia DR4 5864202974250938240
- Gaia DR4 5644188253649776640
- Gaia DR4 5257753931310172032
- Gaia DR4 5253992987398213376
- Gaia DR4 5343177605317749248
- Gaia DR4 5860572867885468288
- Gaia DR4 5855452785819020032
- Gaia DR4 5870989915921467520
- Gaia DR4 5874007315094827264
- Gaia DR4 5885314795753057792
- Gaia DR4 5882296052253640704
- Gaia DR4 5934765850902993920
- Gaia DR4 5932262670977902464
- Gaia DR4 5934189878686477696
- Gaia DR4 5928605592215458944
- Gaia DR4 5939183448119067776
summary_rows:
- label: Orbital periods
  value: 2.80 to 7.50 hours
  dim: half of the listed values
- label: Two eclipses together, Gaia
  value: 107 to 173% of the light (14 stars)
  dim: 51 ordinary pairs, 56 to 97%
- label: Half period backed by a second scale
  value: 18 of 25 stars at 3 sigma
  dim: the other 7 are not decided
- label: Flicker outside eclipse, Gaia
  value: 5 to 23% (21 stars)
  dim: partly selected for; 54 ordinary pairs, 1.4 to 4.1%
reproduce:
  command: 'cd findings/code/ogle-eclipsing-cataclysmic-candidates/ && uv run --with numpy,pandas python measure.py'
  files:
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/README.md
    label: What each file is
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/stars.csv
    label: 'All stars: positions, both periods, eclipse times, evidence'
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/measure.py
    label: The Gaia test, with the ordinary pairs
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/gaia_epochs.csv
    label: Gaia DR4 light curves used
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/gaia_second_entry_011103.csv
    label: Visits of the second Gaia entry of OGLE-GD-ECL-011103
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/control_stars.csv
    label: 'Ordinary pairs for the Gaia test: 14 of similar brightness, 40 stretched ones'
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/gaia_control_epochs.csv
    label: Their Gaia DR4 light curves
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/gaia_results.csv
    label: Result for each star
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/gaia_control_results.csv
    label: Result for each ordinary pair
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/measure_ogle.py
    label: The same test in OGLE's light curves (files not attached), with the control on stretched pairs
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/ogle_results.csv
    label: Its results
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/control_stretched.csv
    label: 1,068 pairs that Gaia's own table puts above 105%
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/control_stretched_results.csv
    label: Their light sums in OGLE-IV
  - path: findings/code/ogle-eclipsing-cataclysmic-candidates/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: OGLE Collection of Variable Stars (lists and light curves of November 2026, lists fetched again on 2026-12-26); Gaia DR4 epoch photometry (attached for these stars), source table and eclipsing binary table.
credit:
  observed_by: OGLE; ESA Gaia (DPAC); VPHAS+ (ESO)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stars are from the OGLE list of eclipsing binaries (Soszynski et al. 2026). OGLE-GD-ECL-249461 was posted earlier by @SinatrasC, with Paradigma Discovery Well.'
data:
  survey: OGLE-IV; OGLE-III; Gaia DR4; VPHAS+; ESO archive
  release: OGLE Collection of Variable Stars, eclipsing binaries of the bulge and disk (November 2026), I and V light curves; Gaia DR4 epoch photometry; VPHAS+ DR2; two GIRAFFE spectra of 2005
  usage_rules: 'Public data. OGLE: Soszynski et al. 2026 (arXiv:2611.25024), Udalski et al. 2008 and 2015. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). VPHAS+: Drew et al. 2014, based on observations made with ESO telescopes at the La Silla Paranal Observatory, programme 177.D-3023. ESO Science Archive: programme 275.C-5002. Star names and types: AAVSO International Variable Star Index (VSX).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries and their code files by Gaia number, OGLE name and position, and Skydex pull requests
  - AAVSO VSX by position (live) and, through VizieR, Ritter-Kolb, Downes, GCVS and lists of dwarf novae, hot subdwarfs, northern H-alpha emitters, X-ray sources and variable stars, all on 2026-12-24
  - SIMBAD by position (Harvard mirror)
  - Gaia DR4 tables of eclipsing binaries, short-timescale variables and classes
  - ADS full text by Gaia number and position name, arXiv (also the tables inside recent papers on cataclysmic variables), Zenodo records that mention Gaia DR4, GitHub code
  - ESO archive (raw and reduced spectra) and the SDSS DR20 list of BOSS spectra
  result: 'No earlier report of any of the 25 as a cataclysmic variable found. VSX has 12 of them, all as plain eclipsing stars, none with the period given here. OGLE itself listed OGLE-GD-ECL-005593 and 011103 as eclipsing stars in 2013 (Pietrukowicz et al.) and OGLE-BLG-ECL-059106, 131966, 140550, 390807 and 413066 in 2016 (Soszynski et al.), all with the doubled periods. OGLE-GD-ECL-249461 is in the Skydex entry southern-sdb-subluminous-short-period-binaries (@SinatrasC) as a 12.04-hour eclipsing binary, with six TESS sectors; the data table of that entry already notes that Gaia also lists half that period. Gaia DR4 (vari_short_timescale) lists the period given here for OGLE-GD-ECL-088184, 249461, 340210, 373929, 432026 and 445261, and half of it for 011103. The Gaia DR4 table of eclipsing binaries (vari_eclipsing_binary) has eight of the 25: 011103, 088184, 232172, 249461, 340210 and 432026 at the doubled period OGLE lists, 373929 at the period given here, and 460198 at four times it. Automatic classes: Gaia DR3 has six of the 25, all as eclipsing binaries, while it has the three known systems as cataclysmic variables; DR4 calls 20 of the 24 looked up eclipsing binaries and gives four no class. Mowlavi et al. (2021) list 12 as large-amplitude variables without a class. Spectra in the ESO archive and SDSS DR20: only OGLE-GD-ECL-011103 has any (two, VLT/GIRAFFE, 2005, 5592 to 5840 angstroms, no hydrogen line). SIMBAD (Harvard mirror) has 11 of the 25, all as eclipsing binaries, with one or two papers each. The Gaia-HELIX list of H-alpha emitters (A&A 714, A90) is built on Gaia DR3''s low-resolution spectra; of the 25 only OGLE-GD-ECL-249461 has one, and it is not in the list.'
reported_to: not yet
---

## Plain-language summary
Two round stars that take turns hiding each other cannot lose more than all their light in the two eclipses together. On the periods listed for them, 25 stars would. Probably one eclipse was counted twice and the orbit takes half the time. Most of them also flicker, as white dwarfs do when they pull gas off a companion, but no spectrum shows yet what they are.

## Introduction
OGLE's 2026 list holds 1.28 million eclipsing pairs in the Milky Way. Its authors warn that some periods may be half or twice the true one, and name 25 eclipsing cataclysmic variables, none of ours among them. In 2015 the OGLE team had already picked ten probable nova-like systems from its bulge eclipsing pairs, by their deep eclipses without outbursts (Soszynski et al. 2015, arXiv:1503.02080), again none of ours. Two Skydex entries used the light sum before: `gaia-2018134493102158336-deep-recurrence` (anonymous) and `ogle-five-survey-binary-period-errors-desi-cgm` (Brian Jordan).

## Methods
We measured 4,295 short-period pairs with two deep, near-equal eclipses in OGLE-IV; 4,048 of them were taken because OGLE's listed depths already add up to more than 100%. In 87 the measured eclipses added up to more than 108%, with one narrow dip on half the period. We kept those with two or more of four signs: flicker, V-I below 1.35, changes between seasons, half period under 8 hours. Of the 34 with the most signs, 24 are here; three were known cataclysmic variables and seven were set aside (README). OGLE-GD-ECL-011103 came from Gaia's table. Losses count from the light just beside the eclipse. Nothing is fitted to Gaia.

## Results
Gaia DR4 caught both eclipses in 14 stars; the sum exceeds 100% by more than 3 sigma in 10. In six it caught only one, 69 to 81% deep. On the listed period the other would have to stay under 31%, but OGLE shows the two equally deep to within 12%. OGLE V (131966, 4 + 4 points in the two eclipses) and OGLE-III (140550, 5 + 2 points) confirm two more. OGLE-III also finds 141 ± 1% for 005593 and 115 ± 1% for 011103.

The filter also returned BT Mon and [PK2008] J073418.56-170626.5 with their published periods (to 0.013%), and OGLE-GD-ECL-196026, which VSX lists as a cataclysmic variable without a period; we find 3.43 hours.

| Ruled out | How |
|---|---|
| Wrong OGLE-IV zero level, the usual cause of such sums | Second scale, for 18 stars |
| Stretched ordinary pairs | 37 that Gaia's own table puts above 105% give 56 to 97% measured our way. In OGLE-IV, 2 of 598 exceed 100% at 3 sigma (highest 112%) |
| Chance low points in Gaia | At 1,000 random phases outside eclipse, never half the light lost |
| Two stars mixed up at 011103, which Gaia lists twice, 0.31 arcsec apart | Both entries show our eclipses, on different visits: one star |

## Discussion
Outside eclipse Gaia shows 5 to 23% flicker in the 21 stars it can measure (the 19% of OGLE-GD-ECL-294726, which has two bright neighbours, is doubtful), against at most 4% in ordinary pairs; but the stars were picked partly for flicker. None brightened by a full magnitude in OGLE-IV, which fits steady "nova-like" systems, but 14 have under 250 points. Only four of the 25 have usable H-alpha photometry in VPHAS+ DR2: 005593, 371539 and 059106 are bright in H-alpha for their colour (371539 against only 10 field stars, 059106 against only 7 and beside a brighter star), 011103 is not. The filters were exposed at different moments, typically within 40 to 50 minutes (Drew et al. 2014), so flicker or an eclipse could mimic this.

**Limits.** No spectrum confirms the class. A hot subdwarf or a detached white dwarf with a cool companion can also show one deep eclipse per orbit; the flicker argues against that. The second scale does not decide for OGLE-BLG-ECL-390807, 413066, 547195, 657869 and OGLE-GD-ECL-204008, 294726, 371539. Nine of the 14 Gaia sums have an eclipse resting on one visit, and for OGLE-GD-ECL-373929 the whole second-scale test is one Gaia visit. In OGLE-IV, OGLE-GD-ECL-161416 is above 100% by only 1.7 sigma. Thirteen stars have a brighter neighbour within 4 arcsec, seven of them within 2.4. OGLE-GD-ECL-011103, 088184, 232172, 249461 and 340210 were first noticed partly in Gaia's table, so there Gaia is no independent test.

## Corrections
- 2026-12-27: Title, short description and claim now lead with the probable half periods, which rest on measured eclipse depths. Cataclysmic variables are named only as a class that no spectrum confirms. The measurements are unchanged.
