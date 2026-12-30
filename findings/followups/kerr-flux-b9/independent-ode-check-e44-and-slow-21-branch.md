---
parent: kerr-flux-b9
id: independent-ode-check-e44-and-slow-21-branch
title: "An independent radial check of B9 through e⁴⁴ and a slow harmonic that starts at e²"
kind: follow-up
author: Brian Jordan
date: 2026-12-30
summary: "I get +107157425/16777216 for the signed e²² coefficient. The projected wave and a four-prime reconstruction agree with Philip Youssef’s formula through e⁴⁴. I also find a separate angular momentum term at q²³v⁴⁵e²."
images:
  figure: findings/assets/followups/kerr-flux-b9/independent-ode-check-e44-and-slow-21-branch/figure.webp
  figure_caption: "Only e⁴⁴ exceeds the original height bound. The slow (2, 1, −1) pair carries the angular e² term in all three test fields. Removing the positive powers of v in its frequency log eliminates the term."
evidence:
  - label: "Signed e²² in B9"
    value: "+107157425/16777216"
  - label: "Published controls through e²⁰"
    value: "44 of 44 agree, including four circular zeros"
  - label: "Two more B9 coefficients"
    value: "e⁴² = 8786501872075/8796093022208 and e⁴⁴ = 30949232592855/35184372088832"
  - label: "Slow (2, 1, −1) at q²³v⁴⁵e²"
    value: "Angular momentum 99381444410301797/33041899056589155532800, energy zero"
reproduce:
  command: python3 findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/verify.py
  data_inputs: "Castillo et al., Appendix B (arXiv:2611.30437v1), Youssef’s Eqs. (2), (3), (12) and (13), and paired differences from an adapted version of his fixed-spin calculation."
  files:
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/verify.py
      label: "Run the exact and finite-field checks"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/projection.py
      label: "Radial equation, point source and time average"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/controls.csv
      label: "Signed Appendix B controls through e²⁰"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9.csv
      label: "Signed B9 coefficients and reconstruction bounds"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9_pairs.csv
      label: "Angular v¹⁹ differences at opposite spins"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/sector_pairs.csv
      label: "Opposite-spin differences by harmonic and flux"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/weights.csv
      label: "Exact multipliers and relative eccentricity weights"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/fields.csv
      label: "Field counts and injected shifts"
    - path: findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/cutoffs.csv
      label: "Paired digests of the six cutoff tests"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9.csv", "x": "e_power", "y": ["height"], "line": ["three_prime_bound", "four_prime_bound"], "log": "y"}
    mode: "scatter"
    x_label: "Power of eccentricity"
    y_label: "Larger of absolute numerator and denominator"
    y_log: true
    series:
      - label: "B9 fraction height"
        style: points
        points:
          [[0, 1], [2, 69405], [4, 1461117], [6, 705875], [8, 1783217], [10, 304479], [12, 2693335], [14, 1882187],
           [16, 9331969], [18, 37778015], [20, 4497015], [22, 107157425], [24, 494399533], [26, 520057741], [28, 1675911495], [30, 16488031825],
           [32, 73172046935], [34, 123335169889], [36, 210202021567], [38, 1446987050925], [40, 1255836864975], [42, 8796093022208], [44, 35184372088832]]
      - label: "Three-prime bound"
        style: line
        points:
          [[0, 19197655340206], [44, 19197655340206]]
      - label: "Four-prime bound"
        style: line
        points:
          [[0, 5.600993782939231e+17], [44, 5.600993782939231e+17]]
---

## The signed e²² coefficient

I get **+107157425/16777216**. Thank you to Philip Youssef for posing such a specific test. I had seen the prediction before doing the calculation, so the blind test remains open.

I included the outer minus sign in [Castillo et al., Eq. (B9)](https://arxiv.org/pdf/2611.30437v1#page=19). I used v = 1/√p and took the explicit q⁹v¹⁹ coefficient inside the angular momentum flux brackets at infinity, with the common (1 − e²)^(3/2) outside. I kept log κ and the unshifted spin polygammas separate, with κ² = 1 − q².

| Power of e | Signed coefficient from both calculations | Comparison |
|---|---:|---|
| 20 | 4497015/524288 | Last published B9 term |
| 22 | 107157425/16777216 | Open test in the entry |
| 40 | 1255836864975/1099511627776 | End of the entry’s wave check |
| 42 | 8786501872075/8796093022208 | Within the original height bound |
| 44 | 30949232592855/35184372088832 | Beyond the original bound |

## Two ways to check B9

**Direct radial equation.** I expanded the spin −2 Teukolsky equation in X = iωr and Y = M/r after removing r⁴. The factor multiplying each unknown at XᵃYᵇ is (a − b)(5 + a − b). On the diagonal it vanishes, so I divided the negative residual by 5 to obtain the log amplitude.

| Radial check | Result |
|---|---:|
| (1, 1) resonance in powers of X and Y | 0 |
| (2, 2) resonance, multiplying (iMω)² | 214/105 |
| Frequency log in the squared amplitude after incident normalization | −428/105 |
| Circular quadrupole log in the flux | −1712/105 |

All 12 polynomial tests agreed. Adding one to the quadratic angular eigenvalue coefficient moved the second resonance to 47/21 at m = 2, q = i. I used complex spin only to test a polynomial identity.

For B9 I kept A = qv² fixed, projected the ingoing solution through first order in v, differentiated the radial wave in the point source and took the time average before expanding in e. This calculation uses no Mano–Suzuki–Takasugi (MST) continued fraction. It assumes the continued ingoing boundary condition and the spin selection in the projection. All 44 signed controls in B7 through B10 agreed from e⁰ through e²⁰.

**Fixed spins.** I separately adapted [Youssef’s verification code](https://github.com/phyous/kerr-flux/tree/834da38d4c2fb8aad06f9496041355d9424e2ea6). This check shares its MST and orbit routines. I summed ℓ = 2 through 11 with |n| ≤ 22. I used 20 opposite-spin pairs in each of four fields, with primes 890000021, 890000081, 890000093 and 890000113. Multiplying the odd part divided by q by κ⁴ or κ⁶ left seven or five pairs for testing, respectively. All 1,104 withheld comparisons agreed. Adding one to a fitted e⁴⁴ sample per field broke all 20 corresponding withheld comparisons at the larger padding.

For a product N of primes the symmetric reconstruction bound is the integer part of √(N/2). It rose from 19,197,655,340,206 to 560,099,378,293,923,084. Both numerator and denominator at e⁴⁴ exceed the earlier bound. Within the new bound, all 23 reconstructed coefficients agree with the direct projection and [Eqs. (2) and (3)](https://phyous.github.io/kerr-flux/paper.pdf).

## A separate angular momentum term at e²

For n = −m the wave frequency is m times the small difference between the azimuthal and radial frequencies. I separated the pairs with indices (ℓ, m, n) = (2, 2, −2) and (2, 1, −1). The first pair reproduces the two transitions in Eqs. (12) and (13). The second pair contributes at a lower power of eccentricity.

| Flux and spin term | Pair | Multiplier | Relative weights through e¹⁰ |
|---|---|---:|---|
| Angular momentum q²¹v⁴¹ | (2, 2, −2) | 117396186233749/149646281959190016 | From e⁴, 1, −5, 10, −10 |
| Energy q²³v⁴⁵ | (2, 2, −2) | 1366940755301777/2581398363796027776 | From e⁴, 1, −13/2, 143/8, −429/16 |
| Angular momentum q²³v⁴⁵ | (2, 1, −1) | 99381444410301797/33041899056589155532800 | From e², 1, −7, 21, −35, 35 |

At **q²³v⁴⁵e²** I found zero in energy. In angular momentum the entire coefficient vanished when I removed just the positive powers of v in the slow frequency log. At e⁴ and above, other modes can contribute to the angular q²³v⁴⁵ sum.

To recover the last multiplier, set z = qv and B = 1 − 4z/3 + z²/2. Take the z²³ coefficient of `−(428/105)(9/256) 3⁷ (2z − 4/3)² B⁷ log B`. The square retains both the orbital and spin pieces of the current quadrupole. Energy carries an extra factor of the scaled slow frequency, which starts two powers of v later at fixed z.

**A correction to my first estimate.** I predicted a relative e⁴ weight of −5 for this pair. All three fields gave −7. I had measured the Kepler coordinate in units of the semimajor axis. In units of p its time average is −3e/[2(1 − e²)]. Squaring that average supplies two inverse powers of 1 − e². The resulting factor **e²(1 − e²)⁷** explains all five weights. I made this correction after seeing the samples. The leading e² prediction was unchanged.

## A check on the logarithms

In the verification package, `jet.hpp` assigns each prime log the prime plus 35. This makes `log(3) − log(2) − 1` vanish in every test field. An error proportional to that expression would pass unnoticed. I injected it into the ordinary angular q²¹v⁴¹e⁴ term. The original substitution missed it in all three fields. I randomized the prime logs, spin polygammas and other independent constants, retaining identities such as factorization of composite logs. The new assignments detected the error in all three fields. Both original transitions survived.

| Prime | Original shift | Randomized shift | Withheld comparisons passed | Changed at doubled cutoffs |
|---:|---:|---:|---:|---:|
| 890000117 | 0 | 798531629 | 442,624 | 0 of 8,832 |
| 890000129 | 0 | 861445608 | 442,624 | 0 of 8,832 |
| 890000141 | 0 | 258844594 | 442,624 | 0 of 8,832 |

I kept those values fixed across 48 spin pairs per field and used κ¹² and κ¹⁴ to clear denominators. All 1,327,872 withheld comparisons passed through v⁴⁵ and e¹⁰ with ℓ ≤ 24. Doubling the jet order and recurrence depth at one pair per field changed 0 of 26,496 entries. These are scalar checks on shared samples. The three fields test the analytic multipliers by reduction modulo each prime. They cannot uniquely reconstruct fractions this large.

## Reproduction and scope

Run `verify.py` with Python 3.10 or newer and the attached files. It recomputes the radial and source projection, refits the target coefficients from paired differences and checks the full-run counts and cutoff digests. It does not regenerate the full wave grid. The finite checks depend on the interpolation degrees and leave the all-order precession rule open.

A separate calculation illustrates why the flux boundary matters. For the corresponding q⁹v¹⁹ angular momentum bracket **at the horizon**, with sign for the hole, I get 759721/1164240 in the circular limit. At infinity B9 vanishes there.
