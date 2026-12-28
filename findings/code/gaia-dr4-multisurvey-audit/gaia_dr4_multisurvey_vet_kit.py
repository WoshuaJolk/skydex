#!/usr/bin/env python3
"""
gaia_dr4_multisurvey_vet_kit.py
================================
Standalone, pure Python 3 standard-library diagnostic screening toolkit
implementing five operational false-positive checks across Gaia DR4, TESS,
ZTF DR24, and NEOWISE:

  1. Pillar 1: Gaia DR4 Same-Transit G vs. BP/RP Photometric Consistency Screen
     Supports both legacy pre-screened raw_status_u64 and native ESA Gaia DR4
     12-element phot_ccd_proc_flags ([0]=SM, [1..9]=AF1..AF9, [10]=BP, [11]=RP)
     plus 2-element xp_ccd_info_flags ([0]=BP, [1]=RP) across three explicit
     DPAC flag regimes (xp_only_legacy, hardware_clean_keep_bit7, and
     strict_all_dpac_zero) so DPAC 5-MAD Bit 7 (128) does not silently censor
     real eclipses, outbursts, or pulsations. Enforces exact transit_id matching
     (never falling back across transits when transit_id is present; falling
     back to <= 0.002 d ONLY when transit_id is absent and a unique G transit
     matches), holds unmatched or null-G transits (HOLD_NO_G), and supports
     color-dependent Equation (1) with ESA Gaia DR4 v3.5 Vega zeropoints plus
     explicit UNASSESSABLE_COLOR_BLIND reporting.

  2. Pillar 2: TESS Same-FFI Common-Mode, WCS Pointing, 7x7 Shift+Amplitude
     Forward Model, Negative-Flux & 60-90 arcsec (2.86-4.29 px) Wing Screen
     Checks QUALITY flags, significantly negative sky-subtracted flux,
     native FFI WCS shifts (> 0.50 px), same-FFI multi-star control coincidence
     (validating FFI_FILE/sector provenance and excluding target self-matches),
     reproducible 7x7 quiet-template sub-pixel shift+amplitude forward modeling
     (fit_tess_7x7_shift_amplitude), and Gaia DR4 neighbor crowding out to
     90 arcsec (G+1 comparable wings and brighter-or-equal rivals) plus
     difference-image centroid attribution (> 0.75 px).

  3. Pillar 3: Gaia DR4 Asymmetric Silent-Zero IPD / all_source_astrometry Join
     Detects non-AGIS / NSS-superseded gaia_source rows (via astrometry_origin,
     non_single_star > 0, or NULL ruwe) where ipd_frac_multi_peak is hard-zeroed
     to integer 0, verifies source_id parity on the joined all_source_astrometry
     row, and fails closed when joined diagnostics are absent.

  4. Pillar 4: Gaia DR4 RVS Disambiguated 64-bit Bitmask & Bit 54 Coupling Guard
     Explicitly separates the three distinct RVS Bit 20 masks:
       - rvs_epoch_parameters_single.radial_velocity_status Bit 20 (isAmbiguous)
       - all_source_rvs.rv_invalid_reason Bit 20 (template_mismatch)
       - rvs_transit_description.ccd_status Bit 20 (isSaturatedSamples)
     Enforces same-row joint (Bit 20 == 1) & (rv_validity_flag == True) &
     (rv_invalid_reason == 0) auditing, full bitwise rv_invalid_reason checks
     (catching composite masks like 2050 = 2048 | 2 or 514, never relying on
     exact == 2048 equality), strict Boolean and uint64 parsing, finite RV
     validation, effective max_source_bit20_fraction thresholding, and Bit 54
     (hasAstrometricMotionCorrected, 0.146 km s^-1 mas^-1) potential coupling
     scale stratification.

  5. Pillar 5: Cross-Survey Photometric Hygiene
     (a) Sign-consistent intra-TESS amplitude check vs. cross-survey QLP/TIC
         zero-point offsets,
     (b) ZTF DR24 exposure-level INFOBITS < 33554432 & catflags == 0 (preserving
         benign low bits), MAGZPRMS <= 0.10, CCD edge >= 50 px, explicit
         quadrature robust-z reporting, >= 10 same-CCD field-star peers, and
         2D spatial extinction plane regression with leave-one-out (LOO)
         cross-validation calibration (calibrate_ztf_2d_spatial_plane_loo),
     (c) NEOWISE single-exposure frame hygiene (qual_frame > 0 & qi_fact > 0 &
         saa_sep > 0 & moon_masked in {'00', '0'}).

Author: Nicolas Boutin (https://orcid.org/0009-0002-2181-3556)
Minimum Python Version: 3.10+
License: MIT
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

__version__ = "1.2.0"

# Official ESA Gaia DR4 v3.5 passband Vega & AB zeropoints (2026-12-18 release)
GAIA_DR4_V35_ZP_VEGA_G: float = 25.6273
GAIA_DR4_V35_ZP_VEGA_BP: float = 25.3373
GAIA_DR4_V35_ZP_VEGA_RP: float = 24.7747
GAIA_DR4_V35_ZP_VEGA_BP_MINUS_RP: float = GAIA_DR4_V35_ZP_VEGA_BP - GAIA_DR4_V35_ZP_VEGA_RP  # 0.5626 mag
GAIA_DR4_V35_ZP_AB_G: float = 25.7189
GAIA_DR4_V35_ZP_AB_BP: float = 25.3230
GAIA_DR4_V35_ZP_AB_RP: float = 25.1277

# Exact ESA Gaia DR4 EpochPhotometry bitmasks
# phot_ccd_proc_flags length 12: [0]=SM, [1..9]=AF1..AF9 (G), [10]=BP, [11]=RP
# xp_ccd_info_flags length 2: [0]=BP, [1]=RP
GAIA_PHOT_AF_HW_REJECT_MASK: int = 362       # bits 1, 3, 5, 6, 8
GAIA_PHOT_XP_HW_REJECT_MASK: int = 8554      # bits 1, 3, 5, 6, 8, 13 (preserves Bit 7 = 128)
GAIA_PHOT_CCD_BIT6_PREFILTER_MASK: int = 1 << 6   # 64
GAIA_PHOT_CCD_BIT7_5MAD_OUTLIER_MASK: int = 1 << 7  # 128
GAIA_PHOT_CCD_BIT12_LOW_SAMPLES_MASK: int = 1 << 12  # 4096
GAIA_TRANSIT_ACQ_BIT12_MASK: int = 1 << 12   # 4096

ALLOWED_DPAC_FLAG_REGIMES = frozenset(
    ("xp_only_legacy", "hardware_clean_keep_bit7", "strict_all_dpac_zero")
)

# Exact 64-bit integer bitmasks (Python arbitrary-precision int)
GAIA_RVS_STATUS_BIT20_IS_AMBIGUOUS: int = 1 << 20        # 1048576
GAIA_RVS_INVALID_BIT20_TEMPLATE_MISMATCH: int = 1 << 20  # 1048576
GAIA_RVS_CCD_BIT20_IS_SATURATED_SAMPLES: int = 1 << 20   # 1048576
GAIA_RVS_EPOCH_INVALID_BIT11: int = 1 << 11              # 2048
GAIA_RVS_STATUS_BIT54_ASTROMETRIC_CORRECTED: int = 1 << 54  # 18014398509481984
GAIA_RVS_BIT54_COUPLING_KMS_PER_MAS: float = 0.146

ZTF_DR24_BAD_INFOBITS_MIN: int = 1 << 25    # 33554432 (ZTF DR24 Sec 9a/9b)
ZTF_DR24_INFOBIT26_BAD_PHOT: int = 1 << 26  # 67108864
TESS_PIXEL_SCALE_ARCSEC: float = 21.0
MAX_U64: int = (1 << 64) - 1


def lossless_id(value: Any, *, allow_label: bool = False) -> str:
    """
    Validate and return a lossless decimal string for 64-bit catalog IDs.
    Rejects booleans, floats (which may already have lost precision above 2^53),
    scientific notation, negative integers, None, and empty strings unless
    allow_label=True is explicitly requested for non-catalog synthetic labels.
    """
    if value is None or isinstance(value, bool):
        raise ValueError(f"Invalid catalog identifier: {value!r}")
    if isinstance(value, float):
        raise ValueError(
            f"Floating-point identifier {value!r} rejected (unsafe above 2^53); pass int or decimal str"
        )
    if isinstance(value, int):
        if value < 0:
            raise ValueError(f"Negative catalog identifier rejected: {value!r}")
        return str(value)
    s = str(value).strip()
    if not s:
        raise ValueError("Empty catalog identifier rejected")
    if s.isdigit():
        return s
    if allow_label:
        return s
    raise ValueError(f"Non-decimal catalog identifier rejected: {value!r}")


def _finite(val: Any) -> Optional[float]:
    """Convert numeric value to finite float, rejecting booleans and overflows."""
    if val is None or isinstance(val, bool) or val == "":
        return None
    try:
        f = float(val)
    except (TypeError, ValueError, OverflowError):
        return None
    return f if math.isfinite(f) else None


def _parse_u64_strict(val: Any) -> Optional[int]:
    """
    Parse an unsigned 64-bit integer bitmask strictly (fail-closed).
    Returns None when val is missing/None; raises ValueError on bool, float,
    negative integer, >2^64-1, or malformed string.
    """
    if val is None:
        return None
    if isinstance(val, bool) or isinstance(val, float):
        raise ValueError(f"Invalid bitmask type ({type(val).__name__}): {val!r}")
    if isinstance(val, int):
        out = val
    else:
        s = str(val).strip()
        if not s:
            return None
        out = int(s, 0)
    if out < 0 or out > MAX_U64:
        raise ValueError(f"Bitmask out of uint64 range [0, 2^64-1]: {out}")
    return out


def _parse_bool_strict(val: Any) -> Optional[bool]:
    """Parse boolean flag strictly without Python bool('False') == True hazard."""
    if val is None:
        return None
    if isinstance(val, bool):
        return val
    if isinstance(val, int) and val in (0, 1):
        return bool(val)
    if isinstance(val, str):
        low = val.strip().lower()
        if low in ("true", "1", "t", "yes"):
            return True
        if low in ("false", "0", "f", "no"):
            return False
    raise ValueError(f"Invalid boolean flag value: {val!r}")


def _angular_sep_arcsec(
    ra1_deg: float, dec1_deg: float, ra2_deg: float, dec2_deg: float
) -> float:
    """Spherical haversine separation in arcsec (0/360 RA wrap safe; validates Dec)."""
    vals = (_finite(ra1_deg), _finite(dec1_deg), _finite(ra2_deg), _finite(dec2_deg))
    if any(v is None for v in vals):
        raise ValueError("Non-finite spherical coordinates passed to _angular_sep_arcsec")
    ra1, dec1, ra2, dec2 = vals  # type: ignore[misc]
    if not (-90.0 <= dec1 <= 90.0 and -90.0 <= dec2 <= 90.0):
        raise ValueError(f"Declination out of [-90, 90] deg: dec1={dec1}, dec2={dec2}")
    r1 = math.radians(ra1 % 360.0)
    d1 = math.radians(dec1)
    r2 = math.radians(ra2 % 360.0)
    d2 = math.radians(dec2)
    dra = r2 - r1
    ddec = d2 - d1
    a = (
        math.sin(0.5 * ddec) ** 2
        + math.cos(d1) * math.cos(d2) * math.sin(0.5 * dra) ** 2
    )
    a = min(1.0, max(0.0, a))
    return math.degrees(2.0 * math.asin(math.sqrt(a))) * 3600.0


def _solve_linear_system(a_mat: Sequence[Sequence[float]], b_vec: Sequence[float]) -> Optional[List[float]]:
    """Pure-stdlib Gaussian elimination with partial pivoting for small dense systems."""
    n = len(b_vec)
    if n == 0 or len(a_mat) != n:
        return None
    aug = [[float(a_mat[i][j]) for j in range(n)] + [float(b_vec[i])] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[piv][col]) < 1e-14:
            return None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= pv
        for r in range(n):
            if r == col:
                continue
            fac = aug[r][col]
            if fac != 0.0:
                for j in range(col, n + 1):
                    aug[r][j] -= fac * aug[col][j]
    sol = [aug[i][n] for i in range(n)]
    if not all(math.isfinite(x) for x in sol):
        return None
    return sol


def _invert_small_matrix(a_mat: Sequence[Sequence[float]]) -> Optional[List[List[float]]]:
    """Pure-stdlib matrix inverse via Gauss-Jordan elimination for small covariance blocks."""
    n = len(a_mat)
    if n == 0:
        return None
    aug = [
        [float(a_mat[i][j]) for j in range(n)] + [1.0 if i == j else 0.0 for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[piv][col]) < 1e-14:
            return None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(2 * n):
            aug[col][j] /= pv
        for r in range(n):
            if r == col:
                continue
            fac = aug[r][col]
            if fac != 0.0:
                for j in range(2 * n):
                    aug[r][j] -= fac * aug[col][j]
    inv = [[aug[i][n + j] for j in range(n)] for i in range(n)]
    if not all(math.isfinite(x) for row in inv for x in row):
        return None
    return inv


def estimate_band_flux_fraction_from_color(
    bp_rp_mag: float,
    band_label: str = "BP",
    zp_bp_minus_rp: float = GAIA_DR4_V35_ZP_VEGA_BP_MINUS_RP,
) -> float:
    """
    Operational estimator f_band = I_band / (I_BP + I_RP) from quiescent Gaia
    Vega color BP - RP using official ESA Gaia DR4 v3.5 zeropoints:
      I_BP / I_RP = 10^(-0.4 * ((BP - RP) - (ZP_BP - ZP_RP)))
    with ZP_BP - ZP_RP = 25.3373 - 24.7747 = 0.5626 mag.
    """
    br = _finite(bp_rp_mag)
    dzp = _finite(zp_bp_minus_rp)
    if br is None or dzp is None:
        raise ValueError("Non-finite bp_rp_mag or zeropoint difference")
    bl = band_label.strip().upper()
    if bl not in ("BP", "RP"):
        raise ValueError(f"band_label must be 'BP' or 'RP', got {band_label!r}")
    expo = -0.4 * (br - dzp)
    if expo > 50.0:
        f_bp = 1.0
    elif expo < -50.0:
        f_bp = 0.0
    else:
        ratio = 10.0 ** expo
        f_bp = ratio / (1.0 + ratio)
    return float(f_bp if bl == "BP" else (1.0 - f_bp))


def predict_delta_g_from_band(delta_band_mag: float, band_flux_fraction_of_g: float) -> float:
    """
    Color-dependent broadband flux-conservation prediction (Equation 1):
      delta_G_pred = -2.5 * log10(1 + f_band * (10^(-0.4 * delta_band_mag) - 1))
    where f_band in (0, 1] is the quiescent BP or RP share of total G-band flux.
    Under official ESA Gaia DR4 v3.5 passbands, Equation (1) is strictly
    conservative on achromatic shifts, broadband hot flares (10,000 K), and
    broadband cool interlopers (3,000 K); narrowband band-edge perturbations
    (e.g., 950 nm far-red tail) can yield 0.605-0.828x of delta_G_pred, still
    >2.4x above the 0.25 * |delta_G_pred| confirmation floor.
    """
    f_b = _finite(band_flux_fraction_of_g)
    db = _finite(delta_band_mag)
    if f_b is None or db is None or not (0.0 < f_b <= 1.0):
        raise ValueError("Invalid inputs for predict_delta_g_from_band")
    ratio = 1.0 + f_b * (10.0 ** (-0.4 * db) - 1.0)
    if ratio <= 0.0:
        return float("inf")
    return -2.5 * math.log10(ratio)


def classify_gaia_dr4_epoch_flags(
    transit_acq_flags: Any,
    phot_ccd_proc_flags: Optional[Sequence[Any]],
    xp_ccd_info_flags: Optional[Sequence[Any]],
    band_label: str = "BP",
    regime: str = "hardware_clean_keep_bit7",
    min_clean_af_ccds: int = 5,
) -> Dict[str, Any]:
    """
    Decode native ESA Gaia DR4 EpochPhotometry flag words cleanly using the
    exact DR4 array layout:
      - phot_ccd_proc_flags (length 12): [0]=SM, [1..9]=AF1..AF9 (G), [10]=BP, [11]=RP
      - xp_ccd_info_flags   (length 2):  [0]=BP, [1]=RP
      - transit_acq_flags:  Bit 12 (4096) hardware acquisition rejection

    Supports three explicit regimes for BP/RP:
      - 'xp_only_legacy': masks xp_ccd_info_flags & 8554 and acq Bit 12 only
      - 'hardware_clean_keep_bit7': masks phot_ccd_proc_flags[10/11] & 8554,
        xp_ccd_info_flags & 8554, and acq Bit 12 while PRESERVING Bit 7 (128)
        so real eclipses/outbursts/pulsations are not censored
      - 'strict_all_dpac_zero': hardware_clean_keep_bit7 PLUS Bit 7 == 0
    """
    if regime not in ALLOWED_DPAC_FLAG_REGIMES:
        raise ValueError(f"Unsupported regime {regime!r}; expected one of {sorted(ALLOWED_DPAC_FLAG_REGIMES)}")
    bl = band_label.strip().upper()
    if bl not in ("G", "BP", "RP"):
        raise ValueError(f"band_label must be G, BP, or RP; got {band_label!r}")
    acq_u = _parse_u64_strict(transit_acq_flags)
    if acq_u is None:
        raise ValueError("transit_acq_flags is required when using native DR4 flag arrays")
    acq_b12 = bool(acq_u & GAIA_TRANSIT_ACQ_BIT12_MASK)

    if bl == "G":
        if phot_ccd_proc_flags is None or len(phot_ccd_proc_flags) < 10:
            raise ValueError("phot_ccd_proc_flags must have >= 10 elements for G-band AF1..AF9")
        af_clean = 0
        for x in phot_ccd_proc_flags[1:10]:
            xu = _parse_u64_strict(x)
            if xu is not None and (xu & GAIA_PHOT_AF_HW_REJECT_MASK) == 0:
                af_clean += 1
        ok = (af_clean >= min_clean_af_ccds) and (not acq_b12)
        return {
            "band": "G",
            "regime": regime,
            "pass_regime": ok,
            "af_clean_count": af_clean,
            "acq_bit12": acq_b12,
            "bit6_prefilter_reject": False,
            "bit7_5mad_outlier": False,
            "ccd_bit12_low_samples": False,
            "effective_status_u64": 0 if ok else ((GAIA_TRANSIT_ACQ_BIT12_MASK if acq_b12 else 0) | (0 if af_clean >= min_clean_af_ccds else GAIA_PHOT_CCD_BIT6_PREFILTER_MASK)),
        }

    cidx = 10 if bl == "BP" else 11
    xidx = 0 if bl == "BP" else 1
    if phot_ccd_proc_flags is None or len(phot_ccd_proc_flags) <= cidx:
        raise ValueError(f"phot_ccd_proc_flags must have 12 elements ([10]=BP, [11]=RP); got len={0 if phot_ccd_proc_flags is None else len(phot_ccd_proc_flags)}")
    if xp_ccd_info_flags is None or len(xp_ccd_info_flags) <= xidx:
        raise ValueError(f"xp_ccd_info_flags must have 2 elements ([0]=BP, [1]=RP); got len={0 if xp_ccd_info_flags is None else len(xp_ccd_info_flags)}")

    ccd_v = _parse_u64_strict(phot_ccd_proc_flags[cidx]) or 0
    xp_v = _parse_u64_strict(xp_ccd_info_flags[xidx]) or 0
    bit6 = bool(ccd_v & GAIA_PHOT_CCD_BIT6_PREFILTER_MASK)
    bit7 = bool(ccd_v & GAIA_PHOT_CCD_BIT7_5MAD_OUTLIER_MASK)
    ccd_b12 = bool(ccd_v & GAIA_PHOT_CCD_BIT12_LOW_SAMPLES_MASK)
    hw_bad = bool(ccd_v & GAIA_PHOT_XP_HW_REJECT_MASK) or bool(xp_v & GAIA_PHOT_XP_HW_REJECT_MASK) or acq_b12
    xp_bad = bool(xp_v & GAIA_PHOT_XP_HW_REJECT_MASK) or acq_b12

    if regime == "xp_only_legacy":
        ok = not xp_bad
        eff = (xp_v & GAIA_PHOT_XP_HW_REJECT_MASK) | (GAIA_TRANSIT_ACQ_BIT12_MASK if acq_b12 else 0)
    elif regime == "hardware_clean_keep_bit7":
        ok = not hw_bad
        eff = (ccd_v & GAIA_PHOT_XP_HW_REJECT_MASK) | (xp_v & GAIA_PHOT_XP_HW_REJECT_MASK) | (GAIA_TRANSIT_ACQ_BIT12_MASK if acq_b12 else 0)
    else:  # strict_all_dpac_zero
        ok = (not hw_bad) and (not bit7)
        eff = (ccd_v & (GAIA_PHOT_XP_HW_REJECT_MASK | GAIA_PHOT_CCD_BIT7_5MAD_OUTLIER_MASK)) | (xp_v & GAIA_PHOT_XP_HW_REJECT_MASK) | (GAIA_TRANSIT_ACQ_BIT12_MASK if acq_b12 else 0)

    return {
        "band": bl,
        "regime": regime,
        "pass_regime": ok,
        "ccd_flag_word": ccd_v,
        "xp_flag_word": xp_v,
        "acq_bit12": acq_b12,
        "bit6_prefilter_reject": bit6,
        "bit7_5mad_outlier": bit7,
        "ccd_bit12_low_samples": ccd_b12,
        "effective_status_u64": eff,
    }


# =============================================================================
# PILLAR 1: GAIA DR4 SAME-TRANSIT G vs. BP/RP PHOTOMETRIC CONSISTENCY SCREEN
# =============================================================================
def vet_gaia_bprp_same_transit(
    source_id: Any,
    g_epochs: Sequence[Dict[str, Any]],
    bprp_epochs: Sequence[Dict[str, Any]],
    band_label: str = "BP",
    dt_same_transit_days: float = 0.002,
    neighbor_window_days: float = 0.50,
    neighbor_min_abs_delta_mag: float = 0.50,
    isolated_min_abs_delta_mag: float = 1.25,
    strong_discordance_abs_delta_mag: float = 1.50,
    g_confirm_min_abs_delta_mag: float = 0.20,
    g_flat_max_abs_delta_mag: float = 0.15,
    min_baseline_epochs: int = 3,
    band_flux_fraction_of_g: Optional[float] = None,
    quiescent_bp_flux: Optional[float] = None,
    quiescent_rp_flux: Optional[float] = None,
    bp_rp_mag: Optional[float] = None,
    flux_conservation_min_ratio: float = 0.25,
    dpac_flag_regime: str = "hardware_clean_keep_bit7",
    require_color_assessment: bool = False,
) -> Dict[str, Any]:
    """
    Audit Gaia DR4 BP or RP epoch photometry against simultaneous G-band transits.

    Each epoch dict accepts EITHER:
      - 'raw_status_u64': int or decimal str (0 = clean in caller regime), OR
      - native ESA DR4 arrays: 'transit_acq_flags', 'phot_ccd_proc_flags' (len 12),
        and 'xp_ccd_info_flags' (len 2), decoded under dpac_flag_regime
        (default 'hardware_clean_keep_bit7', preserving DPAC Bit 7 so real
        eclipses, outbursts, and pulsations are not censored).
    Plus 'mjd', 'mag', and 'transit_id' (recommended lossless string/int join key).

    Key v1.2.0 referee-hardened invariants:
      1. Missing quality flags fail closed (HOLD_MISSING_QUALITY_FLAGS).
      2. Exact transit_id matching is strict: when a BP/RP row carries transit_id,
         it joins ONLY to a clean G row with the identical transit_id; missing or
         null G on that transit_id yields HOLD_NO_G (NEVER falling back across a
         0.074 d twin-FoV transit!).
      3. Time-window matching (<= dt_same_transit_days, default 0.002 d) is used
         ONLY when transit_id is absent on the BP/RP row AND there is a unique
         G candidate within the window (>= 2 candidates fail closed to HOLD_NO_G).
      4. Color-dependent Equation (1) resolves f_band from band_flux_fraction_of_g,
         (quiescent_bp_flux, quiescent_rp_flux), or bp_rp_mag via DR4 v3.5 ZPs.
         When require_color_assessment=True and no color/flux input is supplied,
         triggered excursions return UNASSESSABLE_COLOR_BLIND explicitly.
    """
    sid = lossless_id(source_id)
    bl = band_label.strip().upper()
    if bl not in ("BP", "RP"):
        raise ValueError(f"band_label must be 'BP' or 'RP', got {band_label!r}")
    if dpac_flag_regime not in ALLOWED_DPAC_FLAG_REGIMES:
        raise ValueError(f"Invalid dpac_flag_regime: {dpac_flag_regime!r}")

    # Resolve optional color-dependent f_band
    resolved_f_band: Optional[float] = None
    f_band_source = "NONE"
    if band_flux_fraction_of_g is not None:
        fb = _finite(band_flux_fraction_of_g)
        if fb is None or not (0.0 < fb <= 1.0):
            raise ValueError(f"Invalid band_flux_fraction_of_g: {band_flux_fraction_of_g!r}")
        resolved_f_band = fb
        f_band_source = "EXPLICIT_F_BAND"
    elif quiescent_bp_flux is not None and quiescent_rp_flux is not None:
        fbp = _finite(quiescent_bp_flux)
        frp = _finite(quiescent_rp_flux)
        if fbp is not None and frp is not None and fbp > 0.0 and frp > 0.0:
            resolved_f_band = (fbp / (fbp + frp)) if bl == "BP" else (frp / (fbp + frp))
            f_band_source = "QUIESCENT_BP_RP_FLUX"
    elif bp_rp_mag is not None:
        resolved_f_band = estimate_band_flux_fraction_from_color(bp_rp_mag, band_label=bl)
        f_band_source = "GAIA_DR4_V35_BP_RP_COLOR"

    def _clean_rows(rows: Sequence[Dict[str, Any]], row_band: str) -> Tuple[List[Dict[str, Any]], int, int, int, Dict[str, bool]]:
        clean: List[Dict[str, Any]] = []
        n_flagged = 0
        n_missing = 0
        n_bit7_kept = 0
        null_mag_tids: Dict[str, bool] = {}
        for idx, row in enumerate(rows):
            tid_raw = row.get("transit_id")
            tid = lossless_id(tid_raw) if tid_raw is not None else None
            has_native = ("phot_ccd_proc_flags" in row) or ("xp_ccd_info_flags" in row)
            bit7_flag = False
            if "raw_status_u64" in row and row.get("raw_status_u64") is not None:
                st = _parse_u64_strict(row.get("raw_status_u64"))
                if st is None:
                    n_missing += 1
                    continue
                if st != 0:
                    n_flagged += 1
                    continue
            elif has_native:
                if row.get("transit_acq_flags") is None or row.get("phot_ccd_proc_flags") is None:
                    n_missing += 1
                    continue
                if row_band != "G" and row.get("xp_ccd_info_flags") is None:
                    n_missing += 1
                    continue
                dec = classify_gaia_dr4_epoch_flags(
                    row.get("transit_acq_flags"),
                    row.get("phot_ccd_proc_flags"),
                    row.get("xp_ccd_info_flags"),
                    band_label=row_band,
                    regime=dpac_flag_regime,
                )
                if not dec["pass_regime"]:
                    n_flagged += 1
                    continue
                bit7_flag = bool(dec["bit7_5mad_outlier"])
                if bit7_flag:
                    n_bit7_kept += 1
            else:
                n_missing += 1
                continue

            tv = _finite(row.get("mjd"))
            mv = _finite(row.get("mag"))
            if tv is None or mv is None:
                if tid is not None:
                    null_mag_tids[tid] = True
                continue
            clean.append({"idx": idx, "mjd": tv, "mag": mv, "transit_id": tid, "bit7_set": bit7_flag})
        clean.sort(key=lambda r: (r["mjd"], r["idx"]))
        return clean, n_flagged, n_missing, n_bit7_kept, null_mag_tids

    g_clean, n_g_flagged, n_g_missing, _, g_null_tids = _clean_rows(g_epochs, "G")
    b_clean, n_b_flagged, n_b_missing, n_b_bit7_kept, _ = _clean_rows(bprp_epochs, bl)

    base_out: Dict[str, Any] = {
        "source_id": sid,
        "band": bl,
        "dpac_flag_regime": dpac_flag_regime,
        "f_band_resolved": round(resolved_f_band, 5) if resolved_f_band is not None else None,
        "f_band_source": f_band_source,
        "g_median_mag": None,
        "band_median_mag": None,
        "n_unflagged_g": len(g_clean),
        "n_unflagged_bprp": len(b_clean),
        "n_dpac_flagged_g": n_g_flagged,
        "n_dpac_flagged_bprp": n_b_flagged,
        "n_bprp_bit7_retained": n_b_bit7_kept,
        "n_missing_status_g": n_g_missing,
        "n_missing_status_bprp": n_b_missing,
        "n_unflagged_spikes_rejected": 0,
        "n_held_no_g": 0,
        "n_unassessable_color_blind": 0,
        "n_eligible_excursions_preserved": 0,
        "n_bit7_preserved_excursions": 0,
        "n_subthreshold_confirmed": 0,
        "veto_triggered": False,
        "verdict": "INSUFFICIENT_DATA",
        "rejected_epochs": [],
        "held_no_g_epochs": [],
        "unassessable_epochs": [],
        "preserved_eligible_excursions": [],
        "subthreshold_confirmed_excursions": [],
    }

    if n_b_missing > 0 or n_g_missing > 0:
        base_out["verdict"] = "HOLD_MISSING_QUALITY_FLAGS"
        return base_out
    if len(b_clean) < min_baseline_epochs:
        base_out["verdict"] = "HOLD_INSUFFICIENT_BPRP_BASELINE"
        return base_out

    med_b = float(statistics.median([r["mag"] for r in b_clean]))
    med_g = (
        float(statistics.median([r["mag"] for r in g_clean]))
        if len(g_clean) >= min_baseline_epochs
        else None
    )
    base_out["band_median_mag"] = round(med_b, 4)
    base_out["g_median_mag"] = round(med_g, 4) if med_g is not None else None

    g_by_tid: Dict[str, Dict[str, Any]] = {
        r["transit_id"]: r for r in g_clean if r["transit_id"] is not None
    }

    rejected: List[Dict[str, Any]] = []
    held_no_g: List[Dict[str, Any]] = []
    unassessable: List[Dict[str, Any]] = []
    preserved_eligible: List[Dict[str, Any]] = []
    subthreshold_confirmed: List[Dict[str, Any]] = []

    eps_tol = 1e-9
    for row in b_clean:
        db = float(row["mag"] - med_b)
        abs_db = abs(db)
        if abs_db < min(isolated_min_abs_delta_mag, 0.40) - eps_tol:
            continue

        # Strict exact transit_id matching; time-window ONLY when transit_id is absent AND unique G candidate
        g_match: Optional[Dict[str, Any]] = None
        match_mode = "NONE"
        dt_match: Optional[float] = None
        hold_reason = "HOLD_NO_SIMULTANEOUS_G_TRANSIT"

        if row["transit_id"] is not None:
            if row["transit_id"] in g_by_tid:
                g_match = g_by_tid[row["transit_id"]]
                dt_match = abs(g_match["mjd"] - row["mjd"])
                match_mode = "TRANSIT_ID"
            else:
                match_mode = "TRANSIT_ID_NO_G"
                if row["transit_id"] in g_null_tids:
                    hold_reason = "HOLD_NULL_G_ON_MATCHED_TRANSIT_ID"
                else:
                    hold_reason = "HOLD_NO_G_FOR_EXACT_TRANSIT_ID"
        elif med_g is not None and len(g_clean) > 0:
            cands = [
                (abs(gr["mjd"] - row["mjd"]), gr)
                for gr in g_clean
                if abs(gr["mjd"] - row["mjd"]) <= dt_same_transit_days + eps_tol
            ]
            if len(cands) == 1:
                dt_match, g_match = cands[0]
                match_mode = "UNIQUE_TIME_WINDOW"
            elif len(cands) > 1:
                match_mode = "AMBIGUOUS_TIME_WINDOW"
                hold_reason = "HOLD_AMBIGUOUS_MULTI_G_IN_WINDOW"

        dg_simul: Optional[float] = (
            float(g_match["mag"] - med_g)
            if (g_match is not None and med_g is not None)
            else None
        )

        # Count distinct-timestamp same-sign neighbors within +-neighbor_window_days
        seen_near_t: List[float] = []
        for other in b_clean:
            if abs(other["mjd"] - row["mjd"]) <= neighbor_window_days + eps_tol:
                dk = other["mag"] - med_b
                if (dk * db > 0.0) and abs(dk) >= neighbor_min_abs_delta_mag - eps_tol:
                    if not any(abs(other["mjd"] - tprev) <= 1e-6 for tprev in seen_near_t):
                        seen_near_t.append(other["mjd"])
        n_near = len(seen_near_t)

        is_eligible = abs_db >= isolated_min_abs_delta_mag - eps_tol

        rec = {
            "mjd": round(float(row["mjd"]), 6),
            "transit_id": row["transit_id"],
            "mag": round(float(row["mag"]), 4),
            "delta_band_mag": round(db, 4),
            "bit7_5mad_set": bool(row["bit7_set"]),
            "n_near_window": n_near,
            "neighbor_window_days": neighbor_window_days,
            "match_mode": match_mode,
            "same_transit_dt_d": round(dt_match, 6) if dt_match is not None else None,
            "same_transit_delta_g_mag": round(dg_simul, 4) if dg_simul is not None else None,
            "pred_delta_g_mag": None,
        }

        if is_eligible and require_color_assessment and resolved_f_band is None:
            rec["reason"] = "UNASSESSABLE_COLOR_BLIND"
            unassessable.append(rec)
            continue

        dg_pred: Optional[float] = None
        eff_g_confirm = g_confirm_min_abs_delta_mag
        eff_g_flat = g_flat_max_abs_delta_mag
        if resolved_f_band is not None:
            dg_pred = predict_delta_g_from_band(db, resolved_f_band)
            if math.isfinite(dg_pred):
                rec["pred_delta_g_mag"] = round(dg_pred, 4)
                eff_g_confirm = min(g_confirm_min_abs_delta_mag, abs(dg_pred) * flux_conservation_min_ratio)
                eff_g_flat = min(g_flat_max_abs_delta_mag, abs(dg_pred) * 0.5 * flux_conservation_min_ratio)

        same_sign_g_confirmed = (
            dg_simul is not None
            and (dg_simul * db > 0.0)
            and abs(dg_simul) >= eff_g_confirm - eps_tol
        )
        is_strong_discordance = (
            abs_db >= strong_discordance_abs_delta_mag - eps_tol
            and dg_simul is not None
            and abs(dg_simul) < eff_g_flat - eps_tol
        )
        is_isolated_g_refuted = (
            is_eligible
            and n_near <= 1
            and dg_simul is not None
            and not same_sign_g_confirmed
        )
        is_isolated_no_g = is_eligible and n_near <= 1 and dg_simul is None

        if is_strong_discordance or is_isolated_g_refuted:
            rec["reason"] = (
                "STRONG_FLAT_G_PRISM_DISCORDANCE"
                if is_strong_discordance
                else "ISOLATED_UNCONFIRMED_PRISM_SPIKE"
            )
            rejected.append(rec)
        elif is_isolated_no_g:
            rec["reason"] = hold_reason
            held_no_g.append(rec)
        elif same_sign_g_confirmed:
            if is_eligible:
                rec["reason"] = "PRESERVED_ELIGIBLE_SIMULTANEOUS_G_BPRP"
                preserved_eligible.append(rec)
            else:
                rec["reason"] = "SUBTHRESHOLD_SIMULTANEOUS_G_BPRP"
                subthreshold_confirmed.append(rec)

    if len(rejected) > 0:
        verdict = "REJECT_PRISM_DISCORDANCE"
    elif len(unassessable) > 0:
        verdict = "UNASSESSABLE_COLOR_BLIND"
    elif len(held_no_g) > 0:
        verdict = "HOLD_NO_G"
    else:
        verdict = "PASS_CONSISTENT"

    base_out.update(
        {
            "n_unflagged_spikes_rejected": len(rejected),
            "n_held_no_g": len(held_no_g),
            "n_unassessable_color_blind": len(unassessable),
            "n_eligible_excursions_preserved": len(preserved_eligible),
            "n_bit7_preserved_excursions": sum(1 for e in preserved_eligible if e["bit7_5mad_set"]),
            "n_subthreshold_confirmed": len(subthreshold_confirmed),
            "veto_triggered": len(rejected) > 0,
            "verdict": verdict,
            "rejected_epochs": rejected,
            "held_no_g_epochs": held_no_g,
            "unassessable_epochs": unassessable,
            "preserved_eligible_excursions": preserved_eligible,
            "subthreshold_confirmed_excursions": subthreshold_confirmed,
        }
    )
    return base_out


# =============================================================================
# PILLAR 2: TESS SAME-FFI COMMON-MODE, 7x7 SHIFT+AMPLITUDE, & 60-90" WINGS
# =============================================================================
def _cubic_weight(t: float) -> float:
    """Keys (1981) Catmull-Rom bicubic interpolation kernel (a = -0.5)."""
    a = abs(t)
    if a < 1.0:
        return (1.5 * a - 2.5) * a * a + 1.0
    if a < 2.0:
        return ((-0.5 * a + 2.5) * a - 4.0) * a + 2.0
    return 0.0


def _shift_stamp_bicubic(stamp: Sequence[Sequence[float]], dx: float, dy: float) -> List[List[float]]:
    """Evaluate shifted template T(x - dx, y - dy) via Catmull-Rom bicubic interpolation."""
    ny = len(stamp)
    nx = len(stamp[0]) if ny > 0 else 0
    out = [[0.0 for _ in range(nx)] for _ in range(ny)]
    for y in range(ny):
        sy = y - dy
        iy0 = int(math.floor(sy))
        wy_list = [(iy0 + ky, _cubic_weight(sy - (iy0 + ky))) for ky in (-1, 0, 1, 2)]
        wy_list = [(yy, wy) for yy, wy in wy_list if 0 <= yy < ny and wy != 0.0]
        for x in range(nx):
            sx = x - dx
            ix0 = int(math.floor(sx))
            wx_list = [(ix0 + kx, _cubic_weight(sx - (ix0 + kx))) for kx in (-1, 0, 1, 2)]
            wx_list = [(xx, wx) for xx, wx in wx_list if 0 <= xx < nx and wx != 0.0]
            val = 0.0
            for yy, wy in wy_list:
                row = stamp[yy]
                for xx, wx in wx_list:
                    val += wy * wx * float(row[xx])
            out[y][x] = val
    return out


def fit_tess_7x7_shift_amplitude(
    event_stamp: Sequence[Sequence[float]],
    quiet_template: Sequence[Sequence[float]],
    pixel_err_stamp: Optional[Sequence[Sequence[float]]] = None,
    wcs_delta_xy_pix: Optional[Tuple[float, float]] = None,
    search_radius_px: float = 3.0,
    coarse_step_px: float = 0.50,
    fine_step_px: float = 0.10,
) -> Dict[str, Any]:
    """
    Reproducible TESS 7x7 (or NxN) forward model comparing three nested models
    against a local sky-subtracted quiet-cadence empirical PSF template T_quiet:
      I_model(x, y) = A * T_quiet(x - dx, y - dy) + bg0 + gx*(x - x0) + gy*(y - y0)

      1. Attenuation-only: dx = dy = 0, free (A, bg0, gx, gy)
      2. Pure shift:       A = 1.0 fixed, free (dx, dy, bg0, gx, gy)
      3. Shift+amplitude:  free (dx, dy, A, bg0, gx, gy)

    Pure Python 3 stdlib implementation documenting the exact Sector 110
    recentered flux recovery recipe (0.930x / 0.919x at 2.04-2.28 px shift).
    """
    ny = len(event_stamp)
    if ny < 5 or len(quiet_template) != ny:
        raise ValueError("event_stamp and quiet_template must have identical shape >= 5x5")
    nx = len(event_stamp[0])
    if nx < 5 or any(len(r) != nx for r in event_stamp) or any(len(r) != nx for r in quiet_template):
        raise ValueError("event_stamp and quiet_template must be rectangular with matching dimensions")

    cx = 0.5 * (nx - 1)
    cy = 0.5 * (ny - 1)

    ev_flat: List[float] = []
    wt_flat: List[float] = []
    dx_coords: List[float] = []
    dy_coords: List[float] = []
    for y in range(ny):
        for x in range(nx):
            v = _finite(event_stamp[y][x])
            t = _finite(quiet_template[y][x])
            if v is None or t is None:
                raise ValueError("Non-finite pixel in event_stamp or quiet_template")
            ev_flat.append(v)
            if pixel_err_stamp is not None:
                pe = _finite(pixel_err_stamp[y][x])
                if pe is None or pe <= 0.0:
                    raise ValueError("pixel_err_stamp entries must be positive finite")
                wt_flat.append(1.0 / (pe * pe))
            else:
                wt_flat.append(1.0)
            dx_coords.append(float(x) - cx)
            dy_coords.append(float(y) - cy)

    n_pix = len(ev_flat)

    def _fit_at_shift(dx: float, dy: float, fix_unit_amp: bool) -> Tuple[float, float, List[float]]:
        sh = _shift_stamp_bicubic(quiet_template, dx, dy)
        t_flat = [sh[y][x] for y in range(ny) for x in range(nx)]
        if fix_unit_amp:
            # Solve 3x3 for (bg0, gx, gy) on residual (I - T)
            ata = [[0.0] * 3 for _ in range(3)]
            atb = [0.0] * 3
            for k in range(n_pix):
                w = wt_flat[k]
                resid = ev_flat[k] - t_flat[k]
                phi = (1.0, dx_coords[k], dy_coords[k])
                for i in range(3):
                    atb[i] += w * phi[i] * resid
                    for j in range(3):
                        ata[i][j] += w * phi[i] * phi[j]
            sol = _solve_linear_system(ata, atb)
            if sol is None:
                return float("inf"), 1.0, [0.0, 0.0, 0.0]
            bg0, gx, gy = sol
            chi2 = 0.0
            for k in range(n_pix):
                mod = t_flat[k] + bg0 + gx * dx_coords[k] + gy * dy_coords[k]
                diff = ev_flat[k] - mod
                chi2 += wt_flat[k] * diff * diff
            return chi2, 1.0, [bg0, gx, gy]

        # Solve 4x4 for (A, bg0, gx, gy)
        ata = [[0.0] * 4 for _ in range(4)]
        atb = [0.0] * 4
        for k in range(n_pix):
            w = wt_flat[k]
            phi = (t_flat[k], 1.0, dx_coords[k], dy_coords[k])
            for i in range(4):
                atb[i] += w * phi[i] * ev_flat[k]
                for j in range(4):
                    ata[i][j] += w * phi[i] * phi[j]
        sol = _solve_linear_system(ata, atb)
        if sol is None:
            return float("inf"), 0.0, [0.0, 0.0, 0.0]
        amp, bg0, gx, gy = sol
        chi2 = 0.0
        for k in range(n_pix):
            mod = amp * t_flat[k] + bg0 + gx * dx_coords[k] + gy * dy_coords[k]
            diff = ev_flat[k] - mod
            chi2 += wt_flat[k] * diff * diff
        return chi2, amp, [bg0, gx, gy]

    # Model 1: Attenuation-only (dx=0, dy=0)
    q_att, a_att, bg_att = _fit_at_shift(0.0, 0.0, fix_unit_amp=False)

    # Coarse-to-fine 2D search for Model 2 (pure shift) and Model 3 (shift+amplitude)
    def _search_shift(fix_unit_amp: bool) -> Tuple[float, float, float, float, List[float]]:
        best = (float("inf"), 0.0, 0.0, 1.0, [0.0, 0.0, 0.0])
        steps = int(round(search_radius_px / coarse_step_px))
        for iy in range(-steps, steps + 1):
            dy = iy * coarse_step_px
            for ix in range(-steps, steps + 1):
                dx = ix * coarse_step_px
                q, amp, bg = _fit_at_shift(dx, dy, fix_unit_amp=fix_unit_amp)
                if q < best[0]:
                    best = (q, dx, dy, amp, bg)
        # Fine search around coarse minimum
        _, bx, by, _, _ = best
        fsteps = int(round(coarse_step_px / fine_step_px)) + 1
        for iy in range(-fsteps, fsteps + 1):
            dy = by + iy * fine_step_px
            for ix in range(-fsteps, fsteps + 1):
                dx = bx + ix * fine_step_px
                q, amp, bg = _fit_at_shift(dx, dy, fix_unit_amp=fix_unit_amp)
                if q < best[0]:
                    best = (q, dx, dy, amp, bg)
        return best

    q_sh, dx_sh, dy_sh, _, bg_sh = _search_shift(fix_unit_amp=True)
    q_sa, dx_sa, dy_sa, a_sa, bg_sa = _search_shift(fix_unit_amp=False)

    q_red_pct = (100.0 * (q_att - q_sa) / q_att) if (math.isfinite(q_att) and q_att > 0.0) else 0.0
    fitted_shift_mag = math.hypot(dx_sa, dy_sa)
    wcs_agree_px: Optional[float] = None
    if wcs_delta_xy_pix is not None:
        wx = _finite(wcs_delta_xy_pix[0])
        wy = _finite(wcs_delta_xy_pix[1])
        if wx is not None and wy is not None:
            wcs_agree_px = math.hypot(dx_sa - wx, dy_sa - wy)

    is_pointing_shift = (fitted_shift_mag > 0.50) and (q_red_pct >= 50.0) and (a_sa >= 0.80)

    return {
        "stamp_shape": [ny, nx],
        "model_attenuation_only": {
            "chi2_Q": round(q_att, 4),
            "amplitude_scale": round(a_att, 4),
            "sky_plane_bg0_gx_gy": [round(x, 4) for x in bg_att],
        },
        "model_pure_shift_unit_amplitude": {
            "chi2_Q": round(q_sh, 4),
            "fitted_shift_dx_dy_px": [round(dx_sh, 4), round(dy_sh, 4)],
            "sky_plane_bg0_gx_gy": [round(x, 4) for x in bg_sh],
        },
        "model_shift_and_amplitude": {
            "chi2_Q": round(q_sa, 4),
            "fitted_shift_dx_dy_px": [round(dx_sa, 4), round(dy_sa, 4)],
            "fitted_shift_norm_px": round(fitted_shift_mag, 4),
            "recovered_amplitude_scale": round(a_sa, 4),
            "sky_plane_bg0_gx_gy": [round(x, 4) for x in bg_sa],
        },
        "chi2_reduction_vs_attenuation_pct": round(q_red_pct, 2),
        "wcs_shift_discrepancy_px": round(wcs_agree_px, 4) if wcs_agree_px is not None else None,
        "verdict": "POINTING_SHIFT_RECOVERED" if is_pointing_shift else "NO_DOMINANT_POINTING_SHIFT",
    }


def vet_tess_shared_shutter_and_wings(
    source_id: Any,
    target_ra_deg: float,
    target_dec_deg: float,
    target_g_mag: float,
    event_flux_eps: float,
    baseline_flux_eps: float,
    quality_flag: int,
    event_flux_err_eps: Optional[float] = None,
    event_ffi_file: Optional[str] = None,
    wcs_shift_pix: Optional[float] = None,
    same_ffi_controls: Sequence[Dict[str, Any]] = (),
    gaia_neighbors_90as: Sequence[Dict[str, Any]] = (),
    signed_pixel_centroid_offset_pix: Optional[float] = None,
    max_wcs_shift_pix: float = 0.50,
    control_dip_ratio_thresh: float = 0.90,
    control_z_thresh: float = -5.0,
    min_coincident_controls: int = 1,
    negative_flux_sigma_thresh: float = 5.0,
) -> Dict[str, Any]:
    """
    Audit a candidate TESS FFI excursion against:
      1. Nonzero integer QUALITY flag or invalid/non-positive baseline.
      2. Significantly negative sky-subtracted flux (< -5 sigma when flux_err is
         provided, or <= 0 when no error is supplied; e.g., bleed-column
         contamination of unmasked inner sky annuli).
      3. Original FFI header WCS shift > max_wcs_shift_pix (default 0.50 px).
      4. Same-FFI unrelated field-star dip coincidence (requires matching
         ffi_file when supplied, |midpoint_delta_s| <= 5 s, distinct source_id,
         and >= min_coincident_controls dipping controls).
      5. Gaia DR4 neighbor crowding out to 90 arcsec (2.86-4.29 TESS px):
         flags bright wings within 60 arcsec (G <= G_target + 1), comparable
         wings at 60-90 arcsec (G <= G_target + 1), and brighter-or-equal rivals
         within 90 arcsec (G <= G_target), plus difference-image centroid offset
         > 0.75 px (note: raw in-aperture centroids move by only 0.005-0.23 px
         during 60-90 arcsec neighbor eclipses, so signed_pixel_centroid_offset_pix
         should be computed on the out-of-eclipse minus in-eclipse difference image).
    """
    sid = lossless_id(source_id)
    if isinstance(quality_flag, bool) or not isinstance(quality_flag, int):
        raise ValueError(f"quality_flag must be an int, got {quality_flag!r}")
    ev_f = _finite(event_flux_eps)
    base_f = _finite(baseline_flux_eps)
    ev_err = _finite(event_flux_err_eps) if event_flux_err_eps is not None else None
    wcs_f = _finite(wcs_shift_pix) if wcs_shift_pix is not None else None
    t_g = _finite(target_g_mag)
    if t_g is None:
        raise ValueError("target_g_mag must be finite")

    flags: List[str] = []
    if quality_flag != 0:
        flags.append(f"TESS_NONZERO_QUALITY_{quality_flag}")

    if base_f is None or base_f <= 0.0:
        return {
            "source_id": sid,
            "relative_flux": None,
            "wcs_shift_pix": wcs_f,
            "flags": flags + ["INVALID_OR_NONPOSITIVE_BASELINE_FLUX"],
            "verdict": "HOLD_INVALID_BASELINE",
        }

    rel_flux = (ev_f / base_f) if ev_f is not None else None
    if ev_f is None:
        flags.append("NONFINITE_EVENT_FLUX")
    elif ev_err is not None and ev_err > 0.0:
        if ev_f < -negative_flux_sigma_thresh * ev_err:
            flags.append("SIGNIFICANTLY_NEGATIVE_SKY_SUBTRACTED_FLUX")
    elif ev_f <= 0.0:
        flags.append("NONPHYSICAL_NEGATIVE_OR_ZERO_SKY_SUBTRACTED_FLUX")

    if wcs_shift_pix is not None and wcs_f is None:
        flags.append("NONFINITE_WCS_SHIFT")
    elif wcs_f is not None and abs(wcs_f) > max_wcs_shift_pix:
        flags.append(f"WCS_POINTING_SHIFT_GT_{max_wcs_shift_pix:.2f}PX")

    coincident_controls: List[Dict[str, Any]] = []
    for ctrl in same_ffi_controls:
        cid = lossless_id(ctrl.get("source_id", "field_ctrl"), allow_label=True)
        if cid == sid:
            continue
        if event_ffi_file is not None:
            c_ffi = ctrl.get("ffi_file")
            if not c_ffi or str(c_ffi).strip() != str(event_ffi_file).strip():
                continue
        c_dt = _finite(ctrl.get("midpoint_delta_s"))
        if c_dt is None or abs(c_dt) > 5.0:
            continue
        c_rel = _finite(ctrl.get("relative_flux"))
        c_z = _finite(ctrl.get("robust_z"))
        if (c_rel is not None and c_rel < control_dip_ratio_thresh) or (
            c_z is not None and c_z <= control_z_thresh
        ):
            coincident_controls.append(
                {
                    "control_id": cid,
                    "sep_arcsec": _finite(ctrl.get("sep_arcsec")),
                    "relative_flux": c_rel,
                    "robust_z": c_z,
                }
            )
    if len(coincident_controls) >= min_coincident_controls:
        flags.append("SAME_FFI_COMMON_MODE_CONTROL_COINCIDENCE")

    wings_60: List[Dict[str, Any]] = []
    wings_60_90: List[Dict[str, Any]] = []
    rivals_90: List[Dict[str, Any]] = []
    for nb in gaia_neighbors_90as:
        nb_sid = lossless_id(nb.get("source_id"))
        if nb_sid == sid:
            continue
        nb_g = _finite(nb.get("phot_g_mean_mag"))
        if nb_g is None:
            continue
        sep = _finite(nb.get("sep_arcsec"))
        if sep is None:
            nb_ra = _finite(nb.get("ra"))
            nb_dec = _finite(nb.get("dec"))
            if nb_ra is None or nb_dec is None:
                continue
            sep = _angular_sep_arcsec(target_ra_deg, target_dec_deg, nb_ra, nb_dec)
        if sep <= 0.0 or sep > 90.0:
            continue
        entry = {
            "source_id": nb_sid,
            "sep_arcsec": round(sep, 3),
            "tess_pixel_offset": round(sep / TESS_PIXEL_SCALE_ARCSEC, 3),
            "phot_g_mean_mag": round(nb_g, 4),
            "delta_g": round(nb_g - t_g, 4),
        }
        if sep <= 60.0 and nb_g <= t_g + 1.0:
            wings_60.append(entry)
        elif 60.0 < sep <= 90.0 and nb_g <= t_g + 1.0:
            wings_60_90.append(entry)
        if sep <= 90.0 and nb_g <= t_g:
            rivals_90.append(entry)

    if wings_60:
        flags.append("BRIGHT_WING_WITHIN_60AS_G_PLUS_1")
    if wings_60_90:
        flags.append("COMPARABLE_WING_60_TO_90AS_G_PLUS_1")
    if rivals_90:
        flags.append("BRIGHTER_EQUAL_RIVAL_WITHIN_90AS")

    cent_f = _finite(signed_pixel_centroid_offset_pix) if signed_pixel_centroid_offset_pix is not None else None
    if cent_f is not None and abs(cent_f) > 0.75:
        flags.append("DIFFERENCE_IMAGE_CENTROID_OFF_TARGET")

    hard_kill_flags = {
        "NONFINITE_EVENT_FLUX",
        "NONPHYSICAL_NEGATIVE_OR_ZERO_SKY_SUBTRACTED_FLUX",
        "SIGNIFICANTLY_NEGATIVE_SKY_SUBTRACTED_FLUX",
        "SAME_FFI_COMMON_MODE_CONTROL_COINCIDENCE",
        "DIFFERENCE_IMAGE_CENTROID_OFF_TARGET",
    }
    is_hard_veto = any(
        (f in hard_kill_flags) or f.startswith("WCS_POINTING_SHIFT") or f.startswith("TESS_NONZERO")
        for f in flags
    )
    needs_pixel_deblend = (not is_hard_veto) and (
        len(wings_60) > 0 or len(wings_60_90) > 0 or len(rivals_90) > 0
    )

    return {
        "source_id": sid,
        "relative_flux": round(rel_flux, 5) if rel_flux is not None else None,
        "wcs_shift_pix": round(wcs_f, 4) if wcs_f is not None else None,
        "n_coincident_same_ffi_controls": len(coincident_controls),
        "n_bright_wings_60as": len(wings_60),
        "n_comparable_wings_60_90as": len(wings_60_90),
        "n_brighter_rivals_90as": len(rivals_90),
        "flags": flags,
        "verdict": (
            "REJECT_INSTRUMENTAL_OR_OFFTARGET"
            if is_hard_veto
            else ("HOLD_REQUIRE_DIFFERENCE_IMAGE_ATTRIBUTION" if needs_pixel_deblend else "PASS_CLEAN")
        ),
        "coincident_controls": coincident_controls,
        "bright_wings_60as": wings_60,
        "comparable_wings_60_90as": wings_60_90,
        "brighter_rivals_90as": rivals_90,
    }


# =============================================================================
# PILLAR 3: GAIA DR4 ASYMMETRIC SILENT-ZERO IPD / ALL_SOURCE_ASTROMETRY JOIN
# =============================================================================
def vet_gaia_nss_ipd_asa_join(
    source_id: Any,
    gaia_source_row: Dict[str, Any],
    asa_row: Optional[Dict[str, Any]],
    harmonic_warn_thresh: float = 0.20,
    harmonic_strict_thresh: float = 0.25,
) -> Dict[str, Any]:
    """
    Detect non-AGIS / NSS-superseded gaia_source rows where ipd_frac_multi_peak
    is hard-zeroed (0) while ruwe/harmonic are NULL/NaN, and recover single-star
    AGIS diagnostics from gaiadr4.all_source_astrometry (fail-closed on missing
    or mismatched joined rows).
    """
    sid = lossless_id(source_id)
    gs_ruwe = _finite(gaia_source_row.get("ruwe"))
    gs_fmp = _finite(gaia_source_row.get("ipd_frac_multi_peak"))
    gs_harm = _finite(gaia_source_row.get("ipd_gof_harmonic_amplitude"))
    gs_origin = str(gaia_source_row.get("astrometry_origin", "")).strip()
    nss_raw = gaia_source_row.get("non_single_star", 0)
    if isinstance(nss_raw, bool):
        raise ValueError("non_single_star must be an integer bitmask, not bool")
    gs_nss = int(nss_raw) if isinstance(nss_raw, int) else int(str(nss_raw).strip() or "0")

    non_agis_origin = bool(gs_origin) and ("agis" not in gs_origin.lower() and gs_origin != "0")
    silent_zero_gs = (gs_fmp == 0.0) and (gs_ruwe is None or gs_harm is None or gs_nss > 0 or non_agis_origin)
    join_required = (gs_nss > 0) or (gs_ruwe is None) or (gs_harm is None) or non_agis_origin

    if asa_row is None:
        if not gaia_source_row:
            return {
                "source_id": sid,
                "join_required": True,
                "asa_joined": False,
                "verdict": "HOLD_MISSING_GAIA_SOURCE_DATA",
                "flags": ["EMPTY_GAIA_SOURCE_ROW"],
            }
        return {
            "source_id": sid,
            "join_required": join_required,
            "nss_superseded_silent_zero_signature": silent_zero_gs,
            "asa_joined": False,
            "verdict": (
                "HOLD_ASA_JOIN_REQUIRED" if join_required else "PASS_SINGLE_STAR_GS"
            ),
            "flags": ["MISSING_ALL_SOURCE_ASTROMETRY_JOIN"] if join_required else [],
        }

    if "source_id" in asa_row and asa_row["source_id"] is not None:
        if lossless_id(asa_row["source_id"]) != sid:
            raise ValueError(
                f"ASA join source_id mismatch: target={sid}, asa={asa_row['source_id']!r}"
            )

    asa_fmp = _finite(asa_row.get("ipd_frac_multi_peak"))
    asa_harm = _finite(asa_row.get("ipd_gof_harmonic_amplitude"))
    asa_ruwe = _finite(asa_row.get("ruwe"))

    if asa_fmp is None and asa_harm is None:
        return {
            "source_id": sid,
            "join_required": join_required,
            "nss_superseded_silent_zero_signature": silent_zero_gs,
            "asa_joined": True,
            "silent_zero_trap_caught": False,
            "flags": ["ASA_IPD_DIAGNOSTICS_MISSING"],
            "verdict": "HOLD_ASA_DIAGNOSTICS_NULL",
        }

    flags: List[str] = []
    silent_zero_trap_triggered = False

    if silent_zero_gs and asa_fmp is not None and asa_fmp > 0.0:
        silent_zero_trap_triggered = True
        flags.append("SILENT_ZERO_GAIA_SOURCE_MULTIPK_RECOVERED_IN_ASA")
    elif asa_fmp is not None and asa_fmp > 0.0:
        flags.append("ASA_MULTIPK_GT_ZERO")

    if asa_harm is not None and asa_harm >= harmonic_strict_thresh:
        flags.append(f"ASA_IPD_HARMONIC_GE_{harmonic_strict_thresh:.2f}")
    elif asa_harm is not None and asa_harm >= harmonic_warn_thresh:
        flags.append(f"ASA_IPD_HARMONIC_GE_{harmonic_warn_thresh:.2f}")

    exceeds_ipd = (asa_fmp is not None and asa_fmp > 0.0) or (
        asa_harm is not None and asa_harm >= harmonic_warn_thresh
    )

    return {
        "source_id": sid,
        "join_required": join_required,
        "nss_superseded_silent_zero_signature": silent_zero_gs,
        "asa_joined": True,
        "silent_zero_trap_caught": silent_zero_trap_triggered,
        "gaia_source_snapshot": {
            "ruwe": gs_ruwe,
            "ipd_frac_multi_peak": gs_fmp,
            "ipd_gof_harmonic_amplitude": gs_harm,
        },
        "asa_recovered": {
            "ruwe": asa_ruwe,
            "ipd_frac_multi_peak": asa_fmp,
            "ipd_gof_harmonic_amplitude": asa_harm,
        },
        "flags": flags,
        "verdict": "FLAG_ASA_IPD_EXCEEDED" if exceeds_ipd else "PASS_CLEAN_ASA",
    }


# =============================================================================
# PILLAR 4: GAIA DR4 RVS DISAMBIGUATED BIT 20 & BIT 54 COUPLING GUARD
# =============================================================================
def vet_gaia_rvs_bitmasks(
    source_id: Any,
    rvs_epochs: Sequence[Dict[str, Any]],
    all_source_rvs_invalid_reason: int = 0,
    max_source_bit20_fraction: float = 0.0,
    epoch_invalid_mask: int = MAX_U64,
    a0_mas: Optional[float] = None,
    k1_kms: Optional[float] = None,
    require_finite_rv: bool = True,
) -> Dict[str, Any]:
    """
    Audit Gaia DR4 epoch RVs with explicit 3-mask Bit 20 disambiguation,
    same-row joint (radial_velocity_status & 1048576 != 0) & (rv_validity_flag == True)
    & (rv_invalid_reason == 0) tracking, full bitwise rv_invalid_reason checking
    (default epoch_invalid_mask = MAX_U64 so ANY nonzero bit such as 2, 514, or
    composite 2050 = 2048 | 2 is caught rather than missed by exact == 2048),
    strict fail-closed flag/RV parsing, effective max_source_bit20_fraction
    capping, and Bit 54 (hasAstrometricMotionCorrected) potential coupling
    scale quantification.
    """
    sid = lossless_id(source_id)
    src_inv = _parse_u64_strict(all_source_rvs_invalid_reason)
    if src_inv is None:
        raise ValueError("all_source_rvs_invalid_reason must be a uint64 integer")
    ep_inv_mask = _parse_u64_strict(epoch_invalid_mask)
    if ep_inv_mask is None:
        raise ValueError("epoch_invalid_mask must be a uint64 integer")
    src_template_mismatch = bool(src_inv & GAIA_RVS_INVALID_BIT20_TEMPLATE_MISMATCH)

    n_total = len(rvs_epochs)
    n_missing_flags = 0
    n_finite_rv = 0
    n_valid_finite = 0
    n_bit20_all_rows = 0
    n_bit20_valid_finite = 0
    n_bit20_valid_inv0 = 0
    n_bit20_invalid_only = 0
    n_epoch_inv_bit11_bitwise = 0
    n_epoch_inv_any_nonzero = 0
    n_epoch_inv_hit = 0
    n_ccd_bit20_saturated = 0
    n_bit54_all_rows = 0
    n_bit54_valid_rows = 0
    n_bit20_bit54_valid_rows = 0
    n_usable_bit54_zero = 0
    n_usable_bit54_one = 0

    for ep in rvs_epochs:
        rv_stat = _parse_u64_strict(ep.get("radial_velocity_status"))
        vflag = _parse_bool_strict(ep.get("rv_validity_flag"))
        if rv_stat is None or vflag is None:
            n_missing_flags += 1
            continue
        ccd_stat = _parse_u64_strict(ep.get("ccd_status", 0)) or 0
        ep_inv = _parse_u64_strict(ep.get("rv_invalid_reason", 0)) or 0
        rv_val = _finite(ep.get("radial_velocity"))
        has_rv = (rv_val is not None) if require_finite_rv else True

        is_bit20 = bool(rv_stat & GAIA_RVS_STATUS_BIT20_IS_AMBIGUOUS)
        is_bit54 = bool(rv_stat & GAIA_RVS_STATUS_BIT54_ASTROMETRIC_CORRECTED)
        is_ccd_sat = bool(ccd_stat & GAIA_RVS_CCD_BIT20_IS_SATURATED_SAMPLES)
        is_inv_bit11 = bool(ep_inv & GAIA_RVS_EPOCH_INVALID_BIT11)
        is_inv_nonzero = ep_inv != 0
        is_ep_inv = bool(ep_inv & ep_inv_mask)

        if has_rv:
            n_finite_rv += 1
        if vflag and has_rv:
            n_valid_finite += 1
        if is_bit20:
            n_bit20_all_rows += 1
            if vflag and has_rv:
                n_bit20_valid_finite += 1
                if not is_inv_nonzero:
                    n_bit20_valid_inv0 += 1
            else:
                n_bit20_invalid_only += 1
        if is_inv_bit11:
            n_epoch_inv_bit11_bitwise += 1
        if is_inv_nonzero:
            n_epoch_inv_any_nonzero += 1
        if is_ep_inv:
            n_epoch_inv_hit += 1
        if is_ccd_sat:
            n_ccd_bit20_saturated += 1
        if is_bit54:
            n_bit54_all_rows += 1
            if vflag and has_rv:
                n_bit54_valid_rows += 1
                if is_bit20:
                    n_bit20_bit54_valid_rows += 1

        if vflag and has_rv and (not is_bit20) and (not is_ccd_sat) and (not is_ep_inv):
            if is_bit54:
                n_usable_bit54_one += 1
            else:
                n_usable_bit54_zero += 1

    bit20_valid_frac = (n_bit20_valid_finite / n_valid_finite) if n_valid_finite > 0 else None
    bit54_frac = (n_bit54_all_rows / n_total) if n_total > 0 else None

    a0_f = _finite(a0_mas) if a0_mas is not None else None
    k1_f = _finite(k1_kms) if k1_kms is not None else None
    coupling_dv_kms = (
        GAIA_RVS_BIT54_COUPLING_KMS_PER_MAS * abs(a0_f)
        if a0_f is not None
        else None
    )
    coupling_ptp_kms = (2.0 * coupling_dv_kms) if coupling_dv_kms is not None else None
    coupling_ratio = (
        (coupling_dv_kms / abs(k1_f))
        if (coupling_dv_kms is not None and k1_f is not None and abs(k1_f) > 0.0)
        else None
    )

    flags: List[str] = []
    if n_missing_flags > 0:
        flags.append("MISSING_RVS_STATUS_OR_VALIDITY_FLAGS")
    if src_template_mismatch:
        flags.append("ALL_SOURCE_RVS_BIT20_TEMPLATE_MISMATCH")
    if n_bit20_valid_finite > 0:
        flags.append("EPOCH_STATUS_BIT20_IS_AMBIGUOUS_WITH_VALID_FLAG_TRUE")
    if bit20_valid_frac is not None and bit20_valid_frac > max_source_bit20_fraction:
        flags.append("VALID_EPOCH_BIT20_FRACTION_EXCEEDS_CAP")
    if n_epoch_inv_hit > 0:
        flags.append("EPOCH_RV_INVALID_REASON_BITWISE_TRIGGERED")
    if n_ccd_bit20_saturated > 0:
        flags.append("CCD_STATUS_BIT20_IS_SATURATED_SAMPLES")
    if n_bit54_all_rows > 0:
        flags.append("BIT54_ASTROMETRIC_MOTION_CORRECTED_PRESENT")

    if n_missing_flags > 0:
        verdict = "HOLD_MISSING_RVS_FLAGS"
    elif (
        src_template_mismatch
        or n_epoch_inv_hit > 0
        or (bit20_valid_frac is not None and bit20_valid_frac > max_source_bit20_fraction)
    ):
        verdict = "FLAG_BIT20_AMBIGUOUS_OR_INVALID"
    elif n_usable_bit54_zero == 0 and n_usable_bit54_one > 0:
        verdict = "HOLD_ALL_USABLE_EPOCHS_BIT54_CORRECTED"
    elif n_usable_bit54_zero > 0:
        verdict = "PASS_USABLE_BIT54_CLEAR_RVS_EPOCHS"
    else:
        verdict = "NO_QUALIFIED_RVS_EPOCHS"

    return {
        "source_id": sid,
        "bit20_three_mask_audit": {
            "all_source_rvs_bit20_template_mismatch": src_template_mismatch,
            "epoch_bit20_all_rows_count": n_bit20_all_rows,
            "epoch_bit20_valid_finite_count": n_bit20_valid_finite,
            "epoch_bit20_valid_finite_inv0_count": n_bit20_valid_inv0,
            "epoch_bit20_invalid_only_count": n_bit20_invalid_only,
            "epoch_rv_invalid_bit11_bitwise_count": n_epoch_inv_bit11_bitwise,
            "epoch_rv_invalid_any_nonzero_count": n_epoch_inv_any_nonzero,
            "epoch_rv_invalid_mask_count": n_epoch_inv_hit,
            "ccd_status_bit20_is_saturated_samples_count": n_ccd_bit20_saturated,
        },
        "bit54_coupling_audit": {
            "coupling_kms_per_mas": GAIA_RVS_BIT54_COUPLING_KMS_PER_MAS,
            "n_bit54_corrected_rows": n_bit54_all_rows,
            "n_bit54_valid_rows": n_bit54_valid_rows,
            "n_bit20_and_bit54_valid_rows": n_bit20_bit54_valid_rows,
            "bit54_row_fraction": round(bit54_frac, 4) if bit54_frac is not None else None,
            "n_usable_bit54_zero": n_usable_bit54_zero,
            "n_usable_bit54_one": n_usable_bit54_one,
            "potential_astrom_shift_kms": round(coupling_dv_kms, 4) if coupling_dv_kms is not None else None,
            "potential_peak_to_peak_kms": round(coupling_ptp_kms, 4) if coupling_ptp_kms is not None else None,
            "potential_astrom_shift_over_k1": round(coupling_ratio, 5) if coupling_ratio is not None else None,
            "interpretation_note": "Scale 0.146*a0/K1 quantifies potential along-scan astrometric-to-RV coupling, not an empirically measured residual bias without orbit/scan-angle replay.",
        },
        "n_total_rows": n_total,
        "n_finite_rv_rows": n_finite_rv,
        "n_valid_finite_rows": n_valid_finite,
        "bit20_valid_fraction": round(bit20_valid_frac, 4) if bit20_valid_frac is not None else None,
        "flags": flags,
        "verdict": verdict,
    }


# =============================================================================
# PILLAR 5: TESS QLP/TIC ZERO-POINT, ZTF DR24 (INCL. 2D LOO PLANE) & NEOWISE
# =============================================================================
def vet_tess_qlp_tic_zeropoint(
    source_id: Any,
    apparent_cross_survey_offset_mag: float,
    internal_q0_flux_ratios: Sequence[float],
    min_intra_survey_fraction: float = 0.50,
    min_cadences: int = 5,
    robust_quantile: float = 0.99,
) -> Dict[str, Any]:
    """
    Test whether an apparent cross-survey TESS QLP/TIC magnitude offset is
    accompanied by same-sign intra-TESS flux variability across pre-screened
    Q == 0 cadences (using a robust upper/lower quantile and matching sign).
    Note: QLP fluxes are sector-median-normalized, so independent absolute
    count-rate calibration (e.g., TESS-SPOC PDCSAP_FLUX with CROWDSAP/FLFRCSAP)
    is required to constrain slow inter-survey zero-point offsets.
    """
    sid = lossless_id(source_id)
    off = _finite(apparent_cross_survey_offset_mag)
    if off is None:
        raise ValueError("apparent_cross_survey_offset_mag must be finite")
    arr = []
    for x in internal_q0_flux_ratios:
        fx = _finite(x)
        if fx is not None and fx > 0.0:
            arr.append(fx)
    if len(arr) < min_cadences:
        return {
            "source_id": sid,
            "n_q0_cadences": len(arr),
            "verdict": "HOLD_INSUFFICIENT_Q0_CADENCES",
        }
    med = float(statistics.median(arr))
    signed_mags = sorted([-2.5 * math.log10(x / med) for x in arr])
    n = len(signed_mags)
    if off < 0.0:
        idx = max(0, min(n - 1, int(math.floor((1.0 - robust_quantile) * (n - 1)))))
        same_sign_exc = abs(min(0.0, signed_mags[idx]))
    elif off > 0.0:
        idx = max(0, min(n - 1, int(math.ceil(robust_quantile * (n - 1)))))
        same_sign_exc = max(0.0, signed_mags[idx])
    else:
        same_sign_exc = 0.0

    req = abs(off) * min_intra_survey_fraction
    supported = (abs(off) > 0.0) and (same_sign_exc >= req)
    return {
        "source_id": sid,
        "n_q0_cadences": n,
        "apparent_cross_survey_offset_mag": round(off, 4),
        "same_sign_internal_q0_excursion_mag": round(same_sign_exc, 4),
        "verdict": (
            "PASS_SAME_SIGN_INTRA_TESS_VARIABILITY"
            if supported
            else "NO_MATCHING_INTRA_TESS_VARIABILITY"
        ),
    }


def calibrate_ztf_2d_spatial_plane_loo(
    target_ccd_xy_px: Tuple[float, float],
    target_delta_mag: float,
    target_mag_err: float,
    peers_xy: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Fit a 2D spatial extinction/transparency plane across same-CCD same-expid
    field peers centered on the target pixel (x_t, y_t):
      delta_mag(x, y) = c0 + cx * (x - x_t)/1000 + cy * (y - y_t)/1000
    and evaluate exact leave-one-out (LOO) cross-validation residuals and
    empirical rank p-value for the target residual (pure Python stdlib).

    Each peer dict expects 'x', 'y', 'delta_mag' (optional 'mag_err').
    """
    tx = _finite(target_ccd_xy_px[0])
    ty = _finite(target_ccd_xy_px[1])
    tdm = _finite(target_delta_mag)
    terr = _finite(target_mag_err)
    if None in (tx, ty, tdm, terr) or terr <= 0.0:  # type: ignore[operator]
        raise ValueError("Invalid target coordinates, delta_mag, or mag_err")

    clean_peers: List[Tuple[float, float, float]] = []
    for p in peers_xy:
        px = _finite(p.get("x"))
        py = _finite(p.get("y"))
        pdm = _finite(p.get("delta_mag"))
        if px is not None and py is not None and pdm is not None:
            clean_peers.append(((px - tx) / 1000.0, (py - ty) / 1000.0, pdm))  # type: ignore[operator]
    n = len(clean_peers)
    if n < 5:
        raise ValueError(f"Need >= 5 valid spatial peers for 2D plane LOO calibration; got {n}")

    # Build X^T X and X^T y for full fit
    xtx = [[0.0] * 3 for _ in range(3)]
    xty = [0.0] * 3
    ys = [p[2] for p in clean_peers]
    for dxk, dyk, yk in clean_peers:
        row = (1.0, dxk, dyk)
        for i in range(3):
            xty[i] += row[i] * yk
            for j in range(3):
                xtx[i][j] += row[i] * row[j]

    inv_xtx = _invert_small_matrix(xtx)
    beta = _solve_linear_system(xtx, xty)
    if inv_xtx is None or beta is None:
        raise ValueError("Singular peer geometry for 2D spatial plane fit")

    c0, cx, cy = beta
    y_mean = sum(ys) / n
    sst = sum((y - y_mean) ** 2 for y in ys)
    sse_in = 0.0
    loo_resids: List[float] = []
    for dxk, dyk, yk in clean_peers:
        row = (1.0, dxk, dyk)
        yhat = c0 + cx * dxk + cy * dyk
        res = yk - yhat
        sse_in += res * res
        # Hat diagonal h_ii = row^T (X^T X)^-1 row -> exact LOO residual = res / (1 - h_ii)
        h_ii = sum(row[i] * sum(inv_xtx[i][j] * row[j] for j in range(3)) for i in range(3))
        if h_ii >= 1.0 - 1e-12:
            raise ValueError("Degenerate high-leverage peer in 2D LOO fit")
        loo_resids.append(res / (1.0 - h_ii))

    in_rms = math.sqrt(sse_in / n)
    s2_ols = sse_in / max(1, n - 3)
    c0_se = math.sqrt(max(0.0, s2_ols * inv_xtx[0][0]))
    in_r2 = (1.0 - sse_in / sst) if sst > 0.0 else 0.0

    sse_loo = sum(r * r for r in loo_resids)
    loo_rms = math.sqrt(sse_loo / n)
    loo_r2 = (1.0 - sse_loo / sst) if sst > 0.0 else 0.0

    target_resid = float(tdm - c0)  # type: ignore[operator]
    # Total prediction error combines target measurement err, plane intercept SE, and peer LOO RMS in quadrature
    total_pred_err = math.sqrt(float(terr) ** 2 + c0_se ** 2 + loo_rms ** 2)  # type: ignore[arg-type]
    target_z = target_resid / total_pred_err if total_pred_err > 0.0 else 0.0
    k_abs_ge = sum(1 for r in loo_resids if abs(r) >= abs(target_resid))
    emp_p_two = (k_abs_ge + 1.0) / (n + 1.0)

    return {
        "n_peers": n,
        "c0_predicted_at_target_mag": round(c0, 6),
        "c0_formal_se_mag": round(c0_se, 6),
        "cx_mag_per_kpx": round(cx, 6),
        "cy_mag_per_kpx": round(cy, 6),
        "in_sample_r_squared": round(in_r2, 4),
        "in_sample_rms_mag": round(in_rms, 6),
        "loo_cv_r_squared": round(loo_r2, 4),
        "loo_cv_rms_mag": round(loo_rms, 6),
        "target_2d_plane_residual_mag": round(target_resid, 6),
        "target_2d_plane_total_pred_err_mag": round(total_pred_err, 6),
        "target_2d_plane_z_sigma": round(target_z, 4),
        "target_empirical_p_two_sided": round(emp_p_two, 4),
    }


def vet_ztf_dr24_event(
    source_id: Any,
    expid: Any,
    catflags: int,
    infobits: int,
    magzprms: float,
    delta_mag: float,
    mag_err: float,
    edge_margin_pix: float,
    same_ccd_peer_deltas_mag: Sequence[float],
    max_magzprms: float = 0.10,
    min_edge_pix: float = 50.0,
    min_clean_peers: int = 10,
    min_peer_corrected_sigma: float = 5.0,
    allow_synthetic_expid: bool = False,
    baseline_mad_mag: Optional[float] = None,
    target_ccd_xy_px: Optional[Tuple[float, float]] = None,
    same_ccd_peers_xy: Optional[Sequence[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """
    Apply ZTF DR24 exposure-metadata and same-CCD peer controls:
      - catflags == 0 (strict clean extraction)
      - 0 <= INFOBITS < 33554432 (2^25), explicitly permitting benign low bits
      - 0 <= MAGZPRMS <= max_magzprms (default 0.10)
      - CCD edge margin >= min_edge_pix (default 50 px)
      - Explicit quadrature initial robust-z when baseline_mad_mag is provided:
        z_robust = delta_mag / sqrt(MAD_equiv^2 + mag_err^2)
      - >= min_clean_peers (default 10) same-CCD same-expid field peers with
        peer-median subtraction AND optional 2D spatial extinction plane LOO
        cross-validation when target_ccd_xy_px and same_ccd_peers_xy are provided.
    """
    sid = lossless_id(source_id)
    eid = lossless_id(expid, allow_label=allow_synthetic_expid)
    if isinstance(catflags, bool) or not isinstance(catflags, int) or catflags < 0:
        raise ValueError(f"Invalid unsigned catflags: {catflags!r}")
    if isinstance(infobits, bool) or not isinstance(infobits, int) or infobits < 0:
        raise ValueError(f"Invalid unsigned infobits: {infobits!r}")
    mzp = _finite(magzprms)
    dm = _finite(delta_mag)
    merr = _finite(mag_err)
    edge = _finite(edge_margin_pix)
    bmad = _finite(baseline_mad_mag) if baseline_mad_mag is not None else None

    flags: List[str] = []
    if catflags != 0:
        flags.append(f"ZTF_NONZERO_CATFLAGS_{catflags}")
    if infobits >= ZTF_DR24_BAD_INFOBITS_MIN:
        flags.append(f"ZTF_DR24_BAD_INFOBITS_GE_2P25_{infobits}")
    if mzp is None or mzp < 0.0 or mzp > max_magzprms:
        flags.append("ZTF_EXCESSIVE_OR_INVALID_MAGZPRMS")
    if edge is None or edge < min_edge_pix:
        flags.append(f"ZTF_CCD_EDGE_MARGIN_LT_{int(min_edge_pix)}PX")
    if dm is None or merr is None or merr <= 0.0:
        flags.append("ZTF_INVALID_MAG_OR_ERR")

    raw_quad_z: Optional[float] = None
    if dm is not None and merr is not None and merr > 0.0 and bmad is not None and bmad >= 0.0:
        denom = math.hypot(bmad, merr)
        raw_quad_z = (abs(dm) / denom) if denom > 0.0 else None

    peers = [p for p in (_finite(x) for x in same_ccd_peer_deltas_mag) if p is not None]
    n_peers = len(peers)
    peer_med: Optional[float] = float(statistics.median(peers)) if n_peers > 0 else None
    peer_mad: Optional[float] = (
        float(statistics.median([abs(p - peer_med) for p in peers])) * 1.4826
        if (n_peers > 0 and peer_med is not None)
        else None
    )

    corr_delta: Optional[float] = None
    corr_sigma: Optional[float] = None
    if dm is not None and merr is not None and merr > 0.0 and peer_med is not None and peer_mad is not None:
        corr_delta = float(dm - peer_med)
        eff_err = math.hypot(merr, peer_mad)
        corr_sigma = abs(corr_delta) / eff_err if eff_err > 0.0 else 0.0

    spatial_2d: Optional[Dict[str, Any]] = None
    if (
        target_ccd_xy_px is not None
        and same_ccd_peers_xy is not None
        and dm is not None
        and merr is not None
        and merr > 0.0
        and len(same_ccd_peers_xy) >= 5
    ):
        spatial_2d = calibrate_ztf_2d_spatial_plane_loo(target_ccd_xy_px, dm, merr, same_ccd_peers_xy)

    effective_sigma = abs(spatial_2d["target_2d_plane_z_sigma"]) if spatial_2d is not None else corr_sigma

    if n_peers < min_clean_peers:
        flags.append(f"ZTF_INSUFFICIENT_SAME_CCD_PEERS_{n_peers}_LT_{min_clean_peers}")
    elif effective_sigma is None or effective_sigma < min_peer_corrected_sigma:
        flags.append(f"ZTF_PEER_SUBTRACTED_BELOW_{min_peer_corrected_sigma:g}SIGMA")

    benign_low_infobits_preserved = (0 < infobits < ZTF_DR24_BAD_INFOBITS_MIN) and (len(flags) == 0)

    return {
        "source_id": sid,
        "expid": eid,
        "infobits": infobits,
        "benign_low_infobits_preserved": benign_low_infobits_preserved,
        "catflags": catflags,
        "magzprms": round(mzp, 4) if mzp is not None else None,
        "edge_margin_pix": round(edge, 2) if edge is not None else None,
        "raw_quadrature_robust_z": round(raw_quad_z, 4) if raw_quad_z is not None else None,
        "n_peers": n_peers,
        "peer_median_mag": round(peer_med, 4) if peer_med is not None else None,
        "peer_scaled_mad_mag": round(peer_mad, 4) if peer_mad is not None else None,
        "peer_corrected_delta_mag": round(corr_delta, 4) if corr_delta is not None else None,
        "peer_corrected_sigma": round(corr_sigma, 2) if corr_sigma is not None else None,
        "spatial_2d_plane_loo": spatial_2d,
        "flags": flags,
        "verdict": "PASS_CLEAN_ZTF_EVENT" if len(flags) == 0 else "REJECT_ZTF_ARTIFACT_OR_UNCONFIRMED",
    }


def vet_neowise_exposures(
    source_id: Any,
    exposures: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Filter NEOWISE single-exposure rows using Cutri et al. (2015) Sec II.3a:
      qual_frame > 0 AND qi_fact > 0 AND saa_sep > 0 AND moon_masked in {'00', '0'}.
    Accepts string '00', string '0', or integer 0 (which CSV/TAP parsers
    produce when coercing '00' to numeric) while rejecting booleans, None,
    and any nonzero moon mask. Performs frame-level quality screening only;
    paired field-star controls and star-centered unWISE W3 PSF attribution
    are separate steps.
    """
    sid = lossless_id(source_id)
    if len(exposures) == 0:
        return {
            "source_id": sid,
            "n_input": 0,
            "n_clean": 0,
            "n_rejected": 0,
            "rejection_breakdown_nonexclusive": {},
            "verdict": "HOLD_NO_EXPOSURES",
        }
    kept: List[Dict[str, Any]] = []
    reason_counts = {
        "qual_frame_le_0": 0,
        "qi_fact_le_0": 0,
        "saa_sep_le_0": 0,
        "moon_masked_nonzero": 0,
    }
    for row in exposures:
        qf = _finite(row.get("qual_frame"))
        qi = _finite(row.get("qi_fact"))
        saa = _finite(row.get("saa_sep"))
        mm_raw = row.get("moon_masked")
        if isinstance(mm_raw, bool) or mm_raw is None:
            mm_ok = False
        elif isinstance(mm_raw, int):
            mm_ok = (mm_raw == 0)
        else:
            mm_s = str(mm_raw).strip()
            mm_ok = mm_s in ("00", "0")
        bad = False
        if qf is None or qf <= 0.0:
            reason_counts["qual_frame_le_0"] += 1
            bad = True
        if qi is None or qi <= 0.0:
            reason_counts["qi_fact_le_0"] += 1
            bad = True
        if saa is None or saa <= 0.0:
            reason_counts["saa_sep_le_0"] += 1
            bad = True
        if not mm_ok:
            reason_counts["moon_masked_nonzero"] += 1
            bad = True
        if not bad:
            kept.append(row)
    return {
        "source_id": sid,
        "n_input": len(exposures),
        "n_clean": len(kept),
        "n_rejected": len(exposures) - len(kept),
        "rejection_breakdown_nonexclusive": reason_counts,
        "verdict": "PASS_CLEAN_FRAME_QUALITY" if len(kept) > 0 else "REJECT_ALL_NEOWISE_BAD_FRAMES",
    }


# =============================================================================
# SYNTHETIC UNIT REGRESSION SUITE (26 TESTS EXERCISING ALL V2 UPGRADES)
# =============================================================================
def run_self_test() -> int:
    """Run 26 synthetic unit regression checks exercising all five pillars and v1.2.0 upgrades."""
    t0 = time.perf_counter()
    results: List[Tuple[str, bool, str]] = []

    # 1A. Pillar 1 Trap: exact transit_id matching on flat G +0.095 mag vs -7.10 mag BP
    g_flat = [{"mjd": 58000.0 + 30.0 * k, "mag": 21.000, "raw_status_u64": 0, "transit_id": 1000 + k} for k in range(11)]
    g_flat[5]["mag"] = 21.095
    bp_spike = [{"mjd": 58000.0 + 30.0 * k + 0.0004, "mag": 20.880, "raw_status_u64": 0, "transit_id": 1000 + k} for k in range(11)]
    bp_spike[5]["mag"] = 13.780
    r1a = vet_gaia_bprp_same_transit("6881224360577942272", g_flat, bp_spike, band_label="BP")
    results.append((
        "Pillar1_Trap_ExactTransitID_BP_7p1mag",
        r1a["veto_triggered"] and r1a["n_unflagged_spikes_rejected"] == 1 and r1a["rejected_epochs"][0]["match_mode"] == "TRANSIT_ID",
        f"rejected={r1a['n_unflagged_spikes_rejected']}",
    ))

    # 1B. Pillar 1 Strict transit_id Null-G Hold: NEVER falls back to 0.074 d twin-FoV G!
    g_twinfov = [{"mjd": 58000.0 + 30.0 * k, "mag": 20.000, "raw_status_u64": 0, "transit_id": 5000 + k} for k in range(10)]
    g_twinfov[4]["mag"] = None  # Null G on exact transit_id 5004!
    g_twinfov.append({"mjd": 58120.0740, "mag": 20.010, "raw_status_u64": 0, "transit_id": 9999})  # Twin FoV 0.074 d away
    bp_nullg = [{"mjd": 58000.0 + 30.0 * k + 0.0003, "mag": 20.100, "raw_status_u64": 0, "transit_id": 5000 + k} for k in range(10)]
    bp_nullg[4]["mag"] = 15.100
    r1b_null = vet_gaia_bprp_same_transit("4949709672724874112", g_twinfov, bp_nullg, band_label="BP", dt_same_transit_days=0.15)
    results.append((
        "Pillar1_StrictTransitID_NullG_NoTwinFoVFallback",
        (not r1b_null["veto_triggered"])
        and r1b_null["verdict"] == "HOLD_NO_G"
        and r1b_null["held_no_g_epochs"][0]["reason"] == "HOLD_NULL_G_ON_MATCHED_TRANSIT_ID",
        f"verdict={r1b_null['verdict']}, reason={r1b_null['held_no_g_epochs'][0]['reason'] if r1b_null['held_no_g_epochs'] else None}",
    ))

    # 1C. Pillar 1 Ambiguous multi-G time-window fallback (transit_id absent) fails closed to HOLD_NO_G!
    g_amb = [{"mjd": 58000.0 + 20.0 * k, "mag": 18.0, "raw_status_u64": 0} for k in range(8)]
    g_amb.append({"mjd": 58060.001, "mag": 18.02, "raw_status_u64": 0})  # Second G within 0.002 d of mjd=58060
    bp_amb = [{"mjd": 58000.0 + 20.0 * k + 0.0005, "mag": 18.2, "raw_status_u64": 0} for k in range(8)]
    bp_amb[3]["mag"] = 15.0
    r1c_amb = vet_gaia_bprp_same_transit("6080590023647653504", g_amb, bp_amb, band_label="BP")
    results.append((
        "Pillar1_AmbiguousTimeWindowFallback_FailClosed",
        (not r1c_amb["veto_triggered"])
        and r1c_amb["verdict"] == "HOLD_NO_G"
        and r1c_amb["held_no_g_epochs"][0]["match_mode"] == "AMBIGUOUS_TIME_WINDOW",
        f"verdict={r1c_amb['verdict']}, mode={r1c_amb['held_no_g_epochs'][0]['match_mode'] if r1c_amb['held_no_g_epochs'] else None}",
    ))

    # 1D. Pillar 1 Native DR4 3-Regime Flag Decoding (T2_01 Bit 6 caught, T2_02 Bit 7 retained -> G catches, Real RR Bit 7 preserved!)
    def _mk_ccd(bp_f: int = 3584, rp_f: int = 3584) -> List[int]:
        return [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, bp_f, rp_f]
    dec_t2_01 = classify_gaia_dr4_epoch_flags(8368, _mk_ccd(3648, 3648), [0, 0], "BP", "hardware_clean_keep_bit7")
    dec_t2_02_r2 = classify_gaia_dr4_epoch_flags(8240, _mk_ccd(3584, 3712), [0, 0], "RP", "hardware_clean_keep_bit7")
    dec_t2_02_r3 = classify_gaia_dr4_epoch_flags(8240, _mk_ccd(3584, 3712), [0, 0], "RP", "strict_all_dpac_zero")
    g_rr = [{"mjd": 58000.0 + 15.0 * k, "mag": 16.0, "transit_id": 7000 + k, "transit_acq_flags": 8368, "phot_ccd_proc_flags": _mk_ccd()} for k in range(10)]
    bp_rr = [{"mjd": 58000.0 + 15.0 * k + 0.0002, "mag": 16.2, "transit_id": 7000 + k, "transit_acq_flags": 8368, "phot_ccd_proc_flags": _mk_ccd(), "xp_ccd_info_flags": [0, 0]} for k in range(10)]
    g_rr[5]["mag"] = 14.70   # Real -1.30 mag pulsation / outburst
    bp_rr[5]["mag"] = 14.60  # Real -1.60 mag excursion carrying DPAC Bit 7 (3712 = 3584 | 128)!
    bp_rr[5]["phot_ccd_proc_flags"] = _mk_ccd(3712, 3584)
    r1d_nat = vet_gaia_bprp_same_transit("56432812252725760", g_rr, bp_rr, band_label="BP", dpac_flag_regime="hardware_clean_keep_bit7")
    results.append((
        "Pillar1_NativeDR4_3Regime_Bit6Rejected_Bit7RealPreserved",
        (not dec_t2_01["pass_regime"])
        and dec_t2_02_r2["pass_regime"]
        and (not dec_t2_02_r3["pass_regime"])
        and (not r1d_nat["veto_triggered"])
        and r1d_nat["n_bit7_preserved_excursions"] == 1,
        f"t2_01_r2={dec_t2_01['pass_regime']}, t2_02_r2={dec_t2_02_r2['pass_regime']}, b7_pres={r1d_nat['n_bit7_preserved_excursions']}",
    ))

    # 1E. Pillar 1 Extreme-Red Mira Rescue via DR4 v3.5 ZPs (4040976850223543936, BP-RP=+6.04, f_BP=0.00636)
    f_bp_mira = estimate_band_flux_fraction_from_color(6.0417, "BP")
    g_mira = [{"mjd": 58100.0 + 20.0 * k, "mag": 14.000, "raw_status_u64": 0, "transit_id": 8000 + k} for k in range(10)]
    bp_mira = [{"mjd": 58100.0 + 20.0 * k + 0.0003, "mag": 19.500, "raw_status_u64": 0, "transit_id": 8000 + k} for k in range(10)]
    # Sustained 2-epoch brightening (n_near = 2) with -1.588 mag BP and tiny +0.011 mag G (fixed flags Branch b; Eq. 1 rescues!)
    bp_mira[4]["mag"] = 17.912
    bp_mira[5]["mjd"] = bp_mira[4]["mjd"] + 0.074
    bp_mira[5]["mag"] = 18.400
    g_mira[4]["mag"] = 14.0113
    g_mira[5]["mjd"] = bp_mira[5]["mjd"] - 0.0003
    r1e_fix = vet_gaia_bprp_same_transit("4040976850223543936", g_mira, bp_mira, band_label="BP")
    r1e_col = vet_gaia_bprp_same_transit("4040976850223543936", g_mira, bp_mira, band_label="BP", bp_rp_mag=6.0417)
    results.append((
        "Pillar1_ExtremeRedMira_DR4v35_ColorEq1_Rescue",
        abs(f_bp_mira - 0.0064) < 0.0005 and r1e_fix["veto_triggered"] and (not r1e_col["veto_triggered"]),
        f"f_bp={f_bp_mira:.5f}, fixed={r1e_fix['verdict']}, color={r1e_col['verdict']}",
    ))

    # 1F. Pillar 1 Explicit UNASSESSABLE_COLOR_BLIND when require_color_assessment=True and color/flux absent
    r1f_unass = vet_gaia_bprp_same_transit("6881224360577942272", g_flat, bp_spike, band_label="BP", require_color_assessment=True)
    results.append((
        "Pillar1_ColorRequired_FailClosed_Unassessable",
        r1f_unass["verdict"] == "UNASSESSABLE_COLOR_BLIND" and r1f_unass["n_unassessable_color_blind"] == 1,
        f"verdict={r1f_unass['verdict']}",
    ))

    # 1G. Pillar 1 Veto-Eligible Simultaneous Outburst Preserved + Red-Star Blue Flare Preserved
    g_elig = [{"mjd": 58000.0 + 25.0 * k, "mag": 16.000, "raw_status_u64": 0, "transit_id": 2000 + k} for k in range(12)]
    bp_elig = [{"mjd": 58000.0 + 25.0 * k + 0.0003, "mag": 16.200, "raw_status_u64": 0, "transit_id": 2000 + k} for k in range(12)]
    g_elig[6]["mag"] = 14.900
    bp_elig[6]["mag"] = 14.400
    r1g = vet_gaia_bprp_same_transit("56432812252725760", g_elig, bp_elig, band_label="BP")
    g_mdw = [{"mjd": 58100.0 + 20.0 * k, "mag": 17.000, "raw_status_u64": 0, "transit_id": 3000 + k} for k in range(10)]
    bp_mdw = [{"mjd": 58100.0 + 20.0 * k + 0.0003, "mag": 19.500, "raw_status_u64": 0, "transit_id": 3000 + k} for k in range(10)]
    bp_mdw[4]["mag"] = 18.000
    g_mdw[4]["mag"] = 16.877
    r1g2 = vet_gaia_bprp_same_transit("56432812252725760", g_mdw, bp_mdw, band_label="BP", band_flux_fraction_of_g=0.04)
    results.append((
        "Pillar1_Controls_SimultaneousOutburst_and_RedStarFlare",
        (not r1g["veto_triggered"]) and r1g["n_eligible_excursions_preserved"] == 1
        and (not r1g2["veto_triggered"]) and r1g2["n_eligible_excursions_preserved"] == 1,
        f"outburst={r1g['verdict']}, flare={r1g2['verdict']}",
    ))

    # 1H. Pillar 1 Fail-Closed on Missing Status & Bit-7 Legacy Contrast
    bp_nostat = [{"mjd": 58000.0 + 10.0 * k, "mag": 20.0} for k in range(6)]
    r1h_ms = vet_gaia_bprp_same_transit("6881224360577942272", g_flat, bp_nostat)
    bp_bit7 = [{"mjd": 58100.0 + 20.0 * k, "mag": 16.1204, "raw_status_u64": 0} for k in range(10)]
    bp_bit7[3] = {"mjd": 58160.0, "mag": 16.5133, "raw_status_u64": 1 << 7}
    r1h_b7 = vet_gaia_bprp_same_transit("6474619050752830592", g_flat, bp_bit7, band_label="BP")
    results.append((
        "Pillar1_FailClosedMissingStatus_and_LegacyBit7Excluded",
        r1h_ms["verdict"] == "HOLD_MISSING_QUALITY_FLAGS" and r1h_b7["n_dpac_flagged_bprp"] == 1 and (not r1h_b7["veto_triggered"]),
        f"missing={r1h_ms['verdict']}, b7_flagged={r1h_b7['n_dpac_flagged_bprp']}",
    ))

    # 2A. Pillar 2 S110 Same-FFI Common-Mode & WCS Shift: 2915587528976642560
    r2a = vet_tess_shared_shutter_and_wings(
        source_id="2915587528976642560",
        target_ra_deg=87.5061,
        target_dec_deg=-23.7044,
        target_g_mag=12.90,
        event_flux_eps=270.2,
        baseline_flux_eps=1000.0,
        quality_flag=0,
        event_ffi_file="tess2026319182904-s0110-2-4-0312-s_ffi",
        wcs_shift_pix=2.198,
        same_ffi_controls=[
            {
                "source_id": "SYNTH_CTRL_122AS",
                "ffi_file": "tess2026319182904-s0110-2-4-0312-s_ffi",
                "sep_arcsec": 122.86,
                "relative_flux": 0.0484,
                "robust_z": -108.68,
                "midpoint_delta_s": 0.0,
            }
        ],
    )
    results.append((
        "Pillar2_Trap_S110_SameFFI_WCS",
        r2a["verdict"] == "REJECT_INSTRUMENTAL_OR_OFFTARGET"
        and "SAME_FFI_COMMON_MODE_CONTROL_COINCIDENCE" in r2a["flags"]
        and "WCS_POINTING_SHIFT_GT_0.50PX" in r2a["flags"],
        f"flags={len(r2a['flags'])}",
    ))

    # 2B. Pillar 2 S110 Reproducible 7x7 Shift+Amplitude Forward Model (2.1 px shift recovers A~0.95 & cuts Q > 90%!)
    quiet_7x7 = [
        [1000.0 * math.exp(-0.5 * (((x - 3.0) ** 2 + (y - 3.0) ** 2) / (0.85 ** 2))) for x in range(7)]
        for y in range(7)
    ]
    shifted_ev = [
        [
            0.93 * 1000.0 * math.exp(-0.5 * (((x - 5.0) ** 2 + (y - 2.4) ** 2) / (0.85 ** 2)))
            + 254.0 - 2.3 * (x - 3.0) - 0.2 * (y - 3.0)
            for x in range(7)
        ]
        for y in range(7)
    ]
    r2b_7x7 = fit_tess_7x7_shift_amplitude(shifted_ev, quiet_7x7, wcs_delta_xy_pix=(2.04, -0.64))
    results.append((
        "Pillar2_S110_7x7_ShiftAmplitude_ForwardModel",
        r2b_7x7["verdict"] == "POINTING_SHIFT_RECOVERED"
        and r2b_7x7["chi2_reduction_vs_attenuation_pct"] >= 90.0
        and abs(r2b_7x7["model_shift_and_amplitude"]["recovered_amplitude_scale"] - 0.93) < 0.08
        and r2b_7x7["wcs_shift_discrepancy_px"] < 0.30,
        f"A={r2b_7x7['model_shift_and_amplitude']['recovered_amplitude_scale']}, Qred={r2b_7x7['chi2_reduction_vs_attenuation_pct']}%",
    ))

    # 2C. Pillar 2 Wide-Wing 73.29" & 60.037" Held + Difference-Image Centroid Off-Target Kill
    r2c1 = vet_tess_shared_shutter_and_wings(
        source_id="5941474521131025280",
        target_ra_deg=245.8533,
        target_dec_deg=-48.6910,
        target_g_mag=13.072,
        event_flux_eps=920.0,
        baseline_flux_eps=1000.0,
        quality_flag=0,
        wcs_shift_pix=0.05,
        gaia_neighbors_90as=[{"source_id": "5941474585523340672", "sep_arcsec": 73.293, "phot_g_mean_mag": 13.030}],
    )
    r2c2 = vet_tess_shared_shutter_and_wings(
        source_id="5918313308663884928",
        target_ra_deg=269.4207,
        target_dec_deg=-58.5521,
        target_g_mag=12.611,
        event_flux_eps=950.0,
        baseline_flux_eps=1000.0,
        quality_flag=0,
        wcs_shift_pix=0.05,
        gaia_neighbors_90as=[{"source_id": "5918313239944400768", "sep_arcsec": 60.037, "phot_g_mean_mag": 13.20}],
    )
    r2c3 = vet_tess_shared_shutter_and_wings(
        source_id="5941474521131025280",
        target_ra_deg=245.8533,
        target_dec_deg=-48.6910,
        target_g_mag=13.072,
        event_flux_eps=920.0,
        baseline_flux_eps=1000.0,
        quality_flag=0,
        signed_pixel_centroid_offset_pix=1.62,
    )
    results.append((
        "Pillar2_WideWing_60_90as_Held_and_DiffImageCentroidKill",
        r2c1["verdict"] == "HOLD_REQUIRE_DIFFERENCE_IMAGE_ATTRIBUTION"
        and r2c2["verdict"] == "HOLD_REQUIRE_DIFFERENCE_IMAGE_ATTRIBUTION"
        and r2c3["verdict"] == "REJECT_INSTRUMENTAL_OR_OFFTARGET",
        f"73as={r2c1['verdict']}, diff_cent={r2c3['verdict']}",
    ))

    # 2D. Pillar 2 S64 Negative Sky-Subtracted Flux + Spherical 0/360 RA Wrap Test
    r2d = vet_tess_shared_shutter_and_wings(
        source_id="5233834472477656960",
        target_ra_deg=177.4114,
        target_dec_deg=-70.2462,
        target_g_mag=11.138,
        event_flux_eps=-8698.32,
        baseline_flux_eps=6750.43,
        quality_flag=0,
    )
    sep_wrap = _angular_sep_arcsec(359.999, 0.0, 0.001, 0.0)
    results.append((
        "Pillar2_Trap_S64_NegativeFlux_and_RAWrap",
        "NONPHYSICAL_NEGATIVE_OR_ZERO_SKY_SUBTRACTED_FLUX" in r2d["flags"] and abs(sep_wrap - 7.2) < 1e-6,
        f"sep_wrap={sep_wrap:.4f}as",
    ))

    # 3A. Pillar 3 Silent-Zero IPD Trap & Empty ASA Fail-Closed
    r3a = vet_gaia_nss_ipd_asa_join(
        source_id="5948737826222192384",
        gaia_source_row={"ruwe": None, "ipd_frac_multi_peak": 0, "ipd_gof_harmonic_amplitude": float("nan"), "non_single_star": 1},
        asa_row={"source_id": "5948737826222192384", "ruwe": 1.7293, "ipd_frac_multi_peak": 7, "ipd_gof_harmonic_amplitude": 0.4770},
    )
    r3b = vet_gaia_nss_ipd_asa_join(
        source_id="5948737826222192384",
        gaia_source_row={"ruwe": None, "ipd_frac_multi_peak": 0, "non_single_star": 1},
        asa_row={},
    )
    results.append((
        "Pillar3_Trap_SilentZero_IPD_and_EmptyASAFailClosed",
        r3a["silent_zero_trap_caught"] and r3a["verdict"] == "FLAG_ASA_IPD_EXCEEDED" and r3b["verdict"] == "HOLD_ASA_DIAGNOSTICS_NULL",
        f"r3a={r3a['verdict']}, r3b={r3b['verdict']}",
    ))

    # 3B. Pillar 3 ASA Source-ID Parity Guard & Missing ASA Join Hold
    id_mismatch_caught = False
    try:
        vet_gaia_nss_ipd_asa_join("5948737826222192384", {"ruwe": None, "ipd_frac_multi_peak": 0}, {"source_id": "123456789012345678", "ipd_frac_multi_peak": 0})
    except ValueError:
        id_mismatch_caught = True
    r3c = vet_gaia_nss_ipd_asa_join("5948737826222192384", {"ruwe": None, "ipd_frac_multi_peak": 0, "non_single_star": 1}, None)
    results.append((
        "Pillar3_SourceIDParity_and_MissingASAHold",
        id_mismatch_caught and r3c["verdict"] == "HOLD_ASA_JOIN_REQUIRED",
        f"mismatch_caught={id_mismatch_caught}, hold={r3c['verdict']}",
    ))

    # 4A. Pillar 4 RVS Joint (Bit 20 & rv_validity_flag==True & inv==0): 5972624437134620416 (14/14!)
    rvs_5972 = [
        {
            "radial_velocity_status": GAIA_RVS_STATUS_BIT20_IS_AMBIGUOUS,
            "rv_validity_flag": True,
            "radial_velocity": -12.4 + 10.0 * ((k % 3) - 1),
            "rv_invalid_reason": 0,
            "ccd_status": 0,
        }
        for k in range(14)
    ]
    r4a = vet_gaia_rvs_bitmasks("5972624437134620416", rvs_5972, a0_mas=0.766, k1_kms=9.436)
    results.append((
        "Pillar4_Trap_RVS_JointBit20_ValidTrue_Inv0",
        r4a["bit20_three_mask_audit"]["epoch_bit20_valid_finite_inv0_count"] == 14
        and r4a["verdict"] == "FLAG_BIT20_AMBIGUOUS_OR_INVALID"
        and abs(r4a["bit54_coupling_audit"]["potential_astrom_shift_kms"] - 0.1118) < 0.0002,
        f"b20_valid_inv0=14, dv={r4a['bit54_coupling_audit']['potential_astrom_shift_kms']}",
    ))

    # 4B. Pillar 4 Bitwise rv_invalid_reason Catch (2050 = 2048|2 AND 514 AND 2; fixes == 2048 equality bug!)
    rvs_comp = [
        {"radial_velocity_status": GAIA_RVS_STATUS_BIT20_IS_AMBIGUOUS, "rv_validity_flag": False, "radial_velocity": 10.0, "rv_invalid_reason": 2050},
        {"radial_velocity_status": GAIA_RVS_STATUS_BIT20_IS_AMBIGUOUS, "rv_validity_flag": False, "radial_velocity": 11.0, "rv_invalid_reason": 514},
        {"radial_velocity_status": 0, "rv_validity_flag": False, "radial_velocity": 12.0, "rv_invalid_reason": 2},
    ]
    r4b_comp = vet_gaia_rvs_bitmasks("5339407689228145920", rvs_comp)
    results.append((
        "Pillar4_BitwiseInvalidReason_2050_514_2_Caught",
        r4b_comp["bit20_three_mask_audit"]["epoch_rv_invalid_bit11_bitwise_count"] == 1
        and r4b_comp["bit20_three_mask_audit"]["epoch_rv_invalid_any_nonzero_count"] == 3
        and r4b_comp["bit20_three_mask_audit"]["epoch_bit20_valid_finite_count"] == 0
        and r4b_comp["verdict"] == "FLAG_BIT20_AMBIGUOUS_OR_INVALID",
        f"bit11={r4b_comp['bit20_three_mask_audit']['epoch_rv_invalid_bit11_bitwise_count']}, any_nz={r4b_comp['bit20_three_mask_audit']['epoch_rv_invalid_any_nonzero_count']}",
    ))

    # 4C. Pillar 4 Clean Bit 54 == 0 Control + Effective max_source_bit20_fraction + String Bool Safety
    rvs_clean = [{"radial_velocity_status": 0, "rv_validity_flag": True, "radial_velocity": 15.2, "ccd_status": 0} for _ in range(10)]
    r4c1 = vet_gaia_rvs_bitmasks("5679165131571196288", rvs_clean)
    rvs_sb2 = [{"radial_velocity_status": (GAIA_RVS_STATUS_BIT20_IS_AMBIGUOUS if k == 0 else 0), "rv_validity_flag": "True", "radial_velocity": 22.0} for k in range(10)]
    r4c2 = vet_gaia_rvs_bitmasks("5679165131571196288", rvs_sb2, max_source_bit20_fraction=0.20)
    rvs_empty_rv = [{"radial_velocity_status": 0, "rv_validity_flag": "False", "radial_velocity": None}]
    r4c3 = vet_gaia_rvs_bitmasks("5679165131571196288", rvs_empty_rv)
    results.append((
        "Pillar4_Controls_Clean_SB2Cap_and_StrictBool",
        r4c1["verdict"] == "PASS_USABLE_BIT54_CLEAR_RVS_EPOCHS"
        and r4c2["verdict"] == "PASS_USABLE_BIT54_CLEAR_RVS_EPOCHS"
        and r4c3["verdict"] == "NO_QUALIFIED_RVS_EPOCHS",
        f"clean={r4c1['verdict']}, sb2={r4c2['verdict']}",
    ))

    # 4D. Pillar 4 All-Usable Bit 54 Hold + Fail-Closed Missing RVS Flags
    rvs_b54 = [{"radial_velocity_status": GAIA_RVS_STATUS_BIT54_ASTROMETRIC_CORRECTED, "rv_validity_flag": True, "radial_velocity": 12.0} for _ in range(6)]
    r4d1 = vet_gaia_rvs_bitmasks("4676048203599192064", rvs_b54, a0_mas=0.766, k1_kms=9.436)
    r4d2 = vet_gaia_rvs_bitmasks("5679165131571196288", [{"radial_velocity": 10.0}])
    results.append((
        "Pillar4_Bit54AllUsableHold_and_FailClosedMissing",
        r4d1["verdict"] == "HOLD_ALL_USABLE_EPOCHS_BIT54_CORRECTED" and r4d2["verdict"] == "HOLD_MISSING_RVS_FLAGS",
        f"b54={r4d1['verdict']}, miss={r4d2['verdict']}",
    ))

    # 5A. Pillar 5 TESS QLP/TIC Sign-Consistent Check (Rejects Flat AND Opposite-Sign!)
    r5a_flat = vet_tess_qlp_tic_zeropoint(
        source_id="5025084081026682880",
        apparent_cross_survey_offset_mag=-0.505,
        internal_q0_flux_ratios=[1.000, 1.012, 0.994, 1.008, 1.110, 0.988, 1.002],
    )
    r5a_opp = vet_tess_qlp_tic_zeropoint(
        source_id="5025084081026682880",
        apparent_cross_survey_offset_mag=-0.505,
        internal_q0_flux_ratios=[1.0, 1.0, 1.0, 1.0, 0.5],
    )
    results.append((
        "Pillar5_Trap_TESS_QLP_Flat_and_OppositeSignRejected",
        r5a_flat["verdict"] == "NO_MATCHING_INTRA_TESS_VARIABILITY"
        and r5a_opp["verdict"] == "NO_MATCHING_INTRA_TESS_VARIABILITY",
        f"flat={r5a_flat['verdict']}, opp={r5a_opp['verdict']}",
    ))

    # 5B. Pillar 5 ZTF DR24 Quadrature Robust-Z (10.18 sigma) & Exact 18-Peer Median (2.49 sigma)
    peers_18_exact = [
        0.0563, 0.1004, 0.0892, 0.0787, 0.0878, 0.1070, 0.1227, 0.1078, 0.0701,
        0.0772, 0.1895, 0.1499, 0.1787, 0.1659, 0.0995, 0.1276, 0.1142, 0.2395,
    ]
    r5b_cat = vet_ztf_dr24_event(
        source_id="4004621326333259264",
        expid="320253966",
        catflags=0,
        infobits=33554433,
        magzprms=0.1108,
        delta_mag=0.217442,
        mag_err=0.014168,
        edge_margin_pix=408.85,
        same_ccd_peer_deltas_mag=peers_18_exact,
        baseline_mad_mag=0.015979,
    )
    r5b_nat = vet_ztf_dr24_event(
        source_id="4004621326333259264",
        expid="320253966",
        catflags=0,
        infobits=33554433,
        magzprms=0.1108,
        delta_mag=0.21042,
        mag_err=0.0200,
        edge_margin_pix=408.85,
        same_ccd_peer_deltas_mag=peers_18_exact,
    )
    results.append((
        "Pillar5_Trap_ZTF_Quadrature10p18_and_18Peers2p49",
        abs(r5b_cat["raw_quadrature_robust_z"] - 10.1821) < 0.01
        and abs(r5b_nat["peer_corrected_delta_mag"] - 0.1030) <= 0.0002
        and abs(r5b_nat["peer_corrected_sigma"] - 2.49) <= 0.02,
        f"quad_z={r5b_cat['raw_quadrature_robust_z']}, peer_sig={r5b_nat['peer_corrected_sigma']}",
    ))

    # 5C. Pillar 5 ZTF DR24 2D Spatial Extinction Plane LOO Regression (realistic ~0.012 mag peer scatter)
    tx, ty = 408.849, 2204.3469
    synth_plane_peers = [
        {"x": 150.0, "y": 1896.0, "delta_mag": 0.233},
        {"x": 512.0, "y": 1882.0, "delta_mag": 0.175},
        {"x": 622.0, "y": 2186.0, "delta_mag": 0.174},
        {"x": 900.0, "y": 1500.0, "delta_mag": 0.145},
        {"x": 1200.0, "y": 1200.0, "delta_mag": 0.080},
        {"x": 1400.0, "y": 2000.0, "delta_mag": 0.119},
        {"x": 1650.0, "y": 1600.0, "delta_mag": 0.055},
        {"x": 1800.0, "y": 1100.0, "delta_mag": 0.042},
        {"x": 800.0, "y": 2400.0, "delta_mag": 0.168},
        {"x": 1100.0, "y": 2600.0, "delta_mag": 0.171},
        {"x": 1500.0, "y": 2500.0, "delta_mag": 0.106},
        {"x": 1900.0, "y": 2100.0, "delta_mag": 0.073},
    ]
    r5c_2d = calibrate_ztf_2d_spatial_plane_loo((tx, ty), 0.21042, 0.0200, synth_plane_peers)
    r5c_e2e = vet_ztf_dr24_event(
        source_id="4004621326333259264",
        expid="320253966",
        catflags=0,
        infobits=0,
        magzprms=0.05,
        delta_mag=0.21042,
        mag_err=0.0200,
        edge_margin_pix=408.85,
        same_ccd_peer_deltas_mag=[p["delta_mag"] for p in synth_plane_peers],
        target_ccd_xy_px=(tx, ty),
        same_ccd_peers_xy=synth_plane_peers,
    )
    results.append((
        "Pillar5_ZTF_2D_SpatialPlane_LOO_Calibration",
        r5c_2d["loo_cv_r_squared"] > 0.90
        and abs(r5c_2d["target_2d_plane_z_sigma"]) < 0.50
        and r5c_2d["target_empirical_p_two_sided"] > 0.50,
        f"R2_loo={r5c_2d['loo_cv_r_squared']}, z={r5c_2d['target_2d_plane_z_sigma']}, p={r5c_2d['target_empirical_p_two_sided']}",
    ))
    results.append((
        "Pillar5_ZTF_2D_LOO_EndToEnd_VetRejection",
        r5c_e2e["verdict"] == "REJECT_ZTF_ARTIFACT_OR_UNCONFIRMED"
        and r5c_e2e["spatial_2d_plane_loo"] is not None
        and "ZTF_PEER_SUBTRACTED_BELOW_5SIGMA" in r5c_e2e["flags"],
        f"verdict={r5c_e2e['verdict']}, z_2d={r5c_e2e['spatial_2d_plane_loo']['target_2d_plane_z_sigma']}",
    ))

    # 5D. Pillar 5 ZTF DR24 Benign Low INFOBITS (< 2^25) Preserved
    r5d_ok = vet_ztf_dr24_event(
        source_id="56432812252725760",
        expid="SYNTH_EXPID_LOWBIT_001",
        catflags=0,
        infobits=1,
        magzprms=0.018,
        delta_mag=-0.85,
        mag_err=0.015,
        edge_margin_pix=450.0,
        same_ccd_peer_deltas_mag=[0.002, -0.003, 0.001, -0.004, 0.005, 0.000, -0.002, 0.003, -0.001, 0.004, 0.002, -0.002],
        allow_synthetic_expid=True,
    )
    results.append((
        "Pillar5_Control_ZTF_Benign_Low_INFOBITS",
        r5d_ok["verdict"] == "PASS_CLEAN_ZTF_EVENT" and r5d_ok["benign_low_infobits_preserved"],
        r5d_ok["verdict"],
    ))

    # 5E. Pillar 5 NEOWISE Frame Quality (String '00', '0', Int 0 Accepted + Empty Hold + Bool Rejected)
    r5e = vet_neowise_exposures(
        source_id="5738295836120508800",
        exposures=[
            {"qual_frame": 10, "qi_fact": 1.0, "saa_sep": 25.0, "moon_masked": "00"},
            {"qual_frame": 10, "qi_fact": 1.0, "saa_sep": 25.0, "moon_masked": "0"},
            {"qual_frame": 10, "qi_fact": 1.0, "saa_sep": 25.0, "moon_masked": 0},
            {"qual_frame": 10, "qi_fact": 1.0, "saa_sep": 25.0, "moon_masked": False},  # bool rejected!
            {"qual_frame": 0, "qi_fact": 1.0, "saa_sep": 25.0, "moon_masked": "00"},
            {"qual_frame": 10, "qi_fact": 0.0, "saa_sep": 25.0, "moon_masked": "00"},
            {"qual_frame": 10, "qi_fact": 1.0, "saa_sep": -5.0, "moon_masked": "00"},
            {"qual_frame": 10, "qi_fact": 1.0, "saa_sep": 25.0, "moon_masked": "11"},
        ],
    )
    r5e_empty = vet_neowise_exposures("5738295836120508800", [])
    results.append((
        "Pillar5_Trap_NEOWISE_ConsistentMoonMasked_and_Empty",
        r5e["n_clean"] == 3 and r5e["n_rejected"] == 5 and r5e_empty["verdict"] == "HOLD_NO_EXPOSURES",
        f"kept={r5e['n_clean']}/8, empty={r5e_empty['verdict']}",
    ))

    # 6. Core Strict Lossless Identifier & Bitmask Guard
    bad_id_rejected = True
    for bad in (float(2**53 + 1), True, "1.23e18", -5, ""):
        try:
            lossless_id(bad)
            bad_id_rejected = False
        except ValueError:
            pass
    results.append(("Core_LosslessID_StrictValidation", bad_id_rejected, "all unsafe forms rejected"))

    # 7. Core DR4 v3.5 Passband Monotonicity & Zeropoint Check
    f_a0 = estimate_band_flux_fraction_from_color(0.2596, "BP")
    f_m4 = estimate_band_flux_fraction_from_color(2.2465, "BP")
    f_m4_rp = estimate_band_flux_fraction_from_color(2.2465, "RP")
    results.append((
        "Core_DR4v35_ColorFluxShare_Monotonic_SumToOne",
        (0.55 < f_a0 < 0.60) and (0.15 < f_m4 < 0.20) and abs((f_m4 + f_m4_rp) - 1.0) < 1e-12,
        f"f_BP(A0)={f_a0:.4f}, f_BP(M4)={f_m4:.4f}",
    ))

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"gaia_dr4_multisurvey_vet_kit.py v{__version__} --self-test ({n_pass}/{len(results)} synthetic unit tests PASS in {elapsed_ms:.2f} ms)")
    for name, ok, detail in results:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    return 0 if n_pass == len(results) else 1


def _load_json_strict(path: str) -> Any:
    def _reject_constant(val: str) -> Any:
        raise ValueError(f"Non-standard JSON constant rejected: {val}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f, parse_constant=_reject_constant)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="5-pillar Gaia DR4 & multi-survey artifact screening toolkit (pure Python 3 stdlib)."
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run built-in synthetic unit regression suite across all 5 pillars.",
    )
    parser.add_argument(
        "--audit-json",
        type=str,
        default=None,
        help="Optional JSON payload with top-level keys from {bprp, tess, tess_7x7, asa_ipd, rvs, tess_zp, ztf, ztf_2d_loo, neowise}.",
    )
    args = parser.parse_args(argv)

    if args.self_test or args.audit_json is None:
        return run_self_test()

    payload = _load_json_strict(args.audit_json)
    if not isinstance(payload, dict):
        raise ValueError("Audit JSON payload must be a top-level object")
    allowed = {"bprp", "tess", "tess_7x7", "asa_ipd", "rvs", "tess_zp", "ztf", "ztf_2d_loo", "neowise"}
    unknown = sorted(set(payload.keys()) - allowed)
    if unknown:
        raise ValueError(f"Unknown top-level audit JSON keys: {unknown}")

    out: Dict[str, Any] = {"toolkit_version": __version__, "results": {}}
    if "bprp" in payload:
        out["results"]["bprp"] = vet_gaia_bprp_same_transit(**payload["bprp"])
    if "tess" in payload:
        out["results"]["tess"] = vet_tess_shared_shutter_and_wings(**payload["tess"])
    if "tess_7x7" in payload:
        out["results"]["tess_7x7"] = fit_tess_7x7_shift_amplitude(**payload["tess_7x7"])
    if "asa_ipd" in payload:
        out["results"]["asa_ipd"] = vet_gaia_nss_ipd_asa_join(**payload["asa_ipd"])
    if "rvs" in payload:
        out["results"]["rvs"] = vet_gaia_rvs_bitmasks(**payload["rvs"])
    if "tess_zp" in payload:
        out["results"]["tess_zp"] = vet_tess_qlp_tic_zeropoint(**payload["tess_zp"])
    if "ztf" in payload:
        out["results"]["ztf"] = vet_ztf_dr24_event(**payload["ztf"])
    if "ztf_2d_loo" in payload:
        out["results"]["ztf_2d_loo"] = calibrate_ztf_2d_spatial_plane_loo(**payload["ztf_2d_loo"])
    if "neowise" in payload:
        out["results"]["neowise"] = vet_neowise_exposures(**payload["neowise"])
    print(json.dumps(out, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
