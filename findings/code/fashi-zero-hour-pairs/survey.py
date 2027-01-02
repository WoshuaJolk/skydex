"""Rebuild the pair search and Arecibo checks. Supply a local input directory."""

from pathlib import Path
import hashlib, gzip, io, sys
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord, search_around_sky
from astropy.io import fits
import astropy.units as u

here = Path(__file__).resolve().parent
root = Path(sys.argv[1])


def read(file):
    raw = (root / file).read_bytes()
    return gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw


def write(name, table):
    pd.DataFrame(table).to_csv(
        here / (name + ".csv"), index=False, float_format="%.14g"
    )


def sky(d):
    return SkyCoord(d.ra, d.dec, unit="deg")


for item in pd.read_csv(here / "inputs.csv").itertuples():
    assert hashlib.sha256(read(item.file)).hexdigest() == item.sha256, item.file
D = pd.read_csv(root / "dr2.csv")
B = pd.read_csv(root / "dr1.csv", skiprows=[1])
A = pd.read_csv(root / "a100.csv", skipinitialspace=True)
K = pd.read_csv(root / "cross.csv")
L = pd.read_csv(root / "seamls.csv")
assert [len(t) for t in (D, B, A, K)] == [156411, 41741, 31502, 28352]
assert D.fashi_id.is_unique and D.fashi_id.is_monotonic_increasing
X = sky(D)
i, j, d, _ = search_around_sky(X, X, 3 * u.arcmin)
raw = abs(D.ra.values[i] - D.ra.values[j])
wrap = raw > 180
dra = np.minimum(raw, 360 - raw) * 60
dd = abs(D.dec.values[i] - D.dec.values[j]) * 60
dv = np.round(abs(D.v_opt.values[i] - D.v_opt.values[j]), 2)
allpairs = pd.DataFrame(
    dict(
        first=D.fashi_id.values[i],
        second=D.fashi_id.values[j],
        arcsec=d.arcsec,
        gap=dv,
        seam=wrap.astype(int),
        ra_minutes=dra,
        dec_minutes=dd,
    )
)
allpairs = allpairs[i < j].sort_values("gap")


def sweep(x):
    return dict(
        n=len(x),
        crossings=x.seam.sum(),
        below1=(x.gap < 1).sum(),
        below10=(x.gap < 10).sum(),
        minimum=x.gap.min(),
        median=x.gap.median(),
    )


write(
    "sensitivity",
    [
        dict(radius_as=r, **sweep(allpairs[allpairs.arcsec < r]))
        for r in [30, 42, 45, 50, 60, 70, 75, 90, 120, 180]
    ],
)
pairs = allpairs[allpairs.arcsec < 60]
write("pairs", pairs)
box = allpairs[
    (allpairs.ra_minutes <= 2) & (allpairs.dec_minutes <= 2) & (allpairs.gap <= 50)
]
write("box", box)
print("2 arcmin box", sweep(box))
plot = pairs[pairs.gap <= 100].copy()
plot["position"] = np.where(plot.seam == 1, "Across zero hours", "Elsewhere")
write("chart", plot[["arcsec", "gap", "position"]])
targets = pairs[pairs.gap < 1]
assert len(targets) == 2 and targets.seam.sum() == 2
print("Near zero", pairs[pairs.seam == 1].to_string(index=False))
radios = []
spectra = []
optical = []
for hit in targets.itertuples():
    t = D[D.fashi_id.isin([hit.first, hit.second])]
    field = sky(t).cartesian.xyz.mean(axis=1).value
    field = SkyCoord(*field, representation_type="cartesian").spherical
    center = SkyCoord(field.lon, field.lat)
    close = center.separation(X).arcsec
    ref = t.v_opt.mean()
    near = (close <= 180) & (abs(D.v_opt - ref) <= 500)
    agc = A[
        (center.separation(SkyCoord(A.RAdeg_HI, A.DECdeg_HI, unit="deg")).arcsec <= 180)
        & (abs(A.Vhelio - ref) <= 500)
    ]
    assert len(agc) == 1
    agc = agc.iloc[0]
    aid = int(agc.AGCNr)
    assert agc.HIcode == 1
    assert (center.separation(sky(B)).arcsec <= 180).sum() == 0
    links = K[K.FASHI_ID.isin(t.fashi_id)]
    assert links.FASHI_ID.tolist() == [hit.first] and links.AGCNr.tolist() == [aid]
    opt = L[sky(L).separation(center).arcsec < 87].copy()
    opt["agc"] = aid
    for col, pos in zip(["first_as", "second_as"], sky(t)):
        opt[col] = sky(opt).separation(pos).arcsec
    optical.append(opt)
    afpos = SkyCoord(float(agc.RAdeg_HI), float(agc.DECdeg_HI), unit="deg")
    for row in D[near].itertuples():
        radios.append(
            dict(
                agc=aid,
                agc_cz=agc.Vhelio,
                agc_flux=agc.HIflux,
                agc_sep_as=afpos.separation(X[row.Index]).arcsec,
                linked=int(row.fashi_id in set(K.FASHI_ID)),
                selected=int(row.fashi_id in set(t.fashi_id)),
                **{
                    col: getattr(row, col)
                    for col in [
                        "name",
                        "fashi_id",
                        "ra",
                        "dec",
                        "v_opt",
                        "v_opt_err",
                        "freq",
                        "W_50",
                        "W_20",
                        "v_rad_min",
                        "v_rad_max",
                        "S_bf",
                        "S_sum",
                        "S_err",
                        "mass",
                    ]
                },
            )
        )
    with fits.open(io.BytesIO(read(f"ned{aid}.fits.gz"))) as hdul:
        h = hdul[1].header
        assert (
            h["OBJECT"] == f"AGC {aid}"
            and h["V21SYS"] == agc.Vhelio
            and h["DETCODE"] == 1
            and "Arecibo" in h["TELESCOP"]
        )
        data = hdul[1].data
        s = pd.DataFrame(
            dict(
                agc=aid,
                channel=np.arange(len(data)),
                freq=data["FREQUENCY"].astype(float),
                flux=data["FLUX"].astype(float),
                weight=data["WEIGHT"].astype(float),
            )
        )
        assert len(s) == 1024 and h["RESTFRQ"] == 1420405800.0
        np.testing.assert_allclose(
            data["VHELIO"], 299792.458 * (1420.4058 / s.freq - 1), atol=0.01, rtol=0
        )
        spectra.append(s)
write("members", radios)
write("optical", pd.concat(optical))
write("channels", pd.concat(spectra))
