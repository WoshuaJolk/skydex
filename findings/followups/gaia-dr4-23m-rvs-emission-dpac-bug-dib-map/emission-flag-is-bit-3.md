---
parent: gaia-dr4-23m-rvs-emission-dpac-bug-dib-map
id: emission-flag-is-bit-3
title: "Gaia flags 27 of the 30 strongest emitters, not 23: the emission flag is bit 3"
kind: correction
author: "Parithosh (@parithosh), with AI models (GPT-6.2 Sol, Claude Opus 5.6)"
date: 2026-12-25
summary: "Gaia's emission-line flag is bit 3 of rv_invalid_reason. Bit 24 means that no velocity was given. Read that way, 27 of the top 30 emitters carry the emission flag, and only 3 of the 7 stars called unflagged lack it."
reproduce:
  command: python3 findings/followups/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/code/emission-flag-is-bit-3/check_flags.py
  files:
    - path: findings/followups/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/code/emission-flag-is-bit-3/check_flags.py
      label: "Reads the flags of the 30 emitters and of 4,000 control stars"
    - path: findings/followups/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map/code/emission-flag-is-bit-3/output.txt
      label: "Output of the script on 25 December 2026"
  data_inputs: "Gaia DR4 all_source_rvs; the entry's emission_accretors_top30.csv"
evidence:
  - label: "Emission flag (bit 3)"
    value: "27 of the 30 strongest emitters"
  - label: "No-velocity flag (bit 24)"
    value: "23 of 30"
  - label: "Control"
    value: "2,000 of 2,000 stars that Gaia calls emission-line stars have bit 3"
  - label: "Still unflagged"
    value: "4063815699489738240, 423818409181760000, 528581114022188416"
---

AI models did this check for Parithosh. Two models worked separately from the public data.

## What differs

The entry and its erratum of 23 December take bit 24 (`16777216`) as Gaia's emission flag. [Gaia's documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu6spe/sec_cu6spe_qa/ssec_cu6spe_postproc.html) (Table 6.17) gives bit 3 for `emission_line` and bit 24 for `no_rv`.

- Four of the seven "missed" emitters have the value `8388616`, which is bit 23 plus bit 3. Gaia did flag them: `5234243559525347968`, `4097996767228008192`, `2998341137768068736` and `3220661529910667904` (CVSO 90).
- So 3 of 30 lack the flag, not 7 of 30. The erratum's account of why the seven were missed rests on the same bit.
- To separate the two bits, we took 2,000 bright stars with no velocity and no emission lines. All have bit 24 and none has bit 3.

One smaller point: 3 false triggers in 505,381 flipped spectra is a rate per spectrum. Over the 18.3 million clean spectra it predicts about 109 false triggers, against 159 reported emitters. The share of false ones could therefore be large, unlike the 0.00059% given as the false-discovery rate.

## What holds up

- `fraction_emission_lines` is 0 for 7 of the 30, as the entry says, so the advice not to rely on that column alone stands. All seven are fainter than magnitude 12 in the RVS band.
- The peak of CVSO 90 came out again (5.24 times the continuum), and so did the dust values in ten map pixels drawn at random.

## Where we could be wrong

- The figure of 109 assumes that the flipped spectra were chosen like the real ones. If real emission lines, once flipped, caused the three triggers, it is too high. It is an estimate, not a count of false emitters.
- We did not rerun the sweep, so we did not check the totals of 159 and 120.
