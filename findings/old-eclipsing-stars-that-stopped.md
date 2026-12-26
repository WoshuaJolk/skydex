---
id: old-eclipsing-stars-that-stopped
name: 'Seven of 1,753 eclipsing stars named by about 1960 have lost most of their eclipse, V344 Centauri among them'
short_description: 7 of 1,753 eclipsing stars named by about 1960 have lost most of their eclipse, V344 Centauri among them
claim: 'Of 1,753 eclipsing stars (catalogue types EA and E) that were named by about 1960, are still listed with an eclipse of at least 0.4 mag, and whose state since 2014 could be settled, 7 had lost more than three quarters of the listed depth: 0.40% (95% counting range 0.18-0.78%). A second, blind analysis with a slightly different list gave 6 of 1,820 (0.33%). Six of the seven were already published by others. For V344 Centauri we found no earlier report: its discoverer measured 0.8 mag (Bruna 1936), Harvard plates of 1890-1952 show about 0.4 mag in the middle of the eclipse (0.3 to 0.7 depending on the camera), and surveys since 2000 show 0.11 to 0.15 mag. Gaia DR4 lists an outer orbit of 50 to 900 days for 5 of the 7, against 68 of the 1,729 (3.9%) that still eclipse.'
claim_type: new measurement (a rate), and new behaviour of a known star
kind: eclipsing binaries whose eclipses stopped
uat:
- Eclipsing binary stars
- Multiple stars
- Algol variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/old-eclipsing-stars-that-stopped/figure.webp
  figure_caption: 'Top: V344 Centauri over one orbit, on Harvard plates (orange; 131 of 1,985 plate points lie outside the panel) and in Gaia DR4 (blue). The two are lined up at the eclipse. Bottom: listed depth and depth in Gaia for the seven stars.'
coords:
  ra_deg: 170.8456
  dec_deg: -60.86065
  epoch_mjd: null
identifiers:
- V344 Cen (the star shown)
- Gaia DR4 5337480417158799488
- Gaia DR3 5337480412796944896
summary_rows:
- label: Lost over three quarters of the listed depth
  value: 7 of 1,753 (0.40%)
  dim: 95% counting range 0.18-0.78%; a second, blind analysis gave 6 of 1,820 (0.33%)
- label: V344 Cen on plates, 1890-1952
  value: 0.43 ± 0.04 mag
  dim: Harvard, middle of the eclipse, chance error only; 0.3 to 0.7 depending on the camera; its discoverer measured 0.8 (Bruna 1936)
- label: V344 Cen now
  value: 0.11 to 0.15 mag
  dim: ASAS-3, Gaia DR4, TESS, 2000-2026. The ASAS-SN catalogue lists 0.14
- label: Outer orbit of 50-900 days in Gaia DR4
  value: 5 of the 7
  dim: 68 of 1,729 that still eclipse; second analysis 4 of 6. Two of the five are weak
reproduce:
  command: 'cd findings/code/old-eclipsing-stars-that-stopped/ && uv run --with numpy,scipy,pandas python measure.py'
  files:
  - path: findings/code/old-eclipsing-stars-that-stopped/README.md
    label: 'How the stars were chosen and judged, controls, slips'
  - path: findings/code/old-eclipsing-stars-that-stopped/stars.csv
    label: 'All 1,781 stars: listed and present depth, verdict and what it rests on, outer orbit'
  - path: findings/code/old-eclipsing-stars-that-stopped/second_analysis.csv
    label: 'The second, blind analysis: verdict and outer orbit of its 1,830 stars'
  - path: findings/code/old-eclipsing-stars-that-stopped/later_look.csv
    label: 'The 35 stars that rested on data from before 2010, looked at again in TESS'
  - path: findings/code/old-eclipsing-stars-that-stopped/measure.py
    label: Recomputes the numbers quoted on this page from the attached tables
  - path: findings/code/old-eclipsing-stars-that-stopped/measure_output.txt
    label: Its output
  - path: findings/code/old-eclipsing-stars-that-stopped/v344_cen_plates.csv
    label: V344 Cen on Harvard plates
  - path: findings/code/old-eclipsing-stars-that-stopped/v344_cen_asas3.csv
    label: V344 Cen in ASAS-3
  - path: findings/code/old-eclipsing-stars-that-stopped/v344_cen_gaia.csv
    label: V344 Cen in Gaia DR4
  - path: findings/code/old-eclipsing-stars-that-stopped/v344_cen_tess.csv
    label: V344 Cen in TESS
  - path: findings/code/old-eclipsing-stars-that-stopped/tess_extract.py
    label: How the TESS table was made (needs the images)
  - path: findings/code/old-eclipsing-stars-that-stopped/rs_crt_check.py
    label: 'RS Crateris: no old eclipses at either published period, with planted ones'
  - path: findings/code/old-eclipsing-stars-that-stopped/rs_crt_check_output.txt
    label: Its output
  - path: findings/code/old-eclipsing-stars-that-stopped/rs_crt_plates.csv
    label: RS Crateris on Harvard plates
  - path: findings/code/old-eclipsing-stars-that-stopped/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. Light curves of V344 Cen are attached; for the other stars only the results.
credit:
  observed_by: ESA Gaia (DPAC); Harvard College Observatory (DASCH); ASAS; ASAS-SN; ZTF; NASA TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. V344 Cen as an eclipsing star: P. P. Bruna (1936, BAN 7, 339). Stopped eclipses reported before by others: SS Lac (Torres & Stefanik 2000, AJ 119, 1914, and earlier work), QX Cas (Bonaro et al. 2009, Guinan et al. 2012, JAVSO 40, 417; that its eclipses also began only around 1930: Josh Ludan, Skydex), SV Gem (Guilbault et al. 2001, IBVS 5090), V699 Cyg (Azimov & Zakirov 1991, IBVS 3667), PU Cen and V491 Sco (Mitchell Coolican 2026, doi:10.5281/zenodo.24842129).'
data:
  survey: GCVS; Gaia DR4; DASCH; ASAS-3; ASAS-SN; ZTF; TESS
  release: General Catalogue of Variable Stars 5.1; Gaia DR4 epoch photometry and non-single-star tables; DASCH DR7; ASAS-3 2000-2009; ASAS-SN Sky Patrol V3; ZTF public light curves (SNAD mirror); TESS full-frame images
  usage_rules: 'Public data. GCVS: Samus et al. 2017. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). DASCH: Digital Access to a Sky Century at Harvard, Harvard College Observatory. ASAS-3: Pojmanski 1997, 2002. ASAS-SN: Sky Patrol V3 (Shappee et al., in prep.; Kochanek et al. 2017; Shappee et al. 2014), release 85548276addd484b; supported by the Gordon and Betty Moore Foundation (GBMF5490, GBMF10501), the Alfred P. Sloan Foundation (G-2021-14192, G-2026-79678) and the U.S. National Science Foundation (AST-2407205). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation. TESS: NASA TESS mission (Ricker et al. 2015), via MAST at STScI. VSX: AAVSO, Watson et al. 2006. ASAS-SN catalogue of variable stars: Jayasinghe et al. 2018, MNRAS 477, 3145, and later papers. VizieR (CDS), read at the Harvard mirror.'
known_check:
  date: '2026-12-26'
  sources:
  - 'V344 Cen by name: ADS full text, arXiv, GitHub code, a local index of Zenodo titles and descriptions (to 23 December), 2,737 Skydex entries and the pull requests, VizieR (VSX, ASAS-SN catalogue, Gaia DR3 variables)'
  - 'V344 Cen by Gaia number (DR3 and DR4): ADS full text, GitHub code, Skydex, the timing table of Boubée (doi:10.5281/zenodo.25597508)'
  - 'Stopped eclipses and their rate: ADS, arXiv, Zenodo index, Skydex'
  result: 'No earlier report found that V344 Cen has faded. VSX (its copy at VizieR) and the General Catalogue list it at 12.2-13.0, although the General Catalogue compilers have since given it a new period and an eclipse time of March 2003; the ASAS-SN catalogue lists it with 0.14 mag. Related counts, for other samples and other limits: 58 of 32,259 Magellanic pairs changing tilt (Juryšek et al. 2018, A&A 609, A46), 43 of 2,878 Kepler pairs with changing depth over four years (Kirk et al. 2016, AJ 151, 68), and 8 of 5,405 pairs changed by about 0.3 mag or more since the Harvard plates, known cases not counted (Josh Ludan, Skydex, five-binaries-eclipses-changed-century). Not checked: SIMBAD (offline on 2026-12-26).'
reported_to: not yet
---

## Plain-language summary
In some pairs of stars, one passes in front of the other on every orbit. We looked up 1,781 such pairs named by about 1960. Nearly all still eclipse. Seven have lost most or all of the eclipse. Six were known; for V344 Centauri we found no earlier report. By its discoverer's measure, its eclipse once hid about half of the light; it now hides about an eighth.

## Results
**The count.** Of 1,753 settled stars, 7 had lost more than three quarters of the listed depth: 0.40% (95% range 0.18-0.78%). A second, blind analysis gave 6 of 1,820 (0.33%): the same stars except PU Cen, which was not in its list.

| Star | Period (d) | Listed depth (mag) | Second-faintest Gaia visit (mag below normal) | Outer orbit, Gaia DR4 (d) | Reported before by |
| --- | --- | --- | --- | --- | --- |
| SS Lac | 14.42 | 0.40 | 0.01 | 680 | Torres & Stefanik 2000 and earlier work |
| QX Cas | 6.005 | 0.52 | 0.02 | 510 | Bonaro et al. 2009, Guinan et al. 2012 |
| SV Gem | 4.006 | 1.45 | 0.05 | none | Guilbault et al. 2001 |
| V699 Cyg | 1.552 | 1.00 | 0.07 | 206 | Azimov & Zakirov 1991 |
| PU Cen | 1.145 | 1.20 | 0.06 | 145 (weak) | Coolican 2026 (Zenodo) |
| V491 Sco | 3.694 | 0.50 | 0.00 | 254 (weak) | Coolican 2026 (Zenodo) |
| V344 Cen | 1.892 | 0.80 | 0.14 | none | no report found |

**V344 Centauri.** Its discoverer, P. P. Bruna (1936, BAN 7, 339), measured an eclipse of 0.8 mag on 1,190 photographic plates from around 1926. On Harvard plates of 1890-1952 the middle of the eclipse (the central 6% of the orbit) is 0.43 ± 0.04 mag deep (0.3 to 0.7 depending on the camera). Measured the same way it is 0.14 ± 0.01 mag in ASAS-3 (2000-2009), 0.14 ± 0.02 in Gaia (2014-2020) and 0.11 to 0.15 in TESS (2019-2026). The ASAS-SN catalogue also lists 0.14. Harvard plates of 1937-1952 alone still show 0.45 ± 0.04, so about 0.3 mag was lost between then and 2000-2009.

**Outer orbits.** An outer orbit is a slower path of the whole pair, as a third star would cause. Gaia DR4 lists one of 50 to 900 days for 5 of the 7, against 68 of the 1,729 pairs that still eclipse (3.9%). That of SS Lac was known (679 days, Torres & Stefanik 2000). Coolican (2026) named those of PU Cen and V491 Sco as possible third stars, and a table with Ludan's entry (below) lists all five.

**Ruled out**

| Explanation | Why |
| --- | --- |
| Blue plates against red modern images | V344 Cen now dips equally in Gaia's blue (0.13 mag) and red (0.14) |
| Another star on the plates | V344 Cen itself has the same period today; no neighbour within 160 arcsec (to G 16.5) dims enough on it in Gaia |
| Many more stars have stopped | 17 others that look flat are wrong places in the catalogue or wrong matches by us |

## Limits
- "Lost" is judged against catalogue depths, which can be wrong. V344 Cen's dip is now about a fifth of what Bruna measured, but a third of our Harvard value, by which it would not count.
- 23 stars stayed undecided; had all stopped, the rate would be 1.7%.
- The true rate may be higher: stars re-measured after fading below 0.4 mag, or without a listed period, are missing. Shallower eclipses are not covered: those of AY Muscae (0.29 mag) stopped (Söderhjelm 1974, IBVS 885) and are back (Ludan, Skydex).
- Cook (2023, JAVSO 51, 170) argues that RS Crateris stopped too. We count it as never eclipsing: 1,985 Harvard plates of 1888-1953 show no steady dip at his period or the listed one, where a planted one of 0.25 mag stands out; on those of 1929-1948 alone, the years of his Harvard minima, it can be missed. With RS Crateris: 8 of 1,754.
- SV Gem was reported in eclipse on 29 March 2018 (Bannuscher 2018, BAV Rundbrief 67, 106; no depth in the abstract). Gaia and TESS see dips of 0.05 mag. Without it: 6 of 1,753.
- No third star is shown for V344 Cen or SV Gem, and we do not know how many of Gaia's outer orbits are real third stars.

## Discussion
This fits the known idea that a third star slowly tips a pair out of our line of sight, as in V907 Sco, which started again (Zasche et al. 2023, arXiv:2302.04613). Earlier counts took changes of any size: 58 of 32,259 Magellanic pairs (Juryšek et al. 2018), 43 of 2,878 Kepler pairs (Kirk et al. 2016). The closest is Ludan's (Skydex, five-binaries-eclipses-changed-century), from Harvard plates to today: 8 of 5,405 pairs changed by about 0.3 mag or more, deeper or shallower, known cases not counted. Ludan and Stasiulis (Skydex) also find many outer orbits among changed pairs.
