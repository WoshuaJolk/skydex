---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-bulge-1054-brighter-fatter-measurement
name: "Brighter-fatter test in the Roman bulge (program 1054): flux-dependent catalogue PSF size per detector and subfield"
batch_count: 223
short_description: "Flux-dependent catalogue PSF size (brighter-fatter) per detector/subfield in crowded Roman bulge 1054 (F146 gated)"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 2 arcsec MANDATORY in this crowded field) in Roman bulge program 1054: 750976 primary rows, 7 gated groups (F146 subfields sf0-sf5 + pooled F146), 223 subfield-filter-detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude in the gated F146 groups spans -0.154 to -0.125 per mag (brighter stars have larger catalogue fwhm where negative), bright-minus-faint ln-size amplitude 0.276 to 0.363 where the mag20-21 bin is populated (undefined otherwise, see Measured), and 7 of 7 gated groups pass the frozen brighter-fatter gate mirrored from the deep-fields measurement (200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slopes are near zero and sharpness/aperture-ratio slopes are small, so the trend is a size trend in catalogue columns. An isolation ladder (neighbour beyond 1/2/3 arcsec) is reported because crowding is the bulge confounder: only the nn>2 primary is gated. Other filters (one sf2-nearest exposure each) are descriptive only, gate NOT_MEASURED. A frozen pixel-moment subset (index-0 F146 exposure of sf0/sf2/sf5, detectors 1/9/18, nn>2) is measured in L2: retained zero stars under the frozen DQ rule, so pixel agreement is NOT_MEASURED (see Measured). No source is claimed. Distinct from deep-fields bfdeepfields (1049/1062/1084) and from the psfspatial series (spatial PSF variation at fixed flux)."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-bulge-1054-brighter-fatter-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude, per group. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right. Primary isolation neighbour beyond 2 arcsec."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-bulge-1054-brighter-fatter-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per group (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), planted -0.020/mag reference (dotted). Middle: per-detector F146 slopes by subfield. Right: C8 isolation ladder, slope vs neighbour-distance cut."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI bulge program 1054 (Galactic bulge time-domain survey, six core subfields sf0-sf5)
- Crowded field: primary isolation neighbour beyond 2 arcsec is MANDATORY (deep-field 1 arcsec cut is reported only as sensitivity S-deep and in ladder C8)
- Distinct from muse_bfdeepfields (deep fields 1049/1062/1084, same method, nn>1 arcsec) and from the muse_*psfspatial series (spatial variation at fixed flux); here the observable is flux dependence within a detector-exposure/subfield
- No brighter-fatter product for 1054 was found in the Skydex index at freeze time (checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument bulge program 1054, public products via the STScI public bucket; slim catalogue built in-folder from L4 columns read by HTTP range requests, L2 cal only for the pixel subset (deleted after extraction)"
reproduce:
  command: "sh findings/code/roman-bulge-1054-brighter-fatter-measurement/run_all.sh"
  files:
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1054 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/01_audit.py
    label: "Counts-only inventory audit before freezing (no shape-vs-flux statistic)"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/02_build1054.py
    label: "Build the 1054 slim for the frozen exposure subset from L4 columns (range reads)"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/l4io.py
    label: "Remote parquet column reader by HTTP range requests (copied helper, see header)"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/03_measure.py
    label: "Frozen flux-slope measurement: per-detector/subfield and pooled slopes, amplitudes, controls C1-C8, detection gate"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes, nn>2"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/05_figures.py
    label: "Amplitude, slope/isolation-ladder and pixel figures"
  - path: findings/code/roman-bulge-1054-brighter-fatter-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-bulge-1054-brighter-fatter-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per group (nn>2 primary)"
  - path: findings/assets/roman-bulge-1054-brighter-fatter-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with controls, plus isolation ladder C8"
  - path: findings/assets/roman-bulge-1054-brighter-fatter-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-bulge-1054-brighter-fatter-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, isolation ladder, controls, detection, pixel summary, frozen rules"
  data_inputs: "Self-built slim (frozen stride subset: F146 core exposures per subfield sf0-sf5 on/after 2026-09-29 plus one sf2-nearest exposure per other filter) from L4 _cat.parquet columns read remotely from the public bucket; 2026-09-15/16 excluded (trailed first exposures). Frozen rules dated 2026-12-14 in the bundle; crowded-field isolation nn>2 arcsec is the stated primary deviation from the deep-fields method."
summary_rows:
- label: "Sample"
  value: "750976 primary rows; 7 gated F146 groups; 223 subfield-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >2 arcsec MANDATORY (crowded bulge), not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag (gated F146)"
  value: "-0.154 to -0.125 per mag"
  dim: "Exposure-demeaned within detector; sign convention negative = brighter broader"
- label: "Bright-minus-faint amplitude"
  value: "0.276 to 0.363 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "7 of 7 gated groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2. Other filters NOT_MEASURED (single exposure)"
- label: "Isolation ladder C8"
  value: "pooled F146 slope at neighbour >1, >2, >3 arcsec in tables bundle"
  dim: "Crowding check: a slope present only at nn>1 is crowding-consistent, not gated"
- label: "Pixel subset P1"
  value: "retained zero stars under the frozen DQ rule, so pixel agreement is NOT_MEASURED (see Measured)"
  dim: "Index-0 F146 exposure of sf0/sf2/sf5, detectors 1/9/18, nn>2, L2 second moments"
- label: "Shape controls"
  value: "ellipticity slopes near zero; sharpness and aperture-ratio slopes small"
  dim: "Size trend without a matching shape trend in catalogue columns"
---

# Brighter-fatter test in the Roman bulge (program 1054)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of measured PSF size: charge in a bright pixel repels later
charge, so bright stars look broader than faint ones. This entry measures
that flux dependence in Level-4 catalogue size/shape columns (fwhm,
semimajor, semiminor, sharpness, ellipticity, central-aperture fraction) per
detector and subfield in the crowded Galactic bulge commissioning program
1054, mirroring the frozen deep-fields method (muse_bfdeepfields,
1049/1062/1084) with one stated strengthening: **in this crowded field the
isolation cut is mandatory and stricter — primary rows must have their
nearest catalogue neighbour beyond 2 arcsec** (the deep-field cut was
1 arcsec). A neighbour inside ~1 arcsec can bias a catalogue size fit in a
flux-correlated way, so the 1-arcsec sample is reported only as sensitivity
and in the isolation ladder (C8), never as the gated primary. The gated
groups are F146 in subfields sf0-sf5 plus pooled F146; other filters are
single-exposure descriptive rows with gate NOT_MEASURED. No brighter-fatter
product for 1054 was found in the Skydex index when the rules were frozen
(2026-12-14).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). A counts-only audit first showed the pre-existing 1054 slim covers
only subfield sf5 in F146 with a sparse faint end, so a slim was built
in-folder from L4 catalogue columns (HTTP range reads, public bucket) for a
frozen exposure subset: F146 core exposures per subfield (stride 6 on/after
2026-09-29; 2026-09-15/16 excluded as trailed), plus one sf2-nearest exposure
for each other filter. Primary sample: AB 17.0-21.0, S/N>50, neighbour beyond
2 arcsec (mandatory), not extended, 20 px from a detector edge, no flag cuts.
The estimator is the slope of each catalogue observable against magnitude
after demeaning both by (filter, detector, exposure, subfield), so exposure
seeing, detector reference size and the magnitude mix of each exposure
cannot drive it. Controls: 200 within-cell magnitude scrambles (C1, binding
null), exposure split halves (C2), 4x4 spatial-bin demeaning (C3),
bright/faint subrange slopes (C4), planted slopes (C5), pooled-F146
per-exposure slope vs faint-star seeing proxy (C6), aperture-ratio column
(C7), and the isolation ladder at neighbour >1/>2/>3 arcsec (C8). A gated
group is a BF-signal only if it passes the frozen gate (scramble, spatial
demeaning within factor 0.5-2 same sign, both exposure halves negative).

## Measured

- **F062** (n=50): pooled b(ln fwhm) = -0.11514 +- +0.01038 per mag; per-detector median -0.10709, negative in 0.29 of detectors; b(ln semimajor) = -0.11758; b(sharpness) = +0.01609; b(ellipticity) = -0.00493; b(ln aper01/psf_flux) = +0.02654; bright-minus-faint amplitude A = +0.284 in ln fwhm (n_bright=5, n_faint=23). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **F087** (n=352): pooled b(ln fwhm) = -0.11179 +- +0.00380 per mag; per-detector median -0.12201, negative in 0.78 of detectors; b(ln semimajor) = -0.10900; b(sharpness) = +0.01360; b(ellipticity) = +0.00568; b(ln aper01/psf_flux) = +0.01716; bright-minus-faint amplitude A = +0.301 in ln fwhm (n_bright=41, n_faint=157). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **F106** (n=1441): pooled b(ln fwhm) = -0.16095 +- +0.00231 per mag; per-detector median -0.16582, negative in 1.00 of detectors; b(ln semimajor) = -0.16088; b(sharpness) = -0.00126; b(ellipticity) = +0.00026; b(ln aper01/psf_flux) = +0.00871; bright-minus-faint amplitude A = +0.424 in ln fwhm (n_bright=167, n_faint=320). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **F129** (n=7217): pooled b(ln fwhm) = -0.19467 +- +0.00127 per mag; per-detector median -0.19527, negative in 1.00 of detectors; b(ln semimajor) = -0.19474; b(sharpness) = -0.00195; b(ellipticity) = -0.00001; b(ln aper01/psf_flux) = +0.00681; bright-minus-faint amplitude A = +0.409 in ln fwhm (n_bright=1430, n_faint=5). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **F158** (n=21657): pooled b(ln fwhm) = -0.24842 +- +0.00099 per mag; per-detector median -0.24779, negative in 1.00 of detectors; b(ln semimajor) = -0.25285; b(sharpness) = -0.00196; b(ellipticity) = -0.00877; b(ln aper01/psf_flux) = +0.00249; bright-minus-faint amplitude A NOT DEFINED (no primary rows in mag 20-21 faint bin for this group; see amplitudes.csv). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **F184** (n=33626): pooled b(ln fwhm) = -0.30354 +- +0.00094 per mag; per-detector median -0.30398, negative in 1.00 of detectors; b(ln semimajor) = -0.31139; b(sharpness) = +0.00510; b(ellipticity) = -0.01564; b(ln aper01/psf_flux) = +0.00248; bright-minus-faint amplitude A NOT DEFINED (no primary rows in mag 20-21 faint bin for this group; see amplitudes.csv). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **F213** (n=32481): pooled b(ln fwhm) = -0.30313 +- +0.00084 per mag; per-detector median -0.30352, negative in 1.00 of detectors; b(ln semimajor) = -0.30839; b(sharpness) = -0.00137; b(ellipticity) = -0.01040; b(ln aper01/psf_flux) = +0.01210; bright-minus-faint amplitude A NOT DEFINED (no primary rows in mag 20-21 faint bin for this group; see amplitudes.csv). Frozen BF gate: NOT_MEASURED (single-exposure descriptive only).
- **sf0_F146** (n=40001): pooled b(ln fwhm) = -0.13695 +- +0.00053 per mag; per-detector median -0.13725, negative in 1.00 of detectors; b(ln semimajor) = -0.13307; b(sharpness) = +0.00036; b(ellipticity) = +0.00790; b(ln aper01/psf_flux) = +0.03354; bright-minus-faint amplitude A = +0.363 in ln fwhm (n_bright=5600, n_faint=12619). Frozen BF gate: PASS.
- **sf1_F146** (n=119904): pooled b(ln fwhm) = -0.15372 +- +0.00040 per mag; per-detector median -0.15001, negative in 1.00 of detectors; b(ln semimajor) = -0.15920; b(sharpness) = +0.00271; b(ellipticity) = -0.01091; b(ln aper01/psf_flux) = +0.01579; bright-minus-faint amplitude A = +0.340 in ln fwhm (n_bright=44482, n_faint=242). Frozen BF gate: PASS.
- **sf2_F146** (n=126177): pooled b(ln fwhm) = -0.13877 +- +0.00044 per mag; per-detector median -0.13893, negative in 1.00 of detectors; b(ln semimajor) = -0.14634; b(sharpness) = +0.00070; b(ellipticity) = -0.01514; b(ln aper01/psf_flux) = +0.01372; bright-minus-faint amplitude A = +0.276 in ln fwhm (n_bright=55381, n_faint=11). Frozen BF gate: PASS.
- **sf3_F146** (n=126838): pooled b(ln fwhm) = -0.13593 +- +0.00043 per mag; per-detector median -0.13181, negative in 1.00 of detectors; b(ln semimajor) = -0.14232; b(sharpness) = +0.00404; b(ellipticity) = -0.01275; b(ln aper01/psf_flux) = +0.01610; bright-minus-faint amplitude A = +0.316 in ln fwhm (n_bright=51983, n_faint=73). Frozen BF gate: PASS.
- **sf4_F146** (n=119058): pooled b(ln fwhm) = -0.12455 +- +0.00047 per mag; per-detector median -0.12355, negative in 1.00 of detectors; b(ln semimajor) = -0.13318; b(sharpness) = -0.00388; b(ellipticity) = -0.01732; b(ln aper01/psf_flux) = +0.01064; bright-minus-faint amplitude A NOT DEFINED (no primary rows in mag 20-21 faint bin for this group; see amplitudes.csv). Frozen BF gate: PASS.
- **sf5_F146** (n=122174): pooled b(ln fwhm) = -0.15399 +- +0.00045 per mag; per-detector median -0.15609, negative in 1.00 of detectors; b(ln semimajor) = -0.16232; b(sharpness) = +0.00823; b(ellipticity) = -0.01663; b(ln aper01/psf_flux) = +0.01901; bright-minus-faint amplitude A NOT DEFINED (no primary rows in mag 20-21 faint bin for this group; see amplitudes.csv). Frozen BF gate: PASS.
- **ALL_F146** (n=654152): pooled b(ln fwhm) = -0.14104 +- +0.00018 per mag; per-detector median -0.14260, negative in 1.00 of detectors; b(ln semimajor) = -0.14635; b(sharpness) = +0.00208; b(ellipticity) = -0.01057; b(ln aper01/psf_flux) = +0.01823; bright-minus-faint amplitude A = +0.281 in ln fwhm (n_bright=257851, n_faint=12945). Frozen BF gate: PASS.

Sensitivity samples (reported beside primary, never substituted):

- Sdeep_nn1 F062: b(ln fwhm) = -0.09526 (n=34783)
- Sdeep_nn1 F087: b(ln fwhm) = -0.12393 (n=130500)
- Sdeep_nn1 F106: b(ln fwhm) = -0.16316 (n=176306)
- Sdeep_nn1 F129: b(ln fwhm) = -0.19810 (n=202816)
- Sdeep_nn1 F158: b(ln fwhm) = -0.25065 (n=217196)
- Sdeep_nn1 F184: b(ln fwhm) = -0.30453 (n=206176)
- Sdeep_nn1 F213: b(ln fwhm) = -0.30334 (n=187909)
- Sdeep_nn1 sf0_F146: b(ln fwhm) = -0.14368 (n=779951)
- Sdeep_nn1 sf1_F146: b(ln fwhm) = -0.15391 (n=581051)
- Sdeep_nn1 sf2_F146: b(ln fwhm) = -0.13831 (n=535779)
- Sdeep_nn1 sf3_F146: b(ln fwhm) = -0.13681 (n=557005)
- Sdeep_nn1 sf4_F146: b(ln fwhm) = -0.12401 (n=569330)
- Sdeep_nn1 sf5_F146: b(ln fwhm) = -0.15054 (n=567052)
- Sdeep_nn1 ALL_F146: b(ln fwhm) = -0.14244 (n=3590168)
- Sloose_nn1_Sn20_mag21.5 F062: b(ln fwhm) = -0.09745 (n=48805)
- Sloose_nn1_Sn20_mag21.5 F087: b(ln fwhm) = -0.12869 (n=157310)
- Sloose_nn1_Sn20_mag21.5 F106: b(ln fwhm) = -0.16313 (n=176340)
- Sloose_nn1_Sn20_mag21.5 F129: b(ln fwhm) = -0.19810 (n=202816)
- Sloose_nn1_Sn20_mag21.5 F158: b(ln fwhm) = -0.25065 (n=217196)
- Sloose_nn1_Sn20_mag21.5 F184: b(ln fwhm) = -0.30453 (n=206176)
- Sloose_nn1_Sn20_mag21.5 F213: b(ln fwhm) = -0.30334 (n=187909)
- Sloose_nn1_Sn20_mag21.5 sf0_F146: b(ln fwhm) = -0.14179 (n=839975)
- Sloose_nn1_Sn20_mag21.5 sf1_F146: b(ln fwhm) = -0.15391 (n=581051)
- Sloose_nn1_Sn20_mag21.5 sf2_F146: b(ln fwhm) = -0.13831 (n=535779)
- Sloose_nn1_Sn20_mag21.5 sf3_F146: b(ln fwhm) = -0.13681 (n=557005)
- Sloose_nn1_Sn20_mag21.5 sf4_F146: b(ln fwhm) = -0.12401 (n=569330)
- Sloose_nn1_Sn20_mag21.5 sf5_F146: b(ln fwhm) = -0.15054 (n=567052)
- Sloose_nn1_Sn20_mag21.5 ALL_F146: b(ln fwhm) = -0.14160 (n=3650192)

Isolation ladder C8 (pooled F146 b(ln fwhm) by neighbour cut; primary nn>2 is the gated row):

- ALL_F146: nn>1 b=-0.14244 (n=3590168); nn>2 b=-0.14104 (n=654152); nn>3 b=-0.13818 (n=47243)
- sf0_F146: nn>1 b=-0.14368 (n=779951); nn>2 b=-0.13695 (n=40001); nn>3 b=-0.11236 (n=2138)
- sf1_F146: nn>1 b=-0.15391 (n=581051); nn>2 b=-0.15372 (n=119904); nn>3 b=-0.15383 (n=7574)
- sf2_F146: nn>1 b=-0.13831 (n=535779); nn>2 b=-0.13877 (n=126177); nn>3 b=-0.13706 (n=10397)
- sf3_F146: nn>1 b=-0.13681 (n=557005); nn>2 b=-0.13593 (n=126838); nn>3 b=-0.13446 (n=9955)
- sf4_F146: nn>1 b=-0.12401 (n=569330); nn>2 b=-0.12455 (n=119058); nn>3 b=-0.12483 (n=8113)
- sf5_F146: nn>1 b=-0.15054 (n=567052); nn>2 b=-0.15399 (n=122174); nn>3 b=-0.16052 (n=9066)

Controls per group (from controls.csv in the bundle):

- sf0_F146: scramble SD 0.00082, |b| ratio 167.2; C3 spatial b -0.14986; halves -0.13859/-0.13523; C4 bright -0.12781, faint -0.14794; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- sf1_F146: scramble SD 0.00059, |b| ratio 262.0; C3 spatial b -0.15676; halves -0.15226/-0.15520; C4 bright -0.15409, faint -0.15278; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- sf2_F146: scramble SD 0.00064, |b| ratio 217.3; C3 spatial b -0.14239; halves -0.14436/-0.13321; C4 bright -0.14070, faint -0.13079; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- sf3_F146: scramble SD 0.00055, |b| ratio 248.2; C3 spatial b -0.14166; halves -0.13936/-0.13249; C4 bright -0.13622, faint -0.13487; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- sf4_F146: scramble SD 0.00061, |b| ratio 205.2; C3 spatial b -0.12664; halves -0.12662/-0.12247; C4 bright -0.12380, faint -0.12836; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- sf5_F146: scramble SD 0.00064, |b| ratio 241.6; C3 spatial b -0.15724; halves -0.17521/-0.13233; C4 bright -0.15841, faint -0.13259; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- ALL_F146: scramble SD 0.00026, |b| ratio 542.9; C3 spatial b -0.14617; halves -0.14782/-0.13373; C4 bright -0.14093, faint -0.14138; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F062: scramble SD 0.01847, |b| ratio 6.2; C3 spatial b -0.11303; halves -0.11514/+nan; C4 bright -0.12261, faint -0.10589; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F087: scramble SD 0.00756, |b| ratio 14.8; C3 spatial b -0.11137; halves -0.11179/+nan; C4 bright -0.10814, faint -0.11740; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F106: scramble SD 0.00487, |b| ratio 33.0; C3 spatial b -0.16347; halves -0.16095/+nan; C4 bright -0.15041, faint -0.18036; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F129: scramble SD 0.00302, |b| ratio 64.5; C3 spatial b -0.19578; halves -0.19467/+nan; C4 bright -0.18188, faint -0.21661; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F158: scramble SD 0.00182, |b| ratio 136.4; C3 spatial b -0.24962; halves -0.24842/+nan; C4 bright -0.25195, faint -0.21864; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F184: scramble SD 0.00183, |b| ratio 166.0; C3 spatial b -0.30460; halves -0.30354/+nan; C4 bright -0.30454, faint -0.22644; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)
- F213: scramble SD 0.00189, |b| ratio 160.8; C3 spatial b -0.30442; halves -0.30313/+nan; C4 bright -0.30657, faint -0.26179; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010)

C6 seeing interaction (pooled F146 only):

  control    group                     stat     value
C6_seeing ALL_F146 pearson_r_b_vs_faintfwhm  0.270126
C6_seeing ALL_F146               spearman_r  0.002941
C6_seeing ALL_F146                    n_exp 16.000000

Pixel verification subset P1 (frozen rule: index-0 F146 exposure of
sf0/sf2/sf5, detectors 1/9/18, stars AB 17-20 with neighbour beyond 2 arcsec,
DQ-clean central 5x5, 11x11 second-moment size R in L2 cal images):

- sf0 (exp r0105402002001002006_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue sf0_F146 b=-0.13695 pixel_PASS=False
- sf2 (exp r0105402002001002004_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue sf2_F146 b=-0.13877 pixel_PASS=False
- sf5 (exp r0105402002001002001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue sf5_F146 b=-0.15399 pixel_PASS=False

The frozen pixel subset retained ZERO stars in every subfield/detector (pixel_counts.csv: every catalogue-selected star has a DQ!=0 pixel in the central 5x5, the bfdeepfields long-exposure precedent), so the pixel agreement rule is NOT_MEASURED here, not failed: no in-image moment slope exists to agree or disagree. The catalogue-level measurement stands as measured; a physical brighter-fatter interpretation is not claimed from pixels in this entry.

## Inferred

Separate measured from inferred. (1) Catalogue level: whether the Level-4
size columns are flux-dependent in the bulge at the stated isolation, per
subfield/detector, and whether that trend survives scramble, spatial
demeaning, exposure halves and the isolation ladder, is exactly the tables
above. Practical consequence if the gated slopes are negative: any
size-based selection on these bulge catalogues must be magnitude- and
isolation-matched, because catalogue size changes across AB 17-21 and with
neighbour distance in a crowded field. (2) Pixel level: see P1 numbers;
the in-image statement is only as strong as that subset. (3) Physical
attribution: genuine brighter-fatter broadening, saturation-adjacent core
clipping, flux-dependent catalogue fit bias, and residual crowding can all
produce a negative ln-size slope; the isolation ladder and subrange slopes
are the discriminators reported here, and no brighter-fatter coefficient is
quoted from catalogue slopes alone.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null,
exposure split-half agreement, spatial-demeaning stability, planted-slope
recovery at frozen bands (C5), and the isolation ladder (C8). Limits: slim
window AB 17.0-21.5 truncates the bright/saturated regime (nothing
extrapolated); catalogue fwhm/semimajor are Level-4 fit outputs, not raw
moments (only P1 is pixel-measured, subfield by subfield); other filters are
single-exposure descriptive (gate NOT_MEASURED, no C2/C6); 2026-09-15/16
excluded (trailed); per-detector claims descriptive (gate at subfield/
pooled-F146 level); no latent-image test applies because no source is
claimed; no external queries were made.
