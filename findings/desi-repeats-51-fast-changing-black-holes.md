---
id: desi-repeats-51-fast-changing-black-holes
name: 51 Black Holes That Changed Within 15 Months in DESI DR1
batch_count: 51
short_description: 51 feeding black holes whose glowing gas strongly brightened or faded within 3 to 15 months
claim: 'Comparing DESI DR1 with itself, we list 51 candidate active galaxies (z = 0.038 to 0.849) whose broad H alpha or H beta flux changed by more than a factor of 1.5 (2 sigma lower limit) within 104 to 442 days: 19 strengthened and 32 faded. Two of the 51 were already listed as changing-look between SDSS and DESI; for the other 49 we found no earlier report.'
claim_type: new discovery
kind: quasar
uat:
- Active galactic nuclei
- Supermassive black holes
- Seyfert galaxies
- Time domain astronomy
moving: false
discoverer: Kristof (@Kr1tya3), with Claude (AI)
discovered_date: '2027-01-02'
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/desi-repeats-51-fast-changing-black-holes/all_51_spectra.webp
  figure_caption: 'All 51 galaxies: first spectrum blue, second red, scaled to the same [O III] light.'
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 208.783342
  dec_deg: 52.057823
  epoch_mjd: 59738.16
identifiers:
- DESI J135508.00+520328.2
- DESI J084653.78-064135.4
- DESI J155034.53+002025.9
- DESI J170016.19+135922.6
- DESI J143013.80-001020.5
- DESI J134213.87-025517.1
- DESI J122813.56+614500.7
- DESI J141128.53-021023.3
- DESI J120108.74+511407.4
- DESI J115758.73-002220.9
- DESI J113717.13+552228.4
- DESI J145709.94-021536.3
- DESI J131327.36-031637.8
- DESI J042533.78-044615.8
- DESI J044658.20-013144.4
- DESI J140053.94+034948.8
- DESI J120409.10+004136.5
- DESI J023706.12+011921.9
- DESI J162431.67+151411.2
- DESI J112120.19+500110.1
- DESI J135934.37+365824.8
- DESI J141111.74-015351.8
- DESI J081110.29+173943.8
- DESI J120932.44+005902.8
- DESI J164535.02+343537.9
- DESI J122929.84+621655.6
- DESI J131631.53+072556.2
- DESI J154431.27+325346.2
- DESI J160806.13+332928.2
- DESI J161745.64+060353.4
- DESI J014204.24+305214.5
- DESI J120208.55+335645.8
- DESI J100123.77+133532.4
- DESI J162630.19+312147.4
- DESI J175638.91+320947.5
- DESI J164624.87+055041.2
- DESI J073714.57+310323.0
- DESI J124633.83-015135.8
- DESI J143541.82+353209.3
- DESI J045047.50-001425.4
- DESI J163538.20+104740.2
- DESI J135118.33+460255.2
- DESI J120439.52+652318.5
- DESI J123519.70+613418.7
- DESI J112635.09+550112.5
- DESI J120114.47-010558.8
- DESI J015801.25-035638.8
- DESI J044658.21-021412.2
- DESI J114220.06+523901.5
- DESI J212049.52+084107.2
- DESI J083524.54+330838.7
summary_rows:
- label: Direction
  value: 19 strengthened, 32 faded
  dim: 104 to 442 days between spectra, median 333
- label: Control
  value: 2 of 5,654 passed
  dim: spectra under 30 days apart; the search passed 64 of 8,604
- label: Fresh control
  value: 1 of 2,439 passed
  dim: galaxies never used to set the cuts
- label: Known cases recovered
  value: 38 of 59
  dim: Guo et al. 2025, all in the published direction
- label: Second method
  value: 51 of 51 same direction
  dim: 45 above 3 sigma
- label: Brightness agrees
  value: 24 of 51
  dim: ZTF g or WISE 3.4 µm, same direction at 3 sigma; one galaxy has a conflicting band
- label: Reported before
  value: 2 of 51
  dim: marked in the catalog
viewer_data:
  plot:
    made_from: {"file": "findings/code/desi-repeats-51-fast-changing-black-holes/lead_spectrum.csv", "x": "rest_wavelength_A", "y": ["flux_june_2021", "flux_june_2022"]}
    mode: "scatter"
    x_label: "Rest wavelength (Å)"
    y_label: "Flux, scaled to [O III] (10^-17 erg/s/cm²/Å)"
    series:
      - label: "June 2021"
        style: points
        points:
          [[6420.4, 2.936], [6421.6, 2.543], [6422.9, 2.738], [6424.1, 2.508], [6425.3, 2.43], [6426.6, 2.676], [6427.8, 2.437], [6429, 2.734],
           [6430.2, 2.778], [6431.5, 2.582], [6432.7, 2.462], [6433.9, 2.517], [6435.1, 2.546], [6436.4, 2.583], [6437.6, 2.45], [6438.8, 3.028],
           [6440.1, 2.788], [6441.3, 2.118], [6442.5, 3.11], [6443.7, 2.354], [6445, 2.734], [6446.2, 2.833], [6447.4, 2.537], [6448.6, 3.038],
           [6449.9, 3.024], [6451.1, 2.851], [6452.3, 3.116], [6453.5, 2.605], [6454.8, 2.379], [6456, 2.684], [6457.2, 2.866], [6458.4, 2.445],
           [6459.7, 2.791], [6460.9, 2.783], [6462.1, 2.628], [6463.4, 3.592], [6464.6, 1.479], [6465.8, 2.783], [6467, 2.691], [6468.3, 2.676],
           [6469.5, 2.369], [6470.7, 2.892], [6471.9, 2.746], [6473.2, 2.674], [6474.4, 2.635], [6475.6, 2.566], [6476.9, 2.727], [6478.1, 2.823],
           [6479.3, 2.729], [6480.5, 3.618], [6481.8, 2.349], [6483, 2.6], [6484.2, 2.44], [6485.4, 2.814], [6486.7, 2.689], [6487.9, 2.52],
           [6489.1, 2.98], [6490.3, 3.513], [6491.6, 2.639], [6492.8, 2.773], [6494, 2.929], [6495.2, 2.423], [6496.5, 2.363], [6497.7, 2.541],
           [6498.9, 2.791], [6500.1, 2.878], [6501.4, 2.493], [6502.6, 2.812], [6503.8, 2.542], [6505.1, 2.824], [6506.3, 2.801], [6507.5, 2.869],
           [6508.7, 2.816], [6510, 2.72], [6511.2, 2.668], [6512.4, 2.891], [6513.6, 2.758], [6514.9, 3.076], [6516.1, 3.08], [6517.3, 2.711],
           [6518.6, 2.958], [6519.8, 2.674], [6521, 2.579], [6522.2, 2.932], [6523.5, 2.904], [6524.7, 2.748], [6525.9, 3.011], [6527.1, 3.168],
           [6528.4, 3.076], [6529.6, 2.845], [6530.8, 2.992], [6532.1, 2.728], [6533.3, 2.933], [6534.5, 3.185], [6535.7, 3.015], [6536.9, 3.061],
           [6538.2, 3.265], [6539.4, 3.394], [6540.6, 2.862], [6541.9, 3.516], [6543.1, 3.171], [6544.3, 3.88], [6545.5, 3.625], [6546.8, 4.686],
           [6548, 7.112], [6549.2, 7.705], [6550.4, 7.252], [6551.7, 6.958], [6552.9, 5.828], [6554.1, 4.495], [6555.4, 4.436], [6556.6, 4.093],
           [6557.8, 4.309], [6559, 4.893], [6560.3, 5.574], [6568.8, 6.928], [6570.1, 4.688], [6571.3, 3.875], [6572.5, 4.003], [6573.8, 4.252],
           [6575, 3.867], [6576.2, 4.155], [6577.4, 4.636], [6578.7, 4.557], [6579.9, 5.17], [6581.1, 5.311], [6582.3, 8.108], [6588.5, 8.426],
           [6589.7, 4.495], [6590.9, 3.929], [6592.1, 3.28], [6593.4, 3.478], [6594.6, 3.36], [6595.8, 3.151], [6597.1, 3.234], [6598.3, 3.195],
           [6599.5, 2.905], [6600.7, 3.106], [6602, 3.223], [6603.2, 3.311], [6604.4, 3.069], [6605.6, 3.059], [6606.9, 3.625], [6608.1, 2.907],
           [6609.3, 2.419], [6610.6, 3.301], [6611.8, 2.689], [6613, 3.408], [6614.2, 2.102], [6615.5, 2.479], [6616.7, 2.958], [6617.9, 2.821],
           [6619.1, 2.505], [6620.4, 2.971], [6621.6, 2.524], [6622.8, 2.42], [6624, 3.038], [6625.3, 2.474], [6626.5, 2.952], [6627.7, 2.742],
           [6628.9, 2.835], [6630.2, 2.522], [6631.4, 2.899], [6632.6, 2.412], [6633.9, 1.94], [6635.1, 2.723], [6636.3, 2.788], [6637.5, 2.013],
           [6638.8, 2.566], [6640, 2.515], [6641.2, 3.041], [6642.4, 2.27], [6643.7, 2.729], [6644.9, 2.218], [6646.1, 2.371], [6647.4, 3.153],
           [6648.6, 2.428], [6649.8, 2.49], [6651, 2.724], [6652.2, 2.785], [6653.5, 2.347], [6654.7, 2.985], [6655.9, 3.035], [6657.2, 2.614],
           [6658.4, 2.514], [6659.6, 2.904], [6660.8, 2.914], [6662.1, 2.748], [6663.3, 2.566], [6664.5, 2.658], [6665.8, 2.845], [6667, 2.554],
           [6668.2, 2.427], [6669.4, 2.89], [6670.6, 2.968], [6671.9, 2.754], [6673.1, 2.42], [6674.3, 2.612], [6675.6, 2.768], [6676.8, 2.672],
           [6678, 2.886], [6679.2, 3.179], [6680.5, 2.925], [6681.7, 2.818], [6682.9, 2.521], [6684.1, 2.6], [6685.4, 2.41], [6686.6, 2.639],
           [6687.8, 2.681], [6689.1, 2.648], [6690.3, 2.731], [6691.5, 2.855], [6692.7, 2.523], [6694, 2.785], [6695.2, 2.676], [6696.4, 2.449],
           [6697.6, 2.895], [6698.9, 2.407], [6700.1, 3.077], [6701.3, 2.852], [6702.6, 2.389], [6703.8, 2.829], [6705, 2.696], [6706.2, 2.524],
           [6707.4, 2.677], [6708.7, 2.527], [6709.9, 2.451], [6711.1, 2.875], [6712.4, 2.737], [6713.6, 2.836], [6714.8, 3.553], [6716, 4.663],
           [6717.3, 6.329], [6718.5, 5.84]]
      - label: "June 2022"
        style: points
        points:
          [[6420.4, 3.195], [6421.6, 3.356], [6422.9, 3.566], [6424.1, 2.934], [6425.3, 3.031], [6426.6, 2.45], [6427.8, 2.382], [6429, 3.493],
           [6430.2, 3.287], [6431.5, 3.799], [6432.7, 2.977], [6433.9, 3.691], [6435.1, 3.716], [6436.4, 3.248], [6437.6, 3.271], [6438.8, 3.654],
           [6440.1, 4.292], [6441.3, 2.699], [6442.5, 2.916], [6443.7, 3.068], [6445, 2.69], [6446.2, 2.951], [6447.4, 3.337], [6448.6, 3.614],
           [6449.9, 3.661], [6451.1, 2.813], [6452.3, 3.058], [6453.5, 2.542], [6454.8, 3.61], [6456, 3.662], [6457.2, 3.005], [6458.4, 3.288],
           [6459.7, 2.926], [6460.9, 3.982], [6462.1, 3.2], [6463.4, 3.641], [6464.6, 3.413], [6465.8, 2.714], [6467, 3.205], [6468.3, 3.492],
           [6469.5, 3.179], [6470.7, 3.33], [6471.9, 3.038], [6473.2, 3.429], [6474.4, 3.383], [6475.6, 3.789], [6476.9, 3.61], [6478.1, 3.53],
           [6479.3, 3.68], [6480.5, 3.305], [6481.8, 3.672], [6483, 3.12], [6484.2, 3.633], [6485.4, 3.226], [6486.7, 3.369], [6487.9, 3.548],
           [6489.1, 3.306], [6490.3, 2.712], [6491.6, 3.6], [6492.8, 3.224], [6494, 3.031], [6495.2, 2.976], [6496.5, 2.847], [6497.7, 3.323],
           [6498.9, 2.71], [6500.1, 3.405], [6501.4, 3.761], [6502.6, 3.253], [6503.8, 3.545], [6505.1, 3.69], [6506.3, 3.52], [6507.5, 3.589],
           [6508.7, 3.884], [6510, 3.661], [6511.2, 3.702], [6512.4, 4.127], [6513.6, 4.046], [6514.9, 3.27], [6516.1, 4.029], [6517.3, 3.202],
           [6518.6, 3.624], [6519.8, 3.356], [6521, 2.957], [6522.2, 4.365], [6523.5, 4.383], [6524.7, 4.021], [6525.9, 4.427], [6527.1, 4.037],
           [6528.4, 4.713], [6529.6, 4.276], [6530.8, 4.78], [6532.1, 4.393], [6533.3, 4.028], [6534.5, 4.583], [6535.7, 4.229], [6536.9, 4.926],
           [6538.2, 4.283], [6539.4, 4.873], [6540.6, 4.917], [6541.9, 4.984], [6543.1, 5.273], [6544.3, 5.298], [6545.5, 5.935], [6546.8, 6.889],
           [6548, 9.04], [6549.2, 10.372], [6550.4, 10.181], [6551.7, 10.648], [6552.9, 10.44], [6554.1, 8.653], [6555.4, 8.204], [6556.6, 9.417],
           [6557.8, 9.634], [6559, 10.333], [6560.3, 12.652], [6568.8, 11.662], [6570.1, 8.744], [6571.3, 9.004], [6572.5, 7.891], [6573.8, 8.068],
           [6575, 8.044], [6576.2, 8.589], [6577.4, 8.055], [6578.7, 8.411], [6579.9, 9.192], [6581.1, 9.649], [6582.3, 10.775], [6588.5, 12.615],
           [6589.7, 7.562], [6590.9, 5.627], [6592.1, 6.267], [6593.4, 5.807], [6594.6, 4.488], [6595.8, 4.797], [6597.1, 4.854], [6598.3, 4.483],
           [6599.5, 4.431], [6600.7, 4.927], [6602, 4.182], [6603.2, 4.489], [6604.4, 3.888], [6605.6, 3.662], [6606.9, 4.065], [6608.1, 4.036],
           [6609.3, 3.91], [6610.6, 3.51], [6611.8, 3.42], [6613, 3.272], [6614.2, 3.65], [6615.5, 3.643], [6616.7, 3.63], [6617.9, 3.293],
           [6619.1, 3.92], [6620.4, 3.588], [6621.6, 3.503], [6622.8, 3.916], [6624, 3.516], [6625.3, 2.679], [6626.5, 3.543], [6627.7, 3.448],
           [6628.9, 3.776], [6630.2, 3.892], [6631.4, 3.344], [6632.6, 2.971], [6633.9, 3.398], [6635.1, 3.43], [6636.3, 3.256], [6637.5, 3.489],
           [6638.8, 3.565], [6640, 2.746], [6641.2, 2.92], [6642.4, 4.245], [6643.7, 3.882], [6644.9, 3.636], [6646.1, 2.965], [6647.4, 2.471],
           [6648.6, 3.693], [6649.8, 3.978], [6651, 3.424], [6652.2, 3.813], [6653.5, 3.82], [6654.7, 3.022], [6655.9, 3.906], [6657.2, 4.059],
           [6658.4, 3.231], [6659.6, 3.838], [6660.8, 2.969], [6662.1, 3.118], [6663.3, 3.504], [6664.5, 2.921], [6665.8, 3.351], [6667, 3.573],
           [6668.2, 3.348], [6669.4, 3.449], [6670.6, 2.978], [6671.9, 3.609], [6673.1, 3.635], [6674.3, 3.39], [6675.6, 3.448], [6676.8, 3.308],
           [6678, 2.908], [6679.2, 3.392], [6680.5, 3.514], [6681.7, 4.043], [6682.9, 3.409], [6684.1, 3.559], [6685.4, 3.284], [6686.6, 3.089],
           [6687.8, 3.042], [6689.1, 3.491], [6690.3, 3.386], [6691.5, 3.288], [6692.7, 3.41], [6694, 3.408], [6695.2, 3.045], [6696.4, 3.9],
           [6697.6, 2.896], [6698.9, 3.133], [6700.1, 3.292], [6701.3, 2.771], [6702.6, 3.079], [6703.8, 3.027], [6705, 3.005], [6706.2, 3.339],
           [6707.4, 3.124], [6708.7, 2.745], [6709.9, 2.763], [6711.1, 3.039], [6712.4, 3.305], [6713.6, 2.894], [6714.8, 4.131], [6716, 5.29],
           [6717.3, 6.129], [6718.5, 7.407]]
reproduce:
  command: python3 findings/code/desi-repeats-51-fast-changing-black-holes/verify.py
  files:
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/lead_spectrum.csv
    label: The numbers in the chart
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/catalog.csv
    label: 'All 51 galaxies: line changes, brightness changes, older Sloan spectra, earlier reports'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/doubtful.csv
    label: 13 further galaxies that passed the cuts but looked doubtful by eye, with the reason
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/spectra_h_alpha.csv
    label: Both spectra of every galaxy around H alpha
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/spectra_h_beta.csv
    label: Both spectra of every galaxy around H beta
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/light_curves.csv
    label: ZTF and WISE brightness of every galaxy
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/sample_counts.csv
    label: Galaxies compared and passing, search and two controls
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/bench.py
    label: Known cases through the same cuts
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/free.py
    label: Second method, without line fitting
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/supp.py
    label: Writes the spectra and light-curve tables
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/rules.md
    label: Selection rules, with the two later amendments
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/verify.py
    label: Recomputes the counts quoted here
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/catalog_columns.py
    label: 'Step 1: read the DESI redshift catalogs'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/agn_list.py
    label: 'Step 2: galaxies with a broad line'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/grp.py
    label: 'Step 3: find repeats'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/sel.py
    label: 'Step 4: select search and control samples'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/get.py
    label: 'Step 5: fetch the spectra'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/fcol.py
    label: 'Helper: partial reads of DESI files'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/meas.py
    label: 'Step 6: measure the line changes'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/cand.py
    label: 'Step 7: cuts'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/joint.py
    label: 'Step 8: final ratios'
  - path: findings/code/desi-repeats-51-fast-changing-black-holes/inj.py
    label: Planted-change test
  repo: null
  data_inputs: DESI DR1 tile spectra and catalogs (public AWS bucket desidata); ZTF DR23 and NEOWISE-R light curves (public AWS buckets of IRSA); SDSS DR17 spectra
credit:
  observed_by: DESI Collaboration; ZTF; NEOWISE; SDSS
  measured_by: Kristof, with Claude (AI)
  found_by: Kristof, with Claude (AI)
data:
  survey: DESI; ZTF; NEOWISE; SDSS
  release: DESI DR1; ZTF DR23; NEOWISE-R 2020 to 2023; SDSS DR17
  usage_rules: Public data. DESI DR1 is released under CC BY 4.0.
known_check:
  date: '2027-01-02'
  sources:
  - SIMBAD (3 arcsec, all 51)
  - Guo et al. 2025, all 561 DESI changing-look cases (VizieR J/ApJS/278/28)
  - Flaires infrared flares, Necker et al. 2025 (J/A+A/695/A228)
  - MIRONG infrared flares, Jiang et al. 2021 (J/ApJS/252/32)
  - Five more changing-look lists in VizieR
  - 'Transient Name Server, 5 arcsec, for J135508.00+520328.2 and J084653.78-064135.4 only: no results'
  - 'An et al. 2026, SDSS and DESI differences (10.5281/zenodo.20622969): none of the 51 among its labelled cases'
  - Tables in the text of 14 arXiv papers on changing-look galaxies and infrared flares
  - 'Skydex: sdss5-dr20-84-changing-look-agns and galaxy-center-flare-and-switch-rates tables'
  result: 'Two of the 51 (J135118.33+460255.2 and J154431.27+325346.2) are in Guo et al. 2025 as changed between SDSS and DESI. No earlier report found for the other 49. Not checked: the Transient Name Server for the other 49 galaxies, and the WISE Transients Project archive.'
reported_to: not yet
---

## Plain-language summary

Gas racing around a feeding black hole shines in broad humps of hydrogen light. In these 51 galaxies the hump clearly grew or shrank within 3 to 15 months, far faster than simple theory expects a black hole's supply of gas to change.

## Introduction

Most searches for such "changing-look" galaxies compare two surveys, with years or decades between spectra. DESI observed some galaxies twice within its first data release, so the same instrument can show faster changes.

## Methods

We compared 8,604 active galaxies with DESI spectra at least 90 days apart, scaled each pair to the steady [O III] light, and fitted the change in the broad hydrogen lines. The same cuts passed 64 galaxies in the search, 2 of 5,654 in a control with spectra under 30 days apart, and 1 of 2,439 in a fresh control never used to set the cuts. We left out 13 of the 64 as doubtful by eye.

We drew 80 known cases by lot from Guo et al. (2025). The same code could measure 59 of them and recovered 38, all in the published direction. It also recovered 308 of 500 planted threefold fades and none of 500 unchanged pairs.

## Results

The chart shows the lead, DESI J135508.00+520328.2 (z = 0.304). Two spectra from May and June 2021 show no broad H alpha; one from June 2022 does, and its 3.4 µm light had risen by 0.87 ± 0.06 mag. The tips of the narrow lines are left out of the chart.

| DESI name | z | Days | Change |
| --- | ---: | ---: | --- |
| J135508.00+520328.2 | 0.304 | 382 | broad Hα appeared |
| J084653.78-064135.4 | 0.055 | 310 | Hα ×5.2, infrared still rising in 2023 |
| J113717.13+552228.4 | 0.291 | 331 | Hα ×2.2, back near its 2003 level |

A second method without line fitting gives the same direction for all 51, 45 of them above 3 sigma. Brightness measured separately by ZTF or WISE moved the same way, at 3 sigma, in 24. For J164624.87+055041.2 the two disagree: ZTF faded with the line, WISE brightened.

## Discussion

- **Cause open.** A star torn apart, a hidden supernova or passing dust could imitate a change in feeding.
- **Reported before.** [Guo et al. (2025)](https://arxiv.org/abs/2408.00402) list J135118.33+460255.2 and J154431.27+325346.2 as changed between SDSS and DESI. Our spectra show that both kept fading within DESI.
- **Limits.** The controls suggest about 3 false cases among the 64 that passed. The final ratio cut was added after we had seen a first list, so the selection was not fully blind. The search misses many changes, so 51 is not a rate.
- **Next test.** A new spectrum of each lead would show whether the change lasted. AI did the analysis and writing, and no astronomer has checked it.
