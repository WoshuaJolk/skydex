"""Rebuild the independent full-detector peak catalogs and motion controls.

The default processes only the original search frames of S107 visit 1.
The --all option repeats the full historical scan, about 17.2 GB of transfer.
"""

from extract import med, mad, gaussian, trail
from dynamics import base
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from scipy.ndimage import maximum_filter
from scipy.signal import fftconvolve
from astropy.io import fits
from astropy.wcs import WCS
import io, sys, time, hashlib, requests, os, json, argparse
from pathlib import Path

targets = pd.read_csv(base / "objects.csv").set_index("id")
directory = Path("jwds")
tmp = Path("temporary")


def read(r, cache=False):
    assert r.obs_release_date <= "2026-12-27"
    name = r.obs_id + "_cal.fits"
    url = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/" + name
    p = tmp / name
    if p.exists():
        raw = p.read_bytes()
    else:
        with requests.get(
            url, stream=True, headers={"Range": "bytes=0-17279999"}, timeout=80
        ) as a:
            a.raise_for_status()
            if (
                a.status_code == 206
                and a.headers.get("content-range", "bytes 0-").split("-")[0]
                != "bytes 0"
            ):
                raise ValueError("range")
            b = bytearray()
            for chunk in a.iter_content(131072):
                b.extend(chunk)
                if len(b) >= 17280000:
                    break
            raw = bytes(b[:17280000])
        if cache:
            p.write_bytes(raw)
        time.sleep(0.24)
    assert raw[:6] == b"SIMPLE", raw[:65]
    with fits.open(io.BytesIO(raw), lazy_load_hdus=True) as h:
        assert h[1].name == "SCI"
        a = h[0].header.copy()
        b = h[1].header.copy()
        img = h[1].data.astype("f4")
        assert b["BUNIT"] == "MJy/sr"
        assert abs(a["EXPMID"] - r.mjd) < 1 / 86400
        assert img.shape == (2048, 2048)
    return a, b, img, hashlib.sha256(raw).hexdigest()


def analyze(r, img, h):
    w = WCS(h)
    p, k, dx, dy, b, pix = trail(w, r, h)
    good = np.isfinite(img)
    sig = mad(img[::4, ::4])
    base = med(img[::4, ::4])
    v = np.nan_to_num(img - base, nan=0.0, posinf=0.0, neginf=0.0)
    # Limit bright-star leakage into faint surrounding sky
    z = fftconvolve(np.clip(v, -1000 * sig, 1000 * sig), k, mode="same")
    z -= med(z[::3, ::3])
    noise = mad(z[::3, ::3])
    m = (z > 4.0 * noise) & (z == maximum_filter(z, 5)) & good
    border = len(k) // 2 + 2
    m[:border] = False
    m[-border:] = False
    m[:, :border] = False
    m[:, -border:] = False
    y, x = np.where(m)
    if len(x) > 15000:
        raise ValueError("too many peaks")

    def sub(a, b, c):
        return np.clip(
            0.5 * (a - c) / np.minimum(a + c - 2 * b, -0.001 * noise), -0.7, 0.7
        )

    xx = x + sub(z[y, x - 1], z[y, x], z[y, x + 1])
    yy = y + sub(z[y - 1, x], z[y, x], z[y + 1, x])
    pos = w.all_pix2world(np.c_[xx, yy], 0)
    n = len(p) // 2
    u = np.arange(-n, n + 1)
    sample = v[
        y[:, None, None] + u[None, :, None], x[:, None, None] + u[None, None, :]
    ].copy()
    valid = good[
        y[:, None, None] + u[None, :, None], x[:, None, None] + u[None, None, :]
    ]
    p1 = p / p.max()
    central = p1 > 0.08
    frac = np.sum(valid * p, axis=(1, 2))
    pflux = z[y, x]
    # Matched-profile residual diagnostic (not used as a primary detection threshold)
    sky = np.median(sample[:, p1 < 0.008], axis=1)
    residual = (sample - sky[:, None, None] - p * pflux[:, None, None]) * valid
    rms = np.sqrt((residual[:, central] ** 2).mean(axis=1)) / sig
    scaled = pflux * 1.0e15 * h["PIXAR_SR"]
    return pd.DataFrame(
        dict(
            x=xx,
            y=yy,
            ra=pos[:, 0],
            dec=pos[:, 1],
            peak=img[y, x],
            flux_njy=scaled,
            snr=pflux / noise,
            mag=31.4 - 2.5 * np.log10(scaled),
            frac=frac,
            rms=rms,
        )
    ), dict(
        dx=dx,
        dy=dy,
        sigpix=sig,
        bkg=base,
        noise_njy=h["PIXAR_SR"] * noise * 1.0e15,
        psf=b,
        scale=pix,
    )


def run(r, keep=False):
    p = directory / (r.id + "-" + r.obs_id + ".csv.gz")
    if p.exists():
        return
    t = time.time()
    a, h, img, d = read(r._replace(vr=r.kr, vd=r.kn), keep)
    q, stats = analyze(r._replace(vr=r.kr, vd=r.kn), img, h)
    q.to_csv(p, index=False, float_format="%.10g")
    z = dict(
        id=r.id,
        obs_id=r.obs_id,
        filter=a["FILTER"],
        pupil=a["PUPIL"],
        mjd=a["EXPMID"],
        exposure=a["EFFEXPTM"],
        version=a["CAL_VER"],
        sha256=d,
        n=len(q),
        **stats,
    )
    p.with_suffix(".json").write_text(json.dumps(z, default=float))
    print(
        r.id,
        r.obs_id,
        round(time.time() - t, 2),
        a["FILTER"],
        len(q),
        round(stats["noise_njy"], 2),
        round(stats["dx"], 2),
        round(stats["dy"], 2),
        flush=True,
    )


def transform(d):
    xc = d.s_ra.mean()
    yc = d.s_dec.mean()
    c = np.cos(np.deg2rad(yc))
    b = (d.mjd.values - d.mjd.mean()) * 24
    tables = []
    for j, r in enumerate(d.itertuples(index=False)):
        f = directory / (r.id + "-" + r.obs_id + ".csv.gz")
        t = pd.read_csv(f)
        t["east"] = (t.ra - xc) * 3600 * c
        t["north"] = (t.dec - yc) * 3600
        t["basename"] = r.obs_id
        t["frame"] = j
        t["mjd"] = r.mjd
        t["dt"] = b[j]
        tables.append(t)

    # stable-source relative frame registration
    def match(t):
        return t[(t.snr > 8) & (t.frac > 0.8)][["east", "north"]].values

    ref = cKDTree(match(tables[0]))
    regs = []
    for j, t in enumerate(tables):
        p = match(t)
        w, indices = ref.query(p, distance_upper_bound=0.25)
        good = np.isfinite(w)
        if np.sum(good) < 5:
            reg = np.zeros(2)
            scatter = np.nan
        else:
            offsets = ref.data[indices[good]] - p[good]
            reg = np.median(offsets, axis=0)
            scatter = np.median(np.linalg.norm(offsets - reg, axis=1))
        t["east"] += reg[0]
        t["north"] += reg[1]
        regs.append([t.basename.iloc[0], reg[0], reg[1], np.sum(good), scatter])
    return (
        pd.concat(tables, ignore_index=True),
        pd.DataFrame(regs, columns=["frame", "regx", "regy", "nref", "scatter"]),
        xc,
        yc,
    )


def search(t, m0, v, rad=0.10, min_n=3, thresh=4.5, maglim=1.35, shift=False):
    v = np.array(v)
    q = t[(t.snr >= thresh) & (t.frac > 0.55) & (abs(t.mag - m0) < maglim)].copy()
    if not len(q):
        return []
    times = q.dt.values
    if shift:
        times = -times
    sky = q[["east", "north"]].values
    f = q.frame.values
    pos = sky - times[:, None] * v
    tr = cKDTree(pos)
    nn = tr.query_ball_point(pos, r=rad, return_length=True)
    done = set()
    out = []
    for i in np.argsort(-nn):
        if nn[i] < min_n:
            break
        if i in done:
            continue
        center = pos[i]
        for _ in range(2):
            around = np.array(tr.query_ball_point(center, r=rad), int)
            ix = around[np.argsort(np.sum((pos[around] - center) ** 2, axis=1))]
            ok = ix[np.unique(f[ix], return_index=True)[1]]
            if len(ok) < min_n:
                break
            center = pos[ok].mean(0)
        if len(ok) < min_n:
            continue
        dt = times[ok]
        if np.ptp(dt) * np.linalg.norm(v) < 0.35:
            continue
        done.update(ok)
        yy = sky[ok]
        fit = np.linalg.lstsq(np.c_[np.ones(len(ok)), dt], yy, rcond=None)[0]
        residual = np.linalg.norm(yy - fit[0] - fit[1] * dt[:, None], axis=1)
        err = np.linalg.norm(pos[ok] - center, axis=1)
        tx = q.iloc[ok]
        out.append(
            dict(
                n=len(ok),
                span=np.ptp(dt),
                ea=center[0],
                no=center[1],
                v1=fit[1, 0],
                v2=fit[1, 1],
                dv=np.linalg.norm(fit[1] - v),
                rms=np.sqrt((residual**2).mean()),
                err=np.sqrt((err**2).mean()),
                mag=tx.mag.median(),
                msig=mad(tx.mag.values),
                s=tx.snr.median(),
                sig=np.sqrt(np.sum(tx.snr.values**2)),
                inds=tx.index.tolist(),
            )
        )
    return sorted(out, key=lambda r: (r["n"], -r["err"]), reverse=True)


def trial(
    d, subset="train", angles=np.arange(0, 360, 10), report=True, min_n=3, **kwargs
):
    if subset:
        d = d[d.subset == subset]
    d = d.sort_values("mjd").reset_index(drop=True)
    r = d.iloc[0]
    m0 = targets.loc[r.id].mag_F129
    if not np.isfinite(m0):
        m0 = targets.loc[r.id].mag_median
    t, reg, xc, yc = transform(d)
    tests = []
    real = []
    for degrees in angles:
        theta = np.deg2rad(degrees)
        c, s = np.cos(theta), np.sin(theta)
        v = (r.vr * c - r.vd * s, r.vr * s + r.vd * c)
        h = search(t, m0, v, min_n=min_n, **kwargs)
        if degrees == 0:
            real = h
        tests.append(dict(angle=degrees, best=h[0]["n"] if h else 0, checks=len(h)))
    z = pd.DataFrame(tests)
    if report:
        print(
            r.group,
            "n",
            len(d),
            "max_reg",
            np.round(reg[["regx", "regy"]].abs().max().max(), 3),
            "med_scat",
            np.round(reg.scatter.median(), 3),
            "real",
            len(real),
            "null",
            z.iloc[1:].best.value_counts().to_dict(),
            flush=True,
        )
        for row in real[:4]:
            print(
                " ",
                row["n"],
                round(row["mag"], 3),
                round(row["err"], 3),
                round(row["dv"], 3),
                round(row["s"], 1),
                round(xc + row["ea"] / 3600 / np.cos(np.deg2rad(yc)), 7),
                round(yc + row["no"] / 3600, 7),
                flush=True,
            )
    return real, z, t, reg, (xc, yc)


def statflag(t):
    pos = t[["east", "north"]].values
    tree = cKDTree(pos)
    ij = tree.query_pairs(0.055, output_type="ndarray")
    i, j = ij.T
    m = (t.frame.values[i] != t.frame.values[j]) & (
        np.abs(t.mag.values[i] - t.mag.values[j]) < 1
    )
    mask = np.zeros(len(t), bool)
    mask[i[m & t.snr.values[j].__gt__(5)]] = True
    mask[j[m & t.snr.values[i].__gt__(5)]] = True
    return mask


def rank(d):
    r = d.iloc[0]
    m = targets.loc[r.id].mag_F129
    if not np.isfinite(m):
        m = targets.loc[r.id].mag_median
    t, reg, xc, yc = transform(d)
    t["repeat"] = statflag(t)
    candidates = t[t.rms.le(2.50) & (~t.repeat) & t.frac.ge(0.65)]
    rows = []
    for ang in np.arange(0, 360, 20):
        s, c = np.sin(np.deg2rad(ang)), np.cos(np.deg2rad(ang))
        v = (r.vr * c - r.vd * s, r.vr * s + r.vd * c)
        found = search(candidates, m, v, rad=0.10, min_n=3, thresh=4.5, maglim=1.35)
        robust = [
            u
            for u in found
            if u["err"] < 0.035
            and u["dv"] < 0.04
            and u["msig"] < 0.45
            and u["s"] >= 6.0
        ]
        wide = [
            u
            for u in found
            if u["err"] < 0.065
            and u["dv"] < 0.13
            and u["msig"] < 0.52
            and u["s"] >= 5.5
        ]
        best = (robust or wide or found or [{}])[0]
        rows.append(
            dict(
                id=r.id,
                group=r.group,
                nframes=len(d),
                npeaks=len(t),
                nusable=len(candidates),
                angle=ang,
                n=len(found),
                nwide=len(wide),
                nrobust=len(robust),
                n3=sum(u["n"] >= 3 for u in robust),
                n5=sum(u["n"] >= 5 for u in robust),
                best=best.get("n", 0),
                dv=best.get("dv", None),
                err=best.get("err", None),
                ea=best.get("ea", None),
                no=best.get("no", None),
            )
        )
    return pd.DataFrame(rows)


def sequence_rows(d):
    """Historical loose selection before testing stationary coincidences."""
    if len(d) < 3:
        return []
    found, _, t, reg, center = trial(d, subset=None, angles=[0], report=False)
    stationary = statflag(t)
    out = []
    seen = set()
    for u in found:
        if u["err"] >= 0.065 or u["msig"] > 0.52 or u["s"] < 5.5 or u["dv"] > 0.13:
            continue
        if u["n"] < max(3, int(np.ceil(0.57 * len(d)))):
            continue
        inds = tuple(u["inds"])
        if inds in seen:
            continue
        seen.add(inds)
        k = t.loc[u["inds"]]
        ra0 = center[0] + u["ea"] / 3600 / np.cos(np.deg2rad(center[1]))
        de0 = center[1] + u["no"] / 3600
        nstat = int(stationary[list(inds)].sum())
        out.append(
            dict(
                group=d.group.iloc[0],
                nf=len(d),
                n=u["n"],
                span=u["span"],
                ra0=ra0,
                dec0=de0,
                v1=u["v1"],
                v2=u["v2"],
                dv=u["dv"],
                err=u["err"],
                msig=u["msig"],
                s=u["s"],
                median_rms=k.rms.median(),
                nstat=nstat,
            )
        )
        if d.group.iloc[0] == "S107-jw07814001001-nrca1" and nstat == 0 and len(k) == 5:
            ra = center[0] + k.east.values / 3600 / np.cos(np.deg2rad(center[1]))
            de = center[1] + k.north.values / 3600
            sig = np.hypot(0.017, reg.scatter.fillna(0.03).values[k.frame.values] * 0.8)
            initial = (
                pd.read_csv(base / "initial.csv").set_index("label").loc[k.basename]
            )
            np.testing.assert_allclose(
                initial[["ra", "de", "sig"]],
                np.column_stack([ra, de, sig]),
                atol=1.0e-7,
                rtol=0,
            )
            print(
                "Search reproduced the five positions used for the forecast", flush=True
            )
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("scratch", nargs="?", default="scratch")
    p.add_argument("--all", action="store_true", help="Repeat the entire field scan")
    args = p.parse_args()
    path = Path(args.scratch)
    path.mkdir(exist_ok=True, parents=True)
    os.chdir(path)
    for folder in (directory, tmp):
        folder.mkdir(exist_ok=True)
    q = pd.read_csv(base / "search.csv", float_precision="round_trip")
    if not args.all:
        q = q[q.group == "S107-jw07814001001-nrca1"]
    output = []
    seq = []
    for group, d in q.groupby("group", sort=False):
        complete = d.digest.notna().all()
        d = d[d.digest.notna()].sort_values("mjd").reset_index(drop=True)
        for r in d.itertuples(index=False):
            run(r)
            outputfile = directory / (r.id + "-" + r.obs_id + ".csv.json")
            info = json.loads(outputfile.read_bytes())
            if info["sha256"] != r.digest:
                raise ValueError(f"{r.obs_id} changed since the scan")
            if info["n"] != r.peaks:
                raise ValueError(f"Peak count has changed in {r.obs_id}")
        seq.extend(sequence_rows(d))
        if complete:
            output.append(rank(d))
    checks = pd.concat(output, ignore_index=True)
    ref = pd.read_csv(base / "directions.csv")
    cols = ref.columns.tolist()
    ref = ref[ref.group.isin(q.group)]
    checks[cols].to_csv("directions.csv", index=False)
    pd.testing.assert_frame_equal(
        ref.reset_index(drop=True), checks[cols], check_dtype=False
    )
    sd = pd.DataFrame(seq)
    sd.to_csv("sequences.csv", index=False)
    original = pd.read_csv(base / "sequences.csv")
    original = original[original.group.isin(q.group)]
    assert len(sd) == len(original)
    print(len(sd), "historical sequences,", len(checks), "robustness checks")
    print(checks.groupby("angle")[["n", "nwide", "nrobust", "n5"]].sum().to_string())


if __name__ == "__main__":
    main()
