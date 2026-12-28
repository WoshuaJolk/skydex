---
parent: binary-evolution-pulsators-gaia-dr4
id: harvard-plates-century-of-periods
title: "Harvard plates: both stars had periods 3.5 seconds longer around 1910, and the fall since was uneven"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Both pulsation periods are about 3.5 seconds shorter now than around 1910, but neither fell at a steady rate. Three ordinary RR Lyrae stars changed by 1 to 4 seconds the other way, so this does not show that the two stars are shrinking."
evidence:
  - label: Around 1910, against 2018-2026
    value: "V1047 Cas 3.5 s longer, V0739 Pup 3.4 to 3.5 s longer"
  - label: Around 1940
    value: "2.1 to 2.4 s and 2.1 to 2.3 s longer"
  - label: Around 1980 (V1047 Cas) and 1985 (V0739 Pup)
    value: "1.2 to 1.4 s and 0.9 to 1.2 s longer"
  - label: If the rate since 2018 had always held
    value: "12 and 14 s longer around 1910"
  - label: Data
    value: "4,361 and 1,526 Harvard plate magnitudes (DASCH, 1890-1990), ASAS-3, ASAS-SN"
plot:
  mode: scatter
  x_label: Year
  y_label: Period, seconds longer than in 2018-2026
  y_ref: 0
  series:
    - label: V1047 Cas
      color: '#257de0'
      style: points
      points:
        - [1904.1, 3.67]
        - [1916.6, 3.21]
        - [1926.7, 3.31]
        - [1934.7, 2.87]
        - [1942.6, 1.80]
        - [1949.1, 1.70]
        - [1974.2, 1.76]
        - [1985.4, 1.51]
        - [2017.0, 0.25]
        - [2020.8, 0.33]
        - [2024.7, -0.18]
    - label: V0739 Pup
      color: '#f47230'
      style: points
      points:
        - [1903.3, 3.53]
        - [1916.8, 3.32]
        - [1926.6, 1.77]
        - [1933.9, 1.99]
        - [1942.1, 2.75]
        - [1948.7, 2.31]
        - [1985.5, 1.14]
        - [2005.3, 0.00]
        - [2017.5, -0.20]
        - [2020.6, 0.18]
        - [2024.5, -0.25]
    - label: T Sex, for comparison
      color: '#00b894'
      style: points
      points:
        - [1904.8, -6.60]
        - [1916.4, -5.28]
        - [1926.3, -5.45]
        - [1934.2, -5.70]
        - [1941.8, -2.49]
        - [1949.4, -4.29]
        - [1974.9, -2.57]
        - [1985.0, -1.58]
        - [2016.7, -3.26]
        - [2020.3, 0.53]
        - [2024.7, -0.47]
images:
  figure: findings/followups/binary-evolution-pulsators-gaia-dr4/assets/harvard-plates-century-of-periods/figure.webp
  figure_caption: "Pulsation period against year, in seconds longer than the mean of 2018-2026. Pale bars: one period fitted to a whole block of plate years. Black lines: the rates Joshua Wolk measured for 2018-2026, carried back."
reproduce:
  command: "cd findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/ && uv run --with numpy,pandas python periods.py"
  files:
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/README.md
      label: Cuts, times, method, the four analyses
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/periods.py
      label: Measures every number of the page (about two minutes)
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/periods_output.txt
      label: Its output
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/plates_v1047cas.csv
      label: V1047 Cas on Harvard plates
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/plates_v0739pup.csv
      label: V0739 Pup on Harvard plates
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/plates_tsex.csv
      label: T Sex on Harvard plates
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/plates_sxuma.csv
      label: SX UMa on Harvard plates
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/plates_tvboo.csv
      label: TV Boo on Harvard plates
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/asassn_v1047cas.csv
      label: V1047 Cas, ASAS-SN
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/asassn_v0739pup.csv
      label: V0739 Pup, ASAS-SN
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/asassn_tsex.csv
      label: T Sex, ASAS-SN
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/asas3_v0739pup.csv
      label: V0739 Pup, ASAS-3
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/periods.json
      label: Numbers for the figure
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/harvard-plates-century-of-periods/make_figure.py
      label: Draws the figure
  data_inputs: "DASCH DR7 light curves (Harvard plates), ASAS-SN Sky Patrol V3 (release 85548276addd484b), ASAS-3"
---

## Findings
Cătălin's entry asks whether the pulsation periods are getting shorter, as they should if the stars are shrinking toward the white-dwarf stage. Joshua Wolk's follow-up found both shortening by about 0.1 s a year since 2018, but V0739 Pup's period of 2005 did not fit that rate, and Wolk warned against reading it back over decades. We measured both periods on the Harvard photographic plates.

**Both periods were about 3.5 s longer around 1910.**

| Years | V1047 Cas | V0739 Pup |
| --- | --- | --- |
| Plates, 1890 to 1922 | 3.5 s longer | 3.4 to 3.5 s longer |
| Plates, 1922 to 1954 | 2.1 to 2.4 s longer | 2.1 to 2.3 s longer |
| Plates, 1964 or 1972 to 1990 | 1.2 to 1.4 s longer | 0.9 to 1.2 s longer |
| ASAS-3, 2000 to 2009 | no data | the same, ± 0.05 s |
| ASAS-SN, 2018 to 2026 | 0.334402 d | 0.3357155 d |

Ranges span our four analyses of the same plates, including other settings we tried. ASAS-3 and ASAS-SN are automatic sky surveys.

**The fall was uneven.** V1047 Cas was 3.3 ± 0.2 s above today's period in 1922-1930 and 1.8 ± 0.1 s in 1938-1946; from then to 1991 it changed by about half a second or less. V0739 Pup shows no net change between 2000-2009 and 2018-2026. Had the rate since 2018 always held, the periods around 1910 would have been 12 and 14 s longer.

**Changes of this size are not unusual.** Between about 1911 and 1980, in the same plate collection, the periods of three catalogued first-overtone RR Lyrae stars grew: T Sex by about 4 s, SX UMa by about 2 s, TV Boo by about 1 s. Our two stars lost 2.1 to 2.6 s. In the cluster omega Centauri the periods of such stars often change irregularly (Jurcsik et al. 2001), and for most RR Lyrae stars tested there the rates of the last century do not predict today's period (Tim Swanson's [Skydex entry](https://skydex.org/omega-cen-rr-lyrae-century-period-changes-dr4)).

So our result neither shows nor excludes that the stars are shrinking.

## Ruled out
| Could it be | Result |
| --- | --- |
| A date error common to all plates | The three comparison stars changed the other way |
| A chance peak | Chi-square gains of 147 to 669 (V1047 Cas) and 52 to 288 (V0739 Pup); the best of 300 shuffled copies of any block gives 44 |
| A few bad plates | Even and odd plate numbers agree within 0.25 s in every block |
| A distant third star that pulls the pair | A round orbit would need about 50 solar masses or more |

## Limits
- Each value is a mean over a block of years; this page does not join the blocks into one continuous count of pulses.
- V0739 Pup after 1954 rests on 130 plates; its error is 0.3 to 0.5 s, depending on the method, and up to a few percent of resampled copies put it at or below today's period. The uneven fall does not rest on this value.
- Only three comparison stars, chosen before we looked. T Sex and SX UMa failed our advance test, a plate period of 1954-1990 within 1 s of the catalogue period; all three agree within 1 s with Hipparcos periods of 1991.

## Already known
The oldest periods we found are 0.33440 d from 1999 for V1047 Cas (Wils et al. 2006) and 0.335717 d for V0739 Pup in the ASAS catalogue of variable stars (Pojmanski 2003), from the same survey as our row for 2000 to 2009. Wolk measured those ASAS-3 data before us; our period agrees. On 28 December 2026 we found no plate-era period of either star in Skydex, GitHub, ADS full texts, arXiv, VizieR, copies of 22 public result archives or our index of Zenodo. SIMBAD did not answer.

Measured by Haden Wasserbaech, working with Claude AI agents; one of the four analyses was not told the result. Data: Digital Access to a Sky Century @ Harvard (DASCH), partially supported by NSF grants AST-0407380, AST-0909073 and AST-1313370 (Grindlay et al. 2012); ASAS-SN Sky Patrol V3 (Shappee et al., in prep.; Kochanek et al. 2017; Shappee et al. 2014), supported by the Gordon and Betty Moore Foundation, the Alfred P. Sloan Foundation and NSF grant AST-2407205; ASAS (Pojmanski 1997, 2002, 2003); GCVS, Hipparcos (ESA 1997) and Wils et al. 2006 through VizieR, CDS, Strasbourg.
