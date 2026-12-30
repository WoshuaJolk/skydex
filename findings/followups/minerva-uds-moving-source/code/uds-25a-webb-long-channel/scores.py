"""Offline replay of the four-filter selection and the all-pairs control."""

from pathlib import Path
import numpy as np, pandas as pd

root = Path(__file__).resolve().parent
bands = ["F250M", "F300M", "F360M", "F460M"]


def norm(x):
    t = x[..., 1:]
    b = np.nanmedian(t, axis=-1, keepdims=True)
    e = 1.4826 * np.nanmedian(abs(t - b), axis=-1, keepdims=True)
    return (x - b) / e


def mid(a):
    t = a[..., 1:]
    b = np.nanmedian(t, axis=-1, keepdims=True)
    e = 1.4826 * np.nanmedian(abs(t - b), axis=-1, keepdims=True)
    return b, e


def export():
    a = np.load(root / "nominal.npz")
    for j, kind in enumerate(["forward", "difference"]):
        data = {"x": np.r_[0, a["xy"][0]], "y": np.r_[0, a["xy"][1]]}
        for b in bands:
            for i in "01":
                data[b + i] = a[b + i][6 * j]
        pd.DataFrame(data).to_csv(
            root / (kind + ".csv"), index=False, float_format="%.6g"
        )


def replay(mode):
    d = pd.read_csv(root / (mode + ".csv"))
    v = norm(d.iloc[:, 2:].to_numpy().T.reshape(4, 2, -1))
    u = v.sum(1)
    m, s = mid(u)
    z = (u - m) / s
    ok = np.isfinite(z).all(0)
    hits = np.sum(z[0, 1:] >= z[0, 0])
    den = np.sum(np.isfinite(z[0, 1:]))
    cut = z[:, 0].max()
    print(
        mode,
        "F250M",
        round(z[0, 0], 3),
        hits,
        den,
        "best-of-four",
        np.sum(z[:, ok].max(0) >= cut) - 1,
        ok.sum() - 1,
        "equal weights",
        np.sum(z[:, ok].sum(0) >= z[:, 0].sum()) - 1,
    )
    assert np.argmax(z[:, 0]) == 0
    a, b = [v[:, i, 1:][:, np.isfinite(v[:, i, 1:]).all(0)] for i in (0, 1)]
    ge = np.zeros((a.shape[1], b.shape[1]), dtype=bool)
    for j in range(4):
        for k in range(0, a.shape[1], 300):
            ge[k : k + 300] |= a[j, k : k + 300, None] + b[j] >= m[j, 0] + s[j, 0] * cut
    print("crossed offsets", ge.sum(), ge.size, round(float(ge.mean()), 6))
    return hits, den, ok.sum() - 1


if __name__ == "__main__":
    import sys

    if "--export" in sys.argv:
        export()
    assert replay("forward") == (0, 4710, 4601)
    assert replay("difference") == (5, 4689, 4536)
