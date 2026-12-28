# Rechecking the radio ring at J1606+5320

The claim concerns the **shape of known emission** at ICRS 241.5881°, +53.3340°. The 13″ value is a radius chosen on the mosaic. It measures the approximate location of the ridge. The visible structure extends beyond it. No distance, physical diameter, host identification or formation mechanism is assumed.

## Reproduce the measurements

Use Python 3.12 with NumPy and Astropy. We tested NumPy 2.5.5 and Astropy 8.0.3. From this directory, run

```sh
python3 remeasure.py --fetch
```

A first run downloads about 45 MB into `radio-cache`, one request at a time. Omit `--fetch` to reuse the cache. Use `--cache PATH` to specify another directory. The script reads the original pointing headers and the relevant rows by HTTP range. A change in the upstream FITS layout would require updating the byte ranges. The date comes from DATE-OBS in each FITS header. Completion dates on the web page can differ.

The data come from [Shimwell et al. (2026)](https://doi.org/10.1051/0004-6361/202557749), the [LoTSS DR3 cutout service](https://lofar-surveys.org/cutout_api_details.html) and [individual fields](https://lofar-surveys.org/dr3_fields.html). The 6″ and 20″ mosaics cover 15′ each. Individual images use fields P241+55, P240+53 and P244+53. Their flux scales and astrometric corrections can differ. Only the final 20″ mosaic supplies the aperture flux.

## What the measurements test

The original search used synthetic ring training examples. Its whole-map list contained 25,863 picks, with 4,193 marked as reviewed. A separate bright-source search marked 1,456 of 16,175. A mark records a position shown during automated review. The lists can overlap. This package starts from selected positions and reproduces the image tests. It does not train or evaluate a survey-wide classifier.

1. Project the fixed center into each image using its FITS sky coordinates. Keep the original pixels and do not smooth them. Estimate the background by the median beyond 65″ from the center. Divide background-subtracted brightness by 1.4826 times the median absolute deviation there. The 6″ mosaic gives 59.1 µJy per beam for this scale. The normalized brightnesses describe contrast, without a statistical significance interpretation.
2. Use a central disk below 0.45 radii, a rim from 0.8 to 1.2 radii and an exterior annulus from 1.5 to 2 radii. Count pixels by their centers. Sectors run from the positive vertical pixel axis toward the negative horizontal axis in 30° steps. Check each median against the higher of the two reference medians. Sector order follows the native axes and can rotate slightly between pointings. The figure uses bilinear interpolation only for display.
3. Repeat for radii 11.7″, 13″ and 14.3″ and at sector rotations of 0° and 15°. Include the original center and shifts by one or two pixels along either axis in either direction. Each map has 54 trials. The mosaic retains all twelve sectors in 51 of 54. Over the individual pointings the median rim remains brighter in every trial, even when individual sectors fall below a reference. These are related measurements of the same data.
4. For the 20″ map, subtract the median beyond 80″, sum a circular aperture and divide by the Gaussian beam area in pixels. A 9 by 9 grid at 81″ spacing provides 80 other apertures after excluding the target. Scatter is 1.4826 times their median absolute deviation. Apertures of 23″, 28″ and 33″ give 4.52, 5.30 and 5.83 mJy. The 0.35 mJy scatter at 28″ excludes absolute calibration, source confusion at the target and aperture choice. The 20″ beam largely fills in the central depression.

## Comparison with other radio sources

For a separate, exploratory comparison, start from network positions and size estimates before manual recentering. The target ranked 80th. From other reviewed picks at declination ≥30° with neither a bright-neighbor flag nor a known-ring flag, choose the twelve closest by the sum of squared score differences divided by 0.2² and squared radius differences divided by (6″)². These are twelve real search picks with unknown classifications. The comparison table preserves their inputs, including the network radii, which are larger than the ridge radii tested here.

Use a 6′ DR3 mosaic for each. Try offsets on a 3″ grid within 6″ and radii 0.4 to 0.8 times the network estimate in 0.1 steps. Apply the same cuts to all 13 images without masking bright neighbors. Use local scatter beyond the larger of 65″ and twice the network radius. Score the fourth faintest sector minus the brighter reference. A high score requires at least nine bright sectors. Keep the maximum of 65 trials per image. The target scores 2.92. A compact three-knot source at rank 116 scores 10.63. The comparison shows how other structures can pass the test. It cannot measure the original search's false-positive rate.

## Prior identifications and limits

- [Hardcastle et al. DR2 optical identifications](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/A%2BA/678/A151) list ILTJ160621.51+532007.6 at 6.17″ from the adopted center, with no Legacy ID in that row. The [DR3 catalogue](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/A%2BA/707/A198) lists ILTJ160621.42+531952.6 at 10.03″. These positions describe different source decompositions. The searches used 75″ radii.
- CWISE J160621.50+531952.5 at 241.5895740°, +53.3312741° lies 0.69″ from the DR3 entry. The positional match alone cannot establish a host. Within 25″, the nearest [CatWISE2020](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=II/365) entry to the ring center is 7.69″ away. The closest [Legacy DR8 photo-z](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=VII/292) entry is 10.10″ away. Fainter sources may be missing.
- We found no match within 3′ among [Mostert et al. giant radio galaxy hosts](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/A%2BA/691/A185). This cannot exclude a distant parent galaxy. The closest of the 18 objects in [de Gasperin et al.](https://arxiv.org/abs/2602.18294) is more than 8° away. We also searched the [Skydex index](https://skydex.org/llms.txt) and reviewed the [J0902+4534 discussion](https://skydex.org/lofar-dr3-j0902-4534-orc#followup-live-lotss-flux-morphology-audit). No priority claim follows from these checks.

## Observatory acknowledgments

We used public images from the LOFAR Surveys Key Science Project and catalogues distributed through CDS VizieR. [LOFAR’s full facility credits](https://lofar-surveys.org/credits.html) apply. ASTRON designed and built LOFAR. LOFAR ERIC coordinates the international facilities. We acknowledge support from CNRS-INSU, Observatoire de Paris, Université d’Orléans, BMFTR, MKW-NRW, MPG, SFI, DBEI, NWO, STFC, the Polish Ministry of Science and Higher Education and INAF.

We acknowledge SURF and the LOFAR e-infrastructure group (180169), JSC and its archive and network teams, JUWELS through the Gauss Centre and NIC (CHTB00), Hertfordshire and LOFAR-UK (ST/P000096/1), LOFAR-IT, INAF USC-C PLEIADI, Turin University, CIFS and C3S. LOFAR Data Valorization used SPIDER via NWO and SURF under projects 2020.031, 2022.033 and 2024.047.
