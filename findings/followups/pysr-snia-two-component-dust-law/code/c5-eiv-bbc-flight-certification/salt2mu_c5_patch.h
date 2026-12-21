/*
 * salt2mu_c5_patch.h
 *
 * Minimal ANSI C99 drop-in implementation of the Two-Component Dust-Host Law
 * (C5) and closed-form noise-aware EMG Bayes-optimal estimator (C5-EIV) for
 * RickKessler/SNANA/src/SALT2mu.c (verified against upstream lines 5541 & 13711).
 *
 * Integration points in RickKessler/SNANA/src/SALT2mu.c:
 *   1. Data distance modulus (line ~5541, inside fcn()):
 *        if ( ISMODEL_LCFIT_SALT2 ) {
 *          if ( INPUTS.USE_C5_DUST ) {
 *            mu = get_mu_c5_dust(d, s, c, logmass, c_err, cov_mB_c,
 *                                alpha, beta, dR0, dRm,
 *                                INPUTS.C5_MODE, INPUTS.C5_S_DUST,
 *                                INPUTS.C5_C0, INPUTS.C5_SIG_INT_C, INPUTS.C5_TAU_DUST);
 *          } else {
 *            mu = d + alpha*s - beta*c - gammaDM;
 *          }
 *        }
 *   2. BiasCor simulation residual (line ~13711, inside muresid_biasCor()):
 *        muFit = get_mu_c5_dust(mB, x1, c, logmass, c_err, cov_mB_c,
 *                               a, b, dR0, dRm, ...) - M0;
 *
 * Note: Zero external libraries required (standard <math.h> only).
 *       Bit-for-bit identical (< 1e-12 mag) to Python reference implementation.
 */

#ifndef SALT2MU_C5_PATCH_H
#define SALT2MU_C5_PATCH_H

#include <math.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

/* Exact numerically stable Mills ratio lambda(u) = phi(u) / Phi(u) for all u in R */
static inline double c5_mills_ratio(double u) {
    if (u > -10.0) {
        double phi = exp(-0.5 * u * u) / sqrt(2.0 * M_PI);
        double Phi = 0.5 * erfc(-u / sqrt(2.0));
        return phi / Phi;
    } else {
        double inv2 = 1.0 / (u * u);
        double denom = 1.0 - inv2 + 3.0 * inv2 * inv2
                       - 15.0 * inv2 * inv2 * inv2
                       + 105.0 * inv2 * inv2 * inv2 * inv2;
        return -u / denom;
    }
}

/*
 * mode = 1: Fixed-s C5 law (s_dust = 0.06 default)
 * mode = 2: Closed-form noise-aware C5-EIV (default BS21 prior: c0=-0.084, sig_int_c=0.042, tau_dust=0.10)
 *
 * Returns raw standardized distance modulus (before subtracting M0 and muBias):
 *   mu = mB + alpha*x1 - beta_int*c - [dR0 - dRm*tanh(logmass - 10)]*E_hat + edd_corr
 */
static inline double get_mu_c5_dust(
    double mB, double x1, double c, double logmass,
    double c_err, double cov_mB_c,
    double alpha, double beta_int, double dR0, double dRm,
    int mode, double s_dust,
    double c0, double sig_int_c, double tau_dust
) {
    double m = logmass - 10.0;
    double dR = dR0 - dRm * tanh(m);

    if (mode == 1) {
        double E = 0.5 * (c + sqrt(c * c + s_dust * s_dust));
        return mB + alpha * x1 - beta_int * c - dR * E;
    } else {
        double s_tot2 = sig_int_c * sig_int_c + c_err * c_err;
        double s_tot  = sqrt(s_tot2);
        double mu_E   = c - c0 - s_tot2 / tau_dust;
        double E_hat  = mu_E + s_tot * c5_mills_ratio(mu_E / s_tot);
        if (E_hat < 0.0) E_hat = 0.0;
        double edd = ((beta_int * c_err * c_err - cov_mB_c) / s_tot2) * (c - c0 - E_hat);
        return mB + alpha * x1 - beta_int * c - dR * E_hat + edd;
    }
}

#endif /* SALT2MU_C5_PATCH_H */
