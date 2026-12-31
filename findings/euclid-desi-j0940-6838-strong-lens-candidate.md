---
id: euclid-desi-j0940-6838-strong-lens-candidate
name: EUCL J094009.25+683858.3
short_description: "Lens candidate: a massive galaxy that may show one far-off galaxy twice, on opposite sides"
claim: "EUCL J094009.25+683858.3 is a strong gravitational lens candidate: a massive galaxy at z = 0.621 (DESI) lies between two compact blue sources 2.4 arcsec apart, and the outer one shows a strong Euclid emission line that puts it at z = 1.443 if it is H-alpha. An isothermal ellipse with an Einstein radius of 1.15 arcsec reproduces both, but no spectrum yet isolates the inner source."
claim_type: new candidate
kind: gravitational-lens
moving: false
uat:
  - Strong gravitational lensing
  - Gravitational lensing
  - Emission line galaxies
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: findings/assets/euclid-desi-j0940-6838-strong-lens-candidate/cutout.webp
  cutout_label: "Euclid DR1: VIS detail, colour from VIS and NISP Y+J+H (N up, E left); Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 6.4
  scale_label: '2.4" between the two blue sources'
  crosshair: false
  figure: findings/assets/euclid-desi-j0940-6838-strong-lens-candidate/lens_model_and_spectrum.webp
  figure_caption: "Left: Euclid visible image with the galaxy subtracted. Right: DESI spectrum of the galaxy at z = 0.621."
coords:
  ra_deg: 145.03852932864166
  dec_deg: 68.64954015862554
  epoch_mjd: null
identifiers:
  - Euclid DR1 1450385293686495402
  - Euclid DR1 1450371702686494918
  - DESI DR1 39633478752406663
summary_rows:
  - label: status
    value: "candidate"
    dim: "inner source has no spectrum of its own"
  - label: lens redshift
    value: "0.6212"
    dim: "DESI DR1, stellar absorption lines"
  - label: source redshift
    value: "1.443"
    dim: "one line in the outer image, read as H-alpha + [N II]"
  - label: image positions
    value: '0.76" and 1.62"'
    dim: "from the galaxy centre, 178 degrees apart"
  - label: Einstein radius
    value: '1.15" +/- 0.01"'
    dim: "isothermal ellipse, axis ratio 0.78; exact fit, not a test"
  - label: line strength
    value: "S/N 16 to 30"
    dim: "outer image; depends on direction and continuum treatment"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Observed wavelength (µm)"
    y_label: "Flux (Euclid catalogue units)"
    highlight_x: [1.590, 1.618]
    highlight_label: "Line at 1.604 µm"
    series:
    - label: "Outer image, Euclid NISP red grism"
      points:
        - [1.25030, 0.0602]
        - [1.25164, 0.0402]
        - [1.25298, 0.0575]
        - [1.25432, 0.0430]
        - [1.25566, 0.0559]
        - [1.25700, 0.0603]
        - [1.25834, 0.0624]
        - [1.25968, 0.0544]
        - [1.26102, 0.0670]
        - [1.26236, 0.0616]
        - [1.26370, 0.0421]
        - [1.26504, 0.0560]
        - [1.26638, 0.0671]
        - [1.26772, 0.0653]
        - [1.26906, 0.0676]
        - [1.27040, 0.0548]
        - [1.27174, 0.0588]
        - [1.27308, 0.0556]
        - [1.27442, 0.0701]
        - [1.27576, 0.0507]
        - [1.27710, 0.0411]
        - [1.27978, 0.0441]
        - [1.28112, 0.0512]
        - [1.28246, 0.0651]
        - [1.28380, 0.0621]
        - [1.28514, 0.0569]
        - [1.28648, 0.0474]
        - [1.28782, 0.0635]
        - [1.28916, 0.0600]
        - [1.29050, 0.0710]
        - [1.29184, 0.0678]
        - [1.29318, 0.0594]
        - [1.29452, 0.0671]
        - [1.29586, 0.0524]
        - [1.29720, 0.0485]
        - [1.29854, 0.0570]
        - [1.29988, 0.0413]
        - [1.30122, 0.0474]
        - [1.30256, 0.0537]
        - [1.30390, 0.0445]
        - [1.30524, 0.0569]
        - [1.30658, 0.0453]
        - [1.30792, 0.0564]
        - [1.30926, 0.0570]
        - [1.31060, 0.0454]
        - [1.31194, 0.0386]
        - [1.31328, 0.0344]
        - [1.31462, 0.0434]
        - [1.31596, 0.0582]
        - [1.31730, 0.0715]
        - [1.31864, 0.0588]
        - [1.31998, 0.0682]
        - [1.32132, 0.0602]
        - [1.32266, 0.0751]
        - [1.32400, 0.0744]
        - [1.32534, 0.0557]
        - [1.32668, 0.0462]
        - [1.32802, 0.0532]
        - [1.32936, 0.0477]
        - [1.33070, 0.0564]
        - [1.33204, 0.0524]
        - [1.33338, 0.0536]
        - [1.33472, 0.0273]
        - [1.33606, 0.0609]
        - [1.33740, 0.0548]
        - [1.33874, 0.0430]
        - [1.34008, 0.0570]
        - [1.34142, 0.0418]
        - [1.34276, 0.0711]
        - [1.34410, 0.0698]
        - [1.34544, 0.0550]
        - [1.34678, 0.0385]
        - [1.34812, 0.0422]
        - [1.34946, 0.0327]
        - [1.35080, 0.0489]
        - [1.35214, 0.0542]
        - [1.35348, 0.0524]
        - [1.35616, 0.0614]
        - [1.35750, 0.0513]
        - [1.35884, 0.0582]
        - [1.36018, 0.0544]
        - [1.36152, 0.0545]
        - [1.36286, 0.0702]
        - [1.36420, 0.0597]
        - [1.36554, 0.0587]
        - [1.36688, 0.0476]
        - [1.36822, 0.0638]
        - [1.36956, 0.0517]
        - [1.37090, 0.0598]
        - [1.37492, 0.0594]
        - [1.37626, 0.0638]
        - [1.37760, 0.0483]
        - [1.37894, 0.0583]
        - [1.38028, 0.0442]
        - [1.38162, 0.0447]
        - [1.38296, 0.0596]
        - [1.38430, 0.0680]
        - [1.38564, 0.0570]
        - [1.38832, 0.0562]
        - [1.38966, 0.0666]
        - [1.39100, 0.0576]
        - [1.39234, 0.0611]
        - [1.39368, 0.0462]
        - [1.39502, 0.0500]
        - [1.39636, 0.0530]
        - [1.39770, 0.0619]
        - [1.39904, 0.0479]
        - [1.40172, 0.0577]
        - [1.40306, 0.0467]
        - [1.40440, 0.0557]
        - [1.40574, 0.0513]
        - [1.40708, 0.0587]
        - [1.40842, 0.0415]
        - [1.40976, 0.0570]
        - [1.41110, 0.0367]
        - [1.41378, 0.0518]
        - [1.41646, 0.0504]
        - [1.41780, 0.0436]
        - [1.41914, 0.0413]
        - [1.42048, 0.0556]
        - [1.42182, 0.0558]
        - [1.42316, 0.0855]
        - [1.42450, 0.0676]
        - [1.42584, 0.0435]
        - [1.42718, 0.0544]
        - [1.42852, 0.0541]
        - [1.42986, 0.0570]
        - [1.43120, 0.0508]
        - [1.43254, 0.0646]
        - [1.43388, 0.0621]
        - [1.43522, 0.0593]
        - [1.43656, 0.0505]
        - [1.43790, 0.0431]
        - [1.43924, 0.0505]
        - [1.44058, 0.0568]
        - [1.44326, 0.0500]
        - [1.44460, 0.0524]
        - [1.44594, 0.0459]
        - [1.44728, 0.0593]
        - [1.44862, 0.0415]
        - [1.44996, 0.0566]
        - [1.45130, 0.0636]
        - [1.45264, 0.0724]
        - [1.45398, 0.0442]
        - [1.45532, 0.0354]
        - [1.45666, 0.0523]
        - [1.45800, 0.0398]
        - [1.45934, 0.0481]
        - [1.46202, 0.0648]
        - [1.46336, 0.0637]
        - [1.46604, 0.0566]
        - [1.46738, 0.0523]
        - [1.46872, 0.0517]
        - [1.47006, 0.0448]
        - [1.47140, 0.0539]
        - [1.47274, 0.0438]
        - [1.47408, 0.0540]
        - [1.47542, 0.0629]
        - [1.47676, 0.0428]
        - [1.47810, 0.0372]
        - [1.47944, 0.0561]
        - [1.48078, 0.0653]
        - [1.48212, 0.0644]
        - [1.48346, 0.0556]
        - [1.48480, 0.0487]
        - [1.48614, 0.0516]
        - [1.48748, 0.0547]
        - [1.48882, 0.0580]
        - [1.49016, 0.0509]
        - [1.49150, 0.0492]
        - [1.49284, 0.0648]
        - [1.49418, 0.0749]
        - [1.49552, 0.0333]
        - [1.49686, 0.0415]
        - [1.49820, 0.0493]
        - [1.49954, 0.0492]
        - [1.50088, 0.0600]
        - [1.50222, 0.0606]
        - [1.50356, 0.0451]
        - [1.50490, 0.0577]
        - [1.50624, 0.0458]
        - [1.50758, 0.0482]
        - [1.50892, 0.0343]
        - [1.51026, 0.0474]
        - [1.51160, 0.0488]
        - [1.51294, 0.0477]
        - [1.51428, 0.0452]
        - [1.51562, 0.0433]
        - [1.51696, 0.0534]
        - [1.51830, 0.0487]
        - [1.51964, 0.0466]
        - [1.52098, 0.0545]
        - [1.52232, 0.0561]
        - [1.52366, 0.0492]
        - [1.52500, 0.0609]
        - [1.52634, 0.0512]
        - [1.52768, 0.0595]
        - [1.52902, 0.0449]
        - [1.53170, 0.0440]
        - [1.53304, 0.0407]
        - [1.53438, 0.0368]
        - [1.53572, 0.0398]
        - [1.53706, 0.0421]
        - [1.53974, 0.0472]
        - [1.54108, 0.0422]
        - [1.54242, 0.0431]
        - [1.54376, 0.0466]
        - [1.54510, 0.0407]
        - [1.54644, 0.0382]
        - [1.54778, 0.0564]
        - [1.54912, 0.0621]
        - [1.55046, 0.0508]
        - [1.55180, 0.0467]
        - [1.55314, 0.0564]
        - [1.55582, 0.0409]
        - [1.55716, 0.0491]
        - [1.55850, 0.0507]
        - [1.55984, 0.0529]
        - [1.56118, 0.0562]
        - [1.56252, 0.0377]
        - [1.56386, 0.0481]
        - [1.56520, 0.0497]
        - [1.56654, 0.0511]
        - [1.56788, 0.0497]
        - [1.56922, 0.0515]
        - [1.57056, 0.0512]
        - [1.57190, 0.0585]
        - [1.57324, 0.0497]
        - [1.57458, 0.0465]
        - [1.57592, 0.0444]
        - [1.57726, 0.0618]
        - [1.57860, 0.0425]
        - [1.57994, 0.0491]
        - [1.58128, 0.0498]
        - [1.58262, 0.0516]
        - [1.58396, 0.0473]
        - [1.58530, 0.0443]
        - [1.58664, 0.0384]
        - [1.58798, 0.0561]
        - [1.58932, 0.0568]
        - [1.59066, 0.0587]
        - [1.59200, 0.0433]
        - [1.59334, 0.0596]
        - [1.59468, 0.0685]
        - [1.59602, 0.0778]
        - [1.59870, 0.1201]
        - [1.60004, 0.1387]
        - [1.60272, 0.1695]
        - [1.60406, 0.1516]
        - [1.60540, 0.1379]
        - [1.60674, 0.1431]
        - [1.60808, 0.1373]
        - [1.60942, 0.1178]
        - [1.61076, 0.0883]
        - [1.61210, 0.0617]
        - [1.61344, 0.0567]
        - [1.61478, 0.0629]
        - [1.61612, 0.0579]
        - [1.61880, 0.0536]
        - [1.62014, 0.0609]
        - [1.62148, 0.0470]
        - [1.62282, 0.0596]
        - [1.62416, 0.0510]
        - [1.62550, 0.0428]
        - [1.62684, 0.0561]
        - [1.62818, 0.0463]
        - [1.62952, 0.0470]
        - [1.63086, 0.0534]
        - [1.63220, 0.0516]
        - [1.63354, 0.0504]
        - [1.63488, 0.0541]
        - [1.63622, 0.0520]
        - [1.63756, 0.0607]
        - [1.63890, 0.0575]
        - [1.64024, 0.0699]
        - [1.64158, 0.0516]
        - [1.64292, 0.0504]
        - [1.64560, 0.0623]
        - [1.64694, 0.0546]
        - [1.64828, 0.0396]
        - [1.64962, 0.0478]
        - [1.65096, 0.0569]
        - [1.65230, 0.0600]
        - [1.65364, 0.0546]
        - [1.65498, 0.0553]
        - [1.65632, 0.0511]
        - [1.65766, 0.0479]
        - [1.66168, 0.0511]
        - [1.66302, 0.0519]
        - [1.66436, 0.0485]
        - [1.66570, 0.0432]
        - [1.66704, 0.0564]
        - [1.66838, 0.0530]
        - [1.66972, 0.0436]
        - [1.67106, 0.0438]
        - [1.67240, 0.0505]
        - [1.67374, 0.0559]
        - [1.67508, 0.0500]
        - [1.67642, 0.0533]
        - [1.67776, 0.0544]
        - [1.67910, 0.0546]
        - [1.68044, 0.0493]
        - [1.68178, 0.0398]
        - [1.68312, 0.0459]
        - [1.68446, 0.0503]
        - [1.68580, 0.0561]
        - [1.68714, 0.0611]
        - [1.68848, 0.0541]
        - [1.68982, 0.0484]
        - [1.69116, 0.0389]
        - [1.69250, 0.0540]
        - [1.69384, 0.0541]
        - [1.69518, 0.0595]
        - [1.69652, 0.0542]
        - [1.69786, 0.0470]
        - [1.69920, 0.0575]
        - [1.70054, 0.0557]
        - [1.70188, 0.0584]
        - [1.70322, 0.0470]
        - [1.70456, 0.0560]
        - [1.70590, 0.0675]
        - [1.70724, 0.0554]
        - [1.70858, 0.0488]
        - [1.70992, 0.0552]
        - [1.71126, 0.0511]
        - [1.71260, 0.0333]
        - [1.71394, 0.0468]
        - [1.71528, 0.0561]
        - [1.71662, 0.0561]
        - [1.71796, 0.0543]
        - [1.71930, 0.0581]
        - [1.72064, 0.0501]
        - [1.72198, 0.0466]
        - [1.72332, 0.0536]
        - [1.72466, 0.0555]
        - [1.72600, 0.0583]
        - [1.72734, 0.0439]
        - [1.72868, 0.0586]
        - [1.73002, 0.0554]
        - [1.73136, 0.0476]
        - [1.73270, 0.0446]
        - [1.73404, 0.0533]
        - [1.73672, 0.0463]
        - [1.73806, 0.0406]
        - [1.73940, 0.0518]
        - [1.74074, 0.0459]
        - [1.74208, 0.0459]
        - [1.74342, 0.0478]
        - [1.74476, 0.0453]
        - [1.74610, 0.0532]
        - [1.74744, 0.0566]
        - [1.74878, 0.0573]
        - [1.75012, 0.0457]
        - [1.75146, 0.0460]
        - [1.75280, 0.0487]
        - [1.75414, 0.0407]
        - [1.75548, 0.0501]
        - [1.75682, 0.0537]
        - [1.75816, 0.0486]
        - [1.75950, 0.0501]
        - [1.76084, 0.0464]
        - [1.76218, 0.0507]
        - [1.76352, 0.0475]
        - [1.76486, 0.0398]
        - [1.76620, 0.0423]
        - [1.76754, 0.0489]
        - [1.76888, 0.0611]
        - [1.77022, 0.0495]
        - [1.77156, 0.0402]
        - [1.77290, 0.0395]
        - [1.77424, 0.0338]
        - [1.77558, 0.0529]
        - [1.77692, 0.0581]
        - [1.77826, 0.0431]
        - [1.77960, 0.0546]
        - [1.78094, 0.0521]
        - [1.78228, 0.0472]
        - [1.78362, 0.0453]
        - [1.78496, 0.0476]
        - [1.78630, 0.0435]
        - [1.78764, 0.0490]
        - [1.78898, 0.0508]
        - [1.79032, 0.0500]
        - [1.79166, 0.0449]
        - [1.79434, 0.0544]
        - [1.79568, 0.0550]
        - [1.79702, 0.0580]
        - [1.79836, 0.0492]
        - [1.79970, 0.0591]
        - [1.80104, 0.0562]
        - [1.80238, 0.0607]
        - [1.80372, 0.0623]
        - [1.80506, 0.0553]
        - [1.80640, 0.0528]
        - [1.80774, 0.0484]
        - [1.80908, 0.0537]
        - [1.81042, 0.0499]
        - [1.81176, 0.0487]
        - [1.81310, 0.0428]
        - [1.81444, 0.0516]
        - [1.81578, 0.0615]
        - [1.81712, 0.0442]
        - [1.81846, 0.0486]
        - [1.81980, 0.0530]
        - [1.82114, 0.0531]
        - [1.82248, 0.0580]
        - [1.82382, 0.0548]
        - [1.82516, 0.0488]
        - [1.82650, 0.0474]
        - [1.82784, 0.0393]
        - [1.82918, 0.0502]
        - [1.83052, 0.0471]
        - [1.83186, 0.0487]
        - [1.83320, 0.0606]
        - [1.83722, 0.0561]
        - [1.83856, 0.0544]
        - [1.83990, 0.0597]
        - [1.84392, 0.0438]
        - [1.84526, 0.0476]
        - [1.84660, 0.0573]
        - [1.84794, 0.0409]
        - [1.84928, 0.0430]
reproduce:
  command: "python3 findings/code/euclid-desi-j0940-6838-strong-lens-candidate/analyze.py"
  files:
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/analyze.py
      label: Image fit, flux ratios, lens model and line measurements
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/results.json
      label: All measured and modelled values
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/line_position.py
      label: Tests where in the lens-galaxy aperture the line comes from
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/line_position.json
      label: Fit quality for each line position
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/flux_ratio_fits.csv
      label: Flux ratio of the two sources in four bands, three separate fits
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/euclid_spectra.csv
      label: Euclid spectra of the outer image and the lens galaxy
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/euclid_b_by_direction.csv
      label: Outer image, stacked by grism direction
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/euclid_exposures_near_line.csv
      label: Single-exposure spectra near the line
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/desi_spectrum.csv
      label: DESI spectrum of the lens galaxy, binned to 4 Angstrom
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/stamps.csv
      label: Euclid image pixels in VIS, Y, J and H
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/vis_psf.csv
      label: Euclid VIS point-spread function
    - path: findings/code/euclid-desi-j0940-6838-strong-lens-candidate/image_model.csv
      label: Galaxy model and residual pixels
  data_inputs: "Euclid DR1 mosaics and combined red-grism spectra, tile 102160515, at IRSA; DESI DR1 main bright coadd, healpix 7608"
credit:
  observed_by: "Euclid Consortium / ESA (DR1) and DESI Collaboration (DR1)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "Euclid Wide Survey VIS and NISP; DESI bright survey"
  release: "Euclid DR1; DESI DR1 (iron)"
  usage_rules: "Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. DESI DR1 is public."
known_check:
  date: "2026-12-31"
  sources: [ECLIPSE Euclid DR1 lens catalogue (26662 entries including rejects), Euclid Q1 lens lists, DESI strong-lensing VAC, Karp+2026, GLUE, lenscat, Stein+2022, NED, SIMBAD mirror, Skydex]
  result: "No listed lens found; the nearest entry in these lists is 295 arcsec away. NED has photometry only. NOT checked: the 4,432 faint Euclid DR1 candidates of arXiv:2612.10219, whose table needs a login and covers the same fields, and ADS full text. This object could be in that list."
reported_to: "not yet"
---

## Plain-language summary
Two small blue sources sit on opposite sides of a massive galaxy, and the galaxy's gravity can explain them as two images of one galaxy far behind it. The outer source is very likely in the background, but the inner one has no spectrum of its own, so this is a candidate and not a confirmed lens.

## Introduction
A lens with two compact images can be missed by searches that look for arcs and rings. A background emission line in the spectrum of a foreground galaxy is another way to find one.

## Methods
We searched Euclid DR1 near-infrared spectra of about 27,000 massive galaxies with DESI redshifts for emission lines from behind them, and inspected the 30 surviving cases by eye; at least six were not background light. For this galaxy we fitted the Euclid images, solved for an isothermal elliptical lens, and used the single exposures to test where in the aperture the line comes from. The tests on this object were made after it was picked out, and the 30 cases taken together showed no significant lensing signal.

## Results
The sources lie 0.76 and 1.62 arcsec from the galaxy centre, 178 degrees apart. The outer one has a line at 16,037 +/- 2 Angstrom with S/N between 16 and 30, which gives z = 1.443 as H-alpha blended with [N II]. The same line appears in the lens-galaxy spectrum, and light leaking from the outer source fits it much worse than a line at the inner source or the galaxy centre (chi-squared higher by about 100).

The figure shows the two sources with the galaxy subtracted, and the DESI spectrum that gives the galaxy's redshift, smoothed with a 12 Angstrom Gaussian. The dashed curve and the cross come from the lens model, not from the image; dark patches in the middle are imperfect subtraction. The unlabelled bump near 0.911 microns is where [O II] from z = 1.443 would fall, but at about 4 sigma it is only weak support.

| Quantity | Value |
|---|---|
| Einstein radius | 1.15 +/- 0.01 arcsec |
| Mass axis ratio | 0.78 +/- 0.02 (axis within 3 degrees of the galaxy's light) |
| Flux ratio, inner/outer | 1.17 in VIS, 0.9 to 1.0 in H |
| Implied velocity dispersion | 298 km/s (not measured; stellar mass suggests about 300) |

## Discussion
The lens fit has as many free parameters as measurements, so it shows that lensing works, not that it is required. The line in the lens-galaxy spectrum could come from the inner source or from the galaxy centre, many pixels in its core are flagged, and the leak test relies on the dispersion angles in the frame headers. An unrelated blue galaxy beside the lens is not excluded, and the outer line could instead be [O II] at z = 3.30, which would still be behind the lens. A spectrum of the inner source alone would settle it: a line at 1.604 microns confirms the lens, and a redshift of 0.62 rules it out.

## Corrections
- 2026-12-31: added a figure with the galaxy-subtracted image, the lens model and the DESI spectrum, and a note on a weak bump in that spectrum. The claim is unchanged: this is still a candidate.
