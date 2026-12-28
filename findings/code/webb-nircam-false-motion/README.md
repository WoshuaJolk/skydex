# A detector change can mimic a distant moving object in Webb images

**Instrumental study, 28 December 2026.**

A point-like feature near bright stars appears at different offsets on the B4 and B2 short-wave detectors of JWST’s NIRCam. Switching detectors can make it look as if an object has crossed the field. The sign of the change follows the detector even when the visit order reverses.



## What was measured

A blind search of six paired fields (144 public JWST exposures from GO 7814) tested 21,023 motion hypotheses per direction in a nominal search from 80 to 900 au. The broader screen returned seven forward and five reverse flags. These are overlapping fits, not distinct objects. Three forward tracks passed the stricter cuts, with one in reverse. The forward flags cluster at three locations near bright stars in two detector pairs. The strongest broader signal changed by nearly ten pixels between visits 9.15 hours apart. Its fitted within-visit horizontal slopes were +0.015 and −0.075 pixel/hour. A uniform track would require around +1.1 pixel/hour. Similar apparent shifts occurred in a second field just 1.95 hours apart. This prompted an instrumental test. The blink shows a real discovery-field example from GO 7814 visits 001 and 002, averaging 12 registered exposures per visit. Bars indicate the two residual peaks. The frames include the bright star. The filtered statistic below uses just one dither per detector.

We used the middle dither in F162M (F150W2 + F162M) and compared star-centered 77 × 77 pixel cutouts. From the original examples we estimated an empirical offset on B4 from each bright star in its local pixel axes. In zero-based pixels, with x and y the stellar position on B4, we used

```
p = (8.15 + 0.005 (x - 1000), -21.45 + 0.005 (y - 650))
q = p + (9.55, 0.65)
```

The predicted displacement of 9.57 pixels corresponds to about 0.30 arcsec. We put both images on a common grid oriented like B4. Each exposure is divided by its robust field noise estimate. We subtract the B2 cutout from B4, then subtract Gaussian smooths with widths of 1.35 and 3.6 pixels to suppress diffuse structure. We want an excess on B4 at p and an excess on B2 at q. A success means **both signs** are correct at fixed positions. The aggregate test uses the median of the weaker of the two responses. This is a contrast statistic, not a Gaussian significance. For comparison we rotate the predicted pair by a common angle from 12° through 348°, in one-degree steps. Rotations are correlated, as are the stellar images around each point spread function.

| Sample | Stars with both signs | Median weaker response | Largest rotated median |
|---|---:|---:|---:|
| GO 7814, two training pairs, bright | 4/4 | 1.74 | 0.25 |
| GO 7814, other pairs, all selected stars | 24/31 | 0.26 | −0.02 |
| GO 7814, other pairs, bright | 13/13 | 4.08 | 0.09 |
| PRIMER GO 1837 F150W, all paired bright stars | 16/16 | 3.61 | 0.05 |
| PRIMER, excluding stars in the training pairs | 12/12 | 3.90 | 0.17 |

The GO 7814 check screened 22 other B4/B2 overlaps, including 16 with at least one selected star. The 13 bright stars occupy nine pairs. Five have B2 first. Visit spacings span 1.77–50.41 hours. We selected stellar peaks above 500 times a robust image scatter estimate on both chips, then reported a bright subset above 5,000 on both. Additional morphology and edge cuts are in `ghost.py`. These ratios are selection thresholds in calibrated pixel values. Saturation, diffraction spikes, detector systematics and spatially varying structure can all affect them. The sample is enriched in bright sources.

PRIMER reobserved the same area with another program, filter and dates. Of 17 bright stars from both GO 7814 samples, 16 had paired coverage. For each star and detector we selected the exposure closest to the detector center, recovering 29 unique F150W frames. The valid pairs include seven taken in reverse order. One pair is separated by 375 days. The programs share stars and instrument. The same stars must not be counted twice as independent discoveries. The GO 7814 comparisons are held out from the offset fit, although some overlapping visits were used for the original blind screen. The independent program offers the stronger check.

## Practical implication

Before interpreting a two-visit motion fit next to a bright source, check each visit separately and compare star-relative positions on the actual detectors. This empirical rule is a diagnostic for comparable B4/B2 geometry. It should not be used to veto every position in these regions without a source-specific check. A static sky combined with detector-dependent point spread functions or an optical ghost could produce the pattern. The physical mechanism has not been isolated. No new Solar System body is claimed. A separate single-visit search did not yield a verified distant object.

STScI documents [NIRCam scattered light](https://jwst-docs.stsci.edu/known-issues/nircam-known-issues/nircam-scattered-light-artifacts) and [field dependence of NIRCam point spread functions](https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-performance/nircam-point-spread-functions). We checked both references and queried Crossref. OpenAlex was rate-limited. We have not established priority for this particular offset model. Source images are public STScI MAST NIRCam calibrated products, GO 7814 and PRIMER GO 1837, NASA/ESA/CSA.

## Where the simple rule fails

The fixed displacement was calibrated in the UDS field, where the star position on B2 was typically about 175 pixels farther right and 203 pixels higher than on B4. Our original comparison of two programs therefore also tested similar detector geometry. This matters in COSMOS. We looked for Gaia DR3 stars in publicly released B4 and B2 images with the same filters using ESA JWST ObsCore footprints. At each star we required exactly one paired detection within 2 arcseconds. Stars in the new images were selected independently of the earlier UDS stars.

The first seven targets had G below 20, and the midpoint-to-star separation plus half the separation of the detector centers was under 30 arcseconds. We used the closest eligible pair. Five stars had unambiguous detections, one had none and one had two. The fixed rule got both signs right at three of five, and the median contrast (0.021) fell below the largest rotation (0.316). B2 positions were about 850 to 1,050 pixels lower than B4 in the retained pairs. After seeing this failure we let the second offset depend on the star position measured on B2. In the same convention as above,

```
q_adjusted = q + 0.005 * (x2 - x - 175, y2 - y - 203)
```

We retained the original B4 prediction, both numerical slopes and the rotation control. The modified rule recovered all five pilot stars. This is an exploratory fit. The pivot values represent typical UDS geometry.

We recorded the modified test before retrieving 30 additional frames for 16 different targets with G below 20.5. Candidate selection required both footprint polygons to contain the source. We chose the closest detector center per chip within each program and then the pair with the smaller maximum separation. We excluded any pair sharing a pilot exposure. Of 15 COSMOS targets and one GOODS-South target, ten passed the unchanged selection, all in COSMOS. The six without a unique match include the GOODS-South target. No result is claimed for that field. The detectors and observing programs remain shared. JADES GO 1180 supplied the two GOODS-South frames via MAST.

| Additional COSMOS stars | Both signs | Median | Largest control |
| --- | --- | --- | --- |
| Fixed, all | 3/10 | −0.159 | 0.042 |
| Adjusted, all | 10/10 | 2.178 | 0.152 |
| Fixed, bright | 2/9 | −0.295 | 0.012 |
| Adjusted, bright | 9/9 | 2.258 | 0.165 |

The fixed 0.30″ spacing only describes a particular pointing geometry. The two detector offsets have separate position dependence. The sample remains small and the adjusted prescription is empirical.

## Reproduction

Run `python replay.py` here with NumPy and pandas to calculate the sign counts and the median weaker response at each angle. The test checks that the COSMOS pilot and subsequent test use disjoint sets of target IDs and exposures. The filter implementations are in `checkghost.py` and `diagnostic.py`. The selection notes in `replication.txt` refer to the source files at the time of the test.

The [complete image reconstruction at the recorded commit](https://github.com/VictorLiwentao/skydex/tree/1b116930212916c62e7d8ad556b6c0f87b34ec5a/findings/code/webb-nircam-false-motion) includes the MAST exposure receipts, cutout preparation, pixel checks and full methods for the 73 UDS and 44 additional exposures. References above to files outside this directory refer to that supplement.
