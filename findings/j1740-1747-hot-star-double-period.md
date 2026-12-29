---
id: j1740-1747-hot-star-double-period
name: 'J1740-1747: a hot star with a 4.45-hour cycle, listed as a 2.22-hour pulsator'
short_description: 'Listed as a pulsating star, it is far too hot for that type, and its true cycle is twice as long: 4.45 hours'
claim: 'J1740-1747 (Gaia DR4 4123319138591415808, G 14.5), catalogued as a 2.22-hour delta Scuti or plain sine variable, repeats every 4.4496 hours. Its two dips per cycle differ by 18.9 ± 1.1 thousandths of a magnitude (mmag), and the same one is deeper in six light curves and throughout 2014 to 2026. Gaia''s spectrum shows a star of about 17,000 to 21,000 K, too hot for the delta Scuti type. The cause of the wave is not proven: no velocities are public. ESO programme 117.29X8.001 (T. Kupfer and others) observed the star before us; its spectra are still private.'
claim_type: reclassification of a known variable star
kind: hot variable star, possibly stretched by an unseen companion
uat:
- Short period variable stars
- Ellipsoidal variable stars
- Subdwarf stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/j1740-1747-hot-star-double-period/figure.webp
  figure_caption: 'Left: brightness over the 4.45-hour cycle, Gaia (top) and three other surveys scaled to Gaia''s wave (bottom, with the same Gaia curve). Right: dip difference by survey; the star against pulsators.'
coords:
  ra_deg: 265.127899
  dec_deg: -17.796701
  epoch_mjd: null
identifiers:
- Gaia DR4 4123319138591415808
- ATO J265.1278-17.7966
- ASASSN-V J174030.64-174748.1
summary_rows:
- label: Cycle
  value: 4.4496 hours (0.1854003 days)
  dim: listed before as 2.22 hours
- label: Deeper minus shallower dip
  value: 18.9 ± 1.1 mmag
  dim: six light curves scaled to Gaia G, 2014 to 2026
- label: Temperature
  value: about 17,000 to 21,000 K
  dim: Balmer jump in Gaia's spectrum
reproduce:
  command: 'cd findings/code/j1740-1747-hot-star-double-period/ && uv run --with numpy python measure.py && uv run --with numpy python model.py && uv run --with numpy,matplotlib,pillow python make_figure.py'
  files:
  - path: findings/code/j1740-1747-hot-star-double-period/README.md
    label: What each file is, the method, and how separate analyses compare
  - path: findings/code/j1740-1747-hot-star-double-period/measure.py
    label: Every measured number (20 seconds)
  - path: findings/code/j1740-1747-hot-star-double-period/model.py
    label: Radius, shape and heating models (two minutes)
  - path: findings/code/j1740-1747-hot-star-double-period/make_figure.py
    label: Draws the figure
  - path: findings/code/j1740-1747-hot-star-double-period/numbers.json
    label: Measured numbers
  - path: findings/code/j1740-1747-hot-star-double-period/model.json
    label: Model numbers
  - path: findings/code/j1740-1747-hot-star-double-period/light_curves.csv
    label: Gaia, ZTF and ASAS-SN light curves
  - path: findings/code/j1740-1747-hot-star-double-period/tess_s92.csv
    label: TESS light curve
  - path: findings/code/j1740-1747-hot-star-double-period/control_stars.csv
    label: Results for the comparison stars
  - path: findings/code/j1740-1747-hot-star-double-period/pulsators.csv
    label: The 69 pulsators
  - path: findings/code/j1740-1747-hot-star-double-period/pulsators_gaia.csv
    label: Their Gaia photometry
  - path: findings/code/j1740-1747-hot-star-double-period/spectra.csv
    label: Gaia low-resolution spectra used
  - path: findings/code/j1740-1747-hot-star-double-period/model_ir_flux.csv
    label: Model surface brightness in the infrared
  repo: null
  data_inputs: Public Gaia, ZTF, ASAS-SN and TESS data, attached as small tables. The TESS images are not attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ASAS-SN; NASA TESS; 2MASS; VISTA VHS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents, in an automated search of Gaia DR4 light curves. The star was known before: as a variable (ATLAS, Heinze et al. 2018; ASAS-SN, Jayasinghe et al. 2019; Wang et al. 2023), as a hot subdwarf candidate (Geier et al. 2019), and as a target of ESO programme 117.29X8.001 (T. Kupfer and others, May 2026).'
data:
  survey: Gaia DR3 and DR4; ZTF; ASAS-SN; TESS; 2MASS; VHS
  release: Gaia DR4 epoch photometry and Gaia DR3 mean spectra; ZTF public light curves (through the SNAD database); ASAS-SN Sky Patrol V3, release 85548276addd484b; TESS full-frame images, sector 92
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required); some tables read from the copy at gaia.aip.de. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; NASA/IPAC Infrared Science Archive (doi:10.26131/IRSA598). ASAS-SN: Sky Patrol V3 (Shappee et al., in prep.), Kochanek et al. 2017, Shappee et al. 2014; supported by the Gordon and Betty Moore Foundation (GBMF5490, GBMF10501), the Alfred P. Sloan Foundation (G-2021-14192, G-2026-79678) and the U.S. National Science Foundation (AST-2407205). TESS: data collected by the TESS mission (Ricker et al. 2015), funded by the NASA Explorer Program, archived at MAST (STScI), read from its public copy on Amazon Web Services. 2MASS: Skrutskie et al. 2006. VHS: McMahon et al. 2013. LAMOST: a National Major Scientific Project built by the Chinese Academy of Sciences; temperatures of Xiang et al. 2022. Model spectra: TLUSTY (Lanz and Hubeny 2007), from the SVO theory server. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, and of the AAVSO International Variable Star Index (Watson et al. 2006).'
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex entries, code files and pull requests, by Gaia number, ATLAS name and short name: not found'
  - 'ADS full text by Gaia number, ATLAS, ASAS-SN and short names: not found; ADS and arXiv by topic (hot subdwarfs, tidally stretched stars, Roche-lobe filling), no paper on this star. Searched for it in the text of Lin et al. 2026, Kirby et al. 2026, Worters et al. 2026 and Burdge et al. 2026: not found'
  - 'VizieR: ATLAS (Heinze et al. 2018): period 0.092698 d, class SINE; its other search program, which doubles all periods by design, gives 0.185398 d, not adopted. ASAS-SN (2021 list): 0.0927 d, class HADS. Wang et al. 2023: 0.0927 d, "sinusoid". Huson et al. 2025: 17,700 K, log g 4.53. Geier et al. 2019 and Barlow et al. 2022: hot subdwarf candidate. AAVSO VSX (version of 2026-10-18) and Culpan et al. 2022: not listed'
  - 'Gaia DR4: rhythm 10.7875 per day (half the cycle) in its table of short-term variables; classifier scores delta Scuti 0.64, ellipsoidal 0.53, no class chosen; not in its tables of compact companions and two-body orbits'
  - 'Zenodo record 25635586 (Bustabad Alonso, 26,955 hot subdwarf candidates in ZTF): not among them. Our index of Zenodo records, copies of 22 public archives of Gaia DR4 and TESS results, the SCI archive (ag8), GitHub code search, by Gaia number: not found'
  - 'ESO archive: spectra of this star, programme 117.29X8.001, 2026-05-24, private until 2027-05-24, not used'
  - 'ALeRCE: known alert source ZTF18abshzjr, automatic classes only'
  - 'SIMBAD: not checked'
  result: 'Known before: the 2.22-hour wave, the hot subdwarf candidacy, a published 17,700 K, and 0.185398 d as a second period in ATLAS that was not adopted. We found no report of the unequal dips or of the 4.45-hour cycle as the true one.'
reported_to: not yet
---

## Plain-language summary
The ASAS-SN catalogue lists this star as a pulsator that brightens every 2.22 hours. But every second dip is a little deeper, so the true cycle is 4.45 hours, and the star is roughly two to three times as hot as that kind of pulsator. It may be pulled into an egg shape by a small, heavy companion that we cannot see.

## Results
The dips differ by 18.0 ± 1.3 mmag (thousandths of a magnitude) in Gaia G, where the whole wave spans 138 mmag, and by 18.9 ± 1.1 in the mean of six light curves (Gaia, ASAS-SN V and g, ZTF g and r, TESS), each first scaled to the size of Gaia's wave. The cycle is 0.18540030 ± 0.00000002 days.

| | J1740-1747 | Delta Scuti pulsators |
| --- | --- | --- |
| Size of the wave, blue / red (Gaia) | 1.15 ± 0.04 | 1.3 to 1.9, median 1.68 (69 stars) |
| Balmer jump in the spectrum | 0.61 mag | 0.87 to 1.57 (65 stars) |

The Balmer jump is a step in a star's ultraviolet light; among hot stars it shrinks as the temperature rises. Seven B stars with the same jump (within 0.06 mag) have published temperatures of 17,300 to 20,700 K (LAMOST, Xiang et al. 2022).

## Ruled out

| Other explanation | Test |
| --- | --- |
| True period of 2.22 hours | with nights shifted at random by half a cycle, so large a difference returns in at most 0.5% of tries, in each light curve |
| Delta Scuti pulsation | temperature and colour (table above); the strongest alternation of dips among the 69 pulsators is 3.4 sigma, in this star it is 5.5 (Gaia, same program) |
| A passing effect | the same dip is deeper in all five stretches of time from 2014 to 2026 |

## What it may be
This part rests on models. Gaia's distance (about 1,230 parsecs) and infrared brightness give a radius of 0.45 ± 0.04 Suns. The wave then fits a star of about 0.4 solar masses, stretched by a companion of 0.2 to 1.2 solar masses. The star would have 85 to 100% of the largest size it can reach before its gas flows over to the companion (its Roche lobe). An ordinary star of 0.18 solar masses or more would be heated on one side and, if it absorbs all the light that falls on it, add about 25 mmag or more once per orbit; the whole once-per-orbit term is 5.7 ± 0.4. That points to a compact companion, such as a white dwarf.

## Limits
- There is no public velocity curve; the model predicts swings of 120 to 300 km/s to either side. ESO programme 117.29X8.001 (T. Kupfer and others) took twelve 300-second spectra of this star on 24 May 2026, private until May 2027. That team chose the star before us.
- In the model the star should look about 1.3 mmag brighter while it moves towards us (Doppler effect); we measure 0.4 ± 0.4, about 2 sigma less.
- A spotted star turning in 4.45 hours is not strictly excluded, nor is a cooler star adding some light.
- One hydrogen line (H-beta) is deeper in Gaia's spectrum than in all 52 hot stars we compared, and we do not know why. The temperature rests on the Balmer jump and agrees with the published 17,700 K, from the same spectrum.
- Gaia's automatic fit gives 7,900 K with almost no dust in front of the star. Our radius uses a reddening E(B-V) of 0.32 ± 0.04, close to that of its neighbours at the same distance.

## Earlier work
ATLAS (Heinze et al. 2018), ASAS-SN (Jayasinghe et al. 2019) and Wang et al. (2023) list the 2.22-hour wave. ATLAS also printed the doubled period, without adopting it. Its authors write that stretched (ellipsoidal) stars probably dominate the class SINE, in which they put this star, but that most of its members with listed periods below about 0.11 days (here 0.093) are delta Scuti stars. Gaia DR4's automatic classifier scores delta Scuti 0.64 and ellipsoidal 0.53 and chooses neither. Geier et al. (2019) listed the star as a candidate hot subdwarf, a small star that has lost most of its outer layers; Huson et al. (2025) give 17,700 K. Hot subdwarfs stretched by white dwarfs are known, for example CD-30 11223 (Vennes et al. 2012, Geier et al. 2013).
