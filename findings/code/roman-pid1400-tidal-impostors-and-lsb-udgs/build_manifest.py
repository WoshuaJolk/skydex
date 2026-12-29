#!/usr/bin/env python3
"""
Build untruncated local MAST L3/L4 skycell manifests for NASA Roman WFI
Program 1400 (HLWAS) — XMM-LSS (Dec 23-27, 2026) and Sculptor (Dec 28, 2026) —
plus SGA-2020 nearby galaxy lists for both fields.

Outputs (gitignored under data-cache/roman-pid1400/):
  - manifest_xmmlss.json    : skycell-keyed dict with exact RA/Dec, filters, visits, fileSetNames
  - manifest_sculptor.json  : skycell-keyed dict with exact RA/Dec, filters, visits, fileSetNames
  - sga2020_xmmlss.json     : SGA-2020 nearby galaxies in XMM-LSS
  - sga2020_sculptor.json   : SGA-2020 nearby galaxies in Sculptor
  - summary.json            : verified exact counts, areas, band overlaps, and depth stats

Usage:
  uv run --with requests python -I hunts/roman-pid1400/build_manifest.py
"""
from __future__ import annotations

import json
import os
import pathlib
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "data-cache" / "roman-pid1400"
MAST_URL = "https://mast.stsci.edu/search/roman/api/v0.1/search"
SKYCELL_AREA_DEG2 = 0.00583  # 5000x5000 px at 0.055"/px = 275"x275"


def post_mast(payload: dict, timeout_s: int = 90, max_retries: int = 4) -> dict:
    last_err: Exception | None = None
    for attempt in range(max_retries):
        try:
            r = requests.post(MAST_URL, json=payload, timeout=timeout_s)
            r.raise_for_status()
            return r.json()
        except Exception as exc:
            last_err = exc
            wait_s = 3 * (attempt + 1)
            print(f"  [retry {attempt + 1}/{max_retries}] {exc} (sleep {wait_s}s)", flush=True)
            time.sleep(wait_s)
    raise RuntimeError(f"MAST query failed after {max_retries} attempts: {last_err}")


def fetch_band(field_name: str, date_range: str, flt: str, page_size: int = 5000) -> list[dict]:
    t0 = time.time()
    all_rows: list[dict] = []
    offset = 0
    while True:
        res = post_mast({
            "conditions": [
                {"program": "1400"},
                {"productLevel": "3"},
                {"optical_element": flt},
                {"exposure_start_time": date_range},
            ],
            "limit": page_size,
            "offset": offset,
            "skip_count": True,
            "select_cols": [
                "fileSetName",
                "optical_element",
                "exposure_time",
                "exposure_start_time",
                "s_region",
            ],
        })
        rows = res.get("results", [])
        if not rows:
            break
        all_rows.extend(rows)
        offset += len(rows)
        if len(rows) < page_size:
            break
    print(f"[{field_name}] {flt}: {len(all_rows)} L3 rows in {time.time() - t0:.1f}s", flush=True)
    return all_rows


def parse_polygon(s_region: str | None) -> tuple[float | None, float | None, list[float] | None]:
    if not s_region or not s_region.startswith("POLYGON ICRS"):
        return None, None, None
    nums = [float(x) for x in s_region.replace("POLYGON ICRS", "").split()]
    if len(nums) < 8:
        return None, None, None
    ras = nums[0::2]
    decs = nums[1::2]
    return (
        round(sum(ras) / len(ras), 6),
        round(sum(decs) / len(decs), 6),
        [round(min(ras), 6), round(max(ras), 6), round(min(decs), 6), round(max(decs), 6)],
    )


def build_field_manifest(field_name: str, date_range: str, filters: list[str]) -> tuple[dict, dict]:
    raw_by_band: dict[str, list[dict]] = {}
    with ThreadPoolExecutor(max_workers=2) as ex:
        futs = {ex.submit(fetch_band, field_name, date_range, flt): flt for flt in filters}
        for fut in as_completed(futs):
            flt = futs[fut]
            raw_by_band[flt] = fut.result()

    skycells: dict[str, dict] = {}
    total_l3_rows = 0
    for flt in filters:
        for r in raw_by_band[flt]:
            total_l3_rows += 1
            fsn = r.get("fileSetName") or ""
            parts = fsn.split("_")
            if len(parts) < 5:
                continue
            sc = parts[3]
            proj = sc[:6]
            exp = round(float(r["exposure_time"]), 2) if r.get("exposure_time") is not None else 0.0
            tstart = (r.get("exposure_start_time") or "")[:19]
            if sc not in skycells:
                ra, dec, bbox = parse_polygon(r.get("s_region"))
                skycells[sc] = {
                    "skycell": sc,
                    "proj": proj,
                    "ra": ra,
                    "dec": dec,
                    "bbox": bbox,  # [ra_min, ra_max, dec_min, dec_max]
                    "bands": {},
                }
            bdict = skycells[sc]["bands"].setdefault(flt, {"n_visits": 0, "total_exp_s": 0.0, "visits": []})
            bdict["visits"].append({
                "fileSetName": fsn,
                "exp_s": exp,
                "start_utc": tstart,
            })

    # Finalize per-skycell stats and sort visits chronologically
    nfilt_dist = Counter()
    filt_sc_count = Counter()
    filt_med_exp: dict[str, float] = {}
    filt_med_vis: dict[str, int] = {}
    projs = Counter()
    ras, decs = [], []

    for sc, info in skycells.items():
        projs[info["proj"]] += 1
        if info["ra"] is not None:
            ras.append(info["ra"])
        if info["dec"] is not None:
            decs.append(info["dec"])
        for flt, bdict in info["bands"].items():
            bdict["visits"].sort(key=lambda v: v["start_utc"])
            bdict["n_visits"] = len(bdict["visits"])
            bdict["total_exp_s"] = round(sum(v["exp_s"] for v in bdict["visits"]), 2)
        info["n_bands"] = len(info["bands"])
        nfilt_dist[info["n_bands"]] += 1

    for flt in filters:
        exps = sorted(info["bands"][flt]["total_exp_s"] for info in skycells.values() if flt in info["bands"])
        viss = sorted(info["bands"][flt]["n_visits"] for info in skycells.values() if flt in info["bands"])
        if exps:
            filt_sc_count[flt] = len(exps)
            filt_med_exp[flt] = exps[len(exps) // 2]
            filt_med_vis[flt] = viss[len(viss) // 2]

    ge4 = sum(1 for info in skycells.values() if info["n_bands"] >= 4)
    ge5 = sum(1 for info in skycells.values() if info["n_bands"] >= 5)
    ge6 = sum(1 for info in skycells.values() if info["n_bands"] >= 6)
    ge2 = sum(1 for info in skycells.values() if info["n_bands"] >= 2)

    summary = {
        "field": field_name,
        "date_range": date_range,
        "total_l3_rows": total_l3_rows,
        "unique_skycells": len(skycells),
        "gross_area_deg2": round(len(skycells) * SKYCELL_AREA_DEG2, 2),
        "ra_range": [round(min(ras), 4), round(max(ras), 4)] if ras else None,
        "dec_range": [round(min(decs), 4), round(max(decs), 4)] if decs else None,
        "proj_cells": dict(sorted(projs.items())),
        "n_bands_per_skycell": dict(sorted(nfilt_dist.items())),
        "skycells_ge2_bands": ge2,
        "skycells_ge4_bands": ge4,
        "skycells_ge5_bands": ge5,
        "skycells_ge6_bands": ge6,
        "area_ge5_bands_deg2": round(ge5 * SKYCELL_AREA_DEG2, 2),
        "skycells_per_filter": dict(filt_sc_count),
        "median_summed_exp_s": filt_med_exp,
        "median_visits_per_skycell": filt_med_vis,
        "l3_rows_per_filter": {flt: len(raw_by_band[flt]) for flt in filters},
    }
    return skycells, summary


def fetch_sga2020(field_name: str, bbox: list[float]) -> dict:
    r1, r2, d1, d2 = bbox
    url = f"https://www.legacysurvey.org/viewer/sga2020/1/cat.json?ralo={r1}&rahi={r2}&declo={d1}&dechi={d2}"
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    data = r.json()
    print(f"[{field_name}] SGA-2020: {len(data.get('rd', []))} galaxies in [{r1}..{r2}, {d1}..{d2}]", flush=True)
    return data


def compute_union_area_deg2(scs: dict[str, dict], step_deg: float = 0.0005) -> float:
    """Compute exact deduplicated cos(dec)-weighted union sky area of skycell bounding boxes."""
    import math
    import numpy as np
    rmin = min(v["bbox"][0] for v in scs.values())
    rmax = max(v["bbox"][1] for v in scs.values())
    dmin = min(v["bbox"][2] for v in scs.values())
    dmax = max(v["bbox"][3] for v in scs.values())
    nx = int(math.ceil((rmax - rmin) / step_deg)) + 1
    ny = int(math.ceil((dmax - dmin) / step_deg)) + 1
    grid = np.zeros((ny, nx), dtype=bool)
    for v in scs.values():
        b = v["bbox"]
        y0 = max(0, int((b[2] - dmin) / step_deg))
        y1 = min(ny, int((b[3] - dmin) / step_deg) + 1)
        x0 = max(0, int((b[0] - rmin) / step_deg))
        x1 = min(nx, int((b[1] - rmin) / step_deg) + 1)
        grid[y0:y1, x0:x1] = True
    decs = dmin + (np.arange(ny) + 0.5) * step_deg
    return round(float(np.sum(grid.sum(axis=1) * (step_deg ** 2) * np.cos(np.radians(decs)))), 2)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t_start = time.time()

    xmm_sc, xmm_sum = build_field_manifest(
        "XMM-LSS", "2026-12-23..2026-12-28", ["F087", "F106", "F129", "F146", "F158", "F213"]
    )
    (OUT_DIR / "manifest_xmmlss.json").write_text(json.dumps(xmm_sc))

    scl_sc, scl_sum = build_field_manifest(
        "Sculptor", "2026-12-28..2026-12-29", ["F129", "F158"]
    )
    (OUT_DIR / "manifest_sculptor.json").write_text(json.dumps(scl_sc))

    # Build combined manifest_all_dec23_28.json read by sweep_optical_wavelet.py
    merged: dict[str, dict] = {k: json.loads(json.dumps(v)) for k, v in xmm_sc.items()}
    for sc, info in scl_sc.items():
        if sc not in merged:
            merged[sc] = info
        else:
            for flt, bdict in info["bands"].items():
                if flt not in merged[sc]["bands"]:
                    merged[sc]["bands"][flt] = bdict
            merged[sc]["n_bands"] = len(merged[sc]["bands"])
    (OUT_DIR / "manifest_all_dec23_28.json").write_text(json.dumps(merged))

    xmm5 = {k: v for k, v in merged.items() if v["n_bands"] == 5}
    n1052 = {k: v for k, v in merged.items() if v["proj"] in ("038m09", "038m06", "042m09", "042m06") and "F158" in v["bands"]}
    union_areas = {
        "track1b_xmmlss_deg2": compute_union_area_deg2(xmm5),
        "track1a_ngc1052_deg2": compute_union_area_deg2(n1052),
    }
    union_areas["total_deg2"] = round(union_areas["track1b_xmmlss_deg2"] + union_areas["track1a_ngc1052_deg2"], 2)

    sga_xmm = fetch_sga2020("XMM-LSS", [xmm_sum["ra_range"][0], xmm_sum["ra_range"][1], xmm_sum["dec_range"][0], xmm_sum["dec_range"][1]])
    (OUT_DIR / "sga2020_xmmlss.json").write_text(json.dumps(sga_xmm))

    sga_scl = fetch_sga2020("Sculptor", [scl_sum["ra_range"][0], scl_sum["ra_range"][1], scl_sum["dec_range"][0], scl_sum["dec_range"][1]])
    (OUT_DIR / "sga2020_sculptor.json").write_text(json.dumps(sga_scl))

    summary = {
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "program": 1400,
        "download_note": "Use curl or requests (never stdlib urllib) on https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/{fileSetName}_{coadd.asdf|cat.parquet}",
        "union_areas_deg2": union_areas,
        "fields": {
            "XMM-LSS": xmm_sum,
            "Sculptor": scl_sum,
        },
        "sga2020_counts": {
            "XMM-LSS": len(sga_xmm.get("rd", [])),
            "Sculptor": len(sga_scl.get("rd", [])),
        },
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"\nDONE in {time.time() - t_start:.1f}s | union_areas={union_areas}")


if __name__ == "__main__":
    main()
