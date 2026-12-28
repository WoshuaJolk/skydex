---
id: gaia16azv
name: 'Gaia16azv, a faint red source that appeared in 2016, shows calcium gas moving at thousands of km/s'
short_description: Gaia's spectra of this faint red source show calcium gas coming toward us at 3,000 to 9,000 km/s; its type is open
claim: "In the first week of Gaia16azv = AT 2016exz, an alert of August 2016 with no type in the lists we searched, Gaia's per-visit spectra show calcium absorption shifted to the blue by several thousand km/s (3,000 to 9,000, depending on the model). The source is projected on the outer disc of UGCA 127, 8.5 to 10 Mpc away. Of 167 Gaia alerts with enough visits that are typed as supernovae, novae, cataclysmic variables or tidal disruptions, SN 2018hna, a hydrogen-rich (type II) supernova that rose slowly like SN 1987A, matches the light curve best by far, and its Gaia spectra fit too when dimmed by 4.75 magnitudes of dust (A_V). A SkyMapper image of 31 October 2016 also shows the source. Hydrogen is not seen securely, and the first-week spectra fit type Ic supernovae as well, so the type stays open."
claim_type: 'measurement: archival spectra and light curve of a known transient, type open'
status: candidate
kind: untyped transient with fast calcium gas
uat:
- Supernovae
- Core-collapse supernovae
- Transient sources
- Interstellar dust extinction
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/gaia16azv/figure.webp
  figure_caption: 'Top left: the place in UGCA 127 before the event (Pan-STARRS1, through CDS hips2fits), and three SkyMapper z-band images, lightly smoothed. Top right: Gaia brightness; SN 2018hna is moved by 17 days and dimmed by 3.6 mag in G and 3.0 in RP. Bottom: averaged Gaia spectra around the calcium lines; SN 2018hna (days 31, 83 and 126) is behind A_V 4.75. Shading: 1 sigma.'
coords:
  ra_deg: 95.20962
  dec_deg: -8.49844
  epoch_mjd: 57602.88
identifiers:
- Gaia16azv
- AT 2016exz
- Gaia DR4 3006475634029886208
summary_rows:
- label: Calcium absorption, first week
  value: blue-shifted by 3,000 to 9,000 km/s
  dim: about 8,000 if the gas absorbs only the smooth light, about 4,000 if it absorbs the calcium glow too
- label: Best match among typed Gaia alerts
  value: SN 2018hna (type II, slow rise)
  dim: light-curve misfit (chi2) 22 for 18 points; next best of 167 exploding or erupting alerts 74
- label: Fading from day 102 to day 255
  value: 0.97 ± 0.04 mag per 100 days in G, 0.79 ± 0.05 in RP
  dim: radioactive cobalt-56, which lights old supernovae, fades by 0.98
- label: Dust (A_V)
  value: about 4 to 7 mag
  dim: 2.2 to 2.6 of it in our own Galaxy
- label: Second telescope, day 90
  value: SkyMapper z = 17.0 ± 0.1 (noise only)
  dim: nothing there in March 2015 (z > 19.0) and December 2019 (z > 19.7)
- label: Infrared on day 221
  value: extra light at W2 12.8, W1-W2 2.0 to 2.3
  dim: WISE; back to normal by September 2019
reproduce:
  command: 'cd findings/code/gaia16azv/ && uv run --with numpy,scipy python measure.py'
  files:
  - path: findings/code/gaia16azv/README.md
    label: What each file is, the second check, and the fits not rebuilt here
  - path: findings/code/gaia16azv/measure.py
    label: Recomputes the quoted numbers
  - path: findings/code/gaia16azv/speed_check.py
    label: Speed of the gas with a second absorption model
  - path: findings/code/gaia16azv/gaia_photometry.csv
    label: Gaia brightness, 12 visits
  - path: findings/code/gaia16azv/gaia_spectra.csv
    label: Gaia spectra, 12 visits
  - path: findings/code/gaia16azv/rp_pixels.csv
    label: Wavelength and response of the RP pixels
  - path: findings/code/gaia16azv/rp_response.csv
    label: Instrument model for RP
  - path: findings/code/gaia16azv/wise.csv
    label: WISE infrared brightness, 2010 to 2020
  - path: findings/code/gaia16azv/skymapper.csv
    label: SkyMapper brightness at the place, 2015 to 2019
  - path: findings/code/gaia16azv/skymapper_cutouts.csv
    label: SkyMapper pixels around the place
  - path: findings/code/gaia16azv/skymapper.py
    label: Makes the two SkyMapper tables from the public images
  - path: findings/code/gaia16azv/calcium_test_all_alerts.csv
    label: The calcium test on 847 Gaia alerts
  - path: findings/code/gaia16azv/template_fits.csv
    label: Fits of 60 supernova templates
  - path: findings/code/gaia16azv/sn2018hna_photometry.csv
    label: Gaia brightness of SN 2018hna
  - path: findings/code/gaia16azv/comparison_spectra.csv
    label: Gaia spectra of SN 2018hna and five other alerts
  - path: findings/code/gaia16azv/typed_alerts_match.csv
    label: Light-curve test on 167 alerts typed as explosions or eruptions
  - path: findings/code/gaia16azv/first_week_match.csv
    label: First-week spectra against 269 spectra of typed alerts
  - path: findings/code/gaia16azv/spectra_for_figure.csv
    label: Averaged spectra in the figure
  - path: findings/code/gaia16azv/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ESA Gaia (DPAC and the Gaia Photometric Science Alerts team, who found the event); SkyMapper; NASA WISE and NEOWISE; Pan-STARRS1; DECam
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Gaia Photometric Science Alerts (triggered on 2 August 2016, published on 12 August; discovery report by A. Delgado et al.). The fast calcium gas was found, and the event compared with supernovae, by Haden Wasserbaech, working with Claude AI agents.
data:
  survey: Gaia DR4; SkyMapper; WISE; Pan-STARRS1; DECam
  release: Gaia DR4 epoch photometry, per-visit BP/RP spectra and science alerts; SkyMapper DR4 images; unWISE Time-Domain Catalog (2010 to 2020); Pan-STARRS1 DR1 picture and catalogue; NOIRLab Source Catalog DR2
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required), and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). SkyMapper Southern Survey DR4: Onken et al. 2024. WISE and NEOWISE: NASA/JPL-Caltech and UCLA; unWISE Time-Domain Catalog, Meisner et al. 2023, doi 10.26131/IRSA580, through the NASA/IPAC Infrared Science Archive. Pan-STARRS1: Chambers et al. 2016; picture through hips2fits, CDS, Strasbourg; catalogue (II/349) through VizieR. NOIRLab Source Catalog DR2: Nidever et al. 2021, through Astro Data Lab, NSF NOIRLab. Templates: Vincenzi et al. 2019 (arXiv:1908.05228) and Hsiao et al. 2007 through sncosmo (Barbary et al. 2016). GaiaXPy (Gaia DPAC). Distances: Updated Nearby Galaxy Catalog (Karachentsev et al. 2013) and Cosmicflows-4 (Tully et al. 2023).'
known_check:
  date: '2026-12-27'
  sources:
  - Gaia's alert page (class unknown, comment "candidate red transient in outskirts of UGCA 127")
  - Transient Name Server through the Fink broker (AT 2016exz, no type, no redshift)
  - D. Bishop's Latest Supernovae list of 2016 (type "unk")
  - ADS full text by both names, the Gaia number and the galaxy; arXiv; INSPIRE full text and a web search (26 December)
  - Skydex (2,712 entries by name, number and position; pull requests), GitHub code, a local index of Zenodo records
  - AAVSO VSX and the automatic variable-star classes of Gaia DR3, through VizieR; ALeRCE (no ZTF alert within 15 arcsec)
  result: 'No supernova type found under either name. ADS finds only the discovery report of 2016 (2016TNSTR.555....1D). VSX lists the source as an irregular variable (type L), and an automatic class in Gaia DR3 calls it a long-period variable star (score 0.46). Neither fits a source that Gaia saw for 255 days only, with the calcium lines shown here. SIMBAD was offline and is not checked.'
reported_to: not yet
---

## Plain-language summary
In August 2016 the Gaia satellite reported a faint red source in the outskirts of the galaxy UGCA 127, about 30 million light-years away. We found no type for it and no paper on it. Gaia's small spectra, public since December 2026, show calcium gas rushing toward us at thousands of kilometres per second. Of what we tested, an exploded star dimmed by dust fits best, but its type is open.

## Method
We compared Gaia's brightness and spectra from 12 visits (days 0 to 255) with typed Gaia alerts and supernova templates, dimmed by dust. Two more AI agents repeated the work with their own code, one without knowing our result. Both found that a slowly rising supernova behind dust fits best.

## Results
**Calcium.** The five spectra of the first week together lose 0.29 ± 0.04 of the light on the blue side of the calcium lines near 855 nm. The calcium glow stays to day 255.

**Light curve.** In red light (RP) it brightened by 0.9 mag from day 7 to 49 and dropped by 0.85 from day 81 to 102. SN 2018hna, shifted and dimmed, matches all 12 visits within 0.08 mag in G and 0.24 in RP. Behind A_V 4.75 its spectra fit on five dates (chi2, a measure of misfit, 481 for 350 pixels).

**Second telescope.** SkyMapper shows a source 0.2 arcsec from Gaia's position on 31 October 2016, ten times above the noise.

**Type.** By itself the calcium points away from type II: 6 of 15 alerts of type Ic, which lack hydrogen, pass our calcium test, but none of 54 of type II (SN 2018hna just misses). Two type Ic spectra also fit the first week as well (chi2 181 and 184) as SN 2018hna does (200). The slow light curve favours type II, but only 13 hydrogen-poor core-collapse supernovae could take that test. A slow type Ic like SN 2011bm is less likely, not excluded.

## Ruled out
| Explanation | Check |
|---|---|
| Merging stars (red nova) | first-week spectra: AT 2018bwo and AT 2017jfs behind dust fit worse (chi2 303 or more; SN 2018hna 200) |
| Other slow eruption | gas up to 1,000 km/s fits the calcium worse (chi2 378 against 262) |
| Variable or young star | the fast gas; fainter by at least 1.9 mag in 2015 and 2.7 mag in 2019 (SkyMapper); best light curve among 38 typed quasars, young stars and other variables: chi2 53 (SN 2018hna 22) |
| Nova, cataclysmic variable, quasar, tidal disruption | none of 61 passes the calcium test |
| Normal type Ia supernova | the best of 31 misses the light curve (chi2 190; SN 2018hna 22) |
| Supernova far behind the galaxy | SN 2018hna's spectra fit at redshift 0 to 0.002 (chi2 461 and 481), worse at 0.01 (607) and 0.03 (1,119) |

## Limits
- Gaia's spectra are coarse: a sharp line is smeared over about 11,000 km/s, so the speed depends on the model. If the gas absorbs the calcium glow too, it is about 4,000 km/s (3,000 to 8,000), and slow gas still fits worse (chi2 317 against 244). Slow gas would fit only if gas could absorb more light than there is behind it.
- Hydrogen's red line falls where Gaia's two spectra meet.
- Gaps of up to 53 days in SN 2018hna's Gaia light curve are bridged by straight lines.
- Faint light lies at the place before (Pan-STARRS y 20.1, WISE W1 14.96) and after (DECam i 22.1, 2019), probably a patch of the galaxy's arm.
- Both distances rest on the Tully-Fisher relation and are uncertain by about 20%. The red peak was about absolute magnitude -15.5 to -17.7.
- ATLAS data are not checked yet.

## Earlier work
SN 2018hna: Singh et al. (arXiv:1908.07807). Red novae: Blagorodnova et al. (arXiv:2102.05662), Pastorello et al. (arXiv:1906.00811). Templates: Vincenzi et al. (arXiv:1908.05228). Dust in our Galaxy: Schlegel et al. 1998, Schlafly and Finkbeiner 2011.

## Corrections
- 2026-12-27: The title, short description and claim now lead with the measured calcium gas; before, they called the event very probably a supernova. A supernova behind dust still fits best of what we tested; the text says so, and the claim now gives only the match with other Gaia alerts. The measurements are unchanged.
