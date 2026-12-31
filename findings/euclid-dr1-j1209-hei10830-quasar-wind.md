---
id: euclid-dr1-j1209-hei10830-quasar-wind
name: "J1209+6924: a quasar's helium wind"
batch_count: null
short_description: "Helium gas racing toward us at about 3,400 km/s takes a deep bite out of a quasar's infrared spectrum"
claim: "Euclid DR1 slitless spectra of the z = 0.472 quasar J1209+6924 show a broad, blueshifted absorption trough 35% deep, with an equivalent width of 32 Å (31–35 Å depending on the continuum). All four exposures show it, in both dispersion directions. It is best explained as He I* 10830 Å absorption in an outflow; that identification is a candidate until a second transition or a higher-resolution spectrum confirms it."
claim_type: new discovery
kind: quasar-absorption-outflow
uat:
- Quasars
- Broad-absorption line quasar
- Near infrared astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutout: findings/assets/euclid-dr1-j1209-hei10830-quasar-wind/cutout.webp
  cutout_label: "Euclid VIS, Y and H color image (N up, E left)"
  fov_arcsec: 26
  scale_label: '5" (~30 kpc at z = 0.472)'
  figure: findings/assets/euclid-dr1-j1209-hei10830-quasar-wind/trough_and_controls.webp
  figure_caption: "Left: the trough in velocity. Right: light missing at the same wavelengths in other objects. Data: Euclid DR1."
coords:
  ra_deg: 182.36468
  dec_deg: 69.40691
  epoch_mjd: null
identifiers:
- "Euclid DR1 object 1823646791694069106"
- "WISEA J120927.51+692424.9"
- "SDSS J120927.53+692424.8"
- "DESI DR1 TARGETID 39633485488456887"
summary_rows:
- label: redshift
  value: "0.472"
  dim: "DESI DR1, broad H alpha"
- label: brightness
  value: "H = 17.3"
  dim: "Euclid, AB"
- label: trough depth
  value: "35%"
  dim: "deepest near −3,400 km/s, average of four exposures"
- label: equivalent width
  value: "32 Å (rest frame)"
  dim: "31.7, 32.9, 29.6 and 38.2 Å in the single exposures"
- label: velocity range
  value: "about −4,200 to −700 km/s"
  dim: "more than 10% deep; the red edge depends on the continuum fit"
- label: search significance
  value: "24σ"
  dim: "strongest confirmed false hit in the null tests: 6.7σ"
viewer_data:
  plot:
    mode: spectrum
    title: "J1209+6924: four Euclid exposures around He I* 10830 Å"
    x_label: "Rest wavelength (Å)"
    y_label: "Flux / continuum"
    y_ref: 1
    highlight_x: 10833.3
    highlight_label: "He I* 10830"
    series:
    - label: 'RGS000, tilt 0°'
      color: '#2563eb'
      style: points
      points: [[10252.6, 1.019], [10261.8, 0.984], [10270.9, 0.960], [10280.0, 0.930], [10289.1, 0.967], [10298.2, 0.962], [10307.3, 0.963], [10316.4, 0.985], [10325.5, 0.976], [10334.6, 0.955], [10343.7, 0.981], [10352.8, 0.979], [10361.9, 0.965], [10371.0, 0.957], [10380.1, 1.030], [10389.2, 0.959], [10398.3, 0.919], [10407.4, 0.970], [10416.5, 1.030], [10425.6, 1.031], [10434.8, 1.082], [10443.9, 1.105], [10453.0, 1.150], [10462.1, 0.989], [10471.2, 0.975], [10480.3, 1.099], [10489.4, 1.068], [10498.5, 0.968], [10507.6, 0.971], [10516.7, 1.058], [10525.8, 0.925], [10534.9, 0.956], [10544.0, 1.067], [10553.1, 1.036], [10562.2, 1.026], [10571.3, 1.026], [10580.4, 0.936], [10589.5, 1.037], [10598.6, 1.091], [10607.7, 1.128], [10616.9, 0.940], [10626.0, 0.991], [10635.1, 1.060], [10644.2, 0.926], [10653.3, 0.932], [10662.4, 0.911], [10671.5, 0.964], [10717.0, 0.702], [10726.1, 0.675], [10735.2, 0.730], [10744.3, 0.766], [10753.4, 0.761], [10762.5, 0.810], [10771.6, 0.766], [10780.7, 0.839], [10789.8, 0.784], [10799.0, 0.735], [10808.0, 0.822], [10826.3, 0.974], [10835.4, 0.954], [10844.5, 0.973], [10853.6, 1.013], [10862.7, 1.017], [10871.8, 1.089], [10880.9, 1.021], [10890.0, 1.136], [10899.1, 1.169], [10908.2, 1.178], [10917.3, 1.065], [10926.4, 1.124], [10935.5, 1.082], [10971.9, 0.904], [10981.0, 1.123], [10990.1, 1.101], [10999.3, 1.105], [11008.4, 0.940], [11017.5, 0.993], [11026.6, 0.912], [11035.7, 1.041], [11044.8, 0.977], [11053.9, 1.084], [11063.0, 1.108], [11072.1, 0.992], [11081.2, 0.947], [11090.3, 0.964], [11099.4, 1.046], [11108.5, 0.952], [11117.6, 0.921], [11126.7, 1.043], [11135.8, 1.050], [11144.9, 1.046], [11154.0, 0.974], [11163.1, 0.956], [11172.2, 0.913], [11181.4, 1.008], [11190.5, 1.042], [11199.6, 0.993], [11208.7, 1.093], [11217.8, 1.114], [11226.9, 1.001], [11236.0, 1.111], [11245.1, 1.131], [11254.2, 0.904], [11263.3, 0.940], [11272.4, 0.976], [11281.5, 0.969], [11290.6, 0.955], [11299.7, 0.975], [11308.8, 0.993], [11317.9, 1.006], [11327.0, 1.034], [11336.1, 0.968], [11345.2, 0.901], [11354.4, 0.911], [11363.5, 1.068], [11372.6, 1.075], [11381.7, 0.871], [11390.8, 0.983], [11399.9, 1.086], [11409.0, 1.027], [11418.1, 0.969], [11427.2, 0.921]]
    - label: 'RGS000, tilt −4°'
      color: '#7cb0f5'
      style: points
      points: [[10261.8, 1.041], [10270.9, 1.010], [10280.0, 0.883], [10289.1, 1.029], [10298.2, 0.894], [10307.3, 0.881], [10316.4, 1.065], [10325.5, 0.959], [10334.6, 1.037], [10343.7, 1.120], [10352.8, 0.886], [10361.9, 0.983], [10371.0, 1.138], [10380.1, 1.080], [10389.2, 0.949], [10398.3, 0.922], [10407.4, 0.887], [10416.5, 0.972], [10425.6, 0.989], [10434.8, 0.825], [10443.9, 1.085], [10453.0, 1.068], [10462.1, 0.983], [10471.2, 1.113], [10480.3, 1.241], [10489.4, 1.116], [10498.5, 1.025], [10507.6, 1.074], [10516.7, 1.064], [10525.8, 1.030], [10534.9, 0.943], [10544.0, 0.973], [10553.1, 0.957], [10562.2, 0.917], [10571.3, 0.940], [10580.4, 0.951], [10635.1, 1.141], [10644.2, 0.986], [10653.3, 0.967], [10662.4, 0.999], [10671.5, 0.934], [10689.7, 0.794], [10698.8, 0.680], [10707.9, 0.675], [10717.0, 0.723], [10726.1, 0.742], [10735.2, 0.759], [10744.3, 0.797], [10753.4, 0.834], [10762.5, 0.761], [10771.6, 0.824], [10780.7, 0.797], [10789.8, 0.868], [10799.0, 0.770], [10808.0, 0.878], [10817.2, 0.908], [10826.3, 0.935], [10835.4, 0.869], [10844.5, 1.161], [10853.6, 0.976], [10862.7, 1.033], [10871.8, 1.141], [10880.9, 1.036], [10890.0, 1.174], [10899.1, 1.100], [10908.2, 1.182], [10917.3, 1.157], [10926.4, 1.182], [10935.5, 0.955], [10953.7, 1.181], [10962.8, 0.955], [10971.9, 0.962], [10981.0, 1.031], [10990.1, 1.041], [10999.3, 1.051], [11008.4, 1.064], [11044.8, 1.000], [11053.9, 0.952], [11063.0, 0.969], [11072.1, 1.020], [11081.2, 0.992], [11090.3, 0.972], [11099.4, 1.004], [11108.5, 0.958], [11117.6, 0.995], [11126.7, 0.996], [11135.8, 1.059], [11144.9, 1.001], [11154.0, 0.929], [11163.1, 0.960], [11172.2, 1.095], [11181.4, 1.032], [11190.5, 1.105], [11199.6, 0.954], [11208.7, 0.816], [11217.8, 0.921], [11226.9, 0.984], [11236.0, 0.982], [11245.1, 1.005], [11254.2, 1.002], [11263.3, 0.984], [11272.4, 1.114], [11281.5, 1.097], [11290.6, 1.009], [11299.7, 0.988], [11308.8, 1.016], [11317.9, 1.065], [11327.0, 1.028], [11336.1, 0.967], [11345.2, 0.928], [11354.4, 0.971], [11363.5, 1.031], [11399.9, 0.993], [11409.0, 1.038], [11418.1, 1.002], [11427.2, 0.933]]
    - label: 'RGS180, tilt 0°'
      color: '#c2410c'
      style: points
      points: [[10252.6, 0.937], [10261.8, 0.961], [10270.9, 1.071], [10280.0, 0.935], [10289.1, 0.853], [10298.2, 1.114], [10307.3, 1.058], [10316.4, 0.993], [10325.5, 0.980], [10334.6, 0.914], [10343.7, 0.957], [10352.8, 1.044], [10361.9, 0.912], [10371.0, 0.902], [10380.1, 1.095], [10389.2, 1.006], [10398.3, 0.921], [10407.4, 0.993], [10416.5, 1.069], [10425.6, 1.082], [10443.9, 1.091], [10453.0, 1.060], [10462.1, 0.924], [10471.2, 1.053], [10480.3, 1.033], [10489.4, 1.069], [10498.5, 1.025], [10507.6, 0.929], [10534.9, 1.076], [10544.0, 1.028], [10553.1, 0.943], [10562.2, 1.056], [10571.3, 0.980], [10580.4, 1.035], [10589.5, 1.002], [10598.6, 0.988], [10607.7, 1.049], [10616.9, 0.963], [10626.0, 0.932], [10635.1, 0.993], [10644.2, 1.048], [10653.3, 0.987], [10662.4, 0.857], [10689.7, 0.782], [10698.8, 0.662], [10707.9, 0.610], [10717.0, 0.703], [10726.1, 0.658], [10735.2, 0.663], [10744.3, 0.634], [10753.4, 0.848], [10780.7, 0.672], [10789.8, 0.773], [10799.0, 0.849], [10826.3, 0.903], [10835.4, 0.760], [10844.5, 0.924], [10853.6, 0.965], [10862.7, 1.051], [10871.8, 0.986], [10880.9, 1.004], [10890.0, 0.986], [10899.1, 0.913], [10908.2, 0.995], [10917.3, 1.048], [10926.4, 1.056], [10935.5, 1.026], [10944.6, 0.961], [10953.7, 1.017], [10962.8, 1.182], [10971.9, 1.047], [10981.0, 1.011], [11008.4, 0.973], [11017.5, 1.000], [11026.6, 0.870], [11035.7, 0.948], [11044.8, 0.978], [11053.9, 0.773], [11063.0, 0.924], [11072.1, 0.929], [11081.2, 1.002], [11090.3, 1.028], [11099.4, 1.014], [11108.5, 1.004], [11117.6, 1.032], [11126.7, 0.960], [11135.8, 0.964], [11144.9, 0.938], [11154.0, 0.960], [11163.1, 1.015], [11172.2, 1.055], [11181.4, 1.087], [11190.5, 0.972], [11199.6, 1.028], [11208.7, 1.125], [11217.8, 1.022], [11226.9, 1.008], [11236.0, 1.054], [11245.1, 1.126], [11254.2, 1.073], [11263.3, 0.972], [11272.4, 1.013], [11281.5, 1.036], [11290.6, 1.024], [11299.7, 1.048], [11308.8, 1.022], [11317.9, 0.931], [11327.0, 0.959], [11336.1, 1.087], [11345.2, 1.059], [11354.4, 0.856], [11363.5, 0.984], [11372.6, 0.914], [11381.7, 0.961], [11390.8, 0.930], [11399.9, 0.915], [11409.0, 0.944], [11418.1, 0.969], [11427.2, 0.998]]
    - label: 'RGS180, tilt +4°'
      color: '#f59e5b'
      style: points
      points: [[10252.6, 1.121], [10261.8, 1.108], [10270.9, 1.008], [10280.0, 0.923], [10289.1, 1.033], [10298.2, 0.982], [10307.3, 0.932], [10334.6, 0.965], [10343.7, 0.981], [10352.8, 0.952], [10361.9, 0.975], [10371.0, 1.061], [10380.1, 1.058], [10389.2, 1.132], [10398.3, 0.966], [10407.4, 0.938], [10416.5, 1.077], [10425.6, 1.048], [10434.8, 1.066], [10443.9, 1.008], [10453.0, 0.932], [10462.1, 0.892], [10471.2, 0.961], [10480.3, 0.991], [10489.4, 0.898], [10498.5, 0.927], [10507.6, 0.998], [10516.7, 1.031], [10525.8, 0.945], [10534.9, 1.010], [10544.0, 1.107], [10553.1, 1.012], [10562.2, 1.050], [10571.3, 0.976], [10580.4, 1.009], [10589.5, 0.971], [10598.6, 0.907], [10607.7, 0.905], [10616.9, 0.906], [10626.0, 0.886], [10635.1, 0.895], [10644.2, 0.974], [10653.3, 1.034], [10662.4, 0.939], [10671.5, 0.962], [10680.6, 0.905], [10689.7, 0.803], [10698.8, 0.734], [10707.9, 0.673], [10717.0, 0.548], [10726.1, 0.613], [10735.2, 0.640], [10744.3, 0.682], [10753.4, 0.787], [10762.5, 0.771], [10771.6, 0.799], [10780.7, 0.726], [10789.8, 0.849], [10799.0, 0.907], [10808.0, 0.870], [10817.2, 0.890], [10826.3, 0.926], [10835.4, 0.943], [10844.5, 1.128], [10853.6, 1.149], [10862.7, 1.144], [10871.8, 1.152], [10880.9, 1.096], [10890.0, 1.059], [10899.1, 1.056], [10908.2, 1.079], [10917.3, 1.110], [10926.4, 1.079], [10935.5, 1.073], [10944.6, 1.117], [10953.7, 1.207], [10962.8, 1.154], [10971.9, 1.198], [10981.0, 1.097], [10990.1, 1.113], [10999.3, 1.115], [11008.4, 1.125], [11017.5, 1.099], [11026.6, 1.012], [11035.7, 1.070], [11044.8, 0.949], [11081.2, 1.020], [11090.3, 1.034], [11099.4, 1.126], [11108.5, 1.076], [11117.6, 1.049], [11126.7, 1.004], [11135.8, 1.117], [11144.9, 1.062], [11154.0, 0.924], [11163.1, 1.020], [11172.2, 1.012], [11181.4, 0.900], [11190.5, 0.921], [11199.6, 0.993], [11208.7, 0.992], [11217.8, 1.043], [11226.9, 1.032], [11236.0, 1.078], [11245.1, 1.057], [11254.2, 1.009], [11263.3, 1.059], [11272.4, 0.948], [11281.5, 0.969], [11290.6, 0.990], [11299.7, 0.990], [11308.8, 1.035], [11327.0, 1.024], [11336.1, 0.969], [11345.2, 0.992], [11354.4, 0.968], [11363.5, 0.911], [11372.6, 0.969], [11381.7, 1.000], [11390.8, 0.960], [11399.9, 0.911], [11409.0, 0.935], [11418.1, 0.979], [11427.2, 0.961]]
    - label: 'Average of all four'
      color: '#1f2937'
      style: line
      points: [[10256, 1.024], [10264, 1.032], [10272, 1.007], [10280, 0.923], [10288, 0.973], [10296, 0.989], [10304, 0.971], [10312, 1.025], [10320, 1.031], [10328, 1.003], [10336, 0.981], [10344, 1.014], [10352, 0.972], [10360, 0.966], [10368, 1.005], [10376, 1.051], [10384, 1.052], [10392, 0.997], [10400, 0.942], [10408, 0.956], [10416, 1.038], [10424, 1.043], [10432, 0.999], [10440, 1.031], [10448, 1.062], [10456, 1.014], [10464, 0.966], [10472, 1.034], [10480, 1.089], [10488, 1.042], [10496, 1.001], [10504, 0.996], [10512, 1.033], [10520, 1.020], [10528, 0.969], [10536, 1.008], [10544, 1.050], [10552, 0.999], [10560, 1.010], [10568, 0.996], [10576, 0.986], [10584, 0.995], [10592, 0.993], [10600, 0.987], [10608, 1.008], [10616, 0.938], [10624, 0.928], [10632, 0.956], [10640, 1.002], [10648, 0.988], [10656, 0.971], [10664, 0.952], [10672, 0.932], [10680, 0.884], [10688, 0.800], [10696, 0.726], [10704, 0.672], [10712, 0.653], [10720, 0.665], [10728, 0.676], [10736, 0.698], [10744, 0.718], [10752, 0.796], [10760, 0.785], [10768, 0.792], [10776, 0.792], [10784, 0.782], [10792, 0.824], [10800, 0.819], [10808, 0.861], [10816, 0.895], [10824, 0.922], [10832, 0.904], [10840, 0.972], [10848, 1.047], [10856, 1.043], [10864, 1.074], [10872, 1.097], [10880, 1.051], [10888, 1.079], [10896, 1.069], [10904, 1.085], [10912, 1.105], [10920, 1.103], [10928, 1.098], [10936, 1.047], [10944, 1.042], [10952, 1.102], [10960, 1.111], [10968, 1.085], [10976, 1.052], [10984, 1.088], [10992, 1.091], [11000, 1.093], [11008, 1.057], [11016, 1.034], [11024, 0.965], [11032, 0.988], [11040, 0.995], [11048, 0.968], [11056, 0.945], [11064, 0.995], [11072, 0.981], [11080, 0.982], [11088, 1.001], [11096, 1.034], [11104, 1.028], [11112, 1.004], [11120, 1.004], [11128, 1.009], [11136, 1.052], [11144, 1.018], [11152, 0.961], [11160, 0.975], [11168, 1.007], [11176, 1.012], [11184, 1.000], [11192, 1.002], [11200, 0.992], [11208, 0.997], [11216, 1.017], [11224, 1.013], [11232, 1.035], [11240, 1.064], [11248, 1.051], [11256, 0.998], [11264, 0.995], [11272, 1.009], [11280, 1.014], [11288, 1.001], [11296, 0.998], [11304, 1.008], [11312, 0.998], [11320, 0.993], [11328, 1.010], [11336, 0.995], [11344, 0.974], [11352, 0.941], [11360, 0.967], [11368, 0.979], [11376, 0.970], [11384, 0.952], [11392, 0.958], [11400, 0.968], [11408, 0.980], [11416, 0.980], [11424, 0.962]]
reproduce:
  command: python3 findings/code/euclid-dr1-j1209-hei10830-quasar-wind/verify.py
  files:
  - path: findings/code/euclid-dr1-j1209-hei10830-quasar-wind/verify.py
    label: "Recomputes the equivalent widths, trough depth and control statistics"
  - path: findings/code/euclid-dr1-j1209-hei10830-quasar-wind/spectrum_exposures.csv
    label: "The four Euclid spectra, one row per native pixel"
  - path: findings/code/euclid-dr1-j1209-hei10830-quasar-wind/spectrum_combined.csv
    label: "Rest-frame averages: all exposures, RGS000 and RGS180"
  - path: findings/code/euclid-dr1-j1209-hei10830-quasar-wind/control_window.csv
    label: "Same-wavelength deficits in 2,664 control exposures"
  - path: findings/code/euclid-dr1-j1209-hei10830-quasar-wind/README.md
    label: "Column definitions and selection rules"
  repo: null
  data_inputs: "Euclid DR1 combined and single-exposure red-grism spectra and MER mosaics (tile 102161071) from IRSA; DESI DR1 redshift"
credit:
  observed_by: "ESA Euclid (Euclid Consortium) and the DESI Collaboration"
  measured_by: "Brian Jordan (@bcjordan), with AI assistance"
  found_by: "Brian Jordan (@bcjordan), with AI assistance"
data:
  survey: "Euclid Wide Survey (NISP red grism) and DESI"
  release: "Euclid DR1; DESI DR1"
  usage_rules: "Public archive data; derived spectra and one small image cutout included. Image credit: ESA/Euclid/Euclid Consortium/NASA"
known_check:
  date: '2026-12-31'
  sources:
  - "SIMBAD mirror, 10 arcsec (no entry; 3C 273 control found)"
  - "NED (WISE source only; no redshift or spectrum listed)"
  - "Milliquas v7.2 (71% quasar candidate, estimated z = 0.5) and v8 (not listed); 3C 273 control found in both"
  - "WISE AGN catalog, Assef+2018 (listed)"
  - "SDSS DR16 (photometry only), SDSS DR16Q and the Liu+2015 He I* survey (not listed)"
  - "arXiv and web search by name and topic; Skydex main branch"
  result: "The active galaxy was already a catalogued candidate, and DESI DR1 gives its redshift. No published absorption claim was found. ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary
Quasars, the bright cores around feeding giant black holes, can blow gas out at thousands of kilometers per second. In J1209+6924, whose light left about 5 billion years ago, that gas appears as a deep notch in the infrared spectrum, carved by helium atoms moving toward us.

## Introduction
Metastable helium (He I*) absorbs at 10830 Å and traces quasar outflows in the near infrared, where few quasars have been observed ([Leighly+2011](https://arxiv.org/abs/1012.2052)). Euclid's slitless spectra now cover that line for many quasars at redshifts of about 0.2 to 0.6.

## Methods
I searched 383 DESI quasars for blueshifted troughs, using rules fixed on a separate sample and masking exposures by neighbor position and brightness. Four objects passed, against about two false hits expected, so the count alone proves nothing; this page claims only the strongest. I then measured the same detector wavelengths (15,720–15,910 Å) in 2,664 line-free exposures of 1,008 other objects.

## Results
The trough is 35% deep near −3,400 km/s, with a shallower shelf from about −2,200 to −900 km/s. It appears in every exposure:

| Exposure | Equivalent width (Å) | Light missing, 15,720–15,910 Å |
|---|---|---|
| RGS000, tilt 0° | 31.7 ± 2.5 | 26.6% |
| RGS180, tilt +4° | 32.9 ± 1.9 | 28.6% |
| RGS000, tilt −4° | 29.6 ± 2.1 | 26.1% |
| RGS180, tilt 0° | 38.2 ± 2.4 | 28.9% |

The controls average 0.8%. Three single control exposures reach the quasar's depth, but none is confirmed by a second exposure. Among 804 controls observed at least twice, the weakest exposure never exceeds 9.1%; the quasar's weakest is 26.1%. The figure shows both tests beside the trough. Its gray band is the 1-sigma error of the average, and one control at an unphysical 194% lies off the scale.

## Discussion
- **Identification:** it rests on one transition at low resolution. DESI is too noisy at Mg II to show whether the wind is hidden at visible wavelengths.
- **Classification:** little of the trough lies beyond −3,000 km/s, so the traditional balnicity index is zero. It counts as a broad absorption line only under looser definitions.
- **Neighbor:** a galaxy 5.8″ away has 19% of the quasar's H-band flux. It is unlikely to cause a trough that agrees in opposite dispersion directions, but I have not inspected the raw 2D frames.
- **Search limits:** no known wind quasar had usable data, so recovery was tested only with injected troughs (87% at 50% depth).
- **Next test:** a ground-based spectrum at 1.55–1.61 µm with a resolving power of 2,000 or more, plus a deeper blue spectrum of Mg II near 4,080 Å.

## Corrections
- 2026-12-31: added a figure with the trough in velocity and the control measurements. No measurement or claim changed.
