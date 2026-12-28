# PLAN: second calculation of the lens probabilities of Karp and others (2512.04275)
Written 2026-12-27 before LENS_PROBABILITY was read (prog/look0.py masks it). Known beforehand from the paper: sum 2165;
74 values of 1; 1311 above 0.9; 2142 for the 3671 with zBG > 1.3 zFG and theta_E > 0.1 arcsec.

## Model
- theta_E = 4 pi (sigma/c)^2 Dls/Ds, Planck18, sigma = VDISP, 250 km/s where missing. Check against EINSTEIN_RAD.
- S_obs = AMP1 + AMP2 (10^-17 erg/s/cm2).
- Luminosity function: Drake 2013 Table 4, [OII], observed (not dust corrected) L*, dagger rows at 0.53 and 1.64; linear
  interpolation in z of log phi*, log L*, alpha (alternative: linear L*, or S*); outside 0.35..1.64: hold or extrapolate.
- Fiber: 0.75 arcsec radius on the lens. Blur: Gaussian, FWHM 1.1 (alternative from MEAN_PSF_TO_FIBER_SPECFLUX).
- Source: exponential disk, half-light radius 0.35 (alternatives: Gaussian, de Vaucouleurs, sigma = 0.35).
- F(b) = light of the lensed source through blur and fiber. b = place in the source plane, 0..3 arcsec.
- f(b): (T) F / total light of the source; (R) F / unlensed light through the fiber at the SAME b (a pure magnification);
  (C) F / unlensed light through the fiber at b = 0.
- weight: (J1) b/f * phi_dex(S/f), the literal Eq. 8 with the phi of Eq. 7; (J0) b * phi_dex(S/f), which is the same as
  b/f * phi_linear(S/f), Bolton 2004 (B4) with psi per linear flux.
- pL = int_0^thetaE / int_0^3.
Grid: {T,R,C} x {J1,J0} first, then the small choices for the best one.

## Tests with a known answer, before the comparison
K1 point source, no blur: F(b) equals the analytic SIS formula within 1%.
K2 no lens: total light through a huge fiber = 1 within 0.5%; F agrees with a brute-force pixel picture within 1%.
K3 invented sky: throw sources at random on the source plane with brightness from the Schechter function, lens them with F(b),
   keep those whose fiber flux is in a narrow bin, count the share with b < theta_E. The right recipe has to give this share
   within its counting error (goal: error of 0.01 or less) for at least four settings. Says which of J0/J1, T/R/C is right.

## Comparison with the list
For every variant: correlation, median difference, half of the 16-84% range of the difference, largest differences, sum,
number above 0.9, sum in the 3671.
"Reproduces the list" = correlation > 0.995, |median| < 0.01, half-range < 0.02 and sum within 1% (22) of the list's.
If more than one passes, all are named. If none passes: the closest one, and "not reproduced".

## Expectations (guesses)
- Literal reading (T, J1) will come closest, half-range 0.02..0.05 because the recorded seeing is not in the list.
- J1 with a per-dex phi counts 1/f once too often. It favors sources far outside the ring, where f is small, so J0 gives a
  higher total, perhaps +5 to +20%.
- If f was formed as R, the loss of light at the fiber's edge is missing, and faint outside sources count far too much.
- phi* cannot matter (cancels). alpha matters little, L* more.
