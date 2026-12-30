---
id: stars-at-the-hearts-of-nebulae
name: "Four stars at the hearts of nebulae: Hen 2-70 faded by 2.5 magnitudes, UVQS J184722.00-412632.5 sits in a tiny dense gas knot, PPA J1809-3233 and V886 Her change slowly"
batch_count: 4
short_description: "DECam and WISE independently detected a deep fading of the red star amid nebula Hen 2-70; three more stars follow"
claim: "DECam and WISE independently detected the fading of the red star amid the planetary nebula Hen 2-70, by 2.5 mag in red light (i) and at least 1.3 mag at 3.4 µm between 2017 and January 2024. UVQS J184722.00-412632.5 sits in a tiny knot of very dense gas (du Pont, SPHEREx), PPA J1809-3233 brightens by 0.035 to 0.038 mag per year (Gaia, DECam), and V886 Her, long known to fade, was brightest around 1930 (Harvard plates)."
claim_type: characterization
kind: central stars of planetary nebulae and related stars
uat:
  - Planetary nebulae nuclei
  - Planetary nebulae
  - Post-asymptotic giant branch stars
  - Stellar evolution
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/stars-at-the-hearts-of-nebulae/figure.webp"
  figure_caption: "Top: brightness of the red star in Hen 2-70 (down is fainter) and three DECam pictures, scaled to its steady neighbours. Middle: UVQS J184722.00-412632.5, lines of very dense gas, and the light of warm dust from 2 µm onward. Bottom left: PPA J1809-3233; the line is fitted to Gaia alone, DECam is shifted by one constant. Bottom right: V886 Her in blue light; the plates end in 1989. Bars are 1 standard error."
coords:
  ra_deg: 173.79564
  dec_deg: -60.28361
  epoch_mjd: null
identifiers:
  - "Hen 2-70"
  - "PN G293.6+01.2"
  - "Gaia DR4 5335879596943573888"
  - "Gaia DR3 5335879596943573888"
  - "2MASS J11351095-6017010"
  - "UVQS J184722.00-412632.5"
  - "Gaia DR4 6716400141576817664"
  - "Gaia DR3 6716400141576817664"
  - "2MASS J18472199-4126323"
  - "TIC 253701744"
  - "PPA J1809-3233"
  - "PN G359.4-06.3"
  - "Gaia DR4 4042752973769893504"
  - "Gaia DR3 4042752973769893504"
  - "TIC 1566152459"
  - "V886 Her"
  - "HD 341617"
  - "IRAS 18062+2410"
  - "Gaia DR4 4579182637944779264"
  - "Gaia DR3 4579182637944779264"
  - "TIC 320935848"
summary_rows:
  - label: Hen 2-70
    value: "2.5 mag fainter in i"
    dim: "steady to 2017, faintest January 2024; 1.3 mag at 3.4 µm"
  - label: UVQS J1847
    value: "2 to 10 million electrons per cm³"
    dim: "gas knot 10 to 30 au in radius around a hot star; warm dust"
  - label: PPA J1809-3233
    value: "+0.035 ± 0.002 mag per year"
    dim: "Gaia; DECam 0.038 ± 0.001, 2015 to 2024"
  - label: V886 Her
    value: "brightest around 1930"
    dim: "blue 10.08, 9.92, then 11.77 in 2006"
  - label: Causes
    value: "likely, not proven"
    dim: "no spectra yet of Hen 2-70 and PPA J1809-3233"
reproduce:
  command: "python3 findings/code/stars-at-the-hearts-of-nebulae/verify.py"
  files:
    - path: findings/code/stars-at-the-hearts-of-nebulae/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/stars-at-the-hearts-of-nebulae/stars.csv
      label: "The four stars: positions, names, what was seen by which telescope"
    - path: findings/code/stars-at-the-hearts-of-nebulae/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/stars-at-the-hearts-of-nebulae/results.json
      label: "Numbers that verify.py does not recompute"
    - path: findings/code/stars-at-the-hearts-of-nebulae/hen270_decam_i.csv
      label: "Hen 2-70: brightness in 17 DECam images"
    - path: findings/code/stars-at-the-hearts-of-nebulae/hen270_wise.csv
      label: "Hen 2-70: WISE, means of each visit"
    - path: findings/code/stars-at-the-hearts-of-nebulae/hen270_gaia.csv
      label: "Hen 2-70: Gaia DR4 light curve"
    - path: findings/code/stars-at-the-hearts-of-nebulae/uvqs1847_dupont_spectrum.csv
      label: "UVQS J1847: du Pont spectrum of 7 August 2014"
    - path: findings/code/stars-at-the-hearts-of-nebulae/uvqs1847_gaia_lowres.csv
      label: "UVQS J1847: Gaia low-resolution spectrum (flux scale)"
    - path: findings/code/stars-at-the-hearts-of-nebulae/uvqs1847_spherex.csv
      label: "UVQS J1847: SPHEREx brightness, 0.75 to 5 µm"
    - path: findings/code/stars-at-the-hearts-of-nebulae/uvqs1847_photometry.csv
      label: "UVQS J1847: brightness from GALEX to WISE"
    - path: findings/code/stars-at-the-hearts-of-nebulae/ppa1809_gaia.csv
      label: "PPA J1809-3233: Gaia DR4 light curve"
    - path: findings/code/stars-at-the-hearts-of-nebulae/ppa1809_decam_r.csv
      label: "PPA J1809-3233: brightness in 14 DECam images"
    - path: findings/code/stars-at-the-hearts-of-nebulae/ppa1809_decam_comparison_slopes.csv
      label: "PPA J1809-3233: slopes of 536 comparison stars"
    - path: findings/code/stars-at-the-hearts-of-nebulae/v886her_plates.csv
      label: "V886 Her: Harvard plates, blue"
    - path: findings/code/stars-at-the-hearts-of-nebulae/v886her_control_stars.csv
      label: "V886 Her: the same changes in control stars, camera by camera"
    - path: findings/code/stars-at-the-hearts-of-nebulae/v886her_other_telescopes.csv
      label: "V886 Her: Tycho, published photoelectric photometry, APASS"
    - path: findings/code/stars-at-the-hearts-of-nebulae/decam_photometry.py
      label: "From the DECam images to the brightness"
    - path: findings/code/stars-at-the-hearts-of-nebulae/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/stars-at-the-hearts-of-nebulae/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "DECam images (NOIRLab Astro Data Archive); WISE and NEOWISE (IRSA); Gaia DR3 and DR4 (ESA); UVQS spectrum (MAST); SPHEREx QR3 images (IRSA); GALEX, SkyMapper DR4; DASCH DR7 plate photometry (Harvard); Tycho-2, APASS DR9 and J/PAZh/33/679 (VizieR)"
credit:
  observed_by: "DECam; WISE; Gaia; du Pont telescope (UVQS); SPHEREx; Harvard College Observatory plates (DASCH); Tycho; APASS; photoelectric photometry of V886 Her by Arkhipova et al. (2007)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images, spectra and light curves"
  found_by: "The nebulae and stars were known; the changes and the dense knot: Josh Ludan, with AI agents (Claude). Fading and heating of V886 Her: Arkhipova et al. (1996, 1999, 2007)"
data:
  survey: "DECam; WISE; Gaia; SPHEREx; UVQS; DASCH"
  release: "Gaia DR4; NEOWISE 2024; SPHEREx QR3; DASCH DR7; UVQS DR1"
  usage_rules: "Public data. Cite ESA/Gaia/DPAC, NASA/IPAC (WISE, SPHEREx), NOIRLab and the DECam programs, MAST and UVQS (arXiv:1602.06255), DASCH (Harvard), Arkhipova et al. 2007 (VizieR J/PAZh/33/679)"
known_check:
  date: "2026-12-25"
  sources: ["SIMBAD (UVQS J1847, PPA J1809-3233, V886 Her; Hen 2-70 not checked)", "VizieR by position", "VSX (copy of 18 October 2026)", "HASH (VizieR V/163)", "Gaia DR4 variability tables", "NASA ADS full text (all four; Hen 2-70 by its number)", "arXiv", "TNS (stored yearly lists 2000 to 2026)", "Skydex"]
  result: "Hen 2-70: VSX has the star as irregular (G 15.59 to 15.79), Gaia DR4 as long-period variable, and arXiv:2302.08008 as variable; no fading is reported, and NASA ADS has only catalogues under its number. UVQS J1847: a Galactic object in arXiv:1602.06255 and an H-alpha emitter in arXiv:2606.21420, not in the nebula catalogue HASH; NASA ADS has no paper naming it. PPA J1809-3233: the Skydex entry gaia-dr4-ztf-pn-binary-central-stars lists it with a Gaia-only period of 0.0833 days, not claimed there, and no trend; we give no period. V886 Her: change of type, fading and heating are published (Astronomy Letters 22, 470; 25, 25; 33, 604, read as abstracts and catalogue only; the first has the star almost 1.5 mag brighter on Moscow plates of the first half of the century); VSX gives 10.0 to 11.5 photographic. A meeting abstract (2026asi..confP..44D) announces plate light curves of 226 such stars and names none. No transient report lies within 15 arcmin of any of the four. Full log: findings/code/stars-at-the-hearts-of-nebulae/searches.json."
reported_to: "not yet"
---

## Plain-language summary

When a star like the Sun dies, it sheds its outer layers, and its hot core makes them glow for some ten thousand years as a planetary nebula. We looked at four stars at the hearts of such nebulae or of similar glowing gas: one faded to a tenth of its light within six years, one sits in a gas knot no larger than our planetary system, and two change slowly but steadily.

## Introduction

In this short stage a star can change within a human lifetime, but few have been followed for long. ZTF found eleven central stars that vary over months to years (Bhattacharjee et al., arXiv:2502.18651). Dutta (2026) announced century-long plate light curves of 226 stars like V886 Her, 20 of them with trends, without naming any.

## Methods

We compared the central stars of 3,070 catalogued nebulae in Gaia DR3 and DR4, then measured public DECam images against hundreds of neighbouring stars. UVQS J1847 comes from a search of hot stars for warm dust and nebular lines, V886 Her from the plate light curves of DASCH.

## Results

| Star (RA, Dec) | What was seen | Size | Telescopes |
|---|---|---|---|
| Hen 2-70 (173.79564, −60.28361) | faded from 2018, faintest January 2024, partly back | 2.5 mag in i, at least 1.3 mag at 3.4 µm | DECam; WISE; Gaia |
| UVQS J1847 (281.84169, −41.44237) | knot of very dense gas, warm dust | 2 to 10 million electrons per cm³ | du Pont; SPHEREx |
| PPA J1809-3233 (272.47010, −32.56234) | brightens steadily, 2014 to 2024 | 0.035 ± 0.002 (G) and 0.038 ± 0.001 (r) mag per year | Gaia; DECam |
| V886 Her (272.08366, +24.17865) | brightest 1925 to 1934, fading since | blue 10.08 (1900-05), 9.92 (1920-37), 11.77 (2006) | Harvard plates; Tycho, photoelectric |

**Hen 2-70.** The red star was steady to 0.02 mag until 2017. In January 2024 it had lost half as many magnitudes at 3.4 µm as in i; interstellar dust would give about a tenth. This points to large grains or an opaque body, such as a disc, in front of it. By June 2025 it had regained 0.4 mag.

**UVQS J1847.** The star is hot (40,000 K or more), about 6 kpc away and hundreds of times as luminous as the Sun. Its oxygen lines, (4959+5007)/4363 = 6.2, need very dense gas; the knot is about 10 to 30 au in radius. SPHEREx saw its helium and hydrogen lines in 2026. Gas leaving at 20 km/s would outgrow this size within ten years, yet the lines were there in 2014: something probably holds or feeds the knot. EGB 6 (arXiv:1305.0583) and Abell 57 (arXiv:2405.11087) have such knots, inside large old nebulae; broad-band images show none here.

**PPA J1809-3233.** Both telescopes agree. Of 536 comparison stars in the DECam images none brightens as fast (51 seem to fade so). The cause is open.

**V886 Her.** Known: its change from type A5 to B, its fading, almost 1.5 mag on Moscow plates (Arkhipova et al. 1996), and the cause, heating at constant luminosity (1999, 2007). We add the turning point such heating predicts: two Harvard cameras each show it brightening by about 0.2 mag up to 1922-37, then fading. The rise is on Harvard plates alone.

## Discussion

**Limits.** A red giant cannot light a nebula: the star in Hen 2-70 is a companion of the hidden hot core or an unrelated giant with its own dust, about 2 arcsec from the nebula's centre of symmetry. Among 3,070 nebulae 10 to 20 such chance pairs are expected, but about 0.1 with a star varying this strongly. The density in UVQS J1847 rests on one spectrum; a very young planetary nebula or a symbiotic star is possible. The nebula of PPA J1809-3233 is classed only as likely.

**What would settle it:** a spectrum of Hen 2-70, to compare the nebula's velocity with the star's 67 ± 6 km/s (Gaia) and to show what covers it.
