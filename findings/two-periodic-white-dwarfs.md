---
id: two-periodic-white-dwarfs
name: 6 white dwarf candidates including a 36.21-minute, 0.134 mag wave
short_description: The 36.21-minute peaks agree within 0.009 cycle between Gaia halves. A second star varies every 15.62 minutes.
claim: In Gaia DR4 5580763956190149632 a 36.21-minute sinusoid spans 0.134 mag. For Gaia DR4 5289797720233463168, TESS favours the expected bright phase in 17 of 19 sectors at the selected 15.62-minute period.
claim_type: candidate sample
kind: periodic white dwarf candidates
uat:
- Periodic variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 6
coords:
  ra_deg: 120.15304612
  dec_deg: -62.16156197
identifiers:
- Gaia DR4 4657141581548166912
- Gaia DR4 6264769727512483200
- Gaia DR4 5538789588702951936
- Gaia DR4 1738153542203255936
- Gaia DR4 5289797720233463168
- Gaia DR4 5580763956190149632
summary_rows:
- label: TESS phase comparison
  value: 17 of 19 sectors
  dim: Brighter on the expected side of the 15.62-minute cycle
- label: 36.21-minute cycle
  value: 0.134 mag
  dim: Peak-to-peak sinusoidal amplitude
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/two-periodic-white-dwarfs/figure.webp
  figure_caption: Gaia G folds for six targets and two comparisons. Row four compares 134.27 and 268.53 min for the same star.
    Colours distinguish the two time halves. Bottom right shows the Gaia XP spectrum of 5289797720233463168.
reproduce:
  command: python3 findings/code/two-periodic-white-dwarfs/timing.py
  files:
  - path: findings/code/two-periodic-white-dwarfs/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
  - path: findings/code/two-periodic-white-dwarfs/periods.json
    label: Source IDs, exact folds, evidence and report history
  - path: findings/code/two-periodic-white-dwarfs/a_Gaia.csv
    label: A / Gaia G photometry
  - path: findings/code/two-periodic-white-dwarfs/a_xp.csv
    label: A / Calibrated Gaia mean spectrum
  - path: findings/code/two-periodic-white-dwarfs/b_Gaia.csv
    label: B / Gaia G photometry
  - path: findings/code/two-periodic-white-dwarfs/b_r.csv
    label: B / ZTF r photometry
  - path: findings/code/two-periodic-white-dwarfs/b_ztfg.csv
    label: B / ZTF g photometry
  - path: findings/code/two-periodic-white-dwarfs/catalog.csv
    label: Sample positions, identifiers and trial frequencies
  - path: findings/code/two-periodic-white-dwarfs/check.py
    label: Recompute the timing checks
  - path: findings/code/two-periodic-white-dwarfs/plot.py
    label: Regenerate the figure
  - path: findings/code/two-periodic-white-dwarfs/README.md
    label: Data selection, units and statistical limits
  - path: findings/code/two-periodic-white-dwarfs/sectors.csv
    label: TESS sector projections for source A
  - path: findings/code/two-periodic-white-dwarfs/timing.py
    label: Verify all eight fixed-period fits
  - path: findings/code/two-periodic-white-dwarfs/sample.csv
    label: Eight periods, positions and fitted amplitudes
  - path: findings/code/two-periodic-white-dwarfs/folds.py
    label: Regenerate the Gaia folds
  - path: findings/code/two-periodic-white-dwarfs/4657141581548166912.csv
    label: Gaia G for 4657141581548166912
  - path: findings/code/two-periodic-white-dwarfs/6264769727512483200.csv
    label: Gaia G for 6264769727512483200
  - path: findings/code/two-periodic-white-dwarfs/5538789588702951936.csv
    label: Gaia G for 5538789588702951936
  - path: findings/code/two-periodic-white-dwarfs/1738153542203255936.csv
    label: Gaia G for 1738153542203255936
  - path: findings/code/two-periodic-white-dwarfs/5580763956190149632.csv
    label: Gaia G for 5580763956190149632
  - path: findings/code/two-periodic-white-dwarfs/5377345337161802880.csv
    label: Gaia G for 5377345337161802880
  - path: findings/code/two-periodic-white-dwarfs/double5377.py
    label: Test alternating cycles with held-out Gaia blocks
  - path: findings/code/two-periodic-white-dwarfs/5377_tess_peaks.csv
    label: TESS periodogram summaries and subset checks for 5377345337161802880
  data_inputs: Attached tables. Python 3 with NumPy, SciPy and Astropy. Matplotlib and Pillow for the figure. TESS
    comparisons use derived summaries.
credit:
  observed_by: ESA Gaia / DPAC, ZTF and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR4, ZTF and TESS sector summaries
  usage_rules: Derived measurements with original survey credits.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex public index and selected finding texts
  - Existing project catalogue and literature crossmatches
  - Skydex follow-up by @joce, fainter batch, tess_test_all_134.csv row 59
  result: The shorter period of Gaia DR4 5377345337161802880 is public. We compare the two folds and do not claim
    priority for the source or its 134.27-minute signal. The other seven candidates retain their published measurements.
reported_to: not yet
---
## Plain-language summary
The 36.21-minute signal peaks at nearly the same phase in the early and late Gaia data. The 15.62-minute signal has additional support from TESS. The shortest trial, 148.52 seconds, comes from just 55 Gaia visits and remains exploratory.

## Introduction
We examine six white dwarf candidates with Gaia G trial periods from 148.52 seconds to 36.21 minutes. The original eight fields included two catalogue periods retained only as comparisons. Pulsations, rotation and binary motion can produce similar brightness variations, so the photometric period alone cannot identify the mechanism.

## Candidate periods
Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 4657141581548166912|2.4753467312|148.520803872|Exploratory rapid variable|The 211 mmag fit uses 55 Gaia visits. Independent recovery is needed.|different|below|
|Gaia DR4 6264769727512483200|3.9297325966|235.783955796|Rapid white dwarf variable|A 64 mmag signal remains after removing two outliers. The fit depends on the weights.|missing|missing|
|Gaia DR4 5538789588702951936|6.0688395481|364.130372886|Pulsation or rotation|Gaia measures a 64 mmag swing in 91 visits. Other independent frequencies would favour pulsation.|different|below|
|Gaia DR4 1738153542203255936|7.1643517422|429.861104532|Possible ZZ Ceti pulsator|GALEX J205905.3+081923 is a DA white dwarf. The 430 s cycle spans 78 mmag.|different|below|
|Gaia DR4 5289797720233463168|15.617794501035833|937.06767006214998|Possible rotating white dwarf|In 17 of 19 TESS sectors the star is brighter on the expected side of the cycle.|different|below|
|Gaia DR4 5580763956190149632|36.2117807541|2172.706845246|Rotation or binary modulation|The 134 mmag wave peaks within 0.009 cycle in the two halves of the Gaia data.|different|below|

## Catalogue comparisons outside the sample

For Gaia DR4 5377345337161802880 we test a fold at twice the catalogue period (268.5328589016 min). Both Gaia searches already list the 134.27 and 92.53 minute cycles in their respective fields.

## Methods
We fit a sinusoid and a constant to each Gaia G series at its selected period with inverse-variance weights. We split each series in time and compare the fitted phase of maximum light using one reference epoch per star. We also compare the 15.62-minute signal with TESS observations and the 92.53-minute signal with ZTF photometry. For the double wave we compare fixed-period harmonic fits using 42 time blocks, leaving out one block at a time. Five of the six candidates have Gaia data alone.

## Results

**Gaia DR4 5377345337161802880** · 101 visits · 268.53 min trial fold. [A public Skydex table by @joce](https://github.com/macrogrants/skydex/blob/092d0a6641c720d4d02cfed6a7700f3ee168337b/findings/followups/white-dwarf-periodic-candidates-gaia-dr4-ztf-tess/code/fainter-batch-g18-19/tess_test_all_134.csv#L59) already lists 134.26653 min, with none of four TESS sectors passing that analysis. Alternating cycles in Gaia suggest twice this period. The four-harmonic fit spans 0.098 mag peak to peak. Relative to a constant, the double wave reduces held-out weighted squared error by 90.2%, compared with 53.9% for two harmonics and 48.7% for four harmonics at 134.27 min. The periods were selected using the full Gaia series.

The strongest peak in 64,339 combined TESS measurements across eight sectors lies at 268.532 min. It loses first place in time subsets and after tighter clipping. A brighter star lies 15.59 arcsec away. The TESS result alone cannot identify the source.

## Discussion
For the comparison star with a possible double wave, resolved photometry could test the alternating peaks. Its 4.48-hour timescale does not by itself determine the orbital or spin period.

The 36.21-minute signal is a useful test for rotational modulation. Repeating circular polarisation would support a magnetic interpretation. A periodic velocity shift would motivate a binary model. For the shortest cycles, fast continuous photometry could resolve additional pulsation modes and sampling aliases.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) and [TESS via MAST](https://archive.stsci.edu/missions-and-data/tess).

## Measurements and credit
[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/two-periodic-white-dwarfs/periods.json). The digits reproduce the folds. Report history [#4180](https://github.com/macrogrants/skydex/pull/4180), [#4240](https://github.com/macrogrants/skydex/pull/4240), [#4246](https://github.com/macrogrants/skydex/pull/4246).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Moved the fastest trial and the possible 4.48-hour waveform out of the headline. Identified Gaia catalogue periods and scan coverage. Removed 2 previously reported periods from the target list and count. The original measurements remain available as comparisons in the supporting data.
