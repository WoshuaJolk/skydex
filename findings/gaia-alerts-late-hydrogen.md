---
id: gaia-alerts-late-hydrogen
name: '34 untyped Gaia alerts with a late H-alpha bump, at the redshift of the galaxy in 13 of 14 testable cases'
batch_count: 34
short_description: '34 flashes of unknown type show a bump at H-alpha months later, in 13 of 14 testable cases at their galaxy''s redshift'
claim: "34 Gaia alerts of 2015 to 2019 with no supernova type in the lists we searched show a strong bump that fits H-alpha at redshift 0.02 to 0.09 in Gaia's per-visit spectra 100 to 450 days after the alert. They were still brighter than absolute magnitude -16.5 about 200 or 300 days after it. In 14 cases a galaxy within 45 arcsec has a measured redshift; the bump agrees with it within 0.01 in 13. For the other 20 no galaxy spectrum tests the redshift. The cause is open. Judged by eye, 22 of the 34 lie off the centre of their galaxy, 4 at the centre and 8 could not be placed; for these 12 a black-hole flare or an active nucleus is not excluded. Thirteen weaker cases are listed as leads only. Majumdar et al. (arXiv:2612.10806) also read H-alpha in Gaia's per-visit spectra, for flares in galaxy centres."
claim_type: 'measurement: late bump at H-alpha in untyped alerts, with 13 weaker cases listed as leads'
kind: untyped transients with late H-alpha light
uat:
- Supernovae
- Type II supernovae
- Circumstellar matter
- Transient sources
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-alerts-late-hydrogen/figure.webp
  figure_caption: 'The figure shows all 47 alerts: the 34 of the title ("stronger candidates") and the 13 leads ("weaker candidates"). Left: median late Gaia spectra. For 31 of the 47 the redshift comes from the line itself, so the match in wavelength is by construction; its strength is not. Much of its width is blur of the instrument. Of the typed supernovae, 38 of the 39 interacting and 27 of the 31 ordinary type II are drawn. Right: brightness over time; being brighter than the dashed line between days 150 and 350 was part of our rule. SN 2018gn is left out of the right panel.'
identifiers:
- AT 2017gpv
- Gaia17cfw
- AT 2017fzo
- Gaia17bzm
summary_rows:
- label: Alerts with the late bump
  value: 34
  dim: and 13 weaker leads, from 172 untyped alerts with a usable late spectrum; long-lived ones had priority
- label: Typed interacting supernovae, same rule and grade
  value: 18 of 39 pass
  dim: ordinary type II 1 of 31; types Ia, Ib, Ic and IIb 0 of 31 (2 at the weaker grade)
- label: Redshift from the line against a galaxy's spectrum
  value: 13 of 14 agree within 0.01
  dim: 4 expected by chance
- label: Place in the galaxy, by eye
  value: 22 off centre, 4 at the centre
  dim: 2 unclear, 6 without a picture
reproduce:
  command: 'cd findings/code/gaia-alerts-late-hydrogen/ && python3 check_numbers.py'
  files:
  - path: findings/code/gaia-alerts-late-hydrogen/README.md
    label: What each file is, the full rule, notes on single objects
  - path: findings/code/gaia-alerts-late-hydrogen/candidates.csv
    label: The 34 alerts (grade A) and the 13 leads (grade B)
  - path: findings/code/gaia-alerts-late-hydrogen/check_numbers.py
    label: Recomputes the counts
  - path: findings/code/gaia-alerts-late-hydrogen/late_stacks.csv
    label: Late red spectra of the 47
  - path: findings/code/gaia-alerts-late-hydrogen/line_fit.py
    label: Finds the bump in them with its position left free (needs numpy)
  - path: findings/code/gaia-alerts-late-hydrogen/typed_alerts_control.csv
    label: The rule applied to 139 typed alerts
  - path: findings/code/gaia-alerts-late-hydrogen/fading_test.csv
    label: Fading of candidates and typed supernovae
  - path: findings/code/gaia-alerts-late-hydrogen/line_over_time.csv
    label: Strength of the line over time
  - path: findings/code/gaia-alerts-late-hydrogen/host_redshift_test.csv
    label: Line redshifts against galaxy redshifts
  - path: findings/code/gaia-alerts-late-hydrogen/infrared_test.csv
    label: Late infrared brightening
  - path: findings/code/gaia-alerts-late-hydrogen/at2016iuw_decam.csv
    label: DECam magnitudes of AT 2016iuw
  - path: findings/code/gaia-alerts-late-hydrogen/late_spectra.csv
    label: Late spectra in the figure
  - path: findings/code/gaia-alerts-late-hydrogen/brightness.csv
    label: Brightness in the figure
  - path: findings/code/gaia-alerts-late-hydrogen/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ESA Gaia (DPAC and the Gaia Photometric Science Alerts team); NASA WISE and NEOWISE; DECam; DESI; SDSS; DESI Legacy Imaging Surveys
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Events found by Gaia Photometric Science Alerts, seven of them reported first by ATLAS (4), PTSS, TNTS and MASTER. Late hydrogen light found by Haden Wasserbaech, working with Claude AI agents. AT 2017gpv was described as an iPTF14hls-like event by Terwel et al. (arXiv:2503.19558).
data:
  survey: Gaia DR4; WISE; DECam; DESI; SDSS; Legacy Surveys
  release: Gaia DR4 epoch photometry, per-visit BP/RP spectra and science alerts; unWISE Time-Domain Catalog; NOIRLab Source Catalog DR2; DESI DR1; SDSS DR16; Legacy Surveys DR10 pictures; NED
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required), and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). WISE and NEOWISE: NASA/JPL-Caltech and UCLA; Meisner et al. 2023, doi 10.26131/IRSA580, through the NASA/IPAC Infrared Science Archive. NOIRLab Source Catalog DR2: Nidever et al. 2021, through Astro Data Lab, NSF NOIRLab. DESI DR1 (CC BY 4.0): DESI Collaboration 2025. SDSS DR16: Ahumada et al. 2020, and Milliquas: Flesch 2023, both through VizieR (V/154, VII/294). Legacy Surveys: Dey et al. 2019, AJ 157, 168. NASA/IPAC Extragalactic Database (NED). ZTF (Caltech/IPAC), through the SNAD mirror, for one dropped alert. Types of supernovae: Gaia alerts and D. Bishop''s Latest Supernovae pages. Dust map: Schlegel et al. 1998. GaiaXPy (Gaia DPAC).'
known_check:
  date: '2026-12-27'
  sources:
  - Gaia's alert list in DR4 (class unknown for all 47)
  - Transient Name Server through the Fink broker, 2026-12-26 (46 names, none typed; Gaia15adm has no name there)
  - D. Bishop's Latest Supernovae lists 2014 to 2020; Open Supernova Catalog files
  - NASA ADS full text (all names, 2026-12-27); INSPIRE full text; arXiv
  - Skydex (about 2,900 entries, 2026-12-27; names, Gaia numbers, positions within 20 arcsec) and its pull requests; GitHub code; a local index of Zenodo records on Gaia DR4
  - AAVSO VSX and Milliquas through VizieR
  result: 'None of the 47 has a supernova type in these lists. The names appear in discovery reports, in Terwel et al. (arXiv:2503.19558, AT 2017gpv, never classified) and in ATel 10238 (Gaia17atz confirmed as a transient by imaging). VSX lists Gaia17bzm as a dwarf nova (MASTER OT J011146.67-810821.2) and AT 2016iuw as "dwarf nova or supernova"; Gaia filed both as candidate cataclysmic variables. Gaia''s automatic variable class is "SN", without a type, for 30 of the 47. Automatic guesses in the alert texts are given under Earlier work. SIMBAD was offline.'
reported_to: not yet
---

## Plain-language summary
Most supernovae fade within months. Some stay bright for a year or more because the blast hits gas that the star shed earlier, and hydrogen glows. Gaia's small spectra of thousands of short-lived sources became public in December 2026. They show what looks like this glow in 34 events for which we found no supernova type. Thirteen weaker cases are listed as leads; in 10 of those the spectrum alone fits metals about equally well.

## Method
We averaged each alert's Gaia spectra from 100 to 450 days after the alert. To pass, it needed a strong bump that fits H-alpha and had to be brighter than absolute magnitude -16.5 (about 300 million Suns) around day 200 or 300. 47 alerts pass. In blue and red light together, all of them fit hydrogen better than the metals of an old ordinary supernova, the 34 stronger ones clearly so (by more than 20 in chi-squared). That comparison only sorts them: the 34 are the subject of this page, the 13 others are leads.

## Results
For the 34, redshifts run from 0.02 to 0.09 and the brightest Gaia magnitudes from -17.7 to -20.3 (absolute); for the 13 leads from 0.07 to 0.17 and from -19.0 to -21.1. A second fit, with the bump's position left free, finds the same redshift within 0.01 in all 47, at 5.7 sigma or more. The one galaxy whose redshift disagrees lies 34 arcsec from its alert (Gaia18bbv) and is unrelated. So for 21 of the 34 no galaxy spectrum backs the redshift.

We applied the same rule to 139 typed alerts (not an independent test, see Limits). Twenty pass as clearly as the 34: 18 listed as type IIn or type Ia with gas, one type II (SN 2018gn) and one superluminous supernova (SN 2019fdr). None of the 31 of types Ia, Ib, Ic and IIb does. Two of them pass at the weaker grade: SN 2018evt, which does have gas around it, and SN 2016gxp, whose metal lines were misread as H-alpha.

- **AT 2016iuw (Gaia16cbt)**, listed as a candidate cataclysmic variable, is one of the leads. Its redshift of 0.154 rests on a single line. DECam saw it about 320 days after the alert, brightest in the band that holds that line (g 20.7, r 20.6, i 19.8, z 20.3).
- **Gaia17bzm** is listed as a dwarf nova. It faded smoothly for over 400 days, with a line at 686 nm, which fits hydrogen at redshift 0.046 and not a star in our Galaxy.
- **AT 2017gpv (Gaia17cfw)** lies in a galaxy at redshift 0.0355. Its line was strongest about 300 days after the alert and weaker again on days 464 to 484.

## Ruled out, or not
| Explanation | Check |
|---|---|
| Ordinary type II supernova | 1 of 31 typed ones passes (SN 2018gn, see below) |
| Metal lines of a nearby old supernova | for 10 of the 13 weaker ones the red spectrum alone cannot tell; for two stronger ones (Gaia18afr, Gaia18dcw) it favours hydrogen only mildly. But the 13 weaker ones had faded by only 0.9 to 1.9 magnitudes at days 150 to 250; of 57 typed Ia, Ib, Ic and IIb supernovae, only three had faded by less than 2.0. Hydrogen-poor superluminous supernovae can also fade slowly; we could measure only three (2.2 to 3.7 magnitudes), too few to exclude them |
| Steady light of the galaxy | none of the 47 sources has a Gaia detection more than 60 days before its alert; in 12 of 44 the line itself changes in strength |
| Black-hole flare or active nucleus | not ruled out for the 4 of the 34 at a galaxy's centre, nor for the 8 whose place we could not judge (leads: 3 and 5): SN 2018gn and SN 2019fdr pass, and both have been read as black-hole flares. SN 2018lkg passes too and is probably an active nucleus |

## Limits
- We wrote the rule after seeing the first 13 cases and some typed alerts, and added the test against metal lines after misreading one. By hand we dropped two alerts that passed and moved one to the weaker group. So the typed alerts are not an independent test: 30 of 139 pass at either grade, 27 of them listed or published as interacting or hydrogen-rich superluminous supernovae.
- Gaia's spectra are coarse: a sharp line is smeared to 8,000 to 10,000 km/s. They cannot separate type IIn, type Ia with gas around it, and superluminous type II.
- Late infrared brightening (15 to 18 of 47) does not decide it: dusty black-hole flares show it too.

## Earlier work
For six events the alert text gives a guess by Gaia's classifier GS-TEC (arXiv:1404.7150): type IIn for Gaia16aux, Gaia16apx and Gaia17bus, type II for one, type Ia for two. Majumdar et al. (arXiv:2612.10806) read H-alpha in Gaia's per-visit spectra of flares in galaxy centres, SN 2018gn among them. Terwel et al. (arXiv:2503.19558) on AT 2017gpv; Wang et al. (arXiv:2312.12015) on SN 2018gn; Reusch et al. (arXiv:2111.09390) on SN 2019fdr; J. Ludan's Skydex entry supernovae-that-were-something-else on SN 2018lkg.

## Corrections
- 2026-12-27: Title and claim now count the 34 stronger alerts and state only the bump that was measured; their cause is left open. The 13 weaker ones stay in the table as leads, and the counts on the page are now those of the 34. Before, the page called all 47 candidate interacting supernovae. The measurements are unchanged.
