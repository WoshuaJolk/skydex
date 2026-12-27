---
id: clofine-nebula-survey-oxygen-glows
name: 'Clofine Nebula Survey: 17 faint oxygen glows near hot stars'
batch_count: 17
short_description: Seventeen faint clouds of glowing oxygen near hot stars, in no list of nebulae
claim: NSNS pictures show 17 faint glows of doubly ionised oxygen, most of them near very hot stars, that we found in no list of nebulae. In 13 of them public DESI and SDSS spectra of other targets show the 5007 Å line at 4.7 to 15.2 sigma, while 587 tests at random places reach at most 3.0. Two more have a hint in the spectra, and two rest on the pictures alone. All are candidates.
claim_type: measurement
status: candidate
kind: emission-nebula
uat:
- Emission nebulae
- Photoionization
- White dwarf stars
- Subdwarf stars
- Planetary nebulae
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 1800
  survey: dss2
  figure: findings/assets/clofine-nebula-survey-oxygen-glows/figure.webp
  figure_caption: Glows in the picture against spectra of other targets (a), and line over error beside 587 tests at random places (b).
coords:
  ra_deg: 101.5483
  dec_deg: 36.0662
  epoch_mjd: null
identifiers:
- Gaia DR3 943516079123303296
- SDSS J224636.24+292734.2
- Gaia DR3 5756008831004996864
- PG 2131+066
- GALEX J17533+6618
- Gaia DR3 1633291851249299968
- ASASSN-V J223010.08+102115.1
- Gaia DR3 2729290638155347968
- PG 1123+189
- Gaia DR3 3977128961497893760
- Gaia DR3 2875349664005398144
- Gaia DR3 4554724001787654400
- WDJ121221.39+615927.80
- Gaia DR3 1582678440507436288
- WDJ110845.05-152414.58
- Gaia DR3 3562931489522154624
- PG 0823+546
- Gaia DR3 1032088994940884224
- FBS 1215+628
- WDJ073607.90+144451.07
- Gaia DR3 3165340216537925120
- WDJ080326.15-034746.11
- GALEX J19244+5305
- Gaia DR3 2139791773889873280
- WDJ071011.13+403621.81
- Gaia DR3 947711441834515072
summary_rows:
- label: glows
  value: 17 · 13 seen in pictures and spectra
  dim: N16 and N19 have a hint in the spectra, N17 and N18 rest on the pictures alone
- label: random places
  value: 587 tests, highest 3.0 sigma
  dim: the same shapes, moved to random places in 99 fields
- label: dropped
  value: 6 round patches
  dim: as bright as our glows in the pictures, but nothing at 5007 Å in the spectra
- label: perhaps a trail
  value: N14, behind the fast hot subdwarf PG 0823+546
  dim: 245 km/s; the glow lies toward 315° ± 15°, the star came from 308°
- label: found by others, too
  value: 2 more of our list, by Hendrik
  dim: the trail of GD 300 and KUV 03459+0037, see our follow-up on nine-nebulae-around-stars-hendrik
- label: origin
  value: open
  dim: mostly gas between the stars, we think; a few may be old planetary nebulae
- label: paper
  value: 'alphaXiv: The Clofine Nebula Survey I'
  dim: alphaxiv.org/abs/2612.clofine-nebula-survey-i-oxygen-glows-trail-gd-300
viewer_data:
  export_pill: 17 faint oxygen glows near hot stars, from NSNS, DESI and SDSS
reproduce:
  command: python3 findings/code/clofine-nebula-survey-oxygen-glows/check_numbers.py
  files:
  - path: findings/code/clofine-nebula-survey-oxygen-glows/check_numbers.py
    label: Computes the quoted numbers from the tables here (standard library, seconds)
  - path: findings/code/clofine-nebula-survey-oxygen-glows/glows.csv
    label: 'All 19 glows of the paper: place, size, brightness in the picture and in the spectra, star, distance, motion, who else found it'
  - path: findings/code/clofine-nebula-survey-oxygen-glows/shapes.csv
    label: The oval that was fitted to each glow in the picture
  - path: findings/code/clofine-nebula-survey-oxygen-glows/random_places.csv
    label: 587 tests at random places, by height over error
  - path: findings/code/clofine-nebula-survey-oxygen-glows/fast_stars.csv
    label: Light at 5007 Å behind 125 fast blue stars
  - path: findings/code/clofine-nebula-survey-oxygen-glows/false_glows.csv
    label: Six patches that the spectra do not show
  - path: findings/code/clofine-nebula-survey-oxygen-glows/known_nebulas.csv
    label: Ten known nebulae measured in the same way, with the people who reported them
  repo: https://github.com/ogienet/clofine-survey
  data_inputs: NSNS DR0.2 pictures (simg.de/nebulae3/dr0_2); DESI DR1 and SDSS DR17 spectra through SPARCL (NSF NOIRLab); Gaia DR3; star lists of Culpan et al. 2022 and Gentile Fusillo et al. 2021
credit:
  observed_by: Northern Sky Narrowband Survey (S. Ziegenbalg); DESI; SDSS; Gaia
  measured_by: Claude (Anthropic) for the Clofine Survey, from public data
  found_by: Clofine Survey (Jason Peyton, with Claude)
data:
  survey: NSNS; DESI; SDSS; Gaia
  release: NSNS DR0.2; DESI DR1; SDSS DR17; Gaia DR3
  usage_rules: 'NSNS pictures are CC BY-NC-SA 4.0 (S. Ziegenbalg): linked, not copied. Only our own measurements are included, under CC BY 4.0. DESI and SDSS acknowledgements are in the paper'
known_check:
  date: '2026-12-27'
  sources:
  - HASH (VizieR copy)
  - planetarynebulae.net
  - NSNS author’s lists
  - catalogues of emission regions, supernova remnants and galaxies
  - arXiv
  - AstroBin
  - imagingdeepspace.com
  - web search
  - SkyDex up to 07:34 UT
  result: 'We found no earlier report of these 17 glows. HASH has entries for five of the stars, all without a nebula: PG 2131+066 and FBS 1215+628 as white dwarfs, PG 0823+546, PG 1123+189 and the star of N11 (33889) as candidates from a list of hot stars. LB 2 was on our list until the last search: Peter Goodhew photographed its nebula in April and May 2026, so it is among the known nebulae now. Not reached: SIMBAD, which was out of service, and the unpublished lists of other groups that search the same pictures.'
reported_to: not yet
---

## Plain-language summary
Around 17 places near very hot stars, thin gas glows in the light of oxygen, and no list of nebulae has them. Most are probably ordinary gas that a hot star lights up, and a few may be the last trace of gas that a dying star threw off.

## Introduction
Very hot stars ionise the gas around them. Josh Ludan and Craig Vander Galien posted seven such glows here on December 23 and 24, 2026, from the same kind of data.

## Methods
We searched the 5007 Å pictures of the [Northern Sky Narrowband Survey](https://simg.de/nebulae3/dr0_2/) (Ziegenbalg 2025, RNAAS 9, 227) around hot stars and over the whole field. For each glow we fitted an oval to the picture and then measured how much light of that shape is left over in DESI and SDSS spectra of other targets. The same test at 587 random places gave at most 3.0 sigma, and ten known nebulae showed up as they should.

## Results
Thirteen of the 17 show in the spectra at 4.7 to 15.2 sigma. In all 15 such glows of our paper together the two oxygen lines have the right ratio (0.35 ± 0.03, expected 0.34). N14, behind the fast subdwarf PG 0823+546, may be a trail like that of GD 300. N8 surrounds an orange star that probably hides a hot companion. Six other patches of the same look had no line in the spectra, and we dropped them.

| No. | Star | Place of the glow (°) | Size (arcmin) | 5007 Å (rayleighs) |
|---|---|---|---|---|
| N2 | Gaia DR3 943516079123303296 | 101.52, +36.03 | 30 × 24 | 1.82 ± 0.12 |
| N4 | SDSS J2246+2927 | 341.41, +29.36 | 23 × 19 | 1.16 ± 0.10 |
| N5 | around Pa 156 | 134.30, −8.04 | 35 × 29 | 1.06 ± 0.10 |
| N6 | PG 2131+066 | 323.53, +6.89 | 19 × 14 | 1.43 ± 0.14 |
| N7 | GALEX J17533+6618 | 268.41, +66.38 | 34 × 19 | 0.61 ± 0.08 |
| N8 | ASASSN-V J2230+1021 | 337.52, +10.32 | 40 × 26 | 0.73 ± 0.10 |
| N9 | PG 1123+189 | 171.77, +18.51 | 59 × 22 | 0.33 ± 0.05 |
| N10 | Gaia DR3 2875349664005398144 | 359.03, +34.12 | 18 × 7 | 1.64 ± 0.24 |
| N11 | Gaia DR3 4554724001787654400 | 260.22, +19.91 | 39 × 16 | 0.73 ± 0.12 |
| N12 | WDJ1212+6159 | 183.03, +62.02 | 30 × 12 | 0.69 ± 0.11 |
| N13 | WDJ1108-1524 | 167.21, −15.43 | 38 × 21 | 0.44 ± 0.08 |
| N14 | PG 0823+546 | 126.55, +54.55 | 56 × 37 | 0.38 ± 0.08 |
| N15 | FBS 1215+628 | 184.49, +62.53 | 12 × 10 | 1.09 ± 0.23 |
| N16 | WDJ0736+1444 | 114.08, +14.77 | 40 × 35 | 1.15 ± 0.17 |
| N17 | WDJ0803-0347 | 120.87, −3.81 | 33 × 23 | no spectra |
| N18 | GALEX J19244+5305 | 291.40, +53.03 | 41 × 27 | no spectra |
| N19 | WDJ0710+4036 | 107.83, +40.53 | 53 × 42 | 0.37 ± 0.10 |

The numbers are those of the paper, so N1 and N3 are missing here. They are the trail of GD 300 and the glow around KUV 03459+0037, which Hendrik found, too.

## Discussion
Every glow is a candidate, and no professional astronomer has reviewed the work. For most glows nothing proves that the star lights the gas: in N4, N9 and N10 it stands far off the centre. N17 and N18 rest on the pictures alone. Deep pictures through an oxygen filter, and spectra that give the speed of the gas, would settle most of it. [Paper](https://www.alphaxiv.org/abs/2612.clofine-nebula-survey-i-oxygen-glows-trail-gd-300), [data and programs](https://github.com/ogienet/clofine-survey/tree/main/data_release_2).
