---
id: three-white-dwarf-colour-cycles
name: 3 white dwarf candidates with 3–4 hour cycles and different colours
short_description: Two vary more strongly in red. In the third, 6,144 ZTF measurements show similar swings in red and green.
claim: Separate searches of ZTF g and r recover three periods already listed by Gaia DR4. Red to green amplitude ratios are 0.96, 1.50 and 1.71 at the refitted Gaia periods.
kind: colour modulation in white dwarf candidates
claim_type: Independent recovery and colour comparison
uat:
- Periodic variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 3
coords:
  ra_deg: 252.00857002
  dec_deg: 55.38712171
identifiers:
- Gaia DR4 1427190797505253248
- Gaia DR4 1984806435907713920
- Gaia DR4 4295803989999279744
summary_rows:
- label: WDJ1648+5523
  value: 189.25049 min
  dim: Red and green peaks differ by 0.005 cycle
- label: WDJ2259+4833
  value: 226.91727 min
  dim: The red swing is 1.50 times the green swing
- label: WDJ1923+0739
  value: 190.08586 min
  dim: The red swing is 1.71 times the green swing
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/three-white-dwarf-colour-cycles/colours.webp
  figure_caption: ZTF brightness folded at the Gaia fits. Points show weighted means in 14 phase bins with formal errors. The curves are separate sinusoidal fits. Green peaks at phase 0.5 in each panel.
reproduce:
  command: python3 findings/code/three-white-dwarf-colour-cycles/check.py
  files:
  - path: findings/code/three-white-dwarf-colour-cycles/check.py
    label: Separate period searches, colour fits, day resampling and figure
  - path: findings/code/three-white-dwarf-colour-cycles/periods.csv
    label: Coordinates, catalogue names, periods, amplitudes and colour ratios
  - path: findings/code/three-white-dwarf-colour-cycles/gaia_checks.csv
    label: Prior Gaia DR4 periods and scan statistics
  - path: findings/code/three-white-dwarf-colour-cycles/neighbours.csv
    label: Gaia powers for seven nearby sources at the target frequencies
  - path: findings/code/three-white-dwarf-colour-cycles/1427190797505253248_gaia.csv
    label: Gaia G flux for 1427190797505253248
  - path: findings/code/three-white-dwarf-colour-cycles/1427190797505253248_ztfg.csv
    label: ZTF g relative brightness for 1427190797505253248
  - path: findings/code/three-white-dwarf-colour-cycles/1427190797505253248_ztfr.csv
    label: ZTF r relative brightness for 1427190797505253248
  - path: findings/code/three-white-dwarf-colour-cycles/1984806435907713920_gaia.csv
    label: Gaia G flux for 1984806435907713920
  - path: findings/code/three-white-dwarf-colour-cycles/1984806435907713920_ztfg.csv
    label: ZTF g relative brightness for 1984806435907713920
  - path: findings/code/three-white-dwarf-colour-cycles/1984806435907713920_ztfr.csv
    label: ZTF r relative brightness for 1984806435907713920
  - path: findings/code/three-white-dwarf-colour-cycles/4295803989999279744_gaia.csv
    label: Gaia G flux for 4295803989999279744
  - path: findings/code/three-white-dwarf-colour-cycles/4295803989999279744_ztfg.csv
    label: ZTF g relative brightness for 4295803989999279744
  - path: findings/code/three-white-dwarf-colour-cycles/4295803989999279744_ztfr.csv
    label: ZTF r relative brightness for 4295803989999279744
credit:
  observed_by: ESA Gaia DR4 / DPAC and ZTF
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: ESA Gaia DR4 / DPAC and ZTF
  release: Gaia DR4 and ZTF public photometry via IRSA
  usage_rules: Derived measurements from public archives. Original survey credit applies.
known_check:
  date: '2026-12-27'
  sources:
  - Gaia DR4 vari_classifier_feature and gaia_source
  - Gentile Fusillo et al. (2021) via VizieR
  - SkyDex main repository search by Gaia source ID
  result: All three periods appear in both Gaia searches. This report adds ZTF recoveries and a colour comparison. SIMBAD was unavailable.
reported_to: not yet
---

## Plain-language summary

Two of these stars take almost exactly the same time to brighten and fade, about 190 minutes. Yet one varies about equally in red and green, while the other varies 71% more in red. A third star with a longer cycle also varies more in red. This contrast can help select systems to test whether a hot star heats a cooler companion.

## Periods and colours

All three periods already appear in the [Gaia DR4 classification features](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html). We searched each light curve separately. The table gives periods in minutes and red to green ratios of peak-to-peak amplitudes in magnitudes. Parentheses give 95% intervals from resampling observing days.

|Gaia DR4 source|Gaia G|ZTF g|ZTF r|Red / green|
|---|---:|---:|---:|---:|
|1427190797505253248|189.250494078|189.249349070|189.249271119|0.96 (0.83–1.09)|
|1984806435907713920|226.917268191|226.916613689|226.918033701|1.50 (1.20–1.91)|
|4295803989999279744|190.085856307|190.086527791|190.085879186|1.71 (1.31–2.28)|

**WDJ1648+5523.** The cycle leads searches of the early and late halves of both filters. The 3,123 green and 3,021 red measurements give swings of 0.164 and 0.157 mag. Their fitted peaks differ by 0.005 cycle. A separate check of ZTF i favours a different period.

**WDJ2259+4833.** The Gaia wave spans 0.517 mag. We measure 0.303 mag in 79 green observations and 0.455 mag in 83 red observations. A Gaia neighbour 1.79 arcsec away has power 0.027 at the target frequency compared with 0.956 for the target.

**WDJ1923+0739.** The 413 green and 415 red points give swings of 0.172 and 0.294 mag. Five nearby Gaia sources have powers below 0.09 at this frequency. The nearest is 3.41 arcsec away.

In these last two fields, removing any one observing day in each filter still leaves the smallest red amplitude above the largest green amplitude. The later green halves favour 269.50 and 325.41 minutes respectively. The intervals in the table assume the selected periods.

## Interpretation

[Gentile Fusillo et al. (2021)](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877) assign white dwarf probabilities of 0.988, 0.656 and 0.607 in table order. Gaia labels the last two as eclipsing binary candidates. Colour-dependent dilution could also change the ratios. Resolved, simultaneous photometry could distinguish a narrow eclipse from a smooth heating wave and separate nearby stars.

## Methods

We searched 0.01–48 cycles per day with weighted Lomb–Scargle fits. We used positive Gaia G fluxes with positive errors. We kept unflagged ZTF points with errors below 0.35 mag and object centroids within 1.5 arcsec. We subtracted each object's median, kept the best precision per exposure and clipped beyond the larger of 0.5 mag and six scaled median absolute deviations.

Gaia ranges use two harmonics. We fit one sinusoid per ZTF filter at the refitted Gaia frequency adjusted for the TCB clock rate. ZTF dates are HJD minus 2457000 and positive values mean brighter. We resampled integer days separately by filter 1,500 times. The extra digits allow refolding.

Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) and [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html). The Python check needs NumPy, SciPy and Astropy. The optional --plot flag uses Matplotlib.
