---
id: titan-nitrogen-raman-lines
name: "Titan's nitrogen, line by line, in reflected visible sunlight"
short_description: Titan's reflected sunlight holds faint copies of the solar spectrum, spaced like the lines of nitrogen
claim: 'McGrath et al. (1998) reported Raman scattering of sunlight by N2 on Titan, at low resolution in the ultraviolet. What we add: public high-resolution spectra (ESPRESSO 2021 and 2024, UVES January 2005) resolve the rotational Raman lines of N2 in visible light, 400-570 nm, as displaced copies of the solar spectrum. Their spacing matches laboratory N2 to about 0.2% (95%). The copies hold about 0.5% of the light on average, good to about 30%, and their strengths give a temperature of roughly 70-95 K. Airless bodies seen with ESPRESSO show no such copies (all within 0.1% of zero). A 1981 abstract by L. Trafton on a possible detection is unread, so we claim no priority.'
claim_type: line-resolved measurement of a known gas
kind: planetary spectroscopy (Raman scattering)
uat:
- Titan
- Natural satellite atmospheres
- High resolution spectroscopy
- Molecular spectroscopy
moving: true
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/titan-nitrogen-raman-lines/figure.webp
  figure_caption: 'Top: strength of the solar copy at each line of nitrogen (blue) and midway between the lines (grey), all 44 free in one fit, ESPRESSO 2021 and 2024 together. Bottom left: improvement of the fit against the assumed line spacing; the asteroid Juno is fitted against the other eight airless spectra, not against itself. Bottom right: light in all copies by wavelength; the blind check is a separate code by an agent that was not given our numbers (both nights averaged). The high point below 416 nm is not explained. Error bars are formal errors.'
identifiers:
- Titan
- ESO 106.218L.001
- ESO 114.277N.001
- ESO 074.C-0569(A)
summary_rows:
- label: Line spacing / laboratory N2
  value: 1.0005 (95% 0.999-1.002)
  dim: ESPRESSO; UVES 2005 agrees
- label: Light in the copies
  value: about 0.5%, average over 400-570 nm
  dim: 0.44-0.59% in ESPRESSO 2021, 2024 and UVES 2005; 0.3-0.4% in UVES 2002-03
- label: Temperature
  value: roughly 70-95 K
  dim: ESPRESSO and the 29 UVES frames of 2005, best values 68-96 K; single 95% limits 55-147 K
reproduce:
  command: 'cd findings/code/titan-nitrogen-raman-lines/ && uv run --with numpy,scipy,astropy python fit_comb.py FOLDER_WITH_ESO_FILES'
  files:
  - path: findings/code/titan-nitrogen-raman-lines/README.md
    label: What each file is, the model, and where the fits differ
  - path: findings/code/titan-nitrogen-raman-lines/fits.csv
    label: Results of all four fits, with 68% and 95% limits
  - path: findings/code/titan-nitrogen-raman-lines/controls.csv
    label: Airless bodies, Saturn, twilight sky, other gases, planted copies
  - path: findings/code/titan-nitrogen-raman-lines/single_lines.csv
    label: Strength at each line and midway between them
  - path: findings/code/titan-nitrogen-raman-lines/spacing_scan.csv
    label: Improvement of the fit against the spacing
  - path: findings/code/titan-nitrogen-raman-lines/by_wavelength.csv
    label: Strength by wavelength
  - path: findings/code/titan-nitrogen-raman-lines/by_wavelength_fit_c.csv
    label: Strength by wavelength, blind check
  - path: findings/code/titan-nitrogen-raman-lines/spectra.csv
    label: ESO files used, with programmes and the fits that used them
  - path: findings/code/titan-nitrogen-raman-lines/fit_comb.py
    label: The first fit
  - path: findings/code/titan-nitrogen-raman-lines/check_fit.py
    label: The fourth fit, a separate code
  - path: findings/code/titan-nitrogen-raman-lines/extract_uves.py
    label: Spectra from the raw UVES frames
  - path: findings/code/titan-nitrogen-raman-lines/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public ESO archive files, listed in spectra.csv. Not attached.
credit:
  observed_by: ESO Very Large Telescope (ESPRESSO, UVES) and ESO La Silla (FEROS, twilight sky)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The method follows David Jiménez Alba's Skydex entry on carbon dioxide on Venus; his package (Zenodo 25566052) had already noted extra light in the solar lines of the same ESPRESSO spectra of Titan, and had written down a test of them against the rotational Raman lines of N2 at 90 K, with no result recorded.
data:
  survey: ESO Science Archive
  release: ESPRESSO, UVES and FEROS spectra reduced by ESO; raw UVES frames of January 2005 and December 2002
  usage_rules: 'Public data, CC BY 4.0. Based on observations collected at the European Southern Observatory under ESO programmes 074.C-0569, 081.D-2002, 089.D-0202, 093.D-0221, 095.A-9029, 0102.D-0185, 106.218L, 106.218R, 108.22GM, 1102.A-0852, 114.277N, 116.28NN, 185.A-0745, 267.C-5701 and 268.C-5770.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (2,711 entries, follow-ups, pull requests and hunts), searched for Titan and Raman
  - ADS abstracts and full text; Zenodo 25566052
  - arXiv, GitHub and the web; NASA NTRS (2026-12-23)
  result: 'N2 Raman scattering on Titan: McGrath et al. 1998 (Icarus 131, 382), low resolution, ultraviolet. No line-resolved report found. Not read: L. Trafton 1981, BAAS 13, 701, "The Possible Detection of Raman Scattering in Titan''s Atmosphere: Implications for Atmosphere Bulk" (title only), and the full text of Karkoschka 1994 and 1998: albedo spectra of the giant planets and Titan at 0.4-1 nm resolution, with Raman features measured; the abstracts give no Raman result for Titan. ADS results from publishers that forbid use with AI tools were hidden from us.'
reported_to: not yet
---

## Plain-language summary
When sunlight hits a nitrogen molecule, the molecule sometimes starts to turn faster or slower, and the light changes colour by one of a set of small, evenly spaced steps. So Titan's light should carry faint copies of the Sun's spectrum, spaced like the teeth of a comb. We found that comb in public spectra, at nitrogen's spacing. That Titan's air is mostly nitrogen is long known, and this process, called Raman scattering, was reported there in 1998; what we add are the separate lines, in visible light. We may not be the first to see them: an abstract of 1981 on a possible detection could not be read.

## Earlier work
- McGrath et al. (1998) matched weak features in Hubble ultraviolet spectra of Titan with Raman scattering by nitrogen (its vibrational line), citing Caldwell et al. (1994), which we have not read; a visible spectrum at 1 nm resolution matched less well.
- L. Trafton's 1981 abstract on a possible detection: we know only its title.
- Cochran, Trafton, Macy and Woodman (1981, ApJ 247, 734) detected single rotational Raman lines of hydrogen on Jupiter by a correlation analysis.
- David Jiménez Alba resolved such lines for carbon dioxide on Venus; we started from his work. His package also found extra light in the solar lines of the same ESPRESSO spectra of Titan and wrote down a test against nitrogen's rotational Raman lines; no result is recorded.
- Oklopčić et al. (2016) proposed identifying exoplanet gases by such copies.

## Methods
The mean of 12 or more spectra of airless bodies (the asteroids Vesta and Juno, the dwarf planet Ceres and Jupiter's moon Ganymede) stands for the Sun. Copies of it, moved by a gas's lines, are fitted to Titan with free smooth terms. Four codes did this for ESPRESSO; the author of the third, an AI agent, was not given our numbers. The UVES result rests on three codes sharing one extraction.

Others took the Titan spectra for other purposes: the teams of P. Machado (ESPRESSO 2024; Rianço-Silva et al. 2026, arXiv 2603.05365), M. Turbet (ESPRESSO 2021, methane lines), R. Courtin (UVES 2002-03, winds) and D. Luz (UVES January 2005, winds around the landing of Huygens; Luz et al. 2006, doi 10.1029/2005JE002617).

## Results
Best values between fits and nights (widest 95% limits):

| | ESPRESSO 2021, 2024 | UVES, January 2005 |
|---|---|---|
| Spacing / laboratory N2 | 1.0003-1.0012 (0.999-1.003) | 0.9999-1.0009 (0.999-1.002) |
| Light in the copies | 0.47-0.59% (0.35-0.83) | 0.44-0.47% (0.31-0.59) |
| Even / odd lines (N2: 2) | 1.5-2.0 (0.9-2.8) | 2.1-2.4 (1.5-5.6) |
| Temperature | 80-96 K (68-147) | 68-80 K (55-110) |

In ESPRESSO, 10 of the 22 nearest lines each exceed three formal errors; none of the 22 places midway between them does. In ESPRESSO the strength rises from 0.1-0.3% near 420-455 nm to 0.8-1.1% near 550 nm; UVES 2005 gives 0.7 ± 0.1% near 500 nm and 0.6 ± 0.2% near 550 nm. In nitrogen every second line ("even") should count twice as much as its neighbours, because of the spins of the two nuclei. The fits in the table agree with 2, but not every ESPRESSO fit excludes equal strengths.

Five more UVES frames of January 2005, fitted later, show the copies on their own: 0.49% (95%: 0.32-0.67%), spacing 0.999 (95%: 0.996-1.001).

## Ruled out

| Explanation | Test |
|---|---|
| Fault of the method or instrument | 12 airless ESPRESSO spectra: all within 0.1% of zero. Saturn, same night: -0.01 ± 0.09% |
| Earth's air | It would add oxygen lines, as in the twilight sky. Titan shows none (below 0.1%) |
| Carbon monoxide (spacing 3.4% smaller) | -0.05 ± 0.03% |
| Chance | Wrong spacings reach 4-10% of nitrogen's gain in chi-square, depending on the fit (13-14% in the UVES spectra of 2002-03 as reduced by ESO); random line lists, some overlapping the real lines, at most 38% |

## Limits
- The same eight UVES exposures of 2002 give 0.27% as reduced by ESO and 0.39% as reduced by us, so we claim no change with time.
- UVES spectra of 2002-03 give an even/odd ratio of 3.9 and 5.1 in two fits (95% limits 2.1-34), higher than expected.
- UVES has only six usable airless spectra, each good to 0.04-0.11%, all as reduced by ESO. Five show nothing; Vesta on 1 November 2011 gives 0.11 ± 0.07% and 0.14 ± 0.04% in two fits. No airless body went through our own extraction, on which the January 2005 result rests.
- Below 416 nm two codes find 0.5-0.7%, more than at 416-450 nm; one of them tested the spacing there and found nitrogen's. Unexplained.
