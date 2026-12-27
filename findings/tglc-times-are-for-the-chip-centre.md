---
id: tglc-times-are-for-the-chip-centre
name: 'TGLC light curves from TESS carry the time of the chip centre, up to a minute off for the star'
short_description: Most TGLC light curves from TESS have times wrong by 5 to 60 seconds; a short script repairs them
claim: 'The times in TGLC light curves on MAST (TESS sectors 1 to 55) carry the light-travel correction for the centre of the camera chip, not for the star. In 968 light curves compared with TESS-SPOC, single exposures are off by -60 to +59 s, and half of the curves by more than 20 s on average. The geometry alone predicts the error; removing it leaves at most 0.17 s in 2.76 million exposures. The cause was known: the times of the TESS images hold for the middle of the chip (Bouma et al. 2019, Kostov et al. 2020), and the TGLC authors warn of it for their code. New are the size for TGLC and the repair.'
claim_type: archival audit
kind: light curve timing audit
uat:
- Light curves
- Time series analysis
- Astronomy databases
- Transit photometry
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/tglc-times-are-for-the-chip-centre/figure.webp
  figure_caption: 'Top: error of the TGLC times over the 16 chips of TESS in sector 30, predicted (background) and measured (circles). Bottom: one star in 18 sectors, as published (blue) and after the repair (orange).'
coords: null
identifiers:
- TGLC
- TESS-Gaia Light Curve
summary_rows:
- label: Single exposures
  value: -60 to +59 s
  dim: 2.76 million exposures, 492 stars
- label: Average of a light curve
  value: half are off by more than 20 s
  dim: a tenth by more than 42 s
- label: Between sectors, same star
  value: lowest and highest error differ by 45 s (median), at most 99 s
  dim: from the geometry, 268 stars with three or more sectors
- label: After the repair
  value: 0.17 s at most
  dim: every shared exposure
reproduce:
  command: 'cd findings/code/tglc-times-are-for-the-chip-centre/ && uv run --with numpy,astropy python check.py'
  files:
  - path: findings/code/tglc-times-are-for-the-chip-centre/README.md
    label: What each file is, and what is weak
  - path: findings/code/tglc-times-are-for-the-chip-centre/tglc_clock.py
    label: Repairs the times of a TGLC file
  - path: findings/code/tglc-times-are-for-the-chip-centre/chips.csv
    label: Centre of each chip in sectors 1 to 55 (needed for the repair)
  - path: findings/code/tglc-times-are-for-the-chip-centre/check.py
    label: The numbers on this page, from the tables (the 1.4 s needs the FITS files)
  - path: findings/code/tglc-times-are-for-the-chip-centre/pairs.csv
    label: 968 light curves against TESS-SPOC
  - path: findings/code/tglc-times-are-for-the-chip-centre/stars.csv
    label: All 2,798 TGLC light curves read
  - path: findings/code/tglc-times-are-for-the-chip-centre/early.csv
    label: TGLC times in sectors 1 to 13
  - path: findings/code/tglc-times-are-for-the-chip-centre/spoc_frames.csv
    label: SPOC times and light-travel corrections
  - path: findings/code/tglc-times-are-for-the-chip-centre/flux_lags.csv
    label: The brightness test
  - path: findings/code/tglc-times-are-for-the-chip-centre/collect.py
    label: 'FITS files to tables, part 1'
  - path: findings/code/tglc-times-are-for-the-chip-centre/collect_spoc.py
    label: 'FITS files to tables, part 2'
  - path: findings/code/tglc-times-are-for-the-chip-centre/match_flux.py
    label: How the brightness test was made
  - path: findings/code/tglc-times-are-for-the-chip-centre/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public TESS light curves from MAST and image headers from the public TESS bucket on Amazon. The FITS files are not attached.
credit:
  observed_by: NASA TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents, for TGLC. The cause was already published for the TESS full-frame images: their times are corrected for one pixel in the middle of the image (Bouma et al. 2019), so light curves made from them can be off by up to a minute (Kostov et al. 2020) or several tens of seconds (Handberg et al. 2021). The TGLC authors have warned of it in the documentation of their code since version 0.8.0 (September 2026), without a size.'
data:
  survey: TESS
  release: TGLC version 1, sectors 1 to 55; TESS-SPOC full-frame light curves, sectors 14 to 55; SPOC 2-minute light curves, sectors 1 to 13; headers of the TESS image cubes
  usage_rules: 'Public data. TESS is funded by NASA''s Science Mission Directorate; data via MAST at STScI. TGLC: Han & Brandt 2023, doi:10.17909/610m-9474. TESS-SPOC: Caldwell et al. 2020. SPOC: Jenkins et al. 2016. Astropy for the position of the Earth.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries, follow-ups, code files and pull requests
  - The TGLC paper, its MAST page and readme file, and the code, documentation, issues, pull requests and release notes on GitHub (to v0.8.1)
  - ADS full text, arXiv, GitHub issues, our index of December 2026 Zenodo records that mention Gaia DR4, VizieR
  result: 'The cause was known for the images themselves: Bouma et al. 2019 (arXiv:1910.01133), Kostov et al. 2020 (arXiv:2004.07783, which gives up to a minute), Handberg et al. 2021 (arXiv:2106.08341), Serna et al. 2026 (arXiv:2608.25113, for TESScut), and several Skydex items that correct TESScut times by up to 50 or 70 s. For light curves made with the TGLC code, its authors warn of it in the README, the usage page and the notes to version 0.8.0 (18 September 2026). We found no such statement for the TGLC files on MAST, and no measurement of the size for TGLC.'
reported_to: not yet
---

## Plain-language summary
As the Earth circles the Sun, starlight reaches us up to eight minutes early or late. Times in TESS light curves are corrected for this, and the correction depends on where the star is. TGLC, one public set of light curves, gives every star the correction for the middle of its camera chip. Most of its times are therefore wrong by 5 to 60 seconds. We give a script that repairs them.

## Introduction
TGLC (Han & Brandt 2023) is made from the TESS full-frame images, whose times are calculated for the chip centre. This is long known: Bouma et al. (2019) and Handberg et al. (2021) pointed it out, and Kostov et al. (2020) warned that times taken from the images can be off by up to a minute. The TGLC authors have warned of it for their code since version 0.8.0 (September 2026): precise timing work should check the remaining correction for each star. The TGLC paper, archive page and readme file do not mention it, and we found no measurement of it for TGLC, so we made one on the archive files. Only the measurement and the repair are ours, not the cause.

## Methods
TESS-SPOC light curves are corrected star by star. We compared 968 TGLC light curves with those of the same stars, exposure by exposure. We also calculated the error from geometry, with nothing fitted: (direction of chip centre − direction of star) · position of the Earth / speed of light, with the Earth's position taken from the Solar System's centre of mass.

## Results
- **One clock per chip:** 2,670 of our 2,798 TGLC files share a chip and sector with another. Their times are identical.
- **Size:** half of the 968 light curves are off by more than 20 s on average, a tenth by more than 42 s. For stars spread evenly over the chips, geometry gives 18 s and 41 s, and 84% off by more than 5 s.
- **It changes:** by up to 24 s within a sector. For the same star, the sectors with the lowest and highest error differ by 45 s (calculated from the geometry, median of 268 stars).
- **Repair:** subtract the calculated error from the TGLC time. Then all 2.76 million shared exposures agree to 0.17 s.

| Ruled out | Test |
| :--- | :--- |
| TESS-SPOC is wrong instead | Its correction agrees with the Earth's position to 1.4 s |
| Frames are mislabelled | In the 10 clearest cases (6 variable stars), the brightness lines up by frame number to 2.5 s. By time it is shifted as the time error predicts, to 4 s in nine and 8 s in one |
| Chance agreement | With the centre of a wrong chip, half stay off by more than 83 s |
| Only later sectors | In sectors 1 to 13, 777 light curves go from ±59 s to within 2 s of 2-minute SPOC times |

## Discussion
For finding planets this hardly matters: the exposures last 10 to 30 minutes. It matters when eclipses or transits are timed to better than a minute over many sectors, because the error jumps between sectors and can look like a real shift. We did not check which published results used TGLC times.

By default the current TGLC code (v0.8.1) reads the same image times, so light curves made with it should have the same error. For the alternative TICA images it already corrects the time for each star. We read both in the code and tested neither. The authors have not been contacted.

## Corrections
- 2026-12-27: The claim now says that the cause was known before and what this page adds. The measurements are unchanged.
