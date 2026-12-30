---
id: tic-26692196-orange-dwarf-eclipsing-pair
name: "TIC 26692196"
batch_count: null
short_description: "An orange dwarf about 2,900 light-years away, dimmed by a quarter every 47 hours, probably by a cooler companion"
claim: "TIC 26692196 (Gaia DR3 1891963094236655104) is a candidate detached eclipsing binary with an orbital period of 1.956854 d, a main eclipse about 24% deep and a second eclipse about 4% deep in ZTF r, both seen again in two TESS sectors."
claim_type: new discovery
status: candidate
kind: eclipsing-binary-candidate
uat:
  - Eclipsing binary stars
  - K dwarf stars
  - Variable stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-29"
viewer: data-plot
viewer_data:
  plot:
    mode: phase
    x_label: "Phase of the 1.9569 d orbit (0 = main eclipse)"
    y_label: "Relative brightness (1 = normal)"
    y_ref: 1
    series:
      - label: "ZTF r band, 2018 to 2025, binned"
        color: "#1d4ed8"
        style: points
        points:
        - [-0.2386, 1.008, 0.006]
        - [-0.2221, 1.011, 0.005]
        - [-0.1977, 1.008, 0.008]
        - [-0.1806, 1.004, 0.007]
        - [-0.1582, 0.995, 0.006]
        - [-0.1395, 1.000, 0.007]
        - [-0.1201, 0.993, 0.011]
        - [-0.0988, 0.987, 0.004]
        - [-0.0797, 0.984, 0.004]
        - [-0.0595, 0.995, 0.005]
        - [-0.0387, 0.992, 0.005]
        - [-0.0287, 0.995, 0.008]
        - [-0.0223, 0.985, 0.008]
        - [-0.0174, 0.921, 0.016]
        - [-0.0123, 0.868, 0.018]
        - [-0.0023, 0.753, 0.009]
        - [0.0031, 0.767, 0.007]
        - [0.0127, 0.859, 0.030]
        - [0.0180, 0.914, 0.011]
        - [0.0223, 0.993, 0.021]
        - [0.0280, 0.987, 0.018]
        - [0.0422, 1.009, 0.007]
        - [0.0616, 1.001, 0.006]
        - [0.0807, 0.979, 0.005]
        - [0.0971, 0.994, 0.009]
        - [0.1228, 0.994, 0.007]
        - [0.1410, 0.997, 0.006]
        - [0.1606, 0.988, 0.004]
        - [0.1793, 0.982, 0.008]
        - [0.2015, 0.985, 0.005]
        - [0.2216, 0.992, 0.005]
        - [0.2397, 1.001, 0.006]
        - [0.2607, 1.001, 0.004]
        - [0.2788, 1.013, 0.005]
        - [0.3009, 0.985, 0.004]
        - [0.3193, 0.996, 0.006]
        - [0.3385, 1.001, 0.004]
        - [0.3583, 1.005, 0.009]
        - [0.3799, 1.011, 0.006]
        - [0.4002, 1.000, 0.005]
        - [0.4202, 1.013, 0.005]
        - [0.4403, 0.998, 0.004]
        - [0.4608, 1.011, 0.005]
        - [0.4729, 1.014, 0.007]
        - [0.4811, 0.984, 0.008]
        - [0.4877, 0.978, 0.007]
        - [0.4953, 0.967, 0.010]
        - [0.5116, 0.970, 0.005]
        - [0.5199, 0.975, 0.010]
        - [0.5257, 1.007, 0.014]
        - [0.5411, 1.010, 0.007]
        - [0.5593, 1.001, 0.005]
        - [0.5818, 1.015, 0.007]
        - [0.6025, 1.001, 0.005]
        - [0.6186, 1.010, 0.005]
        - [0.6392, 1.006, 0.005]
        - [0.6599, 1.001, 0.008]
        - [0.6832, 1.011, 0.010]
        - [0.6991, 1.014, 0.006]
        - [0.7185, 1.017, 0.006]
        - [0.7392, 1.023, 0.006]
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 331.97504
  dec_deg: 26.42369
  epoch_mjd: null
identifiers:
  - "TIC 26692196"
  - "Gaia DR3 1891963094236655104"
  - "Gaia DR4 1891963094236655104"
  - "2MASS J22075401+2625255"
summary_rows:
  - label: "Orbital period"
    value: "1.956854 d"
    dim: "formal error 0.000002 d"
  - label: "Main eclipse"
    value: "BJD(TDB) 2459300.8202 + N x 1.956854"
    dim: "formal error 0.0005 d"
  - label: "Eclipse depths, ZTF r"
    value: "24.2% and 4.1%"
    dim: "formal errors 0.4%"
  - label: "Eclipse length"
    value: "about 2.2 hours"
    dim: "main eclipse, start to end"
  - label: "Star"
    value: "G = 16.06, BP-RP = 1.52, about 900 pc"
    dim: "LAMOST type K7, from a weak 2011 spectrum"
  - label: "Possible third star"
    value: "1,053 d orbit in Gaia DR4"
    dim: "period error 31 d, significance 8.4; found by Gaia, not by me"
reproduce:
  command: null
  files:
    - path: findings/code/tic-26692196-orange-dwarf-eclipsing-pair/ztf_folded.csv
      label: "ZTF r readings with orbital phase"
    - path: findings/code/tic-26692196-orange-dwarf-eclipsing-pair/tess_dips.csv
      label: "Size of both dips in each TESS sector"
  repo: null
  data_inputs: "ZTF public light curves; TESS full-frame images, sectors 56 and 83; Gaia DR3 and DR4"
credit:
  observed_by: "Zwicky Transient Facility; NASA TESS mission; ESA Gaia; LAMOST"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "ZTF, TESS"
  release: "ZTF public light curves; TESS sectors 56 and 83"
  usage_rules: "Public data from IRSA and MAST"
known_check:
  date: "2026-12-29"
  sources:
    - "AAVSO VSX (VizieR copy)"
    - "Gaia DR3 and DR4 eclipsing binary tables; Gaia DR3 variable stars; Gaia DR4 two-body orbits"
    - "TESS Ten Thousand Catalog (Kostov+ 2025), all tables"
    - "TESS eclipsing binaries (Prsa+ 2022), ATLAS variables (Heinze+ 2018), ZTF variables (Chen+ 2020), ASAS-SN eclipsing binaries (Rowan+ 2022)"
    - "ALeRCE, LAMOST, arXiv, OpenAlex, DataCite, Skydex"
  result: "No earlier eclipse period found. ATLAS lists the star as a dubious variable with a period of 0.66 d, which does not match. ALeRCE holds 82 ZTF alerts from it (ZTF18abdeykc) and returned no class. Gaia DR4 lists a 1,053 d orbit for this star, which is not the eclipse period. The Gaia DR4 eclipsing binary table does not list the star. SIMBAD could not be checked because the service was down."
reported_to: "not yet"
---

## Plain-language summary
Every 47 hours this orange star dims by about a quarter for around two hours. Halfway between those dips there is a much smaller one. That is what you see when two different stars circle each other and each passes in front of the other in turn.

## Introduction
Eclipsing pairs are one of the few ways to measure the sizes and masses of stars directly. This one is about 900 parsecs (2,900 light-years) away, using the distance from the Gaia DR4 orbit fit. Gaia DR3, which did not allow for that orbit, gave about 800 parsecs.

## Methods
My search of TESS data first flagged a different star, the red dwarf TIC 26692192. Measuring where the light was lost showed the dips came from TIC 26692196, about 30 arcsec away. I then folded 1,427 ZTF r readings of this star, taken over 7.5 years. ZTF separates it from its neighbours, which TESS cannot do.

## Results
- **Main eclipse.** ZTF caught 34 separate main eclipses. The period from ZTF matches the one found on its own in TESS, 1.9566 d.
- **Second eclipse.** A model with a smaller dip at the halfway point fits ZTF clearly better than one without it. The same test at other phases gives nothing more than half as deep.
- **TESS sees both.** In sectors 56 and 83 the halfway dip is at least 7 times larger than anything at the other phases tested.
- **Unequal stars.** The unequal dips rule out the other simple reading, two near-identical stars on a 3.9 d orbit. The second dip is 17% of the main one in ZTF r and about 39% in TESS, which sees redder light. A cooler companion would do that.
- **Possibly a third star.** Gaia DR4 separately lists a slow wobble of this star on the sky, with a period of 1,053 ± 31 d. That is far too slow to be the eclipsing pair, so a third star is the likely cause. If it gives off little light, and the pair weighs about one solar mass together, it would need at least about 0.3 solar masses.

## Discussion
There are no measured speeds, so the masses are unknown. The companion could be a smaller red dwarf, but that is an inference from the colours of the dips. The true TESS depths are not given because other stars share its pixels.

The star is also brighter than a normal K7 dwarf at its distance, by very roughly one magnitude. Light from the third star, or a main star larger than normal, could explain it. If there is extra light, the real eclipses are deeper than listed. The depth of the second dip also varied between the two halves of the ZTF data (4.6% and 2.6%), and I have not found out why.

A third star should also make the eclipses run a few minutes early and late. The ZTF times fit slightly better with such a shift at 1,053 d, but another trial period did just as well, so this is not confirmation.

A few spectra spread over one orbit would show how fast the star moves and give a first estimate of the masses.
