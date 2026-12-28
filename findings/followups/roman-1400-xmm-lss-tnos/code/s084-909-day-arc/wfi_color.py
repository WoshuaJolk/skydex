"""Empirically aperture-corrected WFI photometry and solar-referenced flux ratios.

These are non-simultaneous, few-band broad-band measurements. Their uncertainties
include a calibration floor and matched field scatter. Neither a composition
measurement nor a light-curve solution follows from these colors.
"""

from pathlib import Path
import json, hashlib, re
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.io.votable import parse_single_table
import wfi_pair as w

from wfi_source import out as root


def mad(a):
    a = np.asarray(a)
    return 1.482602218 * np.nanmedian(abs(a - np.nanmedian(a)))


def calibration(keep):
    rows = []
    for b, u in keep.groupby("band"):
        ps = u[u.use]
        q = ps.C24.median()
        qdet = ps.groupby("detector").C24.median()
        m = ps.groupby("exposure").C24.median()
        qloose = u[u.psf_gof < 4].C24.median()
        qgaia = u[u.gaia].C24.median()
        err = np.max([0.02 * q, abs(qloose - q), abs(qgaia - q), mad(m), mad(qdet)])
        rows.append(
            dict(
                band=b,
                n=len(ps),
                detectors=len(qdet),
                cal_16=ps.C16.median(),
                cal_24=q,
                cal_35=ps.C35.median(),
                aperture_sd=err,
                robust_scatter=mad(ps.C24),
                exp_scatter=mad(m),
                det_scatter=mad(qdet),
                cal_24_relaxed=qloose,
                cal_24_gaia=qgaia,
                gaia_n=int(u.gaia.sum()),
            )
        )
    z = pd.DataFrame(rows)
    z.to_csv(root / "S084-corrections.csv", index=False)
    return z


def measured():
    obs = pd.read_csv(root / "S084-apertures.csv")
    rows = []
    for r in obs.itertuples(index=False):
        path = root / ("R1400-S084-" + r.exposure + ".npz")
        z = np.load(path)
        loc = np.array([z["ra"], z["de"]])
        header = (
            (root / (r.exposure + "_cal.asdf.MAST"))
            .read_bytes()
            .split(b"\xd3BLK")[0]
            .decode()
        )
        assert "flux: INCOMPLETE" in header and "photom: COMPLETE" in header
        unc = float(
            re.search(
                r"conversion_megajanskys_uncertainty:\s*([\d\.eE+-]+)", header
            ).group(1)
        )
        rec = type(
            "Record",
            (),
            dict(
                ra_deg=loc[0],
                dec_deg=loc[1],
                exposure=r.exposure,
                id="R1400-S084",
                visit=r.visit,
                band=r.filter,
                mjd_utc_mid=r.utc,
            ),
        )
        meta = w.record(rec, loc)[0]
        f = meta["nJy_per_rate"]
        meta.update(
            conversion_unc=unc,
            phot_unc=unc / meta["conv"],
            aperture_nJy=(r.rate - r.med) * f,
            field_nJy=r.spread * f,
            formal_nJy=r.formal * f,
            usable=bool(r.valid and r.goodpix == r.npix),
            x_center=r.x,
            y_center=r.y,
        )
        rows.append(meta)
    q = pd.DataFrame(rows)
    q.to_csv(root / "S084-estimates.csv", index=False)
    return q


def summarize(q, cal, sun):
    z = cal.set_index("band")
    u = sun.set_index("band")
    values = np.load(root / "S084-apertures.npz")["S"]
    ap = pd.read_csv(root / "S084-paired-f213-results.csv")
    px = ap[(ap.radius == 2.4) & (ap.group == "paired")].iloc[0]
    rows = []
    for band, p in q.groupby("filter"):
        t = p[p.usable]
        c = z.loc[band]
        if band == "F213":
            f = px.source - px["median"]
            n = px.n
            field = px.scatter
            diag = pd.read_csv(root / "S084-paired-f213-phot.csv")
            sel = diag[diag.radius == 2.4]
            assert len(sel) == 4
            white = np.sqrt(2.0 * np.sum(sel.error**2)) / 4.0
            repeat = np.std(sel.paired, ddof=1) / 2.0
        else:
            # Evaluate whole-trajectory translations with the same rank statistic.
            f = t.aperture_nJy.median()
            arr = values[t.index][:, 1:] * t.field_nJy.values[:, None]
            good = np.isfinite(arr).all(0)
            n = int(good.sum())
            field = mad(np.median(arr[:, good], axis=0))
            white = 1.253314 * np.sqrt(np.sum(t.formal_nJy**2)) / len(t)
            repeat = np.std(t.aperture_nJy, ddof=1) / np.sqrt(len(t))
        noise = max(field, white, repeat)
        rate = f * c.cal_24
        relative = np.sqrt(
            (noise / f) ** 2 + (c.aperture_sd / c.cal_24) ** 2 + t.phot_unc.max() ** 2
        )
        ab = 31.4 - 2.5 * np.log10(rate)
        rows.append(
            dict(
                band=band,
                n=len(t),
                start=t.mjd.min(),
                end=t.mjd.max(),
                usable_ctrl=n,
                aperture_nJy=f,
                field_nJy=field,
                noise_nJy=white,
                repeat_nJy=repeat,
                use_nJy=noise,
                correction=c.cal_24,
                cal_rel=c.aperture_sd / c.cal_24,
                header_rel=t.phot_unc.max(),
                flux_nJy=rate,
                error_nJy=rate * relative,
                AB=ab,
                err_AB=relative * 2.5 / np.log(10),
                relative=relative,
                solar=u.loc[band, "reference_jy"],
                solar_alt=u.loc[band, "model_jy"],
            )
        )
    T = pd.DataFrame(rows).set_index("band")
    B = "F129"
    for col, ref in [("R", "solar"), ("R_alt", "solar_alt")]:
        T[col] = (T.flux_nJy / T[ref]) / (T.loc[B, "flux_nJy"] / T.loc[B, ref])
    T["err_R"] = T.R * np.hypot(T.relative, T.loc[B, "relative"])
    T.loc[B, "err_R"] = np.nan
    T.to_csv(root / "S084-colors.csv")
    print(
        T[
            [
                "n",
                "usable_ctrl",
                "correction",
                "flux_nJy",
                "error_nJy",
                "AB",
                "err_AB",
                "R",
                "err_R",
                "R_alt",
            ]
        ]
        .round(4)
        .to_string()
    )
    return T
