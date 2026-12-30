---
id: six-gamma-ray-bursts-unreported-gev-afterglows-hendrik
name: Six gamma-ray bursts with unreported GeV afterglows
short_description: Fermi LAT photons up to 36.7 GeV, first precise position for GRB 180112A
claim: 'Fermi LAT recorded high-energy afterglows of six known gamma-ray bursts for which we found no LAT report: GRB 180112A, GRB 190411A, GRB 250322B, GRB 220124A, GRB 190323A and the burst of 17 January 2011 (GBM bn110117626). For GRB 180112A this gives the first precise position, good to 0.08 deg. GRB 190411A still sent a 36.7 GeV photon 2.6 hours after the burst. For the burst of 2011 the LAT position lies 26 deg from the GBM catalogue position, which is probably wrong.'
claim_type: archival candidate
status: candidate
kind: transient
batch_count: 6
uat:
- Gamma-ray bursts
- Gamma-ray transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/photons.webp
  cutouts:
  - src: findings/assets/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/photons.webp
    label: Single photons from the six positions, grey ones are probably background
  - src: findings/assets/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/grb180112a.webp
    label: Gamma-ray sky around GRB 180112A, 16 deg wide
  - src: findings/assets/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/field.webp
    label: Error circle of GRB 180112A in Pan-STARRS, 25 arcmin wide
  cutout_label: Fermi LAT photons
  crosshair: false
  survey: auto
coords:
  ra_deg: 42.714
  dec_deg: 76.837
  epoch_mjd: 58130.687
identifiers:
- GRB 180112A
- GRB 190411A
- GRB 250322B
- GRB 220124A
- GRB 190323A
- GRB 110117
- bn110117626
summary_rows:
- label: GRB 180112A
  value: 42.714 +76.837
  dim: 2018-01-12, error radius 0.08 deg (95 percent), test statistic 149 and 118
- label: GRB 190411A
  value: 285.493 -34.740
  dim: 2019-04-11, error radius 0.07 deg (95 percent), test statistic 70 and 45
- label: GRB 250322B
  value: 319.644 -25.263
  dim: 2025-03-22, error radius 0.15 deg (95 percent), test statistic 81 and 70
- label: GRB 220124A
  value: 242.660 +42.030
  dim: 2022-01-24, error radius 0.4 deg (95 percent), test statistic 114 and 71
- label: GRB 190323A
  value: 35.953 +5.255
  dim: 2019-03-23, error radius 0.57 deg (95 percent), test statistic 73 and 69
- label: GRB 110117
  value: 123.493 +12.910
  dim: 2011-01-17, error radius 0.39 deg (95 percent), test statistic 130 and 58
viewer_data:
  export_pill: Photons
  plot:
    mode: scatter
    x_label: Minutes after the burst
    y_label: log10 energy (GeV)
    series:
    - label: GRB 180112A
      color: '#e2b04a'
      points:
      - - 6.45
        - -0.83
      - - 7.34
        - -0.95
      - - 9.2
        - -0.69
      - - 9.64
        - -0.61
      - - 11.46
        - -0.56
      - - 11.78
        - -0.2
      - - 12.38
        - -0.49
      - - 13.71
        - -0.72
      - - 14.14
        - -0.72
      - - 14.53
        - 0.59
      - - 15.0
        - 0.68
      - - 17.4
        - -0.79
      - - 17.77
        - 0.96
      - - 17.92
        - -0.64
      - - 22.39
        - -0.57
      - - 24.08
        - 0.53
      - - 24.58
        - -0.55
      - - 24.96
        - -0.91
      - - 28.38
        - -0.66
      - - 42.51
        - -0.84
      - - 51.6
        - 1.21
    - label: GRB 190411A
      color: '#f3e3c2'
      points:
      - - 36.61
        - -0.82
      - - 38.88
        - -0.95
      - - 42.71
        - -0.72
      - - 44.08
        - -0.85
      - - 48.88
        - 0.44
      - - 49.39
        - -0.74
      - - 49.6
        - -0.82
      - - 51.98
        - -0.65
      - - 151.22
        - 0.54
      - - 152.16
        - -0.92
      - - 155.88
        - -0.69
      - - 157.8
        - 1.57
    - label: GRB 250322B
      color: '#c9704a'
      points:
      - - 52.53
        - -0.59
      - - 55.85
        - -0.87
      - - 58.76
        - 0.84
      - - 63.15
        - 0.36
      - - 63.41
        - 0.67
      - - 69.43
        - 0.69
      - - 73.14
        - 0.3
      - - 145.03
        - 0.02
    - label: GRB 220124A
      color: '#9c8f7a'
      points:
      - - 28.64
        - -0.8
      - - 30.5
        - -0.72
      - - 35.11
        - -0.25
      - - 35.66
        - -0.5
      - - 36.98
        - -0.35
      - - 39.73
        - 0.46
      - - 42.35
        - -0.97
      - - 44.23
        - -0.2
      - - 46.0
        - -0.74
      - - 48.27
        - -0.26
      - - 48.74
        - -0.52
      - - 49.72
        - -0.96
      - - 50.87
        - -0.73
    - label: GRB 190323A
      color: '#e08a3c'
      points:
      - - 0.31
        - -0.55
      - - 1.48
        - -0.37
      - - 2.51
        - 0.03
      - - 6.29
        - 0.14
      - - 7.27
        - -0.64
      - - 7.59
        - -0.57
    - label: GRB 110117
      color: '#d9d2c3'
      points:
      - - 0.38
        - -0.32
      - - 0.78
        - -0.46
      - - 1.33
        - -0.39
      - - 1.54
        - -0.84
      - - 2.06
        - -0.71
      - - 3.28
        - -0.78
      - - 5.37
        - 0.12
      - - 6.65
        - -0.08
      - - 7.55
        - -0.89
      - - 8.3
        - -0.67
reproduce:
  command: python3 findings/code/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/measure.py
  files:
  - path: findings/code/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/measure.py
    label: Summary of the photons
  - path: findings/code/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/bursts.csv
    label: Times, positions and test statistics
  - path: findings/code/six-gamma-ray-bursts-unreported-gev-afterglows-hendrik/photons.csv
    label: Photons near the six positions
  repo: null
  data_inputs: Public weekly Fermi LAT photon files (P8R3, SOURCE class, zenith angle below 100 deg, above 100 MeV).
credit:
  observed_by: NASA Fermi LAT
  measured_by: Hendrik (@Ginandstocks) with Claude, from public photon files
  found_by: Hendrik (@Ginandstocks) with Claude, by searching 331 million LAT photons from 959 weeks for short clusters
data:
  survey: Fermi LAT
  release: P8R3 weekly photon files
  usage_rules: public data; small extracts only
known_check:
  date: '2026-12-29'
  sources:
  - Fermi LAT burst catalogue (entries to early 2022)
  - GCN archive
  - Skydex main and pull requests, by position and name
  - OpenAlex
  - arXiv
  result: The bursts are known from other instruments. No report of a LAT detection found. GCN 23471 was first titled GRB 180112A by mistake and concerns GRB 181201A. The LAT team may keep unpublished lists. The Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
A gamma-ray burst is the brightest kind of explosion known. A massive star collapses or two neutron stars merge. The burst lasts seconds to minutes, and the place glows for a while afterwards. The Fermi telescope recorded this glow at very high energies for six known bursts, and apparently nobody reported it.

## Evidence
- **Two calculations.** An own likelihood and gtlike, the official software, agree on all six. The test statistics are 70 to 149 and 45 to 118.
- **Null test.** 668 weeks with shuffled arrival times contain nothing as strong.
- **Blind recovery.** The same search finds 85 of 87 bright bursts of the LAT catalogue.
- **Matching positions.** GRB 220124A and GRB 250322B lie inside the regions triangulated by other satellites (GCN 31525 and 39872). GRB 190411A lies 1.6 deg from the GBM position. For GRB 180112A the light travel time between the Wind probe and Earth roughly fits, 1.05 to 1.10 s measured against 1.29 s expected.

Output of measure.py, with a stricter photon selection than in the fits:
- GRB 180112A at 42.714 76.837 +- 0.08 deg: 21 photons from 6.5 to 52 min, 5 above 1 GeV, highest 16.3 GeV at 52 min, test statistic 149 (own) and 118 (Fermi software)
- GRB 190411A at 285.493 -34.74 +- 0.07 deg: 12 photons from 36.6 to 158 min, 3 above 1 GeV, highest 36.7 GeV at 158 min, test statistic 70 (own) and 45 (Fermi software)
- GRB 250322B at 319.644 -25.263 +- 0.15 deg: 8 photons from 52.5 to 145 min, 6 above 1 GeV, highest 7.0 GeV at 59 min, test statistic 81 (own) and 70 (Fermi software)
- GRB 220124A at 242.66 42.03 +- 0.4 deg: 13 photons from 28.6 to 51 min, 1 above 1 GeV, highest 2.9 GeV at 40 min, test statistic 114 (own) and 71 (Fermi software)
- GRB 190323A at 35.953 5.255 +- 0.57 deg: 6 photons from 0.3 to 8 min, 2 above 1 GeV, highest 1.4 GeV at 6 min, test statistic 73 (own) and 69 (Fermi software)
- GRB 110117 at 123.493 12.91 +- 0.39 deg: 10 photons from 0.4 to 8 min, 1 above 1 GeV, highest 1.3 GeV at 5 min, test statistic 130 (own) and 58 (Fermi software)

## Limits
- Fermi had no data during GRB 180112A itself. The first LAT photon comes about 6 minutes later.
- The Wind arrival time was read from a published image, with an error of a few tenths of a second.
- GRB 190323A lies 5.2 deg from the GBM catalogue position (stated error 1.1 deg), but 2.3 deg from a second GBM solution (GCN 23990).
- GRB 220124A was seen at the edge of the field of view.
- No distances are known, and no host galaxies can be named from these error circles.

## Confidence
- **High-energy photons from all six positions:** very high.
- **They belong to the bursts:** high.
- **Not reported before:** likely, as far as we could check.

## What would help now
A look into the internal LAT burst lists, and the arrival times at other probes to confirm GRB 180112A and the burst of 2011.
