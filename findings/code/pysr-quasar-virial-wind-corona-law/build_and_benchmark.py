import os, json
import numpy as np
import pandas as pd
from io import StringIO
from astropy.cosmology import FlatLambdaCDM
from astropy.coordinates import SkyCoord
import astropy.units as u
from sklearn.model_selection import StratifiedKFold
from sklearn.linear_model import LinearRegression

cosmo = FlatLambdaCDM(H0=70.0, Om0=0.3)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
C_KMS = 299792.458
LOG_H_EVS = np.log10(4.135667696e-15)  # erg/s/eV -> erg/s/Hz

def load_tsv(path):
    with open(path) as f:
        lines = [l for l in f if l.strip() and not l.startswith('#')]
    return pd.read_csv(StringIO(lines[0] + '\n' + '\n'.join(lines[3:])), sep='\t', low_memory=False)

def num(s):
    return pd.to_numeric(s, errors='coerce')

def add_derived_features(df, ra_col, dec_col, z_col, logfuv_col=None, logfx_col=None, logluv_col=None, loglx_col=None):
    out = df.copy()
    z = num(out[z_col]).values
    out['z_clean'] = z
    dl_cm = np.full(len(out), np.nan)
    ok_z = np.isfinite(z) & (z > 0.001)
    dl_cm[ok_z] = cosmo.luminosity_distance(z[ok_z]).to(u.cm).value
    log4piDL2 = np.log10(4.0 * np.pi * dl_cm**2)
    out['log4piDL2'] = log4piDL2

    if logfuv_col is not None:
        out['logFUV_c'] = num(out[logfuv_col])
        out['logFX_c'] = num(out[logfx_col])
        out['logLUV_c'] = out['logFUV_c'] + log4piDL2
        out['logLX_c'] = out['logFX_c'] + log4piDL2
    else:
        out['logLUV_c'] = num(out[logluv_col])
        out['logLX_c'] = num(out[loglx_col])
        out['logFUV_c'] = out['logLUV_c'] - log4piDL2
        out['logFX_c'] = out['logLX_c'] - log4piDL2

    out['y_ratio'] = out['logLX_c'] - out['logLUV_c']  # exact log10(F_2keV / F_2500)
    out['alpha_ox'] = 0.383789 * out['y_ratio']
    out['x_L'] = out['logLUV_c'] - 30.5

    # Spectral dimensionless observables from Rakshit+2020
    if 'PLslope' in out.columns:
        pl = num(out['PLslope'])
        out['alpha_lam'] = np.where((pl > -5.0) & (pl < 2.0) & (pl != 0), pl, np.nan)
    if 'FBCFR3000' in out.columns:
        fbc = num(out['FBCFR3000'])
        out['f_BC'] = np.where((fbc >= 0) & (fbc <= 1.0), fbc, np.nan)

    # Mg II
    if 'FWHMMgII-BR' in out.columns:
        fw = num(out['FWHMMgII-BR'])
        sg = num(out['sigmaMgII-BR'])
        ew = num(out['EWMgII-BR'])
        ewfe = num(out['EWFe-UV'])
        out['v_Mg'] = np.where((fw > 500) & (fw < 25000), np.log10(fw / C_KMS), np.nan)
        out['k_Mg'] = np.where((fw > 500) & (sg > 200) & (fw/sg > 0.3) & (fw/sg < 6.0), np.log10(fw / sg), np.nan)
        out['w_Mg'] = np.where((ew > 1.0) & (ew < 1000.0), np.log10(ew / 2798.0), np.nan)
        out['r_Fe'] = np.where((ew > 1.0) & (ewfe > 1.0) & (ewfe < 3000.0), np.log10(ewfe / ew), np.nan)
        out['w_FeUV'] = np.where((ewfe > 1.0) & (ewfe < 3000.0), np.log10(ewfe / 2500.0), np.nan)

    # C IV & C III]
    if 'FWHMCIV' in out.columns:
        fwc = num(out['FWHMCIV'])
        sgc = num(out['sigmaCIV'])
        ewc = num(out['EWCIV'])
        pkc = num(out['PeakCIV'])
        ew3 = num(out['EWCIII'])
        fw3 = num(out['FWHMCIII'])
        out['v_CIV'] = np.where((fwc > 500) & (fwc < 25000), np.log10(fwc / C_KMS), np.nan)
        out['k_CIV'] = np.where((fwc > 500) & (sgc > 200) & (fwc/sgc > 0.3) & (fwc/sgc < 6.0), np.log10(fwc / sgc), np.nan)
        out['w_CIV'] = np.where((ewc > 1.0) & (ewc < 1000.0), np.log10(ewc / 1549.06), np.nan)
        # PeakCIV is rest-frame wavelength in Angstroms; blueshift > 0 means PeakCIV < 1549.06
        beta_w = (1549.06 - pkc) / 1549.06
        out['beta_wind'] = np.where((pkc > 1450) & (pkc < 1620), beta_w, np.nan)
        out['w_CIII'] = np.where((ew3 > 1.0) & (ew3 < 1000.0), np.log10(ew3 / 1908.73), np.nan)
        out['v_CIII'] = np.where((fw3 > 500) & (fw3 < 25000), np.log10(fw3 / C_KMS), np.nan)

    # Hbeta + FeII_OP (low-z)
    if 'FWHMHb-BR' in out.columns:
        fwh = num(out['FWHMHb-BR'])
        ewh = num(out['EWHb-BR'])
        ewfeo = num(out['EWFe-OP'])
        out['v_Hb'] = np.where((fwh > 500) & (fwh < 25000), np.log10(fwh / C_KMS), np.nan)
        out['w_Hb'] = np.where((ewh > 1.0) & (ewh < 1000.0), np.log10(ewh / 4861.33), np.nan)
        out['r_FeOP'] = np.where((ewh > 1.0) & (ewfeo > 0.5) & (ewfeo < 2000.0), np.log10(ewfeo / ewh), np.nan)

    # Photometric / WISE colors & nuisance variables
    if 'W1mag' in out.columns and 'W2mag' in out.columns:
        w1, w2 = num(out['W1mag']), num(out['W2mag'])
        out['W1_W2'] = np.where((w1 > 5) & (w1 < 22) & (w2 > 5) & (w2 < 22), w1 - w2, np.nan)
    if 'gmag' in out.columns and 'imag' in out.columns:
        g, i = num(out['gmag']), num(out['imag'])
        eg, ei = num(out['Extg']), num(out['Exti'])
        out['g_i0'] = np.where((g > 10) & (g < 25) & (i > 10) & (i < 25), (g - eg) - (i - ei), np.nan)
        out['Exti_c'] = ei
        out['imag_c'] = i
    if 'FIRST' in out.columns:
        out['FIRST_c'] = num(out['FIRST']).fillna(0)
    else:
        out['FIRST_c'] = 0.0
    if 'BAL-flag' in out.columns:
        bf = num(out['BAL-flag']).fillna(0)
        bi = num(out['BI-CIV']).fillna(0) if 'BI-CIV' in out.columns else 0
        out['is_BAL'] = (bf > 0) | (bi > 0)
    else:
        out['is_BAL'] = False

    # Textbook BH mass / Eddington ratio (baseline comparison only)
    if 'logMBH' in out.columns:
        mbh = num(out['logMBH'])
        redd = num(out['LogREdd'])
        out['logMBH_c'] = np.where((mbh > 5) & (mbh < 12), mbh, np.nan)
        out['logREdd_c'] = np.where((redd > -4) & (redd < 2), redd, np.nan)

    out['RA_c'] = num(out[ra_col])
    out['DEC_c'] = num(out[dec_col])
    return out

# 1. Lusso+2020
l20 = load_tsv(f'{D}/lusso2020.tsv')
l20['_orig_idx'] = np.arange(len(l20))
l20_r = pd.read_csv(f'{D}/lusso2020_rakshit.csv', low_memory=False)
l20_d = pd.read_csv(f'{D}/lusso2020_dr14q.csv', low_memory=False)
lm = l20.merge(l20_r, on='_orig_idx', how='left', suffixes=('', '_rak')).merge(l20_d, on='_orig_idx', how='left', suffixes=('', '_dr14'))
lm = add_derived_features(lm, 'RAJ2000', 'DEJ2000', 'z', logfuv_col='logFUV', logfx_col='logFX')
lm['gamma_X'] = num(lm['gammax'])
lm['e_logFX_c'] = num(lm['e_logFX'])

train_xmm = lm[lm['Group'].isin([1, 2, 4, 5]) & (~lm['is_BAL'])].copy().reset_index(drop=True)
hold_chandra_l20 = lm[(lm['Group'] == 6) & (~lm['is_BAL'])].copy().reset_index(drop=True)
# Deduplicate hold_chandra_l20 vs train_xmm
c_tr = SkyCoord(ra=train_xmm['RA_c'].values*u.deg, dec=train_xmm['DEC_c'].values*u.deg)
c_cl = SkyCoord(ra=hold_chandra_l20['RA_c'].values*u.deg, dec=hold_chandra_l20['DEC_c'].values*u.deg)
_, d_cl, _ = c_cl.match_to_catalog_sky(c_tr)
hold_chandra_l20 = hold_chandra_l20[d_cl.arcsec >= 3.0].reset_index(drop=True)

# 2. Bisogni+2021 (best soft-band SN per unique Name, then deduplicate >=3" vs ALL Lusso+2020)
b21_raw = load_tsv(f'{D}/bisogni2021.tsv')
b21_raw['SNs_n'] = num(b21_raw['SNs']).fillna(-1)
b21_best = b21_raw.sort_values('SNs_n', ascending=False).drop_duplicates('Name', keep='first').reset_index(drop=True)
b21_u = pd.read_csv(f'{D}/bisogni2021_unique.csv')[['Name', 'RA_parsed', 'DEC_parsed']]
b21_u['_orig_idx'] = np.arange(len(b21_u))
b21_r = pd.read_csv(f'{D}/bisogni2021_rakshit.csv', low_memory=False)
b21_d = pd.read_csv(f'{D}/bisogni2021_dr14q.csv', low_memory=False)
bm = b21_best.merge(b21_u, on='Name', how='inner').merge(b21_r, on='_orig_idx', how='left', suffixes=('', '_rak')).merge(b21_d, on='_orig_idx', how='left', suffixes=('', '_dr14'))
bm = add_derived_features(bm, 'RA_parsed', 'DEC_parsed', 'z', logfuv_col='logF2500A', logfx_col='logF2keV')
bm['gamma_X'] = num(bm['Gamma'])
bm['logF2keVlim_c'] = num(bm['logF2keVlim'])
bm['edd_margin'] = bm['logFX_c'] - bm['logF2keVlim_c']

# Deduplicate vs ALL Lusso+2020
c_lall = SkyCoord(ra=lm['RA_c'].values*u.deg, dec=lm['DEC_c'].values*u.deg)
c_bm = SkyCoord(ra=bm['RA_c'].values*u.deg, dec=bm['DEC_c'].values*u.deg)
_, d_bm, _ = c_bm.match_to_catalog_sky(c_lall)
# Apply standard pre-registered cuts: unseen, non-BAL, radio-quiet, unobscured Gamma in [1.7, 2.8]
hold_chandra_b21_all = bm[(d_bm.arcsec >= 3.0) & (~bm['is_BAL']) & (bm['FIRST_c'] != 1) & (bm['gamma_X'] >= 1.7) & (bm['gamma_X'] <= 2.8)].copy().reset_index(drop=True)
hold_chandra_b21_edd = hold_chandra_b21_all[(hold_chandra_b21_all['edd_margin'] > 0.5) | hold_chandra_b21_all['edd_margin'].isna()].copy().reset_index(drop=True)

# 3. eROSITA eFEDS
ef = pd.read_csv(f'{D}/efeds_point.csv')
ef['_orig_idx'] = np.arange(len(ef))
ef_r = pd.read_csv(f'{D}/efeds_rakshit.csv', low_memory=False)
ef_d = pd.read_csv(f'{D}/efeds_dr14q.csv', low_memory=False)
em = ef.merge(ef_r, on='_orig_idx', how='inner', suffixes=('', '_rak')).merge(ef_d, on='_orig_idx', how='left', suffixes=('', '_dr14'))
em['logLX_nu'] = num(em['LumIMed2keV']) + LOG_H_EVS
em['logL2500_nu'] = num(em['L2500'])
em = add_derived_features(em, 'RAcdeg', 'DEcdeg', 'z', logluv_col='logL2500_nu', loglx_col='logLX_nu')
em['gamma_X'] = num(em['GammaMedm3'])
em['lognH_c'] = num(em['lognHMedm1'])
# Deduplicate vs Lusso+2020 and Bisogni+2021
c_em = SkyCoord(ra=em['RA_c'].values*u.deg, dec=em['DEC_c'].values*u.deg)
_, d_el, _ = c_em.match_to_catalog_sky(c_lall)
_, d_eb, _ = c_em.match_to_catalog_sky(c_bm)
hold_efeds = em[(d_el.arcsec >= 3.0) & (d_eb.arcsec >= 3.0) & (~em['is_BAL']) & (em['FIRST_c'] != 1) & (em['lognH_c'] < 21.5) & em['y_ratio'].notna() & em['x_L'].notna()].copy().reset_index(drop=True)

# 4. Rivera+2022 ICA benchmark
r22 = load_tsv(f'{D}/rivera2022.tsv')
r22['y_ratio'] = num(r22['aOX']) / 0.383789
r22['x_L'] = num(r22['logL2500']) - 30.5
r22['w_CIV'] = np.where(num(r22['EWCIV']) > 1.0, np.log10(num(r22['EWCIV']) / 1549.06), np.nan)
r22['beta_wind'] = np.where(num(r22['CIVshift']) > -9000, num(r22['CIVshift']) / C_KMS, np.nan)
r22['w_HeII'] = np.where(num(r22['EWHeII']) > 0.05, np.log10(num(r22['EWHeII']) / 1640.4), np.nan)
r22['CIVpadist_c'] = num(r22['CIVpadist'])
r22['Delgi_c'] = num(r22['Del(g-i)'])
r22['z_clean'] = num(r22['z'])
r22_xmm = r22[r22['Ref'] == 4].copy().reset_index(drop=True)
r22_ch = r22[r22['Ref'].isin([1, 3])].copy().reset_index(drop=True)
c_rx = SkyCoord(ra=num(r22_xmm['RAJ2000']).values*u.deg, dec=num(r22_xmm['DEJ2000']).values*u.deg)
c_rc = SkyCoord(ra=num(r22_ch['RAJ2000']).values*u.deg, dec=num(r22_ch['DEJ2000']).values*u.deg)
_, d_rc, _ = c_rc.match_to_catalog_sky(c_rx)
r22_ch = r22_ch[d_rc.arcsec >= 3.0].reset_index(drop=True)

# Save clean unified datasets
os.makedirs(f'{D}/clean', exist_ok=True)
train_xmm.to_csv(f'{D}/clean/train_xmm.csv', index=False)
hold_chandra_l20.to_csv(f'{D}/clean/hold_chandra_l20.csv', index=False)
hold_chandra_b21_all.to_csv(f'{D}/clean/hold_chandra_b21_all.csv', index=False)
hold_chandra_b21_edd.to_csv(f'{D}/clean/hold_chandra_b21_edd.csv', index=False)
hold_efeds.to_csv(f'{D}/clean/hold_efeds.csv', index=False)
r22_xmm.to_csv(f'{D}/clean/r22_xmm.csv', index=False)
r22_ch.to_csv(f'{D}/clean/r22_chandra.csv', index=False)
lm.to_csv(f'{D}/clean/lusso2020_full.csv', index=False)

print('=== CLEAN DEDUPLICATED SAMPLE SIZES ===')
for nm, df in [('TRAIN_XMM', train_xmm), ('HOLD_CHANDRA_L20', hold_chandra_l20),
               ('HOLD_CHANDRA_B21_ALL', hold_chandra_b21_all), ('HOLD_CHANDRA_B21_EDD', hold_chandra_b21_edd),
               ('HOLD_EFEDS_EROSITA', hold_efeds), ('R22_XMM', r22_xmm), ('R22_CHANDRA', r22_ch)]:
    print(f'  {nm:22s}: N={len(df):4d}, z=[{df["z_clean"].min():.3f}, {df["z_clean"].max():.3f}], std(y)={df["y_ratio"].std():.4f}')

# Benchmark baselines across Exp 1, Exp 2A/2B, Exp 3A/3B/3C
def eval_ols_cv_and_holdouts(tr_df, holds, cols, name):
    tr = tr_df.dropna(subset=['y_ratio', 'z_clean'] + cols).reset_index(drop=True)
    X = tr[cols].values
    y = tr['y_ratio'].values
    z_bins = pd.qcut(tr['z_clean'], q=min(10, len(tr)//25), labels=False, duplicates='drop')
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    oof = np.zeros(len(tr))
    for ti, vi in skf.split(X, z_bins):
        m = LinearRegression().fit(X[ti], y[ti])
        oof[vi] = m.predict(X[vi])
    m_full = LinearRegression().fit(X, y)
    rmse_oof = np.sqrt(np.mean((y - oof)**2))
    r2_oof = 1.0 - np.sum((y - oof)**2) / np.sum((y - y.mean())**2)
    k = len(cols) + 2 # slope(s) + intercept + sigma
    bic = len(tr) * np.log(np.mean((y - m_full.predict(X))**2)) + k * np.log(len(tr))
    out_str = f'{name:36s} | N={len(tr):4d} | OOF_RMSE={rmse_oof:.4f} (R2={r2_oof:.3f}) | BIC={bic:7.1f}'
    for hn, hdf in holds:
        h = hdf.dropna(subset=['y_ratio'] + cols)
        if len(h) >= 20:
            yp = m_full.predict(h[cols].values)
            hr = np.sqrt(np.mean((h['y_ratio'].values - yp)**2))
            out_str += f' | {hn}:{hr:.4f}(N={len(h)})'
    print(out_str)
    return m_full, rmse_oof

print('\n================ EXP 1: FULL-Z LUMINOSITY + CONTINUUM SLOPE ================')
holds_all = [('ChL20', hold_chandra_l20), ('ChB21', hold_chandra_b21_all), ('eFEDS', hold_efeds)]
exp1_base_cols = ['x_L', 'alpha_lam']
tr1 = train_xmm.dropna(subset=['y_ratio', 'z_clean'] + exp1_base_cols).copy()
tr1['x_L2'] = tr1['x_L']**2
h1 = [(n, d.assign(x_L2=d['x_L']**2).dropna(subset=['y_ratio'] + exp1_base_cols)) for n, d in holds_all]
eval_ols_cv_and_holdouts(tr1, h1, ['x_L'], '1. Lusso+20 Linear (x_L)')
eval_ols_cv_and_holdouts(tr1, h1, ['x_L', 'x_L2'], '2. Quadratic (x_L, x_L^2)')
eval_ols_cv_and_holdouts(tr1, h1, ['alpha_lam'], '3. Distance-Free Slope Only (a_lam)')
eval_ols_cv_and_holdouts(tr1, h1, ['x_L', 'alpha_lam'], '4. Linear (x_L + alpha_lam)')
# Also check W1-W2 sub-sample
tr1w = tr1.dropna(subset=['W1_W2']).copy()
h1w = [(n, d.dropna(subset=['y_ratio', 'x_L', 'alpha_lam', 'W1_W2'])) for n, d in h1]
eval_ols_cv_and_holdouts(tr1w, h1w, ['x_L'], '5a. [WISE sub] Linear (x_L)')
eval_ols_cv_and_holdouts(tr1w, h1w, ['x_L', 'alpha_lam', 'W1_W2'], '5b. [WISE sub] x_L + a_lam + W1-W2')

print('\n================ EXP 2: MG II + UV FE II ENGINE (0.4 < z < 2.3) ================')
e2_spec = ['v_Mg', 'k_Mg', 'w_Mg', 'r_Fe', 'alpha_lam', 'f_BC']
tr2 = train_xmm.dropna(subset=['y_ratio', 'z_clean', 'x_L'] + e2_spec).copy()
h2 = [(n, d.dropna(subset=['y_ratio', 'x_L'] + e2_spec)) for n, d in holds_all]
eval_ols_cv_and_holdouts(tr2, h2, ['x_L'], '1. Lusso+20 Linear (x_L)')
eval_ols_cv_and_holdouts(tr2, h2, ['x_L', 'v_Mg'], '2. Lusso+17 3D Plane (x_L, v_Mg)')
eval_ols_cv_and_holdouts(tr2, h2, e2_spec, '3. Exp 2A Distance-Free OLS (6 spec)')
eval_ols_cv_and_holdouts(tr2, h2, ['x_L'] + e2_spec, '4. Exp 2B Full OLS (x_L + 6 spec)')
# Print standardized coefficients of Exp 2B
m2b = LinearRegression().fit(tr2[['x_L'] + e2_spec].values, tr2['y_ratio'].values)
print('  Exp 2B OLS coefs:', {c: round(v, 4) for c, v in zip(['x_L']+e2_spec, m2b.coef_)}, 'intercept:', round(m2b.intercept_, 4))
# Check logMBH + logREdd baseline on same sample
tr2m = tr2.dropna(subset=['logMBH_c', 'logREdd_c'])
h2m = [(n, d.dropna(subset=['logMBH_c', 'logREdd_c'])) for n, d in h2]
eval_ols_cv_and_holdouts(tr2m, h2m, ['logMBH_c', 'logREdd_c'], '5. Textbook (logMBH, logREdd)')

print('\n================ EXP 3: HIGH-Z CIV + CIII] WIND ENGINE (1.5 < z < 4.0) ================')
e3_spec = ['w_CIV', 'beta_wind', 'v_CIV', 'w_CIII', 'alpha_lam']
tr3 = train_xmm.dropna(subset=['y_ratio', 'z_clean', 'x_L'] + e3_spec).copy()
h3 = [(n, d.dropna(subset=['y_ratio', 'x_L'] + e3_spec)) for n, d in holds_all]
eval_ols_cv_and_holdouts(tr3, h3, ['x_L'], '1. Lusso+20 Linear (x_L)')
eval_ols_cv_and_holdouts(tr3, h3, ['w_CIV', 'beta_wind'], '2. Dist-Free CIV (w_CIV, beta_wind)')
eval_ols_cv_and_holdouts(tr3, h3, ['x_L', 'w_CIV', 'beta_wind'], '3. Timlin+20 Linear (x_L,w_CIV,beta)')
eval_ols_cv_and_holdouts(tr3, h3, e3_spec, '4. Exp 3A Dist-Free OLS (5 spec)')
eval_ols_cv_and_holdouts(tr3, h3, ['x_L'] + e3_spec, '5. Exp 3B Full OLS (x_L + 5 spec)')
m3b = LinearRegression().fit(tr3[['x_L'] + e3_spec].values, tr3['y_ratio'].values)
print('  Exp 3B OLS coefs:', {c: round(v, 4) for c, v in zip(['x_L']+e3_spec, m3b.coef_)}, 'intercept:', round(m3b.intercept_, 4))

print('\n================ EXP 3C: RIVERA+2022 ICA + HE II BENCHMARK ================')
r_cols = ['w_CIV', 'beta_wind', 'w_HeII', 'Delgi_c']
tr_r = r22_xmm.dropna(subset=['y_ratio', 'z_clean', 'x_L', 'CIVpadist_c'] + r_cols).copy()
hr = [('R22_Ch', r22_ch.dropna(subset=['y_ratio', 'x_L', 'CIVpadist_c'] + r_cols))]
eval_ols_cv_and_holdouts(tr_r, hr, ['x_L'], '1. Lusso+20 Linear (x_L)')
eval_ols_cv_and_holdouts(tr_r, hr, ['x_L', 'CIVpadist_c'], '2. Rivera+22 (x_L, CIV_dist)')
eval_ols_cv_and_holdouts(tr_r, hr, ['w_CIV', 'beta_wind', 'w_HeII'], '3. Dist-Free (CIV, beta, HeII)')
eval_ols_cv_and_holdouts(tr_r, hr, ['x_L', 'w_CIV', 'beta_wind', 'w_HeII'], '4. Full (x_L, CIV, beta, HeII)')
eval_ols_cv_and_holdouts(tr_r, hr, ['x_L', 'w_CIV', 'beta_wind', 'w_HeII', 'Delgi_c'], '5. Full + Del(g-i)')
mr = LinearRegression().fit(tr_r[['x_L', 'w_CIV', 'beta_wind', 'w_HeII', 'Delgi_c']].values, tr_r['y_ratio'].values)
print('  Exp 3C OLS coefs:', {c: round(v, 4) for c, v in zip(['x_L', 'w_CIV', 'beta_wind', 'w_HeII', 'Delgi_c'], mr.coef_)}, 'intercept:', round(mr.intercept_, 4))
