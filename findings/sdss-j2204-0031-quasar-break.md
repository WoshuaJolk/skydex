---
id: sdss-j2204-0031-quasar-break
name: 'SDSS J2204+0031: the ultraviolet drop of a "mysterious" quasar was much shallower in 2021 than in 2010'
short_description: A "mysterious" quasar known for its missing ultraviolet light was twice as bright there in 2021 as in 2000
claim: 'SDSS J220445.27+003141.8 (z = 1.353) is one of the two "mysterious objects" of Hall et al. (2002) and a prototype of the 3000 Å break quasars. The step in its spectrum between 2250-2450 and 3150-3350 Å (rest frame) was 0.67 mag in 2000 (SDSS), 0.57 in 2010 (BOSS) and 0.17 in two DESI spectra of October 2021; the slope above the step did not change. From 1999-2000 to 2025 the quasar brightened by 1.0 mag in g, below the step, and by 0.1 mag in i, above it; g was already up by 0.2 mag in 2004. Of 48 quasars with broad magnesium absorption, 4 changed their step as much between SDSS and DESI spectra. The cause is open.'
claim_type: new behaviour of a known object
kind: quasar with a changing ultraviolet break
uat:
- Quasars
- Active galactic nuclei
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sdss-j2204-0031-quasar-break/figure.webp
  figure_caption: 'Top: spectra of 2000, 2010 and 2021, scaled to agree at 3150 to 3900 Å. Grey bands: the two ranges whose step is the break depth. Bottom left: brightness since 1999 in g and i (SDSS, Pan-STARRS, ZTF; the 2026 point is from ZTF alerts), and in the infrared W1 band against its mean (WISE). Bottom right: change of the g minus r colour in ZTF, this quasar (blue) and 268 others (grey).'
coords:
  ra_deg: 331.188632
  dec_deg: 0.528292
  epoch_mjd: null
identifiers:
- SDSS J220445.27+003141.8
- FBQS J2204+0031
- Gaia DR4 2680484931906216576
summary_rows:
- label: Depth of the break
  value: 0.67 mag (2000), 0.57 (2010), 0.17 (2021)
  dim: SDSS, BOSS, two DESI spectra
- label: g, below the break
  value: 1.0 mag brighter from 1999-2000 to 2025
  dim: SDSS and ZTF; unchanged in 2026 (ZTF alerts)
- label: i, above the break
  value: 0.1 mag brighter
  dim: same surveys
- label: Infrared W1, 2010 to 2024
  value: steady to 0.01 mag
  dim: scatter of 23 half-year means, WISE
- label: Change of g minus r, 2018-19 to 2024-25
  value: -0.33 mag
  dim: 268 comparison quasars changed by at most 0.30
reproduce:
  command: 'cd findings/code/sdss-j2204-0031-quasar-break/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/sdss-j2204-0031-quasar-break/README.md
    label: What each file is, the same quantities from four analyses, what was left out
  - path: findings/code/sdss-j2204-0031-quasar-break/measure.py
    label: Recomputes the quoted numbers
  - path: findings/code/sdss-j2204-0031-quasar-break/spectra.csv
    label: The five spectra in 5 Å steps
  - path: findings/code/sdss-j2204-0031-quasar-break/photometry.csv
    label: Brightness on every visit (SDSS, Pan-STARRS mean, DECam, ZTF and its alerts)
  - path: findings/code/sdss-j2204-0031-quasar-break/filter_offsets.csv
    label: Differences between the surveys' filters for this quasar
  - path: findings/code/sdss-j2204-0031-quasar-break/wise_w1.csv
    label: WISE exposures
  - path: findings/code/sdss-j2204-0031-quasar-break/field_stars.csv
    label: ZTF changes of stars nearby
  - path: findings/code/sdss-j2204-0031-quasar-break/comparison_light.csv
    label: ZTF changes of the comparison quasars
  - path: findings/code/sdss-j2204-0031-quasar-break/comparison_spectra.csv
    label: Spectral changes of the comparison quasars
  - path: findings/code/sdss-j2204-0031-quasar-break/numbers.json
    label: Output of measure.py
  - path: findings/code/sdss-j2204-0031-quasar-break/series.csv
    label: What the figure shows
  - path: findings/code/sdss-j2204-0031-quasar-break/extract.py
    label: How the tables were made (needs the raw data)
  - path: findings/code/sdss-j2204-0031-quasar-break/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. Raw spectra and light curves are not attached.
credit:
  observed_by: SDSS (with BOSS and eBOSS); DESI; ZTF; Pan-STARRS1; DECam; WISE and NEOWISE
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The quasar: Becker et al. (2001). Its break: Hall et al. (2002). Its change from 2000 to 2010: Meusinger et al. (2016). ZTF had flagged it as variable since 2020.'
data:
  survey: SDSS; DESI; ZTF; Pan-STARRS; DECam; WISE
  release: 'SDSS DR17 (spectra 0373-51788-0384, 4199-55481-0687, 9145-58041-0907 and all imaging runs); DESI DR1 (target 39627802361732273); ZTF light curves 2018 to 2025 and alerts to December 2026 (ZTF20aboprrv, ZTF26acbmpif); Pan-STARRS1 DR1 mean magnitudes; NOIRLab Source Catalog single exposures; AllWISE and NEOWISE single exposures'
  usage_rules: 'Public data. SDSS, SDSS-II, SDSS-III and SDSS-IV (www.sdss.org), Data Release 17. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), DR1 (CC BY 4.0): DESI Collaboration et al. 2026, AJ 171, 285; the spectra were averaged in steps of 5 Å. Spectra read through SPARCL at NSF NOIRLab. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves read through the SNAD mirror (Malanchev et al. 2023), alerts through ALeRCE (Förster et al. 2021). Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016. DECam: Flaugher et al. 2015; NOIRLab Source Catalog: Nidever et al. 2021. WISE and NEOWISE: Wright et al. 2010, Mainzer et al. 2014; via the NASA/IPAC Infrared Science Archive. Comparison quasars: Lyke et al. 2020 (SDSS DR16Q) and Gibson et al. 2009, through VizieR (CDS). Filter curves: SVO Filter Profile Service (Rodrigo et al. 2012; Rodrigo & Solano 2020).'
known_check:
  date: '2026-12-29'
  sources:
  - Skydex entries (texts of 2026-12-29) and pull requests, by name, Gaia number, position and topic
  - NASA ADS full text under a dozen spellings of the name; ADS, arXiv and OpenAlex by topic
  - A local Zenodo index, local copies of 22 public result archives, and GitHub code search, by name and Gaia number
  - VizieR journal tables, NED, ZTF alerts at ALeRCE and the public copy of the Transient Name Server list at Fink (2026-12-28 and 29), by position
  result: 'We found no report that the break of this quasar changed after 2010. Becker et al. (2001) listed it as a BL Lac object. Meusinger et al. (2011) found that it varied less than most quasars in SDSS images of 1998 to 2005. Meusinger et al. (2016) compared the spectra of 2000 and 2010 and saw ordinary quasar variability. Zhou et al. (2022) used the spectrum of 2010 and describe no change over time. Meusinger (2025) lists the quasar again as a 3000 Å break quasar, without a comparison of epochs. Trump et al. (2006) list it as an uncertain case of broad absorption in the 2000 spectrum; Allen et al. (2011) found none in magnesium or aluminium. ZTF alerts have flagged it since July 2020 (ZTF20aboprrv), and automatic ZTF catalogues (Sánchez-Sáez et al. 2023, Arévalo et al. 2026) list it as a variable nucleus or blazar, without describing the change. Zaharieva et al. (2025) list it among quasars that varied in the near infrared between 2MASS (1997-2001) and VHS (2009-2017). It is not in the Transient Name Server list. SIMBAD: not checked.'
reported_to: not yet
---

## Plain-language summary
This quasar was called "mysterious" in 2002 because its light drops steeply in the ultraviolet. By 2021 part of the missing light had appeared, while its redder light had barely changed. What caused it is not known.

## Earlier work
[Becker et al. (2001)](https://ui.adsabs.harvard.edu/abs/2001ApJS..135..227B) listed this quasar and its twin SDSS J0105-0033 as BL Lac objects. [Hall et al. (2002)](https://ui.adsabs.harvard.edu/abs/2002ApJS..141..267H) described the steep drop in both spectra and called the two "mysterious". [Meusinger et al. (2016)](https://ui.adsabs.harvard.edu/abs/2016A%26A...587A..83M) describe the two as prototypes of the "3000 Å break quasars". They compared spectra of 2000 and 2010: this quasar showed ordinary variability, the twin perhaps changing absorption. In SDSS images of 1998 to 2005 this quasar had varied less than most ([Meusinger et al. 2011](https://ui.adsabs.harvard.edu/abs/2011A%26A...525A..37M)). In another member, FBQS J1055+3124, the light below 2800 Å became weaker ([Zhang et al. 2015](https://ui.adsabs.harvard.edu/abs/2015ApJ...803...58Z)). From the 2010 spectrum and a near-infrared one of 2013, [Zhou et al. (2022)](https://ui.adsabs.harvard.edu/abs/2022ApJ...941..111Z) found this quasar reddened, with an extinction curve steeper than the Milky Way's average. We add what happened here after 2010.

## Method
Break depth is the step, in magnitudes, between 2250-2450 and 3150-3350 Å in the quasar's rest frame. Magnitudes from the different surveys were converted to Pan-STARRS filters with the quasar's own spectra. Other ways of converting move the 1.0 mag in g by about 0.1. Four AI agents measured the main numbers, one without being told the result.

## Results
- **Spectra:** the break depth fell from 0.67 mag (2000) and 0.57 (2010) to 0.17 (2021). At 1700-2500 Å there was about twice as much light in 2021 as in 2000, at 3150-3900 Å less than 10% more.
- **Light curve:** g was 0.2 mag above its level of 1999-2000 in 2004 and 0.1 mag above it in 2010-14. It rose in every ZTF season from 2018 to 2025, to 1.0 mag above it, and stayed there in 2026.
- **Not back to normal:** at 2350 Å the quasar had 34% of the light of an ordinary quasar in 2000 and 54% in 2021 (scaled at 3250 Å).
- **Comparison:** none of 268 quasars of similar redshift changed its g minus r colour as much from 2018-19 to 2024-25 (largest 0.30 mag, here 0.33). In a second, overlapping set of 207 with SDSS and DESI spectra, two changed their break depth more. Both have broad magnesium absorption. Of 48 such quasars (Gibson et al. 2009), 4 changed as much, these two included.

## What does not explain it alone
| Idea | Evidence |
|---|---|
| Calibration error | Spectra and images agree; four stars nearby stayed within 0.013 mag in ZTF |
| An even screen of dust (Small Magellanic Cloud or Milky Way type) thinning out | i would have risen by 0.6 mag, not 0.1 |
| Ordinary flicker | Other quasars changed about 0.8 times as much in i as in g. Here i rose 0.01 mag while g rose 0.46 (2018-19 to 2024-25) |

## Limits
- Between SDSS and DESI spectra, 95% of ordinary quasars changed their break depth by less than about 0.17 mag, through flicker and calibration together. The step from 0.67 (2000) to 0.57 (2010) is within that range; the later change is not.
- Weaker absorption by gas, patchy or unusual dust, or a change of the source all remain possible.
- We picked the quasar because it had brightened, so this does not show how common such changes are.
- A 2017 SDSS spectrum gives 0.48 but disagrees with ZTF colours by 0.2 mag. We left it out.
- The last spectrum we found is from 2021, and g has risen by another 0.2 mag since. A new spectrum would show how far the break has filled in.
