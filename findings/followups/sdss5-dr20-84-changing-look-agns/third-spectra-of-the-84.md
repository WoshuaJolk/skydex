---
parent: sdss5-dr20-84-changing-look-agns
id: third-spectra-of-the-84
title: "All 84 changes hold up, and three of four galaxies that brightened were fading again within two years"
kind: follow-up
author: "Kristof (@Kr1tya3), AI-assisted"
date: "2027-01-02"
summary: "Different code finds the same direction of change in all 84. Further public spectra of 47 of them show that some changes took under a year, and that three of four galaxies seen again after brightening had faded."
images:
  figure: findings/followups/sdss5-dr20-84-changing-look-agns/assets/third-spectra-of-the-84/four_later_spectra.webp
  figure_caption: "Four of the 84 with spectra the catalog did not use. Each is scaled to the same [O III] light with the base line at zero. Narrow peaks, and the tallest hump at upper left, run off the top."
evidence:
  - label: Same direction
    value: "84 of 84, both with a line fit and without one (each over 3 sigma)"
  - label: Passes our stricter cuts
    value: "71 of 84, against 2 of 60 similar galaxies drawn by lot"
  - label: Seen again after brightening
    value: "3 of 4 had faded (fully or in part)"
  - label: Seen again after fading
    value: "5 of 5 still faint"
  - label: Fastest changes
    value: "J145249.30+072437.0 faded within 306 days; J002126.26+041106.2 brightened within 374"
reproduce:
  command: "python3 findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/recount.py"
  files:
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/recount.py
      label: Recomputes the counts from the tables
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/remeasured_84.csv
      label: Our measurement of all 84
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/extra_spectra.csv
      label: 103 further spectra of 47 of the galaxies
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/quick_changes.csv
      label: Changes between spectra under three years apart
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/control.csv
      label: 60 galaxies drawn by lot, same code
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/figure_spectra.csv
      label: The spectra in the figure
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/rules.md
      label: Rules written before measuring
    - path: findings/followups/sdss5-dr20-84-changing-look-agns/code/third-spectra-of-the-84/programs.txt
      label: The measuring programs
  data_inputs: "Public spectra from SDSS DR17, SDSS-V DR20 and DESI DR1"
---

## What this adds

The catalog by Brian Jordan compares two spectra per galaxy and says that two cannot show whether a change lasted. We measured those spectra again with different code, then added every other public spectrum we could use. Kristof has published a related list, `desi-repeats-51-fast-changing-black-holes`, and the code comes from there.

## The 84 hold up

- All 84 changed in the published direction. A second method, which adds up the light without fitting a line, agrees in all 84.
- 71 pass all cuts of our own list. The other 13 change the right way but miss a cut, for example because the [O III] light is too weak to scale by.
- Of 60 broad-line galaxies drawn by lot from the same surveys, 2 pass.
- All 18 spectra taken within 400 days of an earlier one look more like the earlier state.

## Some changes were quick, and some did not last

- **J145249.30+072437.0** looked alike in 2008 and May 2022. By April 2023, 306 days later, its broad Hβ had dropped by a factor of 2.5.
- **J002126.26+041106.2** was still weak in November 2021. Its broad Hα was 3.4 times stronger 374 days later, and had dropped by a factor of 1.7 by November 2024.
- **J082906.08+270455.2** had brightened by January 2021, and its broad Hα was 2.4 times weaker 329 days later. In the catalog's WISE table its dust light was bright from 2014 to 2020 and dropped by 0.30 mag (3.4 µm) during 2021, so this looks like the end of a bright spell of years, not a brief flare.
- **J022202.77-050944.5**, already known as changing-look, fell back to near its old level within 14 months.
- **J141630.82+013708.1** did not simply fade. Its broad Hα was stronger in 2021 than in 2001, then dropped by a factor of 4.1 by 2024.

Of the four brightened galaxies seen again at least 100 days later, only J231028.24+031151.0 was still bright. All five faded ones were still faint, and J002337.39+022938.0 had faded further.

## Limits

- Nine galaxies are too few for a rate. Picking pairs with a large contrast also favors catching a galaxy at its peak, so some falling back is expected.
- We expected DESI spectra within 1.5 years of the later spectrum to match it. 9 of 13 did. Three of the other four are the quick changes above; J164424.04+255242.4 lies in between.
- We chose to count what happened afterward only after seeing the extra spectra.
- The catalog is not complete. One galaxy drawn by lot, US 1800 (J085127.68+413458.5), is not in it although its broad Hβ fell by a factor of 7 between 2002 and 2024. We found no earlier report of that in SIMBAD, four changing-look tables in VizieR or a web search.
- This uses the same two spectra for the first test, so only the extra spectra are independent data. AI did the analysis and writing, and no astronomer has checked it.
