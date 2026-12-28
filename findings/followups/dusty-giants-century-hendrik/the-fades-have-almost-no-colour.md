---
parent: dusty-giants-century-hendrik
id: the-fades-have-almost-no-colour
title: "Three giants that fade: blue and red light fade almost equally, so fine dust does not work, and two of the stars are back"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Fine dust dims Gaia's blue light 1.4 to 1.6 times more than red. For these giants it is only 1.05, 1.08 and 1.2. So the grains are large, or thick clouds cover a part of the star. Two stars are bright again; the third faded deeply in June 2026."
reproduce:
  command: cd findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour && sh fetch.sh && python3 slope.py && python3 now.py
  files:
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/slope.py
      label: "Colour of the fades, controls, dust laws"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/slope.txt
      label: "Output of slope.py"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/now.py
      label: "WISE and ASAS-SN against Gaia; present state"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/now.txt
      label: "Output of now.py"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep.py
      label: "Reads Gaia visits from the bulk files"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/quad.py
      label: "Sky cell of a Gaia number"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/asget.py
      label: "Reads ASAS-SN light curves"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ctl.csv
      label: "List of the pulsating giants"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/f_Gbp.txt
      label: "Gaia BP filter"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/f_G.txt
      label: "Gaia G filter"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/f_Grp.txt
      label: "Gaia RP filter"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep/4497703053893461120.csv
      label: "Gaia visits, ASAS J181416+1409.5"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep/5876060893578968576.csv
      label: "Gaia visits, Gaia19fru"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep/371336584580064256.csv
      label: "Gaia visits, ASASSN-V J010336.71+395614.3"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep/J1814.neo
      label: "WISE, ASAS J181416+1409.5"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep/g19fru.neo
      label: "WISE, Gaia19fru"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/ep/J0103.neo
      label: "WISE, ASASSN-V J010336.71+395614.3"
    - path: findings/followups/dusty-giants-century-hendrik/code/the-fades-have-almost-no-colour/fetch.sh
      label: "Downloads"
  data_inputs: "Gaia DR4 epoch photometry (ESA, bulk files); Gaia DR3 list of long-period variables; NEOWISE (IRSA); ASAS-SN V and g; Gaia filter curves (SVO)"
plot:
  mode: scatter
  x_label: "Fading in RP, 0.8 microns (mag)"
  y_label: "Fading in BP, 0.6 microns (mag)"
  series:
    - label: "ASAS J181416+1409.5"
      color: "#dc2626"
      style: points
      points:
        - [-0.016, 0.0]
        - [0.022, 0.086]
        - [0.0, 0.034]
        - [-0.009, -0.013]
        - [0.003, 0.004]
        - [-0.002, -0.041]
        - [0.012, -0.035]
        - [0.096, 0.064]
        - [0.079, 0.004]
        - [0.111, 0.052]
        - [0.138, 0.217]
        - [0.16, 0.247]
        - [0.088, 0.171]
        - [0.105, 0.208]
        - [0.078, 0.205]
        - [0.074, 0.191]
        - [0.066, 0.167]
        - [0.281, 0.161]
        - [0.095, 0.243]
        - [0.085, 0.257]
        - [0.09, 0.248]
        - [0.105, 0.263]
        - [0.118, 0.212]
        - [0.138, 0.252]
        - [0.213, 0.374]
        - [0.232, 0.389]
        - [0.232, 0.355]
        - [0.216, 0.363]
        - [0.25, 0.433]
        - [0.193, 0.248]
        - [0.239, 0.414]
        - [0.242, 0.35]
        - [0.294, 0.444]
        - [0.344, 0.405]
        - [0.442, 0.539]
        - [0.421, 0.467]
        - [0.499, 0.527]
        - [0.508, 0.533]
        - [0.683, 0.739]
        - [0.707, 0.738]
        - [0.821, 0.896]
        - [0.821, 0.924]
        - [0.861, 0.907]
        - [0.89, 0.954]
    - label: "Gaia19fru"
      color: "#2563eb"
      style: points
      points:
        - [-0.063, -0.01]
        - [0.019, 0.004]
        - [-0.018, -0.042]
        - [0.011, -0.021]
        - [-0.007, -0.029]
        - [-0.011, -0.056]
        - [-0.039, 0.032]
        - [-0.003, -0.006]
        - [-0.054, 0.001]
        - [0.07, 0.106]
        - [0.107, 0.138]
        - [0.137, 0.168]
        - [0.066, 0.084]
        - [0.127, 0.153]
        - [0.095, 0.114]
        - [0.09, 0.105]
        - [0.09, 0.102]
        - [0.012, 0.108]
        - [0.089, 0.11]
        - [0.078, 0.08]
        - [0.039, 0.031]
        - [0.126, 0.19]
        - [0.058, 0.09]
        - [0.137, 0.172]
        - [-0.013, 0.081]
        - [0.072, 0.094]
        - [-0.009, -0.009]
        - [0.003, -0.001]
        - [0.018, 0.032]
        - [0.021, 0.026]
        - [0.016, 0.029]
        - [0.101, 0.14]
        - [0.013, 0.028]
        - [0.125, 0.156]
        - [0.092, 0.237]
        - [0.145, 0.205]
        - [0.158, 0.292]
        - [0.203, 0.268]
        - [0.156, 0.213]
        - [0.281, 0.364]
        - [0.353, 0.465]
        - [0.415, 0.486]
        - [0.571, 0.898]
        - [0.571, 0.896]
        - [0.571, 0.892]
        - [0.702, 0.919]
        - [0.754, 1.105]
        - [0.914, 1.089]
        - [1.16, 1.388]
        - [1.169, 1.396]
        - [1.141, 1.39]
    - label: "ASASSN-V J010336.71+395614.3"
      color: "#16a34a"
      style: points
      points:
        - [0.573, 0.604]
        - [0.622, 0.679]
        - [0.596, 0.644]
        - [0.797, 0.853]
        - [1.116, 1.2]
        - [1.246, 1.324]
        - [1.206, 1.294]
        - [0.492, 0.569]
        - [0.622, 0.714]
        - [0.604, 0.71]
        - [0.153, 0.198]
        - [0.155, 0.183]
        - [0.144, 0.194]
        - [0.152, 0.197]
        - [0.13, 0.174]
        - [0.025, 0.037]
        - [0.052, 0.071]
        - [0.028, 0.042]
        - [0.028, 0.041]
        - [-0.029, -0.031]
        - [-0.012, -0.004]
        - [0.024, 0.041]
        - [0.022, 0.037]
        - [0.015, 0.023]
        - [0.05, 0.065]
        - [-0.018, -0.017]
        - [0.053, 0.057]
        - [-0.014, -0.021]
        - [0.0, 0.0]
        - [-0.025, -0.025]
        - [-0.01, -0.007]
        - [0.091, 0.076]
        - [0.183, 0.191]
        - [0.475, 0.55]
        - [0.721, 0.803]
        - [0.653, 0.738]
        - [0.141, 0.132]
        - [0.141, 0.137]
        - [0.523, 0.594]
        - [0.27, 0.315]
    - label: "Interstellar dust (1.63)"
      color: "#6b7280"
      style: line
      points:
        - [0, 0]
        - [1, 1.63]
    - label: "Same fade in both colours (1.0)"
      color: "#111827"
      style: line
      points:
        - [0, 0]
        - [1.3, 1.3]
evidence:
  - label: "BP fade / RP fade, ASAS J181416+1409.5"
    value: "1.05 +- 0.04"
  - label: "BP fade / RP fade, Gaia19fru"
    value: "1.27 +- 0.07 (all visits), 1.19 +- 0.06 (the fade)"
  - label: "BP fade / RP fade, ASASSN-V J010336.71+395614.3"
    value: "1.08 +- 0.01"
  - label: "Expected for fine dust"
    value: "1.63 interstellar, 1.41 fine soot"
  - label: "State at the end of 2026"
    value: "ASAS J181416 and Gaia19fru bright; ASASSN-V J010336 had g = 14.07 on 27 June 2026"
---

The entry finds old fades of three giants on Harvard plates. It says that dust fits best, and asks for infrared data and for the present state. I measured the colour of the fades around 2019 with Gaia DR4. I also added WISE (infrared) and ASAS-SN (up to December 2026).

## Findings

**The fades have almost no colour.** Gaia measures blue (BP) and red (RP) light in the same visit. Fine dust dims BP much more than RP. I computed the expected ratio with the real Gaia filters:

| | BP fade divided by RP fade |
|---|---|
| Normal interstellar dust (R = 3.1) | 1.63 |
| Interstellar dust with larger grains (R = 5.5) | 1.45 |
| Fine soot (dimming goes with 1 / wavelength) | 1.41 |
| **Gaia19fru, all visits** | **1.27 +- 0.07** |
| **Gaia19fru, only the fade after August 2018** | **1.19 +- 0.06** |
| **ASASSN-V J010336.71+395614.3** | **1.08 +- 0.01** |
| **ASAS J181416+1409.5** | **1.05 +- 0.04** |

So fine dust alone does not work for any of the three. Dust is still possible, but in one of these forms:

- large grains, about as large as the wavelength of the light or larger (roughly half a micron and more), or
- thick clouds that hide a part of the star completely, or
- fine dust plus blue light that is scattered around the cloud and fills in the loss.

For ASASSN-V J010336.71+395614.3 the entry already says that the dimming is nearly the same in all colours. This confirms it with a second instrument: ASAS-SN V changes by 1.04 +- 0.01 times the change in Gaia G.

**The infrared light fades too.** At 3.4 microns, fine soot would dim the star by only about 0.15 mag for each magnitude in visible light, and interstellar dust even less.

| Star | Fade at 3.4 microns per mag of visible fade | At 4.6 microns |
|---|---|---|
| Gaia19fru (against ASAS-SN g) | 0.42 +- 0.04 | 0.19 +- 0.03 |
| ASASSN-V J010336.71+395614.3 (against V) | 0.25 +- 0.02 | 0.11 +- 0.02 |

This also needs large grains or thick clouds. The fade is weaker at 4.6 microns because warm dust adds light there, and this light does not fade. The entry found the warm dust of Gaia19fru at 12 microns. ASAS J181416+1409.5 is too bright for WISE.

**The present state.** Brightness in ASAS-SN g (20-day medians):

| Star | Before | Faintest | End of 2026 |
|---|---|---|---|
| Gaia19fru | 13.7 (2018) | 15.30 (February 2021) | 13.66 (October 2026), back to normal |
| ASAS J181416+1409.5 | 12.5 (2018, already fading) | 13.18 (April 2020) | 11.5, brighter than in all earlier g data |
| ASASSN-V J010336.71+395614.3 | 12.8 (2018) | **14.07 (27 June 2026)** | 13.2, still faint |

So the fade of ASAS J181416+1409.5 took about nine years from start to end (2016 to 2025). This is about as long as its fade of 1933 to 1941 on the plates. The fade of Gaia19fru took about seven years (2018 to 2025), with a small one again in early 2026.

## Controls

- **Pulsating giants.** A giant that pulsates gets cooler when it is faint, and this has a strong colour. I measured 40 long-period variables from the Gaia list in the same way. The median ratio is 1.72. Of the 26 that are not redder than the three stars here (BP - RP below 3), 25 have 1.30 or more. The one exception (1.08) has fades of 4 mag, so it is probably also a star that is hidden by dust.
- **Very red giants** (BP - RP above 3) can have low ratios without dust, down to 1.02. The three stars here are bluer: 0.9, 1.7 and 2.7. ASAS J181416+1409.5 is closest to this limit.
- **A known dust fade.** The carbon star 2MASS J05575213-6527148 lost 1.9 mag at the start of its fade in 2017, with a ratio of 0.96 +- 0.16. Another Skydex entry finds soot there. So fades without colour do occur in stars that make their own dust.

## Limits

- The method cannot tell large grains from thick clouds. It also cannot tell if the dust comes from the star itself or from a companion with a disk.
- Gaia DR4 ends in January 2020. It saw only the first part of the fades of ASAS J181416+1409.5 (0.9 mag) and Gaia19fru (1.3 mag). The colour near the faintest point is unknown.
- The dust laws are computed for simple spectra (black bodies with dust). Two different star temperatures give the same ratios within 0.03.
- ASAS-SN has large pixels. Neighbour stars can make the fades of Gaia19fru look smaller than they are.
- In the fits against WISE, the infrared light of Gaia19fru seems to react later than the visible light. One straight line is only a rough description.

## Next steps

- Gaia19fru and ASAS J181416+1409.5 are bright now. A spectrum taken now shows the star itself, not the faint phase that the entry asks for. It can tell if Gaia19fru is a carbon star or an R Coronae Borealis star.
- ASASSN-V J010336.71+395614.3 is the best target for a spectrum in a faint phase. It has faded several times since 2015, and it is still faint.
- Measure the polarisation in the next fade. Scattered light would show up there.
