"""Independent implementation of the training and withheld tests, offline."""

from pathlib import Path
import hashlib, json
import pandas as pd
import numpy as np

base = Path(__file__).resolve().parent
audit = base / "audit"
profiles = base / "profiles"
forecast = base / "forecast"


def summed(m, z, w, omit=""):
    good = np.isfinite(z) & np.isfinite(w) & (w > 0)
    z = np.where(good, np.clip(z, -3.5, 3.5), 0.0)
    w = np.where(good, w, 0.0)
    s = np.zeros(z.shape[1:])
    v = np.zeros_like(s)
    n = np.zeros_like(s, dtype=int)
    days = np.zeros_like(n)
    positive = np.zeros_like(n)
    for date in sorted(set(m.date) - {omit}):
        rows = m.date.eq(date).values
        numerator = (z[rows] * w[rows]).sum(0)
        variance = (w[rows] ** 2).sum(0)
        lim = 4.6 * np.sqrt(variance)
        s += np.clip(numerator, -lim, lim)
        v += variance
        n += good[rows].sum(0)
        days += variance > 0
        positive += numerator > 0
    score = np.where(v > 0, s / np.sqrt(np.maximum(v, 1.0e-24)), np.nan)
    accept = (
        (n >= np.ceil(0.8 * n[:, :1]))
        & (days >= np.maximum(1, days[:, :1] - 1))
        & np.isfinite(score)
    )
    accept[:, 0] = False
    return score, n, days, positive, accept


def read(stage, full=None):
    m = pd.read_csv(profiles / (stage + ".csv"), float_precision="round_trip")
    target = pd.read_csv(
        profiles / (stage + "-targets.csv"), float_precision="round_trip"
    )
    labels = target.label.unique()
    bank = dict(
        labels=labels, rd=target[["ra", "de"]].values.reshape(len(m), len(labels), 2)
    )
    for key in ["F", "E", "A"]:
        bank[key] = target[key].values.reshape(len(m), len(labels), 1).astype("f4")
    if full is not None:
        bank.update(full)
    prediction = pd.read_csv(forecast / "predictions.csv", float_precision="round_trip")
    for j, tag in enumerate(bank["labels"]):
        if tag == "pilot_refit":
            sel = pd.read_csv(
                forecast / "extra_refined.csv", float_precision="round_trip"
            )
        else:
            sel = prediction[prediction.label.eq(tag)]
        np.testing.assert_allclose(
            bank["rd"][:, j, :],
            sel.set_index("tile").loc[m.tile, ["ra", "de"]].values,
            atol=1.0e-9,
            rtol=0.0,
        )

    z = (bank["F"] / bank["E"] - m.med.values[:, None, None]) / m.noise_scale.values[
        :, None, None
    ]
    w = (
        m.weight_adu.values[:, None, None]
        / bank["E"]
        / m.noise_scale.values[:, None, None]
    )
    return m, bank, z, w


def inspect(stage, locked=None, raw=None):
    m, bank, z, w = read(stage, raw)
    full = stage == "train"
    score, n, days, pos, valid = summed(m, z, w)
    j = int(np.nanargmax(score[:, 0])) if full else 0
    indices = np.arange(len(score)) if full else np.array([0])
    nominal = score[j, 0]
    mask = valid[indices].all(0)
    peak = np.max(abs(score[indices]), axis=0)
    tag = str(bank["labels"][j])
    if locked is not None:
        assert tag == locked
    controls = pd.read_csv(audit / ("controls_" + stage + ".csv"))
    if raw is not None:
        np.testing.assert_allclose(controls.score, score[j], atol=0.001, equal_nan=True)
        np.testing.assert_allclose(controls.maxabs, peak, atol=0.001, equal_nan=True)
        np.testing.assert_array_equal(mask, controls.accept)
    np.testing.assert_allclose(controls.score.iloc[0], nominal, atol=0.0001)
    top = controls.maxabs[controls.accept].max()
    nt = int(controls.accept.sum())
    assert nt >= 500
    sub = slice(j, j + 1)
    aperture = bank["A"][:, sub]
    tab = summed(m, aperture, np.ones_like(aperture))[0][0, 0]
    equal = summed(m, z[:, sub], np.ones_like(z[:, sub]))[0][0, 0]
    low = min(summed(m, z[:, sub], w[:, sub], d)[0][0, 0] for d in m.date.unique())
    if stage in ["train", "check"]:
        result = json.loads((audit / (stage + "-result.json")).read_bytes())
        assert tag == result["label"]
        np.testing.assert_allclose(
            [nominal, top, low, tab, equal],
            [
                result["score"],
                result["maxabs"],
                result["omit_min"],
                result["checks"]["aperture"]["score"],
                result["checks"]["equal_psf"]["score"],
            ],
            atol=1.0e-4,
        )
        flag = (
            nominal > (5.5 if full else 4.5)
            and nominal > top
            and days[j, 0] >= 4
            and pos[j, 0] >= 3
            and n[j, 0] >= 6
        )
        assert flag == result["flag"]
    else:
        result = pd.read_csv(audit / "extra_results.csv")
        rows = result[result.step == stage].set_index("kind")
        np.testing.assert_allclose(
            [nominal, top, low, tab, equal, score[1, 0]],
            [
                rows.loc["primary", "score"],
                rows.loc["primary", "high"],
                rows.loc["primary", "omit_min"],
                rows.loc["aperture", "score"],
                rows.loc["equal", "score"],
                rows.loc["refit", "score"],
            ],
            atol=1.0e-4,
        )
        flag = nominal > 4.5 and nominal > top and days[j, 0] >= 4 and pos[j, 0] >= 4
        if stage == "new":
            assert flag == rows.loc["primary", "pass_primary"]
    print(
        f"{stage:7s} {tag:12s} {n[j,0]:2d} images   {pos[j,0]}/{days[j,0]} positive dates   {nominal:.3f} vs {top:.3f} over {nt} paths   aperture {tab:.3f}   omit minimum {low:.3f}"
    )
    return tag


def main():
    before = (audit / "train-lock.json").read_bytes()
    assert (
        hashlib.sha256(before).hexdigest()
        == "b13a3f87879e90c826fc662b5bcdda06b2c9d3d9f45ae9f4269f4b6415cb4499"
    )
    chosen = inspect("train")
    assert chosen == json.loads(before)["label"]
    inspect("check", chosen)
    for step in ["new", "repeat"]:
        if (profiles / (step + ".csv")).exists():
            inspect(step, chosen)


if __name__ == "__main__":
    main()
