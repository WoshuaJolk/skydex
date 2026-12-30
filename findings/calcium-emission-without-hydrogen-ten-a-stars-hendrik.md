---
id: calcium-emission-without-hydrogen-ten-a-stars-hendrik
name: 'Ten known A-type stars that glow in calcium but not in hydrogen'
short_description: 'Calcium triplet emission with H-alpha in absorption, from all 250 million Gaia RVS mean spectra'
claim: 'Ten cataloged A-type stars show the Ca II triplet clearly in emission in Gaia DR4 RVS mean spectra while H-alpha is in absorption. Gas that is poor in hydrogen is one possible reason, but the simplest reading is young stars whose gas disks are almost used up. For Gaia DR4 424540616522460800 a LAMOST spectrum of 2013 shows both properties independently. For the other nine, H-alpha comes only from low-resolution Gaia XP spectra, so weak emission in the line core remains possible. No earlier description of this property was found for any of the ten. The closest known relative is the young star HD 152384.'
claim_type: discovery
status: candidate
kind: 'group of A-type stars with calcium emission'
uat:
- Circumstellar gas
- Circumstellar disks
- Emission line stars
- A stars
- Debris disks
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: findings/assets/calcium-emission-without-hydrogen-ten-a-stars-hendrik/context.webp
  figure: findings/assets/calcium-emission-without-hydrogen-ten-a-stars-hendrik/figure.webp
  cutout_label: HD 244190 in DSS2 color, north up, east left
  fov_arcsec: 60
coords:
  ra_deg: 82.596930
  dec_deg: 31.206488
  epoch_mjd: 57936
identifiers:
- 'HD 244190'
- 'Gaia DR4 424540616522460800'
- 'Gaia DR4 3447123576199129344'
- 'Gaia DR4 2060856704578874880'
- 'Gaia DR4 2020530157126779392'
- 'Gaia DR4 5257186583316087808'
- 'Gaia DR4 5966503043582557696'
- 'Gaia DR4 6058012858099273728'
- 'Gaia DR4 5978959548252908416'
- 'Gaia DR4 5336613211697854848'
- 'Gaia DR4 3030940798545796480'
summary_rows:
- label: 'sample'
  value: '250,022,127 Gaia DR4 RVS mean spectra'
  dim: 'all of them were read, no random selection'
- label: 'calcium triplet'
  value: 'emission of 1 to 17 angstroms per line on average'
  dim: 'measured again with separate code; weakest line of one star at 3 sigma'
- label: 'H-alpha'
  value: 'absorption in all ten Gaia XP spectra'
  dim: 'AB Aurigae and HD 163296, two classical young stars with disks, show emission with the same method'
- label: 'independent check'
  value: 'LAMOST 26 October 2013: H-alpha -10.4 +- 0.2, Ca II 8664 +4.9 +- 0.1 angstroms'
  dim: 'Gaia DR4 424540616522460800; positive values mean emission'
- label: 'clusters'
  value: 'two probable members of clusters about 4 and 6 million years old'
  dim: 'NGC 6231 and Roslund 2, membership from Hunt and Reffert 2023'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'part of the 2026 paper on HD 152384 was read only as a summary'
reproduce:
  command: uv run --with numpy python findings/code/calcium-emission-without-hydrogen-ten-a-stars-hendrik/reproduce.py
  files:
  - path: findings/code/calcium-emission-without-hydrogen-ten-a-stars-hendrik/reproduce.py
    label: Measures the lines from the tables
  - path: findings/code/calcium-emission-without-hydrogen-ten-a-stars-hendrik/gaia_rvs.csv
    label: 'Gaia DR4 RVS mean spectra of the ten stars, shifted so that the calcium lines are centered'
  - path: findings/code/calcium-emission-without-hydrogen-ten-a-stars-hendrik/gaia_xp.csv
    label: 'Gaia DR4 XP spectra of the ten stars and two comparison stars, 600 to 900 nm'
  - path: findings/code/calcium-emission-without-hydrogen-ten-a-stars-hendrik/lamost.csv
    label: 'LAMOST spectrum 171113244, three wavelength ranges'
  - path: findings/code/calcium-emission-without-hydrogen-ten-a-stars-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4 RVS and XP mean spectra, LAMOST DR12'
credit:
  observed_by: 'Gaia (ESA); LAMOST; Digitized Sky Survey (STScI)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search of all Gaia DR4 RVS mean spectra
data:
  survey: 'Gaia DR4, LAMOST'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values, parts of public spectra and small images; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and pull request texts'
  - 'VSX; catalogs of Herbig stars and candidates via VizieR mirrors'
  - 'OpenAlex, arXiv, Zenodo by names'
  - 'van den Ancker et al. 2021, arXiv 2105.08327 and 2026, arXiv 2610.20059 (HD 152384)'
  result: 'The stars are known. No description of calcium emission without hydrogen emission was found for any of them. SIMBAD could not be checked.'
reported_to: not yet
---

## Plain-language summary

Gas around a young star normally glows in hydrogen above all. Around these ten stars calcium glows, but hydrogen does not. Such gas may come from rocky bodies that collide or evaporate. The young star HD 152384 has been explained that way. If the ten stars are similar, a single case becomes a group.

## Methods

All Gaia DR4 RVS mean spectra were searched for the calcium triplet in emission. Stars with hydrogen emission in the RVS range or in the XP spectra were removed. I then loaded the spectra of the ten stars again and measured calcium and H-alpha with separate code. The same H-alpha measurement was applied to AB Aurigae and HD 163296, two classical young stars with gas disks.

The search found HD 152384 and BPS CS 30311-0012 without prior knowledge. It did not find known white dwarfs with gas disks, whose spectra are too noisy or missing.

## Results

| Gaia DR4 | RA | Dec | G | Calcium emission per line (angstroms) | H-alpha absorption, Gaia XP (angstroms) | Note |
|---|---|---|---|---|---|---|
| 424540616522460800 | 10.478607 | +56.468827 | 13.7 | 5.7 | 13.1 | LAMOST 2013 confirms calcium emission and hydrogen absorption; strong warm dust |
| 3447123576199129344 | 82.596930 | +31.206488 | 11.4 | 7.4 | 18.1 | HD 244190, spectral type A0; two peaks; iron emission reported by the search |
| 2060856704578874880 | 304.169063 | +37.665191 | 14.0 | 15.2 | 7.5 | strongest well-measured case, single peak |
| 2020530157126779392 | 296.239845 | +24.165997 | 15.5 | 4.9 | 15.8 | probable member of the cluster Roslund 2, about 6 million years |
| 5257186583316087808 | 144.469623 | -60.519290 | 13.2 | 1.9 | 11.3 | two clear peaks; possible Delta Scuti variable in VSX |
| 5966503043582557696 | 253.563882 | -41.881678 | 13.4 | 1.4 | 15.2 | probable member of NGC 6231, about 4 million years; possible binary |
| 6058012858099273728 | 186.213947 | -61.017424 | 13.3 | 3.5 | 16.9 | widest peak separation; no secure warm dust, may be a shell star |
| 5978959548252908416 | 258.947169 | -34.026166 | 12.7 | 1.0 | 18.8 | weakest calcium; no warm dust found |
| 5336613211697854848 | 171.545278 | -58.520319 | 14.1 | 4.8 | 19.3 | two peaks; no AllWISE entry |
| 3030940798545796480 | 109.558548 | -16.740148 | 16.5 | 17.4 | 22.4 | faint; perhaps in a cluster of about 100 million years, so perhaps not young |

The calcium values are averages over the three lines from my own measurement. Several stars show two peaks per line, as expected from a rotating disk.

## Discussion

Reasons for caution:

- **Hydrogen.** For nine stars H-alpha was measured only in low-resolution spectra. They rule out emission as strong as in AB Aurigae, but a few angstroms of emission inside the absorption line could stay hidden.
- **Age.** At least three stars are in very young clusters or are listed as candidates for young stars. It is unknown for most of the others. Cluster membership is a probability.
- **Other explanations.** Some stars may have ordinary disks in their last phase. Others may be fast-rotating stars with a shell of gas, above all the two without secure warm dust.
- **Comparison with HD 152384.** Its published optical lines are mostly from neutral iron and magnesium. The comparison rests on metal emission without hydrogen emission, not on identical spectra.
- **Velocities.** The absolute wavelength scale of these Gaia spectra was not usable, so no radial velocities are given.

A spectrum of H-alpha with a resolution above 5,000 would test each case. HD 244190 is bright enough (G = 11.5) for a small telescope.

## Corrections

- **2026-12-30:** An independent check confirms the calcium emission in all ten stars. The three lines have the right spacing to 4 km/s, the second Gaia instrument shows them too, and none of 33 neighboring stars does. Gas that is poor in hydrogen is now only called a possibility, because weak H-alpha emission could be hidden in nine of the ten stars.
- **2026-12-30:** Known names added: Gaia DR4 2060856704578874880 is star 118 in the young cluster IC 4996, and 5966503043582557696 is 2MASS J16541533-4152540, an X-ray source near NGC 6231.
