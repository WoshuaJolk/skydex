"""Extract compact samples from the full chain and recompute the convergence diagnostics."""
import json
import numpy as np
import pandas as pd
from audit import R, f

STEP = 79


def split_rhat(c):
    """Split-walker R-hat. Cut the retained steps of each walker in two halves and treat the 96 half-walkers as chains. Classic form, not rank-normalized."""
    n = len(c) // 2
    s = np.concatenate([c[:n], c[-n:]], axis=1)
    return np.sqrt((n - 1) / n + s.mean(axis=0).var(axis=0, ddof=1) / s.var(axis=0, ddof=1).mean(axis=0))


def cross_rhat(c):
    """Each mode is one chain of walker means. Not split."""
    m = c.mean(axis=2)
    n = m.shape[1]
    return np.sqrt((n - 1) / n + m.mean(axis=1).var(axis=0, ddof=1) / m.var(axis=1, ddof=1).mean(axis=0))


def extract(write=False):
    with np.load(R / 'chain.npz', allow_pickle=False) as a:
        c, l, names, thin = a['chain'], a['logp'], [str(x) for x in a['names']], int(a['thin'])
    diag = json.loads((R / 'diagnostics.json').read_text())
    assert c.shape == (2, 2000, 48, 21) and names == f.names + f.extra and thin == 5
    c, l = c[:, 666:], l[:, 666:]
    np.testing.assert_allclose(cross_rhat(c), [diag['cross_ensemble_rhat'][k] for k in names], rtol=1e-9)
    table, edges = pd.DataFrame(dict(parameter=names)), {}
    for i in range(2):
        d, x, y = diag['modes'][str(i)], c[i].reshape(-1, 21), l[i].ravel()
        assert abs(y.max() - d['MAP_logp']) < 1e-7 and not d['converged']
        rh = split_rhat(c[i])
        np.testing.assert_allclose(rh, [d['split_rhat'][k] for k in names], rtol=1e-9)
        ix = np.unique(np.r_[np.arange(0, len(y), STEP), y.argmax()])
        t = pd.DataFrame(x[ix], columns=names)
        t['logp'] = y[ix]
        file = R / f'draws{i}.csv'
        if write:
            t.to_csv(file, index=False, lineterminator='\n')
        else:
            np.testing.assert_allclose(t, pd.read_csv(file), rtol=1e-12, atol=1e-10)
        table[f'mode{i}_MAP'] = x[y.argmax()]
        for q, v in zip(('q2_5', 'q16', 'q50', 'q84', 'q97_5'), np.percentile(x, [2.5, 16, 50, 84, 97.5], axis=0)):
            table[f'mode{i}_{q}'] = v
        table[f'mode{i}_split_walker_rhat'] = rh
        table[f'mode{i}_tau_steps'] = [d['tau_steps'][k] for k in names]
        k = {n: j for j, n in enumerate(names)}
        edges[f'mode{i}'] = dict(rows=len(x), M_A_max=x[:, 0].max(), M_A_above_1p2=(x[:, 0] > 1.2).mean(), M_B_min=x[:, 1].min(), M_B_below_0p1=(x[:, 1] < .1).mean(),
                                 M_C_min=x[:, 2].min(), M_C_max=x[:, 2].max(), P_out_min=x[:, 4].min(), P_out_max=x[:, 4].max(), P_out_below_MAP=(x[:, 4] < x[y.argmax(), 4]).mean(),
                                 i_in_within_1_deg_of_limit=(abs(x[:, k['i_in']] - 90) > 12).mean(), omega_out_above_379=(x[:, k['omega_out']] > 379).mean(),
                                 sector_min_below_MAP=(x[:, k['sector_min']] <= x[y.argmax(), k['sector_min']]).mean(), Pdot_min=x[:, k['Pdot_d_per_cycle']].min(),
                                 Pdot_below_2e_10=(x[:, k['Pdot_d_per_cycle']] < 2e-10).mean(), retrograde=(x[:, -1] > 90).mean())
    table['cross_mode_rhat'] = cross_rhat(c)
    edges = {m: {k: float(v) for k, v in d.items()} for m, d in edges.items()}
    if write:
        table.to_csv(R / 'agreement.csv', index=False, lineterminator='\n')
        (R / 'edges.json').write_text(json.dumps(edges, indent=2) + '\n', newline='\n')
    else:
        pd.testing.assert_frame_equal(table, pd.read_csv(R / 'agreement.csv'), rtol=1e-9)
        ref = json.loads((R / 'edges.json').read_text())
        for m in edges:
            np.testing.assert_allclose(list(edges[m].values()), list(ref[m].values()))


if __name__ == '__main__':
    extract(True)
