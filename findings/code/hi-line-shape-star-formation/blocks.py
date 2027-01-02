"""Re-fit on resampled training blocks as well as resampling test blocks."""

import pandas as pd
import numpy as np
from predict import basis
from check import sky


def matrices(t, deg):
    a, f = np.log10(t.W20 / t.W50 - 1), np.log10(t.W_20 / t.W_50 - 1)
    x = np.column_stack([basis(t), a, f, t.logSFRNUVIR])

    def stats(phase):
        group = (
            sky(t, deg) if deg != 20 else sky(t.assign(DECdeg_HI=t.DECdeg_HI + 10), deg)
        )
        keep = t.spring.to_numpy() == phase
        return np.array(
            [
                z.T @ z
                for k in np.unique(group[keep])
                if len(z := x[keep & (group == k)])
            ]
        )

    return stats(1), stats(0)


def score(train, test):
    # Each block contributes the Gram matrix of [X,shapeA,shapeF,y].
    def sse(dim):
        b = np.linalg.solve(train[:, :dim, :dim], train[:, :dim, -1:])
        e = np.zeros((len(b), train.shape[1], 1))
        e[:, :dim, :] = b
        e[:, -1, 0] = -1
        return (e.transpose(0, 2, 1) @ test @ e).ravel()

    return 100 * (1 - sse(47) / sse(46))


def resample(t, deg, rng):
    tr, te = matrices(t, deg)
    assert tr.shape[1:] == (48, 48)
    base = score(tr.sum(0, keepdims=True), te.sum(0, keepdims=True))

    def draw(blocks):
        w = rng.multinomial(
            len(blocks), np.full(len(blocks), 1 / len(blocks)), size=100
        )
        return (w @ blocks.reshape(len(blocks), -1)).reshape(-1, 48, 48)

    gains = np.concatenate([score(draw(tr), draw(te)) for _ in range(50)])
    return len(tr), len(te), base[0], *np.percentile(gains, [2.5, 50, 97.5])


if __name__ == "__main__":
    t = pd.read_csv("sample.csv")
    rng = np.random.default_rng(20270102)
    rows = []
    for label, v in [
        ("primary", t),
        ("omit_1242", t[t.AGCNr != 1242]),
        ("high_sn", t[(t.snr > 20) & (t.SNR > 12)]),
    ]:
        for deg in [5, 10, 20]:
            rows.append([label, deg, *resample(v, deg, rng)])
            print(rows[-1], flush=True)
    out = pd.DataFrame(
        rows, columns="fit degrees trainblocks testblocks gain p025 median p975".split()
    )
    np.testing.assert_allclose(
        out.gain,
        pd.read_csv("models.csv").set_index("fit").loc[out.fit, "gain_F_pct"],
        atol=0.00001,
    )
    out.to_csv("refit.csv", index=False, float_format="%.9g")
