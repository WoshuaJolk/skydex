---
id: cosmos-6087-z845-nirspec-rescue
name: "COSMOS-6087"
short_description: "Six-line z = 8.45018 spectroscopic rescue of COSMOS-6087 overturning ungraded automated DJA v4.6 zline = 1.187"
claim: "Ungraded automated-redshift recovery of the z_spec = 8.45018 +/- 0.00011 high-ionization galaxy COSMOS-6087 (RA = 150.525177 deg, Dec = +2.107525 deg) in public JWST NIRSpec GO 1635 G395H/F290LP spectroscopy (DAWN JWST Archive v4.6, 9.3 ks across 8 exposures), overturning a wrong ungraded automated DJA pipeline redshift (zline = 1.18709, grade = NaN, z_best = -1.0; not a published high-confidence literature identification). Six rest-frame optical emission lines ([O III] 5007, [O III] 4959, H-beta, H-gamma, H-delta, and [Ne III] 3869) are recovered with empirical S/N = 26.3, 7.6, 6.1, 5.7, 3.7, and ~4, doublet ratio [O III] 5007/4959 = 3.67 +/- 0.50, symmetric negative 2D nods (-10/+10 rows from trace y = 15) in every line, a multi-line shutter-bleed regression intercept consistent with zero (0.65 sigma), and a 2-sigma doublet lower limit O32 > 21. Archival imaging confirms a complete HST ACS F814W dropout (0.76 sigma) and a 50-sigma JWST NIRCam F444W core whose aperture-corrected total brightness (F444W ~ 25.94 AB, ~0.153 uJy) implies ~46% [O III]+H-beta broadband flux contribution and rest-frame EW_0 ~ 1,000 A (explicitly replacing an uncorrected r = 0.25 arcsec aperture estimate of 26.29 AB / 65% / 2,038 A)."
claim_type: new discovery
status: confirmed
kind: highz-galaxy-spectroscopy
uat:
  - "High-redshift galaxies"
  - "Emission line galaxies"
  - "Spectroscopy"
  - "James Webb Space Telescope"
  - "Reionization"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 10
  survey: legacy
  figure: "findings/assets/cosmos-6087-z845-nirspec-rescue/cosmos_6087_z845_diagnostic.png"
  figure_caption: "Spectroscopic and imaging diagnostics for COSMOS-6087 (JWST GO 1635 G395H/F290LP): (Top) Full 1D spectrum (3.48-4.80 um) with empirical +/-1 sigma error envelope and tied six-line model at z_spec = 8.45018 +/- 0.00011; (Middle) 2D SCI slit cutouts around all six detected lines showing positive emission on the y = 15 trace and symmetric negative nod counterparts at y = 5 and y = 25; (Bottom left) Six-line wavelength residual check ruling out a constant shutter-bleed offset; (Bottom right) HST ACS F814W complete dropout (0.76 sigma), JWST NIRCam F444W counterpart (~25.94 AB aperture-corrected), and verified parameter summary."
coords:
  ra_deg: 150.525177
  dec_deg: 2.107525
identifiers:
  - "COSMOS-6087"
  - "DJA cosmos-lae-martin-v4_g395h-f290lp_1635_6087"
  - "DJA objid 134505"
  - "JWST GO 1635 SRCID 6087"
summary_rows:
  - label: "Spectroscopic redshift"
    value: "z_spec = 8.45018 +/- 0.00011"
    dim: "Rescues ungraded DJA v4.6 automated zline = 1.187 (grade = NaN)"
  - label: "Six emission lines (G395H)"
    value: "S/N = 26.3, 7.6, 6.1, 5.7, 3.7, ~4"
    dim: "[O III] 5007/4959, H-beta, H-gamma, H-delta, [Ne III] 3869 (empirical)"
  - label: "Line ratios & ionization"
    value: "5007/4959 = 3.67 +/- 0.50; O32 > 21"
    dim: "2-sigma [O II] 3727,3729 doublet limit; high-ionization ISM"
  - label: "2D nods & wavelength check"
    value: "Symmetric -10/+10 nods; intercept 0.65 sigma"
    dim: "Positive trace y = 15 with negative nods y = 5, 25 in all 6 lines"
  - label: "Aperture-corrected F444W"
    value: "F444W ~ 25.94 AB (~0.153 uJy total)"
    dim: "~46% [O III]+H-beta line fraction, EW_0 ~ 1,000 A (replaces raw 26.29 AB)"
  - label: "Lyman-break dropout"
    value: "HST ACS F814W = 0.76 sigma"
    dim: "Complete non-detection below redshifted Ly-alpha (1.15 um)"
reproduce:
  command: "python3 findings/code/cosmos-6087-z845-nirspec-rescue/verify.py"
  files:
    - path: "findings/code/cosmos-6087-z845-nirspec-rescue/verify.py"
      label: "Pure-Python verifier for six-line redshift, nods, regression, O32, and aperture-corrected F444W"
    - path: "findings/code/cosmos-6087-z845-nirspec-rescue/spectrum_1d_hb_oiii.csv"
      label: "Real JWST GO 1635 G395H 1D spectral pixels (4.56-4.77 um) covering H-beta and [O III] 4959, 5007"
    - path: "findings/code/cosmos-6087-z845-nirspec-rescue/emission_lines.csv"
      label: "Six detected emission lines plus [O II] upper limit with empirical S/N, centroids, and 2D nod S/N"
    - path: "findings/code/cosmos-6087-z845-nirspec-rescue/photometry_f444w_f814w.csv"
      label: "JWST NIRCam F444W curve of growth, PSF aperture-corrected total, and HST ACS F814W dropout"
  repo: null
  data_inputs: "Public DAWN JWST Archive (DJA) v4.6 NIRSpec extraction cosmos-lae-martin-v4_g395h-f290lp_1635_6087.spec.fits (JWST GO 1635, PI Crystal Linn Martin, G395H/F290LP, observed 2023-05-21, EXPTIME = 9336.9 s, NCOMBINE = 8) and public archival JWST NIRCam F444W and HST ACS F814W imaging."
credit:
  observed_by: "JWST / STScI NIRSpec GO 1635 (PI Crystal Linn Martin, G395H/F290LP); archival JWST NIRCam F444W and HST ACS F814W; DAWN JWST Archive (DJA) v4.6 (msaexp reduction)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRSpec GO 1635 & Archival NIRCam / HST ACS (COSMOS)"
  release: "DAWN JWST Archive (DJA) v4.6 public msaexp reductions"
  usage_rules: "Public JWST/STScI, HST/MAST, and DJA archival data; cite JWST GO 1635 (PI C. L. Martin) and DJA/msaexp."
known_check:
  date: "2026-12-29"
  sources:
    - "TNS 5-arcsec cone search (0 matches)"
    - "Recent AstroNotes and ATels (0 matches)"
    - "NED TAP and SIMBAD cone searches (0 matching spectroscopic identifications)"
    - "Checked VizieR COSMOS catalogs (COSMOS2020 J/ApJS/258/11 and UltraVISTA DR4 II/373; nearest cataloged source > 2 arcsec away)"
    - "arXiv, Zenodo, and live Skydex catalog (3,505 findings and open PRs; 0 matches within 60 arcsec)"
  result: "Zero matching prior reports or spectroscopic redshift identifications across TNS, AstroNotes, ATels, NED, SIMBAD, checked VizieR records, arXiv, Zenodo, and live Skydex findings/PRs. Note that the published COSMOS-3D [O III] emitter catalog ends at RA = 150.441 deg and does not cover this position."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/cosmos-6087-z845-nirspec-rescue/spectrum_1d_hb_oiii.csv", "x": "wave_um", "y": ["flam_1e20"], "line": ["model_flam_1e20"], "err": "err_emp_1e20"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "G395H 1D spectrum (1e-20 erg/s/cm2/um)"
    series:
      - label: "G395H 1D spectrum (1e-20 erg/s/cm2/um)"
        style: points
        points:
          [[4.5603, 14646, 13314], [4.561, -13995, 13049], [4.5616, -3385, 12877], [4.5622, -8194, 13252], [4.5629, 13356, 11989], [4.5635, -7020, 11507], [4.5641, 226, 12515], [4.5648, -9113, 12163],
           [4.5654, -2461, 11857], [4.566, -11993, 12537], [4.5667, 2464, 12089], [4.5673, -23077, 13062], [4.5679, 7049, 12095], [4.5686, -5672, 14668], [4.5692, 15019, 12112], [4.5698, 1117, 14146],
           [4.5705, 14750, 12995], [4.5711, -2412, 13757], [4.5717, -11043, 14345], [4.5724, 1380, 16431], [4.573, -1284, 12499], [4.5736, 11575, 14102], [4.5743, 6736, 14277], [4.5749, 16114, 13113],
           [4.5755, -683, 14972], [4.5762, 2644, 13359], [4.5768, 14402, 12385], [4.5775, 4496, 13261], [4.5781, -13556, 13274], [4.5787, -104, 12347], [4.5794, 2261, 13339], [4.58, -3027, 13798],
           [4.5806, 11187, 13099], [4.5813, 18528, 20592], [4.5819, 14882, 13453], [4.5825, 1494, 12444], [4.5832, 20739, 13775], [4.5838, 14298, 13269], [4.5844, 11712, 13459], [4.5851, 11120, 13824],
           [4.5857, -2307, 14479], [4.5863, 4397, 12381], [4.587, -1330, 15464], [4.5876, -2667, 16298], [4.5882, 30005, 14406], [4.5889, 4256, 13048], [4.5895, 2516, 15434], [4.5901, -2324, 11726],
           [4.5908, -21604, 14565], [4.5914, 13252, 12758], [4.5921, 22317, 12207], [4.5927, 29586, 14120], [4.5933, 34706, 13146], [4.594, 14503, 14063], [4.5946, 33785, 12967], [4.5952, 53957, 13166],
           [4.5959, 72707, 13155], [4.5965, 20885, 14624], [4.5971, 19108, 13384], [4.5977, 3304, 13070], [4.5984, -7543, 12251], [4.599, 6281, 13368], [4.5997, 7429, 13152], [4.6003, 4989, 13232],
           [4.6009, 9719, 14170], [4.6016, 278, 14156], [4.6022, 10239, 13365], [4.6028, -1840, 14801], [4.6035, 10420, 14074], [4.6041, 424, 14284], [4.6047, 7395, 15350], [4.6054, 5177, 14324],
           [4.606, 10680, 15573], [4.6066, 7930, 13858], [4.6073, -5426, 12863], [4.6079, -9695, 15997], [4.6085, 5391, 13132], [4.6092, 14554, 11838], [4.6098, 21940, 13116], [4.6104, 6321, 12506],
           [4.6111, 17887, 13092], [4.6117, -18363, 14222], [4.6123, -14928, 15611], [4.613, -4292, 12790], [4.6136, -4328, 12325], [4.6143, -9330, 14186], [4.6149, -784, 12661], [4.6155, 2585, 16578],
           [4.6162, -23566, 13150], [4.6168, 10350, 13228], [4.6174, 4061, 11994], [4.6181, 13431, 13358], [4.6187, 15937, 13773], [4.6193, -12489, 12110], [4.62, 268, 17010], [4.6206, -8108, 13526],
           [4.6212, 5962, 13399], [4.6219, 20896, 15302], [4.6225, 2521, 15455], [4.6231, 13846, 12840], [4.6238, 5441, 13912], [4.6244, -1307, 11802], [4.625, 16082, 12876], [4.6257, 1202, 14766],
           [4.6263, -3149, 12392], [4.6269, -2287, 11811], [4.6276, 16212, 12310], [4.6282, -10023, 12246], [4.6288, 3451, 12378], [4.6295, 14025, 12000], [4.6301, -12669, 13365], [4.6307, -5805, 11343],
           [4.6314, 4043, 12173], [4.632, 2906, 12263], [4.6326, -9132, 13350], [4.6333, 11654, 12711], [4.6339, 15948, 13860], [4.6345, -21236, 14228], [4.6352, 986, 12014], [4.6358, -25422, 14289],
           [4.6364, 7985, 13889], [4.6371, -204, 13558], [4.6377, -8733, 13294], [4.6383, -12585, 13267], [4.639, -461, 15172], [4.6396, 5626, 12171], [4.6402, -2141, 12858], [4.6409, 3757, 13571],
           [4.6415, 7207, 12217], [4.6421, -1215, 12274], [4.6428, -3406, 12718], [4.6434, -3122, 12419], [4.6441, -5421, 12473], [4.6447, 14879, 12702], [4.6453, -259, 11789], [4.646, 716, 11402],
           [4.6466, -1099, 11266], [4.6472, -9072, 11456], [4.6479, 9025, 11892], [4.6485, -394, 12351], [4.6491, 3691, 13213], [4.6498, -6959, 12786], [4.6504, -18471, 11910], [4.651, 10687, 12797],
           [4.6517, 26563, 14516], [4.6523, -68, 11817], [4.6529, 13012, 12366], [4.6536, 17489, 14288], [4.6542, -1910, 12361], [4.6548, -6575, 14063], [4.6555, 10632, 12435], [4.6561, 24314, 12767],
           [4.6567, 3603, 15279], [4.6574, 5574, 12321], [4.658, 3305, 11708], [4.6586, 7982, 12660], [4.6593, 15654, 12352], [4.6599, -18469, 13711], [4.6605, 2962, 12170], [4.6612, 7561, 11483],
           [4.6618, 8791, 13273], [4.6624, 2860, 12844], [4.6631, -4484, 12239], [4.6637, 5070, 11732], [4.6643, 6125, 12673], [4.665, -5836, 12655], [4.6656, 4045, 13139], [4.6663, 10714, 12878],
           [4.6669, -4890, 12433], [4.6675, -3491, 13201], [4.6682, 190, 12191], [4.6688, 7759, 11611], [4.6694, 28310, 15056], [4.6701, 13750, 12296], [4.6707, -16239, 12454], [4.6713, -10407, 12244],
           [4.672, 16980, 11822], [4.6726, -2658, 13832], [4.6732, 1484, 12435], [4.6739, 390, 12534], [4.6745, 17090, 12431], [4.6751, 11211, 12194], [4.6758, 5241, 11629], [4.6764, 12504, 12838],
           [4.677, 16937, 13605], [4.6777, -6484, 15001], [4.6783, 6955, 11673], [4.6789, 32217, 12979], [4.6796, 13090, 12897], [4.6802, -6691, 12292], [4.6809, -20573, 12802], [4.6815, 20577, 13697],
           [4.6821, 4119, 14062], [4.6828, 7510, 13977], [4.6834, -4967, 12302], [4.684, -12724, 11632], [4.6847, 13606, 11991], [4.6853, 15179, 14593], [4.6859, 28841, 12332], [4.6866, 47408, 13012],
           [4.6872, 75232, 17330], [4.6878, 76410, 14011], [4.6885, 47826, 13407], [4.6891, 23379, 16592], [4.6897, 16350, 12738], [4.6904, 5224, 12020], [4.691, 21599, 13237], [4.6916, 7701, 11928],
           [4.6923, 15104, 12673], [4.6929, 2176, 13974], [4.6935, 4395, 11559], [4.6942, -19138, 12070], [4.6948, -445, 12290], [4.6954, 1552, 12962], [4.6961, -6398, 12959], [4.6967, 10560, 14666],
           [4.6973, 23802, 12260], [4.698, 24465, 12220], [4.6986, 12763, 12837], [4.6992, 25214, 13430], [4.6999, -1147, 11581], [4.7005, 6371, 12610], [4.7011, -4058, 13477], [4.7018, -2406, 12151],
           [4.7024, -3753, 12318], [4.7031, 12716, 13848], [4.7037, -15327, 12050], [4.7043, 16861, 11842], [4.705, -6787, 13468], [4.7056, -1028, 12326], [4.7062, 7022, 13076], [4.7069, 62, 12920],
           [4.7075, 5808, 13533], [4.7081, 5570, 13308], [4.7088, 28920, 13288], [4.7094, 2098, 14960], [4.71, 762, 13618], [4.7107, 7832, 12773], [4.7113, 27403, 13266], [4.7119, 12752, 12388],
           [4.7126, 2062, 13287], [4.7132, 4570, 13556], [4.7138, -13347, 12755], [4.7145, -2253, 14007], [4.7151, 10724, 13958], [4.7157, 14794, 13245], [4.7164, -2457, 12524], [4.717, -1623, 14282],
           [4.7176, 19603, 13953], [4.7183, 15764, 13746], [4.7189, 2963, 15218], [4.7195, 18424, 13817], [4.7202, 10462, 11852], [4.7208, 12383, 12005], [4.7214, 11578, 13707], [4.7221, 9342, 13112],
           [4.7227, 3501, 12360], [4.7233, -1140, 14441], [4.724, 12864, 14893], [4.7246, -5509, 13076], [4.7252, 17642, 15755], [4.7259, 5617, 13875], [4.7265, 3919, 12396], [4.7271, 4367, 13063],
           [4.7278, 41494, 13217], [4.7284, 4953, 14502], [4.729, 23206, 13357], [4.7297, 18565, 12828], [4.7303, 35357, 13487], [4.7309, 86152, 13114], [4.7316, 139469, 14222], [4.7322, 211443, 15832],
           [4.7329, 235057, 15845], [4.7335, 213397, 14953], [4.7341, 141402, 15557], [4.7348, 89152, 12920], [4.7354, 30928, 12806], [4.736, 23183, 17630], [4.7367, 26666, 13203], [4.7373, 5898, 15060],
           [4.7379, 11609, 15319], [4.7386, -2169, 12905], [4.7392, -14660, 14237], [4.7398, 12270, 17035], [4.7405, -190, 13329], [4.7411, 9351, 12840], [4.7417, -11803, 13648], [4.7424, -604, 13226],
           [4.743, 7372, 14265], [4.7436, 11213, 14031], [4.7443, 9247, 14382], [4.7449, -9370, 13919], [4.7455, 7995, 13591], [4.7462, 570, 13053], [4.7468, -2737, 13292], [4.7474, 9071, 13690],
           [4.7481, 7910, 11530], [4.7487, -10222, 13103], [4.7493, -13235, 13650], [4.75, -26784, 13426], [4.7506, 1228, 13847], [4.7512, -9261, 14259], [4.7519, 21313, 15332], [4.7525, 7650, 13920],
           [4.7531, 5598, 13319], [4.7538, 2156, 13632], [4.7544, 18986, 15872], [4.7551, -16883, 12985], [4.7557, -4012, 14847], [4.7563, 10328, 16929], [4.757, 11430, 12869], [4.7576, 4458, 14185],
           [4.7582, -5987, 15301], [4.7589, -2815, 13567], [4.7595, -5902, 12672], [4.7601, -6388, 13337], [4.7608, 13961, 14509], [4.7614, -11518, 16908], [4.762, 13776, 15754], [4.7627, -11394, 15573],
           [4.7633, 14349, 14070], [4.7639, 864, 16850], [4.7646, 14402, 14186], [4.7652, 25409, 13383], [4.7658, 4188, 13177], [4.7665, -16931, 13977], [4.7671, 7973, 13869], [4.7677, -949, 13060],
           [4.7684, -9352, 13764], [4.769, -74, 14856], [4.7697, 22319, 16112]]
      - label: "Tied 6-line model (z = 8.45018)"
        style: line
        points:
          [[4.5603, 0], [4.5895, 1], [4.5908, 78], [4.5914, 423], [4.5921, 1771], [4.5927, 5759], [4.5933, 14542], [4.594, 28517],
           [4.5946, 43422], [4.5952, 51342], [4.5959, 47139], [4.5965, 33608], [4.5971, 18606], [4.5977, 7999], [4.5984, 2670], [4.599, 692],
           [4.5997, 139], [4.6016, 0], [4.6815, 1], [4.6828, 54], [4.6834, 305], [4.684, 1344], [4.6847, 4651], [4.6853, 12617],
           [4.6859, 26843], [4.6866, 44785], [4.6872, 58596], [4.6878, 60122], [4.6885, 48375], [4.6891, 30524], [4.6897, 15104], [4.6904, 5861],
           [4.691, 1784], [4.6916, 426], [4.6923, 80], [4.6935, 1], [4.7265, 1], [4.7278, 105], [4.7284, 632], [4.729, 3001],
           [4.7297, 11223], [4.7303, 33063], [4.7309, 76740], [4.7316, 140330], [4.7322, 202171], [4.7329, 229473], [4.7335, 205204], [4.7341, 144572],
           [4.7348, 80246], [4.7354, 35092], [4.736, 12090], [4.7367, 3282], [4.7373, 702], [4.7379, 118], [4.7386, 16], [4.7697, 0]]
---

## Plain-language summary

In the public DAWN JWST Archive (DJA) v4.6 catalog of JWST NIRSpec spectra, `COSMOS-6087` (`JWST GO 1635`, `G395H/F290LP`) was left ungraded (`grade = NaN`) with a wrong automated pipeline redshift (`zline = 1.187`). Re-examining the 1D and 2D grating spectrum recovers six rest-frame optical emission lines (`[O III] 5007`, `[O III] 4959`, `H-beta`, `H-gamma`, `H-delta`, and `[Ne III] 3869`) at **`z_spec = 8.45018 +/- 0.00011`**, corroborated by an optical HST `F814W` dropout and an aperture-corrected JWST NIRCam `F444W ~ 25.94 AB` counterpart (`~46%` `[O III] + H-beta` flux, `EW_0 ~ 1,000 A`).

## Introduction

This entry reports an **ungraded automated-redshift recovery** of `COSMOS-6087` (`RA = 150.525177 deg`, `Dec = +2.107525 deg`, `DJA objid = 134505`), observed on `2023-05-21` in public `JWST GO 1635` (PI Crystal Linn Martin, `G395H/F290LP`, `9.3 ks` across `8` exposures). In DJA v4.6, the spectrum carries only an ungraded automated `zline = 1.18709` (`grade = NaN`, `z_best = -1.0`) because the pipeline matched `Pa-alpha` (`1.8756 um`) to `H-gamma` (`4.102 um`), leaving the dominant `4.733 um` `[O III] 5007` line unexplained. This strictly rescues an ungraded pipeline row and does not overturn a published high-confidence literature identification.

## Methods

Using the public DJA v4.6 extraction (`cosmos-lae-martin-v4_g395h-f290lp_1635_6087.spec.fits`), we performed velocity-tied multi-line Gaussian fitting with empirical off-line noise calibration, audited 2D trace alignment (`y = 15`) and symmetric `-10/+10` negative nods (`y = 5, 25`), tested for constant shutter-bleed wavelength offsets via six-line centroid regression, and measured archival HST ACS `F814W` and curve-of-growth JWST NIRCam `F444W` photometry. Full line tables and verification scripts are attached in `findings/code/cosmos-6087-z845-nirspec-rescue/`.

## Results

Six emission lines are detected at **`z_spec = 8.45018 +/- 0.00011`** with empirical S/N **`26.3`** (`[O III] 5007`), **`7.6`** (`[O III] 4959`), **`6.1`** (`H-beta`), **`5.7`** (`H-gamma`), **`3.7`** (`H-delta`), and **`~4`** (`[Ne III] 3869`). Every line exhibits symmetric negative nods at `y = 5` and `y = 25` (`-2.3` to `-21.1 sigma` per side). Key physical diagnostics include `[O III] 5007 / 4959 = 3.67 +/- 0.50`, a six-line regression intercept consistent with zero (`0.65 sigma`), and a 2-sigma `[O II] 3727,3729` doublet lower limit of **`O32 > 21`**.

Archival imaging confirms a complete HST ACS `F814W` dropout (`0.76 sigma`) below redshifted `Ly-alpha` (`1.15 um`) and an isolated `50-sigma` JWST NIRCam `F444W` core (offset `0.009"`). Aperture-corrected total photometry yields **`F444W ~ 25.94 AB`** (`~0.153 uJy`), giving **`~46%`** `[O III] + H-beta` broadband line contribution and **`EW_0 ~ 1,000 A`**, explicitly replacing an uncorrected small-aperture (`r = 0.25"`) estimate of `26.29 AB` / `65%` / `2,038 A`.

![Diagnostic spectroscopy and imaging for COSMOS-6087 at z = 8.45018](findings/assets/cosmos-6087-z845-nirspec-rescue/cosmos_6087_z845_diagnostic.png)

## Discussion

Priority checks as of `2026-12-29` returned zero matching prior reports across TNS (`5"` cone), recent AstroNotes, ATels, NED, SIMBAD, checked VizieR records (`J/ApJS/258/11`, `II/373`), arXiv, Zenodo, and live Skydex findings and PRs (the COSMOS-3D `[O III]` catalog terminates at `RA = 150.441 deg` and excludes this field). Multi-band NIRCam imaging and blueward NIRSpec grating spectroscopy would constrain the rest-UV continuum and stellar mass.
