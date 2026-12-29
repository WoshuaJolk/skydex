---
parent: jwst-dja-v46-six-highz-broadline-agn-lrd
id: all-six-hold-the-brightest-has-an-earlier-paper
title: "All six hold in a second fit; the brightest is in a September preprint"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-29"
summary: "A separate program finds the wide hydrogen line in all six, with the page's widths within 3 percent. GDN-SPURS-9214-2004 is SPURS-GN-2004 in a paper of 10 September 2026 by Tang and others. We found no earlier paper for the other five."
evidence:
  - label: Second fit
    value: "One narrow and one wide bell curve for H-alpha, nitrogen beside it. The wide curve lowers chi-squared by 32 to 1,018; we asked for 25. B335's H-beta comes from its G235M spectrum"
  - label: Test on known answers
    value: "THRILS 40467, 49400 and 44774 from the page's controls come out wide (1,621, 1,924 and 1,442 km/s). Of ten ordinary galaxies from the same programs, drawn by lot, none does. We couldn't test the page's two rejected winds: our spectra don't cover their oxygen line"
  - label: Earlier papers
    value: "Tang and others, arXiv 2609.11094: SPURS-GN-2004 at 189.032464 +62.216423, redshift 6.7110. Kokorev and others, arXiv 2609.09271: gdn_2004"
  - label: Wide H-beta of the brightest one
    value: "3,031 ± 221 km/s (G395M, 18 errors) and 2,710 ± 190 km/s (G235M, 19 errors); Tang and others: 3,125 ± 207. In G235M the line lies beyond the grating's usual range, where light of other orders can disturb its strength"
  - label: Its oxygen line against H-beta
    value: "6.9 times as strong in the narrow part, 0.45 and 0.56 times in the wide part (two gratings); 0.54 in the table of Tang and others"
  - label: Dust and mass
    value: "Our estimate with the page's first mass formula (Greene and Ho 2005), the dust curve of Calzetti and others (2000) and 3.06 for plain gas. With the page's second formula it is a factor of 2.6 to 4.3"
  - label: Data
    value: 'DAWN JWST Archive, "released for use by anyone" (msaexp, version 4: de Graaff and others 2025, Heintz and others 2025, Valentino and others 2025). JWST programs 4106, 4527, 5507, 5552, 8047 and 9214'
reproduce:
  command: python3 findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/recount.py
  data_inputs: "The attached tables are enough. The spectra come from public files of the DAWN JWST Archive"
  files:
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/chart.csv
      label: The numbers in the chart
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/results.csv
      label: All fitted numbers
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/fit.py
      label: Fits the lines and makes that table (numpy, scipy)
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/spectra.csv
      label: The pieces of the 22 spectra that the fits use
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/make_spectra.py
      label: Makes that table from the archive's public files
    - path: findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/objects.csv
      label: "The 22 spectra: object, redshift, file"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/jwst-dja-v46-six-highz-broadline-agn-lrd/code/all-six-hold-the-brightest-has-an-earlier-paper/chart.csv", "x": "speed_kms", "y": ["light"], "err": "error", "by": "line"}
    mode: "scatter"
    x_label: "Speed against the line's center (km/s)"
    y_label: "Light per angstrom at rest (1e-18 erg/s/cm²)"
    series:
      - label: "H-beta, G395M"
        style: points
        points:
          [[-4500, -0.0113, 0.0115], [-4200, 0.0044, 0.0096], [-3900, 0.0035, 0.0108], [-3600, 0.0011, 0.0118], [-3300, 0.0123, 0.0108], [-3000, 0.0188, 0.0124], [-2700, 0.0145, 0.0101], [-2400, 0.0095, 0.012],
           [-2100, 0.0287, 0.0117], [-1800, 0.0425, 0.0124], [-1500, 0.0748, 0.0115], [-1200, 0.0856, 0.0105], [-900, 0.118, 0.0126], [-600, 0.1195, 0.0161], [-300, 0.1783, 0.0133], [0, 0.7461, 0.0212],
           [300, 0.239, 0.0117], [600, 0.1178, 0.0145], [900, 0.096, 0.0132], [1200, 0.0558, 0.0128], [1500, 0.0565, 0.013], [1800, 0.045, 0.0097], [2100, 0.0297, 0.0122], [2400, 0.0276, 0.0143],
           [2700, 0.0136, 0.012], [3000, 0.0012, 0.0119], [3300, 0.0037, 0.01], [3600, 0.015, 0.013], [3900, 0.0036, 0.0121], [4200, -0.0026, 0.0108], [4500, -0.0068, 0.0156]]
      - label: "H-beta, G235M"
        style: points
        points:
          [[-4500, 0.0043, 0.0173], [-4200, 0.004, 0.0147], [-3900, -0.0032, 0.0138], [-3600, 0.0057, 0.0139], [-3300, 0.0082, 0.0161], [-3000, 0.0231, 0.0142], [-2700, 0.0219, 0.0148], [-2400, 0.0384, 0.016],
           [-2100, 0.0325, 0.0141], [-1800, 0.0455, 0.0141], [-1500, 0.0603, 0.0141], [-1200, 0.0861, 0.0155], [-900, 0.1207, 0.0145], [-600, 0.1504, 0.0149], [-300, 0.1165, 0.0163], [0, 0.786, 0.0167],
           [300, 0.2199, 0.0146], [600, 0.1373, 0.0135], [900, 0.1388, 0.0183], [1200, 0.0709, 0.013], [1500, 0.0737, 0.0144], [1800, 0.0577, 0.0148], [2100, 0.0182, 0.0131], [2400, 0.02, 0.0132],
           [2700, 0.0321, 0.0128], [3000, -0.0057, 0.0152], [3300, 0.0011, 0.0134], [3600, 0.0282, 0.0134], [3900, -0.0071, 0.0153], [4200, -0.0005, 0.013], [4500, -0.015, 0.0242]]
      - label: "Oxygen, G395M, scaled"
        style: points
        points:
          [[-1500, -0.0012, 0.0034], [-1200, 0.003, 0.0037], [-900, 0.0049, 0.0036], [-600, 0.0157, 0.0034], [-300, 0.1729, 0.007], [0, 0.5956, 0.0113], [300, 0.0739, 0.0044], [600, 0.008, 0.0036],
           [900, 0.0028, 0.0035], [1200, 0.0045, 0.0036], [1500, 0.0006, 0.0028], [1800, 0.0016, 0.0034], [2100, 0.0011, 0.004], [2400, 0.0001, 0.0036], [2700, 0.0002, 0.0042], [3000, 0.0018, 0.0035],
           [3300, -0.0003, 0.004], [3600, 0.0027, 0.0032], [3900, 0.0014, 0.0027], [4200, -0.0004, 0.0035]]
---

## What holds

**All six have the wide hydrogen line in our fit, too.** A wide line means gas at thousands of kilometers per second, as near a black hole. We fitted the same public spectra with a separate program:

| Object | Redshift | Width here (km/s) | On the page | Wide H-beta over wide H-alpha |
|---|--:|--:|--:|--:|
| GDN-SPURS-9214-2004 | 6.71 | 2,924 ± 92 | 2,922 ± 85 | 0.127 ± 0.007 |
| CANUCS-M1149-5205784 | 6.00 | 2,784 ± 185 | 2,797 ± 184 | 0.02 ± 0.03 |
| EGS-8047-14115 | 5.94 | 1,508 ± 228 | 1,507 ± 222 | 0.10 ± 0.06 |
| CANUCS-M1149-5226816 | 4.65 | 1,815 ± 130 | 1,763 ± 144 | edge of spectrum |
| EGS-4106-69562 | 4.59 | 2,637 ± 53 | 2,630 ± 53 | edge of spectrum |
| B335-5552-5119 | 3.73 | 1,849 ± 110 | 1,831 ± 116 | 0.06 ± 0.09 |

Redshift says how much the light was stretched; higher means earlier.

## An earlier paper on the brightest one

**GDN-SPURS-9214-2004 is SPURS-GN-2004** in [Mengtao Tang and others](https://arxiv.org/abs/2609.11094) (10 September 2026, submitted to a journal), from the team that took the spectra. Place and redshift agree. The paper gives its wide H-alpha and H-beta and the blueshifted absorption. [Vasily Kokorev and others](https://arxiv.org/abs/2609.09271) list it, too.

**We found no earlier paper for the other five.** We searched the texts of 18 papers on such objects and one data release for their places and numbers. Some of these papers don't print their full lists, so one may still exist.

## Seen in other exposures

- **GDN-SPURS-9214-2004:** H-beta is wide in two separate exposures (chart, oxygen scaled down). Oxygen's narrow part is seven times as strong as H-beta's, its wide part only about half as strong. In a wind, oxygen's should be the stronger one. The page sees that weak part, too; Tang and others suggest an outflow for it.
- **EGS-4106-69562:** a coarse spectrum shows H-alpha 2,000 to 2,400 km/s wide, depending on how sharp one takes the instrument to be, with the same light within 5 percent.

## The mass of the brightest one

Its wide H-alpha is 7 to 8 times as strong as its wide H-beta (Tang and others: 10 ± 1). Plain gas gives about 3. If dust is the reason, the page's mass is too low, by a factor of about 3 to 6 (0.5 to 0.7 dex) with a common dust curve and by less with a steeper one. If very dense gas is, that correction doesn't apply. The page's own 0.5 to 1.0 dex for the line's shape would go the other way: if electrons scatter the light, the gas is slower and the mass lower.

## What we can't show

- For the other four we used the page's exposures. That tests the analysis, not the object.
- The two brightest fit our shape badly. Tang and others use two wide curves for the first (1,505 and 4,336 km/s).
- Wide nitrogen could imitate wide H-alpha in the brightest one; its wide H-beta speaks against that. In the other five hydrogen stays stronger.
- In CANUCS-M1149-5226816 oxygen has a weak wide part (3 errors). By the page's table a wind alone would need four times as much, but one may add a little.

Made with AI agents. No journal has reviewed it.
