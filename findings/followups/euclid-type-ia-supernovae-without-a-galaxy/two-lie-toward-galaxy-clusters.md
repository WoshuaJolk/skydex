---
parent: euclid-type-ia-supernovae-without-a-galaxy
id: two-lie-toward-galaxy-clusters
title: "Two of the four empty places lie toward clusters of galaxies at about their redshift"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "The null stands. SN 2021aaga and SN 2017iyk lie toward clusters, as do 9 of the 338 others. We chose the limit after the count had begun (chance 0.003 to 0.046). Loose stars in a cluster are a possible home for both. For SN 2017iyk another catalog names a host."
evidence:
  - label: SN 2021aaga
    value: "Toward Abell S0540, redshift 0.0358 (supernova 0.040), 0.37 Mpc from its center on the sky"
  - label: SN 2017iyk
    value: "Toward Abell 3122, redshift 0.0643 (supernova 0.070), 0.99 Mpc from its center on the sky"
  - label: SN 2016itl and SN 2023grm
    value: "No X-ray cluster within 5 R500"
  - label: All supernovae within 2 R500
    value: "2 of the 4 empty places, 9 of the other 338. The limit was chosen after the count had begun. For nine choices of limit and redshift window the chance is 0.003 to 0.046"
  - label: The page's second list
    value: "2 of 6 without a plausible galaxy, 18 of 448 with a host. Chance 0.02 to 0.03. Not independent: the two supernovae are the same"
  - label: Data
    value: "X-ray clusters MCXC-II (Sadibekova and others 2024), 6dF Galaxy Survey release 3 (Jones and others 2009), the page's own tables"
images:
  figure: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/assets/two-lie-toward-galaxy-clusters/distance-from-clusters.webp
  figure_caption: "How far the 342 supernovae lie from the nearest X-ray cluster. R500: a cluster's size, about two thirds of its full radius"
reproduce:
  command: python3 findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/recount.py
  data_inputs: "The attached tables and the page's own supernovae.csv and second_analysis.csv are enough"
  files:
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/README.md
      label: Notes on the files, the choices and the limits
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/neighbors.csv
      label: "All 342 supernovae: nearest cluster and number of galaxies around"
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/clusters.csv
      label: The 911 X-ray clusters below redshift 0.1, from MCXC-II
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/galaxies_6dF.csv
      label: The 723 galaxies of 6dF that the counts need
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/make_tables.py
      label: Makes the three tables from the public files (numpy, scipy)
    - path: findings/followups/euclid-type-ia-supernovae-without-a-galaxy/code/two-lie-toward-galaxy-clusters/draw.py
      label: Draws the picture (matplotlib, pillow)
---

The null result stands, and two of the page's four empty places lie toward clusters of galaxies. They are the two that the page calls the firmest. The page leaves open whether loose stars between galaxies could be the home. For these two that is possible, more so for SN 2021aaga. We add no host galaxy.

## What we compared

The page planned a test for clusters but had only one isolated place, too few for it. We compared all 342 supernovae with the X-ray clusters of the MCXC-II catalog:

| Supernova | Redshift | Cluster | Its redshift | From its center, on the sky |
|---|--:|---|--:|--:|
| SN 2021aaga | 0.040 | Abell S0540 | 0.0358 | 0.37 Mpc = 0.50 R500 |
| SN 2017iyk | 0.070 | Abell 3122 | 0.0643 | 0.99 Mpc = 1.27 R500 |
| SN 2016itl | 0.043 | none within 5 R500 | | |
| SN 2023grm | 0.027 | none within 5 R500 | | |

One Mpc is 3.3 million light-years. R500 is the usual measure of a cluster's size, about two thirds of its full radius. We let the redshifts differ by up to 0.012: those of the supernovae are good to 0.005 to 0.01.

## Is it more than chance?

- **We chose the limit of 2 R500 after the count had begun,** so the chances are only a guide. Within it lie 2 of the 4 empty places and 9 of the other 338. For 1, 2 or 3 R500 and three redshift windows the chance runs from 0.003 to 0.046.
- **Redshift and place in the sky don't explain it.** Of the others at the same redshift (within 0.01) and in the same half of the sky, 3 of 74 lie within the limit for SN 2021aaga and 2 of 77 for SN 2017iyk.
- **A look without X-rays agrees.** The 6dF survey has 17 galaxies around SN 2021aaga and 11 around SN 2017iyk (within 1.5 Mpc and 2,500 km/s). Others at such redshifts have 3 and 1 (middle values).

## Are loose stars in a cluster the home?

- **Do the supernovae belong to the clusters?** Their own redshifts can't show it. But 8 of the 11 galaxies of 6dF within 1 Mpc of SN 2021aaga and 0.012 of its redshift move with the cluster, and 5 of 5 at SN 2017iyk.
- **Would we expect any?** One or two. Sand and others (2011, arXiv:1011.1310) found 4 of 23 cluster supernovae without a host. Here it is 2 of the 8 within 1.5 R500, roughly a cluster's full radius.
- **Are they far enough inside?** Sand's four all lay within about 600 kpc of the center. SN 2021aaga fits that with 370 kpc, SN 2017iyk with 990 doesn't.
- **What else could it be?** A dwarf galaxy or star cluster below the page's limit would look the same. Hubble left two of Sand's four empty. By that paper (Graham and others 2015, cited on the page) about a quarter of such supernovae may have a faint home after all, at most half.
- **SN 2017iyk may have a host.** As the page says, the ASAS-SN catalog names a galaxy 28 kpc away, if it is at the same distance. The page doesn't count it: it lies 47 of its own light radii away. If it is the host, no loose stars are needed there. Near SN 2021aaga a galaxy lies 25 kpc and 9 light radii away.

## What we can't show

- **Four places are few,** and distances on the sky can't tell inside from in front or behind.
- **SN 2016itl and SN 2023grm:** small groups without X-rays are not in MCXC-II, and 6dF covers only the south, so not SN 2023grm. Near SN 2016itl it has a galaxy at redshift 0.0415, about 100 kpc away and outside the page's 60 arcseconds.

Made with AI agents. No journal has reviewed it.
