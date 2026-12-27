---
id: nine-nebulae-around-stars-hendrik
name: Nebula around a fast, dusty star in Pavo, and gas or dust around eight more stars
short_description: 'Probably uncatalogued: a filamentary shell, four small nebulae, an oxygen trail, two bow shocks, a helium source'
claim: 'A filamentary shell about 60 arcsec across surrounds the dusty star Gaia DR3 6419661095912434944 in Pavo and may be a planetary nebula around an old binary. Seven hot stars show glowing gas or warm dust that we did not find in catalogs: V3929 Sgr, KUV 03459+0037, WDJ2238+6400 and KPD 0553+1755 have nebulae, GD 300 an [O III] trail, BD+14 3763 and BD+63 1907 bow shocks at 22 micron. WISEA J114826.67-183022.7 has a strong helium line and warm dust 42 degrees from the Galactic plane, probably a compact planetary nebula.'
claim_type: new candidates
status: candidate
kind: nebula-candidates
uat:
- Planetary nebulae
- Symbiotic binary stars
- High-velocity stars
- Emission nebulae
- Stellar bow shocks
- White dwarf stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/nine-nebulae-around-stars-hendrik/pavo-nebula-field.webp
  cutouts:
  - src: findings/assets/nine-nebulae-around-stars-hendrik/pavo-nebula-field.webp
    label: Legacy Surveys image in g, r and z, 92 arcsec wide, north up, east left. The dusty star is the bright one inside the shell. The saturated cores of the two bright stars are filled in
  - src: findings/assets/nine-nebulae-around-stars-hendrik/pavo-nebula-visible.webp
    label: Visible light, 131 arcsec wide, north up
  - src: findings/assets/nine-nebulae-around-stars-hendrik/pavo-nebula-nuv.webp
    label: GALEX near ultraviolet, same field
  - src: findings/assets/nine-nebulae-around-stars-hendrik/pavo-nebula-fuv.webp
    label: GALEX far ultraviolet, same field, smoothed
  cutout_label: Legacy Surveys image in g, r and z, 92 arcsec wide, north up, east left. The dusty star is the bright one inside the shell. The saturated cores of the two bright stars are filled in
  crosshair: false
  fov_arcsec: 92
  survey: auto
coords:
  ra_deg: 279.28539
  dec_deg: -70.77148
  epoch_mjd: 57388.0
identifiers:
- Gaia DR3 6419661095912434944
- WISE J183708.52-704617.2
- V3929 Sgr
- GD 300
- KUV 03459+0037
- WDJ2238+6400
- KPD 0553+1755
- BD+14 3763
- BD+63 1907
- WISEA J114826.67-183022.7
summary_rows:
- label: Nebula size
  value: about 60 arcsec
  dim: 1.3 pc at the distance of the star
- label: Nebula brightness
  value: g 18.6, r 17.7
  dim: AB, areas under stars filled with the mean
- label: Distance of the star
  value: 4.6 kpc
  dim: Gaia parallax 0.216 +- 0.011 mas
- label: Speed across the sky
  value: about 310 km/s
  dim: proper motion 14.2 mas per year
- label: Dust
  value: W1-W2 = 0.89
  dim: flux still rising at 5 micron
- label: V3929 Sgr
  value: bent chain of H-alpha knots out to 56 arcsec
  dim: 275.2453 -26.8072
- label: GD 300
  value: '[O III] trail of about 22 arcmin opposite to the motion'
  dim: 148.8306 +51.6160
- label: KUV 03459+0037
  value: '[O III] bubble about 20 arcmin wide'
  dim: 57.1306 +0.7712
- label: WDJ2238+6400
  value: lit cloud edge 1 to 2 arcmin south of the star
  dim: 339.5480 +64.0004
- label: KPD 0553+1755
  value: nebula about 15 arcmin wide with two arcs
  dim: 89.0097 +17.9370
- label: BD+14 3763
  value: 22 micron arc, star moves at 41 km/s
  dim: 285.9055 +14.9401
- label: BD+63 1907
  value: 22 micron arc, star moves at 57 km/s
  dim: 344.1101 +64.4650
viewer_data:
  export_pill: SPHEREx spectrum of the star
  plot:
    mode: scatter
    x_label: Wavelength (micron)
    y_label: Flux (mJy)
    series:
    - label: Star, binned
      color: '#c98a1b'
      style: points
      points:
      - - 0.754
        - 39.2
      - - 0.764
        - 44.6
      - - 0.774
        - 41.4
      - - 0.784
        - 40.8
      - - 0.794
        - 44.6
      - - 0.804
        - 44.6
      - - 0.815
        - 45.2
      - - 0.825
        - 46.9
      - - 0.836
        - 48.2
      - - 0.847
        - 46.7
      - - 0.869
        - 47.0
      - - 0.891
        - 49.0
      - - 0.914
        - 50.3
      - - 0.926
        - 52.2
      - - 0.938
        - 51.2
      - - 0.95
        - 49.5
      - - 0.962
        - 49.5
      - - 0.975
        - 51.1
      - - 1.0
        - 51.0
      - - 1.013
        - 51.8
      - - 1.026
        - 55.1
      - - 1.039
        - 58.0
      - - 1.053
        - 56.2
      - - 1.066
        - 55.1
      - - 1.08
        - 54.3
      - - 1.094
        - 56.8
      - - 1.108
        - 57.1
      - - 1.123
        - 62.0
      - - 1.137
        - 55.1
      - - 1.152
        - 55.0
      - - 1.167
        - 54.0
      - - 1.182
        - 56.6
      - - 1.197
        - 53.1
      - - 1.212
        - 62.2
      - - 1.228
        - 65.1
      - - 1.244
        - 57.0
      - - 1.26
        - 59.6
      - - 1.276
        - 55.2
      - - 1.293
        - 56.8
      - - 1.309
        - 61.2
      - - 1.326
        - 66.9
      - - 1.343
        - 73.8
      - - 1.361
        - 63.7
      - - 1.378
        - 62.9
      - - 1.396
        - 66.1
      - - 1.414
        - 68.0
      - - 1.432
        - 68.7
      - - 1.451
        - 60.0
      - - 1.469
        - 72.2
      - - 1.488
        - 72.9
      - - 1.508
        - 67.4
      - - 1.547
        - 76.1
      - - 1.587
        - 69.6
      - - 1.628
        - 69.4
      - - 1.649
        - 75.2
      - - 1.67
        - 68.4
      - - 1.714
        - 65.7
      - - 1.758
        - 73.1
      - - 1.781
        - 69.1
      - - 1.804
        - 68.9
      - - 1.827
        - 65.8
      - - 1.851
        - 72.9
      - - 1.875
        - 73.4
      - - 1.899
        - 74.0
      - - 1.924
        - 71.3
      - - 1.948
        - 72.6
      - - 1.974
        - 65.8
      - - 1.999
        - 64.7
      - - 2.025
        - 66.2
      - - 2.051
        - 65.6
      - - 2.077
        - 68.8
      - - 2.104
        - 65.0
      - - 2.131
        - 69.8
      - - 2.159
        - 65.6
      - - 2.187
        - 68.2
      - - 2.215
        - 65.9
      - - 2.243
        - 61.5
      - - 2.272
        - 57.1
      - - 2.302
        - 60.4
      - - 2.331
        - 67.9
      - - 2.392
        - 59.8
      - - 2.454
        - 71.1
      - - 2.486
        - 71.1
      - - 2.518
        - 73.8
      - - 2.583
        - 74.6
      - - 2.65
        - 76.0
      - - 2.719
        - 75.8
      - - 2.754
        - 83.1
      - - 2.79
        - 79.9
      - - 2.826
        - 87.0
      - - 2.862
        - 81.4
      - - 2.899
        - 80.2
      - - 2.937
        - 80.9
      - - 2.975
        - 84.5
      - - 3.052
        - 82.8
      - - 3.131
        - 79.4
      - - 3.213
        - 79.7
      - - 3.296
        - 78.5
      - - 3.382
        - 77.9
      - - 3.425
        - 85.3
      - - 3.469
        - 87.4
      - - 3.514
        - 88.5
      - - 3.56
        - 83.7
      - - 3.606
        - 90.7
      - - 3.652
        - 83.2
      - - 3.747
        - 86.8
      - - 3.844
        - 91.3
      - - 3.894
        - 91.2
      - - 3.944
        - 101.2
      - - 3.995
        - 95.5
      - - 4.047
        - 100.7
      - - 4.099
        - 96.9
      - - 4.152
        - 97.3
      - - 4.205
        - 100.3
      - - 4.26
        - 101.0
      - - 4.314
        - 101.1
      - - 4.37
        - 103.2
      - - 4.427
        - 99.8
      - - 4.484
        - 105.6
      - - 4.542
        - 102.4
      - - 4.6
        - 107.5
      - - 4.66
        - 102.8
      - - 4.72
        - 107.2
      - - 4.781
        - 109.6
      - - 4.842
        - 107.6
      - - 4.905
        - 111.8
      - - 4.968
        - 110.8
reproduce:
  command: python3 findings/code/nine-nebulae-around-stars-hendrik/analyze.py
  files:
  - path: findings/code/nine-nebulae-around-stars-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/nine-nebulae-around-stars-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/nine-nebulae-around-stars-hendrik/README.md
    label: What each folder contains
  - path: findings/code/nine-nebulae-around-stars-hendrik/pavo-nebula/analyze.py
    label: 'pavo-nebula: Nebula brightness and kinematics (needs numpy)'
  - path: findings/code/nine-nebulae-around-stars-hendrik/pavo-nebula/decam_griz.csv
    label: 'pavo-nebula: Legacy Surveys cutouts in g, r, i, z'
  - path: findings/code/nine-nebulae-around-stars-hendrik/pavo-nebula/spherex_star.csv
    label: 'pavo-nebula: SPHEREx spectrum of the star'
  - path: findings/code/nine-nebulae-around-stars-hendrik/nebulae-bowshocks/analyze.py
    label: 'nebulae-bowshocks: Stacks the line fluxes (needs numpy)'
  - path: findings/code/nine-nebulae-around-stars-hendrik/nebulae-bowshocks/sdss_fibres.csv
    label: 'nebulae-bowshocks: Line flux per SDSS spectrum'
  - path: findings/code/nine-nebulae-around-stars-hendrik/nebulae-bowshocks/catalog.csv
    label: 'nebulae-bowshocks: Machine-readable list'
  - path: findings/code/nine-nebulae-around-stars-hendrik/compact-helium-nebula/analyze.py
    label: 'compact-helium-nebula: Helium line against its surroundings (standard library only)'
  - path: findings/code/nine-nebulae-around-stars-hendrik/compact-helium-nebula/spherex.csv
    label: 'compact-helium-nebula: SPHEREx photometry of the object and two comparison stars'
  repo: null
  data_inputs: Legacy Surveys DR10 images, GALEX GR6/7 images, SPHEREx DR1 images, Gaia DR3. SDSS DR17 spectra, VPHAS+ DR4, IPHAS DR2, AllWISE and Northern Sky Narrowband Survey images. Single SPHEREx exposures from IRSA, AllWISE magnitudes, Legacy Surveys images.
credit:
  observed_by: Legacy Surveys, GALEX, SPHEREx, Gaia
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search for ionized gas in 2,126 Legacy Surveys fields
data:
  survey: Legacy Surveys, GALEX, SPHEREx, Gaia, SDSS; VPHAS+; IPHAS; WISE
  release: DR10, GR6/7, DR1, DR3; SDSS DR17; VPHAS+ DR4; IPHAS DR2; AllWISE; quick release exposures
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - Strasbourg-ESO and MASH planetary nebula catalogs
  - Chornay and Walton 2021 (central stars for the HASH nebulae)
  - NED
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex
  - web search
  - Skydex main and pull requests, by position
  - HASH extract
  - list of 586 amateur nebula candidates
  - Corradi et al. 1999
  - Kobulnicky 2016/2017/2019
  - Milky Way Project DR2
  - E-BOSS
  - arXiv and web search
  - Chornay and Walton Gaia lists of planetary nebulae
  - OpenAlex full text
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: 'Nebula around a fast, dusty star in Pavo, probably uncatalogued: The star is entry 241 in the R Coronae Borealis candidate list of Tisserand et al. (2020). No mention of the nebula found. SIMBAD and HASH could not be reached. Gas around seven hot stars: None of the seven was found. BD+63 1907 is a row in the scan table of gaia-dr4-runaway-bow-shocks, not flagged there as a bow shock. SIMBAD and the HASH website could not be reached. WISEA J114826.67-183022.7: NED only knows the WISE source. No report of the lines found. SIMBAD and the HASH nebula database could not be queried, so an existing entry there is possible.'
reported_to: not yet
batch_count: 9
---

## Plain-language summary
Stars near the end of their life throw off gas, and hot stars make gas around them glow. We found nine such cases that seem to be missing from the catalogs. The most beautiful one is a veil of gas around an orange star in the southern sky that races through the outskirts of the Milky Way.

## Evidence

### Nebula around a fast, dusty star in Pavo, probably uncatalogued
A filamentary shell about 60 arcsec across surrounds Gaia DR3 6419661095912434944 (G = 12.7) in Pavo. It is bright in g and r, faint in i and z, and clearly detected in both GALEX ultraviolet bands, as expected for ionized gas. The star is a cool star with warm dust at 4.6 kpc, 1.9 kpc below the Galactic plane, and moves at about 310 km/s across the sky. It is too cool to ionize the gas, so a hot companion is likely. The object may be a planetary nebula around an old halo or thick disk binary.

- **Real nebula.** The same shell appears in the g, r and z images and independently in both GALEX bands.
- **Gas, not reflected light.** The nebula is brightest in r, about one magnitude fainter in g, and more than a magnitude fainter in i and z. This fits H alpha and [O III] emission.
- **The star.** Gaia lists weak H alpha emission. The SPHEREx spectrum shows a cool star that peaks near 1.6 micron, with a dip at 2.3 micron where carbon monoxide absorbs, and dust that takes over beyond 2.5 micron.
- **Steady dust.** NEOWISE shows only changes within 0.08 magnitudes between 2014 and 2024.
- **Motion.** The brightest edge of the shell lies northwest of the star, the direction in which the star moves. This may be gas running into the interstellar medium.

**What it could be.**
- **Planetary nebula around a binary:** the simplest explanation, with a hot white dwarf hidden next to the cool star, similar to a yellow symbiotic star.
- **Shell of a dying star:** possible for a star that has just left the giant branch, but then the source of ionization is missing.
- **Nova shell:** less likely at a size of more than one parsec.

### Gas around seven hot stars
Seven hot stars show glowing gas or warm dust that was not found in the catalogs that could be reached. V3929 Sgr has a bent chain of H-alpha knots, where a 1999 search reported no nebula. The fast subdwarf GD 300 has an [O III] trail opposite to its motion, confirmed with SDSS spectra. KUV 03459+0037, WDJ2238+6400 and KPD 0553+1755 light up gas around them. BD+14 3763 and BD+63 1907 have 22 micron bow shocks. Origin and ownership of the gas are not proven.

- **V3929 Sgr.** The chain is in two VPHAS+ exposures on different detectors at about 20 sigma each, and faintly on an old photographic plate.
- **GD 300.** SDSS spectra of unrelated objects in the direction of the trail contain [O III] at 8.3 and 4.4 sigma. The other three directions contain none.
- **KUV 03459+0037.** The [O III] light in SDSS spectra falls with distance from the star and is gone beyond 30 arcmin.
- **WDJ2238+6400 and KPD 0553+1755.** Both nebulae are in three narrow-band filters and in IPHAS H-alpha.
- **Bow shocks.** In both cases the 22 micron arc lies on the side the star is moving to.

![V3929 Sgr: VPHAS+ H-alpha minus r, 76 by 140 arcsec, star at the right edge, north up, east left](findings/assets/nine-nebulae-around-stars-hendrik/nebulae-bowshocks-v3929.webp)

![WDJ2238+6400: IPHAS H-alpha minus r, lit cloud edge south of the star, 8 arcmin wide, north up](findings/assets/nine-nebulae-around-stars-hendrik/nebulae-bowshocks-wd2238.webp)

![BD+63 1907: WISE 22 micron, 6 arcmin wide, star at the centre, north up](findings/assets/nine-nebulae-around-stars-hendrik/nebulae-bowshocks-bd63.webp)

### WISEA J114826.67-183022.7
WISEA J114826.67-183022.7 shows a strong helium line at 1.083 microns, Paschen hydrogen lines, a 3.3 micron dust band and warm dust in SPHEREx spectra. All lines sit at zero redshift, so it belongs to the Milky Way. A young compact planetary nebula at 42 degrees Galactic latitude fits best. A helium-rich star with a dust shell is also possible.

- **Two passes.** The helium line has the same strength in both SPHEREx passes.
- **Comparison stars.** Two stars in the same exposures show nothing at this wavelength.
- **Not from Earth's air.** An empty spot in the same exposures stays dark, which rules out glow from the upper atmosphere.
- **Dust.** The brightness rises more than a hundredfold from 1 to 12 microns.

![SPHEREx at 1.08 microns, helium line](findings/assets/nine-nebulae-around-stars-hendrik/compact-helium-nebula-a2.webp)

![SPHEREx at 1.03 microns, 2 arcmin wide](findings/assets/nine-nebulae-around-stars-hendrik/compact-helium-nebula-a1.webp)

![SPHEREx at 1.14 microns](findings/assets/nine-nebulae-around-stars-hendrik/compact-helium-nebula-a3.webp)

## Limits

### Nebula around a fast, dusty star in Pavo, probably uncatalogued
- There is no spectrum of the nebula or the star. The gas emission follows from colors.
- The star does not sit in the center of the shell. A chance alignment is not excluded.
- SIMBAD and the HASH catalog were offline during the check, so a known entry there is possible.

### Gas around seven hot stars
- The quoted errors are statistical. Empty directions around GD 300 scatter down to -4 sigma, so the true uncertainty is larger.
- V3929 Sgr itself is listed as a nebula in old catalogs (Hen 2-390) because of its emission lines. The extended chain is not described there.
- None of the nebulae has its own spectrum with a velocity.
- GD 300: a chance alignment with an unrelated gas filament is not excluded.
- KPD 0553+1755: that the star belongs to the nebula rests on position and motion only.
- BD+14 3763: the arc fits the motion at 22 micron, but is 60 degrees off at 12 micron.
- The [O III] images come from the Northern Sky Narrowband Survey and are not included here because of their license.

### WISEA J114826.67-183022.7
- The distance is unknown.
- There is no optical spectrum yet. A helium-rich star with a dust shell would look similar at this resolution.
- SIMBAD and HASH could not be queried.

## Confidence

### Nebula around a fast, dusty star in Pavo, probably uncatalogued
- **Real nebula:** very high.
- **Ionized gas:** high.
- **Belongs to the star:** likely.
- **Planetary nebula:** plausible, needs a spectrum.

### Gas around seven hot stars
Judgment calls, not computed probabilities.
- **The gas and dust are real:** very high, GD 300 high.
- **They belong to the stars:** high for KUV 03459+0037, WDJ2238+6400 and the bow shocks, medium for the others.
- **They are new:** medium, because SIMBAD and HASH could not be checked.

### WISEA J114826.67-183022.7
- **The lines are real and at zero redshift:** very high.
- **Young planetary nebula:** possible to likely.

## What would help

### Nebula around a fast, dusty star in Pavo, probably uncatalogued
A long-slit spectrum through the star and the bright northwestern rim, covering 4800 to 6800 Angstrom, would settle the nature of the gas and show signs of a hot companion.

### Gas around seven hot stars
- **Spectra** of the V3929 Sgr knots would show whether they are moving away from the star.
- **Velocities along the GD 300 trail** would test whether it belongs to the star.

### WISEA J114826.67-183022.7
One optical spectrum. Lines of oxygen and nitrogen would confirm a nebula.

## Reproduce
- `python3 findings/code/nine-nebulae-around-stars-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
