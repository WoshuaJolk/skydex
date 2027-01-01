"""GCT0010 paired image audit by Christian Bolivar (@cbolivarmedia-source).
MIT for this code. Prepared with OpenAI Codex. Adapted from Wentao Li's stat19.py
and tables (MIT and CC BY 4.0 respectively) in the adjacent directory at
https://github.com/dexes-org/skydex/tree/e1bf91a2a091330a5988f96dfca46217796e5e19/findings/followups/gct0010/code/gct0010-ztf-90-exposures

Run audit.py in a clean working directory with the two source folders adjacent.
Default: replay both original stacks plus the common and full-image stacks from
tables, offline. Writes summary.csv, paths.csv and profiles.csv in the output
directory. The target is column 0 and the 436 controls are in stat19 grid order.
"fresh" excludes dates in used.csv. "paired" uses one exposure in each field
per date and filter, restricted to the original 90 before rejections.
--example: verify one difference pair directly from IRSA (about 8 MB).
--images: retrieve all 180 small files plus 90 full difference quadrants from
IRSA (about 700 MB), validate digests, remeasure and compare with both studies.
--cache DIR: reuse DIR/frames and DIR/quadrants. Resume by rerunning on errors.
Use normal Python (assertions enabled). Tested on Python 3.12, numpy 2.3.5,
pandas 2.2.3. Image modes also use scipy 1.17.0, astropy 8.0.3, fitsio 1.4.2.
No orbit fit. No inference of significance from correlated comparison tracks.
"""

import argparse
import gzip
import hashlib
import json
import time
import warnings
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import numpy as np
import pandas as pd

if not __debug__:
    raise RuntimeError("Run without -O")
BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "gct0010-ztf-90-exposures"
DIGESTS = {
    "BD-responses.csv": "b1bc5269db55ecea57cd5ea6c4c2cf7f05732f31ef74e8af043e33a5c88d0484",
    "BD-used.csv": "31b6b61e2049967ef426486885304b4db3ef92d67512be3163f0891da100b5cd",
    "BS-responses.csv": "983e6f606326dedfbc0d3cb680ae25e91cb7870ad5c71b1d2841382095a49b2c",
    "BS-used.csv": "e02c8068e4a1ec2efe7760ad6933da3b76afeacca9d989c55e0d90edbe72bc95",
    "D-responses.csv": "42071cca6ec8ccee9a5b4e8cd81c73e286c4fb3f52125526bd49e3638f877cec",
    "D-used.csv": "97b86d38995a433473d0955e53c7aa973efdf6452dc1568d8a20caddd1b71c2a",
    "S-responses.csv": "20986f86e1519a311343aa6b9d192b6dc37d94b426fcacf71a7cb08aaa60db92",
    "S-used.csv": "898ce25a2fd7506175c214d1c28efdc2b3c508044d21defd02abbb141257c9d0",
    "independent.csv": "4ec5d925aa3ec65694e348b6e22bbd568676532866c93fdb931535acec7b2628",
    "planA.csv": "629553aad5d9d23ffe93a953801053c49a1885f0e9065ecc8a3dfdc5eb03c911",
    "pooled.csv": "46a03b4eb3ff102ae511090d36e5d2f2b6e1f61e778da8ad6a44d8fbe4a63eb6",
    "receipts.jsonl": "09b4b43128e1fc0778fc0cb3aef90e4992c99a26ef785dd59c3d88e2cc1f1a0f",
    "stageB.csv": "8379d477876f897218083655b223791d29998424570bc429deca225a652abecc",
    "used.csv": "d1b2eaa1ae06d37905e52c3f1c393cd0b78999cc99f13464a60541f0dd6794e6",
}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def source(name):
    return DATA / name


for name, digest in DIGESTS.items():
    if (
        hashlib.sha256(source(name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        != digest
    ):
        raise ValueError("Changed upstream input: " + name)


def retrieve(label, full=False):
    receipt = manifest[label]
    url = receipt["uri"]
    if not url.startswith("https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/"):
        raise ValueError(url)
    if full:
        url = url.split("?")[0]
        assert label[0] == "D" and url.endswith("_scimrefdiffimg.fits.fz")
        p = CACHE / "quadrants" / (label + ".fits.fz")
        digest = reference.loc[int(label[1:]), "parent_sha256"]
    else:
        p = CACHE / "frames" / (label + ".fits")
        digest = receipt["sha256"]
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        for trial in range(6):
            try:
                time.sleep(1)
                with urlopen(url, timeout=120) as r:
                    buf = r.read(60_000_000)
                if buf.startswith(b"\x1f\x8b"):
                    buf = gzip.decompress(buf)
                if hashlib.sha256(buf).hexdigest() != digest:
                    raise ValueError("Product changed: " + url)
                p.write_bytes(buf)
                break
            except (URLError, TimeoutError) as e:
                if (
                    trial == 5
                    or isinstance(e, HTTPError)
                    and e.code not in (429, 500, 502, 503, 504)
                ):
                    raise
                wait = getattr(e, "headers", {}).get("Retry-After", "")
                time.sleep(max(5 * 2**trial, int(wait) if wait.isdigit() else 0))
    if sha(p) != digest:
        raise ValueError("Cache checksum mismatch: " + str(p))
    return p


roster = pd.read_csv(source("independent.csv")).set_index("key")
old_dates = set(pd.read_csv(source("used.csv")).date)
plans = pd.concat(
    [pd.read_csv(source(x)) for x in ["planA.csv", "stageB.csv"]]
).set_index("filefracday")
manifest = {
    a["key"]: a
    for a in map(json.loads, source("receipts.jsonl").read_text().splitlines())
}
east, north = np.array(
    [(0.0, 0.0)]
    + [
        (4.5 * x, 4.5 * y)
        for x in range(-10, 11)
        for y in range(-10, 11)
        if x * x + y * y > 1
    ]
).T
assert len(east) == 437 and len(roster) == 90 and set(roster.index) == set(plans.index)
orig = {}
for name in ("S", "D", "BS", "BD"):
    meta = pd.read_csv(source(name + "-used.csv"))
    rows = np.loadtxt(source(name + "-responses.csv"), delimiter=",")
    for i, k in enumerate(meta.frame):
        orig[name[-1] + str(k)] = rows[i, :437]


def pixel_grid(h, plan):
    return WCS(h).all_world2pix(
        plan.pta + east / 3600 / np.cos(np.deg2rad(plan.ptd)),
        plan.ptd + north / 3600,
        0,
    )


def measure(frame, xy, seeing, kind):
    # Follow Li's fixed grid, filtering, coverage and rejection rules.
    a = frame.astype(float)
    sigma = seeing / 2.355
    if kind == "D":
        bad = (~np.isfinite(a)) | (np.abs(a) > 1.0e5)
        if bad.mean() > 0.1:
            return None, "bad-area"
        sm = gaussian_filter(np.where(bad, 0, a), sigma)
        sm[maximum_filter(bad, size=9)] = np.nan
    else:
        a -= np.nanmedian(a)
        a = np.clip(a / (1.4826 * np.nanmedian(np.abs(a))), -5, 5)
        sm = gaussian_filter(a, sigma) - gaussian_filter(a, sigma * 3)
    x, y = xy
    z = map_coordinates(sm, [y, x], order=1, cval=np.nan)
    if not np.isfinite(z[0]):
        return None, "center"
    if np.isfinite(z).mean() < 0.8:
        return None, "grid"
    z = z - np.nanmedian(z[1:])
    mad = 1.4826 * np.nanmedian(abs(z[1:]))
    if not mad > 0:
        return None, "scale"
    return z / mad, "kept"


def sample(k, kind):
    label = kind + str(k)
    p = retrieve(label)
    checksum = manifest[label]["sha256"]
    a, h = fits.getdata(p, header=True)
    plan = plans.loc[k]
    assert h["FIELDID"] == plan.field and h["FILTER"][-1] == plan.filtercode[-1]
    assert abs(h["OBSJD"] - 2400000.5 + h["EXPTIME"] / 172800 - plan.mjd) < 1 / 86400
    xy = pixel_grid(h, plan)
    seeing = h.get("SEEING", plan.seeing) if kind == "D" else plan.seeing
    old, status = measure(a, xy, seeing, kind)
    assert status == "kept"
    np.testing.assert_allclose(
        old, orig[label], rtol=1e-7, atol=1e-7, equal_nan=True, err_msg=label
    )
    meta = dict(
        key=k,
        kind=kind,
        date=plan.date,
        field=plan.field,
        band=plan.filtercode,
        sha256=checksum,
        published=float(orig[label][0]),
        replayed=old[0],
    )
    if kind == "S":
        return meta, old, None
    q = retrieve(label, True)
    b, bh = fits.getdata(q, header=True)
    assert abs(bh["OBSJD"] - h["OBSJD"]) < 1e-8
    offset = np.array([bh["CRPIX1"] - h["CRPIX1"], bh["CRPIX2"] - h["CRPIX2"]])
    x0, y0 = np.rint(offset).astype(int)
    xp, yp = pixel_grid(bh, plan)
    np.testing.assert_allclose([xp - x0, yp - y0], xy, rtol=0, atol=1e-4)
    ss = np.s_[y0 : y0 + a.shape[0], x0 : x0 + a.shape[1]]
    full = b[ss].copy()
    del b
    # Two independently implemented readers of the compressed file.
    f2 = fitsio.read(str(q), ext=1)[ss]
    np.testing.assert_array_equal(full, f2)
    del f2
    valid = np.isfinite(full)
    same = (full == a) & valid
    lost = (~valid) & np.isfinite(a)
    fixed, status = measure(full, xy, seeing, kind)
    meta.update(
        parent_sha256=sha(q),
        x0=x0,
        y0=y0,
        width=a.shape[1],
        height=a.shape[0],
        pixels=a.size,
        finite_parent=int(valid.sum()),
        equal_finite=int(same.sum()),
        missing_parent=int((~valid).sum()),
        missing_crop=int((~np.isfinite(a)).sum()),
        lost_mask=int(lost.sum()),
        min_fill=a[lost].min() if lost.any() else np.nan,
        max_fill=a[lost].max() if lost.any() else np.nan,
        below_old_cut=int((abs(a[lost]) <= 1e5).sum()),
        status=status,
        rerun=fixed[0] if fixed is not None else np.nan,
    )
    # Numeric diagnostic only. Discarding pixels by intensity would also discard real data.
    assert same.sum() == valid.sum()
    for col in (
        "missing_parent",
        "lost_mask",
        "equal_finite",
        "below_old_cut",
        "status",
        "x0",
        "y0",
    ):
        assert meta[col] == reference.loc[k, col], (
            col,
            k,
            meta[col],
            reference.loc[k, col],
        )
    return meta, old, fixed


def collect():
    rows = []
    scores = {"science": {}, "cutout": {}, "parent": {}}
    for k in sorted(roster.index):
        for kind in ("S", "D"):
            meta, old, fixed = sample(k, kind)
            rows.append(meta)
            scores["science" if kind == "S" else "cutout"][k] = old
            if fixed is not None:
                scores["parent"][k] = fixed
    log = pd.DataFrame(rows)
    log.to_csv(OUT / "checks.csv", index=False)
    a = pd.DataFrame(scores["parent"]).T.rename_axis("key")
    a.to_csv(OUT / "parent.csv", float_format="%.10g")
    assert set(a.index) == set(derived.index)
    np.testing.assert_allclose(
        a.loc[derived.index].values,
        derived.values,
        rtol=1e-7,
        atol=1e-7,
        equal_nan=True,
    )
    return scores


def offline():
    scores = {
        m: {k: orig[c + str(k)] for k in roster.index}
        for m, c in [("science", "S"), ("cutout", "D")]
    }
    scores["parent"] = {k: r.to_numpy() for k, r in derived.iterrows()}
    return scores


def subsets(keys, mode):
    t = roster.loc[sorted(keys)]
    yield "all", t.index
    yield "fresh", t.index[~t.date.isin(old_dates)]
    for field in (604, 605):
        yield str(field), t.index[t.field == field]
    for band in sorted(t.band.unique()):
        yield band, t.index[t.band == band]
    months = t.date.str[:7]
    for month in sorted(months.unique()):
        yield "omit " + month, t.index[months != month]
    if mode in ("cutout", "science"):
        paired = t[t.groupby(["date", "band"]).field.transform("nunique") == 2]
        assert (
            len(paired) == 46 and not paired.duplicated(["date", "band", "field"]).any()
        )
        for field in (604, 605):
            yield "paired " + str(field), paired.index[paired.field == field]


def stack(s):
    a = pd.DataFrame(s).T.clip(-3.5, 3.5)
    daily = a.groupby(roster.loc[a.index].date).mean()
    n = daily.count()
    result = (daily.sum() / np.sqrt(n)).where(n >= len(daily) * 0.8)
    return daily, result


def summarize(scores):
    checks = []
    joint = pd.DataFrame(dict(east_arcsec=east, north_arcsec=north))
    for name in ("science", "cutout", "common", "parent"):
        source = scores["cutout" if name == "common" else name]
        keys = scores["parent"] if name == "common" else source
        for test, selection in subsets(keys, name):
            sample = {k: source[k] for k in selection}
            if not sample:
                continue
            d, h = stack(sample)
            controls = h.iloc[1:].dropna()
            if test == "all":
                joint[name] = h
            npos = int((d[0] > 0).sum())
            checks.append(
                dict(
                    test=test,
                    mode=name,
                    exposures=len(sample),
                    dates=len(d),
                    positive=npos,
                    score=h[0],
                    strongest_abs=controls.abs().max(),
                    as_strong=int((abs(controls) >= abs(h[0])).sum()),
                    usable=len(controls),
                    north_negative=(h[north >= 22.5] < 0).sum(),
                    north_valid=h[north >= 22.5].count(),
                    south_negative=(h[north <= -22.5] < 0).sum(),
                    south_valid=h[north <= -22.5].count(),
                    screen=bool(
                        len(d) >= 8
                        and npos >= 0.7 * len(d)
                        and h[0] > 5
                        and h[0] > controls.abs().max()
                    ),
                )
            )

    profile = (
        joint.iloc[1:]
        .groupby("north_arcsec")[["science", "cutout", "common", "parent"]]
        .median()
        .reset_index()
    )
    c = pd.DataFrame(checks)
    baseline = pd.read_csv(baseline_path)
    for m, code in [("science", "ABS"), ("cutout", "ABD")]:
        for trial, old in [("all", "full"), ("fresh", "fresh")]:
            b = baseline[
                (baseline.method == "by date")
                & (baseline.data == code)
                & (baseline["sample"] == old)
            ].iloc[0]
            u = c[(c["mode"] == m) & (c.test == trial)].iloc[0]
            np.testing.assert_allclose(
                [u.score, u.strongest_abs, u.dates, u.positive, u.as_strong, u.usable],
                [b.score, b.ctrl, b.n, b.positive, b.beats, b.usable],
                atol=1e-6,
                rtol=0,
            )
    for table, file in [
        (joint, "paths.csv"),
        (c, "summary.csv"),
        (profile, "profiles.csv"),
    ]:
        table.to_csv(OUT / file, index=False, float_format="%.9g")
        pd.testing.assert_frame_equal(
            table, pd.read_csv(BASE / file), check_dtype=False, atol=1.0e-6, rtol=1.0e-6
        )
    print(c[c.test.isin(["all", "fresh"])].round(4).to_string(index=False))
    print("Verified original and revised tables. Output:", OUT)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--images", action="store_true")
    group.add_argument("--example", action="store_true")
    parser.add_argument("--cache", type=Path, default=Path("ztf-data"))
    parser.add_argument("--out", type=Path, default=Path("ztf-audit-output"))
    args = parser.parse_args()
    CACHE, OUT = args.cache, args.out
    if OUT.resolve() in (BASE, DATA):
        parser.error("Use a separate output folder")
    if args.images or args.example:
        import fitsio
        from astropy.io import fits
        from astropy.wcs import WCS, FITSFixedWarning
        from scipy.ndimage import gaussian_filter, map_coordinates, maximum_filter

        warnings.simplefilter("ignore", FITSFixedWarning)
    log = pd.read_csv(BASE / "checks.csv")
    reference = log[log.kind == "D"].set_index("key")
    assert len(log) == 180 and set(reference.index) == set(roster.index)
    assert all(
        row.sha256 == manifest[row.kind + str(row.key)]["sha256"]
        for row in log.itertuples()
    )
    derived = pd.read_csv(BASE / "parent.csv", index_col="key")
    assert (
        set(derived.index) == set(reference[reference.status == "kept"].index)
        and derived.shape[1] == 437
    )
    baseline_path = source("pooled.csv")
    if args.example:
        print(sample(20260816468241, "D")[0])
    else:
        OUT.mkdir(exist_ok=True, parents=True)
        scores = collect() if args.images else offline()
        print(
            "Paired images",
            len(reference),
            "affected",
            int((reference.lost_mask > 0).sum()),
        )
        print(reference.status.value_counts())
        print(
            reference[
                [
                    "pixels",
                    "missing_parent",
                    "lost_mask",
                    "missing_crop",
                    "below_old_cut",
                    "equal_finite",
                ]
            ]
            .sum()
            .astype(int)
        )
        summarize(scores)
