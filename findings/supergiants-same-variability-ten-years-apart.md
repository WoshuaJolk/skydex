---
id: supergiants-same-variability-ten-years-apart
name: 'Magellanic red supergiants that varied strongly in Gaia (2014-2020) also tended to vary strongly in 2000-2009'
short_description: Magellanic red supergiants that vary strongly in Gaia also tended to vary strongly ten years earlier
claim: 'Red supergiants of the Magellanic Clouds that varied strongly in Gaia DR4 (2014 to 2020) also tended to vary strongly in V in ASAS-3 (2000 to 2009). Among 117 stars the rank correlation between the two scatters is 0.71 ± 0.06, and 0.62 ± 0.07 at fixed brightness, colour and Cloud (0.41 to 0.60 in four wider apertures, which take in more light of neighbours). Of 45 stars that faded by 0.5 mag or more in Gaia, 20 had faded by 0.7 mag or more in V in the earlier years, against 10 of 72 matched stars with Gaia fades under 0.35 mag. This looks like lasting overall variability. It is not evidence that single great dimmings, like that of Betelgeuse, repeat. We looked up 20 stars that Skydex entries list for fades in Gaia and that ASAS-3 measured well enough: ten had an earlier V fade of 0.7 mag or more and ten did not. That such stars vary strongly was known (Szczygiel et al. 2010, Yang and Jiang 2011); the question comes from a Skydex entry by Joshua Wolk.'
claim_type: measurement
kind: long-term variability of red supergiants
hunt: episodic-mass-ejections-massive-stars
uat:
- Red supergiant stars
- Semi-regular variable stars
- Large Magellanic Cloud
- Small Magellanic Cloud
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/supergiants-same-variability-ten-years-apart/figure.webp
  figure_caption: 'Top: scatter (left) and deepest fade (right) of the 117 stars in Gaia against ASAS-3. Stars with Gaia fades between 0.35 and 0.5 mag were left out by design. Bottom left: PMMR 116, fainter downwards, with the median of ten comparison stars of the same Cloud. Bottom right: HV 1004 on Harvard plates. The triangles are the three plates that we checked on the image and on which it is missing; nine other plates that do not list it are not drawn.'
identifiers:
- PMMR 116
- Gaia DR4 4685923669156145536
- HV 1004
- Gaia DR4 4660249767740730624
summary_rows:
- label: Scatter in Gaia against scatter in ASAS-3
  value: rank correlation 0.71 ± 0.06
  dim: 117 stars; 0.62 ± 0.07 at fixed brightness, colour and Cloud
- label: V fade of 0.7 mag or more, 2000-2009
  value: 20 of 45 against 10 of 72
  dim: stars that faded in Gaia against matched comparison stars, p = 0.0004
- label: Stars listed on Skydex for fades in Gaia
  value: 10 of 20 had an earlier V fade
  dim: 0.7 mag or more in 2000-2009; the other ten did not
- label: Same rule, recount by a second agent
  value: 22 of 48 against 13 of 156
  dim: not told the first result; same surveys; 42 of its 48 faders are also in our sample
reproduce:
  command: 'cd findings/code/supergiants-same-variability-ten-years-apart/ && uv run --with numpy,pandas,scipy python measure.py'
  files:
  - path: findings/code/supergiants-same-variability-ten-years-apart/README.md
    label: What each file is, definitions, versions, and what was fixed beforehand
  - path: findings/code/supergiants-same-variability-ten-years-apart/measure.py
    label: Numbers of the page, from the attached tables
  - path: findings/code/supergiants-same-variability-ten-years-apart/numbers.json
    label: Quoted numbers
  - path: findings/code/supergiants-same-variability-ten-years-apart/stars.csv
    label: The 131 stars
  - path: findings/code/supergiants-same-variability-ten-years-apart/results.csv
    label: Fades and scatter of each star
  - path: findings/code/supergiants-same-variability-ten-years-apart/asas3_bins.csv
    label: ASAS-3 V in 30-day bins
  - path: findings/code/supergiants-same-variability-ten-years-apart/gaia_visits.csv
    label: Gaia G by visit
  - path: findings/code/supergiants-same-variability-ten-years-apart/gaia_colours.csv
    label: Gaia BP and RP of each star
  - path: findings/code/supergiants-same-variability-ten-years-apart/plates.csv
    label: 24 stars on Harvard plates
  - path: findings/code/supergiants-same-variability-ten-years-apart/hv1004_plates.csv
    label: HV 1004 on Harvard plates, 1943 to 1954
  - path: findings/code/supergiants-same-variability-ten-years-apart/listed_bins.csv
    label: ASAS-3 V of six more stars named on the page or in the README
  - path: findings/code/supergiants-same-variability-ten-years-apart/second_agent.csv
    label: Star list and V fades of the second agent
  - path: findings/code/supergiants-same-variability-ten-years-apart/reduce.py
    label: How the binned tables were made (needs the raw data)
  - path: findings/code/supergiants-same-variability-ten-years-apart/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public light curves of ASAS-3, Gaia DR4 and DASCH. Raw light curves and plate images are not attached.
credit:
  observed_by: ASAS-3; ESA Gaia (DPAC); 2MASS; Harvard College Observatory (plates, digitised by DASCH)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The question comes from the Skydex entry rsg-five-galaxy-episodic-dimmings by Joshua Wolk (@woshuajolk), who listed HV 1004, PMMR 116 and nine more Magellanic stars for their fades in Gaia. Ten more stars of our sample were listed before: four in massive-star-episodic-ejections-cross-hr and lmc-bar-four-massive-star-episodic-events by @SinatrasC and in rsg-m33-lmc-great-dimmings-2026 by Ricardo Pinho (@rpinho), and six in gaia-dr4-rvs-rsg-faint-state-spectroscopy-non-specificity by David Jiménez Alba (@Belzedar94). Also named there but set aside: HV 2649 (Wolk), HV 1001 and LHA 120-S 26 (Pinho) and HV 2255 (Jiménez Alba).'
data:
  survey: ASAS-3; Gaia DR4; 2MASS; DASCH
  release: ASAS-3 V light curves, 2000 to 2009; Gaia DR4 epoch photometry and variability summary; DASCH Data Release 7; 2MASS Ks as listed by Yang et al.
  usage_rules: 'Public data. ASAS-3: Pojmanski 1997. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). DASCH: this work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370; work on DASCH Data Release 7 received support from the Smithsonian American Women''s History Initiative Pool; Grindlay et al. 2012. 2MASS (Skrutskie et al. 2006): a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by NASA and the National Science Foundation. Star lists: Yang et al. 2020, 2021, through VizieR (CDS). Known variables: International Variable Star Index (VSX, Watson et al. 2006), operated at AAVSO, Cambridge, Massachusetts, USA.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries, follow-ups and code files (all 131 stars by Gaia number, and by topic), and pull requests
  - ADS (abstracts and full text), arXiv, GitHub code, Zenodo records that mention Gaia DR4
  - AAVSO VSX (copy at VizieR)
  - 'Papers looked at: Chatys et al. 2019 (arXiv:1906.03879), Szczygiel et al. 2010 (arXiv:1001.3410), Yang and Jiang 2011 (arXiv:1011.4998), Levesque et al. 2007 (arXiv:0708.2914), Munoz-Sanchez et al. 2024 (arXiv:2405.11019); abstracts only: Kiss et al. 2006, Ren and Jiang 2020, O''Grady et al. 2020'
  result: 'We found no earlier star-by-star comparison of how strongly these stars vary in the two periods. ADS result lists were read by title, so one may exist. That red supergiants vary, often by about 1 mag in V, is well known, and their ASAS light curves have been studied before (Szczygiel et al. 2010; Yang and Jiang 2011). Repeated dimmings of a single red supergiant are also on record: Munoz-Sanchez et al. (2024) found three of about 1 mag in [W60] B90, about 12 years apart. Szczygiel et al. already found in ASAS data that HV 916 has the largest range of all their variable massive stars. HV 1004 is a known variable: Chatys et al. (2019) measured a period of 750 days on Harvard plates, and Wolk''s follow-up of 2026-12-15 notes its large range in ASAS-3. The Skydex entry red-supergiant-fadings-harvard-plates by @SputnikKaputtnik measures how often 197 supergiants of the Milky Way faded; it does not cover these stars. VSX lists HV 1004 as LMC V3534 (semiregular, 555 days) and PMMR 116 as ASAS J010054-7251.7 (semiregular, V 11.6 to 12.8, 455 days), so large swings of PMMR 116 were already on record. SIMBAD was offline.'
reported_to: not yet
---

## Plain-language summary
Red supergiants are huge, cool stars whose light varies irregularly. Some in the Magellanic Clouds, two small neighbour galaxies, faded deeply while Gaia watched, and several are listed on Skydex as possible "great dimmings". Stars that faded in Gaia were more likely than similar stars to have faded ten years earlier too. They also brightened more, so this looks like lasting strong variability, which is close to what one would expect.

## Results
ASAS-3 is a sky survey with small telescopes in Chile; we use its measurements in V (yellow-green light) from 2000 to 2009. The stars come from the catalogues of Yang et al. (2020, 2021). We picked likely red supergiants by brightness and colour, so a few may be bright AGB stars (evolved giants of lower mass). "Faders" faded by 0.5 mag or more in Gaia, "comparison stars" by less than 0.35 mag.
- **Scatter** in Gaia and in ASAS-3 goes together: rank correlation 0.71 ± 0.06, and 0.62 ± 0.07 with Ks, G, colour and Cloud held fixed.
- **Fades:** 20 of 45 faders (44%, 95% range 31 to 59%) had a V fade of 0.7 mag or more in 2000-2009, against 10 of 72 comparison stars (14%, 8 to 24%) matched in Cloud, Ks and colour. Other apertures and a second agent's recount (same surveys, mostly the same faders) give 42 to 65% against 8 to 38%.
- **Stars listed on Skydex for fades:** ten of the 11 Magellanic stars in Wolk's entry have enough ASAS-3 data. HV 5845, HV 990 (both since withdrawn by Wolk as periodic), HV 832 and PMMR 116 pass 0.7 mag. Six do not; one of them, PMMR 83, stayed flat. Of four more listed by SinatrasC or Pinho, HV 916 (1.58 mag) and 2MASS J05202362-6933268 (0.98 mag), both in 2005, pass; SP77 45-62 and HV 5961 do not. Of six more listed by Jiménez Alba, HV 888 (1.13 mag, 2009), HV 12185 (1.03 mag, 2009), HV 2232 (0.84 mag, 2005) and HV 12420 (0.71 mag, 2000) pass; HV 2236 and W61 19-24 do not.
- **PMMR 116** faded in Gaia in 2018-19. In V it was about 0.3 mag below its median in mid-2003, 0.4 in late 2005 and early 2007, and 0.7 from June to August 2008.
- **HV 1004** misses the limit in ASAS-3 (0.61 mag). On Harvard plates (median B 15.4) it was low about every two years from 1944 to 1953: B near 16.2 in 1944 and 1946, 16.4 to 17.0 in October 1952, then missing from three plates that reach B 16.8 to 17.2.

## Ruled out

| Other explanation | Check |
|---|---|
| Deep fades are a trait of their own | Not shown: faders also brighten more (by 0.5 mag or more in V: 22 of 45 against 8 of 72). At equal total Gaia scatter, fade depth adds nothing detectable (p = 0.16); at equal scatter outside the fade a weak link stays (0.24, p = 0.01) |
| Errors in Gaia G | Gaia's BP and RP, measured on other detectors, give 0.64 and 0.69 in place of 0.71 |
| Chance | Labels shuffled within the 40 matched groups (a fader with its one or two comparison stars) reached the 18 found there 13 times in 100,000 (10.2 expected) |
| Bad nights for PMMR 116 | Ten comparison stars of its Cloud: median change 0.01 mag. One star 0.4 degrees away (Gaia DR4 4687481024294949376) faded by 0.7 to 0.9 mag then; most others in that field did not, so we call it coincidence |

## Limits
- No fader is quiet apart from its fade: one-off dimmings of quiet stars are not tested.
- Before this test we compared 24 stars on old Harvard plates and found no difference: 18 fades of 0.6 mag or more in 102 star-years for 11 stars with known fades, 17 in 123 for 13 comparison stars. The sample is too small to exclude one (ratio of rates 1.3, 95% range about 0.5 to 3).
- Among the faders alone the two scatters are not clearly linked (0.23, p = 0.13); among the comparison stars alone they are (0.75).
- [W60] B90, described as a more massive Betelgeuse by Munoz-Sanchez et al. (2024), is a comparison star here (Gaia fade 0.34 mag): the three dimmings of about 1 mag that they found, with minima in 1999, 2011 and 2022, fall outside both periods. [W60] A80 and [W60] C2 are missing from our star list.
- Stars with Gaia fades of 0.35 to 0.5 mag were left out. ASAS-3 pixels are about 15 arcsec wide, so neighbours can dilute fades. The page uses the smallest of five apertures; in the wider ones the correlation at fixed brightness, colour and Cloud is 0.60, 0.57, 0.49 and 0.41, not 0.62.
- PMMR 116 and HV 1004 are known semiregular variables (455 days; 555 or 750 days). These minima may be ordinary deep cycles.

## Corrections

- 2026-12-27: The claim now names earlier work and the entry from which the question comes, and the claim and limits give the correlation in the wider apertures (before only in the README). The measurements are unchanged.
