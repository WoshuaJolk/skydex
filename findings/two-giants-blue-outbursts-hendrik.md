---
id: two-giants-blue-outbursts-hendrik
name: '2MASS J09112980-3159182 and 2MASS J17563308-2850089: two red giants with unreported blue outbursts in 2018 and 2019'
short_description: Two quiet red giants that suddenly turned brighter and bluer, probably new symbiotic stars
claim: 2MASS J09112980-3159182 was constant within 0.02 mag for five years, then became twice as bright in Gaia G and 4.4 times in the near ultraviolet by November 2019, and was back to normal in February 2021. 2MASS J17563308-2850089 became 37 times brighter in g and 5.6 times in i between fall 2018 and April 2019. In both cases the new light is much bluer than the giant. A hot companion that takes gas from the giant is the best explanation.
claim_type: new discovery
status: candidate
kind: symbiotic-star-candidate
uat:
- Symbiotic binary stars
- Red giant stars
- Stellar accretion
- Variable stars
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/two-giants-blue-outbursts-hendrik/giant-blue-outburst-a2.webp
  cutouts:
  - src: findings/assets/two-giants-blue-outbursts-hendrik/giant-blue-outburst-a1.webp
    label: SkyMapper u, 2018 and early 2019, 60 arcsec wide, north up
  - src: findings/assets/two-giants-blue-outbursts-hendrik/giant-blue-outburst-a2.webp
    label: SkyMapper u, November 2019, at the peak
  - src: findings/assets/two-giants-blue-outbursts-hendrik/giant-blue-outburst-a3.webp
    label: SkyMapper u, February 2021
  cutout_label: SkyMapper u, November 2019, at the peak
  crosshair: true
  survey: auto
coords:
  ra_deg: 137.87412
  dec_deg: -31.98839
  epoch_mjd: 58800.0
identifiers:
- 2MASS J09112980-3159182
- Gaia DR3 5634109477232817920
- TIC 18705515
- 2MASS J17563308-2850089
- Gaia DR4 4062554422208760064
summary_rows:
- label: Before
  value: G 15.03, constant within 0.02 mag
  dim: 2014 to March 2019
- label: Peak
  value: G 14.26, 2.0 times brighter
  dim: November 2019
- label: By color
  value: u 4.4, BP 2.5, G 2.0, RP 1.7 times brighter
- label: After
  value: back to normal in February 2021
- label: Parallax
  value: 0.13 mas, so a giant several kpc away
- label: Gaia BP
  value: 17.8 to 14.3
  dim: between early September 2018 and early 2019
- label: SkyMapper g
  value: 37 times brighter in April 2019
  dim: own photometry with ten neighbor stars
- label: Decline
  value: 1.6 times the old level in i, July 2021
  dim: 4.9 times in September 2020
- label: Before the outburst
  value: red giant, 2MASS K 7.8, J-K 1.8
  dim: listed as a semi-regular variable from Gaia DR3
viewer_data:
  export_pill: Gaia
  plot:
    mode: scatter
    x_label: Year
    y_label: Magnitude
    invert_y: true
    series:
    - label: Gaia BP
      color: '#4f7fa8'
      style: points
      points:
      - - 2014.837
        - 15.664
      - - 2014.905
        - 15.61
      - - 2014.906
        - 15.597
      - - 2014.986
        - 15.62
      - - 2015.126
        - 15.635
      - - 2015.127
        - 15.635
      - - 2015.127
        - 15.625
      - - 2015.127
        - 15.642
      - - 2015.127
        - 15.636
      - - 2015.128
        - 15.642
      - - 2015.129
        - 15.641
      - - 2015.129
        - 15.609
      - - 2015.129
        - 15.62
      - - 2015.129
        - 15.616
      - - 2015.13
        - 15.629
      - - 2015.13
        - 15.612
      - - 2015.131
        - 15.626
      - - 2015.131
        - 15.606
      - - 2015.132
        - 15.6
      - - 2015.132
        - 15.603
      - - 2015.14
        - 15.651
      - - 2015.14
        - 15.64
      - - 2015.141
        - 15.648
      - - 2015.141
        - 15.645
      - - 2015.142
        - 15.646
      - - 2015.142
        - 15.657
      - - 2015.142
        - 15.656
      - - 2015.142
        - 15.652
      - - 2015.143
        - 15.653
      - - 2015.143
        - 15.649
      - - 2015.144
        - 15.651
      - - 2015.144
        - 15.632
      - - 2015.145
        - 15.627
      - - 2015.145
        - 15.634
      - - 2015.146
        - 15.609
      - - 2015.376
        - 15.615
      - - 2015.57
        - 15.621
      - - 2015.57
        - 15.604
      - - 2015.595
        - 15.649
      - - 2015.726
        - 15.609
      - - 2015.726
        - 15.609
      - - 2015.727
        - 15.616
      - - 2015.758
        - 15.621
      - - 2015.758
        - 15.612
      - - 2015.866
        - 15.64
      - - 2015.944
        - 15.614
      - - 2015.944
        - 15.615
      - - 2016.016
        - 15.651
      - - 2016.016
        - 15.646
      - - 2016.167
        - 15.611
      - - 2016.167
        - 15.652
      - - 2016.168
        - 15.637
      - - 2016.168
        - 15.633
      - - 2016.168
        - 15.66
      - - 2016.169
        - 15.638
      - - 2016.169
        - 15.656
      - - 2016.169
        - 15.664
      - - 2016.196
        - 15.641
      - - 2016.197
        - 15.647
      - - 2016.197
        - 15.652
      - - 2016.197
        - 15.643
      - - 2016.198
        - 15.653
      - - 2016.198
        - 15.653
      - - 2016.327
        - 15.596
      - - 2016.416
        - 15.569
      - - 2016.416
        - 15.6
      - - 2016.482
        - 15.631
      - - 2016.482
        - 15.63
      - - 2016.607
        - 15.654
      - - 2016.608
        - 15.618
      - - 2016.608
        - 15.608
      - - 2016.622
        - 15.568
      - - 2016.622
        - 15.653
      - - 2016.623
        - 15.649
      - - 2016.623
        - 15.648
      - - 2016.753
        - 15.601
      - - 2016.794
        - 15.591
      - - 2016.794
        - 15.601
      - - 2016.896
        - 15.62
      - - 2016.983
        - 15.616
      - - 2017.046
        - 15.641
      - - 2017.047
        - 15.65
      - - 2017.2
        - 15.621
      - - 2017.2
        - 15.615
      - - 2017.201
        - 15.614
      - - 2017.201
        - 15.61
      - - 2017.248
        - 15.615
      - - 2017.249
        - 15.608
      - - 2017.249
        - 15.616
      - - 2017.359
        - 15.621
      - - 2017.455
        - 15.619
      - - 2017.455
        - 15.567
      - - 2017.642
        - 15.609
      - - 2017.643
        - 15.598
      - - 2017.643
        - 15.611
      - - 2017.643
        - 15.617
      - - 2017.644
        - 15.624
      - - 2017.645
        - 15.601
      - - 2017.645
        - 15.621
      - - 2017.648
        - 15.653
      - - 2017.649
        - 15.667
      - - 2017.649
        - 15.637
      - - 2017.65
        - 15.636
      - - 2017.65
        - 15.636
      - - 2017.65
        - 15.651
      - - 2017.65
        - 15.596
      - - 2017.651
        - 15.628
      - - 2017.651
        - 15.632
      - - 2017.652
        - 15.635
      - - 2017.925
        - 15.61
      - - 2018.026
        - 15.621
      - - 2018.077
        - 15.618
      - - 2018.077
        - 15.614
      - - 2018.078
        - 15.607
      - - 2018.232
        - 15.544
      - - 2018.232
        - 15.594
      - - 2018.232
        - 15.587
      - - 2018.233
        - 15.607
      - - 2018.294
        - 15.614
      - - 2018.294
        - 15.606
      - - 2018.39
        - 15.608
      - - 2018.39
        - 15.606
      - - 2018.494
        - 15.638
      - - 2018.54
        - 15.622
      - - 2018.54
        - 15.631
      - - 2018.672
        - 15.613
      - - 2018.672
        - 15.629
      - - 2018.672
        - 15.592
      - - 2018.673
        - 15.641
      - - 2018.684
        - 15.591
      - - 2018.684
        - 15.613
      - - 2018.685
        - 15.631
      - - 2018.685
        - 15.58
      - - 2018.869
        - 15.617
      - - 2018.955
        - 15.626
      - - 2019.073
        - 15.611
      - - 2019.073
        - 15.633
      - - 2019.073
        - 15.589
      - - 2019.074
        - 15.613
      - - 2019.074
        - 15.605
      - - 2019.108
        - 15.602
      - - 2019.109
        - 15.617
      - - 2019.109
        - 15.632
      - - 2019.109
        - 15.609
      - - 2019.11
        - 15.616
      - - 2019.264
        - 15.632
      - - 2019.336
        - 15.501
      - - 2019.532
        - 15.123
      - - 2019.581
        - 15.087
      - - 2019.581
        - 15.11
      - - 2019.581
        - 15.094
      - - 2019.582
        - 15.1
      - - 2019.582
        - 15.101
      - - 2019.582
        - 15.107
      - - 2019.617
        - 15.035
      - - 2019.617
        - 15.034
      - - 2019.617
        - 15.001
      - - 2019.618
        - 15.026
      - - 2019.618
        - 15.011
      - - 2019.619
        - 14.997
      - - 2019.777
        - 14.861
      - - 2019.848
        - 14.62
      - - 2020.033
        - 15.176
      - - 2020.033
        - 15.18
    - label: Gaia G
      color: '#b8862b'
      style: points
      points:
      - - 2014.837
        - 15.063
      - - 2014.905
        - 15.027
      - - 2014.906
        - 15.021
      - - 2014.986
        - 15.037
      - - 2015.126
        - 15.043
      - - 2015.127
        - 15.042
      - - 2015.127
        - 15.044
      - - 2015.127
        - 15.04
      - - 2015.127
        - 15.039
      - - 2015.128
        - 15.04
      - - 2015.128
        - 15.039
      - - 2015.129
        - 15.034
      - - 2015.129
        - 15.033
      - - 2015.129
        - 15.027
      - - 2015.129
        - 15.028
      - - 2015.13
        - 15.022
      - - 2015.13
        - 15.021
      - - 2015.131
        - 15.02
      - - 2015.131
        - 15.016
      - - 2015.132
        - 15.014
      - - 2015.132
        - 15.017
      - - 2015.14
        - 15.048
      - - 2015.14
        - 15.052
      - - 2015.141
        - 15.052
      - - 2015.141
        - 15.055
      - - 2015.142
        - 15.05
      - - 2015.142
        - 15.051
      - - 2015.142
        - 15.041
      - - 2015.142
        - 15.049
      - - 2015.143
        - 15.046
      - - 2015.143
        - 15.047
      - - 2015.144
        - 15.043
      - - 2015.144
        - 15.045
      - - 2015.144
        - 15.036
      - - 2015.145
        - 15.031
      - - 2015.145
        - 15.03
      - - 2015.146
        - 15.024
      - - 2015.296
        - 15.039
      - - 2015.376
        - 15.02
      - - 2015.57
        - 15.021
      - - 2015.57
        - 15.02
      - - 2015.595
        - 15.047
      - - 2015.726
        - 15.017
      - - 2015.726
        - 15.023
      - - 2015.727
        - 15.025
      - - 2015.758
        - 15.033
      - - 2015.758
        - 15.037
      - - 2015.866
        - 15.047
      - - 2015.944
        - 15.034
      - - 2015.944
        - 15.032
      - - 2016.016
        - 15.05
      - - 2016.016
        - 15.047
      - - 2016.167
        - 15.05
      - - 2016.167
        - 15.051
      - - 2016.168
        - 15.053
      - - 2016.168
        - 15.051
      - - 2016.168
        - 15.05
      - - 2016.169
        - 15.058
      - - 2016.169
        - 15.051
      - - 2016.169
        - 15.054
      - - 2016.196
        - 15.048
      - - 2016.196
        - 15.052
      - - 2016.197
        - 15.053
      - - 2016.197
        - 15.062
      - - 2016.197
        - 15.056
      - - 2016.198
        - 15.056
      - - 2016.198
        - 15.058
      - - 2016.327
        - 15.012
      - - 2016.327
        - 15.013
      - - 2016.416
        - 15.015
      - - 2016.416
        - 15.016
      - - 2016.482
        - 15.033
      - - 2016.482
        - 15.034
      - - 2016.607
        - 15.04
      - - 2016.608
        - 15.038
      - - 2016.608
        - 15.034
      - - 2016.622
        - 15.055
      - - 2016.622
        - 15.053
      - - 2016.623
        - 15.048
      - - 2016.623
        - 15.051
      - - 2016.753
        - 15.019
      - - 2016.794
        - 15.007
      - - 2016.794
        - 15.009
      - - 2016.896
        - 15.046
      - - 2016.983
        - 15.065
      - - 2017.046
        - 15.041
      - - 2017.047
        - 15.035
      - - 2017.2
        - 15.024
      - - 2017.2
        - 15.022
      - - 2017.201
        - 15.017
      - - 2017.201
        - 15.016
      - - 2017.248
        - 15.015
      - - 2017.249
        - 15.015
      - - 2017.249
        - 15.018
      - - 2017.359
        - 15.036
      - - 2017.455
        - 15.023
      - - 2017.455
        - 15.019
      - - 2017.511
        - 15.035
      - - 2017.642
        - 15.021
      - - 2017.643
        - 15.018
      - - 2017.643
        - 15.015
      - - 2017.643
        - 15.022
      - - 2017.644
        - 15.031
      - - 2017.645
        - 15.036
      - - 2017.645
        - 15.043
      - - 2017.648
        - 15.052
      - - 2017.649
        - 15.052
      - - 2017.649
        - 15.051
      - - 2017.65
        - 15.045
      - - 2017.65
        - 15.048
      - - 2017.65
        - 15.046
      - - 2017.65
        - 15.043
      - - 2017.651
        - 15.04
      - - 2017.651
        - 15.036
      - - 2017.652
        - 15.032
      - - 2017.781
        - 15.026
      - - 2017.781
        - 15.025
      - - 2017.832
        - 15.043
      - - 2017.925
        - 15.022
      - - 2017.925
        - 15.018
      - - 2018.026
        - 15.038
      - - 2018.026
        - 15.038
      - - 2018.077
        - 15.014
      - - 2018.077
        - 15.012
      - - 2018.078
        - 15.01
      - - 2018.232
        - 15.008
      - - 2018.232
        - 15.012
      - - 2018.232
        - 15.008
      - - 2018.233
        - 15.016
      - - 2018.294
        - 15.02
      - - 2018.294
        - 15.021
      - - 2018.39
        - 15.032
      - - 2018.39
        - 15.029
      - - 2018.494
        - 15.045
      - - 2018.54
        - 15.04
      - - 2018.54
        - 15.038
      - - 2018.672
        - 15.042
      - - 2018.672
        - 15.042
      - - 2018.672
        - 15.046
      - - 2018.673
        - 15.045
      - - 2018.684
        - 15.007
      - - 2018.684
        - 15.007
      - - 2018.685
        - 15.006
      - - 2018.685
        - 15.01
      - - 2018.809
        - 15.037
      - - 2018.869
        - 15.036
      - - 2018.955
        - 15.016
      - - 2019.073
        - 15.025
      - - 2019.073
        - 15.025
      - - 2019.073
        - 15.022
      - - 2019.074
        - 15.021
      - - 2019.074
        - 15.018
      - - 2019.108
        - 15.016
      - - 2019.109
        - 15.024
      - - 2019.109
        - 15.025
      - - 2019.109
        - 15.027
      - - 2019.11
        - 15.032
      - - 2019.264
        - 15.046
      - - 2019.264
        - 15.052
      - - 2019.336
        - 14.958
      - - 2019.532
        - 14.667
      - - 2019.532
        - 14.648
      - - 2019.581
        - 14.65
      - - 2019.581
        - 14.658
      - - 2019.581
        - 14.654
      - - 2019.582
        - 14.658
      - - 2019.582
        - 14.656
      - - 2019.582
        - 14.659
      - - 2019.617
        - 14.598
      - - 2019.617
        - 14.594
      - - 2019.617
        - 14.585
      - - 2019.618
        - 14.585
      - - 2019.618
        - 14.58
      - - 2019.619
        - 14.578
      - - 2019.777
        - 14.436
      - - 2019.777
        - 14.451
      - - 2019.848
        - 14.258
      - - 2019.929
        - 14.483
      - - 2020.033
        - 14.686
      - - 2020.033
        - 14.686
    - label: Gaia RP
      color: '#c2513f'
      style: points
      points:
      - - 2014.837
        - 14.299
      - - 2014.905
        - 14.27
      - - 2014.906
        - 14.266
      - - 2014.986
        - 14.274
      - - 2015.126
        - 14.223
      - - 2015.127
        - 14.279
      - - 2015.127
        - 14.288
      - - 2015.127
        - 14.286
      - - 2015.127
        - 14.284
      - - 2015.128
        - 14.291
      - - 2015.129
        - 14.276
      - - 2015.129
        - 14.278
      - - 2015.129
        - 14.266
      - - 2015.129
        - 14.276
      - - 2015.13
        - 14.263
      - - 2015.13
        - 14.257
      - - 2015.131
        - 14.27
      - - 2015.131
        - 14.261
      - - 2015.132
        - 14.253
      - - 2015.132
        - 14.254
      - - 2015.14
        - 14.3
      - - 2015.14
        - 14.297
      - - 2015.141
        - 14.299
      - - 2015.141
        - 14.294
      - - 2015.142
        - 14.302
      - - 2015.142
        - 14.293
      - - 2015.142
        - 14.297
      - - 2015.143
        - 14.281
      - - 2015.143
        - 14.296
      - - 2015.144
        - 14.286
      - - 2015.144
        - 14.289
      - - 2015.145
        - 14.269
      - - 2015.145
        - 14.269
      - - 2015.376
        - 14.257
      - - 2015.57
        - 14.256
      - - 2015.57
        - 14.255
      - - 2015.595
        - 14.293
      - - 2015.726
        - 14.172
      - - 2015.726
        - 14.263
      - - 2015.727
        - 14.273
      - - 2015.758
        - 14.275
      - - 2015.758
        - 14.259
      - - 2015.866
        - 14.294
      - - 2015.944
        - 14.286
      - - 2015.944
        - 14.277
      - - 2016.016
        - 14.295
      - - 2016.016
        - 14.289
      - - 2016.167
        - 14.298
      - - 2016.167
        - 14.3
      - - 2016.168
        - 14.221
      - - 2016.168
        - 14.304
      - - 2016.168
        - 14.306
      - - 2016.169
        - 14.297
      - - 2016.169
        - 14.293
      - - 2016.169
        - 14.295
      - - 2016.196
        - 14.292
      - - 2016.197
        - 14.301
      - - 2016.197
        - 14.286
      - - 2016.197
        - 14.3
      - - 2016.198
        - 14.292
      - - 2016.327
        - 14.251
      - - 2016.416
        - 14.264
      - - 2016.416
        - 14.258
      - - 2016.482
        - 14.282
      - - 2016.482
        - 14.244
      - - 2016.607
        - 14.276
      - - 2016.608
        - 14.285
      - - 2016.608
        - 14.274
      - - 2016.622
        - 14.297
      - - 2016.622
        - 14.293
      - - 2016.623
        - 14.297
      - - 2016.623
        - 13.965
      - - 2016.753
        - 14.268
      - - 2016.794
        - 14.249
      - - 2016.794
        - 14.254
      - - 2016.896
        - 14.294
      - - 2016.983
        - 14.297
      - - 2017.046
        - 14.286
      - - 2017.047
        - 14.275
      - - 2017.2
        - 14.26
      - - 2017.2
        - 14.259
      - - 2017.201
        - 14.265
      - - 2017.248
        - 14.262
      - - 2017.249
        - 14.259
      - - 2017.249
        - 14.256
      - - 2017.359
        - 14.276
      - - 2017.455
        - 14.264
      - - 2017.455
        - 14.259
      - - 2017.642
        - 14.257
      - - 2017.643
        - 14.265
      - - 2017.643
        - 14.257
      - - 2017.643
        - 14.253
      - - 2017.644
        - 14.275
      - - 2017.645
        - 14.278
      - - 2017.645
        - 14.283
      - - 2017.648
        - 14.296
      - - 2017.649
        - 14.285
      - - 2017.649
        - 14.286
      - - 2017.65
        - 14.287
      - - 2017.65
        - 14.293
      - - 2017.65
        - 14.28
      - - 2017.65
        - 14.285
      - - 2017.651
        - 14.277
      - - 2017.651
        - 14.274
      - - 2017.652
        - 14.268
      - - 2017.925
        - 14.258
      - - 2018.026
        - 14.276
      - - 2018.077
        - 14.263
      - - 2018.077
        - 14.254
      - - 2018.078
        - 14.258
      - - 2018.232
        - 14.254
      - - 2018.232
        - 14.251
      - - 2018.233
        - 14.263
      - - 2018.294
        - 14.271
      - - 2018.294
        - 14.261
      - - 2018.39
        - 14.268
      - - 2018.39
        - 14.291
      - - 2018.494
        - 14.284
      - - 2018.54
        - 14.292
      - - 2018.54
        - 14.281
      - - 2018.672
        - 14.281
      - - 2018.672
        - 14.274
      - - 2018.672
        - 14.273
      - - 2018.673
        - 14.291
      - - 2018.684
        - 14.259
      - - 2018.684
        - 14.248
      - - 2018.685
        - 14.261
      - - 2018.685
        - 14.231
      - - 2018.809
        - 14.269
      - - 2018.869
        - 14.281
      - - 2018.955
        - 14.258
      - - 2019.073
        - 14.27
      - - 2019.073
        - 14.26
      - - 2019.073
        - 14.264
      - - 2019.074
        - 14.263
      - - 2019.074
        - 14.266
      - - 2019.108
        - 14.257
      - - 2019.109
        - 14.263
      - - 2019.109
        - 14.26
      - - 2019.109
        - 14.272
      - - 2019.11
        - 14.273
      - - 2019.264
        - 14.289
      - - 2019.264
        - 14.297
      - - 2019.336
        - 14.219
      - - 2019.532
        - 14.017
      - - 2019.581
        - 14.008
      - - 2019.581
        - 14.011
      - - 2019.582
        - 14.014
      - - 2019.582
        - 14.008
      - - 2019.582
        - 14.006
      - - 2019.617
        - 13.951
      - - 2019.617
        - 13.951
      - - 2019.617
        - 13.95
      - - 2019.618
        - 13.947
      - - 2019.618
        - 13.941
      - - 2019.619
        - 13.857
      - - 2019.777
        - 13.827
      - - 2019.777
        - 13.827
      - - 2019.848
        - 13.677
      - - 2020.033
        - 13.99
      - - 2020.033
        - 13.999
reproduce:
  command: python3 findings/code/two-giants-blue-outbursts-hendrik/analyze.py
  files:
  - path: findings/code/two-giants-blue-outbursts-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/two-giants-blue-outbursts-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/two-giants-blue-outbursts-hendrik/README.md
    label: What each folder contains
  - path: findings/code/two-giants-blue-outbursts-hendrik/giant-blue-outburst/analyze.py
    label: 'giant-blue-outburst: Size, duration and color of the outburst'
  - path: findings/code/two-giants-blue-outbursts-hendrik/giant-blue-outburst/gaia.csv
    label: 'giant-blue-outburst: Gaia DR4 epoch photometry'
  - path: findings/code/two-giants-blue-outbursts-hendrik/giant-blue-outburst/skymapper.csv
    label: 'giant-blue-outburst: SkyMapper photometry'
  - path: findings/code/two-giants-blue-outbursts-hendrik/symbiotic-outburst/analyze.py
    label: 'symbiotic-outburst: Summary of the outburst (standard library only)'
  - path: findings/code/two-giants-blue-outbursts-hendrik/symbiotic-outburst/gaia.csv
    label: 'symbiotic-outburst: Gaia DR4 epoch photometry'
  - path: findings/code/two-giants-blue-outbursts-hendrik/symbiotic-outburst/skymapper.csv
    label: 'symbiotic-outburst: Photometry on SkyMapper images'
  repo: null
  data_inputs: Gaia DR4 epoch photometry from the public LSDB mirror, SkyMapper DR4 images. Gaia DR4 epoch photometry from the public LSDB mirror, SkyMapper DR4 images from the public image service.
credit:
  observed_by: ESA Gaia, DPAC, LSDB, SkyMapper
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching Gaia DR4 for stars that suddenly change their color
data:
  survey: Gaia, SkyMapper
  release: Gaia DR4 epoch photometry, SkyMapper DR4; Gaia DR4 epoch photometry, SkyMapper DR4 images
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - AAVSO VSX (mirror copy, not up to date)
  - Transient Name Server (mirror copy)
  - OpenAlex
  - Zenodo
  - VizieR (IDIA mirror)
  - Skydex main, by position
  - Gaia alerts
  - ALeRCE
  - web search
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: '2MASS J09112980-3159182: Listed in VSX as an RS variable from Gaia, without an outburst. No report of the outburst found. SIMBAD could not be queried. 2MASS J17563308-2850089: Known only as a pulsating red giant. No report of the outburst found. The candidate table of the Gaia DR4 paper on symbiotic stars (arXiv 2612.03528) could not be read in full. SIMBAD could not be queried.'
reported_to: not yet
batch_count: 2
---

## Plain-language summary
Two red giants did nothing special for years. Then they brightened within months, and the new light was much bluer than the stars themselves. A red giant cannot do that alone. Each probably has a small, hot companion that collects gas from the giant and flared up. Pairs like this are called symbiotic stars.

## Evidence

### 2MASS J09112980-3159182
The red giant 2MASS J09112980-3159182 stayed constant within about 0.02 mag in Gaia from 2014 to March 2019. It then rose for eight months to twice its brightness in G and 2.5 times in BP in November 2019. SkyMapper shows 4.4 times more light in u at the same time and the old brightness in February 2021. The extra light is much bluer than the giant, which suggests an outburst of a hidden companion that accretes gas from it.

- **Quiet before.** Gaia shows a scatter of only 0.02 mag from 2014 to March 2019.
- **Two telescopes.** SkyMapper recorded the same outburst in November and December 2019. Neighbor stars stayed constant.
- **Blue.** The shorter the wavelength, the larger the outburst: 1.7 times in RP and 4.4 times in u.
- **Not a simple lens.** The color of the extra light changes and the curve is lopsided.

### 2MASS J17563308-2850089
The red giant 2MASS J17563308-2850089 was quiet until early September 2018 and was already rising in early October. By April 2019 it was 37 times brighter in g, 24 times in r and 5.6 times in i in SkyMapper images. In u it was still as bright in July 2020 as in April 2019, and by July 2021 the i band had dropped to 1.6 times the old level. The outburst made the star much bluer. The best explanation is a hot companion that takes gas from the giant, which would make this a new symbiotic star.

- **Two telescopes.** Gaia and SkyMapper see the same outburst independently.
- **Bluer light brightened more.** The factor drops from g over r and i to z, so a hot source was added to an unchanged giant.
- **Long outburst.** It lasted at least from October 2018 into 2021. A dwarf nova or a flare is much shorter.
- **Hydrogen.** Low-resolution Gaia spectra show a plain red giant before and a strong H alpha line afterwards. This comes from a separate analysis and is not part of the script.

![SkyMapper g, r and i, April 2019, same color settings](findings/assets/two-giants-blue-outbursts-hendrik/symbiotic-outburst-a2.webp)

![SkyMapper g, r and i, 2016 to 2018, 72 arcsec wide, north up, east left](findings/assets/two-giants-blue-outbursts-hendrik/symbiotic-outburst-a1.webp)

## Limits

### 2MASS J09112980-3159182
- There is no spectrum, so hot gas lines have not been checked.
- Gaia epochs are weeks apart, and there are few SkyMapper images after 2019.
- An active giant with an unusual flare is less likely, but not excluded.

### 2MASS J17563308-2850089
- There is no proper spectrum. The hot companion has not been seen directly.
- The peak was not necessarily covered, because there are gaps of several months.
- The field is crowded. Faint neighbors add some light to the quiet level in u and v, which is why no factor is given there.
- SkyMapper points before 2018 vary by up to 40 percent because the giant pulsates.

## Confidence

### 2MASS J09112980-3159182
- **The outburst is real:** very high.
- **An accreting companion:** likely.

### 2MASS J17563308-2850089
- **Outburst:** certain.
- **Symbiotic star:** high.
- **Thermonuclear event or burst of accretion:** open.

## What would help

### 2MASS J09112980-3159182
One optical spectrum. Emission lines of hydrogen or helium would confirm a symbiotic star.

### 2MASS J17563308-2850089
A spectrum today, to look for helium and highly ionized lines, and light curves from OGLE, ASAS-SN or ATLAS for 2018 to 2022.

## Reproduce
- `python3 findings/code/two-giants-blue-outbursts-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
