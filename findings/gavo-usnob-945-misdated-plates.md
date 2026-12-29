---
id: gavo-usnob-945-misdated-plates
hunt: misdated-historical-images
name: "945 Misdated Historical Sky Plates (929 Net-New) in GAVO Virtual Observatory USNO-B1.0 (usnob.plates) + Upstream bycd.all E/2 Bug"
batch_count: 945
short_description: "945 misdated plates (929 net-new) in live GAVO usnob.plates from a 4-yr leap-cycle sawtooth, swaps, and bycd.all bug"
claim: "A complete audit of all 8,855 photographic survey plates in the live GAVO Virtual Observatory USNO-B1.0 plate table (usnob.plates, ivo://org.gavo.dc/usnob/res/plates/plates, read 2026-12-29) identifies and corrects 945 misdated rows (930 confirmed, 15 provisional; 929 genuinely net-new beyond 16 inherited POSS-I dates credited to Hill). Every plate ingested via GAVO SVN bycd2table.py and plates.rd (923 rows: all 894 SERC-I an, all 25 UKST POSS-II-N xn, and 4 Palomar POSS-II-N PN07953/59/60/61) is shifted forward by +15.6 to +35.2 h in a 4-year leap-cycle sawtooth reproduced to 0.000000 s median and 0.881 s maximum residual. As recorded, 482/923 sawtooth plates fall in daylight or below the horizon vs 0/7,932 in all other sub-surveys (exact one-sided Fisher log10(p) = -535.24), dropping to 1/923 (upstream 4h LST typo AN15061) after applying bycd.all + E. Direct pixel-level asteroid trail measurements on fresh STScI/ESO DSS2-IR FITS scans recover 5/5 trails in an independent boxcar audit (SNR 93.95 to 1,780.45 at bycd+E vs 54.34 to 976.11 at bycd+E/2, 1.42 to 151.59 at bycd, and -5.08 to +0.16 recorded) and 10/10 trails across all four sawtooth phases plus Palomar PN07959, proving that upstream bycd.all double-subtracted half the exposure (t_bycd = t_mid - E) while the 894 SERC-I DSS2-IR FITS headers themselves carry correct mid-exposure times. Three additional POSS-II-N fields (786, 571, 857) carry swapped 1991-1999 plate IDs instead of Year-2000 replacements (confirmed by live usnob.data stellar mean epochs, Gaia DR3 proper motions, and cross-checked within 0.5-3.0 min against E. Hixson's where-the-day-is-lost placeholders.csv), and three ESO-R plates are off by 2.2 to 25.1 h."
claim_type: correction
kind: correction
status: candidate
uat:
  - "Astronomy databases"
  - "Photographic astrometry"
  - "Sky surveys"
  - "Astrometry"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  figure: "findings/assets/gavo-usnob-945-misdated-plates/diagnostics.png"
  figure_caption: "GAVO usnob.plates 8,855-plate audit: (a) 4-year leap-cycle sawtooth across all 923 bycd2table rows reproduced to 0.0000 s median and 0.88 s max; (b) solar vs target altitude before (482/923 impossible, log10(p) = -535.24) and after bycd+E (922/923 dark sky; 1 upstream 4h LST typo AN15061); (c) DSS2-IR pixel-level asteroid cutouts and 1D timing SNR profiles proving bycd.all = t_mid - E on UKST and Palomar PN07959; (d) blind Gaia DR3 proper-motion confirmation of swapped POSS-II-N fields 786 and 571; (e) Uniform(-26.3, +26.3 min) 4-decimal julianEp truncation boxcar on 3,099 clean plates."
identifiers:
  - "ivo://org.gavo.dc/usnob/res/plates/plates"
  - "GAVO usnob.plates"
  - "GAVO usnob.plates SERC-I"
  - "GAVO usnob.plates PN07953-PN07961"
  - "GAVO usnob.plates AN15061"
summary_rows:
  - label: "Plates audited (GAVO VO)"
    value: "8,855 (all 11 sub-surveys)"
    dim: "Live dc.g-vo.org/tap usnob.plates, read 2026-12-29"
  - label: "Primary corrections"
    value: "945 (929 net-new)"
    dim: "930 confirmed, 15 provisional; 923 sawtooth + 3 swapped + 3 ESO-R + 16 POSS-I (Hill)"
  - label: "Code reproduction (N=923)"
    value: "0.000000 s median"
    dim: "p99 0.000040 s, max 0.881 s via bycd2table.py + plates.rd"
  - label: "Daylight / below-horizon"
    value: "482/923 -> 1/923"
    dim: "0/7,932 in other surveys; Fisher log10(p) = -535.24"
  - label: "Asteroid pixel proofs"
    value: "5/5 boxcar; 10/10 full"
    dim: "SNR 94-1,780 at bycd+E (dt 0 to +/-3m) vs -5.1 to +0.2 recorded"
  - label: "Swapped POSS-II-N"
    value: "F786, F571, F857 (1-9.3 yr)"
    dim: "usnob.data + Gaia PM (+4.5 to +17.6 sig) + Hixson placeholders (0.5-3.0m)"
reproduce:
  command: "python3 findings/code/gavo-usnob-945-misdated-plates/verify.py"
  files:
    - path: findings/code/gavo-usnob-945-misdated-plates/verify.py
      label: Offline stdlib verification of all 8,855 plates, sawtooth formula, Fisher p-value, and patches
    - path: findings/code/gavo-usnob-945-misdated-plates/usnob_plates_corrections_primary.csv
      label: Patched 945-row master corrections table (930 confirmed, 15 provisional)
    - path: findings/code/gavo-usnob-945-misdated-plates/passed_7910_plates.csv
      label: All 7,910 remaining plates that passed the >1 h screen
    - path: findings/code/gavo-usnob-945-misdated-plates/sawtooth_plot.csv
      label: 923 sawtooth plate offsets driving the interactive chart
    - path: findings/code/gavo-usnob-945-misdated-plates/asteroid_verification.csv
      label: Direct pixel-level asteroid trail SNR tests (independent 5-trail boxcar + 10-trail suite + 2 null controls)
    - path: findings/code/gavo-usnob-945-misdated-plates/swapped_and_pm_audit.csv
      label: Swapped POSS-II-N fields, Gaia DR3 proper-motion fits, color slopes, and calibration controls
  data_inputs: "GAVO TAP usnob.plates, usnob.data, and wfpdb.main (dc.g-vo.org/tap, read 2026-12-29); GAVO SVN hdinputs/usnob (bycd2table.py, plates.rd, bycd.all); STScI and ESO DSS2-IR / DSS1 FITS cutouts; ESA Gaia DR3; JPL Horizons DE441; STScI SurveyPlateListLatest.csv"
credit:
  observed_by: "UK Schmidt Telescope (Siding Spring), Palomar Oschin Schmidt Telescope, ESO 1-m Schmidt Telescope (La Silla)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle). Prior POSS-I date corrections credited to Donal Hill (zenodo.23549537), blue-plate audits to @krisengeman and Anthony Keen (@Ktell123), and independent Year-2000 POSS-II-N placeholder timings to Erich Hixson (@gostorm21)."
data:
  survey: "USNO-B1.0 plate metadata (SERC-I, POSS-II, POSS-I, ESO-R, AAO-SES, SERC-J)"
  release: "GAVO Data Center VO table usnob.plates (ivo://org.gavo.dc/usnob/res/plates/plates), read 2026-12-29"
  usage_rules: "DSS cutouts acknowledge STScI, Caltech, Palomar, AAO/UKST, and ESO; GAVO TAP tables CC0 / public VO access; correction tables CC BY 4.0."
known_check:
  date: "2026-12-29"
  sources:
    - "All 13 prior Skydex misdated-historical-images submissions and follow-ups"
    - "Bloom (2026), Color Blind Date++ (github.com/profjsb/blinddate)"
    - "Monet et al. (2003), AJ 125, 984; Barron et al. (2008), AJ 136, 1490"
    - "GAVO SVN hdinputs/usnob documentation (doc/troubles, doc/history, platedata/README, tableinfo/usnob.plates)"
    - "Erich Hixson (@gostorm21) poss2-plate-dates-and-times follow-up where-the-day-is-lost (2026-12-28)"
  result: "Zero prior reports of the 923-plate bycd2table.py leap-cycle sawtooth, the upstream bycd.all E/2 double-subtraction, the 3 swapped POSS-II-N IDs, or the 3 ESO-R errors in GAVO usnob.plates. Sixteen inherited POSS-I rows are credited to Hill and prior POSS-I blue-plate audits; all 7 Year-2000 Palomar plates (SN07951-61) are cross-checked against Hixson's placeholders.csv."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gavo-usnob-945-misdated-plates/sawtooth_plot.csv", "x": "true_year", "y": ["offset_hr"], "by": "phase_group"}
    mode: "scatter"
    x_label: "True Observation Epoch (Julian Year)"
    y_label: "Recorded usnob.plates minus True Mid-UT (hours)"
    series:
      - label: "UKST yr mod 4 = 1 (+16.5 h)"
        style: points
        points:
          [[1981.04, 16.24], [1981.14, 16.44], [1981.14, 16.45], [1981.15, 16.63], [1981.17, 16.4], [1981.19, 16.03], [1981.2, 16.81], [1981.28, 16.3],
           [1981.3, 16.48], [1981.31, 16.23], [1981.31, 16.68], [1981.31, 16.87], [1981.32, 16.56], [1981.36, 16.18], [1981.43, 16.33], [1981.55, 16.75],
           [1981.63, 16.09], [1981.68, 16.8], [1981.72, 16.26], [1981.76, 16.28], [1981.76, 16.34], [1981.77, 16.5], [1981.77, 15.99], [1981.77, 16.73],
           [1981.87, 16.71], [1981.92, 16.65], [1985.01, 16.39], [1985.01, 16.38], [1985.11, 16.38], [1985.11, 16.92], [1985.12, 16.8], [1985.16, 16.21],
           [1985.16, 16.73], [1985.16, 16.76], [1985.19, 16.61], [1985.19, 16.62], [1985.2, 16.82], [1985.36, 16.85], [1985.36, 16.86], [1985.43, 16.34],
           [1985.43, 16.33], [1985.44, 16.22], [1985.48, 16.5], [1985.48, 16.48], [1985.56, 16.5], [1985.56, 16.6], [1985.65, 16.38], [1985.68, 16.06],
           [1985.69, 16.49], [1985.76, 16.62], [1985.76, 16.86], [1985.8, 16.25], [1985.8, 16.25], [1985.8, 16.25], [1985.93, 16.55], [1989.03, 16.88],
           [1989.04, 16.8], [1989.08, 16.51], [1989.12, 16.26], [1989.12, 16.8], [1989.16, 16.03], [1989.16, 16.26], [1989.32, 16.8], [1989.41, 16.49],
           [1989.45, 16.76], [1989.45, 16.77], [1989.45, 16.44], [1989.68, 16.29], [1989.69, 16.47], [1989.72, 16.57], [1989.76, 16.85], [1989.77, 16.17],
           [1989.77, 16.18], [1989.8, 16.26], [1989.96, 16.63], [1989.96, 16.29], [1989.96, 16.29], [1993.01, 16.71], [1993.05, 16.28], [1993.08, 16.74],
           [1993.09, 16.4], [1993.09, 16.42], [1993.09, 16.08], [1993.16, 16.21], [1993.16, 16.74], [1993.17, 16.41], [1993.17, 16.64], [1993.2, 15.99],
           [1993.2, 16], [1993.21, 16.37], [1993.24, 16.24], [1993.24, 16.78], [1993.24, 16.79], [1993.25, 16.45], [1993.25, 16.42], [1993.25, 16.11],
           [1993.25, 16.12], [1993.25, 16.11], [1993.25, 16.84], [1993.25, 16.65], [1993.25, 16.66], [1993.28, 16.85], [1993.28, 16.82], [1993.28, 16.92],
           [1993.29, 15.9], [1993.32, 16.25], [1993.32, 16.39], [1993.32, 16.47], [1993.33, 16.14], [1993.33, 16.68], [1993.33, 16.35], [1993.4, 16.61],
           [1993.4, 16.27], [1993.4, 16.28], [1993.4, 16.82], [1993.4, 16.82], [1993.41, 16.48], [1993.41, 16.15], [1993.48, 16.83], [1993.48, 16.51],
           [1993.55, 16.64], [1993.57, 16.2], [1993.57, 16.83], [1993.6, 16.25], [1993.6, 16.26], [1993.6, 16.27], [1993.61, 16.29], [1993.61, 15.62],
           [1993.61, 16.67], [1993.63, 16.64], [1993.64, 16.33], [1993.64, 16.32], [1993.64, 16.88], [1993.64, 16.89], [1993.64, 16.55], [1993.64, 16.56],
           [1993.65, 15.72], [1993.7, 16.38], [1993.7, 16.42], [1993.73, 16.78], [1993.73, 16.78], [1993.73, 16.45], [1993.73, 16.46], [1993.73, 15.95],
           [1993.73, 16.36], [1993.76, 16.86], [1993.77, 16.5], [1993.77, 16.53], [1993.77, 16.19], [1993.8, 16.23], [1993.8, 16.23], [1993.81, 16.45],
           [1993.85, 16.54], [1993.85, 16.55], [1993.85, 16.21], [1993.85, 16.21], [1993.85, 16.75], [1993.85, 16.77], [1993.89, 16.49], [1993.96, 16.29],
           [1993.97, 16.85], [1997, 16.18], [1997.01, 16.72], [1997.04, 16.23], [1997.13, 16.14], [1997.13, 16.14], [1997.16, 16.76], [1997.17, 16.08],
           [1997.17, 16.1], [1997.17, 16.04], [1997.17, 16.62], [1997.2, 16.16], [1997.21, 16.36], [1997.24, 16.23], [1997.24, 16.24], [1997.25, 16.44],
           [1997.25, 16.45], [1997.28, 16.83], [1997.28, 16.51], [1997.28, 16.19], [1997.32, 16.8], [1997.32, 16.81], [1997.36, 16.2], [1997.36, 16.21],
           [1997.41, 16.38], [1997.69, 16.16], [1997.69, 16.71], [1997.69, 16.39], [1997.72, 16.24], [1997.73, 16.24], [1997.77, 16.74], [2001, 16.73],
           [2001.06, 16.66], [2001.06, 16.54], [2001.06, 16.55], [2001.07, 16.43], [2001.07, 16.28], [2001.15, 16.11], [2001.29, 16.79], [2001.6, 16.61],
           [2001.65, 16.23], [2001.65, 16.21], [2001.79, 16.87], [2001.79, 16.7], [2001.79, 16.7], [2001.8, 16.82], [2001.8, 16.59], [2001.8, 16.27],
           [2001.81, 16.81], [2001.86, 16.84], [2001.87, 16.85], [2001.87, 16.68], [2001.94, 16.12], [2001.94, 16.32], [2001.94, 16.85], [2001.95, 16.66],
           [2001.95, 16.54], [2001.95, 16.55], [2001.95, 16.19], [2001.95, 16.53], [2001.97, 16.73]]
      - label: "UKST yr mod 4 = 2 (+22.5 h)"
        style: points
        points:
          [[1978.28, 22.16], [1978.29, 22.37], [1978.29, 22.37], [1978.29, 22.94], [1978.29, 22.92], [1978.29, 22.6], [1978.29, 22.6], [1978.3, 22.25],
           [1978.3, 22.26], [1978.31, 22.91], [1978.32, 21.73], [1978.4, 22.57], [1978.4, 22.8], [1978.44, 22.85], [1978.81, 22.12], [1978.82, 22.7],
           [1978.93, 22.43], [1978.93, 22.1], [1978.94, 22.11], [1978.96, 22.29], [1978.97, 22.84], [1978.97, 22.52], [1978.97, 22.5], [1978.97, 22.17],
           [1982.06, 22.2], [1982.08, 22.86], [1982.08, 22.52], [1982.09, 22.07], [1982.09, 22.28], [1982.13, 22.67], [1982.28, 22.5], [1982.3, 22.59],
           [1982.3, 22.28], [1982.3, 22.24], [1982.3, 22.8], [1982.3, 22.48], [1982.31, 22.67], [1982.33, 22.68], [1982.33, 22.67], [1982.33, 22.67],
           [1982.37, 22.07], [1982.37, 22.07], [1982.37, 22.06], [1982.37, 22.61], [1982.44, 22.54], [1982.49, 22.38], [1982.49, 22.36], [1982.52, 22.75],
           [1982.57, 22.39], [1982.57, 22.53], [1982.61, 22.67], [1982.64, 22.87], [1982.65, 22.09], [1982.73, 22.43], [1982.81, 21.62], [1982.89, 22.8],
           [1982.89, 22.47], [1982.89, 21.63], [1982.89, 22.16], [1982.9, 22.34], [1986, 22.17], [1986, 22.71], [1986.13, 22.34], [1986.13, 22.35],
           [1986.14, 22.56], [1986.2, 22.82], [1986.21, 22.91], [1986.22, 22.25], [1986.25, 22.11], [1986.25, 22.66], [1986.29, 22.6], [1986.3, 22.28],
           [1986.45, 22.43], [1986.46, 22.3], [1986.53, 22.11], [1986.57, 21.69], [1986.57, 22.74], [1986.57, 22.74], [1986.65, 22.75], [1986.65, 22.09],
           [1986.69, 22.53], [1986.78, 22.61], [1986.8, 22.48], [1986.89, 22.13], [1986.89, 22.7], [1986.89, 22.69], [1986.93, 22.61], [1986.94, 22.65],
           [1986.94, 22.65], [1986.94, 22.32], [1986.94, 22.32], [1986.97, 22.18], [1986.99, 22.81], [1990.01, 22.38], [1990.38, 22.83], [1990.47, 22.74],
           [1990.49, 22.39], [1990.49, 22.35], [1990.66, 22.63], [1990.69, 22.35], [1990.82, 22.89], [1990.82, 22.87], [1990.82, 22.91], [1990.9, 22.89],
           [1990.9, 22.91], [1990.9, 22.58], [1990.98, 22.6], [1990.98, 22.61], [1994.01, 22.93], [1994.01, 22.93], [1994.01, 22.34], [1994.02, 22.64],
           [1994.14, 22.78], [1994.14, 22.78], [1994.17, 22.64], [1994.17, 22.31], [1994.21, 22.92], [1994.21, 22.92], [1994.21, 22.57], [1994.21, 22.59],
           [1994.22, 22.23], [1994.25, 22.11], [1994.26, 22.54], [1994.29, 22.4], [1994.29, 22.62], [1994.3, 22.28], [1994.3, 22.83], [1994.3, 22.82],
           [1994.3, 22.82], [1994.34, 22.55], [1994.34, 22.23], [1994.34, 22.78], [1994.35, 22.45], [1994.35, 22.45], [1994.35, 22.64], [1994.35, 22.66],
           [1994.36, 22.31], [1994.37, 22.75], [1994.37, 22.41], [1994.37, 22.42], [1994.37, 22.63], [1994.38, 22.31], [1994.38, 22.28], [1994.38, 22.5],
           [1994.41, 22.54], [1994.41, 22.7], [1994.41, 22.36], [1994.42, 22.57], [1994.42, 22.59], [1994.45, 22.64], [1994.45, 22.63], [1994.46, 22.31],
           [1994.46, 22.86], [1994.46, 22.85], [1994.46, 23.05], [1994.49, 22.93], [1994.5, 22.26], [1994.5, 22.77], [1994.5, 22.82], [1994.51, 22.48],
           [1994.52, 22.79], [1994.54, 22.55], [1994.57, 22.41], [1994.57, 22.41], [1994.61, 22.47], [1994.61, 22.67], [1994.62, 22.9], [1994.62, 22.91],
           [1994.62, 22.57], [1994.62, 22.55], [1994.62, 22.58], [1994.62, 22.23], [1994.65, 22.75], [1994.65, 22.43], [1994.65, 22.44], [1994.65, 22.41],
           [1994.65, 22.09], [1994.65, 22.09], [1994.65, 22.07], [1994.66, 22.64], [1994.66, 22.65], [1994.66, 22.64], [1994.66, 22.84], [1994.66, 22.52],
           [1994.66, 22.52], [1994.67, 22.74], [1994.67, 22.08], [1994.69, 22.71], [1994.69, 22.38], [1994.69, 22.36], [1994.7, 22.57], [1994.7, 22.59],
           [1994.7, 22.26], [1994.72, 22.25], [1994.73, 22.11], [1994.73, 22.11], [1994.77, 22.74], [1994.77, 22.74], [1994.77, 22.41], [1994.77, 22.41],
           [1994.78, 22.07], [1994.78, 22.08], [1994.78, 22.07], [1994.78, 22.61], [1994.78, 23.09], [1994.78, 22.27], [1994.78, 22.28], [1994.78, 22.82],
           [1994.81, 22.14], [1994.85, 22.43], [1994.86, 22.1], [1994.86, 22.09], [1994.86, 22.63], [1994.86, 22.63], [1994.86, 22.29], [1994.86, 22.3],
           [1994.86, 22.28], [1994.89, 22.69], [1994.89, 22.71], [1994.91, 22.26], [1994.93, 22.77], [1994.93, 22.44], [1994.94, 22.87], [1994.94, 22.85],
           [1994.95, 22.52], [1994.95, 22.53], [1994.98, 22.26], [1998.74, 22.31], [1998.79, 22.7], [2002.03, 22.36], [2002.03, 22.36], [2002.03, 22.4],
           [2002.03, 22.9], [2002.03, 23], [2002.03, 22.82], [2002.03, 22.78], [2002.04, 22.23], [2002.11, 22.57], [2002.11, 22.58], [2002.11, 22.89],
           [2002.12, 22.21], [2002.14, 22.57], [2002.18, 22.85], [2002.18, 22.85], [2002.18, 22.87], [2002.18, 22.92], [2002.18, 22.85], [2002.21, 22.7],
           [2002.86, 17.39]]
      - label: "UKST yr mod 4 = 3 (+28.5 h)"
        style: points
        points:
          [[1979.02, 28.13], [1979.05, 28.87], [1979.05, 28.88], [1979.13, 28.68], [1979.17, 28.28], [1979.18, 28.18], [1979.26, 28.86], [1979.27, 28.06],
           [1979.3, 28.78], [1979.31, 28.85], [1979.37, 28.39], [1979.37, 28.4], [1979.37, 28.06], [1979.37, 28.07], [1979.37, 28.61], [1979.37, 28.7],
           [1979.41, 28.36], [1979.42, 28.23], [1979.42, 28.22], [1979.42, 28.23], [1979.43, 28.11], [1979.43, 28.11], [1979.43, 28.12], [1979.45, 28.34],
           [1979.46, 28.56], [1979.49, 28.91], [1979.5, 28.46], [1979.51, 28.93], [1979.59, 28.15], [1979.77, 28.17], [1979.91, 28.13], [1979.94, 28.31],
           [1979.99, 28.15], [1979.99, 28.7], [1983.01, 28.92], [1983.13, 28.68], [1983.17, 28.61], [1983.17, 28.29], [1983.17, 28.3], [1983.18, 28.84],
           [1983.18, 28.5], [1983.18, 28.51], [1983.3, 28.27], [1983.35, 28.44], [1983.35, 28.08], [1983.67, 28.19], [1983.95, 28.53], [1983.95, 28.53],
           [1987.02, 28.18], [1987.03, 28.68], [1987.1, 28.16], [1987.18, 28.52], [1987.19, 28.41], [1987.19, 28.4], [1987.22, 28.45], [1987.46, 28.53],
           [1987.5, 28.46], [1987.54, 28.54], [1987.62, 28.57], [1987.67, 28.18], [1987.67, 28.73], [1987.7, 28.81], [1987.71, 28.14], [1987.73, 28.66],
           [1987.74, 28.3], [1987.82, 28.89], [1987.82, 28.88], [1987.83, 28.22], [1987.86, 28.85], [1987.9, 28.91], [1987.9, 28.23], [1987.9, 28.25],
           [1987.98, 28.93], [1991.01, 28.26], [1991.1, 28.17], [1991.14, 28.46], [1991.17, 28.29], [1991.18, 28.85], [1991.18, 28.83], [1991.18, 28.52],
           [1991.22, 28.48], [1991.22, 28.47], [1991.22, 28.14], [1991.23, 28.14], [1991.23, 28.69], [1991.26, 28.55], [1991.26, 28.53], [1991.26, 28.53],
           [1991.26, 28.54], [1991.26, 28.21], [1991.26, 28.19], [1991.28, 28.28], [1991.34, 28.23], [1991.34, 28.22], [1991.45, 28.81], [1991.54, 28.89],
           [1991.54, 28.21], [1991.55, 28.73], [1991.55, 28.76], [1991.59, 28.17], [1991.59, 28.18], [1991.61, 28.35], [1991.63, 28.45], [1991.63, 28.46],
           [1991.63, 28.12], [1991.7, 28.58], [1991.7, 28.59], [1991.75, 28.75], [1991.79, 28.48], [1991.91, 28.8], [1995.1, 27.68], [1995.1, 28.7],
           [1995.14, 28.78], [1995.14, 28.79], [1995.14, 28.78], [1995.15, 28.67], [1995.19, 28.07], [1995.22, 28.26], [1995.22, 28.27], [1995.22, 28.8],
           [1995.22, 28.81], [1995.22, 28.76], [1995.43, 28.42], [1995.46, 28.2], [1995.51, 28.35], [1995.62, 28.58], [1995.62, 28.24], [1995.62, 28.25],
           [1995.62, 28.23], [1995.63, 28.79], [1995.63, 28.46], [1995.63, 28.46], [1995.63, 28.13], [1995.63, 28.11], [1995.67, 28.39], [1995.67, 28.41],
           [1995.79, 28.49], [1995.79, 28.48], [1995.82, 28.23], [1995.82, 28.23], [1995.83, 28.77], [1995.92, 28.67], [1995.99, 28.49], [1995.99, 28.49],
           [1995.99, 28.48], [1999.19, 28.41], [1999.19, 28.41], [1999.19, 28.07], [1999.19, 28.06], [1999.3, 28.28], [1999.3, 28.82], [1999.46, 28.19],
           [1999.47, 28.74], [1999.47, 28.74], [1999.51, 28.15], [1999.51, 28.36], [1999.52, 28.24], [1999.59, 28.71], [1999.59, 28.71], [1999.59, 28.71],
           [1999.59, 28.38], [1999.6, 28.82], [1999.6, 28.8], [1999.61, 28.49], [1999.61, 28.15], [1999.61, 28.15], [1999.62, 28.79], [1999.63, 28.12],
           [1999.63, 28.12], [1999.63, 28.67], [1999.67, 28.74], [1999.67, 28.73], [1999.67, 28.75], [1999.67, 28.39], [1999.68, 28.84], [1999.69, 28.38],
           [1999.7, 28.6], [1999.7, 28.6], [1999.75, 28.21], [1999.76, 28.94], [1999.79, 28.5], [1999.79, 28.15], [1999.79, 28.17], [1999.79, 28.71],
           [1999.79, 28.72], [1999.82, 28.57], [1999.87, 28.19], [1999.87, 28.2], [1999.87, 28.41], [1999.91, 28.79], [1999.91, 28.8], [1999.91, 28.14],
           [1999.91, 28.13], [1999.92, 28.69], [1999.93, 28.23], [1999.93, 28.78], [1999.93, 28.78], [1999.94, 28.9], [1999.95, 28.53], [1999.95, 28.53],
           [1999.95, 28.21], [1999.99, 28.7], [1999.99, 28.92], [2000, 28.38]]
      - label: "UKST yr mod 4 = 0 (+34.5 h)"
        style: points
        points:
          [[1980.03, 34.68], [1980.06, 34.21], [1980.11, 34.59], [1980.14, 34.22], [1980.14, 34.77], [1980.18, 34.18], [1980.2, 34.81], [1980.23, 34.67],
           [1980.23, 34.89], [1980.27, 34.08], [1980.27, 34.62], [1980.29, 34.9], [1980.3, 34.14], [1980.31, 34.7], [1980.31, 34.7], [1980.31, 34.9],
           [1980.31, 34.57], [1980.32, 34.61], [1980.32, 34.45], [1980.34, 34.76], [1980.34, 34.74], [1980.39, 34.91], [1980.39, 34.92], [1980.39, 34.93],
           [1980.47, 34.05], [1980.47, 34.07], [1980.47, 34.06], [1980.47, 34.61], [1980.48, 34.28], [1980.48, 34.23], [1980.48, 34.26], [1980.48, 35.06],
           [1980.52, 34.78], [1980.52, 34.78], [1980.54, 34.53], [1980.54, 34.52], [1980.54, 34.2], [1980.54, 34.19], [1980.54, 35.02], [1980.55, 34.4],
           [1980.56, 34.3], [1980.56, 34.29], [1980.56, 34.27], [1980.56, 34.83], [1980.58, 34.82], [1980.58, 34.48], [1980.58, 34.48], [1980.59, 34.41],
           [1980.59, 34.91], [1980.59, 34.91], [1980.6, 34.59], [1980.6, 34.45], [1980.61, 34.66], [1980.62, 34.89], [1980.62, 34.76], [1980.63, 33.95],
           [1980.66, 34.28], [1980.66, 34.82], [1980.66, 34.51], [1980.67, 34.7], [1980.68, 34.61], [1980.7, 34.24], [1980.71, 33.83], [1980.72, 34.37],
           [1981, 34.87], [1984.06, 34.76], [1984.06, 34.74], [1984.06, 34.42], [1984.06, 34.42], [1984.11, 34.57], [1984.14, 34.1], [1984.19, 34.28],
           [1984.3, 34.14], [1984.3, 34.15], [1984.3, 34.15], [1984.31, 34.88], [1984.31, 34.67], [1984.43, 34.65], [1984.47, 34.61], [1984.48, 34.83],
           [1984.55, 34.74], [1984.55, 34.96], [1984.59, 34.14], [1984.59, 34.7], [1984.6, 34.57], [1984.63, 34.43], [1984.63, 34.1], [1984.63, 34.1],
           [1984.7, 34.8], [1984.7, 34.79], [1984.79, 34.15], [1984.79, 34.15], [1984.87, 34.18], [1984.87, 34.7], [1984.92, 34.35], [1988.02, 34.69],
           [1988.03, 34.89], [1988.03, 34.56], [1988.07, 34.09], [1988.07, 34.64], [1988.07, 34.85], [1988.07, 34.86], [1988.08, 34.75], [1988.08, 34.53],
           [1988.11, 34.91], [1988.14, 34.12], [1988.15, 34.67], [1988.15, 34.33], [1988.16, 34.71], [1988.16, 34.53], [1988.16, 34.54], [1988.2, 34.48],
           [1988.31, 34.37], [1988.31, 34.91], [1988.55, 33.91], [1988.63, 34.42], [1988.63, 34.66], [1988.63, 34.31], [1988.64, 34.3], [1988.64, 34.32],
           [1988.79, 34.37], [1992.03, 34.36], [1992.03, 34.9], [1992.03, 34.57], [1992.03, 34.58], [1992.04, 34.22], [1992.08, 34.72], [1992.19, 34.02],
           [1992.19, 34.59], [1992.19, 34.29], [1992.2, 34.82], [1992.2, 34.83], [1992.23, 34.66], [1992.23, 34.67], [1992.23, 34.9], [1992.23, 34.87],
           [1992.24, 34.56], [1992.24, 34.78], [1992.24, 34.45], [1992.27, 34.63], [1992.31, 34.92], [1992.31, 34.91], [1992.35, 34.33], [1992.51, 34.51],
           [1992.51, 34.69], [1992.51, 35.01], [1992.56, 34.3], [1992.59, 34.17], [1992.59, 34.17], [1992.59, 34.7], [1992.59, 34.71], [1992.64, 34.86],
           [1992.64, 34.55], [1992.67, 34.41], [1992.67, 34.4], [1992.68, 34.28], [1992.84, 34.86], [1992.84, 34.87], [1992.84, 34.88], [1996.03, 34.55],
           [1996.07, 34.64], [1996.07, 34.31], [1996.07, 34.3], [1996.07, 34.86], [1996.07, 34.85], [1996.15, 34.88], [1996.15, 34.88], [1996.19, 34.61],
           [1996.19, 34.6], [1996.19, 34.28], [1996.2, 34.83], [1996.23, 34.67], [1996.23, 34.69], [1996.23, 34.36], [1996.23, 34.35], [1996.23, 34.91],
           [1996.23, 34.91], [1996.24, 34.24], [1996.24, 34.21], [1996.24, 34.23], [1996.3, 34.15], [1996.32, 34.4], [1996.32, 34.27], [1996.32, 34.25],
           [1996.32, 34.26], [1996.32, 34.46], [1996.36, 34.85], [1996.36, 34.85], [1996.36, 34.53], [1996.36, 34.54], [1996.39, 34.94], [1996.4, 34.28],
           [1996.4, 34.28], [1996.4, 34.28], [1996.4, 34.27], [1996.4, 34.82], [1996.4, 34.82], [1996.4, 34.81], [1996.44, 34.22], [1996.52, 34.25],
           [1996.53, 34.45], [1996.53, 34.46], [1996.56, 34.52], [1996.56, 34.53], [1996.59, 34.91], [1996.61, 34.35], [1996.68, 34.29], [1996.71, 34.7],
           [1996.71, 34.68], [1996.71, 34.36], [1996.71, 34.35], [1996.8, 35.05], [1996.81, 35.06], [1996.81, 35.05], [1996.81, 34.81], [1996.88, 34.81],
           [1996.97, 34.52], [1996.97, 34.49], [1997, 34.92], [2000, 34.18], [2000, 34.73], [2000, 34.72], [2000.03, 34.9], [2000.03, 34.57],
           [2000.09, 34.29], [2000.1, 34.84], [2000.1, 34.18], [2000.1, 34.72], [2000.24, 34.58], [2000.24, 34.58], [2000.24, 34.55], [2000.24, 34.45],
           [2000.24, 34.45], [2000.72, 34.24], [2000.72, 34.21], [2000.72, 34.24], [2000.72, 34.25], [2000.73, 34.79], [2000.73, 34.78], [2000.73, 34.79],
           [2000.73, 34.78], [2000.73, 34.13], [2000.75, 34.09], [2000.97, 34.19]]
      - label: "Palomar PN0795x (yr%4=0)"
        style: points
        points:
          [[2000.34, 35.02], [2000.42, 34.83], [2000.42, 34.75], [2000.42, 35.2]]
      - label: "AN15061 (+4h UKST log typo)"
        style: points
        points:
          [[1992.55, 38.64]]
---

## Plain-language summary

Every near-infrared sky plate ingested from Dave Monet's `bycd.all` into the GAVO Virtual Observatory USNO-B1.0 plate catalog (`usnob.plates`) is shifted forward by **16 to 35 hours**, placing more than half in broad daylight or below the horizon. Reconstructing the ingestion bug and measuring asteroid trails on Digitized Sky Survey scans yields **945 corrected plate epochs** (**929 genuinely net-new** beyond 16 inherited POSS-I dates), and uncovers an upstream bug where `bycd.all` precedes true mid-exposure by one full exposure duration.

## Scope & Root Cause

**Exact scope:** The 894 `SERC-I` DSS2-IR FITS image headers served by STScI and ESO carry accurate mid-exposure times; the sawtooth corruption lives in GAVO's live VO table **`usnob.plates`** (`dc.g-vo.org/tap`, `ivo://org.gavo.dc/usnob/res/plates/plates`, audited across all **8,855 rows** on `2026-12-29`) and Monet's upstream **`bycd.all`**.

GAVO SVN forensics (`hdinputs/usnob/bin/bycd2table.py`, `res/plates.rd`, `platedata/bycd.all`) isolate a two-layer compound bug across **923 live rows** (`894` `SERC-I` `an`, `25` UKST `POSS-II-N` `xn`, and `4` Palomar `POSS-II-N` `PN07953/59/60/61`):

1. **Upstream `bycd.all` double-subtracted `E/2`:** Comparing `bycd.all` against WFPDB `SID124` (exposure start `t_start`) and STScI/SuperCOSMOS (midpoint `t_mid = t_start + E/2`) shows `bycd.all` subtracted `E/2` from `t_start`, giving `t_bycd = t_mid - E` (`-90 min` for `SERC-I`, `-75 min` for `PN07959`).
2. **4-year leap-cycle sawtooth:** `bycd2table.py` writes `julianYear = yr + doy / 365.25` (1-indexed `doy`), parsed in `plates.rd` via `parseDate(@date, "!!julianEp") + parseTime(@time, "!!decimalHours")`. The J2000.0 noon anchor (`+0.5 d`), 1-indexed `doy` (`+1.0 d`), and fixed 365.25-day years shift all 923 rows forward by `+18, +24, +30, +36 h` relative to `bycd.all` (`+16.5, +22.5, +28.5, +34.5 h` vs true mid-UT for 90-min plates) for `yr mod 4 = 1, 2, 3, 0`. Reproducing this formula matches all **923 live rows** to **0.000000 s median**, **0.000040 s p99**, and **0.881065 s max** residual (under UTC leap-second JD; `0.000040 s` max under Gregorian UTC).

## Results & Independent Verification

Across all 8,855 live rows, **482 of 923** sawtooth plates have impossible observing geometry (`Sun alt > +1 deg` or `target alt < -1 deg`) vs **0 of 7,932** across all other sub-surveys (**exact one-sided Fisher `log10(p) = -535.24`**). Applying `t_bycd + E` clears **481 of 482** into dark night, leaving only **`AN15061`** (`Field 108`, upstream 4h UKST logbook LST typo `03:09` vs `23:09` corroborated in live WFPDB `SID124`; provisional).

|Defect Class|Sub-Survey|Count (Conf/Prov)|Offset (`rec - corr`)|Key Verification|
|:---|:---|:---:|:---:|:---|
|`bycd2table_sawtooth`|`SERC-I` (`an`), `xn`, `PN0795x`|922 (911/11)|+15.6 to +35.2 h|Code repro (0.88 s max), STScI/SuperCOSMOS, 10/10 asteroids|
|`bycd2table_plus_upstream`|`SERC-I` (`AN15061`)|1 (0/1)|+38.6 h|+35.3 h sawtooth + upstream 4h UKST LST typo (`SID124`)|
|`swapped_plate_id`|`POSS-II-N` (F786, F571, F857)|3 (2/1)|-1.1 to -9.3 yr|`bycd.all` repl. exp (60/75/67m), `usnob.data`, Gaia PM, Hixson|
|`eso_r_multi_hour_or_day`|`ESO-R` (`SR04557/07/6935`)|3 (3/0)|-25.1 to -2.2 h|SuperCOSMOS/ESO corrected midpoints (`RG630`, La Silla)|
|`possi_multi_day_inherited`|`POSS-I` (`se`+`so`, 8 pairs)|16 (14/2)|-365 to +730 d|Credited to Hill; separate blue `so` clocks (-37 to +34 m vs `se`)|
|**Primary Total**|**All affected classes**|**945 (930/15)**|**2.2 h to 9.3 yr**|**929 net-new + 16 inherited POSS-I; 7,910 passed listed**|

**Direct pixel-level asteroid proofs (fresh STScI/ESO DSS2-IR FITS + JPL Horizons DE441 + Gaia DR3 star masking):** An independent unweighted boxcar audit confirms **5/5 trails** across `yr mod 4 = 0, 1, 2` and Palomar `PN07959`, decisively favoring `bycd+E` over `bycd+E/2`, `bycd`, recorded `usnob.plates`, and 15x scrambled controls:

|Plate (`Reg`)|`yr%4`|Asteroid|SNR (`bycd+E`)|SNR (`bycd+E/2`)|SNR (`bycd`)|SNR (Rec)|Max 15x Scram|Best `dt`|
|:---|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|
|`AN17070` (`IS650`)|0|`(2377) Shcheglov`|**93.95**|54.34|6.55|-0.27|3.86|0 min|
|`AN15819` (`IS823`)|1|`(1729) Beryl`|**183.77**|92.85|5.75|-1.95|6.22|0 min|
|`AN16244` (`IS599`)|2|`(29) Amphitrite`|**1,780.45**|976.11|151.59|-5.08|144.57|-3 min|
|`AN16244` (`IS599`)|2|`(2901) Bagehot`|**118.92**|69.12|1.42|-2.17|6.87|-3 min|
|`PN07959` (`XI715`)|0|`(1914) Hartbeespoortdam`|**116.02**|60.12|4.18|+0.16|2.36|+3 min|

Our broader 10-trail matched-filter suite (including `yr mod 4 = 3` plates `AN18564` and `AN16713`) recovers **10/10** on-plate trails at **SNR 101 to 2,157** (`Delta ln L = +5,108` to `+2,326,895`, `dt = -3` to `+3 min`) with **0/2** detections on wrong-year mosaic control `AN19280`.

**Swapped POSS-II-N plates & Year-2000 cross-check:** For Fields **786**, **571**, and **857**, `usnob.plates` lists `SN03799` (1991, 75m), `SN07797` (1999, 80m), and `SN06717` (1996, 60m), whereas `bycd.all` lists Year-2000 replacements `PN07956` (60m), `PN07951` (75m), and `PN07952` (67m). Live `usnob.data` stellar mean epochs (`1999.98` and `1999.89`), STScI/ESO DSS2-IR headers, and blind Gaia DR3 proper-motion fits (Field 786: `1999.56 +/- 0.48 yr` across 3 cutouts / 307 stars, independently cross-checked by single-cutout linear WCS `1998.73 +/- 1.70 yr`, `+4.5 sigma` from 1991.10; Field 571: `2000.08 +/- 0.33 yr`; IR color slopes `-0.59` to `-0.65`) confirm Fields 786 and 571. Applying each replacement plate's true exposure (`60, 75, 67 min`) aligns all **7 Year-2000 Palomar placeholder plates (`SN07951-61`)** within **0.5 to 3.5 minutes** of **Erich Hixson's independent asteroid timings** ([`where-the-day-is-lost/placeholders.csv`](https://skydex.org/poss2-plate-dates-and-times), `2026-12-28`).

## Caveats & Remaining 7,910 Plates

- **Provisional (15):** Eleven UKST `xn` plates lack public STScI UT records; `AN15061` retains its upstream 4h UKST logbook error; equatorial Field `857` (`Dec = -0.27 deg`) defaults to southern `SERC-I` `AN10955` in `usnob.data` and DSS2-IR; and inherited POSS-I pair `947` (`se0774`/`so0774`) has a 1-day conflict between Hill's block rule (`1954-01-03`) and Caltech log vol. 2 p. 41 / plate `945` (`1954-01-04`).
- **Inherited POSS-I (16):** Credited to Donal Hill (`10.5281/zenodo.23549537`) and prior POSS-I blue audits (`poss1-blue-plate-timestamp-audit`, `asteroid-timing-of-disputed-clocks`); all 8 blue `so` rows use separate blue-plate midpoints (`VizieR VI/25` start `+ E_so/2`, offset `-36.6` to `+34.4 min` from red `se`).
- **Clean 7,910 plates:** Listed in `passed_7910_plates.csv` (`0/7,910` impossible); they store exposure start UT plus `Uniform(-26.3, +26.3 min)` 4-decimal `julianEp` quantization jitter (`std = 15.38 min` vs theoretical `15.18 min` across 3,099 UKST/POSS-II plates).
