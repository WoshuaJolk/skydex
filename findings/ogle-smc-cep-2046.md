---
id: ogle-smc-cep-2046
name: 'OGLE-SMC-CEP-2046: a Cepheid whose pulsation almost vanished, came back and faded again'
short_description: A pulsating star in the Small Magellanic Cloud almost stopped by 2006, came back by 2015 and has faded again
claim: 'The first-overtone Cepheid OGLE-SMC-CEP-2046 (0.7347 days) changed the swing of its pulsation about tenfold while its mean I brightness (OGLE, 1997-2016) stayed within 0.05 mag. The I swing fell from 0.28 mag in 1997 to 0.02-0.04 mag in 2003-2009, grew back to 0.27 mag by late 2015 and about 0.3-0.4 mag in 2016-2019 (Gaia DR4, TESS), and was about 0.12 mag in TESS in 2023 and 2025. In the OGLE-III Cepheid file its I points of 1997-2000 are multiplied by 0.223, which hides most of the first fade; the OGLE-II database shows it. Strong slow changes are already known in V473 Lyrae, Polaris and some OGLE overtone Cepheids.'
claim_type: new behaviour of a known star
kind: Cepheid with a strongly changing pulsation
uat:
- Cepheid variable stars
- Stellar pulsations
- Small Magellanic Cloud
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/ogle-smc-cep-2046/figure.webp
  figure_caption: 'Top: swing of the main pulsation, season by season. Open circles: the same nights as printed in the OGLE-III file. TESS bars show the 20% uncertainty of its scale. Bottom: brightness along the 17.6-hour cycle (shown twice) in four seasons, second pulsation removed; TESS averaged in 20 steps.'
coords:
  ra_deg: 13.34475
  dec_deg: -72.589333
  epoch_mjd: null
identifiers:
- OGLE-SMC-CEP-2046
- Gaia DR4 4688991684557777792
- SMC V0992
- SMC_SC6 246813
summary_rows:
- label: Swing in 1997
  value: 0.28 ± 0.01 mag
  dim: OGLE-II database, I band
- label: Swing in 2003 to 2009
  value: 0.02 to 0.04 mag
  dim: OGLE-III, I band
- label: Swing in late 2015
  value: 0.27 ± 0.02 mag
  dim: OGLE-IV, I band
- label: Swing in 2023 and 2025
  value: about 0.12 mag
  dim: TESS, scale good to about 20%
reproduce:
  command: 'cd findings/code/ogle-smc-cep-2046/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/ogle-smc-cep-2046/README.md
    label: 'What each file is, definitions, controls'
  - path: findings/code/ogle-smc-cep-2046/measure.py
    label: 'Swings, rescaling factor, second pulsation, timing and the two-period test, from the attached tables'
  - path: findings/code/ogle-smc-cep-2046/measure_output.txt
    label: Its full output
  - path: findings/code/ogle-smc-cep-2046/seasons.csv
    label: 'Swing of both pulsations and mean brightness, season by season'
  - path: findings/code/ogle-smc-cep-2046/ogle.csv
    label: 'OGLE light curves 1997 to 2016, with the 1997-2000 points from the database and from the OGLE-III file'
  - path: findings/code/ogle-smc-cep-2046/rescaling.csv
    label: 'How the 1997-2000 I points of 25 Cepheids were rescaled in the OGLE-III files'
  - path: findings/code/ogle-smc-cep-2046/gaia.csv
    label: 'Gaia DR4 G magnitudes, visit by visit'
  - path: findings/code/ogle-smc-cep-2046/tess_flux.csv
    label: 'TESS brightness of the star, seven sectors'
  - path: findings/code/ogle-smc-cep-2046/tess_flux_comparison.csv
    label: 'TESS brightness of five steady Cepheids nearby'
  - path: findings/code/ogle-smc-cep-2046/tess_stars.csv
    label: 'Places, periods and I swings of these stars'
  - path: findings/code/ogle-smc-cep-2046/tess_extract.py
    label: 'How the TESS tables were made'
  - path: findings/code/ogle-smc-cep-2046/make_figure.py
    label: 'Draws the figure'
  repo: null
  data_inputs: OGLE and Gaia light curves and binned TESS light curves (all attached). TESS cut-outs come from MAST.
credit:
  observed_by: OGLE; ESA Gaia (DPAC); NASA TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The star was already known: it is one of the Cordoba variables (survey: Landi Dessy 1959), number CV255 = SMC V0992 in the OGLE lists and the GCVS, and in the OGLE Cepheid lists since 1999. The search was prompted by the Skydex entries on TYC 7662-1647-1, VY Octantis, LINEAR 3791103 and CSS J012514.3+250723 by Josh Ludan (@JMRLudan).'
data:
  survey: OGLE; Gaia DR4; TESS
  release: OGLE-II photometry database 1997 to 2000; OGLE-III and OGLE-IV Cepheid catalogues of the Small Magellanic Cloud, 1997 to 2016 (the Large Cloud too for the rescaling test); Gaia DR4 epoch photometry 2014 to 2019; TESS full-frame images, sectors 1, 27, 28, 67, 68, 94 and 95
  usage_rules: 'Public data. OGLE: Udalski, Kubiak & Szymanski 1997; Szymanski 2005; Udalski et al. 1999, 2015; Soszynski et al. 2008, 2010, 2015. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TESS: NASA TESS mission (Ricker et al. 2015), via MAST at STScI; cut-outs by TESScut (Brasseur et al. 2019). VSX: AAVSO, Watson et al. 2006. Catalogue searches: VizieR (CDS) and Zenodo.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries (copy of 2026-12-26) by name, Gaia number and topic, and pull requests by name and topic
  - ADS full text for ten forms of the name; arXiv abstracts by topic; GitHub code by name and Gaia number
  - The OGLE catalogue papers and their remarks (Udalski et al. 1999; Soszynski et al. 2010, 2015), searched by name
  - 'Tables of irregular period changes in Magellanic Cepheids (Rathour et al. 2025, 2026) and of EROS-2 double-mode Cepheids (Marquette et al. 2009)'
  - 'The text and online tables of Smolec et al. (2023) on overtone Cepheids of both Clouds, searched by name'
  - AAVSO VSX, through VizieR
  - 'Added after posting: every journal table in VizieR within 2 arcsec of the star (24 tables)'
  result: 'No earlier report of these changes found. OGLE lists the star in 1999 and 2010 as a double-mode Cepheid (first and second overtone) and in 2015 as a single-mode one (first overtone), without a remark. VSX lists it as a possible Cepheid with G 17.27 to 17.80. It is not in the tables of Rathour et al. or Marquette et al., nor in those of Smolec et al., which list only stars with extra signals. Suveges & Anderson (2018) analysed its OGLE light and list a weak second signal at 1.623 days, without a remark on the swing. Related Skydex entries on other Cepheids whose swing changes: tyc-7662-1647-1-swing-grows-and-collapses and asassn-v-j183007-cepheid-swing-changes. Not checked: SIMBAD, which was offline on 2026-12-23, 24 and 26.'
reported_to: not yet
---

## Plain-language summary
Cepheids swell and shrink in a steady rhythm. This one, in the Small Magellanic Cloud, pulsed normally in 1997, was almost still from 2003 to 2009, strong again by 2015, and weak in 2023 and 2025. Its average brightness, measured from 1997 to 2019, hardly changed.

## Results
"Swing" is the full height of the 17.6-hour pulsation (first overtone) in near-infrared I light.

- **First fade.** 0.284 ± 0.007 mag in 1997 and 0.142 ± 0.008 in 2000 (OGLE-II database), 0.071 ± 0.007 in 2001, 0.02 to 0.04 from 2003 to 2009.
- **Return.** 0.058 ± 0.003 mag in 2010, 0.27 ± 0.02 in late 2015; 0.32 to 0.34 in 2016 to 2019 (Gaia), 0.42 ± 0.08 in mid-2018 (TESS).
- **Second fade.** About 0.2 mag in 2020, 0.12 in 2023 and 2025 (TESS).
- **Timing.** It kept time to 0.1 cycle from 2000 to 2015, through the minimum, but slipped by 0.16 cycle in 1997 to 2000 and by half a cycle in 2016 to 2019.
- **A second pulsation** (second overtone, 0.5928 days) stayed near 0.05 mag from 1997 to 2000, while the main one halved, and then faded too. OGLE does not detect it from 2004 to 2016; TESS shows it in 2018 and 2020 (0.04 mag).

**A trap in the data.** In the OGLE-III Cepheid file, the I points of 1997 to 2000 are the database values times 0.223, plus a constant, to 0.0003 mag, so 1997 reads 0.06 mag. We tested 24 other Cepheids, 18 of them picked because they looked rescaled: in 23 of them the old I points are also the database values times one factor per star (0.51 to 1.65), plus a constant. The catalogue papers speak of a shift, not of a change of scale (the 2008 one adds an undescribed "more advanced procedure" for some stars whose average brightness varies).

**Ruled out**

| Explanation | Why |
| --- | --- |
| Error in joining OGLE data | the database alone shows the fall from 1997 to 2000; V, only shifted in the file, swings 0.46 ± 0.08 mag in 1997, which fits 0.28 in I |
| Fault of the OGLE-III camera | OGLE-IV, a new camera, starts at 0.06 mag |
| Light of a neighbour | hiding the pulsation would take about ten times the star's own light, and the star did not brighten |
| Two steady close periods in and out of step | the best fit gives 0.17 to 0.20 mag in 1997, where 0.27 to 0.28 is seen, and misses the timing by up to about 0.1 cycle |
| Another star in the TESS pixels | the wave sits within 0.3 pixel of the star |
| TESS losing sensitivity | the wave fell by about 70% from 2018 to 2023-25, four steady Cepheids nearby by at most 22% |

## Limits
Everything before 2014 rests on OGLE alone, the last fade on TESS alone (scale good to about 20%). One return does not prove a rhythm. The cause is unknown. Someone may have noticed the changes before: Smolec et al. (2023) very probably analysed this star, but list only stars with extra signals. Suveges & Anderson (2018, MNRAS 478, 1425) did analyse it, with a method that follows slow changes of the pulsation; their table gives a second signal at 1.623 days (false-alarm probability 0.4%, type unknown), not the change of swing. We have not tested that signal.

## Discussion
Strong slow changes are known in V473 Lyrae (Molnar & Szabados 2014), Polaris (Bruntt et al. 2008) and some OGLE overtone Cepheids (Soszynski et al. 2015; Smolec et al. 2023). Soszynski et al. also list three Cepheids whose pulsation seemed to stop. In Cepheids with two overtones and changing swings, one pulsation peaks when the other is weakest (Moskalik & Kolaczkowski 2009); here both faded, the second one later, and by 2016 only the main one had returned. Related on Skydex: TYC 7662-1647-1 and ASASSN-V J183007.85-124008.1, by Josh Ludan.

## Corrections

- 2026-12-26: Added Suveges & Anderson (2018), who analysed this star's OGLE light before us. We had missed their table. The measurements and the claim are unchanged.
