---
id: two-deep-co-absorption-galaxies-hendrik
name: 'IRAS 12585+4317 and IRAS 07449-5446: two galaxy nuclei behind very deep carbon monoxide bands'
batch_count: 2
short_description: SPHEREx shows CO bands that remove about 75 to 80 percent of the light near 4.6 to 4.7 micron, a sign of buried nuclei
claim: SPHEREx spectra of two nearby infrared galaxies show very deep absorption in the fundamental band of carbon monoxide. In IRAS 12585+4317 (z = 0.0592) about 80% of the light is missing, and there is a second dip from carbon dioxide. In IRAS 07449-5446 (z = 0.0311) about 75% is missing. The bands appear in both passes of the survey and sit where the known redshifts put them. Such depth needs dense, warm gas in front of a small bright source, most likely a buried active nucleus.
claim_type: new analysis of known objects
status: candidate
kind: buried-galaxy-nucleus
uat:
- Infrared galaxies
- Active galactic nuclei
- Molecular gas
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/two-deep-co-absorption-galaxies-hendrik/field.webp
  cutouts:
  - src: findings/assets/two-deep-co-absorption-galaxies-hendrik/field.webp
    label: IRAS 12585+4317 in the Legacy Surveys, 79 arcsec wide, north up, east left
  - src: findings/assets/two-deep-co-absorption-galaxies-hendrik/co-short.webp
    label: IRAS 07449-5446 in SPHEREx near 4.57 micron, 120 arcsec wide
  - src: findings/assets/two-deep-co-absorption-galaxies-hendrik/co-inside.webp
    label: Same scale near 4.78 micron, inside the CO band
  - src: findings/assets/two-deep-co-absorption-galaxies-hendrik/co-long.webp
    label: Same scale near 4.97 micron
  cutout_label: IRAS 12585+4317 in the Legacy Surveys, 79 arcsec wide, north up, east left
  crosshair: true
  fov_arcsec: 79
  survey: auto
coords:
  ra_deg: 195.2026
  dec_deg: 43.018
  epoch_mjd: 60900.0
identifiers:
- IRAS 12585+4317
- IRAS 07449-5446
summary_rows:
- label: IRAS 12585+4317 (195.2026 +43.0180)
  value: z = 0.0592, about 5.3 to 1.0 mJy
  dim: plus CO2 near 4.27 micron at rest
- label: IRAS 07449-5446 (116.5126 -54.9000)
  value: z = 0.0311, about 100 to 25 mJy
  dim: both branches of the band separated
- label: Comparison star, 53 arcsec away
  value: no band
  dim: same exposures as IRAS 07449-5446
viewer_data:
  export_pill: SPHEREx spectra
  plot:
    mode: scatter
    x_label: Rest wavelength (micron)
    y_label: Flux density (4.38 to 4.45 micron = 1)
    series:
    - label: IRAS 12585+4317
      color: '#c98a1b'
      style: points
      points:
      - - 3.9672
        - 0.545
      - - 3.9986
        - 0.555
      - - 4.0013
        - 0.712
      - - 4.0329
        - 0.631
      - - 4.0356
        - 0.675
      - - 4.0674
        - 0.662
      - - 4.0702
        - 0.739
      - - 4.1022
        - 0.671
      - - 4.1047
        - 0.66
      - - 4.1159
        - 0.696
      - - 4.1398
        - 0.905
      - - 4.1511
        - 0.769
      - - 4.1611
        - 0.75
      - - 4.1751
        - 0.861
      - - 4.1907
        - 0.894
      - - 4.2017
        - 0.834
      - - 4.219
        - 0.716
      - - 4.2191
        - 0.659
      - - 4.2191
        - 0.609
      - - 4.2206
        - 0.754
      - - 4.2304
        - 0.742
      - - 4.2312
        - 0.677
      - - 4.2491
        - 0.669
      - - 4.2612
        - 0.571
      - - 4.2616
        - 0.573
      - - 4.2797
        - 0.503
      - - 4.2797
        - 0.508
      - - 4.2797
        - 0.589
      - - 4.2919
        - 0.744
      - - 4.2922
        - 0.811
      - - 4.3105
        - 0.821
      - - 4.3105
        - 0.85
      - - 4.3105
        - 0.866
      - - 4.3234
        - 0.957
      - - 4.3234
        - 0.927
      - - 4.3417
        - 0.985
      - - 4.3548
        - 0.986
      - - 4.355
        - 0.953
      - - 4.355
        - 0.921
      - - 4.3732
        - 0.893
      - - 4.3867
        - 1.0
      - - 4.3868
        - 0.969
      - - 4.3868
        - 1.01
      - - 4.3869
        - 1.063
      - - 4.4054
        - 1.002
      - - 4.4189
        - 0.989
      - - 4.4189
        - 0.991
      - - 4.4193
        - 1.076
      - - 4.4376
        - 0.982
      - - 4.4511
        - 0.913
      - - 4.4511
        - 0.805
      - - 4.4516
        - 1.049
      - - 4.4694
        - 0.831
      - - 4.4832
        - 0.767
      - - 4.4837
        - 0.776
      - - 4.5153
        - 0.466
      - - 4.5159
        - 0.543
      - - 4.5339
        - 0.394
      - - 4.548
        - 0.361
      - - 4.5485
        - 0.35
      - - 4.5664
        - 0.187
      - - 4.5807
        - 0.183
      - - 4.5813
        - 0.212
      - - 4.5992
        - 0.169
      - - 4.6142
        - 0.188
      - - 4.615
        - 0.168
      - - 4.6331
        - 0.23
      - - 4.6481
        - 0.469
      - - 4.6486
        - 0.53
      - - 4.6671
        - 0.497
      - - 4.6822
        - 0.525
      - - 4.6824
        - 0.498
      - - 4.7011
        - 0.424
      - - 4.7161
        - 0.421
      - - 4.7269
        - 0.34
      - - 4.7269
        - 0.341
      - - 4.7269
        - 0.432
    - label: IRAS 07449-5446
      color: '#c8432b'
      style: points
      points:
      - - 4.0857
        - 0.755
      - - 4.0985
        - 0.697
      - - 4.0986
        - 0.764
      - - 4.1208
        - 0.782
      - - 4.1211
        - 0.795
      - - 4.1338
        - 0.806
      - - 4.134
        - 0.799
      - - 4.1562
        - 0.78
      - - 4.1565
        - 0.8
      - - 4.1691
        - 0.825
      - - 4.1693
        - 0.758
      - - 4.1914
        - 0.913
      - - 4.1917
        - 0.805
      - - 4.205
        - 0.785
      - - 4.2272
        - 0.754
      - - 4.2274
        - 0.84
      - - 4.2409
        - 0.833
      - - 4.2634
        - 0.818
      - - 4.277
        - 0.82
      - - 4.2771
        - 0.778
      - - 4.2926
        - 0.823
      - - 4.2927
        - 0.825
      - - 4.2999
        - 0.832
      - - 4.3233
        - 0.882
      - - 4.3303
        - 0.875
      - - 4.3615
        - 0.91
      - - 4.3858
        - 0.962
      - - 4.3929
        - 1.035
      - - 4.4176
        - 1.061
      - - 4.4247
        - 0.958
      - - 4.4492
        - 0.999
      - - 4.4492
        - 1.001
      - - 4.4569
        - 0.906
      - - 4.4571
        - 0.927
      - - 4.4814
        - 0.876
      - - 4.4815
        - 0.851
      - - 4.4894
        - 0.818
      - - 4.4895
        - 0.882
      - - 4.5141
        - 0.823
      - - 4.5143
        - 0.748
      - - 4.5221
        - 0.715
      - - 4.5223
        - 0.682
      - - 4.5469
        - 0.54
      - - 4.5471
        - 0.507
      - - 4.5549
        - 0.431
      - - 4.5552
        - 0.433
      - - 4.5803
        - 0.272
      - - 4.5804
        - 0.295
      - - 4.5805
        - 0.274
      - - 4.5884
        - 0.249
      - - 4.6139
        - 0.226
      - - 4.6141
        - 0.229
      - - 4.6141
        - 0.222
      - - 4.6215
        - 0.251
      - - 4.6475
        - 0.351
      - - 4.6476
        - 0.358
      - - 4.6477
        - 0.365
      - - 4.655
        - 0.38
      - - 4.6811
        - 0.285
      - - 4.6811
        - 0.28
      - - 4.6885
        - 0.258
      - - 4.6906
        - 0.252
      - - 4.6907
        - 0.255
      - - 4.7148
        - 0.253
      - - 4.7148
        - 0.261
      - - 4.7225
        - 0.282
      - - 4.7248
        - 0.292
      - - 4.7249
        - 0.278
      - - 4.7496
        - 0.51
      - - 4.7496
        - 0.507
      - - 4.757
        - 0.581
      - - 4.7594
        - 0.614
      - - 4.7595
        - 0.596
      - - 4.7844
        - 0.831
      - - 4.7845
        - 0.798
      - - 4.7942
        - 0.912
      - - 4.7943
        - 0.907
      - - 4.8052
        - 0.917
      - - 4.8054
        - 0.911
      - - 4.8198
        - 1.044
      - - 4.8199
        - 0.906
      - - 4.8291
        - 0.986
      - - 4.8293
        - 1.032
      - - 4.8401
        - 0.993
      - - 4.8552
        - 0.977
reproduce:
  command: python3 findings/code/two-deep-co-absorption-galaxies-hendrik/analyze.py
  files:
  - path: findings/code/two-deep-co-absorption-galaxies-hendrik/analyze.py
    label: Depth of the CO band (standard library only)
  - path: findings/code/two-deep-co-absorption-galaxies-hendrik/spherex.csv
    label: SPHEREx photometry per exposure
  - path: findings/code/two-deep-co-absorption-galaxies-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: SPHEREx quick release cutouts from IRSA.
credit:
  observed_by: SPHEREx (NASA/JPL-Caltech, IPAC), Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search of SPHEREx spectra over the whole sky
data:
  survey: SPHEREx
  release: SPHEREx quick release
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - NED
  - SIMBAD
  - AKARI sample of CO bands (Baba et al. 2018)
  - OpenAlex
  - arXiv
  result: Both galaxies are cataloged with redshifts, and SIMBAD lists IRAS 12585+4317 as a Seyfert 2 galaxy. No earlier report of their CO bands found.
reported_to: not yet
---

## Plain-language summary
In visible light these two galaxies look ordinary. In infrared light a wide gap opens in their spectra, because carbon monoxide gas swallows most of the light there. That works only if dense, warm gas sits right in front of a small and very bright source. So something compact is hidden in both centers, most likely a black hole that swallows a lot of gas while almost completely wrapped up.

## Evidence
- **Very deep.** About 80% and 75% of the light is missing inside the band.
- **Right place.** The bands sit at the wavelength of carbon monoxide for the known redshifts.
- **Repeated.** Both passes of the survey show the same depth.
- **Not the instrument.** A star in the same exposures as IRAS 07449-5446 shows no gap.
- **Second molecule.** IRAS 12585+4317 also shows a dip near 4.27 micron at rest, where carbon dioxide absorbs.

## Limits
- SPHEREx does not separate single lines, so temperature and amount of the gas stay open.
- The level without absorption is interpolated. For IRAS 12585+4317 the long side of the band is outside the range of SPHEREx.
- Deep bands of this kind are known from a small number of galaxies. New here are these two objects.

## Confidence
- **The bands are real:** very high.
- **Buried active nucleus:** very likely for IRAS 12585+4317, a known Seyfert 2 galaxy, and likely for IRAS 07449-5446. There, a very dense star cluster is not excluded.

## What would help
A high-resolution spectrum near 4.8 micron, for example with JWST or a large ground telescope.
