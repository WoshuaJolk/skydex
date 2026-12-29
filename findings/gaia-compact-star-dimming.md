---
id: gaia-compact-star-dimming
name: 83 white dwarf and hot subdwarf candidates with Gaia dimming events
batch_count: 83
short_description: Gaia caught J1727−5909 fading twice in 39-second visits. Both declines exceed those in 57 other crossings.
claim: I find two rapid declines in Gaia DR4 5912657107319406848 and compare 172 faint measurements across 83 fields with other visits to the same stars.
claim_type: candidate
kind: Dimming events in white dwarf and hot subdwarf candidates
uat:
- White dwarf stars
- Stellar photometry
- Eclipsing binary stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 261.791331
  dec_deg: -59.15972
identifiers:
- Gaia DR4 5912657107319406848
- WDJ172709.94-590934.65
- Gaia DR4 5617529529081057664
- Gaia DR4 5255150017231629312
- Gaia DR4 6726505649884641152
- Gaia DR4 5874113868969574656
- Gaia DR4 4800748966970009600
- Gaia DR4 6676862566730395264
- Gaia DR4 6159061958064310656
- Gaia DR4 3040501494524769792
- Gaia DR4 4112896249315454720
- Gaia DR4 4919747220657745024
- Gaia DR4 5241510060057434496
- Gaia DR4 5697104832014675328
- Gaia DR4 6555278330411760256
- Gaia DR4 1258222081091751040
- Gaia DR4 5224315411888897152
- Gaia DR4 1797847471582482944
- Gaia DR4 6117918164233320576
- Gaia DR4 1908087397897361024
- Gaia DR4 2707796667595813248
- Gaia DR4 3185254609798003328
- Gaia DR4 3549260814780299520
- Gaia DR4 3753815675996128512
- Gaia DR4 4507079585995687936
- Gaia DR4 4532255202500177152
- Gaia DR4 4571239452408014848
- Gaia DR4 4598837744022583808
- Gaia DR4 4741494021901979264
- Gaia DR4 4900143478091058944
- Gaia DR4 5243641768284604032
- Gaia DR4 5428459334931194880
- Gaia DR4 5497083154152655616
- Gaia DR4 5617975312333206528
- Gaia DR4 5823202082527533056
- Gaia DR4 6420610691702861824
- Gaia DR4 1445751687653671296
- Gaia DR4 1609956568076804480
- Gaia DR4 1959872333980892800
- Gaia DR4 2092937464558551296
- Gaia DR4 2420678649319024768
- Gaia DR4 2571565042316793984
- Gaia DR4 3401561871630077184
- Gaia DR4 484530348882869632
- Gaia DR4 5052296134822937344
- Gaia DR4 5368584398446004224
- Gaia DR4 5454398046883760384
- Gaia DR4 5636487961401773312
- Gaia DR4 5710872710456940160
- Gaia DR4 5830079115441992448
- Gaia DR4 6030119588109898880
- Gaia DR4 6649448683832678912
- Gaia DR4 2692577738745037056
- Gaia DR4 3912024060519024128
- Gaia DR4 1082413844007914368
- Gaia DR4 1646529795153046016
- Gaia DR4 1934637030298404608
- Gaia DR4 1985076404666624128
- Gaia DR4 2872460559763441024
- Gaia DR4 2900004906589486720
- Gaia DR4 3053298130544482048
- Gaia DR4 3061813676296955392
- Gaia DR4 3451278939879164544
- Gaia DR4 4078538018464234752
- Gaia DR4 4215314829701046656
- Gaia DR4 4227080669258880384
- Gaia DR4 4237713943140647680
- Gaia DR4 4394155000153049088
- Gaia DR4 4528927981538189824
- Gaia DR4 4573218916936434688
- Gaia DR4 4658295626347029248
- Gaia DR4 4854498184872674944
- Gaia DR4 4861002071027075200
- Gaia DR4 4976371382293281408
- Gaia DR4 5222451262937457024
- Gaia DR4 5391911843300672640
- Gaia DR4 6029870067774116992
- Gaia DR4 6456371968094371584
- Gaia DR4 6551453777998882560
- Gaia DR4 6651376844976926336
- Gaia DR4 6733760953439303168
- Gaia DR4 5065859259288353024
- Gaia DR4 5440461432062120064
- Gaia DR4 1466048332999791104
summary_rows:
- label: J1727−5909
  value: 0.35 and 0.75 mag
  dim: The two Gaia visits were 8.83 days apart
- label: Eight profiles
  value: 53 fields pass the visit screen
  dim: 30 more retained for reinspection
- label: Color information
  value: 18 fields
  dim: At least one qualifying dip in all three bands
viewer: figure
images:
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/gaia-compact-star-dimming/crossings.webp
  figure_caption: J1727−5909 and three other candidates. Each line follows a single Gaia visit. The dashed line marks the usual flux.
reproduce:
  command: python3 findings/code/gaia-compact-star-dimming/verify.py
  files:
  - path: findings/code/gaia-compact-star-dimming/verify.py
    label: Recalculate the visit contrasts, sample counts and figure
  - path: findings/code/gaia-compact-star-dimming/README.md
    label: Methods, data sources and notes on eight targets
  - path: findings/code/gaia-compact-star-dimming/catalog.csv
    label: 83 targets with sky positions, prior records and cautions
  - path: findings/code/gaia-compact-star-dimming/events.csv
    label: 172 dim measurements with times and color checks
  - path: findings/code/gaia-compact-star-dimming/detectors.csv
    label: 1,175 individual detector readings and errors
  - path: findings/code/gaia-compact-star-dimming/comparison.csv
    label: 7,273 other visits for comparison within each star
  - path: findings/code/gaia-compact-star-dimming/eight_stars.csv
    label: Gaia visit photometry for the eight stars discussed
  data_inputs: Gaia DR4 epoch photometry and individual astrometric detector measurements. See README for selection and archive identifiers.
credit:
  observed_by: ESA Gaia / DPAC
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia
  release: Gaia DR4 epoch photometry
  usage_rules: Derived measurements from public survey products. Catalog and prior search credits are in the attached README.
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main branch by exact Gaia ID for all 83 fields
  - VizieR including Gaia DR3 and VSX within 5 arcsec
  - VSX, ALeRCE, NED and web searches for the eight profiles
  result: 15 IDs occur in earlier Skydex tables. These are credited in catalog.csv. The eight profiles had no VSX entry within 20 arcsec or ALeRCE alert within 15 arcsec. NED returned nearby sources. SIMBAD coverage was incomplete. The contribution is a comparison of individual detector readings, with no claim of discovery priority for the catalog stars or their periods.
reported_to: not yet
---

## Plain-language summary

Gaia saw J1727−5909 fade twice as it crossed the camera. Each crossing lasted just 39 seconds. If a companion briefly blocks the star, fast imaging could catch the light falling and returning.

## Introduction

A single faint measurement can hide very different behavior. A star may fade during the visit, stay faint throughout it, or lose light at the edge of the detector window. I looked inside 172 such measurements for 83 white dwarf and hot subdwarf candidates.

## Methods

I compared the median flux in the last three readings with the first three, after scaling each detector by its usual reading for that star. I used 7,273 other visits to see how often changes of similar size occur. The full catalog preserves 30 fields that did not pass the visit checks, alongside 53 with at least one qualifying measurement.

## Results

WDJ172709.94−590934.65 had two dips 8.83 days apart. The light fell by 31.5% and 38.0% of the star's usual flux during those visits. Both changes exceed the absolute changes in all 57 comparison visits. Using two readings at each end gives the same direction both times.

| Gaia DR4 source ID | Deepest selected G fade (mag) | What Gaia saw |
|---|---:|---|
| 5912657107319406848 | 0.75 | Two rapid declines, three nearby stars |
| 4800748966970009600 | 1.02 | One decline and one low, nearly flat visit |
| 5224315411888897152 | 0.78 | One decline larger than in all 73 other usable visits |
| 6159061958064310656 | 0.60 | A rise and a fall, with conflicting blue light |
| 1258222081091751040 | 1.17 | A decline in a possible cataclysmic variable |
| 6117918164233320576 | 0.70 | Seven readings with a modest rise |
| 5255150017231629312 | 1.05 | Three faint visits spanning six hours in a crowded field |
| 5617529529081057664 | 0.49 | Repeated fades in all three bands |

Eighteen fields have a qualifying visit with both blue and red measurements fainter by more than 0.1 mag. Only four retain a strong contrast in both colors once measurement errors and ordinary scatter are included.

## Discussion

The two declines make J1727−5909 a priority for imaging that separates it from its neighbors. The time between visits does not establish an orbital period. Faint stars and crowded fields can mimic dips, and the comparison counts are descriptive because the visits were selected for faintness.

The [catalog](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-compact-star-dimming/catalog.csv) flags prior work, including [Hixson's eclipse search](https://skydex.org/wd-j1624-j1804-eclipse-candidates) and an [earlier TESS test](https://skydex.org/hot-subdwarf-binary-candidates-gaia-dr4-ztf#followup-tess-confirms-16-more-outside-ztf) of the last star.
