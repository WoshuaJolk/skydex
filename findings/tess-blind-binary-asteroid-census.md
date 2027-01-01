---
id: "tess-blind-binary-asteroid-census"
name: "(10400) Hakkaisan and (2736) Ops: two binary asteroid candidates in TESS"
batch_count: 2
short_description: "Two small asteroids show paired eclipses that repeat across years in TESS"
claim: "(10400) Hakkaisan and (2736) Ops show two dips per cycle, half a cycle apart, in every usable TESS sector (Hakkaisan 2020, 2022, 2025; Ops 2021, 2023, 2024), as expected for a moon eclipsing and being eclipsed by its asteroid. TESS alone cannot choose between periods about 0.02 h apart. Archival ATLAS/ZTF photometry (2017-2026) firmly prefers 18.785 h for Ops, and modestly prefers 29.654 h for Hakkaisan (about 2.3 sigma over 29.636 h, which TESS slightly favours). The signals pass a two-season rule calibrated on control asteroids and pass sectors held out from the search. They are our two prioritised leads among about 16 unexplained census passes, chosen by judgement; a later fast-spin screen of all passes is descriptive only (written after their spins were known, and it does not cleanly separate known binaries from impostors). Candidates until observed from the ground."
claim_type: "new discovery"
kind: "binary asteroid candidate"
uat: ["Asteroid satellites", "Main belt asteroids", "Eclipses", "Light curves"]
moving: true
discoverer: "Balachandar Ganesh (@0x101), Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/tess-blind-binary-asteroid-census/hakkaisan_1.webp
      label: "Hakkaisan, TESS 2025-09-01 16:46 UTC, star field removed"
      crosshair: { ra_deg: 341.73374, dec_deg: -22.68878 }
    - src: findings/assets/tess-blind-binary-asteroid-census/hakkaisan_2.webp
      label: "Hakkaisan, TESS 2025-09-02 04:56 UTC, star field removed"
      crosshair: { ra_deg: 341.62608, dec_deg: -22.70373 }
    - src: findings/assets/tess-blind-binary-asteroid-census/hakkaisan_3.webp
      label: "Hakkaisan, TESS 2025-09-02 09:30 UTC, star field removed"
      crosshair: { ra_deg: 341.58801, dec_deg: -22.70662 }
    - src: findings/assets/tess-blind-binary-asteroid-census/ops_1.webp
      label: "Ops, TESS 2023-02-25 19:12 UTC, star field removed"
      crosshair: { ra_deg: 157.66805, dec_deg: -3.89997 }
    - src: findings/assets/tess-blind-binary-asteroid-census/ops_2.webp
      label: "Ops, TESS 2023-02-26 07:12 UTC, star field removed"
      crosshair: { ra_deg: 157.54896, dec_deg: -3.84305 }
    - src: findings/assets/tess-blind-binary-asteroid-census/ops_3.webp
      label: "Ops, TESS 2023-02-26 19:12 UTC, star field removed"
      crosshair: { ra_deg: 157.43817, dec_deg: -3.78869 }
  fov_arcsec: 1344
  scale_label: "TESS full-frame images, 21 arcsec pixels; each frame is a 40 min average"
coords:
  ra_deg: 341.64281
  dec_deg: -22.67627
  epoch_mjd: 60920.2178
identifiers: ["10400", "10400 Hakkaisan", "1997 VX", "2736", "2736 Ops", "1979 OC"]
summary_rows:
  - label: "Hakkaisan orbit"
    value: "29.654 h, alias not settled (29.636 and 29.673 h still possible)"
    dim: "dips 0.13-0.18 and 0.09-0.10 mag; seen 2020, 2022, 2025; primary spin 2.767 h; 6.1 km"
  - label: "Ops orbit"
    value: "18.7848 h (ATLAS/ZTF period with TESS epoch; aliases at +/-0.014 h rejected)"
    dim: "dips ~0.11 and ~0.06 mag in TESS 2021, 2023, 2024; ATLAS/ZTF 2017-2026 slightly fainter at predicted phases (about 2.3 sigma, positive every year); 4.0 km"
  - label: "two-season score"
    value: "Hakkaisan 13.4, Ops 10.1 (pass mark 8.0)"
    dim: "pass mark set so that 0 of 304 control season pairs reach it"
  - label: "held-out sectors"
    value: "Ops 10.4 (2021) and 16.6 (2023); Hakkaisan 6.99 (2020)"
    dim: "pre-registered bar was 4; Hakkaisan 6.99 is just under the later v2 candidate floor of 7.0; Ops 2021 is the same season as a search sector"
  - label: "Ops eclipse forecast"
    value: "times for Apr-Jun 2027, about 30 min 1-sigma"
    dim: "red-noise bootstrap of TESS alone gives 27 min, and TESS-only and ATLAS/ZTF-only periods differ by about 45 min by May 2027; watch +/-1.5 h; eclipses may not occur if the geometry has changed"
  - label: "census context"
    value: "1,705 asteroids, 1,459 season pairs; 9 known binaries recovered at their orbits"
    dim: "also 16 passes with no catalogued moon (incl. Moldavia, a prior suspect; several small fast rotators such as Archenhold and Kamo got no follow-up); listed in score_v2.txt"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tess-blind-binary-asteroid-census/tess_folds.csv", "x": "hours", "y": ["hakkaisan_2025", "hakkaisan_2022", "ops_2023"], "err": "err_hakkaisan_2025"}
    mode: "scatter"
    x_label: "Hours from the deeper eclipse"
    y_label: "Brightness change, spin removed (mag)"
    invert_y: true
    series:
      - label: "Hakkaisan, TESS 2025"
        style: points
        points:
          [[-7.29, -0.0247, 0.0158], [-7.04, -0.0059, 0.0121], [-6.79, -0.0259, 0.0144], [-6.53, -0.0235, 0.0102], [-6.28, -0.0092, 0.016], [-6.03, -0.0214, 0.0075], [-5.78, -0.0342, 0.0179], [-5.53, 0.0044, 0.0142],
           [-5.28, -0.0452, 0.009], [-5.03, -0.0121, 0.0114], [-4.77, -0.0046, 0.0146], [-4.52, -0.0149, 0.0075], [-4.27, -0.0193, 0.0098], [-4.02, 0.0018, 0.0114], [-3.77, -0.0064, 0.0122], [-3.52, -0.0119, 0.0133],
           [-3.27, -0.0129, 0.0148], [-3.02, -0.0043, 0.0132], [-2.76, -0.0199, 0.0096], [-2.51, -0.0019, 0.0122], [-2.26, 0.0057, 0.0177], [-2.01, -0.0034, 0.0153], [-1.76, -0.0102, 0.0126], [-1.51, 0.021, 0.0128],
           [-1.26, 0.0048, 0.0141], [-1.01, 0.0573, 0.0165], [-0.75, 0.0985, 0.0227], [-0.5, 0.1374, 0.0181], [-0.25, 0.1385, 0.0207], [0, 0.1648, 0.0121], [0.25, 0.1393, 0.0205], [0.5, 0.1145, 0.0238],
           [0.75, 0.0464, 0.0223], [1.01, 0.0038, 0.0211], [1.26, 0.0081, 0.0179], [1.51, 0.0032, 0.0191], [1.76, 0.0075, 0.0135], [2.01, 0.0193, 0.0146], [2.26, 0.0088, 0.0109], [2.51, -0.0054, 0.0125],
           [2.76, -0.0104, 0.0146], [3.02, 0.0093, 0.0154], [3.27, -0.0125, 0.0167], [3.52, -0.0023, 0.0138], [3.77, -0.0106, 0.0137], [4.02, -0.0136, 0.0106], [4.27, -0.0092, 0.0105], [4.52, -0.0341, 0.0165],
           [4.77, 0, 0.0132], [5.03, -0.0224, 0.0125], [5.28, -0.0228, 0.014], [5.53, -0.0049, 0.0167], [5.78, -0.0316, 0.0154], [6.03, -0.0092, 0.0182], [6.28, -0.0383, 0.0145], [6.53, -0.0272, 0.0204],
           [6.79, -0.0172, 0.0122], [7.04, -0.0158, 0.0172], [7.29, -0.0336, 0.011], [7.54, -0.0302, 0.0199], [7.79, -0.0307, 0.0189], [8.04, -0.0303, 0.0137], [8.29, -0.0395, 0.018], [8.54, -0.0512, 0.0252],
           [8.8, -0.0385, 0.017], [9.05, -0.0159, 0.0162], [9.3, -0.0196, 0.0152], [9.55, -0.033, 0.0189], [9.8, -0.0198, 0.0104], [10.05, -0.0037, 0.0143], [10.3, -0.0056, 0.0178], [10.55, -0.0085, 0.0091],
           [10.81, 0.0016, 0.0119], [11.06, -0.0182, 0.0175], [11.31, -0.0205, 0.0125], [11.56, 0.0025, 0.0117], [11.81, -0.0023, 0.0105], [12.06, -0.0095, 0.0124], [12.31, -0.0157, 0.0122], [12.57, 0.0042, 0.0107],
           [12.82, -0.0015, 0.0162], [13.07, -0.0016, 0.0154], [13.32, -0.0066, 0.0142], [13.57, 0.044, 0.0144], [13.82, 0.0669, 0.0205], [14.07, 0.0808, 0.019], [14.32, 0.0759, 0.0112], [14.58, 0.0845, 0.0111],
           [14.83, 0.0724, 0.0083], [15.08, 0.0838, 0.0137], [15.33, 0.0761, 0.0166], [15.58, 0.0474, 0.0117], [15.83, 0.036, 0.0238], [16.08, 0.0047, 0.0136], [16.33, 0.0118, 0.0162], [16.59, 0.0101, 0.0126],
           [16.84, -0.0083, 0.0197], [17.09, -0.0075, 0.0155], [17.34, 0.0057, 0.013], [17.59, -0.0155, 0.011], [17.84, -0.0166, 0.0172], [18.09, -0.0106, 0.023], [18.34, 0.0256, 0.0145], [18.6, -0.0151, 0.0184],
           [18.85, -0.0211, 0.0214], [19.1, -0.0148, 0.0234], [19.35, 0.0108, 0.0282], [19.6, -0.02, 0.017], [19.85, -0.0289, 0.0182], [20.1, -0.0201, 0.0204], [20.36, -0.0215, 0.0218], [20.61, -0.0428, 0.0166],
           [20.86, -0.0147, 0.0229], [21.11, -0.0213, 0.0104], [21.36, -0.0211, 0.0102], [21.61, -0.0182, 0.0099], [21.86, -0.0393, 0.011], [22.11, -0.0201, 0.0108]]
      - label: "Hakkaisan, TESS 2022"
        style: points
        points:
          [[-7.29, -0.045], [-7.04, -0.0519], [-6.79, -0.0262], [-6.53, -0.0382], [-6.28, -0.0312], [-6.03, -0.0091], [-5.78, -0.0487], [-5.53, -0.0347],
           [-5.28, -0.0287], [-5.03, -0.0486], [-4.77, -0.0069], [-4.52, -0.0058], [-4.27, -0.0129], [-4.02, -0.0368], [-3.77, 0.0041], [-3.52, -0.0229],
           [-3.27, 0.0077], [-3.02, -0.029], [-2.76, -0.0256], [-2.51, -0.0209], [-2.26, -0.0046], [-2.01, -0.0421], [-1.76, 0.0007], [-1.51, -0.0368],
           [-1.26, -0.0025], [-1.01, -0.0037], [-0.75, 0.0339], [-0.5, 0.1438], [-0.25, 0.1456], [0, 0.1688], [0.25, 0.1481], [0.5, 0.1565],
           [0.75, 0.0773], [1.01, 0.0779], [1.26, 0.0763], [1.51, -0.0098], [1.76, 0.0233], [2.01, 0.0099], [2.26, -0.0132], [2.51, -0.0223],
           [2.76, -0.0116], [3.02, -0.0032], [3.27, 0.0063], [3.52, -0.0231], [3.77, -0.0271], [4.02, -0.0325], [4.27, -0.0268], [4.52, -0.0483],
           [4.77, -0.0461], [5.03, -0.058], [5.28, -0.0155], [5.53, 0.0329], [5.78, -0.0188], [6.03, -0.0126], [6.28, 0.0112], [6.53, -0.0274],
           [6.79, -0.0048], [7.04, 0.0041], [7.29, 0.0484], [7.54, -0.0199], [7.79, -0.0093], [8.04, -0.0326], [8.29, -0.0313], [8.54, -0.0311],
           [8.8, -0.0388], [9.05, -0.0227], [9.3, -0.0406], [9.55, -0.0065], [9.8, -0.0529], [10.05, -0.0276], [10.3, -0.0137], [10.55, -0.0706],
           [10.81, -0.0198], [11.06, -0.1013], [11.31, -0.0427], [11.56, -0.0471], [11.81, 0.0039], [12.06, -0.0391], [12.31, -0.0201], [12.57, -0.008],
           [12.82, 0.0301], [13.07, -0.0044], [13.32, -0.0139], [13.57, 0.0025], [13.82, 0.023], [14.07, 0.0408], [14.32, 0.0291], [14.58, 0.0284],
           [14.83, 0.0583], [15.08, 0.0983], [15.33, 0.0636], [15.58, 0.0364], [15.83, 0.0728], [16.08, 0.0398], [16.33, 0.0011], [16.59, -0.0022],
           [16.84, 0.0056], [17.09, -0.015], [17.34, -0.0082], [17.59, -0.0286], [17.84, -0.0183], [18.09, -0.0104], [18.34, -0.0079], [18.6, -0.0437],
           [18.85, -0.0267], [19.1, -0.0204], [19.35, -0.0254], [19.6, -0.0247], [19.85, -0.0137], [20.1, -0.0175], [20.36, -0.0122], [20.61, -0.0137],
           [20.86, -0.0227], [21.11, -0.0028], [21.36, -0.0289], [21.61, -0.0483], [21.86, -0.0169], [22.11, 0.0016]]
      - label: "Ops, TESS 2023"
        style: points
        points:
          [[-4.51, -0.0105], [-4.26, -0.0226], [-4.01, -0.0275], [-3.76, -0.0419], [-3.51, -0.0122], [-3.26, 0.0136], [-3.01, -0.0045], [-2.76, 0.0028],
           [-2.5, -0.0085], [-2.25, 0.0074], [-2, -0.0024], [-1.75, -0.0017], [-1.5, -0.0078], [-1.25, -0.0065], [-1, 0.0111], [-0.75, 0.0356],
           [-0.5, 0.0901], [-0.25, 0.1089], [0, 0.1108], [0.25, 0.0924], [0.5, 0.0777], [0.75, 0.0526], [1, 0.0204], [1.25, -0.0133],
           [1.5, -0.002], [1.75, 0.0057], [2, -0.0009], [2.25, -0.0113], [2.5, -0.0148], [2.76, -0.0125], [3.01, 0.0015], [3.26, -0.0236],
           [3.51, -0.0128], [3.76, -0.0315], [4.01, -0.0388], [4.26, -0.0236], [4.51, -0.0327], [4.76, -0.0263], [5.01, -0.0196], [5.26, -0.0166],
           [5.51, -0.0485], [5.76, -0.0142], [6.01, -0.0288], [6.26, -0.0242], [6.51, -0.0275], [6.76, -0.0246], [7.01, -0.0093], [7.26, -0.0216],
           [7.51, -0.0287], [7.76, -0.0152], [8.01, -0.0301], [8.27, -0.0095], [8.52, 0.0069], [8.77, 0.0558], [9.02, 0.063], [9.27, 0.0387],
           [9.52, 0.0601], [9.77, 0.0664], [10.02, 0.0619], [10.27, 0.008], [10.52, -0.0099], [10.77, 0.0043], [11.02, -0.0043], [11.27, -0.0169],
           [11.52, -0.0239], [11.77, 0.001], [12.02, -0.0261], [12.27, -0.0202], [12.52, -0.0263], [12.77, -0.0183], [13.02, 0.0021], [13.27, -0.0026],
           [13.53, -0.0224], [13.78, -0.0225], [14.03, -0.0649]]
reproduce:
  command: "cd findings/code/tess-blind-binary-asteroid-census && python3 ops_predict.py 30"
  files:
    - path: findings/code/tess-blind-binary-asteroid-census/tess_folds.csv
      label: The numbers in the chart
    - path: findings/code/tess-blind-binary-asteroid-census/make_fold.py
      label: "Builds the chart numbers from the TESS light curves"
    - path: findings/code/tess-blind-binary-asteroid-census/cutout.py
      label: "Builds the TESS pictures (star field removed, North up)"
    - path: findings/code/tess-blind-binary-asteroid-census/RULES.md
      label: "The rule, fixed before scoring, and the shape check added afterwards"
    - path: findings/code/tess-blind-binary-asteroid-census/score_v2.txt
      label: "Every census pass at the corrected code, known binaries and unexplained passes alike"
    - path: findings/code/tess-blind-binary-asteroid-census/calibration_v2.json
      label: "Control, mismatched and known-binary pair counts that set the pass mark"
    - path: findings/code/tess-blind-binary-asteroid-census/heldout_results_v2.json
      label: "Held-out results with the corrected code"
    - path: findings/code/tess-blind-binary-asteroid-census/ops_2027_eclipse_predictions.csv
      label: "Predicted Ops eclipse times, April-June 2027 (UTC, geocentric)"
    - path: findings/code/tess-blind-binary-asteroid-census/followup_rule.md
      label: "Uniform follow-up of all 37 census passes: rules written before each test, and results"
    - path: findings/code/tess-blind-binary-asteroid-census/followup_survey_results.txt
      label: "Survey-photometry test, every census pass"
    - path: findings/code/tess-blind-binary-asteroid-census/followup_spin_results.json
      label: "Fast-spin test, every survey pass, every sector"
    - path: findings/code/tess-blind-binary-asteroid-census/followup_survey_score.py
      label: "Survey-photometry test code"
    - path: findings/code/tess-blind-binary-asteroid-census/width_rule.md
      label: "Dip-length test: rule written first, and its (negative) result"
    - path: findings/code/tess-blind-binary-asteroid-census/width_results.json
      label: "Dip lengths, every census pass, every sector"
    - path: findings/code/tess-blind-binary-asteroid-census/followup_spin.py
      label: "Fast-spin test code"
    - path: findings/code/tess-blind-binary-asteroid-census/ops_predict.py
      label: "Writes the 2027 prediction table from joint_T0.json and Horizons distances (ops2027.csv)"
    - path: findings/code/tess-blind-binary-asteroid-census/hakkaisan_2027_dip_windows.csv
      label: "Hakkaisan dip windows, Jan-Feb 2027, under each of the three surviving periods (planning aid)"
    - path: findings/code/tess-blind-binary-asteroid-census/hak_windows.py
      label: "Writes the Hakkaisan windows, fitting the dip phase separately for each period"
    - path: findings/code/tess-blind-binary-asteroid-census/provenance/git_log.txt
      label: "Commit history with times; full diffs of every rule and result commit in provenance/"
    - path: findings/code/tess-blind-binary-asteroid-census/joint_T0.json
      label: "Ops period and epoch used for the 2027 table"
    - path: findings/code/tess-blind-binary-asteroid-census/ops2027.csv
      label: "Horizons geocentric positions and distances for Ops, 2027"
    - path: findings/code/tess-blind-binary-asteroid-census/prep_obs.py
      label: "Fetches ATLAS/ZTF magnitudes (MPC) and Horizons geometry"
    - path: findings/code/tess-blind-binary-asteroid-census/fold_obs.py
      label: "Removes distance and phase-angle effects and folds the survey photometry"
    - path: findings/code/tess-blind-binary-asteroid-census/alias_ground.py
      label: "Scores the survey photometry at each candidate period (alias choice)"
    - path: findings/code/tess-blind-binary-asteroid-census/ops_ephem.py
      label: "Ops multi-year ephemeris fit"
    - path: findings/code/tess-blind-binary-asteroid-census/joint.py
      label: "Joint multi-year period scan (Hakkaisan aliases do not separate)"
    - path: findings/code/tess-blind-binary-asteroid-census/s3phot.py
      label: "Moving-asteroid photometry read straight from the TESS full-frame cubes on AWS"
    - path: findings/code/tess-blind-binary-asteroid-census/esearch.py
      label: "Cleaning, spin fit, paired-eclipse statistic and jackknife"
    - path: findings/code/tess-blind-binary-asteroid-census/blind.py
      label: "Blind period scan, 6-150 h"
    - path: findings/code/tess-blind-binary-asteroid-census/rep.py
      label: "Two-year replication score"
    - path: findings/code/tess-blind-binary-asteroid-census/shape.py
      label: "Eclipse shape check (flat between the dips)"
    - path: findings/code/tess-blind-binary-asteroid-census/cover_all.py
      label: "Which asteroids TESS saw, from MPC orbits"
    - path: findings/code/tess-blind-binary-asteroid-census/score_census.py
      label: "Scores every asteroid seen in two years"
    - path: findings/code/tess-blind-binary-asteroid-census/heldout_predictions.md
      label: "Held-out predictions, committed before the data were downloaded"
    - path: findings/code/tess-blind-binary-asteroid-census/heldout_results.json
      label: "Held-out results, every sector, pass or fail"
    - path: findings/code/tess-blind-binary-asteroid-census/heldout_score.py
      label: "Scores the held-out sectors with the unchanged census code"
    - path: findings/code/tess-blind-binary-asteroid-census/targeted_false_alarm.json
      label: "False-alarm rate of a targeted search, 300 other asteroids per period"
    - path: findings/code/tess-blind-binary-asteroid-census/psfphot2.py
      label: "Second photometry pipeline, written separately (PSF fit, local star field)"
    - path: findings/code/tess-blind-binary-asteroid-census/analyze.py
      label: "Second period search for the second pipeline"
  repo: null
  data_inputs: "TESS FFI cubes (s3://stpubdata/tess/public/mast), JPL Horizons (as seen from TESS), MPCORB, JPL SBDB, MPC observations (ATLAS, ZTF). The command above runs offline from bundled files; score_v2.py, hak_windows.py and the follow-up scripts need the census light curves, which are rebuilt with s3phot.py; they are not bundled"
credit:
  observed_by: "NASA TESS"
  measured_by: "Balachandar Ganesh and Claude (Anthropic). An outside review by a second AI model re-ran the code and calibration in three rounds; AI review is not counted as independent confirmation. Not yet checked by a professional astronomer"
  found_by: "Balachandar Ganesh and Claude"
data:
  survey: "TESS full-frame images"
  release: "sectors 1-107 (public)"
  usage_rules: "public"
known_check:
  date: "2026-12-31"
  sources: ["Johnston's Archive asteroids with satellites (by hand)", "JPL Small-Body Database satellites and physical parameters", "Skydex (all findings)", "web search incl. Minor Planet Bulletin"]
  result: "For 10400 and 2736: no companion reported in JPL, Skydex, a web search, or either Johnston's Archive list, asteroids with satellites or Other Reports of Companions (both checked by hand, 31 Dec 2026). (2419) Moldavia, which also passes, is NOT new: Warner, Stephens and Coley 2021 (MPB 48, 274) report it as a suspected binary, and it is on Johnston's Other Reports of Companions table. Ops's catalogue spin (10.7 h) is flagged in JPL/LCDB as 'fragmentary, may be completely wrong'; Owings 2018 (MPB 45, 227) could not fit a period. Hakkaisan has no catalogue spin. An ADS full-text search for 'Hakkaisan' (31 Dec 2026) returns only two unrelated papers (the name is also a mountain); a web-search summary that tied a 2.7 h 'binary candidate' note to it is unsupported, though ADS OCR of older Minor Planet Bulletin scans may be incomplete."
reported_to: "not yet"
---

## Plain-language summary
Two small asteroids, Hakkaisan (about 6 km) and Ops (about 4 km), dim twice per lap in a steady beat, the mark of a moon passing in front of and behind its asteroid. NASA's TESS saw the same beat in separate years, and for Ops the dips line up across three years well enough to predict them in 2027.

## Introduction
About one in seven small main-belt asteroids has a moon. TESS watches thousands of asteroids for weeks, which suits a search for mutual eclipses.

## Methods
We built light curves from TESS full-frame cubes for numbered asteroids brighter than V 16.5 seen in two separate years (1,705 asteroids). Each sector was searched for paired dips half a period apart (6-150 h), scored with a leave-one-orbit-out jackknife. A period must recur in a second season. An outside review found that the scorer measured the dip windows half a window early; we fixed it and set the new pass mark from control asteroids only, before rescoring: 0 of 304 control season pairs reach 8.0.

## Results
Nine known binaries pass at their published orbits. About 16 unexplained asteroids also pass; most are large (20-60 km) slow rotators, and our shape check no longer separates them, so the census alone is not a discovery list. Hakkaisan (13.4) and Ops (10.1) stand out on evidence specific to them: dips half a cycle apart and a flat light curve between them in every usable sector, fast primary spins near 2.77 h typical of small binaries, passes in sectors held out from the search (Ops 2021 and 2023, Hakkaisan 2020), and agreement with a separately written photometry method. Archival ATLAS and ZTF survey photometry shows both periods are real and long-lived, though by itself this does not make them moons (see Discussion): its strongest signal is at half of each orbital period (Ops 9.392 h, Hakkaisan 14.827 h), which also favours one of Hakkaisan's TESS aliases: a two-harmonic fit explains 4.1% of the survey scatter at 29.654 h against 1.7% at 29.636 h, a preference that survives resampling by night at only about 2.3 sigma. For Ops it explains 9.7% at 18.785 h against 4.7% and 3.1% at the neighbouring aliases (18.799 and 18.770 h), which TESS alone nearly ties; this preference survives resampling by night (0 of 1,500 draws flip) and dropping any one season. In both, the best second-season period sits within 0.13% of the first. Ops is slightly fainter at the TESS-predicted eclipse phases in every year of survey data, 2017 to 2026, including about four years before TESS saw it (about 2.3 sigma against random phase shifts). The ground signal is broader than the TESS dips, so it does not by itself exclude a slowly rotating elongated or contact-binary body.

## Discussion
Choosing these two over other passes uses their physical profile, which is a judgement, stated as such: a fixed catalogue cut (diameter under 10 km, catalogued spin under 4 h) would not have picked them, since their 2.77 h spins appear only once the dips are masked. To check that judgement we then applied the same two follow-up tests to all 37 census passes, each written down before it was run. Survey photometry repeats at the TESS period for 11 of 16 unexplained passes, all 9 known binaries, and 5 of 12 shape-vet impostors, so it confirms periods but cannot tell a moon from slow rotation. A fast-spin screen (2.0-4.5 h in two sectors, dips masked) was passed by Hakkaisan, Ops and Moldavia among the unexplained passes, 3 of 9 known binaries and 0 of 5 impostors, but it was written after the spins of these two were known, and outside review showed the clean split depends on how half- and double-period answers are handled (handled symmetrically: 7 of 9 known, 3 of 5 impostors). It is descriptive, not evidence. A dip-length test, also written down first, did not help either: every known binary has short dips (under 0.15 of the cycle), but so do 11 of 12 impostors, because the census only keeps signals that already look like short paired dips. On a fine period grid, Hakkaisan's 2.767 h spin is strong in all five sectors and Ops shows a weaker 2.760 h signal in all four. The pass mark limits false passes from noise, not from real recurring signals in the same asteroid, so the census passes are leads, not detections. The calibration also scored a fourth group, asteroids with Gaia wobbles: four pairs pass there, from (5549) Bobstefanik, already published as a TESS binary candidate (Landi 2026, MPB 54, 63), and (5471) Tunguska. Ground photometry would settle both: Ops in April-June 2027 (V 15.9), with predicted eclipse times attached (30 min 1-sigma), and Hakkaisan in January-February 2027 (V 16.8), where the unsettled alias shifts predicted eclipses by up to about 7 h; dip windows under all three periods are attached. (2419) Moldavia also passes but was already a suspected binary (Warner et al. 2021).
