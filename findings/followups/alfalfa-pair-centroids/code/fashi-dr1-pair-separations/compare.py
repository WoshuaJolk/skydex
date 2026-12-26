"""Matched ALFALFA / FASHI DR1 pairs and a separate FAST sample.

Run from a Skydex checkout. The local measure.py is the parent finding's
selection and geometry implementation. No online code is downloaded.
"""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from astropy.coordinates import SkyCoord
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

PARENT = Path(__file__).resolve().parents[4] / "code" / "alfalfa-pair-centroids"
sys.path.insert(0, str(PARENT))
import measure as m  # noqa: E402


BASE = "https://zcp521.github.io/img/"
FILES = {
    2: (
        "Table2-FASHI_extragalactic_HI_source_catalog.csv",
        "e0346a4bedba17630d52f364676417a0fb270777ec3bcf62d57b2efddc6712a6",
    ),
    3: (
        "Table3-FASHI_and_ALFALFA_cross-matching_catalog.csv",
        "4b1b741c3571ad8272fb2148dbcc8a91e24bfa39ec9953e3c85883ca0baa68ac",
    ),
    4: (
        "Table4-The_identified_optical_counterparts_from_the_SGA_catalog.csv",
        "d3c40d628e04d916d79396f59b59d3bef8fc2c4fb6a81705f9f050fc49811630",
    ),
    5: (
        "Table5-The_identified_optical_counterparts_from_the_SDSS_spectroscopic_catalog.csv",
        "5004eadb0f2740fdea7180ef81d42e57830b24d607aa2f8449d265f939822885",
    ),
}


def inputs(data, fetch):
    m.files(data, fetch, False)
    tables = {}
    for num, (name, digest) in FILES.items():
        p = data / name
        if not p.exists() and fetch:
            body = subprocess.check_output(
                [
                    "curl",
                    "-q",
                    "-fsSL",
                    "--max-filesize",
                    "30000000",
                    "--max-time",
                    "180",
                    "--proto",
                    "=https",
                    "--proto-redir",
                    "=https",
                    BASE + name,
                ]
            )
            if hashlib.sha256(body).hexdigest() != digest:
                raise ValueError(f"Unexpected file for Table {num}")
            p.write_bytes(body)
        if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Input differs from original Table {num}")
        tables[num] = pd.read_csv(p, skiprows=[1])
    fast = tables[2]
    assert len(fast) == 41741 and fast.ID_FASHI.is_unique
    # FASHI cz and ALFALFA Vhelio are heliocentric, optical definition.
    delta = abs(fast.cz - fast.v_radio / (1 - fast.v_radio / m.C))
    assert delta.notna().all() and delta.max() < 0.01
    print("Max discrepancy vs radio velocity conversion, km/s", delta.max())
    oc = []
    for n, source in [(4, "SGA"), (5, "SDSS")]:
        q = tables[n].rename(
            columns={
                f"RA_{source}": "RAdeg_OC",
                f"DEC_{source}": "DECdeg_OC",
                f"z_{source}": "Zopt",
            }
        )
        oc.append(
            q[["ID_FASHI", "RAdeg_OC", "DECdeg_OC", "Zopt"]].assign(source=source)
        )
    oc = pd.concat(oc, ignore_index=True)
    assert len(oc) == 16972 and oc.ID_FASHI.is_unique
    f = fast.merge(oc, on="ID_FASHI", how="left", validate="one_to_one").rename(
        columns={
            "ID_FASHI": "AGCNr",
            "ra": "RAdeg_HI",
            "dec": "DECdeg_HI",
            "cz": "Vhelio",
            "W_50": "W50",
            "S_sum": "HIflux",
            "distance": "Dist",
        }
    )
    f["optical"] = m.C * f.Zopt
    f["circular"] = f.ell_maj == f.ell_min
    f["DA"] = f.Dist / (1 + f.Vhelio / m.C) ** 2
    f["offset"] = m.RAD * m.sep(
        m.xyz(f.RAdeg_OC, f.DECdeg_OC), m.xyz(f.RAdeg_HI, f.DECdeg_HI)
    )
    # No Yu velocity for FAST, so the parent's secondary statistics are unused.
    f["D"] = np.nan
    f["Vc"] = np.nan
    q = tables[3]
    assert q.ID_FASHI.is_unique and q.AGCNr_ALFALFA.is_unique and len(q) == 3620
    return pd.read_csv(data / "alfalfa.csv"), f, q.set_index("AGCNr_ALFALFA").ID_FASHI


def crossmatch(a, f):
    # Within 180 arcsec and 100 km/s, reciprocal nearest sky positions.
    pa = m.xyz(a.RAdeg_HI, a.DECdeg_HI)
    pf = m.xyz(f.RAdeg_HI, f.DECdeg_HI)
    q = cKDTree(pa).sparse_distance_matrix(
        cKDTree(pf), 180 / m.RAD, output_type="coo_matrix"
    )
    ok = abs(a.Vhelio.values[q.row] - f.Vhelio.values[q.col]) < 100
    hits = pd.DataFrame(
        {
            "A": a.AGCNr.values[q.row[ok]],
            "F": f.AGCNr.values[q.col[ok]],
            "separation": q.data[ok] * m.RAD,
        }
    ).sort_values("separation")
    hits["unique"] = ~hits.A.duplicated(False) & ~hits.F.duplicated(False)
    mutual = hits[~hits.A.duplicated() & ~hits.F.duplicated()].set_index("A")
    assert len(mutual) == 3619
    return mutual, set(hits.F)


def initial_pairs(data):
    cat = m.sample(data)
    links = m.all_candidates(cat)
    used = np.zeros(len(cat), dtype=bool)
    for v in ("Vhelio", "Vc", "avgV"):
        p = m.mutual(cat, links, v)
        used[p.i] = used[p.j] = True
        if v == "Vhelio":
            first = m.prep(cat, p)
    assert used.sum() == 4447
    left = cat.loc[~used].reset_index(drop=True)
    low = m.prep(left, m.mutual(left, m.all_candidates(left), lo=0, hi=49))
    t = pd.concat(
        [first.assign(sample="initial"), low.assign(sample="held")], ignore_index=True
    )
    assert len(set(t.AGCNr1) | set(t.AGCNr2)) == 2 * len(t)
    return t


def compare(t, a, f, mapping):
    # Pair membership and selection remain fixed on the ALFALFA optical grid.
    u = t[t.AGCNr1.isin(mapping.index) & t.AGCNr2.isin(mapping.index)].copy()
    ap, fp = [], []
    for j in (1, 2):
        k = str(j)
        cat = a.set_index("AGCNr").loc[u["AGCNr" + k]]
        fast = f.set_index("AGCNr").loc[mapping.loc[cat.index].values]
        u["F" + k] = fast.index.values
        u["circular" + k] = fast.circular.values
        u["FW" + k] = fast.W50.values
        u["FV" + k] = fast.Vhelio.values
        ap.append(SkyCoord(cat.RAdeg_HI.values, cat.DECdeg_HI.values, unit="deg"))
        fp.append(SkyCoord(fast.RAdeg_HI.values, fast.DECdeg_HI.values, unit="deg"))
        origin = SkyCoord(cat.RAdeg_OC.values, cat.DECdeg_OC.values, unit="deg")
        opt = SkyCoord(fast.RAdeg_OC.values, fast.DECdeg_OC.values, unit="deg")
        u["optsep" + k] = origin.separation(opt).arcsec
        other = SkyCoord(
            u["RAdeg_OC" + str(3 - j)].values,
            u["DECdeg_OC" + str(3 - j)].values,
            unit="deg",
        )
        phi = origin.position_angle(other).rad - origin.position_angle(fp[-1]).rad
        u["FR" + k] = origin.separation(fp[-1]).arcsec * np.cos(phi)
        u["FT" + k] = origin.separation(fp[-1]).arcsec * np.sin(phi)
        u["cross" + k] = ap[-1].separation(fp[-1]).arcsec
    u["FAST_R"] = m.contrast(u, "FR", 60.0)
    u["FAST_T"] = m.contrast(u, "FT", 60.0)
    u["delta_R"] = u.R - u.FAST_R
    u["delta_T"] = u["T"] - u.FAST_T
    u["optical_sep"] = u.theta * 60
    u["arecibo_sep"] = ap[0].separation(ap[1]).arcsec
    u["fast_sep"] = fp[0].separation(fp[1]).arcsec
    u["delta"] = u.fast_sep - u.arecibo_sep
    u["fast_overlap"] = abs(u.FV1 - u.FV2) < 0.5 * (u.FW1 + u.FW2)
    return u


def report(name, u, quantities, seed=8900, reps=49999):
    print(name, len(u))
    out = {}
    for k in quantities:
        r = m.test(u[k].values, seed=seed, nmc=reps)
        print(k, round(r["mean"], 3), np.round(r["ci"], 3), r["npositive"], r["psign"])
        out[k] = r
    return out


def overlap_contrast(close, wide, field):
    # Exploratory comparison. Resample whole independent pairs within the
    # four cells, form each overlap-minus-split contrast, then subtract.
    rng = np.random.default_rng(390)
    cells = [s.delta.values for t in (close, wide) for s in (t[t[field]], t[~t[field]])]
    observed = np.array([x.mean() for x in cells])
    draws = []
    for _ in range(100):
        means = [
            x[rng.integers(len(x), size=(500, len(x)))].mean(axis=1) for x in cells
        ]
        draws.append(np.vstack(means))
    boot = np.hstack(draws)
    result = {}
    for label, k in [
        ("close", [1, -1, 0, 0]),
        ("wide", [0, 0, 1, -1]),
        ("contrast", [1, -1, -1, 1]),
    ]:
        w = np.array(k)
        result[label] = {
            "mean": float(w @ observed),
            "ci": np.quantile(w @ boot, [0.025, 0.975]).tolist(),
        }
    print(field, result)
    return result


def shared(t, a, f, official, links, out):
    all_matches = compare(t, a, f, links.F)
    agreed = links[links.F == official.reindex(links.index)]
    selected = compare(t, a, f, agreed.F)
    close = m.region(selected)
    wide = m.region(selected, False)
    assert len(close) == 67 and len(wide) == 289
    stats = {}
    for name, frame in [("close", close), ("wide", wide)]:
        print(
            name,
            "mean optical, Arecibo and FAST separations",
            frame[["optical_sep", "arecibo_sep", "fast_sep"]].mean().values,
        )
        stats[name] = report(
            name, frame, ["R", "FAST_R", "delta_R", "delta_T", "delta"]
        )
    stats["difference_by_alfalfa_overlap"] = overlap_contrast(close, wide, "overlap")
    stats["difference_by_fast_overlap"] = overlap_contrast(close, wide, "fast_overlap")
    groups = {
        "ALFA_overlap": close.overlap,
        "ALFA_split": ~close.overlap,
        "FAST_overlap": close.fast_overlap,
        "FAST_split": ~close.fast_overlap,
        "both_overlap": close.overlap & close.fast_overlap,
        "both_split": ~close.overlap & ~close.fast_overlap,
        "two_circular": close.circular1 & close.circular2,
        "other_shapes": ~(close.circular1 & close.circular2),
        "both_optical": (close.optsep1 < 10) & (close.optsep2 < 10),
        "unique": links.unique.reindex(close.AGCNr1).values
        & links.unique.reindex(close.AGCNr2).values,
        "both_radio60": (close.cross1 < 60) & (close.cross2 < 60),
        "both_radio_bins": close.arecibo_sep.between(210, 420, inclusive="left")
        & close.fast_sep.between(210, 420, inclusive="left"),
        "no_coordinate_coincidences": (close.cross1 > 0.3) & (close.cross2 > 0.3),
        "held": close["sample"] == "held",
        "initial": close["sample"] == "initial",
    }
    for name, flag in groups.items():
        stats[name] = report(name, close[flag], ["delta"])
    stats["mutual"] = report("mutual", m.region(all_matches), ["delta"])
    stats["published"] = report(
        "published", m.region(compare(t, a, f, official)), ["delta"]
    )
    # Swap the sky-block bootstrap's columns for the paired angular contrast.
    for size in (5, 10):
        n, ci = m.block_boot(close.assign(R=close.delta), size=size)
        stats["blocks" + str(size)] = {"count": n, "interval": ci[0].tolist()}
        print("Sky blocks", size, n, ci[0])
    cols = [
        "sample",
        "AGCNr1",
        "AGCNr2",
        "F1",
        "F2",
        "dv",
        "overlap",
        "fast_overlap",
        "optical_sep",
        "arecibo_sep",
        "fast_sep",
        "delta",
        "R",
        "FAST_R",
        "delta_T",
        "circular1",
        "circular2",
        "optsep1",
        "optsep2",
        "cross1",
        "cross2",
    ]
    pd.concat([close, wide])[cols].to_csv(
        out / "matched.csv", index=False, float_format="%.5f"
    )
    return stats


def separate(f, missing, out, data, sdss):
    g = f[
        (~f.AGCNr.isin(missing))
        & (f.SNR >= 6.5)
        & f.Vhelio.between(1000, 15000)
        & (f.W50 > 0)
        & (f.Dist > 0)
        & (f.offset < 120)
    ].copy()
    g = g.sort_values(["DA", "AGCNr"]).reset_index(drop=True)
    assert len(g) == 11088
    pairs = m.all_candidates(g)
    stats = {}
    keep = []
    for v in ("Vhelio", "optical"):
        for tag, lo, hi in [
            ("low", 0, np.nextafter(50.0, 0)),
            ("initial", 50, 350),
            ("control", 1500, 4000),
        ]:
            t = m.prep(g, m.mutual(g, pairs, v, lo, hi), v)
            label = v + "_" + tag
            for group, z in [
                ("close", m.region(t)),
                ("wide", m.region(t, False)),
                ("beam", t[(t.theta >= 2.9) & (t.theta < 5.8)]),
            ]:
                key = label + "_" + group
                stats[key] = report(key, z, ["R", "T"], seed=4077, reps=19999)
            z = m.region(t)
            if v == "Vhelio":
                for k, part in [("close", z), ("wide", m.region(t, False))]:
                    both = g.circular.values[part.i] & g.circular.values[part.j]
                    stats[label + "_" + k]["n_circular"] = int(both.sum())
                    print(
                        tag,
                        k,
                        "both apertures circular at catalog precision",
                        both.sum(),
                        len(part),
                    )
                keep.append(z.assign(group=tag))
                mask = abs(g.optical - g.Vhelio).values < 100
                print("Both optical velocities consistent within 100 km/s")
                stats[label + "_strict"] = report(
                    label + "_strict", z[mask[z.i] & mask[z.j]], ["R"]
                )
    if sdss:
        m.optical(g, data)
        spec = g.dropna(subset=["optical"]).reset_index(drop=True).copy()
        spec["RAdeg_OC"] = spec.spec_ra
        spec["DECdeg_OC"] = spec.spec_dec
        spec["offset"] = m.RAD * m.sep(
            m.xyz(spec.RAdeg_OC, spec.DECdeg_OC), m.xyz(spec.RAdeg_HI, spec.DECdeg_HI)
        )
        sp = m.all_candidates(spec)
        for tag, lo, hi in [
            ("low", 0, np.nextafter(50.0, 0)),
            ("initial", 50, 350),
            ("control", 1500, 4000),
        ]:
            z = m.region(m.prep(spec, m.mutual(spec, sp, "optical", lo, hi), "optical"))
            stats["SDSS_" + tag] = report(
                "SDSS " + tag, z, ["R", "T"], seed=4077, reps=19999
            )
    pd.concat(keep)[["group", "AGCNr1", "AGCNr2", "theta", "dv", "R", "T"]].rename(
        columns={"AGCNr1": "F1", "AGCNr2": "F2"}
    ).to_csv(out / "separate.csv", index=False, float_format="%.5f")
    return stats


def run(data, fetch, out, sdss):
    out.mkdir(exist_ok=True, parents=True)
    a, f, official = inputs(data, fetch)
    if sdss:
        m.files(data, fetch, True)
    links, missing = crossmatch(a, f)
    print("FASHI detections with any ALFALFA match", len(missing))
    t = initial_pairs(data)
    stats = {
        "matched": shared(t, a, f, official, links, out),
        "separate": separate(f, missing, out, data, sdss),
    }
    (out / "checks.json").write_text(json.dumps(stats, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data", type=Path, default=Path("alfalfa-data"))
    cli.add_argument("--output", type=Path, default=Path("fashi-results"))
    cli.add_argument("--fetch", action="store_true")
    cli.add_argument(
        "--sdss", action="store_true", help="Also repeat pairing on SDSS DR7 spectra"
    )
    args = cli.parse_args()
    run(args.data, args.fetch, args.output, args.sdss)
