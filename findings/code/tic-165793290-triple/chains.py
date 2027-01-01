"""Extract compact samples from the full chains and recompute the convergence diagnostics."""
import json
import numpy as np
import pandas as pd
from audit import R, f

STEP = {'': 79, 'initial_': 101}


def cross_rhat(c):
    """Each ensemble is one chain: the mean over its 48 walkers at every saved step, not split, two chains."""
    m = c.mean(axis=2)
    n = m.shape[1]
    return np.sqrt((n - 1) / n + m.mean(axis=1).var(axis=0, ddof=1) / m.var(axis=1, ddof=1).mean(axis=0))


def extract(prefix, write=False):
    with np.load(R / (prefix + 'chain.npz'), allow_pickle=False) as a:
        c, l, names, thin = a['chain'], a['logp'], [str(x) for x in a['names']], int(a['thin'])
    diag = json.loads((R / (prefix + 'diagnostics.json')).read_text())
    assert c.shape == (2, diag['steps_per_node'] // 5, 48, 20) and names == f.names + f.extra and thin == 5
    c, l = c[:, c.shape[1] // 3:], l[:, l.shape[1] // 3:]
    np.testing.assert_allclose(cross_rhat(c), [diag['cross_ensemble_rhat'][k] for k in names], rtol=1e-9)
    x = c.reshape(2, -1, 20)
    for i in range(2):
        d = diag['modes'][str(i)]
        y = l[i].ravel()
        assert abs(y.max() - d['MAP_logp']) < 1e-7 and not d['converged']
        np.testing.assert_allclose(np.median(x[i], axis=0), [d['quantiles']['50'][k] for k in names])
        ix = np.unique(np.r_[np.arange(0, len(y), STEP[prefix]), y.argmax()])
        table = pd.DataFrame(x[i][ix], columns=names)
        table['logp'] = y[ix]
        file = R / f'{prefix}draws{i}.csv'
        if write:
            table.to_csv(file, index=False, lineterminator='\n')
        else:
            np.testing.assert_allclose(table, pd.read_csv(file), rtol=1e-12, atol=1e-10)
    if prefix:
        return
    table = pd.DataFrame(dict(parameter=names, median_0=np.median(x[0], axis=0), median_1=np.median(x[1], axis=0)))
    table[['q2_5', 'q16', 'q50', 'q84', 'q97_5']] = np.percentile(x.reshape(-1, 20), [2.5, 16, 50, 84, 97.5], axis=0).T
    table['cross_rhat'] = cross_rhat(c)
    for i in range(2):
        table[f'walker_split_rhat_{i}'] = [diag['modes'][str(i)]['split_rhat'][k] for k in names]
    table['tau_steps_max'] = [max(diag['modes'][j]['tau_steps'][k] for j in '01') for k in names]
    file = R / 'agreement.csv'
    if write:
        table.to_csv(file, index=False, lineterminator='\n')
    else:
        pd.testing.assert_frame_equal(table, pd.read_csv(file), rtol=1e-9)
    p = x.reshape(-1, 20)
    edges = dict(P_out_min=p[:, 4].min(), P_out_max=p[:, 4].max(), P_out_above_3500=(p[:, 4] > 3500).mean(), M_A_max=p[:, 0].max(),
                 M_A_above_1p24=(p[:, 0] > 1.24).mean(), M_B_min=p[:, 1].min(), i_in_min=p[:, 11].min(), i_in_max=p[:, 11].max(),
                 retrograde=(p[:, 19] > 90).mean(), retained_rows=len(p))
    edges = {k: float(v) for k, v in edges.items()}
    file = R / 'edges.json'
    if write:
        file.write_text(json.dumps(edges, indent=2) + '\n', newline='\n')
    else:
        np.testing.assert_allclose(list(edges.values()), list(json.loads(file.read_text()).values()))


if __name__ == '__main__':
    for prefix in ('', 'initial_'):
        extract(prefix, True)
