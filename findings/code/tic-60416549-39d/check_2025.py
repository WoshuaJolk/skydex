#!/usr/bin/env python3
"""TIC 60416549: a second and a third look at the two dips of 2025, for which the TESS-SPOC team has not published light curves yet.
light_curve_qlp.csv holds the ready-made quick-look light curves of MIT (QLP, column SYS_RM_FLUX), made by others from the same images.
light_curve_clean.csv holds the light of sectors 87 and 89 from the same raw images, cleaned in another way: the common changes of about a hundred other stars on the same chip are taken out,
together with sky brightness and image shift ('sky' = sky brightness against its median in that month). It was made with our search
program, which needs the images of all those stars (about 1 GB per month) and is not part of this folder. The strength of the dips comes from the noise model of analyze.py.
Both months also hold stronger dips and bumps at other moments. The script lists them with the sky brightness; position.py then shows that no light of this star is missing there.
usage: python3 check_2025.py   (a minute; writes check_2025.json; needs numpy and scipy)"""
import json, os
from multiprocessing import Pool
import numpy as np
from analyze import DT, HERE, filtered, table

CLEAN, QLP, CALM = 'light_curve_clean.csv', 'light_curve_qlp.csv', 1.05                     # calm hours: sky less than 5% above its median

def main():
    R = json.load(open(os.path.join(HERE, 'results.json'))); m = int(round(6 * R['official_light']['length_h'])); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000; A = table(CLEAN); out = dict(clean={}, qlp={})
    J = [(f, s) for f in (CLEAN, QLP) for s in (87, 89)]
    with Pool(4) as pool: S = pool.map(filtered, J, chunksize=1)
    for (f, _), s in zip(J, S):
        kind = 'qlp' if f == QLP else 'clean'
        N, D = s['stat'][m]; t = (s['first'] + np.arange(s['size']) + .5) * DT; z = np.where(D > 0, N / np.sqrt(np.where(D > 0, D, 1)), 0.); a = A[A['sector'] == s['sector']]; sky = np.interp(t, a['btjd'], np.convolve(np.pad(a['sky'], 3, mode='edge'), np.ones(7) / 7, 'valid'))
        due = T + round((t.mean() - T) / P) * P; due = min((due - P, due, due + P), key=lambda x: abs(x - np.clip(x, t[0], t[-1]))); near = np.abs(t - due) < 1 / 24; j = int(np.where(near)[0][np.argmax(z[near])]); at = int(np.argmin(np.abs(t - due))); far = np.abs(t - due) > .3; events = {}
        for name, v in (('dips', z), ('bumps', -z)):
            best = []
            for k in np.argsort(-np.where(far, v, -9)):
                if all(abs(t[k] - b[1]) > .3 for b in best): best.append([round(float(v[k]), 1), round(float(t[k]), 2), round(float(sky[k]), 2)])
                if len(best) == 4: break
            events[name] = best
        calm = far & (sky < CALM); out[kind][str(s['sector'])] = dict(due_btjd=round(float(due), 3), sigma_at_that_moment=round(float(z[at]), 2), best_sigma_within_1_hour=round(float(z[j]), 2), minutes_late=round(1440 * float(t[j] - due)), depth_ppm=[round(float(1e3 * N[j] / D[j])), round(float(1e3 / D[j]**.5))], sky_there=round(float(sky[j]), 2),
            strongest_elsewhere_sigma_btjd_sky=events, calm_share_of_the_month=round(float((sky[D > 0] < CALM).mean()), 2), strongest_other_dip_in_calm_hours=round(float(z[calm].max()), 1), at_btjd=round(float(t[calm][z[calm].argmax()]), 2), strongest_bump_in_calm_hours=round(float(-z[calm].min()), 1)); print(kind, s['sector'], out[kind][str(s['sector'])], flush=True)
    json.dump(out, open(os.path.join(HERE, 'check_2025.json'), 'w'), indent=1)

if __name__ == '__main__': main()
