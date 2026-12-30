"""Figure 1: (a) measured vs predicted light-time offsets in TESS Sectors 110-111; (b) size of the miss, forecast vs constant period."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
S = pd.read_csv('out/scores_final.csv'); hi = S.detect_sigma >= 5
BLUE, GREY, RED, INK = '#2a5ea8', '#9a9a9a', '#b8433f', '#222'
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.4), gridspec_kw=dict(width_ratios=[1.15, 1]))
lim = 1000
a.plot([-lim, lim], [-lim, lim], color=INK, lw=0.8, ls=':', label='measured = predicted')
for m, col, lab in [(~hi, GREY, 'predicted signal < 5σ'), (hi, BLUE, 'predicted signal ≥ 5σ')]:
    s = S[m]; a.errorbar(s.roberts_pred_s, s.meas_offset_s, yerr=s.err_tot_s, xerr=s.roberts_pred_err_s, fmt='o', ms=4, color=col, mec='white', mew=0.5, lw=0.6, alpha=0.9, label=f'{lab} ({len(s)})')
a.set_xlim(-lim, lim); a.set_ylim(-lim, 1800); a.set_xlabel('Predicted offset (s), published 21 Dec 2026'); a.set_ylabel('Measured offset (s)')
a.axhline(0, color='#ddd', lw=0.6, zorder=0); a.axvline(0, color='#ddd', lw=0.6, zorder=0)
a.set_title('(a) TESS Sectors 110–111, 119 forecasts', loc='left', fontsize=10); a.legend(fontsize=7.4, loc='upper left', frameon=False)
x = np.sort((S.meas_offset_s - S.roberts_pred_s).abs()); y = np.sort(S.null_resid_s.abs())
b.plot(x, np.arange(1, len(x)+1)/len(x), color=BLUE, lw=2, label='Roberts forecast (third star)')
b.plot(y, np.arange(1, len(y)+1)/len(y), color=RED, lw=2, ls='--', label='Constant period (no third star)')
b.set_xscale('log'); b.set_xlim(3, 5000); b.set_ylim(0, 1); b.set_xlabel('|measured − predicted| (s)'); b.set_ylabel('Fraction of sector forecasts')
b.set_title('(b) Size of the miss', loc='left', fontsize=10); b.legend(fontsize=7.4, loc='upper left', frameon=False)
plt.tight_layout(); plt.savefig('fig1.png', dpi=160); print('ok')
