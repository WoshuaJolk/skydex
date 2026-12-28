---
id: k-dwarf-one-off-infrared-burst-2016
name: "A one-off infrared burst from a quiet K dwarf in 2016 (WISEA J211338.74+502316.3)"
short_description: "An orange dwarf star glowed 44% brighter in infrared for 18 months, then returned to normal"
claim: "Candidate transient warm-dust event: the K dwarf Gaia DR4 2166124600642531200 (262 pc), with no infrared excess in 2010 or 2014-2015, brightened by 44 % at 4.6 micron and 9 % at 3.4 micron between December 2015 and June 2016, faded by mid-2018 and shows no excess in SPHEREx in 2025-2026. Gaia G stayed constant within 1.5 % throughout. The added light fits dust near 620 K carrying about 2 % of the stellar luminosity; an unrelated source within about 0.15 arcsec is not excluded."
claim_type: candidate
kind: temporary-infrared-excess
uat:
  - Circumstellar dust
  - Debris disks
  - Infrared excess
  - K dwarf stars
moving: false
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 318.41137
  dec_deg: 50.38779
  epoch_mjd: 57550.0
identifiers:
  - "Gaia DR4 2166124600642531200"
  - "Gaia DR3 2166124600642531200"
  - "WISEA J211338.74+502316.3"
summary_rows:
  - label: rise at 4.6 micron
    value: "+44 %"
    dim: "June 2016; +9 % at 3.4 micron"
  - label: duration
    value: "about 18 months"
    dim: "gone by June 2018"
  - label: visible light (Gaia G)
    value: "constant within 1.5 %"
    dim: "2014.6 to 2020.0, 97 transits"
  - label: colour temperature
    value: "about 620 K"
    dim: "600 to 690 K in the first three visits"
  - label: today (SPHEREx)
    value: "no excess"
    dim: "4.6 micron at 1.00 of the old level"
  - label: stars searched
    value: "228 million"
    dim: "NEOWISE 2013 to 2024, whole sky"
viewer_data:
  export_pill: "Infrared burst, 2016"
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Change in brightness (%)"
    y_ref: 0
    series:
      - label: "4.6 micron (NEOWISE W2)"
        color: "#dc2626"
        style: points
        points:
          - [2014.448, 0.3, 1.8]
          - [2014.941, -0.6, 1.6]
          - [2015.444, -0.3, 1.6]
          - [2015.924, 0.4, 1.7]
          - [2016.442, 43.5, 1.4]
          - [2016.907, 39.5, 1.6]
          - [2017.439, 31.5, 1.4]
          - [2017.896, 11.8, 1.4]
          - [2018.443, -1.2, 1.4]
          - [2018.890, -2.2, 2.8]
          - [2019.441, -3.3, 1.9]
          - [2019.887, -0.8, 3.6]
          - [2020.439, -4.5, 1.6]
          - [2020.885, -0.7, 1.6]
          - [2021.444, -6.9, 2.4]
          - [2021.889, -1.7, 1.9]
          - [2022.441, -6.3, 2.2]
          - [2022.886, -2.6, 3.3]
          - [2023.443, -6.6, 1.7]
          - [2023.886, -2.8, 1.5]
          - [2024.443, -6.0, 2.9]
      - label: "3.4 micron (NEOWISE W1)"
        color: "#d97706"
        style: points
        points:
          - [2014.448, -0.9, 1.4]
          - [2014.941, 0.7, 1.3]
          - [2015.444, -0.3, 1.3]
          - [2015.924, 0.3, 1.8]
          - [2016.442, 9.1, 1.8]
          - [2016.907, 7.6, 1.5]
          - [2017.439, 7.8, 1.6]
          - [2017.896, 1.0, 1.3]
          - [2018.443, -4.8, 1.2]
          - [2018.890, -1.6, 1.3]
          - [2019.441, -1.4, 1.8]
          - [2019.887, -1.9, 1.9]
          - [2020.439, -3.1, 1.4]
          - [2020.885, -2.6, 1.4]
          - [2021.444, -3.4, 1.7]
          - [2021.889, -1.0, 1.4]
          - [2022.441, -0.7, 1.9]
          - [2022.886, -1.0, 3.1]
          - [2023.443, -0.9, 1.3]
          - [2023.886, -1.9, 1.7]
          - [2024.443, -3.8, 1.7]
      - label: "Visible light (Gaia G, 90-day medians)"
        color: "#2563eb"
        style: line
        points:
          - [2014.571, -0.7]
          - [2014.938, -0.0]
          - [2015.182, -0.1]
          - [2015.652, 0.0]
          - [2015.952, 0.2]
          - [2016.170, 0.6]
          - [2016.381, 0.6]
          - [2016.756, 0.4]
          - [2016.881, 0.3]
          - [2017.160, 0.6]
          - [2017.397, 0.6]
          - [2017.594, -0.2]
          - [2017.868, 0.3]
          - [2018.127, 0.3]
          - [2018.364, 0.2]
          - [2018.643, -0.5]
          - [2018.921, -0.3]
          - [2019.106, -0.2]
          - [2019.310, -0.5]
          - [2019.574, -0.7]
          - [2019.821, -0.4]
          - [2020.020, -0.2]
reproduce:
  command: "python3 findings/code/k-dwarf-one-off-infrared-burst-2016/recompute.py"
  files:
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/recompute.py
      label: Recomputes the quoted numbers from the tables (standard Python only)
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/visits.csv
      label: NEOWISE brightness per visit at 3.4 and 4.6 micron
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/exposures.csv
      label: The NEOWISE single exposures behind the visits, with quality flags
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/gaia_dr4_epochs.csv
      label: Gaia DR4 epoch photometry (G, BP, RP)
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/spherex.csv
      label: SPHEREx fluxes 0.75 to 5 micron, 2025-2026, our own fits to Level 2 cutouts
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/image_difference.csv
      label: Position and size of the added light in differenced NEOWISE images, per visit
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/comparison_stars.csv
      label: 245 comparison stars at the same distance from the bright neighbour
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/visits.py
      label: Reduction of the single-exposure table to per-visit medians
    - path: findings/code/k-dwarf-one-off-infrared-burst-2016/search.py
      label: The search rule
  repo: null
  data_inputs: "NEOWISE-R single-exposure source table (IRSA; public Amazon copy, HEALPix order 5 parquet), AllWISE, Gaia DR3 and DR4, 2MASS, ZTF DR light curves and SPHEREx DR1 and QR3 Level 2 images (IRSA)"
credit:
  observed_by: "WISE/NEOWISE, Gaia, ZTF, 2MASS, SPHEREx"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson. Comparable searches: the SCI hub note \"A blind NEOWISE search (2014-2024) finds 4 candidate mid-IR brightenings on FGK dwarfs\" (GitHub ag8/sci-archive, 5 December 2026), L. Flink (Zenodo 10.5281/zenodo.25549878, 23 December 2026), T. Lehmann (Skydex five-stars-temporary-infrared-glows), Hendrik (Skydex warm-dust-switches-hendrik), YourKey (gaia-dr4-anomalies), Paz et al. 2026 (VarWISE). None of them lists this star."
data:
  survey: "NEOWISE-R, AllWISE, Gaia, ZTF, SPHEREx"
  release: "NEOWISE-R 2024 final, Gaia DR4, SPHEREx DR1 and QR3"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["GitHub code search", "Zenodo", "OpenAlex", "ALeRCE", "VarWISE", "VSX", "GCVS", "Gaia DR3 variables", "Gaia DR4 variables", "ASAS-SN variables", "ATLAS variables", "ZTF periodic variables", "Gaia Science Alerts", "Wilson et al. 2023", "Skydex", "GitHub (gaia-dr4-anomalies, gaia-dr4-fading-stars)"]
  result: "No earlier report of this infrared event found. The star is not in VarWISE, VSX, GCVS, the Gaia DR3, ASAS-SN, ATLAS or ZTF variable-star lists, or the Gaia Science Alerts. Gaia DR4 lists it as a sun-like rotational variable with a 4.07 day period. The Gaia identifiers and the WISE name return nothing else in GitHub code search, Zenodo or OpenAlex (checked 27 December, after posting). ALeRCE has one ZTF alert at the position, a single brighter image in 2022. SIMBAD was unreachable and we did not query TNS or ADS, so other reports may exist."
reported_to: "not yet"
---

## Plain-language summary
An ordinary-looking orange dwarf star suddenly glowed 44 % brighter in infrared light in 2016, while its visible light did not change, and the glow was gone two years later. Freshly made warm dust close to the star, perhaps from rocky bodies breaking up, would do this, but one event on one star is a lead, not a proof.

## Introduction
Dust from collisions of rocky bodies has been proposed for a few stars whose infrared light rose suddenly, such as ASASSN-21qj.

## Methods
We reduced the full NEOWISE single-exposure table (2013 to 2024) to per-visit medians for 228 million stars and searched for stars that were colourless in W1-W2 for at least four visits and then became redder and brighter at 4.6 micron for two visits or more. On 9 million stars the same rule applied to mirrored light curves gave 1 alarm against 47 real ones, and the search recovers ASASSN-21qj. For this star we checked the single exposures, the centroid, 245 comparison stars, Gaia DR4 and ZTF photometry, and measured SPHEREx Level 2 cutouts ourselves.

## Results
| | 3.4 micron | 4.6 micron |
|---|---|---|
| 2014.4 to 2015.9 (4 visits) | 12.08 mag | 12.13 mag |
| 2016.44 | +9 % | +44 ± 1 % |
| 2016.91 | +8 % | +40 ± 2 % |
| 2017.44 | +8 % | +32 ± 1 % |
| 2017.90 | +1 % | +12 ± 1 % |
| 2018.4 to 2024.5 (13 visits) | 12.10 mag | 12.16 mag |

The added light has a colour temperature near 620 K in the first three visits; for a 0.13 solar-luminosity star that is about 2 % of the stellar output from dust at roughly 0.07 au, and at least 10^17 kg if the grains are 1 micron across (two bands, one blackbody: rough). The centroid moved by 0.02 ± 0.02 arcsec at the event. Gaia G stayed between 15.11 and 15.14 in 97 transits from 2014.6 to 2020.0, and ZTF g and r are flat to 0.02 mag from 2018 to 2025. AllWISE (2010) shows no excess at 3.4, 4.6 or 12 micron, and SPHEREx in 2025-2026 gives 0.98 and 1.00 of the pre-burst level at 3.4 and 4.6 micron.

## Discussion
- **Bright neighbour:** a star of W2 = 0.9 lies 5.8 arcmin away and half the exposures carry a halo flag at 3.4 micron. The 245 comparison stars at the same distance changed by a median 0.016 mag and at most 0.15 mag against 0.39 mag here, and flagged and unflagged exposures agree.
- **Background source:** the catalogue centroid limits an unrelated variable source to within about 0.15 arcsec. Differences of the NEOWISE images themselves (burst minus quiet visits of the same season, re-centred for proper motion) show a point source like the star, 0.11 ± 0.09 arcsec west and 0.17 ± 0.08 arcsec south of it on average over three visits. That direction is opposite a constant W2 = 11.2 star 14 arcsec to the north-north-east, whose subtraction residual probably pulls the centroid. Gaia has no other source within 8 arcsec; Pan-STARRS has a faint one at 2.5 arcsec, which both measurements exclude as the source.
- **Age unknown:** the 4.07 day rotation suggests a star younger than a few hundred million years or a close binary, while its 44 km/s motion relative to the local standard of rest is more typical of an older star. Wilson et al. (2023) list an age near 10^8.1 yr. There is no spectrum in LAMOST, APOGEE, DESI, RAVE or GALAH.
- **Activity:** a ZTF alert (ZTF20aavmutd) shows the star about 0.6 mag brighter in r in one image on 19 July 2022 and normal otherwise. If real it is probably a stellar flare, which fits an active star; it comes six years after the infrared event and lasts too briefly to explain it.
- **Decisive test:** a spectrum for lithium, activity and radial-velocity changes would settle youth and binarity.

## Corrections
- 2026-12-27: first posted; same day, related searches, the wider prior-work check and the 2022 ZTF alert added.
- 2026-12-28: image differencing and the list of neighbouring sources added; the first version said the images had not been differenced. No measured number changed.
