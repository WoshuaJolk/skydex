"""Compute all tables from published releases and the optical extracts."""

import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord, search_around_sky
import astropy.units as u
from scipy.spatial import cKDTree

here = Path(__file__).resolve().parent
root = Path(sys.argv[1])


def read(f, h, skip=False):
    p = root / (f + ".csv")
    assert sha256(p.read_bytes()).hexdigest() == h
    return pd.read_csv(p, skiprows=[1] if skip else [])


d1 = read(
    "dr1", "e0346a4bedba17630d52f364676417a0fb270777ec3bcf62d57b2efddc6712a6", True
)
d2 = read("dr2", "9c612acac23776b99630f72330f818ca01b6e76517d0107a7872b056b703db4a")
spec = read(
    "spec5", "5004eadb0f2740fdea7180ef81d42e57830b24d607aa2f8449d265f939822885", True
)
opt = read("dr9", "556e8f983cf639ee0f51a94675d74d676e48f4b92f134edc3977654de719e658")
field = read(
    "field", "15bc61bd1c1a20f3bf8cbe26d1e6f90ce391382a36721eaa48f064653d9189c5"
)


def dump(name, x):
    pd.DataFrame(x).to_csv(here / (name + ".csv"), index=False, float_format="%.15g")


def xy(t):
    return SkyCoord(t.ra, t.dec, unit="deg")


x1 = xy(d1)
x2 = xy(d2)
i, j, d, _ = search_around_sky(x1, x2, 3 * u.arcmin)
k = abs(d1.cz.values[i] - d2.v_opt.values[j]) <= 150
i, j, d = i[k], j[k], d[k]
m = d1.iloc[i].reset_index(drop=True)
n = d2.iloc[j].reset_index(drop=True)
unique = ~(m.ID_FASHI.duplicated(False) | n.fashi_id.duplicated(False))
M = pd.DataFrame(
    dict(
        dr1=m.ID_FASHI,
        dr2=n.fashi_id,
        sep_as=d.arcsec,
        dv=n.v_opt - m.cz,
        width_ratio=n.W_50 / m.W_50,
        fit_ratio=n.S_bf / m.S_bf,
        sum_ratio=n.S_sum / m.S_sum,
    )
)
targets = [20230036963, 20230041359, 20230053721, 20230050571]
s = d1[d1.ID_FASHI.isin(targets)]
X = np.c_[np.log(d1.SNR), np.log(d1.W_50), np.log(d1.S_sum), d1.cz]
X = (X - X.mean(0)) / X.std(0)
records = []
test = []
for idx, t in s.iterrows():
    near = np.argsort(np.linalg.norm(X - X[idx], axis=1))
    near = near[~np.isin(near, s.index)][:100]
    pool = d1.iloc[near]
    tab = pd.DataFrame(
        dict(
            target=t.ID_FASHI,
            dr1=pool.ID_FASHI,
            rank=np.arange(1, 101),
            recovered=np.isin(near, i).astype(int),
        )
    )
    records.append(tab.merge(M[unique], on="dr1", how="left"))
    dist = x1[idx].separation(x2).arcsec
    dv = abs(d2.v_opt - t.cz)
    assert np.array_equal(
        np.sort(j[i == idx]), np.flatnonzero((dist <= 180) & (dv <= 150))
    )
    match = (i == idx) & unique.values
    assert match.sum() == (i == idx).sum() <= 1
    info = dict(
        dr1=t.ID_FASHI,
        name=t.Name,
        ra=t.ra,
        dec=t.dec,
        cz=t.cz,
        distance=t.distance,
        W50=t.W_50,
        S_bf=t.S_bf,
        S_sum=t.S_sum,
        nearest_any_as=dist.min(),
        nearest_dv150_as=dist[dv <= 150].min(),
    )
    if match.any():
        a = n[match].iloc[0]
        info.update(M[match].iloc[0].to_dict())
        info.update(
            ra2=a.ra,
            dec2=a.dec,
            cz2=a.v_opt,
            distance2=a.distance,
            W50_2=a.W_50,
            W50_err2=a.W_50_err,
            W20_2=a.W_20,
            S_bf2=a.S_bf,
            S_sum2=a.S_sum,
            logM2=a.mass,
            snr2=a.snr,
        )
    test.append(info)
dump("radio", test)
dump("matches", pd.concat(records))
ref = spec.merge(
    pd.DataFrame(
        dict(
            ID_FASHI=m.ID_FASHI,
            ra=n.ra,
            dec=n.dec,
            snr=n.snr,
            v=n.v_opt,
            shift=d.arcsec,
        )
    )[unique],
    on="ID_FASHI",
)
ref = ref[(abs(ref.z_SDSS * 299792.458 - ref.v) < 100) & ref.snr.between(10, 20)].copy()
ref["offset_as"] = (
    xy(ref).separation(SkyCoord(ref.RA_SDSS, ref.DEC_SDSS, unit="deg")).arcsec
)
dump("sdss_control", ref[["ID_FASHI", "snr", "shift", "offset_as"]])
for title, data, col, num in [
    ("first", d1, "ID_FASHI", targets[0]),
    ("second", d2, "fashi_id", 20260163046),
]:
    a = data[data[col] == num].iloc[0]
    sky = xy(data)
    pos = xy(a)
    arc = pos.separation(sky)
    dv = abs(
        data["cz" if title == "first" else "v_opt"]
        - a["cz" if title == "first" else "v_opt"]
    )
    near = (dv <= 500) & (data[col] != num)
    ii = np.argmin(np.where(near, arc.arcmin, np.inf))
    row = dict(
        release=title,
        target=num,
        neighbor=data[col].iloc[ii],
        name=data.name.iloc[ii] if title == "second" else data.Name.iloc[ii],
        angle_arcmin=arc.arcmin[ii],
        dv=dv.iloc[ii],
        distance=a.distance,
        z=a.z_opt if title == "second" else a.z,
    )
    if title == "first":
        neighbors = [row]
        old = pos
    else:
        neighbors.append(row)
        now = pos
dump("neighbors", neighbors)
ext = opt[
    opt.type.isin(["DEV", "EXP", "SER", "REX"]) & opt.dered_mag_r.between(0, 22.5)
].copy()
pos = xy(ext)
ext["old_as"] = old.separation(pos).arcsec
ext["new_as"] = now.separation(pos).arcsec
ext["east_as"], ext["north_as"] = [x.arcsec for x in old.spherical_offsets_to(pos)]
ext = ext[(ext.old_as <= 90) | (ext.new_as <= 70)].sort_values("new_as")
dump("optical", ext)
blue = ext[ext.ls_id == 9907738792299197].iloc[0]
chart = [dict(group="DR1", east=0, north=0)]
e, b = old.spherical_offsets_to(now)
chart.append(dict(group="DR2", east=e.arcsec, north=b.arcsec))
for _, v in ext.iterrows():
    chart.append(
        dict(
            group="Blue galaxy" if v.ls_id == blue.ls_id else "Other extended sources",
            east=v.east_as,
            north=v.north_as,
        )
    )
dump("sky", chart)
assert blue.ls_id in field.ls_id.values
rng = np.random.default_rng(662)
trial = now.directional_offset_by(
    rng.uniform(0, 360, 100000) * u.deg,
    np.arccos(
        rng.uniform(np.cos(np.deg2rad(40 / 60)), np.cos(np.deg2rad(5 / 60)), 100000)
    )
    * u.rad,
)
assert (
    trial.ra.deg.min() > 250.57
    and trial.ra.deg.max() < 253.33
    and trial.dec.deg.min() > 54.45
    and trial.dec.deg.max() < 56.03
)
rows = []
for limit in [19, blue.dered_mag_r, 20]:
    galaxies = field[field.dered_mag_r <= limit]
    tree = cKDTree(xy(galaxies).cartesian.xyz.value.T)
    chord = tree.query(trial.cartesian.xyz.value.T)[0]
    dist = np.degrees(2 * np.arcsin(chord / 2)) * 3600
    for radius in [blue.new_as, blue.old_as, 87]:
        rows.append(
            dict(
                r_limit=limit,
                objects=len(galaxies),
                radius_as=radius,
                trials=len(dist),
                hits=sum(dist <= radius),
            )
        )
dump("incidence", rows)
