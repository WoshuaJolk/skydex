---
id: seven-l-dwarf-candidates-galactic-plane
name: Seven L-type dwarf candidates in the Galactic plane (six previously published)
short_description: Independent recovery of six published late-M and L dwarfs near the Galactic plane, plus one unlisted candidate
claim: >
  Correction, 2026-12-26: six of these seven moving sources were already published when this entry was posted, and
  the original statement that they were unlisted was wrong. CWISE J0601+3831 is a Backyard Worlds discovery with an
  L7 near-infrared spectrum (Honaker et al. 2026, arXiv 2612.08216); J0621+2200 (also with a spectrum there),
  J2346+6657, J2331+5214, J0541+4352 and J0643-1036 are in Karpov et al. 2025 (A&A 695, A195). For these six we
  claim only an independent recovery and SPHEREx spectra. For CWISE J0533+3738 we found no earlier listing; it is an
  unconfirmed candidate, either an L dwarf or a dust-reddened late-M dwarf.
claim_type: recovery
kind: brown-dwarf-candidate
batch_count: 7
moving: false
viewer: sky-cutout
discoverer: "Franco Ranzoni (@francoranzoni-web)"
discovered_date: "2026-12-25"
credit:
  observed_by: "WISE/NEOWISE (NASA), 2MASS, Pan-STARRS1, SPHEREx (NASA)"
  measured_by: "CatWISE2020 (positions, motions, W1, W2); 2MASS (J, Ks); Pan-STARRS DR1 (z, y); SPHEREx DR1 (0.75 to 5 micron spectra); unTimely (per-visit WISE positions)"
  found_by: "Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up"
data:
  survey: "unWISE coadds (neo1, neo7, neo11 and yearly slices), CatWISE2020, 2MASS, Pan-STARRS DR1, Gaia DR3"
  release: "unWISE NEO11; CatWISE2020; 2MASS PSC; PS1 DR1; Gaia DR3"
  usage_rules: "public data; no survey images are redistributed here"
coords:
  ra_deg: 90.32142
  dec_deg: 38.52606
  epoch_mjd: 57169
identifiers:
  - CWISE J060117.14+383133.7
  - 2MASS J06011714+3831370
  - CWISE J234627.27+665732.6
  - CWISE J053301.72+373816.0
  - CWISE J062158.80+220048.5
  - CWISE J233120.39+521438.2
  - CWISE J054110.14+435231.6
  - CWISE J064356.94-103659.1
viewer_data: findings/code/seven-l-dwarf-candidates-galactic-plane/catalog.csv
reproduce:
  command: "python run_tiles.py tiles.txt OUTDIR 4   # then vet.py, annual.py and confirm.py on the detections"
  files:
    - path: findings/code/seven-l-dwarf-candidates-galactic-plane/catalog.csv
      label: The seven candidates (positions, motions, magnitudes, estimates)
    - path: findings/code/seven-l-dwarf-candidates-galactic-plane/planediff.py
      label: Difference-image search of one unWISE tile, with fake-source injection
    - path: findings/code/seven-l-dwarf-candidates-galactic-plane/run_tiles.py
      label: Runs the search over a list of tiles
    - path: findings/code/seven-l-dwarf-candidates-galactic-plane/vet.py
      label: Catalogue vetting of detections (Gaia, CatWISE, AllWISE, 2MASS)
    - path: findings/code/seven-l-dwarf-candidates-galactic-plane/annual.py
      label: Yearly unWISE slices for one position
    - path: findings/code/seven-l-dwarf-candidates-galactic-plane/confirm.py
      label: Straight-line track fit to the yearly slices
  repo: null
  data_inputs: "unwise.me coadds; IRSA catalogue cone searches (CatWISE2020, Gaia DR3, AllWISE, 2MASS); VizieR II/349 (PS1)"
known_check:
  date: "2026-12-26"
  sources: "UltracoolSheet; Honaker et al. 2026 (arXiv 2612.08216) and Karpov et al. 2025 (Zenodo 14651236), full tables matched by position; Schneider et al. 2026; Gagne et al. 2026 (arXiv 2604.22012); Brooks et al. 2024; VizieR tables of Kirkpatrick et al. 2011, 2019, 2021, 2024, Meisner et al. 2020b, Best et al. 2018, 2021, Mace et al. 2013; SIMBAD (live, 2026-12-26); Zenodo full-text search; macrogrants/skydex, derek/starlord and GitHub code search"
  result: "Six of seven already published: J0601+3831 and J0621+2200 in Honaker et al. 2026 with IRTF/SpeX spectra (L7 +- 1 and d/sdL1 +- 2); J0621+2200, J2346+6657, J2331+5214, J0541+4352 and J0643-1036 in Karpov et al. 2025 as photometric candidates. The first version of this entry missed both papers. No match for J0533+3738. SIMBAD lists none of the seven."
reported_to: "not yet"
---

## Plain-language summary

We compared infrared sky images taken years apart, close to the band of the Milky Way, and found seven faint red
sources that drift across the sky. Six of them turned out to be already known, so this is an independent recovery of
those six; only J0533+3738 has no earlier listing that we could find, and it is unconfirmed.

**Correction, 26 December 2026.** This entry first said that none of the seven was listed anywhere. That was wrong.
CWISE J060117.14+383133.7 was discovered by Backyard Worlds: Planet 9 volunteers and has an IRTF/SpeX spectrum taken
in 2018 that gives L7 (Honaker et al. 2026, posted 4 December 2026). Karpov, Malkov and Avdeeva (2025) had listed
J0621+2200, J2346+6657, J2331+5214, J0541+4352 and J0643-1036 as ultracool dwarf candidates. Credit for these
discoveries belongs to those authors and volunteers. Our check had not matched positions against either table.

## Introduction

Searches for nearby cool dwarfs are least complete near the Galactic plane. We searched 5,780 deg² within about
8 degrees of the plane for moving sources, and compared what we found with published lists.

## Methods

We differenced unWISE coadds from three time slices (neo1, neo7, neo11; W1 and W2) over 2,540 tiles and fitted
each negative and positive pair for position, motion and flux. We kept sources moving faster than 0.25 arcsec/yr
in our fit that have a CatWISE2020 source within 4.5 arcsec whose own motion agrees at more than 5 sigma, no
Gaia DR3 source sharing the motion, and a straight-line track preferred over a static variable source in ten
yearly unWISE slices (2010 to 2023). 304,800 injected artificial movers measure completeness: for W2 14 to 15 and
motion above 0.25 arcsec/yr, 93% are recovered more than 90 degrees from the Galactic centre and 31% within
30 degrees; 33 of 39 known UltracoolSheet objects in the same range were recovered.

## Results

Each object has a Pan-STARRS DR1 source within 0.2 arcsec of its back-projected track, detected in z and y and
absent in g and r; five have a 2MASS source within 0.6 arcsec of the predicted 1998 to 2000 position. Positions
and motions below are CatWISE2020 values (motion-fit epoch 2015.4). Types marked SPHEREx come from the
template comparison described in the update below; other types, and all distances except that of J0601+3831, are
estimates from colours and typical absolute magnitudes, not measurements.

| Object | RA, Dec (deg) | Motion E, N (arcsec/yr) | W1 | W2 | J | Ks | z | y | Type (est.) | Distance (est.) | Published type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CWISE J060117.14+383133.7 | 90.32142, +38.52606 | +0.019, -0.200 ± 0.006 | 13.28 | 12.96 | 16.11 | 14.17 | 19.49 | 18.43 | L4 to L6 (SPHEREx) | 12 to 22 pc (parallax 65 ± 19 mas) | L7 ± 1, spectrum (Honaker+ 2026) |
| CWISE J234627.27+665732.6 | 356.61363, +66.95906 | +0.676, +0.400 ± 0.012 | 15.00 | 14.79 | – | – | 20.50 | 19.40 | L3 to early T (SPHEREx; not M) | not measured | L3 to L5, photometric (Karpov+ 2025) |
| CWISE J053301.72+373816.0 | 83.25718, +37.63779 | +0.052, -0.249 ± 0.011 | 14.57 | 14.40 | 17.45 | 14.97 | 20.05 | 19.03 | undecided: L, or M9 reddened by dust | 35 to 50 pc if L | none found |
| CWISE J062158.80+220048.5 | 95.49502, +22.01349 | -0.022, -0.324 ± 0.011 | 14.34 | 14.03 | 16.64 | 14.99 | 19.53 | 18.64 | early to mid L (SPHEREx, noisy) | 30 to 45 pc | d/sdL1 ± 2, spectrum (Honaker+ 2026); L2 to L3, photometric (Karpov+ 2025) |
| CWISE J233120.39+521438.2 | 352.83504, +52.24396 | +0.265, +0.102 ± 0.014 | 15.08 | 14.93 | 16.85 | 15.12 | 19.60 | 18.52 | M9 to L1 (SPHEREx) | 70 to 90 pc | M6 to L1, photometric (Karpov+ 2025) |
| CWISE J054110.14+435231.6 | 85.29227, +43.87547 | +0.162, -0.349 ± 0.017 | 15.29 | 15.09 | 16.64 | 15.48 | 19.47 | 18.46 | M9 to L1 | 80 to 110 pc | M8 to L1, photometric (Karpov+ 2025) |
| CWISE J064356.94-103659.1 | 100.98725, -10.61645 | +0.364, -0.029 ± 0.019 | 15.39 | 15.31 | – | – | 20.57 | 19.46 | early to mid L (SPHEREx) | not estimated | L2 to L3, photometric (Karpov+ 2025) |

For J0601+3831 the 2MASS position (epoch 1998.9) lies 3.4 arcsec north of the WISE position, giving 0.19 arcsec/yr,
in agreement with CatWISE. For J2346+6657 the 2010-only unWISE coadd has the W1 flux at the predicted 2010
position (108.5 ± 1.7 flux units, against 19 ± 1.7 at the later position), and the 2015 to 2023 images have it
at the later position, 7 arcsec away; at the estimated distance its tangential speed would be 190 to 320 km/s
(estimate).

## Update of 2026-12-26: SPHEREx spectra and a parallax

We fitted a point source at each candidate's motion-corrected position, together with every catalogued neighbour
within 26 arcsec, on all SPHEREx DR1 level-2 exposures (207 to 283 per object), and averaged the fluxes in 59
wavelength bins. The same measurement on 31 known M7 to T4 dwarfs from the UltracoolSheet gave templates. Each
candidate was compared with every template, with and without reddening up to the total Galactic dust column
(Schlafly and Finkbeiner 2011). Chi-square values below are for the best template in each class.

- J0601+3831: best match L5 (chi-square 72 for 40 bins); L4 115, L8 126; M7 to M9 with maximum dust 1329 or worse.
  Water absorption at 1.4, 1.9 and 2.7 micron, no methane dip at 3.3 micron, CO drop at 4.6 micron. Per-visit
  unTimely positions (2010 to 2020), corrected with reference stars and calibrated on 21 known L dwarfs (bias
  +13 mas removed, 12.5 mas scatter added), give a parallax of 65 ± 19 mas, 12 to 22 pc. No Gaia DR4 source
  within 4 arcsec.
- J2346+6657: M templates fail even with 3.5 mag of visual extinction (140 against 41 to 46 for L3 to T2, 26
  bins); the subtype is open. Fluxes are deblended from a star 3.8 arcsec away and run about 30% high. No useful
  parallax (48 ± 32 mas). A static star 9 arcsec away is also missing from AllWISE, so the absence of J2346+6657
  from AllWISE reflects local incompleteness.
- J0643-1036: L2 best (45 for 40 bins), M9 122. J0621+2200: L2.5 to L4.5 best (39 to 41 for 32 bins), M9 73.
- J2331+5214: M9 62, L0 88, mid L 148 (36 bins). J0541+4352: L0 107, M9 115 (49 bins). Both are on the M9/L0
  border; "L dwarf" is not established for either.
- J0533+3738: undecided. On this dusty sightline an M9 behind 3.75 mag of visual extinction fits nearly as well
  as an L2.5 (30 against 21, 23 bins). Its 0.25 arcsec/yr motion suggests it lies in front of most of that dust,
  which would favour an L type, but that is an argument, not a measurement.

Limits: SPHEREx resolution is 30 to 40, so these are not classification spectra; templates are few per subtype
and include no subdwarfs; blended objects have flux errors of 25 to 50%; only the J0601+3831 parallax is
significant (3.5 sigma). SIMBAD, unreachable earlier on 2026-12-26, was queried at 19:20 UTC and lists none of the seven
(see known_check).

## Discussion

That these are real moving sources is well supported, because the motion appears independently in CatWISE2020, in
our yearly unWISE fits and in the 2MASS or Pan-STARRS to WISE baselines. That they are L dwarfs rested on colours
only when first posted (see the update above for the SPHEREx comparison), and dust in the plane reddens colours. That J0533+3738 is unpublished rests only on the checks in
known_check, which cannot cover unpublished lists held by professional teams or Backyard Worlds: Planet 9, nor
five VizieR tables whose cone searches returned nothing even for control objects (Meisner 2020a, Kota 2022,
Marocco 2019, Rothermich 2024, Brooks 2022). J2346+6657 is absent from the AllWISE catalogue and reject table
although it is clear in the 2010 coadd (see the update above). Left out: an eighth candidate of the same kind,
CWISE J152203.91-495355.6, whose field is too crowded for a SPHEREx test; and six cold (T/Y) candidates from the
same search that were already public (derek/starlord cold hunts, Skydex entries wiseu-j102835-493252-hidden-cold-dwarf
and cold-brown-dwarfs-milky-way-plane-wise-images, Brooks et al. 2024), for which we claim only independent
recovery. Our SPHEREx type for J0601+3831 (L4 to L6) is earlier than its published
L7 ± 1, and our L2.5 to L4.5 for J0621+2200 is later than its published d/sdL1 ± 2, which shows the size of our errors. The decisive
check for J0533+3738 is a classification-grade near-infrared spectrum.
