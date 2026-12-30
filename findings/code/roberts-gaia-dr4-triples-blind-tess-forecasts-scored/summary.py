"""Summary of the scores with a 30 s cutout-vs-pipeline term added (from calibration_same_sector.csv)."""
import json, numpy as np, pandas as pd
S = pd.read_csv('out/scores.csv', dtype={'source_id': str}); SYS = 30.0
S['err_tot_s'] = np.sqrt(S.meas_err_s**2 + SYS**2 + S.roberts_pred_err_s**2)
S['z'] = (S.meas_offset_s - S.roberts_pred_s) / S.err_tot_s
S['null_err_tot_s'] = np.sqrt(S.null_err_s**2 + SYS**2)
S['model_closer'] = (S.meas_offset_s - S.roberts_pred_s).abs() < S.null_resid_s.abs()
out = {}
for lab, s in [('all', S), ('detect_sigma>=3', S[S.detect_sigma >= 3]), ('detect_sigma>=5', S[S.detect_sigma >= 5])]:
    d = s.meas_offset_s - s.roberts_pred_s
    out[lab] = dict(n_sector_forecasts=len(s), n_systems=int(s.source_id.nunique()),
        within_2sigma=round(float(np.mean(abs(s.z) < 2)), 2), within_3sigma=round(float(np.mean(abs(s.z) < 3)), 2),
        sign_agrees=round(float(np.mean(np.sign(s.meas_offset_s) == np.sign(s.roberts_pred_s))), 2),
        median_meas_minus_pred_s=round(float(d.median()), 1), median_abs_meas_minus_pred_s=round(float(d.abs().median()), 1),
        median_abs_null_resid_s=round(float(s.null_resid_s.abs().median()), 1), model_closer_than_null=int(s.model_closer.sum()),
        corr_meas_pred=round(float(np.corrcoef(s.meas_offset_s, s.roberts_pred_s)[0, 1]), 3),
        slope_meas_on_pred=round(float(np.polyfit(s.roberts_pred_s, s.meas_offset_s, 1)[0]), 3))
print(json.dumps(out, indent=1)); json.dump(out, open('out/summary.json', 'w'), indent=1)
S.to_csv('out/scores_final.csv', index=False)
print(S[abs(S.z) >= 3].sort_values('z')[['TIC', 'sector', 'roberts_pred_s', 'meas_offset_s', 'err_tot_s', 'z', 'null_resid_s', 'detect_sigma', 'P_eclipse_d', 'G']].round(1).to_string())
