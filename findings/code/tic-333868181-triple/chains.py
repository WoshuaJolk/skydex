"""Extract compact samples from the full chain and recompute convergence and the mirror-node share."""
import json
import numpy as np
import pandas as pd
from audit import R, f

STEP = 121


def cross_rhat(c):
    """Each ensemble becomes one series, the mean over its 48 walkers at every saved step. Each series is cut in two, so four chains."""
    return f.rhat(c.mean(axis=2).transpose(1, 0, 2))


def tight(p, sigma):
    """Weights that replace the loose light prior (0.16) by a narrower one around the same mass-to-the-fourth light share."""
    a, b, c = p[:, 0], p[:, 1], p[:, 2]
    d = p[:, f.labels.index('beta_G')] - c**4 / (a**4 + b**4 + c**4)
    w = -.5 * d * d * (1 / sigma**2 - 1 / .16**2)
    w = np.exp(w - w.max())
    node = p[:, f.labels.index('node')] == 1
    return float(w[node].sum() / w.sum())


def extract(write=False):
    with np.load(R / 'chain.npz', allow_pickle=False) as a:
        c, l, names, thin = a['chain'], a['logp'], [str(x) for x in a['names']], int(a['thin'])
    diag = json.loads((R / 'diagnostics.json').read_text())
    nd = len(f.names)
    assert c.shape == (2, 2400, 48, 37) and names == f.labels and thin == 5 and diag['converged'] is False
    c, l = c[:, 800:], l[:, 800:]
    own = [f.circ(x, names) for x in c]   # the run unwrapped angles per ensemble for the split R-hat
    c = f.circ(c, names)
    np.testing.assert_allclose(cross_rhat(c), [diag['cross_ensemble_rhat'][k] for k in names], rtol=1e-8)
    for i in range(2):
        d = diag['modes'][str(i)]
        np.testing.assert_allclose(f.rhat(own[i]), [d['split_walker_rhat'][k] for k in names], rtol=1e-8)
        assert abs(l[i].max() - d['MAP_logp']) < 1e-9 and not d['converged']
        x, y = c[i].reshape(-1, len(names)), l[i].ravel()
        ix = np.unique(np.r_[np.arange(0, len(y), STEP), y.argmax()])
        table = pd.DataFrame(x[ix], columns=names)
        table['logp'] = y[ix]
        if write:
            table.to_csv(R / f'draws{i}.csv', index=False, lineterminator='\n')
        else:
            np.testing.assert_allclose(table, pd.read_csv(R / f'draws{i}.csv'), rtol=1e-12, atol=1e-10)
    x, y = c.reshape(-1, len(names)), l.ravel()
    table = pd.DataFrame(dict(parameter=names, sampled=[k < nd for k in range(len(names))]))
    for i in range(2):
        table[f'map_{i}'] = [diag['modes'][str(i)]['MAP'][k] for k in names]
        table[f'median_{i}'] = np.median(c[i].reshape(-1, len(names)), axis=0)
    table[['q2_5', 'q16', 'q50', 'q84', 'q97_5']] = np.percentile(x, [2.5, 16, 50, 84, 97.5], axis=0).T
    table['cross_rhat'] = cross_rhat(c)
    for i in range(2):
        table[f'walker_split_rhat_{i}'] = f.rhat(own[i])
    table['tau_steps_max'] = [max(diag['modes'][j]['tau_steps'].get(k, np.nan) for j in '01') for k in names]
    col = lambda k: x[:, names.index(k)]
    one = col('node') == 1
    best = np.where(one, y, -np.inf).argmax()
    nodes = dict(share_ensemble_0=float((c[0][..., names.index('node')] == 1).mean()), share_ensemble_1=float((c[1][..., names.index('node')] == 1).mean()),
                 share_pooled=float(one.mean()), best_lnP_node0=float(y[~one].max()), best_lnP_node1=float(y[one].max()),
                 median_beta_G_node0=float(np.median(col('beta_G')[~one])), median_beta_G_node1=float(np.median(col('beta_G')[one])),
                 median_dwarf_light_share=float(np.median(col('M_C')**4 / (col('M_A')**4 + col('M_B')**4 + col('M_C')**4))),
                 share_with_light_sigma={str(s): tight(x, s) for s in (.16, .08, .05, .03)},
                 retained_rows=int(len(y)), retrograde=float((col('mutual_deg') > 90).mean()),
                 M_B_above_M_A=float((col('M_B') > col('M_A')).mean()), M_A_max=float(col('M_A').max()), M_B_max=float(col('M_B').max()),
                 i_in_min=float(col('i_in').min()), i_in_max=float(col('i_in').max()))
    if write:
        table.to_csv(R / 'agreement.csv', index=False, lineterminator='\n')
        (R / 'nodes.json').write_text(json.dumps(nodes, indent=2) + '\n', newline='\n')
        return dict(zip(f.names, x[best, :nd].tolist()))
    pd.testing.assert_frame_equal(table, pd.read_csv(R / 'agreement.csv'), rtol=1e-8)
    ref = json.loads((R / 'nodes.json').read_text())
    for k in nodes:
        a, b = nodes[k], ref[k]
        np.testing.assert_allclose(list(a.values()) if isinstance(a, dict) else a, list(b.values()) if isinstance(b, dict) else b, rtol=1e-8)


if __name__ == '__main__':
    mirror = extract(True)
    file = R / 'controls.json'
    data = json.loads(file.read_text()) if file.exists() else {}
    data['mirror_best_draw'] = mirror
    file.write_text(json.dumps(data, indent=2) + '\n', newline='\n')
    t = pd.read_csv(R / 'agreement.csv')
    t = t[t.sampled]
    for k in ('cross_rhat', 'walker_split_rhat_0', 'walker_split_rhat_1'):
        print(k, int((t[k] >= 1.05).sum()), 'of', len(t), t.loc[t[k].idxmax(), 'parameter'], round(t[k].max(), 4), t.parameter[t[k] >= 1.05].tolist())
    print((R / 'nodes.json').read_text())
