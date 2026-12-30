from pathlib import Path
import pandas as pd, numpy as np

root = Path(__file__).resolve().parent
bands = ["F250M", "F300M", "F360M", "F460M"]


def norm(x):
    t = x[..., 1:]
    b = np.nanmedian(t, axis=-1, keepdims=True)
    e = 1.4826 * np.nanmedian(np.abs(t - b), axis=-1, keepdims=True)
    return (x - b) / e


def rank(x):
    t = x[1:]
    return [
        float(x[0]),
        int(np.isfinite(t).sum()),
        int((t >= x[0]).sum()) if np.isfinite(x[0]) else np.nan,
    ]


def measure(name):
    z = np.load(root / (name + ".npz"))
    t = np.array([[z[b + str(i)] for i in range(2)] for b in bands]).astype(float)
    arr = []
    for j, mode in enumerate(["forward", "reverse", "difference"]):
        v = norm(t[:, :, 3 * j])
        for tag, sel in [("A", [0]), ("B", [1]), ("AB", [0, 1])]:
            weights = norm(v[:, sel].sum(1))
            for b, row in zip(bands, weights):
                arr.append([name, mode, tag, b, *rank(row)])
            for label, x in [
                ("all", weights.sum(0)),
                ("best one", weights.max(0)),
                ("2.5+3.6", weights[0] + weights[2]),
                ("best two", np.sort(weights, axis=0)[-2:].sum(0)),
                ("three shortest", weights[:3].sum(0)),
                ("3um trough", weights[0] + weights[2] - 2 * weights[1]),
            ]:
                arr.append([name, mode, tag, label, *rank(norm(x))])
    return arr


if __name__ == "__main__":
    df = pd.DataFrame(
        [
            r
            for name in ["nominal", "narrow", "wide", "strict"]
            if (root / (name + ".npz")).exists()
            for r in measure(name)
        ],
        columns="mask mode visit test score trials ge".split(),
    )
    df.to_csv(root / "ranks.csv", index=False)
    print(
        df[(df["mask"] == "nominal") & (df["mode"] == "difference")]
        .round(3)
        .to_string(index=False)
    )
    print(
        df[(df.visit == "AB") & (df.test.isin(["all", "best two"]))]
        .round(3)
        .to_string(index=False)
    )
