---
id: minute-hot-subdwarfs
name: 17 hot compact pulsator candidates with cycles of 2.53–50.87 min
short_description: Four stars show the same cycle in both ZTF colours. One brightens every 171 seconds.
claim: Fourteen of 17 candidates vary with periods under ten minutes. Among seven stars checked with ZTF, four show
  matching periods in g and r separately. A hot subdwarf candidate varies by 85.3 mmag peak to peak in Gaia G every
  506.65 seconds. ZTF g recovers this period.
claim_type: candidate sample
kind: candidate hot compact pulsators and comparison variables
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 17
coords:
  ra_deg: 300.26945736
  dec_deg: 21.99869347
identifiers:
- Gaia DR4 6706456261495527808
- Gaia DR4 6370256018385020928
- Gaia DR4 4304756591620092032
- Gaia DR4 1820086640443029376
- Gaia DR4 6043305648771400832
- Gaia DR4 1827675508377473152
- Gaia DR4 1826971683506174208
- Gaia DR4 5847091682759534976
- Gaia DR4 6060696147467058304
- Gaia DR4 4113172875241718656
- Gaia DR4 5903670081544013696
- Gaia DR4 4314929037039141376
- Gaia DR4 4056182649281976448
- Gaia DR4 4387807588246871296
- Gaia DR4 4071830241600359296
- Gaia DR4 1344104178424549632
- Gaia DR4 4089996441434895360
summary_rows:
- label: Gaia 4304756591620092032
  value: 171.01 s
  dim: Both ZTF filters recover the cycle
- label: Gaia 5903670081544013696
  value: 6.707 or 13.414 min
  dim: Alternating cycles in a white dwarf candidate
- label: Sample
  value: 17 variables
  dim: 14 short cycles and three longer comparisons
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/minute-hot-subdwarfs/figure.webp
  figure_caption: Light curves (left) and Gaia mean spectra (right) for the 359.85, 191.18 and 443.49 second targets.
    The sample table lists all 17 stars.
reproduce:
  command: python3 findings/code/minute-hot-subdwarfs/timing.py
  files:
  - path: findings/code/minute-hot-subdwarfs/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
  - path: findings/code/minute-hot-subdwarfs/periods.json
    label: Source IDs, exact folds, evidence and report history
  - path: findings/code/minute-hot-subdwarfs/a_Gaia.csv
    label: A / Gaia G photometry
  - path: findings/code/minute-hot-subdwarfs/a_r.csv
    label: A / ZTF r photometry
  - path: findings/code/minute-hot-subdwarfs/a_xp.csv
    label: A / Calibrated Gaia mean spectrum
  - path: findings/code/minute-hot-subdwarfs/a_ztfg.csv
    label: A / ZTF g photometry
  - path: findings/code/minute-hot-subdwarfs/b_Gaia.csv
    label: B / Gaia G photometry
  - path: findings/code/minute-hot-subdwarfs/b_r.csv
    label: B / ZTF r photometry
  - path: findings/code/minute-hot-subdwarfs/b_xp.csv
    label: B / Calibrated Gaia mean spectrum
  - path: findings/code/minute-hot-subdwarfs/b_ztfg.csv
    label: B / ZTF g photometry
  - path: findings/code/minute-hot-subdwarfs/c_r.csv
    label: C / DREAMS r photometry
  - path: findings/code/minute-hot-subdwarfs/c_xp.csv
    label: C / Calibrated Gaia mean spectrum
  - path: findings/code/minute-hot-subdwarfs/c_z.csv
    label: C / DREAMS z photometry
  - path: findings/code/minute-hot-subdwarfs/catalog.csv
    label: Sample positions, identifiers and trial frequencies
  - path: findings/code/minute-hot-subdwarfs/check.py
    label: Recompute the timing checks
  - path: findings/code/minute-hot-subdwarfs/plot.py
    label: Regenerate the figure
  - path: findings/code/minute-hot-subdwarfs/README.md
    label: Data selection, units and statistical limits
  - path: findings/code/minute-hot-subdwarfs/blind.py
    label: Repeat the five additional ZTF searches
  - path: findings/code/minute-hot-subdwarfs/gaia/1344104178424549632.csv
    label: GAIA / 1344104178424549632
  - path: findings/code/minute-hot-subdwarfs/gaia/1827675508377473152.csv
    label: GAIA / 1827675508377473152
  - path: findings/code/minute-hot-subdwarfs/gaia/4071830241600359296.csv
    label: GAIA / 4071830241600359296
  - path: findings/code/minute-hot-subdwarfs/gaia/4089996441434895360.csv
    label: GAIA / 4089996441434895360
  - path: findings/code/minute-hot-subdwarfs/gaia/4113172875241718656.csv
    label: GAIA / 4113172875241718656
  - path: findings/code/minute-hot-subdwarfs/gaia/4304756591620092032.csv
    label: GAIA / 4304756591620092032
  - path: findings/code/minute-hot-subdwarfs/gaia/4314929037039141376.csv
    label: GAIA / 4314929037039141376
  - path: findings/code/minute-hot-subdwarfs/gaia/5847091682759534976.csv
    label: GAIA / 5847091682759534976
  - path: findings/code/minute-hot-subdwarfs/gaia/5903670081544013696.csv
    label: GAIA / 5903670081544013696
  - path: findings/code/minute-hot-subdwarfs/gaia/6043305648771400832.csv
    label: GAIA / 6043305648771400832
  - path: findings/code/minute-hot-subdwarfs/gaia/6060696147467058304.csv
    label: GAIA / 6060696147467058304
  - path: findings/code/minute-hot-subdwarfs/gaia/6370256018385020928.csv
    label: GAIA / 6370256018385020928
  - path: findings/code/minute-hot-subdwarfs/gaia/6706456261495527808.csv
    label: GAIA / 6706456261495527808
  - path: findings/code/minute-hot-subdwarfs/METHODS.md
    label: Methods and column definitions
  - path: findings/code/minute-hot-subdwarfs/peaks.json
    label: Additional ZTF periodogram peaks
  - path: findings/code/minute-hot-subdwarfs/sample.csv
    label: Full sample and individual classifications
  - path: findings/code/minute-hot-subdwarfs/timing.py
    label: Check all 17 trial periods and alternating cycles
  - path: findings/code/minute-hot-subdwarfs/xp/1827675508377473152.csv
    label: XP / 1827675508377473152
  - path: findings/code/minute-hot-subdwarfs/xp/6370256018385020928.csv
    label: XP / 6370256018385020928
  - path: findings/code/minute-hot-subdwarfs/ztf/1344104178424549632.csv
    label: ZTF / 1344104178424549632
  - path: findings/code/minute-hot-subdwarfs/ztf/1827675508377473152.csv
    label: ZTF / 1827675508377473152
  - path: findings/code/minute-hot-subdwarfs/ztf/4304756591620092032.csv
    label: ZTF / 4304756591620092032
  - path: findings/code/minute-hot-subdwarfs/ztf/4314929037039141376.csv
    label: ZTF / 4314929037039141376
  - path: findings/code/minute-hot-subdwarfs/gaia/4387807588246871296.csv
    label: Gaia G / 4387807588246871296
  - path: findings/code/minute-hot-subdwarfs/ztf/4387807588246871296.csv
    label: ZTF g and r / 4387807588246871296
  data_inputs: Attached tables. Python 3, NumPy, SciPy and Astropy. Plotting uses Matplotlib and Pillow.
credit:
  observed_by: ESA Gaia / DPAC, ZTF and DREAMS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and DREAMS
  release: Gaia DR4, ZTF and DREAMS DR1
  usage_rules: Derived measurements with original survey credits.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex public index and selected finding texts
  - Existing project catalogue and literature crossmatches
  - Skydex repository searches, including Gaia DR4 4387807588246871296, TIC 1307052246 and GALEX J171206.5+022016
  result: The 506.65 s source is a catalogued hot subdwarf candidate. We found no matching Skydex entry for it in
    the identifier searches. Literature and alias checks are incomplete. We make no claim of discovery priority.
reported_to: not yet
---
## Plain-language summary
The sample includes possible pulsating B-type hot subdwarfs (sdBV stars), high-gravity blue large-amplitude pulsators (HG-BLAPs) and other blue pulsators. Both ZTF filters recover a 171-second cycle in one star. In a possible white dwarf, alternating cycles suggest a 13.41-minute waveform.

## Sample
Fourteen cycles last under ten minutes. The 359.85 s and 191.18 s stars appear in the hot subdwarf catalogues of [Culpan et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/662/A40) and [Geier et al.](https://ui.adsabs.harvard.edu/abs/2019A%26A...621A..38G/abstract), respectively. DREAMS 51262858 shows a 443.486 s cycle in z and 443.488 s in r. We treat each proposed classification as a hypothesis.

## Methods
We searched 144–720 cycles per day for the three illustrated stars, including ZTF data for the 191.18 s and 359.85 s sources. For the other 14, we fitted the selected period to Gaia G and its two halves. For five of these we searched ZTF g, r and combined data over 8–720 cycles per day, accepting peaks within one inverse ZTF baseline of the Gaia frequency.

## Results
Separate ZTF g and r searches recover cycles of 171.01 s, 191.18 s, 359.85 s and 23.32827 min. The 415.97 s cycle appears in g and in the combined data. Only the combined search recovers the 358.19 s cycle.

Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 6706456261495527808|2.525626706|151.537602372|Rapid sdBV candidate|A hot subdwarf candidate with BP-RP = -0.346. The 61 mmag modulation also merits a high-gravity BLAP check.|different|below|
|Gaia DR4 6370256018385020928|2.699509728|161.97058371|Rapid sdBV candidate|JL 69 is a hot subdwarf candidate with BP-RP = -0.370 and a 27 mmag cycle.|different|below|
|Gaia DR4 4304756591620092032|2.850191035|171.011462106|Rapid pulsator, possible sdBV|Both ZTF filters recover 171.01 s. The first Gaia half differs and a neighbour lies 2.19 arcsec away.|different|below|
|Gaia DR4 1820086640443029376|3.186280729|191.176843714|Rapid sdBV candidate|Geier hot subdwarf candidate. Both ZTF bands agree. The first Gaia half favours 144.08 s.|different|below|
|Gaia DR4 6043305648771400832|5.721756047|343.305362814|Possible sdBV|The alternating component at twice the 343 s period loses support with equal weights (p = 0.53).|different|below|
|Gaia DR4 1827675508377473152|5.969843935|358.190636106|Rapid sdBV candidate|A hot subdwarf candidate. The joint ZTF peak agrees while the filters individually favour daily aliases.|different|below|
|Gaia DR4 1826971683506174208|5.997455825|359.847349518|Rapid sdBV candidate|Culpan hot subdwarf candidate. Both Gaia halves and each ZTF filter recover the cycle.|different|below|
|Gaia DR4 5847091682759534976|6.049095222|362.945713296|Rapid sdBV candidate|Gaia SDB classifier score 0.989. Both halves support the 363 s trial.|different|below|
|Gaia DR4 6060696147467058304|6.319456838|379.16741031|Short-period pulsator candidate|The 379 s signal and 57 mmag amplitude merit sdBV and high-gravity BLAP tests. The parallax is weak.|different|below|
|Gaia DR4 4113172875241718656|6.355675471|381.340528254|Low-amplitude sdBV candidate|BP-RP = -0.121 and a parallax signal-to-noise ratio of 22.7 support a hot subluminous star.|different|below|
|Gaia DR4 5903670081544013696|6.70685657|402.411394182|Possible variable white dwarf|A prior white dwarf candidate. Alternation persists in both halves. Test the 13.4137 min waveform.|different|below|
|Gaia DR4 4314929037039141376|6.932875425|415.972525494|Rapid pulsator of uncertain type|ZTF g and the joint search agree. The r peak differs. A neighbour lies within 3.43 arcsec.|different|below|
|Gaia DR4 4056182649281976448|7.391436852|443.486211135|Possible hot subdwarf pulsator|DREAMS z and r give 443.486 and 443.488 s. The Gaia match is positional.|different|below|
|Gaia DR4 4387807588246871296|8.4441715634|506.650293806|Exploratory sdBV or high-gravity BLAP candidate|Gaia G and ZTF g agree. ZTF r favours 124.25 s. The two Gaia halves favour different peaks.|different|below|
|Gaia DR4 4071830241600359296|10.194789353|611.687361174|Possible hot subdwarf pulsator|Existing hot subdwarf candidate with BP-RP = -0.200. Its period lies just beyond the ten-minute cutoff.|different|below|
|Gaia DR4 1344104178424549632|23.328261513|1399.695690798|Possible delta Scuti or SX Phoenicis star|Both ZTF filters recover 23.32827 min. Gaia gives the delta Scuti or SX Phoenicis class a score of 0.848.|different|below|
|Gaia DR4 4089996441434895360|50.872183629|3052.331017716|Possible sdB g-mode pulsator|Gaia SDB score 0.993. A longer g mode or binary modulation could explain the cycle.|different|below|

The 23.33-minute star is a comparison object. Its catalogue classification offers an alternative to a compact pulsator. The combined ZTF searches reuse the individual bands and do not add an independent data set.

## Discussion
Gaia DR4 4387807588246871296 appears in the [Culpan et al. hot subdwarf candidate catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/662/A40/hotsd). Its 54 Gaia G visits give an 85.3 mmag peak-to-peak sinusoidal amplitude. ZTF g (512 points) and the joint search (1,298 points) recover 506.65 s. The joint result includes g. A [GALEX counterpart](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=II/335&-c=258.027062%20%2B2.337790&-c.rs=2) has FUV−NUV = −0.604 ± 0.071 mag. Spectroscopy could constrain surface gravity, temperature and helium abundance to distinguish a pulsating hot subdwarf from a high-gravity BLAP.

Gaia DR4 5903670081544013696 shows alternating cycles at 6.70686 min. Adding terms at half and three halves of the trial frequency improves a two-harmonic fit in both halves of the data. A 13.41371 min fold deserves testing. This does not establish an orbital period.

Two stars outside the sample illustrate the possible overlap between these classes. [Gaia 2062595376051254016](https://skydex.org/gaia-2062595376051254016-waveform) shows a large asymmetric 494.59 s cycle and is a high-gravity BLAP candidate. [Gaia 6153492553711905152](https://skydex.org/j1239-3811-116s) shows a 115.67 s cycle consistent with rapid hot subdwarf pulsation. [Kupfer et al.](https://doi.org/10.3847/2041-8213/ab263c) found overlapping atmospheric properties. Phase-resolved spectroscopy could test for the large radial motions expected in high-gravity BLAPs.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) and [DREAMS DR1](https://doi.org/10.3847/1538-4365/ae8fd4).

## Measurements and credit
[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/minute-hot-subdwarfs/periods.json). The digits reproduce the folds. Report history [#4178](https://github.com/macrogrants/skydex/pull/4178), [#4204](https://github.com/macrogrants/skydex/pull/4204), [#4245](https://github.com/macrogrants/skydex/pull/4245).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Distinguished the 23.33-minute comparison star, flagged competing peaks and clarified the weight dependence of an alternating signal.
