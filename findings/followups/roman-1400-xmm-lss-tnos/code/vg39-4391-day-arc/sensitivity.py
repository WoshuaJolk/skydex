from pathlib import Path
import numpy as np, pandas as pd
import native as core
from dynamics import elements, norm, sec, directions, axes


def variant(q, a, tag):
    t = q.copy()
    mask = np.ones(len(t), bool)
    if tag.startswith("omit_"):
        mask = t.date.ne(tag[5:]).values
    if tag.startswith("year_"):
        mask = t.season.ne(int(tag[5:])).values
    if tag == "no_train":
        mask = t.step.ne("train").values
    if tag == "no_check":
        mask = t.step.ne("check").values
    if tag == "no_extra":
        mask = t.step.isin(["train", "check", "later"]).values
    if tag == "no_repeat":
        mask = t.step.ne("repeat").values
    if tag == "no_early":
        mask = t.step.eq("later").values
    if tag == "no_VST":
        mask = t.instrument.ne("V").values
    if tag == "no_later_DECam":
        mask = t.instrument.ne("D").values
    if tag == "no_Roman":
        a = a[a.group.ne("Roman")].copy()
    if tag == "no_Rubin":
        a = a[a.group.ne("PPDB")].copy()
    if tag == "no_MPC":
        a = a[a.group.ne("MPC")].copy()
    if tag == "split":
        t["band"] = t.band + "_" + t.date
    if tag == "floor20":
        a = a.copy()
        f = a.group.eq("Roman")
        a.loc[f, "sig"] = np.hypot(a.loc[f, "sig"], 0.018)
    return t, a.reset_index(drop=True), mask


def solve(q, im, psf, J, data, state, tag, save=None):
    t, a, mask = variant(q, data, tag)
    use = np.flatnonzero(mask)
    t = t.loc[mask].reset_index(drop=True)
    model = core.prep(
        "K004",
        t,
        im[use],
        psf[use],
        J[use],
        np.ones(len(t), bool),
        state,
        a,
        inflate=1.7 if tag == "inflate" else 1.0,
    )
    out, z, B, g, C = core.fit(
        "K004",
        model,
        tag=tag,
        report=False,
        loss="linear" if tag == "linear" else "soft_l1",
        save=False,
    )
    par = elements(z[None])[0]
    scatter = elements(
        z[None] + np.random.default_rng(100).normal(size=(3000, 6)) @ B.T
    ).std(0)
    use = out.use
    res = directions(z, a) - axes(a.ra.values, a.de.values)[0]
    chi2 = np.sum((norm(res) * sec / a.sig.values) ** 2)
    stats = dict(
        tag=tag,
        frames=int(use.sum()),
        days=int(out.loc[use, "date"].nunique()),
        pilot=int((out.step.isin(["train", "check"]) & use).sum()),
        fresh=int((out.step.isin(["repeat", "new"]) & use).sum()),
        catalog=len(a),
        chi2=chi2,
        d2=out.d2[use].sum(),
        **dict(zip(["r", "a", "q", "e", "i"], par)),
        **dict(zip(["sr", "sa", "sq", "se", "si"], scatter)),
        **dict(zip(["x", "y", "z", "vx", "vy", "vz"], z))
    )
    if tag != "split":
        stats.update(
            {
                "mag_" + b: 24.0 - 2.5 * np.log10(max(0.0001, v))
                for b, v in zip(model["bands"], g[6:])
            }
        )
    if save:
        np.savez(save.with_suffix(".npz"), z=z, basis=B, g=g, C=C)
        out.to_csv(save.with_suffix(".csv"), index=False)
    print(
        tag,
        stats["frames"],
        round(chi2, 2),
        np.round(par, 7),
        np.round(scatter[:3], 6),
        flush=True,
    )
    return stats, z, B
