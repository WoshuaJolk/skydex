---
id: pulsating-stars-with-companions
name: "SB 796 and V1397 Cygni: two pulsating stars whose orbits Gaia sees on the sky and ASAS-SN sees in the pulses"
batch_count: 2
short_description: "Gaia and ASAS-SN independently detected the orbits of RR Lyrae star SB 796 and a Cepheid, on the sky and in the pulses"
claim: "Gaia sees the RR Lyrae star SB 796 circle an unseen companion of about 0.7 solar masses on the sky, and ASAS-SN independently detects the same orbit in its pulses, which come early and late over a range of 22 minutes about every 2,400 days. For the Cepheid V1397 Cygni ASAS-SN independently confirms Gaia's 967-day orbit in the same way."
claim_type: confirmation
kind: Pulsating stars with companions
uat:
  - RR Lyrae variable stars
  - Astrometric binary stars
  - Cepheid variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/pulsating-stars-with-companions/figure.webp"
  figure_caption: "Left: where Gaia saw the two stars around their centres of mass (crosses), averaged over 150 and 110 days, with parallax and steady motion taken off. Right: how late their pulses arrived, with steady period and slow period change taken off. Top: one orbit, fitted to positions and pulses together. Bottom: the orbit comes from the sky alone, its size too. Bars are 1 standard error."
coords:
  ra_deg: 30.62122
  dec_deg: -40.37393
  epoch_mjd: null
identifiers:
  - "SB 796"
  - "ASASSN-V J020229.07-402226.1"
  - "Gaia DR4 4958223672295639040"
  - "Gaia DR3 4958223672295639040"
  - "TIC 111267670"
  - "2MASS J02022906-4022261"
  - "AllWISE J020229.08-402226.1"
  - "V1397 Cyg"
  - "Gaia DR4 1981006115714214912"
  - "Gaia DR3 1981006115714214912"
  - "TIC 384084342"
  - "TYC 3616-1891-1"
  - "2MASS J21493552+5223429"
  - "AllWISE J214935.51+522342.8"
summary_rows:
  - label: SB 796, pulses
    value: "2,417 ± 15 d"
    dim: "ASAS-SN, TESS, SuperWASP and Catalina, 2005 to 2026, no Gaia data; the error assumes that the pulse period itself changes slowly and steadily"
  - label: SB 796, both together
    value: "2,410 ± 18 d"
    dim: "Size 682 ± 21 light-seconds from the pulses, 660 ± 62 from the sky"
  - label: SB 796, companion
    value: "about 0.7 Msun"
    dim: "0.6 to 0.9, for an assumed 0.65 Msun pulsator"
  - label: V1397 Cyg, pulses
    value: "1,001 ± 115 light-seconds"
    dim: "ASAS-SN; the 967-day sky orbit gives 925 to 936"
  - label: V1397 Cyg, velocities
    value: "25.0 ± 0.9 km/s"
    dim: "Gaia's spectrometer; the sky orbit gives 23 to 24"
reproduce:
  command: "python3 findings/code/pulsating-stars-with-companions/verify.py"
  files:
    - path: findings/code/pulsating-stars-with-companions/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/pulsating-stars-with-companions/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/pulsating-stars-with-companions/orbit_tools.py
      label: "The same fits with numpy and scipy, for the figure"
    - path: findings/code/pulsating-stars-with-companions/pulse_times_sb796.csv
      label: "SB 796: 70 pulse timings, 2005 to 2026"
    - path: findings/code/pulsating-stars-with-companions/pulse_times_v1397cyg.csv
      label: "V1397 Cyg: 35 pulse timings from ASAS-SN"
    - path: findings/code/pulsating-stars-with-companions/sky_positions_sb796.csv
      label: "SB 796: single positions from Gaia DR4"
    - path: findings/code/pulsating-stars-with-companions/sky_positions_v1397cyg.csv
      label: "V1397 Cyg: single positions from Gaia DR4"
    - path: findings/code/pulsating-stars-with-companions/velocities_v1397cyg.csv
      label: "V1397 Cyg: 14 velocities from Gaia DR4"
    - path: findings/code/pulsating-stars-with-companions/gaia_dr4_values.csv
      label: "Orbits and parallaxes in the Gaia DR4 catalogue"
    - path: findings/code/pulsating-stars-with-companions/comparison_stars.csv
      label: "The same test on 26 other RR Lyrae stars"
    - path: findings/code/pulsating-stars-with-companions/time_pulses.py
      label: "From the public light curves to the pulse timings"
    - path: findings/code/pulsating-stars-with-companions/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/pulsating-stars-with-companions/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 orbits, single positions, light curves and velocities (ESA archive); ASAS-SN Sky Patrol V3; TESS sectors 3, 30, 97 and 104 (MAST); SuperWASP first public release (NASA Exoplanet Archive); Catalina Surveys DR2"
credit:
  observed_by: "ESA Gaia; ASAS-SN; NASA TESS; SuperWASP; Catalina Surveys"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves and positions"
  found_by: "Orbits on the sky: Gaia DR4. Type and high velocity of SB 796: Gomel et al. 2019 (arXiv:1810.09501). Orbits in the pulses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; ASAS-SN; TESS; SuperWASP; Catalina"
  release: "Gaia DR4; ASAS-SN Sky Patrol V3; TESS sectors 3, 30, 97, 104; SuperWASP DR1; Catalina Surveys DR2"
  usage_rules: "Public data. Cite ESA/Gaia/DPAC, ASAS-SN (Shappee et al. 2014, Kochanek et al. 2017), NASA/MIT/TESS and MAST, SuperWASP (Butters et al. 2010) with the NASA Exoplanet Archive, and the Catalina Surveys (Drake et al. 2009)"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv", "Gaia DR4 tables", "VizieR (CfA)", "VSX (copy in VizieR)", "SIMBAD (SB 796 only)", "Skydex"]
  result: "Known: both orbits and the pulsation types are in the Gaia DR4 catalogue. SB 796 has one paper of its own (arXiv:1810.09501), which names no companion, and the Gaia DR4 paper on RR Lyrae stars (arXiv:2612.03525) shows it in figure C.1 among the stars that Gaia flags as non-single: velocity residuals without a clear trend, and neither an orbit nor pulse timing. The VSX copy still lists it as a contact binary of 0.5317 days, twice the pulse period. Full-text search finds V1397 Cyg only in a 2014 paper on metal content. A full-text search by Gaia number finds SB 796 only in that Gaia paper and V1397 Cyg nowhere. No timing of either star found, and neither is on Skydex. Related entries: rr-lyrae-companions-068-mode, binary-evolution-pulsators-gaia-dr4. SIMBAD was not checked for V1397 Cyg. Full log: findings/code/pulsating-stars-with-companions/searches.json."
reported_to: "not yet"
---

## Plain-language summary

SB 796 is an old halo star of the Milky Way that swells and shrinks every 6.4 hours, and for twenty years its pulses have reached us now early, now late, over a range of 22 minutes. The star circles an unseen companion: Gaia sees that orbit on the sky, other telescopes in the pulses, and the two agree.

## Introduction

Few RR Lyrae stars have a confirmed companion: the Gaia DR4 paper on them counts only TU UMa as confirmed by spectra, adds three velocity orbits and lists SB 796 as non-single (Clementini et al. 2026, arXiv:2612.03525). The usual hint is early and late pulses, as in 87 candidates toward the Galactic bulge (Hajdu et al. 2015, 2021; arXiv:1502.01318, arXiv:2105.03750). But pulses can also drift by themselves: for KIC 2831097, a fast halo star like SB 796, velocities ruled the orbit out (Poretti et al. 2025, arXiv:2509.20473). The nearest relative is IY Lyr, whose companion shows in pulses, velocities and Gaia's proper motions (Li et al. 2026, arXiv:2605.05708).

## Methods

We timed the pulses in public light curves and fitted orbits without any Gaia data; separately we fitted Gaia's single positions. As a control, 26 other RR Lyrae stars were timed with ASAS-SN.

## Results

| Star | RA, Dec (deg) | Pulse | Orbit on the sky (Gaia DR4) | Orbit in the pulses | Size from the pulses (light-seconds) | Size from the sky (light-seconds) |
|---|---|---|---|---|---|---|
| SB 796 | 30.62122, -40.37393 | 0.26585 d, RR Lyrae (type c) | 2,010 ± 188 d | 2,417 ± 15 d (ASAS-SN, TESS, SuperWASP, Catalina) | 682 ± 21 | 660 ± 62 |
| V1397 Cyg | 327.39800, +52.39522 | 4.6386 d, Cepheid | 967 ± 5 d | same period assumed (ASAS-SN) | 1,001 ± 115 | 925 to 936 |

Size is the orbit's half-length along our line of sight; for SB 796 with one orbit for both.

**SB 796.** A steady pulse with a slow period change fails (χ² 1,082 for 59 timings); Gaia's orbit, moved within its errors, gives 81. ASAS-SN alone finds 2,366 ± 32 days. Gaia's single positions, over 0.8 of a turn, allow the longer period too (our fit: 2,259 ± 282 days), and one orbit of 2,410 ± 18 days fits both. Of the 26 other stars only V2369 Cyg comes near this orbit. If the pulsator has 0.65 solar masses, the companion has about 0.7 (0.6 to 0.9): most likely a white dwarf or a faint dwarf star.

**V1397 Cygni.** With Gaia's orbit χ² falls from 105 to 29 for 35 ASAS-SN timings. Gaia's velocities, from a second instrument on the same satellite, agree: 25.0 ± 0.9 km/s, where the sky orbit gives 23 to 24. The companion, 3.9 to 6.1 solar masses in Gaia's catalogue, is probably an ordinary B star.

## Discussion

Both orbits are Gaia's; new are the pulse delays confirming them. Gomel et al. (2019, arXiv:1810.09501) found the type and high velocity of SB 796 and saw its period vary by about 3 millionths of a day, naming no companion; the orbit alone swings it by up to 6 millionths.

Limits: alone, the pulses of SB 796 prefer a more eccentric orbit (0.45 to 0.57, depending on the data used) than the sky (0.28 ± 0.07), and a larger one (703 ± 22 against 586 ± 60 light-seconds). Joining 2005–2010 to today also needs a slow period change. The companion's mass rests on that assumed for the pulsator; Gaia's catalogue takes 2.1, too much for an RR Lyrae star.

A few precise spectra, spread over the pulse, would settle it: Gomel et al. measured 248.7 ± 0.1 km/s around January 2018. With the orbit, SB 796 should recede 10 to 12 km/s more slowly in January 2027 and 7 to 9 in August 2027; without a companion, equally fast.
