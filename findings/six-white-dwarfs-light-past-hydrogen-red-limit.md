---
id: six-white-dwarfs-light-past-hydrogen-red-limit
name: 'Six white dwarfs glow just past the reddest point their main red-shifted hydrogen line can reach'
batch_count: 6
short_description: Six magnetic white dwarfs glow just past the reddest place their main red-shifted hydrogen line can reach
claim: 'The strongest of the H-alpha components that a magnetic field moves to the red (2p-1 to 3d-2) never gets redder than 7,449.5 Å (vacuum). Past that limit, at 7,456 to 7,500 Å, DESI DR1 spectra of six white dwarfs show light 4 to 9 per cent above the continuum (3.7 to 5.5 sigma each; one of 4,195 ordinary white dwarfs exceeds 3.7 sigma). They are six of nine stars tested, all listed before as DAHe or as candidates (Manser et al. 2023, Swan et al. 2026, Kilic et al. 2026), whose spectra match fields above 85 million gauss. SDSS spectra show the light too in two of them. A range of field strengths across the star, so far the explanation for wide lines in this class, cannot do this. The cause is open.'
claim_type: measurement in public spectra of known stars
kind: magnetic white dwarfs with hydrogen emission (DAHe)
uat:
- White dwarf stars
- Stellar magnetic fields
- Stellar spectral lines
- Emission line stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/six-white-dwarfs-light-past-hydrogen-red-limit/figure.webp
  figure_caption: 'Top left: where our calculation puts the strongest red-shifted H-alpha component at each field; it turns back at 7,449.5 Å (dashed line in all panels). Top right: mean of 4,196 ordinary white dwarfs. Below: the six stars, light above our first level (see Methods), in steps of 4 Å (DESI, blue) and 8 Å (SDSS, orange, for the two stars where it is clear). Grey: the part we measured, 7,456 to 7,500 Å.'
coords:
  ra_deg: 98.491125
  dec_deg: 56.236978
  epoch_mjd: null
identifiers:
- WDJ063357.87+561413.12
- Gaia DR3 995133992519893248
- WDJ073153.39+413648.74
- Gaia DR3 924718725255957504
- WDJ073227.97+662310.18
- Gaia DR3 1095872381727479936
- WDJ041321.81-061330.41
- Gaia DR3 3196421623549292544
- WDJ165132.13+374410.33
- Gaia DR3 1351575600453647744
- WDJ132035.85+324925.05
- Gaia DR3 1469666207293354880
summary_rows:
- label: Red limit of the line
  value: 7,449.5 Å (vacuum), at 117 million gauss
  dim: calculated by us for an atom at rest; two separate programs agree
- label: Light at 7,456 to 7,500 Å
  value: 4 to 9 per cent above the level, 3.7 to 5.5 sigma per star
  dim: six of nine stars, DESI; 263 to 2,034 km/s past the limit. Level taken clear of the join of two DESI cameras; with our first level, which touches it, 4.4 to 7.6 sigma
- label: Same measurement, 4,195 ordinary white dwarfs
  value: one above 3.7 sigma
  dim: 'DESI, types DA and DC. The one: 4.6 sigma, but only 1.1 per cent, in a very well measured star. With the first level none of 4,196'
- label: Other telescope (SDSS)
  value: WDJ1320+3249 5.8 sigma, WDJ0731+4136 3.9 sigma
  dim: spectra of 2004 to 2013; largest of 475 other SDSS spectra 3.01 sigma. The quoted errors of the older SDSS spectra are about 1.3 times too small; allowing for that, 5.8 becomes 4.9 and 3.9 becomes 3.0
reproduce:
  command: cd findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/ && uv run --with numpy,scipy python hydrogen.py && uv run --with numpy,scipy python analyze.py && uv run --with numpy,scipy python motional.py
  files:
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/README.md
    label: What each file is, how the limit was computed, the other measurements, acknowledgements
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/hydrogen.py
    label: Hydrogen lines in a magnetic field and their red limits (seconds)
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/analyze.py
    label: Measured numbers of the entry, except the count of 4,195 stars with the second level and the 7 per cent fall at the camera join (half a minute)
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/motional.py
    label: Shift expected for atoms moving across the field (seconds)
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/results.txt
    label: What these three print
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/spectra.csv
    label: DESI and SDSS spectra of the nine stars, 7,000 to 7,600 Å
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/spectra_two_more.csv
    label: DESI spectra of WDJ1022+3305 and WDJ0203-0701
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/controls.csv
    label: The same measurement in 4,196 DESI stars and 475 SDSS spectra
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/control_mean.csv
    label: Mean spectrum of the DESI controls
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/hydrogen_lines.csv
    label: Computed hydrogen lines, 20 to 400 million gauss
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/make_figure.py
    label: Draws the figure
  - path: findings/code/six-white-dwarfs-light-past-hydrogen-red-limit/prepare.py
    label: How the tables were made (needs the public files)
  repo: null
  data_inputs: Public spectra from DESI DR1, SDSS DR17 and SDSS DR20, listed under data.
credit:
  observed_by: DESI Collaboration (Mayall 4 m telescope, Kitt Peak); Sloan Digital Sky Survey
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Light past the limit: Haden Wasserbaech, working with Claude AI agents. The stars and their emission: Manser et al. 2023 (WDJ0732+6623, WDJ0633+5614 and WDJ1320+3249 with fields, WDJ0413-0613 and WDJ1651+3744 as candidates, typed DAHe by Kilic et al. 2026, arXiv:2606.25377) and Swan et al. 2026 (WDJ0731+4136, with low confidence).'
data:
  survey: DESI; SDSS
  release: DESI DR1 co-added spectra and SDSS DR17 spectra (both through SPARCL at NOIRLab's Astro Data Lab); SDSS DR17 and DR20 files
  usage_rules: 'Public data. DESI DR1 (DESI Collaboration et al. 2026, AJ 171, 285), CC BY 4.0; spectra cut, normalised and co-added by us. SDSS and SDSS-V (www.sdss.org). SPARCL and Astro Data Lab, NSF NOIRLab. Control stars from the tables of Kilic et al. 2026 (arXiv:2606.25377, arXiv:2602.07246). This research has made use of NASA''s Astrophysics Data System and of the VizieR catalogue access tool, CDS. Full acknowledgements in the README.'
known_check:
  date: '2026-12-27'
  sources:
  - ADS full text (2026-12-27), by the short and long names of the stars and by subject (DAHe with red wing, redward or turnover; motional Stark effect or motional electric field with white dwarfs); arXiv
  - 'Texts of Manser et al. 2023 (arXiv:2302.01335), Swan et al. 2026 (arXiv:2609.04314), Moss et al. 2026 (arXiv:2609.31565), Iskandarli et al. 2026 (arXiv:2611.08766), Elms et al. 2026 (arXiv:2603.12048) and El-Badry 2026 (OpenWD, arXiv:2612.00134)'
  - Skydex entries and pull requests; GitHub code search; a local index of Zenodo records of December 2026, by subject and by Gaia number
  - VizieR by position (Harvard mirror)
  result: 'The stars, their emission and three of the fields are known. We found no report of light past the red limit in emission. A similar effect in absorption is known: in Grw+70 8247 the lines begin 5 to 6 Å past such turning points and are about 20 Å wide, which electric fields of neighbouring charges did not explain (Friedrich et al. 1994, A&A 282, 179). Not checked: SIMBAD (offline).'
reported_to: not yet
---

## Plain-language summary
A strong magnetic field splits a hydrogen line into parts and moves each to another colour. Of the parts of H-alpha that move to the red, the strongest stops at 7,449.5 Å and turns back, so no field can push it further. Six white dwarfs shine just past that point, and we do not know why.

## Introduction
In a few dozen white dwarfs, called DAHe, hydrogen glows and its lines are split by a magnetic field. The lines are wider than expected, which has been put down to a field that varies across the star (Iskandarli et al. 2026). At the red limit this can be tested: there a varying field moves the line only to the blue.

## Methods
We computed the limit and compared the light at 7,456 to 7,500 Å with the level on both sides, in nine listed DAHe stars or candidates that matched a field above 85 million gauss in our search. The window was chosen after seeing DESI spectra. Our first level lies at 7,340 to 7,385 and 7,510 to 7,585 Å; the second, used for the claim, takes its red side at 7,502 to 7,520 Å only, clear of the join of two DESI cameras (see Results). SDSS spectra were opened last, with the method already fixed.

## Results

Light above the level, in per cent:

| Star | Published field (million gauss) | DESI, level clear of the camera join | DESI, first level | SDSS |
|---|---|---|---|---|
| WDJ0732+6623 | 99 | 4.1 ± 0.9 (4.4 sigma) | 3.9 ± 0.7 | |
| WDJ0413-0613 | | 9.2 ± 2.0 (4.7) | 9.8 ± 1.4 | 7.2 ± 5.4 |
| WDJ0633+5614 | 116 | 8.2 ± 1.5 (5.5) | 7.7 ± 1.0 | |
| WDJ0731+4136 | | 7.0 ± 1.6 (4.3) | 6.8 ± 1.2 | 6.3 ± 1.6 |
| WDJ1651+3744 | | 5.6 ± 1.1 (5.1) | 5.8 ± 0.8 | 2.0 ± 2.6 |
| WDJ1320+3249 | 147 | 4.5 ± 1.2 (3.7) | 4.0 ± 0.9 | 4.8 ± 0.8 |

Empty: no published value or no SDSS spectrum. Of the other three stars, WDJ0220+0930 (2.6 sigma; 3.4 with the first level) and WDJ1738+1441 (1.7 and 3.1) are marginal, and WDJ1704+3359 is too faint to tell.

We also measured two more listed DAHe stars. WDJ1022+3305, with an uncertain field near 98 million gauss, shows no clear excess (0.5 ± 0.5 per cent with the first level, 1.3 ± 0.7 with the other). WDJ0203-0701 matched only 42 million gauss, yet the first level gives it 2.4 ± 0.4 per cent (6.0 sigma). That is a false alarm. Between 7,520 and 7,600 Å, where two of DESI's cameras are joined, one of its two spectra falls by about 7 per cent against the other and pulls down the red side of the first level (Swan et al. 2026 show another such fault, Fig. G1). With the red side taken at 7,502 to 7,520 Å only, chosen after we saw this, its excess is gone (-0.5 ± 0.6 per cent), while the six keep 4.1 to 9.2 per cent (3.7 to 5.5 sigma). The claim uses this level. With it one of 4,195 ordinary white dwarfs exceeds 3.7 sigma (4.6, an excess of 1.1 per cent). The checks below use the first level.

In WDJ0413-0613, WDJ0633+5614 and WDJ0731+4136 a tail to the red fits clearly better than a blur to both sides. In the others we cannot tell.

**Ruled out**

| Alternative | Result |
|---|---|
| Fault of instrument or sky | None of 4,196 ordinary white dwarfs (types DA and DC) in DESI exceeds 3.7 sigma with the first level (11 lie above 3, 50 below -3), and one of 4,195 does with the other; in four stars together SDSS shows the same excess as DESI, to within about 20 per cent |
| Gravity or motion of the star | Gravity gives 33 to 58 km/s. The window starts 263 km/s past the limit, and from 827 km/s on the six together still show 3.8 ± 0.5 per cent |
| Another part of H-alpha | At 57 to 61 million gauss one lies here, but twice as much light would then appear near 7,300 Å; we find 2 ± 2 per cent of that. Six others cross this range, each within about 2 million gauss, so a small spread in field would smear them out |

## Discussion
**The cause is open.** Falling gas could do it. So could hydrogen atoms moving across the field, which feel an electric field (motional Stark effect, Pavlov & Mészáros 1993), but at 8,000 K that shifts the line by only 5 to 6 Å on average, too little unless the line is very thick. We did not test electric fields of neighbouring charges; they did not explain a similar effect in the absorption lines of Grw+70 8247 (Friedrich et al. 1994). Two weaker lines of [WDJ1321-1301](https://skydex.org/wdj1321-1301) also trail to the red.

Limits:
- Three of the six fields are our own estimates.
- The search that gave us these stars uses this line.
- Lines of other elements were not computed.

Next test: a deep spectrum of WDJ0633+5614. Falling gas gives every hydrogen line the same tail in km/s; moving atoms give each line its own, computable length.

## Corrections
- 2026-12-27: Claim, summary rows and table now lead with the values measured clear of the join of two DESI cameras (3.7 to 5.5 sigma, was 4.4 to 7.6), because the first level gave a false alarm in another star. The claim says that nine stars were tested and names who listed them. Added the values at this level of the three other stars and of WDJ1022+3305, and the count of ordinary stars, one of which exceeds 3.7 sigma (none with the first level). The cause stays open, and no spectrum was measured anew.
