"""
Published literature universal-relation baselines and fair training-set refits for:
  1. I_bar(Lambda2): Yagi & Yunes (2013, 2017) 5-param log-log polynomials
  2. Lambda3(Lambda2): Yagi (2014) 5-param log-log polynomial
  3. C(Lambda2): Maselli et al. (2013) & Yagi & Yunes (2017) log-polynomials
  4. f_b(C) & f_b(Lambda2): Lattimer & Prakash (2001) & refitted log-polynomials
"""

from __future__ import annotations
import numpy as np


def eval_log_poly(x: np.ndarray, coeffs: list[float] | np.ndarray, exp_out: bool = True) -> np.ndarray:
    lx = np.log(np.asarray(x, dtype=np.float64))
    val = np.zeros_like(lx)
    for k, c in enumerate(coeffs):
        val = val + c * (lx ** k)
    return np.exp(val) if exp_out else val


def fit_log_poly(x: np.ndarray, y: np.ndarray, deg: int = 4, log_y: bool = True) -> np.ndarray:
    """Least-squares polynomial in ln(x) predicting ln(y) (if log_y) or y (minimizing relative error)."""
    lx = np.log(np.asarray(x, dtype=np.float64))
    y = np.asarray(y, dtype=np.float64)
    V = np.vstack([lx**k for k in range(deg + 1)]).T
    if log_y:
        coeffs, *_ = np.linalg.lstsq(V, np.log(y), rcond=None)
    else:
        # Weight by 1/y so least squares directly minimizes RMS relative error!
        w = 1.0 / y
        coeffs, *_ = np.linalg.lstsq(V * w[:, None], y * w, rcond=None)
    return coeffs


# Published Yagi & Yunes (2013) Science 341, 365 / PRD 88, 023009: ln(I_bar) = sum a_k (ln Lambda2)^k
YY2013_I_L2 = [1.47, 0.0817, 0.0149, 2.87e-4, -3.64e-5]

# Published Yagi & Yunes (2017) Phys. Rep. 681, 1: updated 5-param I-Love fit
YY2017_I_L2 = [1.496, 0.05951, 0.02238, -6.953e-4, 8.345e-6]

# Published Yagi (2014) PRD 89, 043011 Table I (NS): ln(Lambda3) = sum a_k (ln Lambda2)^k
YAGI2014_L3_L2_NS = [-1.15, 1.18, 2.51e-2, -1.31e-3, 2.52e-5]

# Published Maselli et al. (2013) PRD 88, 023007: C = a0 + a1 ln(Lambda2) + a2 (ln Lambda2)^2
MASELLI2013_C_L2 = [0.371, -0.0391, 0.001056]

# Published Yagi & Yunes (2017) Phys. Rep. 681, 1: C = a0 + a1 ln(Lambda2) + a2 (ln Lambda2)^2
YY2017_C_L2 = [0.360, -0.0355, 0.000705]


def lattimer_prakash_fb_of_C(C: np.ndarray) -> np.ndarray:
    """Lattimer & Prakash (2001) ApJ 550, 426: f_b = (M_b - M)/M = 0.6 C / (1 - 0.5 C)."""
    C = np.asarray(C, dtype=np.float64)
    return 0.6 * C / (1.0 - 0.5 * C)


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray, n_params: int) -> dict[str, float]:
    """Compute RMS relative error (%), Max relative error (%), Median relative error (%), and BIC on relative residuals."""
    y_true = np.asarray(y_true, dtype=np.float64)
    y_pred = np.asarray(y_pred, dtype=np.float64)
    rel = np.abs(y_pred - y_true) / np.abs(y_true)
    n = len(rel)
    rms = float(np.sqrt(np.mean(rel**2)))
    # Gaussian BIC on relative residuals: n * ln(MSE_rel) + k * ln(n)
    bic = float(n * np.log(max(rms**2, 1e-30)) + n_params * np.log(n))
    return {
        "rms_pct": rms * 100.0,
        "med_pct": float(np.median(rel) * 100.0),
        "p95_pct": float(np.percentile(rel, 95) * 100.0),
        "max_pct": float(np.max(rel) * 100.0),
        "n_params": int(n_params),
        "bic": bic,
    }
