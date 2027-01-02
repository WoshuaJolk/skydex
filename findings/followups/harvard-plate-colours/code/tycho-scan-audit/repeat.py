"""Repeat the scan experiment against the frozen manifest. No files are uploaded."""

import hashlib, json, time, urllib.request, urllib.error
import numpy as np
import pandas as pd

api = "https://api.starglass.cfa.harvard.edu/public"
catalog = (
    "https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_tycho2.tdat.gz"
)
catalog_sha = "f6635a44fb3e1095339b713a6ab34384e52efb308b64b81afa7d85de594cf9ad"


def query(url):
    for i in range(3):
        time.sleep(1.1)
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "HarvardColourAudit/1.0"}
            )
            with urllib.request.urlopen(req, timeout=180) as response:
                return response.read()
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503) or i == 2:
                raise
            time.sleep(max(int(exc.headers.get("Retry-After", "0")), 60 * 2**i))


def checked(f, sha, fetch):
    data = f.read_bytes() if f.exists() else fetch()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(
            f"Changed data for {f.name}. Check archive version before comparing."
        )
    if not f.exists():
        f.write_bytes(data)


def mosaic(p):
    d = json.loads(query(f"{api}/plates/p/{p}/mosaic"))
    assert d["plate_id"] == p and d["bin_factor"] == "16"
    return query(d["presigned_link"])


def repeat(cache, inputs, measured, only):
    import response
    from astropy.io import fits

    (cache / "fits").mkdir(exist_ok=True, parents=True)
    checked(cache / "ty4", catalog_sha, lambda: query(catalog))
    frames = pd.read_csv(
        cache / "ty4",
        sep="|",
        usecols=[2, 3, 4, 5, 17, 18, 19, 20, 21],
        skiprows=72,
        header=None,
        compression="gzip",
        chunksize=200000,
        dtype=float,
        comment="<",
    )
    np.save(cache / "tycho.npy", np.vstack([a.dropna().values for a in frames]))
    response.initialize(cache)
    if only:
        assert set(only) <= {r["plate"] for r in inputs}
    for r in inputs:
        p = r["plate"]
        if only and p not in only:
            continue
        file = cache / "fits" / (p + ".fits")
        checked(file, r["sha256"], lambda: mosaic(p))
        h = fits.getheader(file, 1)
        assert (
            h["C_SERIES"].strip().lower() + ("%05d" % int(h["C_PLATE"]))
            == r["header_id"]
        )
        assert str(h.get("DATE-OBS", ""))[:10] == r["fits_date"]
        if p != r["header_id"] or abs(float(h["CRVAL2"])) > 90:
            print(p, "header exclusion verified")
            continue
        pair = response.run(p, int(r["star_date"][:4]))
        for sample, raw in zip(["primary", "isolated"], pair):
            expected = measured[(p, sample)]
            assert set(expected) == set(raw) - {"plate"}
            for key, val in expected.items():
                if not np.isclose(raw[key], val, atol=0.00001, rtol=0):
                    raise ValueError((p, sample, key, raw[key], val))
        print(p, "verified", flush=True)
