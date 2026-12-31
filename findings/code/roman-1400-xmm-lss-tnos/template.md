---
id: roman-1400-xmm-lss-tnos
name: '{n_new} candidate distant Solar System objects in Roman images of the XMM-LSS field'
batch_count: {n_new}
short_description: '{n_new} candidate distant Solar System objects at {dmin}-{dmax} au in Roman images of December 2026; seven now have DECam orbits'
claim: '{n_new} candidate distant Solar System objects in Roman survey images of the XMM-LSS field from 23-25 December 2026 (program 1400). None matches a known object in the sources we checked, among them the orbits in the public files of the Minor Planet Center of 26 December 2026. Its file of isolated tracklets shows no match since January 2024 either, but almost all of those are too bright to tell; older ones were not tested. Each was followed over {arc0}-{arc1} days, in {three_word} cases in only 3 epochs and otherwise in 4 to 6. Distances from Roman are {dmin}-{dmax} au, mostly 30-50 au, typically known to about {hw} per cent if the motion is that of a bound object; our data give no orbits and no orbit classes. Seven of the 164 have since been given orbits with DECam images, five of them by others. Typical brightness AB {mmed}, the median over up to four filters. In the catalogues of exposures not used for the search, {hn_seen} of the {hn_n} that could be tested were found at least once where predicted{hn_tag}. The {three_word} with only 3 epochs were not, but the images of those exposures show a source of the expected brightness there. Only {rev_new} of the {n_new}, chosen mostly at random, were looked at in the images, by an AI reviewer.'
claim_type: candidate-detection
status: candidate
kind: Solar System moving-object candidate
moving: true
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '{today}'
viewer: data-plot
images:
  figure: findings/assets/roman-1400-xmm-lss-tnos/figure.webp
  figure_caption: 'Top: {ex_id}, a candidate of typical brightness, in three exposures, and its first place at the time of the third (4 arcsec wide, detector orientation). Bottom: places and distances of all candidates'
coords:
  ra_deg: 35.65
  dec_deg: -4.85
  epoch_mjd: 61398.2
identifiers:
- R1400-S001 to R1400-S{n_new} (own labels, see objects.csv)
summary_rows:
- label: Candidates
  value: '{n_new} in {area_s} sq deg (area with 2 or more exposures in at least 3 epochs)'
  dim: '{n_dev} more in the strip where the search was tuned, listed apart'
- label: Known objects
  value: '{k_found} found, a 7th (2025 VG39) probably'
  dim: 'of {k_n} on the images searched whose place is predicted well enough to test; 2025 VG39 is {vg} arcsec off'
- label: False links
  value: '{c_acc} in {c_n} searches of scrambled data'
- label: Planted objects
  value: '{p_ok} per cent accepted at F087 AB 22.5-26.5, {p_faint} per cent at 26.5-27, if covered twice in 4 or more epochs'
  dim: '{pa_ok} and {pa_faint} per cent of all planted; planted in the catalogues, not in the images'
- label: Unused exposures{hn_tag}
  value: '{hs_seen} of {hs_n} found at least once where predicted; brighter than AB 26: {hs_bseen} of {hs_b}'
  dim: 'AB 26 and fainter: {hs_fseen} of {hs_f}; with 3 or 4 epochs: {hw_seen} of {hw_n}; {hf_seen} detections at {hf_n} false places'
- label: Missed objects measured in the images
  value: '{fp} of {fn} tested are there, {fa} absent, {fu} undecided'
  dim: 'includes all {f5} tested objects with 3 or 4 epochs; only {f_can} of the {fn} could have come out absent; test designed after the misses were known; {f_un} missed objects not tested'
- label: Looked at in the images (AI reviewer)
  value: '{rev_real} of the {rule_s} accepted: all judged to be moving'
  dim: '{rev_new} of them among the {n_new}; judged blind among {rev_dec} decoys; a first round was void'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic), on the public source catalogues'
  observed_by: 'Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1400 (High Latitude Wide Area Survey)'
data:
  survey: Roman WFI program 1400, passes 61, 62, 72 (search) and 72, 73 (test)
  release: 'MAST public detector catalogues, pipeline 1.2.0, as of {today}'
known_check:
  date: '{today}'
  sources: {kc_sources}
  result: '{kc_result}'
reproduce:
  command: python3 findings/code/roman-1400-xmm-lss-tnos/verify.py findings/code/roman-1400-xmm-lss-tnos findings/roman-1400-xmm-lss-tnos.md
  files:
  - path: findings/code/roman-1400-xmm-lss-tnos/verify.py
    label: Recompute the numbers on this page from the tables (Python 3, no packages)
  - path: findings/code/roman-1400-xmm-lss-tnos/objects.csv
    label: All objects, with places, motions, distance ranges, magnitudes and tests
  - path: findings/code/roman-1400-xmm-lss-tnos/detections.csv
    label: Every single detection with time, place and brightness
  - path: findings/code/roman-1400-xmm-lss-tnos/forced.csv
    label: Brightness of the missed objects measured in the unused images
  - path: findings/code/roman-1400-xmm-lss-tnos/prereg.md
    label: Plan written before the search, with all later changes
viewer_data:
  # graph drawn from findings/code/roman-1400-xmm-lss-tnos/objects.csv
  plot:
    mode: "scatter"
    x_label: "Distance from Roman (au)"
    y_label: "Median brightness (AB mag)"
    invert_y: true
    series:
    - label: "New candidates"
      color: "#1d4ed8"
      style: "points"
      points: [[16.43, 24.985], [20.5, 26.341], [21.89, 26.3595], [22.92, 26.48], [23.25, 26.3505], [29.16, 26.38], [31.44, 25.506], [31.92, 25.634], [32.91, 26.367], [33.24, 25.6525], [33.24, 26.39], [33.75, 25.665], [34.26, 26.396], [34.6, 26.218], [34.61, 25.4745], [34.78, 24.192], [35.12, 26.243], [35.3, 24.0865], [35.31, 26.4385], [35.85, 26.107], [35.85, 25.982], [36.01, 24.7], [36.2, 25.366], [36.2, 25.746], [36.56, 25.915], [36.76, 24.738], [36.94, 26.466], [36.94, 26.346], [36.94, 26.304], [37.31, 26.2005], [37.32, 25.415], [37.32, 26.435], [37.32, 24.8035], [37.49, 25.721], [37.49, 26.073], [37.5, 25.871], [37.5, 26.219], [37.5, 25.8375], [37.5, 26.1035], [37.5, 25.587], [37.69, 26.598], [37.69, 25.5835], [37.69, 26.324], [37.69, 25.927], [37.69, 26.118], [37.88, 26.211], [37.88, 26.109], [37.88, 26.473], [38.06, 25.605], [38.25, 25.85], [38.25, 24.933], [38.26, 26.121], [38.44, 26.268], [38.64, 26.39], [38.65, 26.445], [38.65, 24.371], [38.65, 25.228], [38.66, 26.4315], [38.66, 26.027], [38.84, 26.3925], [38.96, 26.65], [39.04, 23.9575], [39.04, 26.489], [39.04, 25.812], [39.04, 25.016], [39.04, 25.5605], [39.04, 25.788], [39.43, 25.083], [39.63, 26.332], [39.64, 24.839], [39.82, 25.561], [40.03, 25.9775], [40.03, 26.2985], [40.03, 26.4215], [40.04, 26.47], [40.43, 26.16], [40.44, 25.681], [40.44, 26.183], [40.44, 26.231], [40.64, 26.347], [40.64, 24.393], [40.85, 25.205], [40.85, 26.016], [40.85, 26.2555], [41.05, 25.294], [41.25, 25.439], [41.25, 25.878], [41.25, 24.712], [41.25, 25.5095], [41.26, 26.411], [41.26, 26.276], [41.46, 26.233], [41.47, 26.3055], [41.47, 26.195], [41.66, 26.02], [41.67, 25.5885], [41.67, 26.0435], [41.88, 26.2295], [42.1, 26.551], [42.31, 25.455], [42.51, 26.137], [42.52, 26.301], [42.73, 25.5395], [43.16, 25.16], [43.17, 26.458], [43.38, 25.8445], [43.83, 25.723], [43.84, 25.824], [44.04, 26.277], [44.27, 26.043], [44.27, 26.099], [44.49, 26.6035], [44.71, 25.513], [44.93, 25.991], [45.17, 25.1555], [45.17, 26.6095], [45.39, 25.3455], [45.62, 25.523], [45.62, 26.236], [45.62, 25.834], [45.85, 26.0835], [46.01, 26.4935], [46.31, 26.3645], [46.54, 24.991], [46.54, 25.8305], [46.79, 26.3455], [47.02, 25.943], [47.02, 26.745], [47.02, 25.994], [47.02, 25.334], [47.25, 26.2], [47.74, 26.12], [48.08, 26.857], [48.21, 26.1155], [48.22, 25.855], [48.23, 26.5225], [49.2, 25.0905], [49.46, 26.0005], [49.46, 26.2695], [49.7, 26.3805], [49.95, 24.553], [49.95, 26.17], [49.95, 25.817], [49.95, 25.241], [50.44, 25.479], [50.45, 26.7165], [50.7, 26.3515], [50.71, 26.0375], [51.22, 26.389], [51.22, 24.225], [51.23, 26.09], [51.74, 26.403], [51.74, 25.913], [54.42, 26.386], [55.79, 26.4285], [56.08, 26.4635], [56.93, 26.5205], [58.36, 25.273], [60.16, 25.705], [60.77, 26.121], [63.92, 25.96], [71.39, 26.357], [90.42, 25.506], [102.0, 26.1425]]
    - label: "Known objects"
      color: "#c83232"
      style: "points"
      points: [[34.95, 23.067], [37.5, 22.742], [39.62, 23.669], [40.43, 22.507], [40.85, 23.3415], [40.85, 24.8835]]
---

## Result
Roman images the same field again and again: a point is seen 2-3 times within minutes, then again about 9 hours later in another filter. We linked detections that have no counterpart at the same place in any other epoch, allowing only paths of bound objects at 8-300 au and using Roman's own position. All cuts were fixed on a strip of {area_d} sq deg (RA above 36.6) before the rest of the field was opened.

| | Search field | Tuning strip |
|---|---|---|
| Accepted by the fixed rule | {rule_s} | {rule_d} |
| Known, or possibly known | {kn_s} | {kn_d} |
| Failed the leave-one-epoch-out test | {fail_s} | {fail_d} |
| **New candidates** | **{n_new}** | **{n_dev}** |
| Provisional (weaker, not counted) | {prov_s} | {prov_d} |

The rule: at least 6 detections in at least 3 epochs, a good fit, no allowed distance below 8 au, and either 4 epochs or 8 detections. Half of the {n_new} have {ndet_med} or more detections. For {o10} of them the distance is uncertain by more than 10 per cent, for {o20} by more than 20. {b50} lie beyond 50 au over their whole allowed range; the two farthest are {far1} ({far1_lo}-{far1_hi} au, AB {far1_m}) and {far2} ({far2_lo}-{far2_hi} au, AB {far2_m}).

## Tests
**Known objects.** Three were in JPL's catalogue, four on Skydex. Every distance from an orbit lies inside the range we fitted.

| Object | Offset (arcsec) | Distance from its orbit (au) | Our range (au) |
|---|---|---|---|
| XMM35B = GCT0191 | {xb_o} | {xb_d} | {xb_r} |
| XMM38A = GCT0209 | {xa_o} | {xa_d} | {xa_r} |
| XMM40D = GCT0427 | {xd_o} | {xd_d} | {xd_r} |
| 2015 TP362 | {tp_o} | {tp_d} | {tp_r} |
| 2017 RZ137 (tuning strip) | {rz_o} | {rz_d} | {rz_r} |
| J022540.9-044643 | found | one night only | {jo_r} |
| 2025 VG39 | {vg} | {vg_d} | {vg_r} |

2025 VG39 moves almost exactly like one of our objects but lies {vg} arcsec from it. Our limit was 30 arcsec, but its orbit rests on {vg_nobs} observations over {vg_arc} days, so they are probably the same; we do not count it as new.

Other known objects could not test the search. {near_none} are near the field but on none of the images searched; {near_73} is only on pass 73, which was not searched. {n_gone} objects that others found here in images of 2013-2016 have since moved {gone_min} degrees or more away (all in nearby.csv). SkyBoT also places the Centaur 2017 SN403 in the field, where we see nothing, but its orbit rests on {sn_nobs} observations over {sn_arc} days and its true place is unknown (3-sigma error {sn_err} degrees).

**Unused exposures.** We predicted each accepted object's place in exposures that the search never used, and looked in their catalogues there and at 8 false places around it. Objects count if 2 or more such exposures cover them, and are found if at least one of these holds a matching detection within the predicted error.

| Exposures | Search field | Brighter than AB 26 | AB 26 and fainter | Tuning strip | Brighter than AB 26 | AB 26 and fainter |
|---|---|---|---|---|---|---|
| F106 of pass 72 (late arrivals) | {hF_s} | {hF_sb} | {hF_sf} | {hF_d} | {hF_db} | {hF_df} |
| F129 of pass 73 | {hP_s} | {hP_sb} | {hP_sf} | {hP_d} | {hP_db} | {hP_df} |
| Together | {hA_s} | {hA_sb} | {hA_sf} | {hA_d} | {hA_db} | {hA_df} |

{n_faint} of the {n_new} new candidates are AB 26 or fainter, where the test is weaker. In the search field {h_every} of the {hs_n} were found in every exposure that covered them; {h_hit} of {h_cov} exposures held a match.

Objects with few epochs did worse: {hw_seen} of {hw_n} with 3 or 4 epochs were found, against {hg_seen} of {hg_n} with 5 or 6. Not found: {h_missed}. The plan removes objects brighter than AB 25.5 that are covered at least twice and not found. None was, but {nm_id} (AB {nm_mag}, 0 of {nm_n}) escapes by less than 0.01 mag; in all {nm_n} exposures a source of AB {nm_lo}-{nm_hi} lies within 0.1 arcsec of its predicted place, too bright to count as a match. It keeps to the moving prediction, so it is probably the object blended with a faint galaxy. {fx_id} was predicted on top of a brighter fixed source. {n_weak} of the {n_new} have 3 or 4 epochs, {id3} only 3.

{h_note} A reviewer had run the same test shortly before it, so its outcome was already known (prereg.md).

**The missed objects in the images.** A catalogue can miss a faint source that is in the image. After seeing the misses, and before fetching any of these images, we fixed a rule (prereg.md, A4): measure the brightness at the predicted places in the unused images, combine the exposures, and do the same at up to 4,000 blank places per object. "Present" means above the level that 0.2 per cent of the blank places exceed, with 0.4 to 2.5 times the expected flux. "Absent" means below that level although at least 95 per cent of added sources of the lowest expected flux came out above it; it would have removed the object. Only {f_can} of the {fn} could have come out absent: for {f_cannot} the images are too few or not sensitive enough.

| Object | Epochs | AB | Images | Signal-to-noise | Level needed | Flux / expected | Result |
|---|---|---|---|---|---|---|---|
{f_rows}

As a control, the {fc_n} faintest objects that the catalogues did show were measured in the same way: {fc_p} present. {f_und} stay in the list as undecided: {fu1} has only one usable image, and {fu2} lies 5 arcsec from a very bright star. {f_not} were not tested (a bright star or a brighter source at the place). The method was corrected after a trial on stars and blank places, before the objects were measured. The correction decided one result: before it the level needed for {fd_id} was {fd_thr}, above its signal-to-noise of {fd_snr}, and it would have been undecided. The test supports these objects; it does not change the counts above.

**False links.** {c_n} searches with the epochs shifted against each other, or the sky mirrored, gave {c_acc} accepted objects.

**Asteroids.** Asteroids near their turning points can look as slow as distant objects. We planted {a_n} slow ones of F087 magnitude 22.5-26 in the search field. {a_n3} of them had detections in 3 or more epochs, and {a_acc} was accepted, with detections in 3 epochs only. In the tuning strip, {ad_acc} of {ad_n} with detections in 3 or more epochs were accepted. A later test with 4,000 more at 26-27.5, where {n_faint} of our candidates lie, gave {af_acc} of the {af_n3} with detections in 3 or more epochs. Invented orbits are a test, not a guarantee.

**Planted distant objects.** Near ones do worse than the rates in the table at the top: at 10-15 au {p_near} per cent of those brighter than 26.5 and covered twice in 4 or more epochs were accepted. The 8 au condition was not applied to them.

**Detector and colour.** The {nd_acc} detections of accepted objects never repeat a detector place, carry no warning flag, and never follow a source brighter than AB 18 on the same pixels within the hour. No colour is more than 4 sigma from the median, allowing 0.15 mag for rotation.

**Images by eye.** A fresh AI reviewer who did not know which pictures were real judged {rev_real} accepted objects and {rev_dec} different decoys: it judged all {rev_real} to be moving and no decoy. A first round is void: its decoys could be recognised (image_review.md). The other {rev_rest} accepted objects of the search field were not looked at in this way.

## Caveats
- **Candidates only.** {arc0}-{arc1} days fix the distance roughly and the orbit hardly at all. Some may be known objects whose published data are too few to predict a place.
- **Follow-up is hard.** At AB {mmed} few telescopes besides Roman can see them in single images, and we give no predictions beyond the exposures used here.
- **No numbers per square degree are claimed.** Our planted objects test the linking, not how well Roman's pipeline finds moving sources in the images.
- **Missing data.** {f_link} of the {f_list} F106 catalogues listed when the search began were used, because our downloader stopped at its own limit; the rest joined the unused exposures. {f_miss} catalogues of the other filters were refused or missing at MAST.
- **The acceptance rule was tightened once**, before the search field was opened: our first version let 54 of {ad_n} planted asteroids through (prereg.md, A2).

{prior}

## Follow-up
R1400-S059, the farthest candidate, was first published here on 25 December 2026. Joshua Wolk (@WoshuaJolk) found it independently in Roman's public catalogues and confirmed it on 28 December ([98au-object](https://skydex.org/98au-object)): later Roman exposures, up to 27 December, show it where our 16 detections predict. The longer arc of 4.4 days gives 98.5 au from the Sun (likely 97-101), inside our 93-113 au (measured from Roman, about 0.5 au less than from the Sun); 16 of its 23 detections are the ones used here, so this is not an independent measurement. There is still no orbit.

**Orbits.** James Guillochon (@guillochon) found nine objects of this entry in stacks of public DECam images going back 11 to 13 years, and [fitted an orbit to each](https://skydex.org/four-distant-worlds-roman-1400-orbits). Five are among the 164: R1400-S067, S068, S084, S117 and S140. Four are from the tuning strip: R1400-D021, D030, D031 and D042. D031 is on a long orbit (semi-major axis 239 au, perihelion 43.4 au). R1400-S009 was searched for and not found, but the images are too shallow to rule it out.

We also searched DECam images of 2024 to 2026 ourselves and [give orbits for five more](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-orbits-d026-d044-and-check): R1400-S126 and S146 among the 164, and R1400-D026, D032 and D044 from the tuning strip. James Guillochon has since [traced four of these back](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-five-orbits-older-images) to between 2013 and 2015. Those images are too shallow to show D026, the least certain, but the same page finds it again in images of 2024-25. All five remain candidates.

Wentao Li (@VictorLiwentao) was the first to find R1400-S084 in older images, and reports longer arcs for R1400-S107 (338 days, with Webb) and 2025 VG39 (12 years), both provisional; see the follow-ups of this page.

**Later Roman images.** With the visits up to 27 December we [see 145 of the 164 again](https://skydex.org/roman-1400-xmm-lss-tnos#followup-longer-roman-arcs). A search of the [edge of the field](https://skydex.org/roman-1400-xmm-lss-tnos#followup-edge-of-field) adds two candidates, R1400-E1 and R1400-E2. In that search R1400-S049, not confirmed before, has a clean track, and five objects listed here as provisional pass the full rule: R1400-P005 (with a poor fit), P020, P021, P022 and P023.

**Other searches of the same images.** @pie-tras, searching without knowing of this list, [found 232 objects](https://skydex.org/roman-xmm-lss-nine-distant), 221 of them already published or known. A test by @sfjc [found 193 of 200 published objects](https://skydex.org/sfjc-roman-xmm-lss-tnos) with enough detections. @gioelecerati, who added images along the motion instead, [found 205 published objects](https://skydex.org/gct-roman-xmm-lss-tnos). None of these three pages lists which published objects it found, so our undecided cases stay undecided. All of it rests on the same Roman observations. A smaller check by @rpinho [found four of our six objects](https://skydex.org/roman-1400-035m06-tno-diffimg-audit-null) in its area (R1400-S056, S059, S062 and S063) and nothing new.

The counts, distances and tests on this page are unchanged and use our data only.

## What would settle it
Roman images of the field weeks later, or deep images from a large telescope for the {n24} candidates brighter than AB 24.5. We have sent nothing to the Minor Planet Center; @WoshuaJolk reported R1400-S059 to it on 28 December (pending review).

## Reproduce
findings/code/roman-1400-xmm-lss-tnos/prereg.md holds the plan (commit {c_plan}) and all changes; the search field was opened after commit {c_open}.

{code_line}
