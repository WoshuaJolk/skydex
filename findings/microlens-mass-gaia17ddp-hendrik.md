---
id: microlens-mass-gaia17ddp-hendrik
name: 'Gaia17ddp: the 2017 microlensing event has a measured shift on the sky, lens mass ambiguous (1 or 4 solar masses)'
short_description: The star shifted on the sky as a lens predicts; the lens has about 1.1 or 3.8 solar masses, depending on a second star
claim: Gaia17ddp (AT 2017isp) was alerted in December 2017 as a brightening star and was later classified as a likely microlensing event. The new Gaia DR4 positions show that the star also shifted on the sky in the way a lens predicts. The lens mass is ambiguous. It is about 3.8 solar masses if the extra light in the image is not magnified by the lens, and about 1.1 solar masses if it is. Both fit equally well, so a black hole is not established.
claim_type: new measurement of a known object
status: candidate
kind: microlensing-event
uat:
- Gravitational microlensing
- Astrometry
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/microlens-mass-gaia17ddp-hendrik/field.webp
  cutouts:
  - src: findings/assets/microlens-mass-gaia17ddp-hendrik/field.webp
    label: The star in the box, Pan-STARRS color image, 79 arcsec wide
  figure: findings/assets/microlens-mass-gaia17ddp-hendrik/mass_two_models.png
  figure_caption: Lens mass under the two assumptions about the second star. The data do not prefer either one.
  cutout_label: The star in the box, Pan-STARRS color image, 79 arcsec wide
  crosshair: true
  fov_arcsec: 79
  survey: auto
coords:
  ra_deg: 293.58518
  dec_deg: 28.2014
  epoch_mjd: 58094.7
identifiers:
- Gaia17ddp
- AT 2017isp
- Gaia DR4 2025457412370447232
summary_rows:
- label: Light curve
  value: peak December 2017, three times brighter, Einstein time about 85 days
  dim: Gaia and ZTF fitted together
- label: Shift on the sky
  value: Einstein radius about 1.7 or 4.1 mas, depending on the model
  dim: chi2 197 without lens, 94 with lens, 120 transits
- label: Lens mass
  value: about 1.1 or 3.8 solar masses
  dim: 95 percent ranges 0.65 to 2.1 and 1.8 to 8.3; the data prefer neither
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
      - - 2014.8278
        - 17.132
      - - 2014.828
        - 17.139
      - - 2014.9211
        - 17.122
      - - 2014.9216
        - 17.115
      - - 2014.9832
        - 17.125
      - - 2014.9834
        - 17.133
      - - 2015.1257
        - 17.127
      - - 2015.1262
        - 17.13
      - - 2015.1264
        - 17.134
      - - 2015.1858
        - 17.125
      - - 2015.186
        - 17.12
      - - 2015.285
        - 17.136
      - - 2015.2852
        - 17.124
      - - 2015.3837
        - 17.127
      - - 2015.5626
        - 17.128
      - - 2015.5628
        - 17.128
      - - 2015.5633
        - 17.125
      - - 2015.5635
        - 17.127
      - - 2015.5852
        - 17.13
      - - 2015.5854
        - 17.135
      - - 2015.5859
        - 17.125
      - - 2015.7664
        - 17.144
      - - 2015.7666
        - 17.128
      - - 2015.8581
        - 17.129
      - - 2015.8583
        - 17.114
      - - 2015.9636
        - 17.122
      - - 2015.9641
        - 17.116
      - - 2016.0162
        - 17.122
      - - 2016.0164
        - 17.122
      - - 2016.1585
        - 17.126
      - - 2016.1587
        - 17.149
      - - 2016.1592
        - 17.123
      - - 2016.2278
        - 17.112
      - - 2016.3159
        - 17.134
      - - 2016.4212
        - 17.121
      - - 2016.4214
        - 17.121
      - - 2016.4657
        - 17.121
      - - 2016.4659
        - 17.125
      - - 2016.5935
        - 17.148
      - - 2016.5937
        - 17.119
      - - 2016.6198
        - 17.126
      - - 2016.6202
        - 17.13
      - - 2016.7378
        - 17.134
      - - 2016.738
        - 17.115
      - - 2016.8042
        - 17.125
      - - 2017.0089
        - 17.126
      - - 2017.0094
        - 17.123
      - - 2017.0096
        - 17.121
      - - 2017.0101
        - 17.115
      - - 2017.0519
        - 17.115
      - - 2017.0521
        - 17.114
      - - 2017.0526
        - 17.118
      - - 2017.0528
        - 17.122
      - - 2017.0535
        - 17.12
      - - 2017.1905
        - 17.119
      - - 2017.191
        - 17.115
      - - 2017.2676
        - 17.11
      - - 2017.2678
        - 17.102
      - - 2017.3465
        - 17.095
      - - 2017.4584
        - 17.093
      - - 2017.4586
        - 17.083
      - - 2017.4942
        - 17.082
      - - 2017.4947
        - 17.076
      - - 2017.6225
        - 17.051
      - - 2017.6227
        - 17.043
      - - 2017.6556
        - 17.029
      - - 2017.6561
        - 17.03
      - - 2017.7675
        - 16.918
      - - 2017.7677
        - 16.916
      - - 2017.8421
        - 16.702
      - - 2017.9201
        - 15.923
      - - 2017.9203
        - 15.914
      - - 2018.0535
        - 16.849
      - - 2018.0537
        - 16.844
      - - 2018.0542
        - 16.855
      - - 2018.0549
        - 16.851
      - - 2018.0946
        - 16.945
      - - 2018.0948
        - 16.947
      - - 2018.0953
        - 16.953
      - - 2018.0955
        - 16.937
      - - 2018.0962
        - 16.956
      - - 2018.2221
        - 17.059
      - - 2018.2226
        - 17.064
      - - 2018.3067
        - 17.088
      - - 2018.3069
        - 17.124
      - - 2018.3772
        - 17.104
      - - 2018.4948
        - 17.142
      - - 2018.495
        - 17.117
      - - 2018.5236
        - 17.116
      - - 2018.5238
        - 17.111
      - - 2018.6514
        - 17.117
      - - 2018.6516
        - 17.109
      - - 2018.6925
        - 17.119
      - - 2018.7978
        - 17.122
      - - 2018.8807
        - 17.127
      - - 2018.8812
        - 17.117
      - - 2018.951
        - 17.119
      - - 2018.9512
        - 17.113
      - - 2019.0915
        - 17.113
      - - 2019.092
        - 17.121
      - - 2019.0922
        - 17.127
      - - 2019.0927
        - 17.118
      - - 2019.1413
        - 17.118
      - - 2019.1415
        - 17.122
      - - 2019.142
        - 17.115
      - - 2019.1422
        - 17.117
      - - 2019.2537
        - 17.13
      - - 2019.3452
        - 17.131
      - - 2019.3454
        - 17.123
      - - 2019.407
        - 17.125
      - - 2019.5298
        - 17.122
      - - 2019.53
        - 17.133
      - - 2019.5305
        - 17.131
      - - 2019.5307
        - 17.124
      - - 2019.5999
        - 17.129
      - - 2019.6001
        - 17.131
      - - 2019.6006
        - 17.123
      - - 2019.6008
        - 17.134
      - - 2019.6529
        - 17.128
      - - 2019.6534
        - 17.124
      - - 2019.6536
        - 17.129
      - - 2019.7665
        - 17.127
      - - 2019.7667
        - 17.123
      - - 2019.857
        - 17.129
      - - 2019.9153
        - 17.129
      - - 2020.0308
        - 17.133
      - - 2020.0313
        - 17.133
      - - 2020.0525
        - 17.126
      - - 2020.0527
        - 17.134
reproduce:
  command: python3 findings/code/microlens-mass-gaia17ddp-hendrik/analyze.py
  files:
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/analyze.py
    label: Light curve fit and test of the shift (needs numpy and scipy)
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/gaia_photometry.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/gaia_astrometry.csv
    label: Gaia DR4 epoch astrometry per transit
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/README.md
    label: What each file contains
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/fit_two_blend_models.py
    label: Fit of both blend models (needs numpy and scipy, about two minutes)
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/photometry.csv
    label: Input light curve for that fit, per-visit averages
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/astrometry.csv
    label: Input positions for that fit, per-visit averages
  - path: findings/code/microlens-mass-gaia17ddp-hendrik/result_gaia17ddp.json
    label: Result of that fit
  repo: null
  data_inputs: Gaia DR4 epoch photometry from the public LSDB mirror, epoch astrometry from the ESA Gaia archive, ZTF light curves from IRSA for the joint fit.
credit:
  observed_by: ESA Gaia, DPAC, Gaia Photometric Science Alerts, LSDB, Zwicky Transient Facility, IRSA, Pan-STARRS
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by testing Gaia DR4 positions of stars once alerted as outbursts
data:
  survey: Gaia
  release: DR4 epoch photometry and epoch astrometry
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - arXiv 2611.24561 (Gaia alerts with masses), 2612.04044 (Gaia DR4 microlensing), 2612.06217 (dark lenses), 2504.11546
  - Gaia DR3 microlensing catalog
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and Zenodo
  - web search
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: The brightening is known as Gaia17ddp, and a machine-learning paper (arXiv 2201.12209) lists it as a likely microlensing event. No measurement of the lens mass was found. SIMBAD and NED could not be queried.
reported_to: not yet
---

## Plain-language summary
In December 2017 an ordinary star in Cygnus became three times brighter for a few weeks. Something had passed almost exactly in front of it and focused its light by gravity. While this happened, the star seemed to shift on the sky by about half a thousandth of an arcsecond, first one way and then the other. Gaia recorded that for five years. The size of the shift gives the mass of the thing in front, but there is a catch: a second star sits almost at the same spot. If the lens did not magnify that star, the mass is about 3.8 Suns, which would point to a black hole. If the lens magnified it too, the mass is only about 1.1 Suns. Then the lens could be something ordinary and faint, such as a white dwarf. The data fit both equally well.

## Evidence
**Current result (corrected 2026-12-29).** A new joint fit of light curve and positions was run for two assumptions about the second star:

| | second star not lensed | second star lensed too |
|---|---|---|
| Lens mass, median (95 percent range), solar masses | 3.8 (1.8 to 8.3) | 1.14 (0.65 to 2.1) |
| Probability of more than 3 solar masses | 73 percent | 0.5 percent |
| Best log posterior | 27.5 | 28.2 |
| Light curve chi2, 129 points | 90.4 | 90.0 |
| Gain in chi2 from the shift, 123 positions | 40 | 42 |
| Offset of the second star, mas | 3.5 ± 0.7 | 5.5 ± 1.0 |

With the positional residuals in random order, 16 trial fits (made with the first model) gain at most 1.6 in chi2.

**First analysis (superseded for the mass).** It did not consider that the second star could be magnified as well.
- **Shift in the predicted pattern.** Direction and timing come from the light curve, only the size is free. The fit improves by about 90 to 100 in chi squared. The same pattern moved in time gains far less.
- **Two separate analyses.** A second fit with different code gave 3 to 4 solar masses, under the same assumption.
- **Extra light tested.** About 70 percent of the light does not come from the lensed star. If it sits at the lens, the mass drops to about 3 solar masses (95 percent range 1.8 to 4.6). If it does not, the mass is about 4.6 (2.8 to 7.7). A fixed offset between the two lights does not explain the shift.

Output of the script, using Gaia alone:
- u0 positive: Einstein time 86 ± 5 days, parallax 0.154 ± 0.028, lensed star gives 28 percent of the light, light curve chi2 154 for 129 points
-   star without lens: chi2 196 for 120 transits
-   lens, extra light at the source: chi2 95, Einstein radius 5.3 ± 0.5 mas, mass 4.2 solar masses
-   lens, extra light at the lens: chi2 93, Einstein radius 3.5 ± 0.3 mas, mass 2.8 solar masses
-   no lens shift, only a fixed offset between star and extra light: chi2 158; with lens and offset 85
-   gain in chi2 if the lens pattern is moved in time: -600 d 6, -300 d 8, +0 d 101, +300 d 11, +500 d 16, +900 d 8
- u0 negative: Einstein time 83 ± 5 days, parallax 0.169 ± 0.031, lensed star gives 28 percent of the light, light curve chi2 154 for 129 points
-   star without lens: chi2 196 for 120 transits
-   lens, extra light at the source: chi2 108, Einstein radius 5.0 ± 0.5 mas, mass 3.7 solar masses
-   lens, extra light at the lens: chi2 108, Einstein radius 3.3 ± 0.4 mas, mass 2.4 solar masses
-   no lens shift, only a fixed offset between star and extra light: chi2 158; with lens and offset 85
-   gain in chi2 if the lens pattern is moved in time: -600 d 6, -300 d 9, +0 d 88, +300 d 11, +500 d 13, +900 d 9

## Limits
- **The second star decides the mass.** Whether it was magnified as well cannot be told from these data.
- **The extra light also weakens the shift in the first analysis.** If it is allowed its own free motion on the sky, the gain drops to about 12 in chi squared, and tests with shifted times reach 8.
- Gaia saw the peak in a single visit, so the light curve near maximum is thin.
- A binary lens has not been tested.
- The mass error depends mostly on the parallax from the light curve, which is known to about 20 percent.

## Confidence
- **Microlensing event:** very high.
- **Shift on the sky caused by the lens:** likely.
- **Dark lens above two solar masses:** open. It holds only if the second star was not lensed.
- **Black hole:** not established.

## What would help
A sharp image to separate the extra light, a spectrum of the blend, and a joint fit with other photometry from late 2017.

## Corrections
- 2026-12-29: the title and claim gave 3 to 5 solar masses and called the lens probably a black hole or a very heavy neutron star. That assumed the second star in the image was not magnified. A model in which it is magnified fits equally well and gives about 1.1 solar masses. Title, claim, summary and confidence were changed, and the new fit was added. The microlensing event and the measured shift stand.
