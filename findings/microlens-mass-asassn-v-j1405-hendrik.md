---
id: microlens-mass-asassn-v-j1405-hendrik
name: 'ASASSN-V J140509.49-475134.9: unreported microlensing event of 2015 with a measured lens mass of 0.7 solar masses, probably a white dwarf'
short_description: 25-fold brightening in Gaia DR4, and the star moves on the sky exactly as a lens predicts
claim: The cataloged young variable star ASASSN-V J140509.49-475134.9 was gravitationally lensed in October 2015. Gaia DR4 shows a 25-fold brightening without color change and a shift of the star in the direction predicted by the light curve. Together they give a lens of about 0.7 to 0.8 solar masses at roughly 1 kpc. The lens adds little light, so it is probably a single white dwarf.
claim_type: reclassification of a known object
status: candidate
kind: microlensing-event
uat:
- Gravitational microlensing
- White dwarf stars
- Astrometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/microlens-mass-asassn-v-j1405-hendrik/field.webp
  cutouts:
  - src: findings/assets/microlens-mass-asassn-v-j1405-hendrik/field.webp
    label: The background star in the box, SkyMapper color image, 79 arcsec wide
  cutout_label: The background star in the box, SkyMapper color image, 79 arcsec wide
  crosshair: true
  fov_arcsec: 79
  survey: auto
coords:
  ra_deg: 211.28948
  dec_deg: -47.8597
  epoch_mjd: 57299.1
identifiers:
- ASASSN-V J140509.49-475134.9
- Gaia DR4 6094197820076279936
summary_rows:
- label: Light curve
  value: peak October 2015, G 14.88 to 11.35, Einstein time 134 +- 10 days
  dim: color unchanged
- label: Shift on the sky
  value: Einstein radius 2.2 +- 0.2 mas
  dim: chi2 255 without lens, 117 with lens, 127 transits
- label: Lens
  value: 0.7 to 0.8 solar masses, about 1 kpc away
  dim: microlensing parallax 0.36 to 0.37
viewer_data:
  export_pill: Gaia DR4 light curve
  plot:
    mode: scatter
    x_label: Year
    y_label: Gaia G magnitude (brighter is up)
    invert_y: true
    series:
    - label: Gaia G
      color: '#c98a1b'
      style: points
      points:
      - - 2015.0076
        - 14.871
      - - 2015.0628
        - 14.866
      - - 2015.063
        - 14.867
      - - 2015.1483
        - 14.864
      - - 2015.4866
        - 14.639
      - - 2015.4873
        - 14.639
      - - 2015.5544
        - 14.408
      - - 2015.5549
        - 14.405
      - - 2015.639
        - 13.817
      - - 2015.6392
        - 13.816
      - - 2015.7596
        - 11.354
      - - 2015.7601
        - 11.374
      - - 2015.7603
        - 11.37
      - - 2015.7607
        - 11.384
      - - 2015.7609
        - 11.387
      - - 2015.7614
        - 11.402
      - - 2015.7616
        - 11.406
      - - 2015.7621
        - 11.423
      - - 2015.7623
        - 11.433
      - - 2015.7628
        - 11.45
      - - 2015.763
        - 11.445
      - - 2015.7637
        - 11.479
      - - 2015.7642
        - 11.489
      - - 2015.7649
        - 11.512
      - - 2015.7651
        - 11.55
      - - 2015.7655
        - 11.54
      - - 2015.7657
        - 11.543
      - - 2015.7662
        - 11.565
      - - 2015.7664
        - 11.572
      - - 2015.7669
        - 11.594
      - - 2015.7671
        - 11.6
      - - 2015.7678
        - 11.615
      - - 2016.0342
        - 14.215
      - - 2016.0344
        - 14.216
      - - 2016.1774
        - 14.653
      - - 2016.5169
        - 14.867
      - - 2016.5961
        - 14.869
      - - 2016.5963
        - 14.869
      - - 2017.0619
        - 14.878
      - - 2017.1398
        - 14.876
      - - 2017.14
        - 14.875
      - - 2017.2062
        - 14.868
      - - 2017.2064
        - 14.878
      - - 2017.5478
        - 14.887
      - - 2017.548
        - 14.876
      - - 2017.6362
        - 14.879
      - - 2017.6367
        - 14.877
      - - 2017.9587
        - 14.876
      - - 2017.9589
        - 14.878
      - - 2017.9868
        - 14.877
      - - 2017.987
        - 14.878
      - - 2017.9875
        - 14.881
      - - 2018.0902
        - 14.879
      - - 2018.1817
        - 14.878
      - - 2018.1819
        - 14.875
      - - 2018.2337
        - 14.877
      - - 2018.234
        - 14.877
      - - 2018.2344
        - 14.878
      - - 2018.4391
        - 14.877
      - - 2018.4398
        - 14.881
      - - 2018.44
        - 14.879
      - - 2018.4407
        - 14.878
      - - 2018.4412
        - 14.881
      - - 2018.4414
        - 14.874
      - - 2018.4419
        - 14.877
      - - 2018.4421
        - 14.89
      - - 2018.4425
        - 14.876
      - - 2018.4427
        - 14.876
      - - 2018.4432
        - 14.878
      - - 2018.4434
        - 14.876
      - - 2018.4441
        - 14.878
      - - 2018.4448
        - 14.874
      - - 2018.451
        - 14.877
      - - 2018.4517
        - 14.879
      - - 2018.4521
        - 14.879
      - - 2018.4523
        - 14.877
      - - 2018.4528
        - 14.88
      - - 2018.453
        - 14.868
      - - 2018.4535
        - 14.878
      - - 2018.4537
        - 14.877
      - - 2018.4542
        - 14.877
      - - 2018.4544
        - 14.876
      - - 2018.4549
        - 14.879
      - - 2018.4556
        - 14.876
      - - 2018.5787
        - 14.879
      - - 2018.5789
        - 14.876
      - - 2018.676
        - 14.862
      - - 2018.7233
        - 14.878
      - - 2018.9821
        - 14.879
      - - 2018.9823
        - 14.877
      - - 2019.0252
        - 14.877
      - - 2019.0254
        - 14.879
      - - 2019.1191
        - 14.878
      - - 2019.2304
        - 14.876
      - - 2019.2306
        - 14.877
      - - 2019.2311
        - 14.877
      - - 2019.2313
        - 14.878
      - - 2019.2318
        - 14.878
      - - 2019.232
        - 14.878
      - - 2019.2539
        - 14.875
      - - 2019.2544
        - 14.874
      - - 2019.2546
        - 14.877
      - - 2019.2551
        - 14.873
      - - 2019.2553
        - 14.875
      - - 2019.2558
        - 14.876
      - - 2019.256
        - 14.878
      - - 2019.2565
        - 14.873
      - - 2019.4584
        - 14.878
      - - 2019.4586
        - 14.877
      - - 2019.4591
        - 14.878
      - - 2019.4593
        - 14.875
      - - 2019.5104
        - 14.875
      - - 2019.5106
        - 14.876
      - - 2019.6285
        - 14.88
      - - 2019.7452
        - 14.877
      - - 2019.7457
        - 14.88
      - - 2019.7459
        - 14.878
      - - 2019.7464
        - 14.875
      - - 2019.7466
        - 14.879
      - - 2019.7471
        - 14.876
      - - 2019.7473
        - 14.877
      - - 2019.7478
        - 14.876
      - - 2019.7649
        - 14.875
      - - 2019.7651
        - 14.875
      - - 2019.7656
        - 14.875
      - - 2019.7658
        - 14.876
      - - 2019.7663
        - 14.876
      - - 2019.7665
        - 14.876
      - - 2019.767
        - 14.875
      - - 2019.7672
        - 14.875
      - - 2019.9632
        - 14.878
      - - 2019.9636
        - 14.879
      - - 2019.9638
        - 14.878
      - - 2020.013
        - 14.877
      - - 2020.0132
        - 14.878
reproduce:
  command: python3 findings/code/microlens-mass-asassn-v-j1405-hendrik/analyze.py
  files:
  - path: findings/code/microlens-mass-asassn-v-j1405-hendrik/analyze.py
    label: Test of the shift against the light curve (needs numpy)
  - path: findings/code/microlens-mass-asassn-v-j1405-hendrik/gaia_photometry.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/microlens-mass-asassn-v-j1405-hendrik/gaia_astrometry.csv
    label: Gaia DR4 epoch astrometry per transit
  - path: findings/code/microlens-mass-asassn-v-j1405-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Gaia DR4 epoch photometry from the public LSDB mirror and epoch astrometry from the ESA Gaia archive.
credit:
  observed_by: ESA Gaia, DPAC, LSDB, SkyMapper
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching all Gaia DR4 light curves for unreported brightenings
data:
  survey: Gaia
  release: DR4 epoch photometry and epoch astrometry
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - Gaia DR4 microlensing catalog
  - Gaia DR3 microlensing catalog
  - arXiv 2612.04044, 2612.06217, 2611.24561, 2609.10705 full text
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and Zenodo
  - web search
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: VSX lists the star as a young stellar object. It is not in the Gaia microlensing catalogs, and no report of a lensing event was found. SIMBAD and NED could not be queried.
reported_to: not yet
---

## Plain-language summary
In 2015 this ordinary star became 25 times brighter within months and then faded the same way, always keeping its color. An invisible star had passed almost exactly in front of it, and its gravity focused the light like a magnifying glass. At the same time the bright star seemed to shift on the sky by less than a thousandth of an arcsecond. Gaia measured that shift, and together with the light curve it gives the weight of the invisible star. A normal star this heavy should be visible, so it is probably a burnt-out white dwarf.

## Evidence
- **No color change.** BP-RP is the same at the peak and years later.
- **Shift in the predicted direction.** The light curve alone fixes the direction and timing of the shift. Only its size is free. The fit improves by about 138 in chi squared, and turning the direction by 90 degrees removes nearly all of that.
- **Two separate analyses.** A second fit with different code gave an Einstein radius of 2.26 +- 0.15 mas and a mass of 0.77 +- 0.05 solar masses.

Output of the script:
- 135 brightness points, baseline G 14.88, brightest 11.35 (26 times brighter), color 1.44 at peak and 1.44 later
- u0 > 0: 127 transits, chi2 without lens 255, with lens 117; Einstein radius 2.19 ± 0.19 mas; lens mass 0.72 solar masses; lens distance about 1.04 kpc
-   chi2 gain if the predicted direction is turned: 0 deg 138, 30 deg 76, 60 deg 9, 90 deg 8; sign at 0 deg as predicted
- u0 < 0: 127 transits, chi2 without lens 255, with lens 117; Einstein radius 2.16 ± 0.18 mas; lens mass 0.75 solar masses; lens distance about 1.10 kpc
-   chi2 gain if the predicted direction is turned: 0 deg 138, 30 deg 83, 60 deg 12, 90 deg 5; sign at 0 deg as predicted

## Limits
- The white dwarf is an inference from the missing light. A main-sequence star of this mass should add about 15 percent of the light at rest, and the separate fit finds 4 +- 3 percent.
- We added 0.11 mas of extra scatter to the positions to reach a normal chi squared.
- Gaia has only a few points on the rise and the fall, so the light curve errors matter. The mass error quoted by the script leaves them out.
- There is no spectrum of the bright star.

## Confidence
- **Microlensing event:** very high.
- **Lens mass between 0.6 and 0.9 solar masses:** high.
- **White dwarf:** likely.

## What would help
A joint fit with ASAS-SN photometry, a spectrum of the bright star, and high-resolution imaging in some years when both stars have moved apart.
