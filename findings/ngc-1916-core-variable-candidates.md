---
id: ngc-1916-core-variable-candidates
name: "39 candidate variable stars in the core of NGC 1916"
batch_count: 39
short_description: "39 stars that seem to vary in a dense LMC cluster; no earlier report found for 35, 2 of them confirmed"
claim: "Difference imaging of 579 Roman F146 exposures (21.2 hours, 29-30 November 2026) gives 39 candidate variable stars within 14 arcsec of the centre of the LMC globular cluster NGC 1916. Four are RR Lyrae stars known from OGLE. For the other 35 no earlier report was found; two of them, stars 30 and 28, are confirmed one by one in Roman images taken 20 days earlier: each shows its period again and is on time, though for star 28 the timing test is loose. The other 33 were found in one run and are not confirmed; only six of the 35 could be timed in the earlier images. The rules of the main list were set after the search result had been seen."
claim_type: candidate
status: candidate
kind: variable-star candidates in a globular cluster
uat:
- Globular star clusters
- Variable stars
- RR Lyrae variable stars
- Large Magellanic Cloud
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-17'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 79.65669
  dec_deg: -69.40710
  epoch_mjd: null
identifiers:
- NGC 1916
- doi:10.5281/zenodo.25735643
summary_rows:
- label: Main list
  value: 39 candidates
  dim: 4 known RR Lyrae from OGLE, 35 without an earlier report found
- label: Confirmed one by one
  value: stars 30 and 28
  dim: period seen again and on time in independent Roman images of 9-10 November; for star 28 the timing test is loose
- label: Star 30
  value: RRc, 0.3734 d
  dim: 79.662228 -69.408316, F146 19.6, swing 0.19 mag
- label: Star 28
  value: short period, 0.1790 d
  dim: 79.653677 -69.409261, F146 22.9, swing 0.41 mag, both uncertain (bright neighbours); pulsator or contact pair
- label: Planted stars found
  value: 290 of 355
  dim: made-up changing stars put into the images; from my records
viewer_data:
  export_pill: "NGC 1916 core, Roman F146, 29-30 November 2026"
  plot:
    mode: scatter
    title: "Where the 39 lie, seen from the cluster's centre"
    x_label: "East of the centre (arcsec)"
    y_label: "North of the centre (arcsec)"
    series:
    - label: "Found in one run, not confirmed (33)"
      color: '#64748b'
      style: points
      points: [[-0.59, 1.52], [-0.85, -1.91], [-1.63, -2.35], [-3.15, -0.63], [-2.64, 2.04], [-2.88, 1.68], [3.36, 2.63], [0.95, -4.18], [3.03, 3.11], [3.20, 2.93], [-4.19, -1.06], [3.16, -2.90], [-4.24, -1.48], [2.77, -3.72], [4.91, -0.58], [-4.24, -3.28], [2.02, 5.44], [-5.77, -1.66], [6.00, -2.46], [-6.20, 3.34], [-0.57, 7.61], [-0.46, 8.14], [-5.20, -6.95], [7.08, 5.01], [-6.08, 7.02], [0.31, -9.95], [-1.45, 10.58], [-8.44, -6.71], [-2.25, 10.93], [3.06, 11.02], [-4.96, -10.77], [-9.08, -7.69], [-7.03, -10.74]]
    - label: "Confirmed: 30 and 28"
      color: '#e8a33d'
      style: points
      points: [[-3.82, -7.78], [7.01, -4.38]]
    - label: "Known RR Lyrae (OGLE)"
      color: '#2a78d6'
      style: points
      points: [[-5.30, -7.86], [-4.26, 11.53], [-10.09, 6.68], [7.28, 11.28]]
reproduce:
  command: python3 findings/code/ngc-1916-core-variable-candidates/reproduce.py
  files:
  - path: findings/code/ngc-1916-core-variable-candidates/reproduce.py
    label: Recounts the numbers from the table
  - path: findings/code/ngc-1916-core-variable-candidates/stars.csv
    label: 39 main-list candidates (grade firm) and 30 weaker ones, with positions, periods and notes
  repo: https://doi.org/10.5281/zenodo.25735643
  data_inputs: "Roman WFI programs 1018 (F146, detector WFI03) and 1006 (8 filters), MAST. Light curves, scripts and column notes are in the Zenodo record."
credit:
  observed_by: "NASA Roman Space Telescope, commissioning programs 1018 and 1006"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88)"
data:
  survey: "Roman WFI"
  release: "commissioning data, November 2026"
  usage_rules: "Public (MAST); derived table only, CC BY 4.0"
known_check:
  date: '2026-12-28'
  sources:
  - "OGLE, MACHO, EROS-2, VMC, Gaia, VSX and the literature (by 17 December 2026); SIMBAD and VizieR (19 December 2026)"
  - "SkyDex, open and closed requests included; Zenodo, arXiv, GitHub, Hugging Face and the web (28 December 2026)"
  - "Two more public lists of variables from the same Roman program, both of 11 December 2026: scope-ml/roman (https://github.com/scope-ml/roman, commit 4b3e718; Agrawal et al., The Roman Source Classification Project: V. Period Estimation and Recognition of Variable Stars in the Commissioning Data, in preparation; its labels are preliminary) and vishnu597/roman-wfi-lmc-timeseries-variables (Hugging Face, commit 4cb0683); downloaded, and positions matched within 0.3 arcsec, on 28 December 2026"
  result: "Four are OGLE RR Lyrae stars; two of these (43, 44) are also in the SkyDex entry roman-lmc-short-period-variable-candidates by A. Cao, A. Cao and P. Cao (11 December 2026, the same Roman images). None of the other 35 was found as a variable star. One star of a SkyDex table of proper motions lies 0.36 arcsec from star 4 and 0.46 arcsec from star 5. Of the 30 weaker stars, star 69 is in the entry of Cao et al. too and in scope-ml/roman; scope-ml/roman also has the known star 46, and the vishnu597 list has none of the 69. The 53 delta Scuti stars of W. C. W. Fung (SkyDex roman-1018-lmc-dsct, 17 December 2026) come without a table of positions; the paper searched six detectors, not WFI03, which recorded this core in the long run, so a match is unlikely but cannot be ruled out in full. The closed SkyDex request 1037 of Cao et al. (13 December) also has stars 43, 46 and 69. Gaia DR4 flags star 7 as possibly variable and a source 0.1 to 0.3 arcsec from star 31 (it moves) as variable, but within 14 arcsec it flags 311 of the 326 sources it judged, so the flag says little here."
reported_to: "Public note, not peer reviewed: doi:10.5281/zenodo.25735643 (version 3, 29 December 2026)"
---

## Plain-language summary
NGC 1916 is a ball of old stars in the Large Magellanic Cloud, so tightly packed that its middle blurs together from the ground. In 21 hours of sharp Roman images 39 places there seem to change their light; two stars for which no earlier report was found are confirmed by images taken 20 days earlier.

## Introduction
RR Lyrae and other changing stars give a cluster's distance and age. In this core the OGLE lists hold only four of the stars found here.

## Methods
The centre is that of Balakina et al. (arXiv:2611.38157). An average image was subtracted from each of 579 exposures and every position was searched for a regular change, out to 12.7 to 13.4 arcsec from the centre depending on the direction, and only to 12.3 arcsec in the west-north-west, where the cut-out ends. About 2 % of these positions gave no usable light curve. Of 355 made-up changing stars put into the images (F146 17 to 22.5, changes of 3, 10 or 30 %), 290 came back (a count from my own records, not in the table); faint ones are often missed within 1.5 arcsec of the centre. The rules for the main list were set after the search result and the planted trials had been seen. Images of 9-10 November (program 1006, 8 filters) then served as an independent check of the timing.

## Results
The main list has 39 stars with periods of 0.8 to 17.4 hours. Four are known RR Lyrae stars. Of the other 35, star 30 (type RRc, 0.3734 days) and star 28 (0.1790 days) are on time in the November 9-10 images; luck alone would do that in 1.5 % (star 30) and 2.8 % (star 28) of cases. Eight stars of the first list were tried (two of them are now among the weaker ones), so at least one of them agreeing by luck is not rare (about 17 %); two or more is (about 1 %). The rules of this timing test were written after a first look at the same images for the periods. Only six of the 35 could be timed there. Neighbours within about 0.26 arcsec give 10.2 times star 28's own light, so its magnitude and swing are uncertain. Its timing test is also loose: it peaks 0.19 cycles from the prediction, and up to 0.28 either way was allowed (star 30: 0.08, with 0.15 allowed). What carries star 28 is the strength of its signal in that test's own fit: its period explains 0.189 of the scatter, against 0.057 for the 95th percentile of wrong periods (star 30: 0.422 against 0.385). Stars 6 and 40 are on time only by a narrow margin, star 40 on a second try with a period joined from two runs, and are not counted as confirmed; star 7 is off and star 35 is not seen. Two other looks at the 35 judge no single star. A shorter F146 run of 17 November, at the edge of another detector and shallower, covered 8 of them: 3 were seen again (34, 37, 40) and 5 were looked for and not detected (19, 26, 27, 31, 39); 27 were not covered. Of the weaker stars 64, 67 and 69 were covered but not on my list when I checked that run, so the table says "not checked". In the images of 9-10 November the period was seen for 15 of the 35 and not for 20; that test gave back only 15 of 45 planted stars. For the first list it was 17 of the 37 stars with a period to test, against at most 13 in 20 trials with the periods swapped between stars.

The table also holds 30 weaker candidates. One of them, star 69, was in two public lists before (see Discussion).

The table's distances from the centre (column r_arcsec) are worked out from the positions; the same column in versions 1 and 2 of the Zenodo record is 1.5 to 7.4 % too long, because I used a pixel size that is too large here. Version 3 corrects it and has the same table as this page. The positions were right, and no star changes list.

## Discussion
Three public lists of variable stars from the same Roman program came out on 11 December 2026, before this work was public. The SkyDex entry roman-lmc-short-period-variable-candidates (A. Cao, A. Cao and P. Cao; also doi:10.5281/zenodo.25146633) has three stars of the table: the known RR Lyrae stars 43 and 44, and the weaker star 69. The list scope-ml/roman has two, the known star 46 and again star 69; vishnu597/roman-wfi-lmc-timeseries-variables has none within 14 arcsec of the centre. None of the 35 is in any of the three. In the two lists with star 69, the star that changes is one of F146 = 19 about 0.2 arcsec from my place; Cao et al. found its period in the run of 17 November too. My magnitude and amplitude for it belonged to a faint star beside it and are taken out of the table. Its low share there (0.138) comes from the edge of the search: in its light curve one sine wave explains 0.911. A fourth list, Fung's 53 delta Scuti stars, came out on SkyDex on 17 December, 24 minutes before my first version; it gives no table of positions (see the check above). That none of the 35 is in the first three lists is little support for them either way: scope-ml/roman has only one of the four known RR Lyrae stars here and vishnu597 none, so neither covers the core, and the SkyDex entry has two of the four.

The remaining 33 were found in one run and are not confirmed; labels such as "contact pair" rest on period and shape only. Changes slower than about 18 hours are left out, because the same search finds as many in ordinary sky beside the cluster. Of faster ones it finds 11 unlisted stars in two ordinary patches of the same size, against 37 in the core before the last cuts, so some of the 35 may be field stars or false signals; the core is more crowded than those patches, so their share is not known. For short periods the true value may be twice the one listed. Another long Roman visit would confirm or drop most of them.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
